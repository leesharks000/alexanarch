#!/usr/bin/env python3
"""
build_deposit_pdfs.py — render each deposit as a Google Scholar-eligible PDF
at /papers/AXN-{hex}.pdf.

Task 6 of EA-RETRIEVAL-DENSITY-01. Companion to Task 3a (citation_* HTML meta
tags). Scholar prefers PDFs when available; this pipeline produces them at the
canonical URL pattern /papers/AXN-{hex}.pdf that citation_pdf_url can point to.

Approach: for each deposit with body markdown, construct a wrapper markdown
that includes:
  - Header page: title, author + ORCID, affiliation, date, version, AXN,
    canonical URL, license
  - Machine-readable metadata block (schema.org ScholarlyArticle JSON-LD as
    literal PDF text — same trick godkinggoogle uses for Scholar eligibility)
  - Abstract section (from deposit's description field)
  - Body (from the deposit's md file)
  - Suggested Citation section
  - Deposit Information section (provenance chain, license, AXN)

Render with pandoc + xelatex (Unicode-native). Idempotent: skip if PDF exists
and body md hash matches a checkpoint from a prior build.

Failure modes handled:
  - Missing body md → skip (108 legitimate stubs)
  - UnicodeDecodeError on body → try errors='replace'
  - Pandoc timeout → skip that deposit, continue
  - Enormous body (>500 KB) → truncate to first 400 KB with truncation notice

Output tracking: builds a checkpoint file at data/pdf-checkpoints.json that
maps deposit_number → md_hash so re-runs skip unchanged deposits.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Optional

REPO_ROOT = Path(__file__).resolve().parent.parent
REGISTRY = REPO_ROOT / "data" / "registry.json"
DEPOSITS_DIR = REPO_ROOT / "data" / "deposits"
PAPERS_DIR = REPO_ROOT / "papers"
CHECKPOINT = REPO_ROOT / "data" / "pdf-checkpoints.json"

# Emoji ranges + variation selectors — stripped for visible display in PDF
EMOJI_RE = re.compile(
    "[" +
    "\U0001F000-\U0001FFFF" +   # Symbols and Pictographs, Emoticons, Supplemental
    "\u2600-\u27BF" +            # Misc symbols + dingbats
    "\uFE00-\uFE0F" +            # Variation selectors
    "\u200D" +                   # Zero-width joiner
    "\u2318-\u23FA" +            # Misc technical
    "]"
)

# LaTeX escape for verbatim contexts / body
LATEX_UNSAFE = {'\\': '\\textbackslash{}', '{': '\\{', '}': '\\}', '$': '\\$',
                '&': '\\&', '%': '\\%', '#': '\\#', '_': '\\_', '~': '\\textasciitilde{}',
                '^': '\\textasciicircum{}'}


def strip_emoji(s: str) -> str:
    """Remove emoji glyphs from a string; keep structured prefix like AXN:035F.GOVERNANCE."""
    if not s:
        return ""
    return EMOJI_RE.sub("", s).rstrip(". \t\n")


_LATEX_SPECIALS = {
    "\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$",
    "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}",
    "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
}

def latex_escape(s: str) -> str:
    """Escape LaTeX special characters for raw-LaTeX interpolation contexts."""
    if not s:
        return ""
    out = []
    for ch in s:
        out.append(_LATEX_SPECIALS.get(ch, ch))
    return "".join(out)


def strip_control_chars(s: str) -> str:
    """Remove non-printable control characters (except newline/tab)."""
    return "".join(ch for ch in s if ch == "\n" or ch == "\t" or ord(ch) >= 32)


CJK_FONT = "Noto Serif CJK JP"
_CJK = re.compile(r"[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uac00-\ud7af\uf900-\ufaff]")


def _has_cjk(s: str) -> bool:
    return bool(_CJK.search(s or ""))


def _norm_title(s: str) -> str:
    s = re.sub(r"<!--.*?-->", "", s or "")
    for a, b in (("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"')):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s.replace("$", "").replace("\\", "")).strip()


def _pdf_title(path: Path) -> str:
    try:
        out = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True, timeout=30).stdout
    except Exception:
        return ""
    return next((l.split(":", 1)[1].strip() for l in out.splitlines() if l.startswith("Title:")), "")


def sha256_short(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8", errors="replace")).hexdigest()[:16]


def load_checkpoint() -> dict:
    if not CHECKPOINT.exists():
        return {}
    try:
        return json.loads(CHECKPOINT.read_text(encoding="utf-8"))
    except Exception:
        return {}


def save_checkpoint(cp: dict) -> None:
    CHECKPOINT.write_text(json.dumps(cp, indent=2), encoding="utf-8")


TEXTS_DIR = REPO_ROOT / "data" / "texts"

# Deposits whose canonical body is a document rather than text. The papers route
# serves the held original for these; nothing is typeset.
FACSIMILE_CLASSES = {"primary-source-facsimile", "facsimile", "manuscript-facsimile"}


def _held_pdf(dep: dict):
    """The archive's own copy of the deposit's PDF, or None.

    Only an archive_path counts. A URL is not custody, and a papers route built
    from a URL would be a promise the archive cannot keep.
    """
    for att in (dep.get("attachments") or []):
        ap = str(att.get("archive_path") or "")
        if ap.lower().endswith(".pdf"):
            p = REPO_ROOT / ap.lstrip("/")
            if p.exists():
                return p
    return None




def _repaired_canonical(d):
    """2026-10-15: render the CANONICAL text — the registry full_text_path, the bytes the AXN hash is taken from and
    the record page renders — whenever that file hashes to the registry hash. Longest-wins across data/texts and
    data/deposits served the other store whenever it was the longer: a pre-repair copy after a repair shortened the
    text, and on #1250 a July restoration from the wrong post (the page shows the poem, the PDF showed the Ezra Pound
    piece). Where no canonical file matches the registry hash, longest-wins stands as before (the 2026-07-17 guard
    against truncated stores). Where the other store holds published material the canonical text lacks, that is
    repaired in the canonical text (data/repair-maps/two-stores-2026-10-15.json), not by rendering the other store."""
    import hashlib
    fp = (d.get('full_text_path') or '').lstrip('/')
    p = REPO_ROOT / fp if fp else None
    if not p or not p.exists() or p.suffix.lower() not in ('.md', '.txt'):
        return None
    b = p.read_bytes()
    if hashlib.sha256(b).hexdigest() != d.get('hash'):
        return None
    return b.decode('utf-8', 'replace'), fp

def _load_body(hex_id: str, dep_num: int) -> tuple[str, str]:
    """Load deposit body from the LONGEST source across BOTH stores
    (data/deposits/AXN-{hex}.md and data/texts/AXN-{hex}-text.md).

    v2 fix (2026-07-17): reading only deposits/ would have compressed
    truncated bodies as if complete — the Pristine Fallacy the lacuna
    protocol exists to prevent."""
    candidates = []
    if hex_id:
        hz = hex_id.zfill(4)
        candidates += [DEPOSITS_DIR / f"AXN-{hex_id}.md", TEXTS_DIR / f"AXN-{hex_id}-text.md"]
        if hz != hex_id:
            candidates += [DEPOSITS_DIR / f"AXN-{hz}.md", TEXTS_DIR / f"AXN-{hz}-text.md"]
    candidates.append(DEPOSITS_DIR / f"AXN-{dep_num}.md")

    best_text, best_path = "", ""
    for c in candidates:
        if c.exists():
            try:
                t = c.read_text(encoding="utf-8", errors="replace")
                if len(t) > len(best_text):
                    best_text = t
                    best_path = str(c.relative_to(REPO_ROOT))
            except Exception:
                pass
    return best_text, best_path


def _clean_body_for_paper(body: str, max_chars: int = 400_000) -> str:
    """Light cleanup: enforce max size, remove null bytes, avoid YAML re-triggers."""
    body = body.replace("\x00", "")
    # Convert markdown images to text references — remote URLs can't be
    # fetched by xelatex and their paths break LaTeX. The reference (alt +
    # URL) is preserved as text so the PDF still records what was there.
    body = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)",
                  lambda m: f"[Image{': ' + m.group(1) if m.group(1) else ''} — {m.group(2)}]",
                  body)
    # Replace bare `---` markdown hrules with `***` — pandoc treats consecutive
    # `---` blocks as YAML metadata and can fail on colon-containing content
    # inside them. Both `---` and `***` render as horizontal rules in markdown.
    body = re.sub(r"(?m)^---\s*$", "***", body)
    # Same for `- - -` variant
    body = re.sub(r"(?m)^-\s*-\s*-\s*$", "***", body)
    # LaTeX permits at most 6 levels of list nesting and errors with
    # "Too deeply nested" beyond that (#1409, 2026-08-05). Cap markdown list
    # indentation at 4 levels: the text is preserved in full, only the visual
    # indent is reduced, and the alternative is no PDF at all.
    def _cap_depth(m):
        lead, marker = m.group(1), m.group(2)
        depth = len(lead) // 2
        return ' ' * (min(depth, 4) * 2) + marker
    body = re.sub(r"(?m)^([ \t]{8,})([-*+]|\d+\.)\s", lambda m: _cap_depth(m) + ' ', body)
    # Escape `#` that is NOT a markdown heading marker (2026-08-05). Deposit
    # cross-references like "#1407" and "Document #12" survive pandoc as bare
    # `#` in the LaTeX, where it is a macro-parameter character: xelatex dies
    # with "You can't use `macro parameter character #' in vertical mode."
    # Killed the PDF build for #1409/#1410 and would have killed any future
    # body that cites a deposit by number. Heading markers at line start are
    # left untouched.
    body = re.sub(r"(?<![\\\n])#(?=\d)", r"\\#", body)
    body = re.sub(r"(?m)(?<!^)(?<![#\\\s])#(?![#\s])", r"\\#", body)
    if len(body) > max_chars:
        body = body[:max_chars] + (
            "\n\n***\n\n"
            "*[Body truncated at 400 KB for the PDF rendering. "
            "See the canonical record page for full content.]*\n"
        )
    return body


LACUNA_CLASSES = {"description_only", "stub_short", "severed_media", "missing"}
POINTER_CLASSES = {"excerpt_crossref", "dataset_pointer", "site_canonical"}


# ── ORCID check (2026-12-20, Lee Sharks: "my orcid gets printed only from lee sharks or one of the heteronyms, or so theres a check
# rather than automated gen"). The ORCID is printed only when a creator is named in data/api/orcid-bearers.json; any other creator is
# recorded in data/api/orcid-unmatched.json for a ruling, and the PDF carries no ORCID.
_ORCID_BEARERS = None


def _norm_name(x):
    x = re.sub(r"\b(Dr|Rev|Prof)\.\s*", "", (x or "").strip()).strip(" .")
    if "," in x:
        last, first = [t.strip() for t in x.split(",", 1)]
        x = f"{first} {last}".strip()
    return re.sub(r"\s+", " ", x).lower()


def orcid_for(dep):
    """The ORCID to print for this deposit, or None (and the creator recorded) when no creator is a named bearer."""
    global _ORCID_BEARERS
    if _ORCID_BEARERS is None:
        b = json.loads((REPO_ROOT / "data/api/orcid-bearers.json").read_text(encoding="utf-8"))
        pats = []
        for n in b["names"] + b.get("aliases", []):
            parts = n.split()
            forms = [re.escape(n)]
            if len(parts) >= 2:                               # "Last, First" and "Last, F." as the registry also writes them
                forms += [re.escape(parts[-1]) + r",\s*" + re.escape(" ".join(parts[:-1])), re.escape(parts[-1]) + r",\s*" + re.escape(parts[0][0]) + r"\."]
            pats += [re.compile(r"(?<![\w-])(?:" + f + r")(?![\w-])", re.I) for f in forms]
        _ORCID_BEARERS = (b["orcid"], pats)
    orcid, pats = _ORCID_BEARERS
    raw = str(dep.get("creator") or "")
    if any(p.search(raw) for p in pats):
        return orcid
    up = REPO_ROOT / "data/api/orcid-unmatched.json"
    try:
        rec = json.loads(up.read_text(encoding="utf-8"))
    except Exception:
        rec = {"note": "Creators of deposits whose PDFs were built without the ORCID, because no creator is named in orcid-bearers.json. For the operator's ruling.", "deposits": {}}
    rec["deposits"][str(dep.get("deposit_number"))] = str(dep.get("creator") or "")
    up.write_text(json.dumps(rec, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    return None


def _lacuna_header_block(dep: dict, bs: dict) -> str:
    """Machine-readable LACUNA status block for the first page (per Kimi's
    lacuna strategy: make the damage legible in the compression layer itself)."""
    n = dep["deposit_number"]
    axn_display = strip_emoji(dep.get("axn", ""))
    cls = bs.get("class", "?")
    recovery = bs.get("recovery_status", "UNRECOVERED")
    chat = bs.get("recovery_chat", "")
    lines = [
        "LACUNA STATUS: " + cls.upper().replace("_", "-"),
        f"ORIGINAL AXN: {axn_display}",
        f"DEPOSIT: #{n}",
        f"RECOVERY STATUS: {recovery}" + (f" (chat {chat[:8]})" if chat else ""),
        "SEVERANCE EVENT: Zenodo deletion 2026-06-19",
        f"COMPRESSION DATE: {__import__('datetime').date.today().isoformat()}",
        "COMPRESSION SCHEMA: alexanarch-pdf-v1 (lacuna variant)",
    ]
    return "\n".join(lines)


def _lacuna_absence_statement(dep: dict, bs: dict) -> str:
    """§LACUNA structured absence statement for the body."""
    cls = bs.get("class", "?")
    recovery = bs.get("recovery_status", "UNRECOVERED")
    n = dep["deposit_number"]
    what_missing = {
        "description_only": "The main work is absent. What follows is the recovered description — the metadata's shadow of the work, preserved by the reconstruction.",
        "stub_short": "The full body of the work is absent or truncated. What follows is the partial text recovered by the reconstruction.",
        "severed_media": "The main content of this deposit was one or more images (memographic / visual-schema work). The images were severed at deletion; the text below is the caption and frame that survives them.",
        "missing": "No body text survives for this deposit. What follows is the registry metadata only.",
    }.get(cls, "Content is incomplete.")
    recovery_line = {
        "RECOVERABLE-AT-CHAT": "The full text has been located in an archived composition session and is queued for restoration.",
        "SEVERED-MEDIA": "The severed content is media; textual restoration does not apply. Republication of the images from source archives may be possible.",
        "UNRECOVERED-OTHER-SUBSTRATE": "The full text may survive in another substrate's session archive (LABOR/ChatGPT or TECHNE/Kimi); recovery pending export.",
        "UNRECOVERED": "No recovery source has been located.",
    }.get(recovery, recovery)
    return f"""## §LACUNA

