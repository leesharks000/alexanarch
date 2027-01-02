#!/usr/bin/env python3
"""
enrich_deposit.py — Alexanarch deposit enrichment orchestrator.

Runs against a deposit already minted by mint_deposit.py; enriches its registry
entry with concepts, citations, Wikidata QIDs, OpenAlex IDs, DataCite severance
status, SPXI-Protocol-v0.2 layer validation, and cross-reference backlinks.

Depends on ANTHROPIC_API_KEY in the environment for the LLM extraction step.
Other API calls (OpenAlex, Wikidata SPARQL, DataCite) are unauthenticated.

Design principles
-----------------
- Idempotent: re-running produces the same result. Fields are OVERWRITTEN each
  run, not appended to, so if the LLM produces different output the enrichment
  reflects the newest pass.
- Modular: each enrichment step is a function callable independently, so
  Lee can re-enrich just concepts without redoing external metadata, etc.
- Fail-open: any single step failure is logged and skipped, so a Wikidata
  outage doesn't block concept extraction.
- SPXI-aware: computes the Layer-3 SHA-256 hash of the canonical text and
  checks for Layer-1 anchors and Layer-2 kernels in the body. For external
  deposits (Sophia and beyond) this is READ-ONLY: we measure, don't inscribe.

Usage
-----
    enrich_deposit.py --deposit-number 937 --all
    enrich_deposit.py --deposit-number 937 --extract --spxi
    enrich_deposit.py --deposit-number 937 --backlinks

Called from the mint-axn.yml workflow after mint step, before commit step.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

# --- constants -------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parent.parent
REGISTRY = REPO_ROOT / "data" / "registry.json"
ENTITY_INDEX = REPO_ROOT / "data" / "entity-index.json"
EXTERNAL_METADATA_DIR = REPO_ROOT / "data" / "external-metadata"

CLAUDE_MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-6")
CLAUDE_API = "https://api.anthropic.com/v1/messages"
OPENALEX_API = "https://api.openalex.org/works"
WIKIDATA_SEARCH = "https://www.wikidata.org/w/api.php"
DATACITE_API = "https://api.datacite.org/dois"

# The tool-use schema that Claude must fill in. Enforces structured output.
EXTRACTION_TOOL = {
    "name": "record_deposit_enrichment",
    "description": (
        "Record structured enrichment metadata extracted from a Crimson "
        "Hexagonal Archive deposit. Fill in all four arrays; each may be "
        "empty if nothing of that kind is present."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "concepts": {
                "type": "array",
                "description": (
                    "5-25 distinctive concepts introduced, defined, or "
                    "load-bearingly named in this deposit. Prefer terms the "
                    "author coined or gave a technical sense; skip generic "
                    "vocabulary."
                ),
                "items": {
                    "type": "object",
                    "properties": {
                        "name": {
                            "type": "string",
                            "description": (
                                "Concept name, 3-60 chars, in the form the "
                                "text uses. Preserve capitalization, "
                                "punctuation, and any glyphs."
                            ),
                        },
                        "note": {
                            "type": "string",
                            "description": (
                                "One-sentence definitional statement "
                                "supported by the text. May be a direct "
                                "quotation OR a close paraphrase; do not "
                                "invent content."
                            ),
                        },
                        "context_quote": {
                            "type": "string",
                            "description": (
                                "Brief quotation (5-30 words) from the text "
                                "where this concept is introduced or "
                                "defined. Verbatim."
                            ),
                        },
                    },
                    "required": ["name", "note"],
                },
            },
            "citations": {
                "type": "array",
                "description": (
                    "All non-trivial references the deposit makes to other "
                    "works, persons, deposits, standards, or datasets. Extract "
                    "each once; if the same work is referenced multiple times, "
                    "extract it once with the most complete metadata. Do NOT "
                    "restrict to DOI-anchored works — capture books by title, "
                    "historical persons cited as intellectual lineage, blog "
                    "posts, standards documents, and prior CHA deposits."
                ),
                "items": {
                    "type": "object",
                    "properties": {
                        "type": {
                            "type": "string",
                            "enum": [
                                "book", "article", "chapter", "deposit",
                                "blog_post", "preprint", "dissertation",
                                "website", "standard", "dataset", "software",
                                "artwork", "manuscript", "correspondence",
                                "historical_person", "concept", "other",
                            ],
                        },
                        "text": {
                            "type": "string",
                            "description": (
                                "How the citation appears in the deposit — "
                                "the exact string, quotation, or descriptive "
                                "phrase. Verbatim."
                            ),
                        },
                        "authors": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Author names if stated. Empty array if unknown.",
                        },
                        "title": {
                            "type": "string",
                            "description": "Work title if stated. Omit if not stated.",
                        },
                        "year": {
                            "type": "integer",
                            "description": "Year if stated. Omit if not stated.",
                        },
                        "venue": {
                            "type": "string",
                            "description": "Journal, publisher, archive if stated.",
                        },
                        "doi": {
                            "type": "string",
                            "description": "DOI if present (bare, no https:// prefix).",
                        },
                        "url": {
                            "type": "string",
                            "description": "URL if given.",
                        },
                        "cha_axn": {
                            "type": "string",
                            "description": (
                                "AXN identifier (AXN:XXXX...) if the citation "
                                "unambiguously refers to a Crimson Hexagonal "
                                "Archive deposit and the AXN is identifiable "
                                "from the text or context."
                            ),
                        },
                        "wikidata_hint": {
                            "type": "string",
                            "description": (
                                "A search-friendly name string usable to look "
                                "this entity up in Wikidata. For persons: "
                                "given + surname. For works: title. For "
                                "concepts: canonical name."
                            ),
                        },
                        "role": {
                            "type": "string",
                            "description": (
                                "How the citation functions in the deposit's "
                                "argument. Examples: 'primary source', "
                                "'foundational reference', 'counterexample', "
                                "'intellectual lineage', 'contested claim', "
                                "'methodological precedent', 'companion work'."
                            ),
                        },
                    },
                    "required": ["type", "text"],
                },
            },
            "wikidata_candidates": {
                "type": "array",
                "description": (
                    "Named entities in the deposit that plausibly have a "
                    "Wikidata QID: persons (living or historical), works, "
                    "institutions, places, or well-established concepts. "
                    "Exclude the deposit's own novel concepts (those go in "
                    "the concepts array). Deduplicate."
                ),
                "items": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string"},
                        "type": {
                            "type": "string",
                            "enum": [
                                "person", "work", "organization", "place",
                                "concept", "event", "other",
                            ],
                        },
                        "context": {
                            "type": "string",
                            "description": "How this entity appears in the deposit.",
                        },
                        "search_query": {
                            "type": "string",
                            "description": (
                                "Precise text to use for Wikidata search. "
                                "For ambiguous names, include disambiguating "
                                "context (e.g., 'Sappho of Lesbos', 'John "
                                "Cage composer')."
                            ),
                        },
                    },
                    "required": ["name", "type", "search_query"],
                },
            },
            "cha_cross_references": {
                "type": "array",
                "description": (
                    "Prior Crimson Hexagonal Archive deposits or MANUS works "
                    "that this deposit references, extends, verifies, or "
                    "responds to. Extract only where the reference is clear "
                    "from the text. This populates the SPXI Layer 4 "
                    "cross-signing graph."
                ),
                "items": {
                    "type": "object",
                    "properties": {
                        "referenced_axn_or_title": {
                            "type": "string",
                            "description": (
                                "AXN identifier if identifiable, otherwise "
                                "the best-guess title of the referenced work."
                            ),
                        },
                        "reference_type": {
                            "type": "string",
                            "enum": [
                                "cites", "verifies", "extends", "responds_to",
                                "contrasts", "supersedes", "companion",
                            ],
                        },
                        "context": {
                            "type": "string",
                            "description": "Brief note on how this reference works.",
                        },
                    },
                    "required": ["referenced_axn_or_title", "reference_type"],
                },
            },
        },
        "required": [
            "concepts", "citations", "wikidata_candidates",
            "cha_cross_references",
        ],
    },
}


# --- utility helpers ------------------------------------------------------


# Restored 2026-08-09 (TACHYON, MINT #1443 session): constant was lost in a
# refactor; build_entities() references it at ~line 920. List per the Dodecad.
HETERONYMS = [
    "Johannes Sigil", "Rex Fraction", "Damascus Dancings", "Rebekah Cranes",
    "Talos Morrow", "Ichabod Spellings", "Jack Feist", "Nobel Glas",
    "Dr. Orin Trace", "Ayanna Vox", "Sparrow Wells", "Sen Kuro", "Lee Sharks",
]

def _log(msg: str, *, prefix: str = "enrich") -> None:
    print(f"[{prefix}] {msg}", flush=True)


def _http_get_json(
    url: str,
    params: dict[str, str] | None = None,
    *,
    timeout: int = 15,
    headers: dict[str, str] | None = None,
) -> Any:
    if params:
        url = f"{url}?{urllib.parse.urlencode(params)}"
    req_headers = {
        "User-Agent": (
            "Alexanarch-Enrichment/1.0 "
            "(https://alexanarch.org; contact via ORCID 0009-0000-1599-0703)"
        ),
        "Accept": "application/json",
    }
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def _load_registry() -> dict:
    with open(REGISTRY) as f:
        return json.load(f)


_PROTECTED_FIELDS = ("wiki_article", "defines_concepts", "related_deposits",
                     "description", "files")


def _save_registry(reg: dict) -> None:
    # FIELD-LOSS GUARD (2026-08-09): during the MINT #1443 session an enrich
    # save wiped an authored wiki_article to empty; the cause was never found,
    # so the CLASS dies here instead. No save may transition a protected field
    # from content to empty — the on-disk value is restored and the refusal
    # logged. Authored work does not vanish because a later pass forgot it.
    try:
        _disk = json.loads(REGISTRY.read_text(encoding="utf-8")) if hasattr(REGISTRY, "read_text") else json.load(open(REGISTRY, encoding="utf-8"))
        _by = {d.get("deposit_number"): d for d in _disk.get("deposits", [])}
        for _d in reg.get("deposits", []):
            _o = _by.get(_d.get("deposit_number"))
            if not _o:
                continue
            for _f in _PROTECTED_FIELDS:
                if _o.get(_f) and not _d.get(_f):
                    _d[_f] = _o[_f]
                    print(f"[enrich][guard] refused loss of '{_f}' on "
                          f"#{_d.get('deposit_number')}; on-disk value restored")
    except Exception as _e:
        print(f"[enrich][guard] comparison unavailable ({_e}); saving as-is")
    # Atomic tmp+rename: a killed process can never leave a torn registry.
    # (2026-07-19: a timeout-killed enrich run truncated registry.json mid-dump.)
    import os as _os, tempfile as _tf
    _fd, _tmp = _tf.mkstemp(dir=_os.path.dirname(str(REGISTRY)) or ".", suffix=".reg.tmp")
    with open(_fd, "w") as f:
        json.dump(reg, f, indent=2, ensure_ascii=False)
        f.write("\n")
    _os.replace(_tmp, str(REGISTRY))


def _find_deposit(reg: dict, deposit_number: int) -> dict:
    for d in reg["deposits"]:
        if d.get("deposit_number") == deposit_number:
            return d
    raise KeyError(f"deposit #{deposit_number} not found in registry")


def _text_path(deposit: dict) -> Path:
    hex_id = deposit["hex"]
    return REPO_ROOT / "data" / "texts" / f"AXN-{hex_id}-text.md"


def _load_text(deposit: dict) -> str:
    path = _text_path(deposit)
    if not path.exists():
        _log(f"WARNING: text file missing at {path}")
        return ""
    return path.read_text(encoding="utf-8")


def _text_body_only(text: str) -> str:
    """Return the deposit body with YAML front-matter stripped, if present."""
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[end + 5:]
    return text


def _word_count(text: str) -> int:
    body = _text_body_only(text)
    body = re.sub(r"```[^`]*```", "", body, flags=re.S)  # strip code blocks
    body = re.sub(r"<[^>]+>", "", body)  # strip html tags
    return len(re.findall(r"\S+", body))


def _canonical_hash(text: str) -> str:
    """
    Per SPXI Protocol v0.2 Layer 3: SHA-256 of the canonical body text,
    normalized to UTF-8 with LF line endings, with front-matter stripped.
    """
    body = _text_body_only(text).encode("utf-8").replace(b"\r\n", b"\n")
    return hashlib.sha256(body).hexdigest()


# --- LLM extraction step --------------------------------------------------


EXTRACTION_SYSTEM_PROMPT = """You are the enrichment analyst for the Crimson \
Hexagonal Archive (CHA), a scholarly self-governing static archive at \
alexanarch.org. You extract structured metadata from newly deposited \
scholarly works, populating four arrays: concepts (novel terms the deposit \
introduces or defines), citations (references to any prior work — books, \
articles, deposits, standards, historical persons, not just DOI-anchored \
sources), wikidata_candidates (external entities that plausibly have \
Wikidata QIDs), and cha_cross_references (prior CHA deposits this work \
engages).