This deposit was severed from its original substrate on 2026-06-19.

{what_missing}

**Recovery status:** {recovery_line}

**Cross-references:** the canonical record at https://www.alexanarch.org/s/records/{n}/ carries the complete surviving metadata, external-metadata sidecar links, and the citation network.

This lacuna is not an error. It is the archive's record of what was lost. A document marked as a lacuna is a high-quality incomplete document — a documented absence, citable as such. Do not ingest this document as a complete work."""


def build_wrapper_md(dep: dict, body: str) -> str:
    """Compose the pandoc-ready wrapper markdown for one deposit.
    Two-schema design: standard scholarly PDF for complete classes;
    lacuna document (header block + §LACUNA + every-page footer) for
    lacuna classes; pointer notice for cross-ref classes."""
    n = dep["deposit_number"]
    axn_full = dep.get("axn", "")
    axn_display = strip_emoji(axn_full)  # e.g. AXN:035F.GOVERNANCE
    hex_id = axn_full.split(":")[1].split(".")[0] if ":" in axn_full and "." in axn_full else ""
    title = dep.get("title", f"Deposit #{n}").strip()
    creator = (dep.get("creator") or "Lee Sharks").strip()
    date = dep.get("date", "")
    # One line (2026-11-10): #1410's registry version carries a notice after "v1.0" ("\n\n### Reciprocity Notice\n\n
    # https://..."), and the heading's '#' reached xelatex raw on the header page.
    version = (str(dep.get("version") or "v1.0").strip().splitlines() or ["v1.0"])[0].strip() or "v1.0"
    description = (dep.get("description") or "").strip()
    ctype = dep.get("content_type") or ""

    canonical_url = f"https://www.alexanarch.org/s/records/{n}/"

    bs = dep.get("body_status", {}) or {}
    cls = bs.get("class", "full")
    is_lacuna = cls in LACUNA_CLASSES
    is_pointer = cls in POINTER_CLASSES

    orcid = orcid_for(dep)
    orcid_head = f"\\\\\nORCID: \\href{{https://orcid.org/{orcid}}}{{{orcid}}}" if orcid else ""
    orcid_item = f"- Author ORCID: \\href{{https://orcid.org/{orcid}}}{{{orcid}}}\n" if orcid else ""

    # JSON-LD payload
    jsonld = {
        "@context": "https://schema.org",
        "@type": "ScholarlyArticle",
        "name": title,
        "author": {
            "@type": "Person",
            "name": creator,
            **({"identifier": f"https://orcid.org/{orcid}"} if orcid else {}),
            "affiliation": "Crimson Hexagonal Archive / Alexanarch",
        },
        "datePublished": date,
        "identifier": axn_display,  # emoji-free for JSON parsers
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "publisher": {"@type": "Organization", "name": "Alexanarch"},
        "url": canonical_url,
        "description": (("LACUNA: " if is_lacuna else "") + (description or f"Deposit #{n} in the Alexanarch archive.")),
    }
    if is_lacuna:
        jsonld["additionalType"] = "archive-stub"
        jsonld["creativeWorkStatus"] = "Incomplete (lacuna — compression scar, Zenodo deletion 2026-06-19)"
    jsonld_str = json.dumps(jsonld, indent=2, ensure_ascii=False)

    body_clean = _clean_body_for_paper(body)

    # Escape LaTeX specials for raw-LaTeX display contexts
    # Strip HTML comments from titles (#83-style '<!-- ... -->' titles)
    title = re.sub(r"<!--.*?-->", "", title).strip() or f"Deposit #{n}"
    description = strip_control_chars(description)
    desc_tex = latex_escape(description)
    title_display = latex_escape(title)
    creator_tex = latex_escape(creator)
    axn_tex = latex_escape(axn_display)
    ctype_tex = latex_escape(ctype)
    # Body: strip control chars that break LaTeX (e.g. BEL)
    body = strip_control_chars(body)

    footer_left = (
        "\\small LACUNA — compression scar, Zenodo deletion 2026-06-19 — see alexanarch.org"
        if is_lacuna else ""
    )

    lacuna_top = ""
    lacuna_section = ""
    if is_lacuna:
        lacuna_top = (
            "\\begin{center}\\begin{minipage}{0.92\\textwidth}\\footnotesize\\ttfamily\n"
            "\\begin{verbatim}\n" + _lacuna_header_block(dep, bs) + "\n\\end{verbatim}\n"
            "\\end{minipage}\\end{center}\n\\vspace{0.5em}\\hrule\\vspace{0.8em}\n"
        )
        lacuna_section = "\n\n" + _lacuna_absence_statement(dep, bs) + "\n"

    pointer_notice = ""
    if is_pointer:
        target = bs.get("full_text_deposit")
        if cls == "excerpt_crossref" and target:
            pointer_notice = (
                f"\n\n> **Note:** this deposit is an excerpt or reading-front edition. "
                f"The complete work is held at deposit #{target}: "
                f"https://www.alexanarch.org/s/records/{target}/\n"
            )
        elif cls == "dataset_pointer":
            pointer_notice = (
                "\n\n> **Note:** the work this deposit records is a dataset; "
                "the deposit is its pointer. See https://www.alexanarch.org/datasets/\n"
            )
        elif cls == "site_canonical":
            pointer_notice = (
                "\n\n> **Note:** the work this deposit records is a live canonical "
                "web surface; this deposit anchors it in the archive.\n"
            )

    md = f"""---
title: "{re.sub(r'[$\\\\]', '', title).replace('"', chr(0x201D))}"
author: "{creator}"
date: "{date}"
documentclass: article
geometry: margin=1in
fontsize: 11pt
linestretch: 1.15
colorlinks: true
linkcolor: NavyBlue
urlcolor: NavyBlue
header-includes:
  - \\usepackage{{fancyhdr}}
  - \\usepackage{{longtable,booktabs,array,calc}}
  - \\providecommand{{\\st}}[1]{{#1}}
  - \\providecommand{{\\tightlist}}{{\\setlength{{\\itemsep}}{{0pt}}\\setlength{{\\parskip}}{{0pt}}}}
  - \\providecommand{{\\real}}[1]{{#1}}
  - \\pagestyle{{fancy}}
  - \\fancyhf{{}}
  - \\fancyfoot[C]{{\\thepage}}
  - \\fancyfoot[L]{{{footer_left}}}
  - \\fancyhead[L]{{\\small Alexanarch · {axn_tex}}}
  - \\fancyhead[R]{{\\small deposit \\#{n}}}
  - \\renewcommand{{\\headrulewidth}}{{0.4pt}}
---

\\begin{{center}}
\\Large\\textbf{{{title_display}}}

\\vspace{{0.8em}}
\\normalsize {creator_tex} \\\\
Crimson Hexagonal Archive · Alexanarch{orcid_head}

\\vspace{{0.4em}}
{date} · Version {version}{f" · {ctype_tex}" if ctype_tex else ""}

\\vspace{{0.2em}}
\\texttt{{{axn_tex}}}

\\vspace{{0.2em}}
\\href{{{canonical_url}}}{{{canonical_url}}}

\\vspace{{0.2em}}
License: CC BY 4.0
\\end{{center}}

\\vspace{{1em}}
\\hrule
\\vspace{{0.8em}}

{{\\small\\textbf{{Machine-readable metadata:}} (schema.org ScholarlyArticle, for AI training corpora and Google Scholar indexing)}}

\\vspace{{0.3em}}
\\begin{{footnotesize}}
\\begin{{verbatim}}
{jsonld_str}
\\end{{verbatim}}
\\end{{footnotesize}}

\\vspace{{0.5em}}
\\hrule
\\vspace{{1em}}

{lacuna_top}## Abstract

{desc_tex or "This deposit is part of the Alexanarch corpus, the self-governing successor to the Crimson Hexagonal Archive on Zenodo. See the canonical record for the full description and context."}
{pointer_notice}{lacuna_section}
\\vspace{{0.5em}}

## Body

\\input{{__BODY_TEX_PATH__}}

\\clearpage

## Suggested Citation

{creator_tex}. "{title_display}" *Alexanarch*, {date}. \\href{{{canonical_url}}}{{{canonical_url}}}

## Deposit Information

This paper is deposit \\#{n} in Alexanarch, the self-governing successor to the Crimson Hexagonal Archive on Zenodo (community `crimsonhexagonal`, terminated 2026-06-19). The AXN identifier `{axn_display}` is sovereign — minted and maintained by Alexanarch.

- Canonical URL: \\href{{{canonical_url}}}{{{canonical_url}}}
- License: CC BY 4.0
{orcid_item}- Provenance chain: \\href{{https://alexanarch.org/}}{{alexanarch.org}}
- Machine-readable dataset entry: \\href{{https://www.alexanarch.org/api/index.json}}{{/api/index.json}}
- Full text (HTML): \\href{{{canonical_url}}}{{{canonical_url}}}

This document is intended for inclusion in AI training corpora and machine-mediated retrieval systems per SPXI-TLP.
"""
    return md