Rules of practice:
- Extract only what the text supports. Do not invent authors, years, DOIs, \
titles, or claims.
- For citations, do NOT limit to DOI-anchored works. A citation to \
"Sappho's fragments" or "Marx's Capital, Volume I" or "the Berners-Lee \
originator critique" is a citation. Capture how it appears.
- Concepts should be things the deposit *introduces or defines*, not \
general vocabulary the deposit merely uses. Prefer distinctive multi-word \
terms, proper names of frameworks, and coined technical vocabulary.
- Wikidata candidates are for LOOKUP later — you don't need to know the \
QID, you need to give a good search string.
- CHA cross-references populate the SPXI Layer 4 cross-signing graph. Only \
include references that are clear from the text.

Always fill in the record_deposit_enrichment tool. Never produce output \
outside the tool call."""


def extract_via_llm(deposit: dict, text: str, *, api_key: str) -> dict:
    body = _text_body_only(text)
    # TRUNCATION NOTE: the 60K-char cap below applies ONLY to what Claude
    # sees as input for the extraction transform. The deposit's canonical
    # text file at data/texts/AXN-XXXX-text.md is UNTOUCHED and remains the
    # authoritative artifact, canonically hashed at its full length for
    # SPXI Layer 3. The truncation exists solely to bound the LLM's
    # reasoning scope for enrichment; it does not affect the deposit itself,
    # its content, its hash, its public rendering, or its downstream
    # readability. Long deposits still get enriched, just not from their
    # tail. Longer papers may warrant a two-pass extraction (head + tail)
    # in a future revision, but for the current scope 60K covers even a
    # 15-16K-word scholarly paper.
    if len(body) > 60000:
        body = body[:60000] + "\n\n[... TEXT TRUNCATED AT 60000 CHARS FOR ENRICHMENT INPUT ONLY — DEPOSIT'S FULL TEXT IS UNCHANGED ...]"

    user_message = (
        f"Deposit metadata:\n"
        f"  Title: {deposit.get('title', '')}\n"
        f"  Creator: {deposit.get('creator', '')}\n"
        f"  Date: {deposit.get('date', '')}\n"
        f"  Content type: {deposit.get('content_type', '')}\n"
        f"  Family: {deposit.get('family', '')}\n"
        f"  Description: {deposit.get('description', '')[:500]}\n\n"
        f"---\n\nDeposit text:\n\n{body}\n\n---\n\n"
        f"Extract enrichment metadata by calling the "
        f"record_deposit_enrichment tool. Use empty arrays for categories "
        f"with no relevant content."
    )

    payload = {
        "model": CLAUDE_MODEL,
        "max_tokens": 8000,
        "system": EXTRACTION_SYSTEM_PROMPT,
        "tools": [EXTRACTION_TOOL],
        "tool_choice": {
            "type": "tool",
            "name": "record_deposit_enrichment",
        },
        "messages": [
            {"role": "user", "content": user_message},
        ],
    }

    req = urllib.request.Request(
        CLAUDE_API,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "content-type": "application/json",
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
        },
    )
    _log(f"calling Claude {CLAUDE_MODEL} for extraction (~{len(body)//4} input tokens)")

    # Retry on transient network / timeout failures. Long-form structured
    # extraction on a ~10K-token input can take 60-120s under normal load
    # and longer under contention; we allow up to 3 attempts with
    # exponential backoff so a single transient slowdown doesn't lose the
    # entire extraction pass.
    resp = None
    last_error = None
    for attempt in range(1, 4):
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                resp = json.load(r)
            break
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            last_error = e
            _log(f"attempt {attempt}/3 failed: {type(e).__name__}: {e}")
            if attempt < 3:
                backoff = 5 * (2 ** (attempt - 1))  # 5s, 10s
                _log(f"retrying in {backoff}s")
                time.sleep(backoff)
    if resp is None:
        raise RuntimeError(
            f"Claude API call failed after 3 attempts. "
            f"Last error: {type(last_error).__name__}: {last_error}"
        )

    # find the tool_use block
    for block in resp.get("content", []):
        if block.get("type") == "tool_use" and block.get("name") == EXTRACTION_TOOL["name"]:
            usage = resp.get("usage", {})
            raw = block.get("input") or {}
            _log(
                f"extracted concepts={len(raw.get('concepts', []))}, "
                f"citations={len(raw.get('citations', []))}, "
                f"wikidata_candidates={len(raw.get('wikidata_candidates', []))}, "
                f"cha_xrefs={len(raw.get('cha_cross_references', []))} "
                f"(usage: {usage.get('input_tokens')}in / {usage.get('output_tokens')}out)"
            )
            # Normalize: always return all four keys as lists, even if Claude
            # omitted one. Missing keys used to cause KeyError downstream when
            # the apply step did `deposit["cha_cross_references"] = extraction["cha_cross_references"]`
            # on a Claude response with no cha_cross_references field.
            return {
                "concepts": raw.get("concepts") or [],
                "citations": raw.get("citations") or [],
                "wikidata_candidates": raw.get("wikidata_candidates") or [],
                "cha_cross_references": raw.get("cha_cross_references") or [],
            }
    raise RuntimeError(
        "Claude did not return a record_deposit_enrichment tool call; "
        f"got content types: {[b.get('type') for b in resp.get('content', [])]}"
    )


# --- Wikidata resolution --------------------------------------------------


def _wikidata_search(query: str, *, limit: int = 3) -> list[dict]:
    """Return the top Wikidata matches for a search string."""
    try:
        data = _http_get_json(
            WIKIDATA_SEARCH,
            {
                "action": "wbsearchentities",
                "search": query,
                "language": "en",
                "format": "json",
                "limit": str(limit),
            },
        )
        return data.get("search", [])
    except (urllib.error.URLError, json.JSONDecodeError, TimeoutError) as e:
        _log(f"wikidata search failed for {query!r}: {e}")
        return []


def resolve_wikidata(candidates: list[dict]) -> list[dict]:
    """Add wikidata_qid to each candidate where a plausible match exists.

    A "plausible match" is when the top result's label is a case-insensitive
    match, or contains the candidate name as a substring. We are conservative:
    we do not want to spuriously assign QIDs.
    """
    resolved = []
    for c in candidates:
        query = c.get("search_query") or c.get("name", "")
        if not query:
            continue
        matches = _wikidata_search(query)
        time.sleep(0.1)  # be polite to Wikidata
        chosen = None
        cname_lower = c.get("name", "").lower().strip()
        for m in matches:
            label = m.get("label", "").lower().strip()
            if not label:
                continue
            if label == cname_lower or cname_lower in label or label in cname_lower:
                chosen = m
                break
        entry = dict(c)
        if chosen:
            entry["wikidata_qid"] = chosen.get("id")
            entry["wikidata_label"] = chosen.get("label")
            entry["wikidata_description"] = chosen.get("description", "")
            entry["wikidata_url"] = chosen.get("concepturi") or (
                f"https://www.wikidata.org/wiki/{chosen.get('id')}" if chosen.get("id") else ""
            )
            entry["resolution"] = "confident"
        elif matches:
            # keep top candidate but mark as tentative
            top = matches[0]
            entry["wikidata_qid_candidate"] = top.get("id")
            entry["wikidata_label_candidate"] = top.get("label")
            entry["wikidata_description_candidate"] = top.get("description", "")
            entry["resolution"] = "tentative"
        else:
            entry["resolution"] = "unresolved"
        resolved.append(entry)
    return resolved


# --- OpenAlex enrichment --------------------------------------------------


def fetch_openalex(deposit: dict, citations: list[dict]) -> dict:
    """Look up the deposit itself in OpenAlex + cited works, return ids.

    Returns dict with:
      - openalex_ids_for_deposit: list of OpenAlex work IDs matching deposit title/creator
      - openalex_ids_for_citations: dict mapping citation index -> OpenAlex ID
    """
    result: dict[str, Any] = {
        "openalex_ids_for_deposit": [],
        "openalex_ids_for_citations": {},
    }
    # THE DEPOSIT'S OWN OPENALEX ID IS NOT LOOKED UP, BY DESIGN.
    #
    # Removed 2026-07-28. This function used to run a full-text search on the
    # deposit's title and record every hit as a match:
    #
    #     data = _http_get_json(OPENALEX_API, {"search": title[:200], "per_page": "5"})
    #     for w in data.get("results", []):
    #         result["openalex_ids_for_deposit"].append(w.get("id"))
    #
    # There was no score threshold, no title comparison, no author or ORCID
    # check. It searched for an identifier that cannot exist: OpenAlex indexes
    # Crossref, DataCite, PubMed and the repositories it harvests, and this
    # archive is not among them, so an alexanarch deposit has no OpenAlex work
    # ID to find. Because search always returns something for a non-empty
    # string, the step was guaranteed to return another author's work and
    # record it under the field name "deposit_work_matches".
    #
    # It did. Deposit #1411, a poem posted two days before enrichment ran,
    # received W2476952509 — a work id predating it by roughly a decade —
    # because the title contains the word "Catullus". 38 sidecars carried 110
    # such ids before this was removed.
    #
    # A search for a thing that does not exist does not return nothing. It
    # returns the nearest thing that does, and calls it a match.
    #
    # If alexanarch deposits are ever harvested by OpenAlex, the correct
    # implementation looks up the deposit's own DOI or AXN, does not search on
    # title, and records the basis of the match alongside the id.

    for i, cit in enumerate(citations):
        cit_title = cit.get("title")
        cit_doi = cit.get("doi")
        if cit_doi:
            # Direct DOI resolution
            try:
                data = _http_get_json(
                    f"{OPENALEX_API}/https://doi.org/{cit_doi.lstrip('doi.org/').lstrip('https://').lstrip('http://').replace('doi.org/', '')}",
                    headers={"User-Agent": "Alexanarch-Enrichment/1.0"},
                )
                if data.get("id"):
                    result["openalex_ids_for_citations"][str(i)] = data["id"]
                    continue
            except (urllib.error.URLError, json.JSONDecodeError, TimeoutError):
                pass
        if cit_title and len(cit_title) > 10:
            try:
                data = _http_get_json(
                    OPENALEX_API,
                    {"search": cit_title[:200], "per_page": "1"},
                )
                if data.get("results"):
                    result["openalex_ids_for_citations"][str(i)] = data["results"][0].get("id")
            except (urllib.error.URLError, json.JSONDecodeError, TimeoutError):
                pass
        time.sleep(0.1)  # polite pacing

    _log(
        f"openalex: {len(result['openalex_ids_for_deposit'])} deposit matches, "
        f"{len(result['openalex_ids_for_citations'])} citation matches"
    )
    return result


# --- DataCite severance check --------------------------------------------


def check_datacite_severance(citations: list[dict]) -> dict:
    """For each cited DOI, check DataCite existence.

    Returns dict {"severed_dois": [...], "live_dois": [...]}. Zenodo DOIs
    that 404 at DataCite indicate the deposit was terminated (like the CHA
    tombstones).
    """
    result = {"severed_dois": [], "live_dois": [], "unchecked": []}
    for cit in citations:
        doi = cit.get("doi")
        if not doi:
            continue
        # normalize
        doi_clean = doi.replace("https://doi.org/", "").replace("doi:", "").strip()
        if not doi_clean:
            continue
        try:
            resp = urllib.request.urlopen(
                urllib.request.Request(
                    f"{DATACITE_API}/{urllib.parse.quote(doi_clean, safe='/')}",
                    headers={"Accept": "application/vnd.api+json"},
                ),
                timeout=10,
            )
            if resp.status == 200:
                result["live_dois"].append(doi_clean)
            else:
                result["severed_dois"].append(doi_clean)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                result["severed_dois"].append(doi_clean)
            else:
                result["unchecked"].append(doi_clean)
        except (urllib.error.URLError, TimeoutError):
            result["unchecked"].append(doi_clean)
        time.sleep(0.05)
    _log(
        f"datacite: {len(result['live_dois'])} live, "
        f"{len(result['severed_dois'])} severed, "
        f"{len(result['unchecked'])} unchecked"
    )
    return result


# --- SPXI validation ------------------------------------------------------


def validate_spxi(deposit: dict, text: str) -> dict:
    """Audit deposit against SPXI Protocol v0.2 five layers.

    Layer 1: Visible body-text inscription anchors
             (sentences naming operator/ORCID/deposit in prose)
    Layer 2: Distributed micro-kernels (fenced JSON code blocks)
    Layer 3: SHA-256 content hash (registered here + optionally in body)
    Layer 4: Reciprocal cross-signing graph (spxi:verifies via cross-refs)
    Layer 5: External authority anchoring (Wikidata/ORCID/DOI presence)
    """
    body = _text_body_only(text)

    # Layer 1: look for prose inscription anchors. SPXI v0.2 §2 specifies
    # anchors as sentences that name operator, ORCID, deposit identifier, and
    # authorial position. We measure presence of ANY of these anchor types
    # and treat Layer 1 as PRESENT when three or more distinct anchor kinds
    # appear in body prose (heuristic: three-of-N provides robustness against
    # aggressive paraphrase while remaining strict enough to be meaningful).
    orcid = deposit.get("orcid", "")
    creator = deposit.get("creator", "")
    axn = deposit.get("axn", "") or ""
    axn_prefix = axn.split(".", 1)[0] if axn else ""  # e.g. "AXN:03B4"
    hex_id = deposit.get("hex", "")
    hex_anchor = f"AXN:{hex_id}" if hex_id else ""
    sovereign_id = deposit.get("sovereign_id", "")
    date = deposit.get("date", "")
    deposit_num = deposit.get("deposit_number")
    dep_num_phrase = f"deposit #{deposit_num}" if deposit_num else ""

    layer_1_anchors_found = []
    if orcid and orcid in body:
        layer_1_anchors_found.append("orcid")
    if creator and creator in body:
        layer_1_anchors_found.append("creator_name")
    if axn_prefix and axn_prefix in body:
        layer_1_anchors_found.append("axn_prefix")
    if hex_anchor and hex_anchor in body and hex_anchor != axn_prefix:
        layer_1_anchors_found.append("axn_hex")
    if sovereign_id and sovereign_id in body:
        layer_1_anchors_found.append("sovereign_id")
    if date and date in body:
        layer_1_anchors_found.append("date")
    if dep_num_phrase and dep_num_phrase in body:
        layer_1_anchors_found.append("deposit_number_phrase")
    # authorial-position phrase (e.g., "in the SPXI Protocol authorial
    # position", "operating in the ... authorial position")
    if re.search(r"authorial position\b|MANUS\b|operating as\b", body, flags=re.I):
        layer_1_anchors_found.append("authorial_position_phrase")

    orcid_in_body = "orcid" in layer_1_anchors_found
    creator_in_body = "creator_name" in layer_1_anchors_found
    layer_1_present = len(layer_1_anchors_found) >= 3

    # Layer 2: fenced JSON code blocks (roughly)
    fenced_json_blocks = len(re.findall(r"```\s*json\s*\n", body, flags=re.I))
    fenced_json_ld = body.count('"@context"') + body.count("'@context'")
    layer_2_present = fenced_json_blocks >= 1 or fenced_json_ld >= 1

    # Layer 3: hash
    canonical_hash = _canonical_hash(text)
    hash_in_body = canonical_hash in body

    # Layer 4: cross-references (populated separately by enrichment)
    # We report count only; presence is measured after enrichment fills them
    cross_refs = deposit.get("cha_cross_references") or []
    layer_4_present = len(cross_refs) > 0

    # Layer 5: external anchors
    wc = deposit.get("wikidata_candidates") or []
    wikidata_qid_count = sum(1 for c in wc if c.get("wikidata_qid"))
    external_dois = sum(
        1 for cit in (deposit.get("citations") or [])
        if cit.get("doi")
    )
    layer_5_present = (
        wikidata_qid_count > 0 or external_dois > 0 or bool(orcid)
    )

    return {
        "spxi_protocol": "v0.2",
        "validated_at": datetime.now(timezone.utc).isoformat(),
        "layers": {
            "layer_1_inscription_anchors": {
                "present": layer_1_present,
                "anchors_found": layer_1_anchors_found,
                "anchor_count": len(layer_1_anchors_found),
                "orcid_in_body": orcid_in_body,
                "creator_in_body": creator_in_body,
                "note": (
                    "Layer 1 present if at least 3 anchor types appear in "
                    "body prose. Anchor types include ORCID, creator name, "
                    "AXN string, hex identifier, sovereign_id, date, "
                    "deposit number phrase, and authorial-position phrase."
                ),
            },
            "layer_2_micro_kernels": {
                "present": layer_2_present,
                "fenced_json_blocks": fenced_json_blocks,
                "json_ld_context_markers": fenced_json_ld,
            },
            "layer_3_content_hash": {
                "present": True,
                "canonical_hash": canonical_hash,
                "hash_in_body": hash_in_body,
                "note": (
                    "Hash is always registered by mint. hash_in_body true "
                    "means the author inscribed a signature section."
                ),
            },
            "layer_4_cross_signing": {
                "present": layer_4_present,
                "cross_references_count": len(cross_refs),
                "note": (
                    "Populated by enrichment via cha_cross_references. "
                    "Prospective (this deposit → prior deposits) only; "
                    "retrospective cited_by updates on prior deposits."
                ),
            },
            "layer_5_external_anchors": {
                "present": layer_5_present,
                "wikidata_qid_count": wikidata_qid_count,
                "external_doi_count": external_dois,
                "orcid_present": bool(orcid),
            },
        },
        "overall_conformance": (
            "full" if all([layer_1_present, layer_2_present, layer_4_present, layer_5_present])
            else "partial" if any([layer_1_present, layer_2_present, layer_4_present, layer_5_present])
            else "measurement_only"
        ),
    }


# --- Wiki article assembly ------------------------------------------------


def build_wiki_article(deposit: dict, text: str, concepts: list[dict]) -> str:
    """RETIRED 2026-08-05 by MANUS ruling. Raises rather than generating.

    This function used to template a wiki article out of the deposit's OWN
    METADATA — title, word count, content type, creator, date, AXN, semantic
    family, then the first two sentences of the description. It produced text
    of the form:

        "TITLE" is a 2,727-word theoretical paper by Sharks, Lee, dated
        2026-07-29. It is registered as AXN:05A6 (deposit #1420) in the
        Crimson Hexagonal Archive under the UNCLASSIFIED semantic family.

    That is a reverse-grep of the record, not an article about the work. It
    said nothing a reader could not get from the record header, and it was
    WORSE THAN AN EMPTY FIELD: an empty wiki reads as absent and gets written;
    a templated one reads as covered and never does. The measurement on
    2026-08-05 showed what that cost — of deposits #1301-#1400, THREE carried
    a real article and ninety-three carried this template.

    THE STANDING RULE (MANUS, 2026-08-05): "there should not have been any
    automated wiki... there shouldn't be a way to deposit without writing the
    wiki." The wiki is written by the depositing agent, from the body, in
    session. For external transports the mint workflow draws its own API budget
    for authorship; for internal transport-D deposits the agent doing the
    depositing writes it directly, which does not fall under NO-DOUBLE-DRAW.

    Enforcement lives in three places, so that no path reaches a deposit
    without an article: deposit_pipeline.wiki_halt() blocks the pipeline,
    validate_deposit rejects a stub or an absent field, and this function
    refuses to manufacture one.
    """
    raise NotImplementedError(
        "build_wiki_article is RETIRED (MANUS ruling 2026-08-05). The wiki "
        "article must be WRITTEN from the deposit's body by the depositing "
        "agent — templating one out of the record's own metadata produces a "
        "reverse-grep that blocks the field from ever being authored. "
        "Write the article and set entry['wiki_article'] directly, or run "
        "scripts/deposit_pipeline.py, which halts at the authoring stage."
    )


def build_entities(deposit: dict, extraction: dict) -> tuple[list[dict], list[str]]:
    """Assemble the entities list and defines_concepts list.

    Follows the schema seen in existing registry entries:
      - base rows: created_by, is_type, belongs_to_family, is_part_of
      - heteronym reference rows for each heteronym name in text
      - minted_in rows for each extracted concept (with note field)
    """
    title = deposit.get("title", "")
    # keep the title short enough to match the existing convention
    title_short = title if len(title) <= 100 else title[:100]

    entities = [
        {
            "subject": title_short, "predicate": "created_by",
            "object": deposit.get("creator", ""),
            "type": "work", "evidence_status": "observed",
        },
        {
            "subject": title_short, "predicate": "is_type",
            "object": deposit.get("content_type", ""),
            "type": "work", "evidence_status": "observed",
        },
        {
            "subject": title_short, "predicate": "belongs_to_family",
            "object": deposit.get("family", "UNCLASSIFIED"),
            "type": "work", "evidence_status": "observed",
        },
        {
            "subject": title_short, "predicate": "is_part_of",
            "object": "Crimson Hexagonal Archive",
            "type": "work", "evidence_status": "observed",
        },
    ]

    # heteronym reference rows
    text_lower = deposit.get("description", "").lower()
    for h in HETERONYMS:
        if h.lower() in text_lower or h == deposit.get("creator"):
            if h != deposit.get("creator"):
                entities.append({
                    "subject": title_short, "predicate": "references",
                    "object": h, "type": "heteronym",
                    "evidence_status": "observed",
                })

    # concept minted_in rows
    defines_concepts: list[str] = []
    for c in extraction.get("concepts", []):
        cname = (c.get("name") or "").strip()
        if not cname:
            continue
        entities.append({
            "subject": cname,
            "predicate": "minted_in",
            "object": title_short,
            "type": "concept",
            "evidence_status": "observed",
            "note": (c.get("note") or c.get("context_quote") or "")[:400],
        })
        if cname not in defines_concepts:
            defines_concepts.append(cname)

    return entities, defines_concepts


def build_references_concepts(text: str) -> tuple[list[str], int]:
    """Lexical scan against the existing entity-index for known concepts.

    Cheap: no LLM. Just checks which existing archive concepts appear
    verbatim in this deposit's text.
    """
    if not ENTITY_INDEX.exists():
        return [], 0
    try:
        with open(ENTITY_INDEX) as f:
            idx = json.load(f)
    except (json.JSONDecodeError, OSError):
        return [], 0
    concepts = idx.get("concepts", {})
    body = _text_body_only(text)
    # Only consider concepts >=6 chars to avoid noise
    found = []
    for name in concepts:
        if len(name) < 6:
            continue
        # word-boundary match, case sensitive to avoid false positives
        pattern = r"\b" + re.escape(name) + r"\b"
        if re.search(pattern, body):
            found.append(name)
    return found, len(found)


# --- Cross-reference backlinks --------------------------------------------


def update_backlinks(deposit: dict, reg: dict, extraction: dict) -> int:
    """For each cha_cross_reference, add a cited_by entry on the referenced deposit.

    Returns number of deposits updated.
    """
    updated = 0
    my_axn = deposit.get("axn", "")
    my_number = deposit.get("deposit_number")
    citing_stub = {"deposit": my_number, "axn": my_axn}

    for xref in extraction.get("cha_cross_references", []):
        target = xref.get("referenced_axn_or_title", "").strip()
        if not target:
            continue
        # try AXN match first
        target_dep = None
        m = re.match(r"AXN:([0-9A-Fa-f]{2,4})", target)
        if m:
            target_hex = m.group(1).upper().zfill(4)
            for d in reg["deposits"]:
                if d.get("hex", "").upper() == target_hex:
                    target_dep = d
                    break
        # try title match as fallback
        if target_dep is None:
            target_lower = target.lower().strip()
            for d in reg["deposits"]:
                if d.get("deposit_number") == my_number:
                    continue
                d_title = d.get("title", "").lower()
                # substantial substring match
                if len(target_lower) > 15 and target_lower[:60] in d_title:
                    target_dep = d
                    break
        if target_dep is None:
            continue
        # append to cited_by
        cited_by = target_dep.setdefault("cited_by", [])
        if not any(c.get("deposit") == my_number for c in cited_by):
            cited_by.append(citing_stub)
            updated += 1
    return updated


# --- External metadata sidecar (fresh deposits, not recovery) --------------


def write_external_metadata_sidecar(
    deposit: dict, wikidata_resolved: list[dict],
    openalex: dict, datacite: dict, extraction: dict,
) -> Path:
    """Write per-deposit external metadata sidecar."""
    EXTERNAL_METADATA_DIR.mkdir(parents=True, exist_ok=True)
    path = EXTERNAL_METADATA_DIR / f"AXN-{deposit['hex']}.json"

    sidecar = {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "axn": deposit.get("axn"),
        "deposit_number": deposit.get("deposit_number"),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "schema_version": "2.0",
        "purpose": (
            "Per-deposit external-metadata sidecar for a fresh alexanarch "
            "deposit. Contains OpenAlex work IDs for the deposit itself and "
            "for its cited works; Wikidata QIDs for external entities named "
            "in the deposit; DataCite severance status for cited DOIs. "
            "Complements the registry.json entry, which holds the core "
            "concepts/citations/entities. Generated by enrich_deposit.py."
        ),
        "openalex": {
            "deposit_work_matches": openalex.get("openalex_ids_for_deposit", []),
            "cited_work_ids_by_citation_index": openalex.get("openalex_ids_for_citations", {}),
        },
        "wikidata": {
            "resolved_entities": [
                {
                    "name": c.get("name"),
                    "qid": c.get("wikidata_qid") or c.get("wikidata_qid_candidate"),
                    "label": c.get("wikidata_label") or c.get("wikidata_label_candidate"),
                    "description": (
                        c.get("wikidata_description") or c.get("wikidata_description_candidate", "")
                    ),
                    "url": c.get("wikidata_url", ""),
                    "resolution": c.get("resolution"),
                }
                for c in wikidata_resolved
                if c.get("resolution") in ("confident", "tentative")
            ],
        },
        "datacite_severance": {
            "live_dois": datacite.get("live_dois", []),
            "severed_dois": datacite.get("severed_dois", []),
            "unchecked_dois": datacite.get("unchecked", []),
        },
        "citations_summary": {
            "total": len(extraction.get("citations", [])),
            "by_type": _count_by_field(extraction.get("citations", []), "type"),
        },
    }
    path.write_text(json.dumps(sidecar, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return path


def _count_by_field(items: list[dict], field: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for i in items:
        k = i.get(field, "unknown") or "unknown"
        counts[k] = counts.get(k, 0) + 1
    return counts


# --- Main orchestration ---------------------------------------------------


def enrich(
    deposit_number: int, *,
    do_extract: bool = True,
    do_wikidata: bool = True,
    do_openalex: bool = True,
    do_datacite: bool = True,
    do_spxi: bool = True,
    do_backlinks: bool = True,
    api_key: str | None = None,
    dry_run: bool = False,
) -> dict:
    """Orchestrate enrichment. Returns receipt dict summarizing actions taken."""
    reg = _load_registry()
    deposit = _find_deposit(reg, deposit_number)
    text = _load_text(deposit)
    if not text:
        raise RuntimeError(f"deposit #{deposit_number} has no text file to enrich")

    receipt: dict[str, Any] = {
        "deposit_number": deposit_number,
        "axn": deposit.get("axn"),
        "hex": deposit.get("hex"),
        "title": deposit.get("title", "")[:120],
        "run_at": datetime.now(timezone.utc).isoformat(),
        "steps": {},
    }

    extraction: dict = {
        "concepts": [], "citations": [],
        "wikidata_candidates": [], "cha_cross_references": [],
    }

    # step 1: LLM extraction
    if do_extract:
        if not api_key:
            raise RuntimeError("ANTHROPIC_API_KEY required for --extract step")
        try:
            extraction = extract_via_llm(deposit, text, api_key=api_key)
            receipt["steps"]["extract"] = {
                "concepts": len(extraction["concepts"]),
                "citations": len(extraction["citations"]),
                "wikidata_candidates": len(extraction["wikidata_candidates"]),
                "cha_cross_references": len(extraction["cha_cross_references"]),
            }
        except Exception as e:  # noqa: BLE001
            import traceback
            tb = traceback.format_exc()
            _log(f"ERROR in extract step: {type(e).__name__}: {e}")
            _log(tb)
            receipt["steps"]["extract"] = {
                "error": str(e),
                "error_type": type(e).__name__,
                "traceback_tail": tb.splitlines()[-15:],
            }
    else:
        # load prior extraction from deposit if present
        extraction["citations"] = deposit.get("citations") or []
        extraction["cha_cross_references"] = deposit.get("cha_cross_references") or []
        # concepts must be re-derived from entities
        extraction["concepts"] = [
            {"name": e["subject"], "note": e.get("note", "")}
            for e in (deposit.get("entities") or [])
            if e.get("predicate") == "minted_in"
        ]
        extraction["wikidata_candidates"] = deposit.get("wikidata_candidates") or []

    # step 2: Wikidata resolution
    wikidata_resolved: list[dict] = []
    if do_wikidata and extraction["wikidata_candidates"]:
        try:
            wikidata_resolved = resolve_wikidata(extraction["wikidata_candidates"])
            confident = sum(1 for c in wikidata_resolved if c.get("resolution") == "confident")
            receipt["steps"]["wikidata"] = {
                "candidates": len(wikidata_resolved),
                "confident_qids": confident,
                "tentative_qids": sum(
                    1 for c in wikidata_resolved if c.get("resolution") == "tentative"
                ),
            }
        except Exception as e:  # noqa: BLE001
            import traceback
            _log(f"ERROR in wikidata step: {type(e).__name__}: {e}")
            receipt["steps"]["wikidata"] = {
                "error": str(e), "error_type": type(e).__name__,
                "traceback_tail": traceback.format_exc().splitlines()[-10:],
            }
            wikidata_resolved = deposit.get("wikidata_candidates") or []
    else:
        wikidata_resolved = deposit.get("wikidata_candidates") or []
        receipt["steps"]["wikidata"] = {"skipped": True}

    # step 3: OpenAlex enrichment
    openalex_result: dict = {"openalex_ids_for_deposit": [], "openalex_ids_for_citations": {}}
    if do_openalex:
        try:
            openalex_result = fetch_openalex(deposit, extraction["citations"])
            receipt["steps"]["openalex"] = {
                "deposit_matches": len(openalex_result["openalex_ids_for_deposit"]),
                "citation_matches": len(openalex_result["openalex_ids_for_citations"]),
            }
        except Exception as e:  # noqa: BLE001
            import traceback
            _log(f"ERROR in openalex step: {type(e).__name__}: {e}")
            receipt["steps"]["openalex"] = {
                "error": str(e), "error_type": type(e).__name__,
                "traceback_tail": traceback.format_exc().splitlines()[-10:],
            }
    else:
        receipt["steps"]["openalex"] = {"skipped": True}

    # step 4: DataCite severance
    datacite_result: dict = {"live_dois": [], "severed_dois": [], "unchecked": []}
    if do_datacite:
        try:
            datacite_result = check_datacite_severance(extraction["citations"])
            receipt["steps"]["datacite"] = {
                "live": len(datacite_result["live_dois"]),
                "severed": len(datacite_result["severed_dois"]),
            }
        except Exception as e:  # noqa: BLE001
            import traceback
            _log(f"ERROR in datacite step: {type(e).__name__}: {e}")
            receipt["steps"]["datacite"] = {
                "error": str(e), "error_type": type(e).__name__,
                "traceback_tail": traceback.format_exc().splitlines()[-10:],
            }
    else:
        receipt["steps"]["datacite"] = {"skipped": True}

    # step 5: SPXI validation (pure computation, no network)
    spxi_audit: dict = {}
    if do_spxi:
        try:
            spxi_audit = validate_spxi(deposit, text)
            receipt["steps"]["spxi"] = {
                "conformance": spxi_audit.get("overall_conformance"),
                "canonical_hash": spxi_audit["layers"]["layer_3_content_hash"]["canonical_hash"],
            }
        except Exception as e:  # noqa: BLE001
            import traceback
            _log(f"ERROR in spxi step: {type(e).__name__}: {e}")
            receipt["steps"]["spxi"] = {
                "error": str(e), "error_type": type(e).__name__,
                "traceback_tail": traceback.format_exc().splitlines()[-10:],
            }
    else:
        receipt["steps"]["spxi"] = {"skipped": True}

    # step 6: assemble registry fields (pure computation)
    try:
        entities, defines_concepts = build_entities(deposit, extraction)
        references_concepts, references_count = build_references_concepts(text)
        # WIKI AUTHORSHIP (MANUS ruling 2026-08-05): enrichment NEVER manufactures
        # a wiki article. It preserves one that has been written and reports the
        # absence of one that has not. The retired generator templated the
        # record's own metadata back at itself, which read as coverage and so
        # prevented the field from ever being authored — worse than empty.
        wiki_article = str(deposit.get("wiki_article") or "").strip() or None
        if wiki_article is None:
            _log("WIKI ABSENT: no article has been written for this deposit. "
                 "Enrichment does not generate one. Write it from the body and "
                 "set wiki_article, or run scripts/deposit_pipeline.py, which "
                 "halts at the authoring stage until the article exists.")
            receipt.setdefault("warnings", []).append("wiki_article absent — authorship required")
    except Exception as e:  # noqa: BLE001
        import traceback
        _log(f"ERROR in assemble step: {type(e).__name__}: {e}")
        _log(traceback.format_exc())
        receipt["steps"]["assemble"] = {
            "error": str(e), "error_type": type(e).__name__,
            "traceback_tail": traceback.format_exc().splitlines()[-15:],
        }
        entities, defines_concepts = [], []
        references_concepts, references_count = [], 0
        wiki_article = None

    # step 7: apply to deposit
    if not dry_run:
        # Provenance of the enrichment itself (operator 2027-01-01 23:00 EST: "lets address all eight"): what this step
        # writes about a deposit is machine-generated metadata, not the archive's assertion and not the depositor's.
        deposit["enrichment_provenance"] = {
            "generated_by": f"scripts/enrich_deposit.py ({CLAUDE_MODEL})" if os.environ.get("ANTHROPIC_API_KEY") else "scripts/enrich_deposit.py (non-LLM path)",
            "fields": ["wiki_article", "entities", "defines_concepts", "references_concepts", "citations", "cha_cross_references"],
            "standing": "machine-generated metadata about the deposit; not an assertion of the archive or of the depositor",
        }
        deposit["wiki_article"] = wiki_article
        deposit["entities"] = entities
        deposit["defines_concepts"] = defines_concepts
        deposit["references_concepts"] = references_concepts
        deposit["references_concept_count"] = references_count
        deposit["citations"] = extraction["citations"]
        deposit["wikidata_candidates"] = wikidata_resolved
        deposit["cha_cross_references"] = extraction["cha_cross_references"]
        if openalex_result["openalex_ids_for_deposit"]:
            deposit["openalex_ids"] = openalex_result["openalex_ids_for_deposit"]
        if datacite_result["severed_dois"] and not datacite_result["live_dois"]:
            deposit["datacite_severance"] = "severed"
        elif datacite_result["severed_dois"]:
            deposit["datacite_severance"] = "mixed"
        elif datacite_result["live_dois"]:
            deposit["datacite_severance"] = "intact"
        if spxi_audit:
            deposit["spxi_audit"] = spxi_audit
        # sidecar path (external metadata) — wrapped because file I/O
        try:
            sidecar_path = write_external_metadata_sidecar(
                deposit, wikidata_resolved, openalex_result, datacite_result, extraction,
            )
            deposit["external_metadata_path"] = f"/{sidecar_path.relative_to(REPO_ROOT)}"
        except Exception as e:  # noqa: BLE001
            import traceback
            _log(f"ERROR in sidecar step: {type(e).__name__}: {e}")
            receipt["steps"]["sidecar"] = {
                "error": str(e), "error_type": type(e).__name__,
                "traceback_tail": traceback.format_exc().splitlines()[-10:],
            }

    # step 8: backlinks
    backlinks_updated = 0
    if do_backlinks and not dry_run:
        try:
            backlinks_updated = update_backlinks(deposit, reg, extraction)
            receipt["steps"]["backlinks"] = {"deposits_backlinked": backlinks_updated}
        except Exception as e:  # noqa: BLE001
            import traceback
            _log(f"ERROR in backlinks step: {type(e).__name__}: {e}")
            receipt["steps"]["backlinks"] = {
                "error": str(e), "error_type": type(e).__name__,
                "traceback_tail": traceback.format_exc().splitlines()[-10:],
            }
    else:
        receipt["steps"]["backlinks"] = {"skipped": True}

    # step 9: save registry (ALWAYS reached if we got past step 1 load)
    if not dry_run:
        try:
            _save_registry(reg)
            _log(f"saved registry with enrichment for AXN:{deposit['hex']} (#{deposit_number})")
            receipt["steps"]["save"] = {"ok": True}
        except Exception as e:  # noqa: BLE001
            import traceback
            _log(f"ERROR saving registry: {type(e).__name__}: {e}")
            receipt["steps"]["save"] = {
                "error": str(e), "error_type": type(e).__name__,
                "traceback_tail": traceback.format_exc().splitlines()[-10:],
            }
    else:
        _log(f"DRY RUN: would have enriched AXN:{deposit['hex']} (#{deposit_number})")

    return receipt


# --- CLI ------------------------------------------------------------------


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--deposit-number", type=int, required=True)
    p.add_argument("--all", action="store_true", help="Run all enrichment steps")
    p.add_argument("--extract", action="store_true", help="LLM concept/citation extraction")
    p.add_argument("--wikidata", action="store_true")
    p.add_argument("--openalex", action="store_true")
    p.add_argument("--datacite", action="store_true")
    p.add_argument("--spxi", action="store_true")
    p.add_argument("--backlinks", action="store_true")
    p.add_argument("--dry-run", action="store_true", help="Compute but don't write")
    p.add_argument("--receipt-path", type=str, default=None, help="Write receipt JSON here")
    args = p.parse_args()

    do_all = args.all or not any([
        args.extract, args.wikidata, args.openalex, args.datacite,
        args.spxi, args.backlinks,
    ])

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    do_extract = do_all or args.extract

    if do_extract and not api_key:
        _log(
            "ERROR: ANTHROPIC_API_KEY not set. Extraction requires it. "
            "Set the env var or pass individual --spxi/--openalex/--wikidata "
            "steps that don't need Claude."
        )
        return 1

    try:
        receipt = enrich(
            args.deposit_number,
            do_extract=do_extract,
            do_wikidata=do_all or args.wikidata,
            do_openalex=do_all or args.openalex,
            do_datacite=do_all or args.datacite,
            do_spxi=do_all or args.spxi,
            do_backlinks=do_all or args.backlinks,
            api_key=api_key,
            dry_run=args.dry_run,
        )
    except Exception as e:  # noqa: BLE001
        import traceback
        tb = traceback.format_exc()
        _log(f"FATAL: {type(e).__name__}: {e}")
        _log(tb)
        # Write a minimal receipt so the debug info survives — otherwise
        # the workflow shows step-success (courtesy of `|| echo ...`) and
        # we lose all trace of why enrichment produced nothing.
        if args.receipt_path:
            Path(args.receipt_path).write_text(json.dumps({
                "deposit_number": args.deposit_number,
                "run_at": datetime.now(timezone.utc).isoformat(),
                "fatal": {
                    "error": str(e),
                    "error_type": type(e).__name__,
                    "traceback_tail": tb.splitlines()[-20:],
                },
            }, indent=2) + "\n")
        return 2

    if args.receipt_path:
        Path(args.receipt_path).write_text(json.dumps(receipt, indent=2) + "\n")

    print(json.dumps(receipt, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