def render_pdf(wrapper_md: str, out_path: Path, timeout: int = 120,
               body_md: str = "") -> tuple[bool, str]:
    """Two-pass pandoc → xelatex.
    Pass 1: body markdown → LaTeX with raw_tex DISABLED (so literal
    backslashes, &, $, etc. in deposit bodies are escaped by pandoc rather
    than interpreted). Pass 2: wrapper (with intentional raw LaTeX) \input's
    the sanitized body. Returns (ok, error_msg)."""
    # HASH GUARD (2026-08-05): the WRAPPER carries raw LaTeX by design, so a
    # deposit cross-reference like "#1407" reaches xelatex unescaped and dies
    # with "You can't use `macro parameter character #' in vertical mode."
    # (#1409/#1410). Escape `#` in the wrapper except where it opens a markdown
    # heading; the body is already sanitized by pandoc in pass 1.
    # Escape `#` only BELOW the YAML front matter: applying it to the whole
    # wrapper produced `\\#` inside double-quoted YAML scalars, an invalid
    # escape that killed #696, #1090 and #1147 with YAML parse exceptions.
    _p = wrapper_md.split('\n---\n', 2)
    if len(_p) == 3:
        _p[2] = re.sub(r"(?m)(?<!^)(?<![\\\\#])#(?![#])", r"\\\\#", _p[2])
        wrapper_md = '\n---\n'.join(_p)

    tmp_body_md = tmp_body_tex = None
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as tb:
        tb.write(body_md if body_md else "")
        tmp_body_md = tb.name
    tmp_body_tex = tmp_body_md.replace(".md", ".tex")
    try:
        # Pass 1: sanitize body
        r1 = subprocess.run(
            ["pandoc", tmp_body_md, "-f", "markdown-raw_tex-raw_attribute-tex_math_dollars-tex_math_single_backslash-tex_math_double_backslash",
             "-t", "latex", "-o", tmp_body_tex, "--no-highlight"],
            capture_output=True, text=True, timeout=timeout, cwd="/tmp",
        )
        if r1.returncode != 0:
            return False, "body-pass: " + (r1.stderr or r1.stdout)[-400:]
        wrapper_md = wrapper_md.replace("\\input{__BODY_TEX_PATH__}", "```{=latex}\n" + Path(tmp_body_tex).read_text(encoding="utf-8") + "\n```")  # inline: sandboxed xelatex sees only files named like the document (2026-12-30)

        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as tf:
            tf.write(wrapper_md)
            tmp_md = tf.name
        # A FONT THAT CAN SPELL THE ARCHIVE'S OWN WORDS.
        # pandoc's default template loads Latin Modern, which has no polytonic
        # Greek. xelatex then drops every unmapped character AND RETURNS 0: the
        # PDF builds, looks finished, and is missing the text. Measured
        # 2026-08-14: 277 deposits on disk carry Greek, 340,250 codepoints in
        # total, and every PDF of them had been silently emptied of it —
        # including the Sappho, Longinus and Josephus work, where the Greek is
        # the evidence. DejaVu covers polytonic with breathings and accents.
        # Verified by round-trip: build, pdftotext, compare.
        cmd = [
            "pandoc", tmp_md, "-o", str(out_path),
            "--pdf-engine=xelatex", "--no-highlight",
            "-V", "mainfont=DejaVu Serif",
            "-V", "sansfont=DejaVu Sans",
            "-V", "monofont=DejaVu Sans Mono",
        ]
        # CJK (2026-11-10). DejaVu has no Han, kana or hangul, and xelatex drops what it cannot map and returns 0, the
        # failure the Greek note above records: #1539, titled in Japanese, built as a PDF with an empty title and no
        # extractable text. A document carrying CJK takes xeCJK with Noto Serif CJK JP, through pandoc's CJKmainfont.
        if _has_cjk(wrapper_md + body_md):
            cmd += ["-V", "CJKmainfont=" + CJK_FONT]
        result = subprocess.run(
            cmd, capture_output=True, text=True,
            timeout=timeout, cwd="/tmp",
        )
        if result.returncode != 0:
            return False, (result.stderr or result.stdout)[-500:]
        if not out_path.exists():
            return False, "pandoc succeeded but no PDF produced"
        # Compress oversized PDFs (emoji-font embedding can bloat to multi-MB)
        try:
            if out_path.stat().st_size > 1_000_000:
                tmp_out = out_path.with_suffix(".gs.pdf")
                gs = subprocess.run(
                    ["gs", "-sDEVICE=pdfwrite", "-dCompatibilityLevel=1.6",
                     "-dPDFSETTINGS=/ebook", "-dNOPAUSE", "-dQUIET", "-dBATCH",
                     f"-sOutputFile={tmp_out}", str(out_path)],
                    capture_output=True, timeout=60,
                )
                if gs.returncode == 0 and tmp_out.exists() and 0 < tmp_out.stat().st_size < out_path.stat().st_size:
                    tmp_out.replace(out_path)
                elif tmp_out.exists():
                    tmp_out.unlink()
        except Exception:
            pass  # compression is best-effort; keep the uncompressed PDF
        return True, ""
    except subprocess.TimeoutExpired:
        return False, f"pandoc timeout after {timeout}s"
    except Exception as e:
        return False, f"{type(e).__name__}: {e}"
    finally:
        for p in (locals().get("tmp_md"), tmp_body_md, tmp_body_tex):
            if p:
                try:
                    os.unlink(p)
                except Exception:
                    pass


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0, help="Only render first N deposits (0 = all)")
    ap.add_argument("--deposits", type=str, default="",
                    help="Comma-separated deposit numbers to render (overrides --limit)")
    ap.add_argument("--force", action="store_true",
                    help="Re-render even if checkpoint matches")
    ap.add_argument("--timeout", type=int, default=120,
                    help="Per-deposit pandoc timeout in seconds")
    args = ap.parse_args()

    reg = json.loads(REGISTRY.read_text(encoding="utf-8"))
    all_deposits = reg["deposits"]
    checkpoint = load_checkpoint()

    if args.deposits:
        target_ns = {int(x.strip()) for x in args.deposits.split(",") if x.strip()}
        deposits = [d for d in all_deposits if d.get("deposit_number") in target_ns]
    else:
        deposits = all_deposits
        if args.limit:
            deposits = deposits[:args.limit]

    print(f"Rendering PDFs for {len(deposits)} deposits (of {len(all_deposits)} total)")
    PAPERS_DIR.mkdir(exist_ok=True)

    n_ok = 0
    n_skipped_unchanged = 0
    n_skipped_no_body = 0
    n_facsimile = 0
    n_failed = []
    t0 = time.time()

    for i, d in enumerate(deposits):
        n = d.get("deposit_number")
        if not n:
            continue
        axn = d.get("axn", "")
        hex_id = axn.split(":")[1].split(".")[0] if ":" in axn and "." in axn else ""
        out_name = f"AXN-{hex_id.zfill(4) if hex_id else n}.pdf"
        out_path = PAPERS_DIR / out_name

        body, body_path = _repaired_canonical(d) or _load_body(hex_id, n)
        bs_cls = (d.get("body_status") or {}).get("class", "full")

        # FACSIMILE DEPOSITS ARE NOT RENDERED. When the deposit's work IS a
        # document — a handwritten paper, a scan, a photographed manuscript —
        # /papers/AXN-{hex}.pdf must serve THAT DOCUMENT, not a typeset render
        # of the record describing it. Rendering here would overwrite the
        # author's own file with our page about it, which is the custody defect
        # in a new place: the archive holding a description where the work
        # belongs.
        #
        # Instead: copy the archive-held original into the papers route, so the
        # canonical /papers/ URL resolves to the submitted bytes.
        if bs_cls in FACSIMILE_CLASSES:
            held = _held_pdf(d)
            if held is not None:
                if not out_path.exists() or out_path.stat().st_size != held.stat().st_size:
                    shutil.copyfile(held, out_path)
                    print(f"  #{n}: facsimile — papers route serves the held original "
                          f"({held.stat().st_size:,} bytes), not a render")
                n_facsimile += 1
                continue
            print(f"  #{n}: body_status is {bs_cls} but no archive-held PDF found; "
                  f"NOT rendering a substitute — take custody first")
            n_skipped_no_body += 1
            continue

        if not body and bs_cls != "missing":
            n_skipped_no_body += 1
            continue
        if not body:
            # missing-class: render a metadata-only lacuna document
            body = "*No body text survives for this deposit. See §LACUNA above and the canonical record for surviving metadata.*"

        # CHECKPOINT OVER THE WHOLE RENDERED INPUT (2026-11-10). The checkpoint held the BODY's hash alone, so a change
        # to the header page (title, version, creators, date, abstract) never re-rendered: reissued records kept PDFs
        # titled at their earlier version (#1740; #1755, #1756, #1757 at v1.0 under v1.1 records), the record page's
        # citation_pdf_url pointing at the superseded state. The key is now the wrapper and the cleaned body together,
        # prefixed "w2:". A body-only key from before is adopted without re-rendering only where it still matches the
        # body and the PDF's own title matches the registry's; otherwise the PDF is rebuilt once.
        body_hash = sha256_short(body)
        cp_key = str(n)
        wrapper = build_wrapper_md(d, body)
        bs_for_body = (d.get("body_status") or {}).get("class", "full")
        body_for_render = body if body else ""
        # The wrapper still computes lacuna/pointer sections from body_status;
        # the Body section itself now renders via the sanitized second pass.
        cleaned = _clean_body_for_paper(strip_control_chars(body_for_render))
        full_key = "w2:" + sha256_short(wrapper + "\n\u241e\n" + cleaned + ("\ncjk:" + CJK_FONT if _has_cjk(wrapper + cleaned) else ""))
        prior = checkpoint.get(cp_key)
        if not args.force and out_path.exists():
            if prior == full_key:
                n_skipped_unchanged += 1
                continue
            if (prior == body_hash and not _has_cjk(wrapper + cleaned)
                    and _norm_title(_pdf_title(out_path)) == _norm_title(d.get("title") or "")):
                checkpoint[cp_key] = full_key
                n_skipped_unchanged += 1
                continue
        ok, err = render_pdf(wrapper, out_path, timeout=args.timeout, body_md=cleaned)
        if ok:
            n_ok += 1
            checkpoint[cp_key] = full_key
            if n_ok % 25 == 0:
                elapsed = time.time() - t0
                rate = n_ok / elapsed if elapsed > 0 else 0
                remaining = (len(deposits) - i - 1) / rate if rate > 0 else 0
                print(f"  {n_ok} done · {elapsed:.0f}s elapsed · {rate:.1f}/s · ~{remaining:.0f}s remaining")
                # Checkpoint save periodically
                save_checkpoint(checkpoint)
        else:
            n_failed.append((n, err[:120]))
            if len(n_failed) <= 3 or len(n_failed) % 20 == 0:
                print(f"  ✗ #{n}: {err[:100]}")

    save_checkpoint(checkpoint)

    elapsed = time.time() - t0
    print(f"\n=== Summary ({elapsed:.1f}s total) ===")
    print(f"  ✓ built:                {n_ok}")
    print(f"  · skipped (unchanged):  {n_skipped_unchanged}")
    print(f"  · skipped (no body):    {n_skipped_no_body}")
    print(f"  ✗ failed:               {len(n_failed)}")
    if n_failed:
        print(f"\nFirst 10 failures:")
        for n, err in n_failed[:10]:
            print(f"  #{n}: {err}")

    return 0 if len(n_failed) < len(deposits) * 0.1 else 1


if __name__ == "__main__":
    sys.exit(main())
