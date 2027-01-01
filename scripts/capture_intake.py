#!/usr/bin/env python3
"""capture_intake.py — THE INTAKE CONTRACT for the Capture Registry.

MANUS, 2026-08-13, setting the rule:

    "new captures require a minimum of transcript, date, and state / surface —
     logged in out, incognito not. checked against existing, exactly same
     semantic addresses (attending to quotes) go sub-captures of one address,
     novel addresses as new capture entries. from there, data extracted,
     generated, populated to schema same — analysis, observations, sources
     extraction; and locked in populating to render & machine-facing — those
     records appear the same every time."

Four stages, in order, each refusing to proceed on failure.


WHAT IS A CAPTURE — the rule this contract exists to enforce, stated first because
instances get it wrong repeatedly and the registry has already been rebuilt once over it.

  A CAPTURE IS AN ACT OF SOURCE ENGAGEMENT IN COMPOSITION.

  A surface reached for sources and composed something from them. That composed
  artefact, with its transcript, IS the capture. Without it there is nothing captured.

  A query you ran is not a capture.
  A search that returned only organic links is not a capture — no composition occurred.
  A surface that rendered no panel is not a capture — there is nothing to preserve.
  A refusal to search is not a capture AT A NEW ADDRESS.

  THE ONE EXCEPTION, AND IT IS NOT A LOOSENING:

  Once an address is IN the registry, subsequent NON-ENGAGEMENT at that address IS
  recorded, as a longitudinal observation. The null is meaningful because a baseline
  exists to make it meaningful: "composed from five sources in July, rendered no panel
  in September" is a measurement. "This string has never produced a panel" is not a
  capture and never was.

  So: engagement admits a NEW address. Non-engagement is recorded only as a LATER
  observation on an address engagement already admitted.

  RECORDED, NOT PREVENTED (operator, 2026-11-28 13:19: "weve already moved well beyond that rule, there are many seated
  transcripts that dont directly engage archive sources. now that is something the status of which should be recorded in
  metadata, not prevented."). From 2026-11-28 a draft at a new address whose transcript or ev field matches the non-engagement
  pattern is SEATED, and the match is recorded on the entry (notes.engagement: the words matched, their context, the draft's
  stated engagement_basis, breach where none is stated). The paragraphs above stand as the history of the rule.

  THE SIGNIFICANT NULL (operator, 2026-11-19 15:54: "we need to extend the rule to allow
  recording of specific nulls in the registry - these are *significant* nulls"; and "it
  should still require transcripts unless specifically marked null").

  A null MAY be admitted at a NEW address when it is SPECIFICALLY MARKED: the draft carries
  null_basis, stating what the surface did in place of composing (froze, refused, returned
  nothing, rendered no panel), the evidence it rests on, and the BASELINE that makes it
  significant — one or more engaged entries already in this registry for the same entity
  or work, named by slug and checked here. The baseline is what the September rule asked
  of a null; a significant null finds it at the entity, not the string. Only a marked null
  is exempt from the transcript; everything else still requires one. An unmarked null at a
  new address is refused exactly as before.

  THE OPERATOR'S REASON, recorded because it is the cost of getting this wrong: the
  registry was rebuilt once after non-captures accumulated in it, and hundreds of old
  threads had to be re-sorted because transcripts had not been preserved.

  1. ADMIT      minimum fields present, or the capture is not seated
  2. ROUTE      exact-string address match decides observation vs new record
  3. NORMALISE  the same derivations, computed the same way, every time
  4. EMIT       deterministic output — same input, byte-identical result

WHY EACH RULE EXISTS. Every one is a defect this registry actually sustained:

  transcript required   — 20 observations carried claims with no evidence at all.
  date required         — 5 carried the STRING "null" as a date, breaking every
                          longitudinal comparison silently.
  surface required      — 60 sat at UNRESOLVED and could not be re-run, compared
                          across surfaces, or counted by layer.
  auth required         — a blanket date rule assigned "signed in" to 161
                          observations and DESTROYED the corpus's only
                          authentication-controlled pair.
  exact-string address  — addr_id once keyed on (query, surface), so one query
                          captured on AI Overview and AI Mode became two records
                          and the page doubled.
  QUOTES ARE SIGNIFICANT— «operative semiotics» held 5 of 5 archive cards quoted
                          and 1 of 8 unquoted, and by 13 August resolved ONLY
                          under the exact-phrase operator. Quoted and unquoted
                          are DIFFERENT ADDRESSES. Normalising them together
                          would erase the corpus's decisive measured variable.
  deterministic emit    — the projection went stale within the hour of a reseat,
                          and a render defect became a data claim twice.
"""
import json, re, sys, hashlib, pathlib, unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[1]
CANON = ROOT / "data/EA-WG-CAPTURES-01.json"   # was the sealed REBUILD file until 2026-09-05 — intake pointed at the wrong store, which is one reason no seating used it

VALID_AUTH = {"signed in", "signed out", "incognito", "incognito, signed out", "undetermined"}


class Refused(Exception):
    """An intake refusal. The capture is NOT seated and nothing is written."""


# ---------------------------------------------------------------- 1. ADMIT
def admit(cap):
    """Minimum viable capture. Refuse rather than seat a record that cannot be read.

    A capture without a transcript is an assertion. Without a date it cannot enter
    a series. Without a surface it cannot be re-run or compared. Without an auth
    state its result cannot be attributed to personalisation or its absence.
    """
    missing = []
    if not str(cap.get("transcript") or "").strip():
        missing.append("transcript — a capture without machine text is an assertion, not an observation")
    d = str(cap.get("date") or "").strip()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
        missing.append("date — must be YYYY-MM-DD, Michigan local (UTC-4 EDT). The string 'null' is not a date")
    if not str(cap.get("surface") or "").strip() or cap.get("surface") == "UNRESOLVED":
        missing.append("surface — the product and layer observed, e.g. 'Google AI Mode (native)'")
    auth = cap.get("auth") or {}
    if not isinstance(auth, dict) or auth.get("authenticated") is None:
        missing.append("auth.authenticated — true or false. Never inferred from a date")
    if isinstance(auth, dict) and auth.get("incognito") is None:
        missing.append("auth.incognito — true or false. Separate dimension from authentication")
    if missing:
        raise Refused("CAPTURE NOT ADMITTED. Missing:\n  - " + "\n  - ".join(missing))
    return True


# ---------------------------------------------------------------- 2. ROUTE
SURFACE_RULE_EFFECTIVE = "2026-08-15"


def address_key(q, surface=None, date=None):
    """The address key: the exact issued string — and, from 2026-08-15, the surface.

    Unicode-normalised to NFC and stripped of leading/trailing whitespace, and
    NOTHING ELSE. Case is preserved. Punctuation is preserved. QUOTATION MARKS
    ARE PRESERVED, because quoting is the decisive measured variable in this
    corpus and folding the two forms together would destroy the measurement.

    THE SURFACE RULE (MANUS, 2026-08-15). For captures dated on or after
    2026-08-15, the address is the pair (string, surface): the same string
    issued to AI Overview, AI Mode, ChatGPT and Bing is FOUR ADDRESSES, because
    surfaces are different composition layers and collapsing them averages away
    the difference the registry measures.

    HISTORY, RECORDED BECAUSE IT LOOKS LIKE A REVERSAL. The 2026-08-13 contract
    removed (query, surface) keying after it doubled records on the rendered
    page. That defect was RETROACTIVE RE-KEYING — splitting existing
    single-address records into fragments — not the pair itself. This rule is
    forward-only: entries dated before 2026-08-15 keep the string-only key and
    are never re-keyed. The two rulings do not conflict; they share a boundary.
    """
    if q is None:
        return None
    base = unicodedata.normalize("NFC", str(q)).strip()
    if date and str(date) >= SURFACE_RULE_EFFECTIVE and surface:
        return base + "||" + unicodedata.normalize("NFC", str(surface)).strip()
    return base


def route(cap, registry):
    """Exact address match -> observation of that record. Novel -> new record."""
    k = address_key(cap.get("q"), cap.get("surface"), cap.get("date"))
    if k is None:
        return ("new", None, "no query string; a non-query address (artifact, record render) is always novel")
    for a in registry["addresses"]:
        a_date = (a.get("first_observed") or a.get("date") or "")
        a_surf = (a.get("semantic_address") or {}).get("surface") or a.get("surface")
        if address_key(a["semantic_address"].get("q_as_issued"), a_surf, a_date) == k:
            return ("observation", a,
                    "EXACT ADDRESS MATCH — seats as an observation of the existing record, not a new capture")
    return ("new", None, "novel address — no existing record carries this exact string")


# ------------------------------------------------------------ 3. NORMALISE
# MATCH IS THE ADDRESS'S, AND IT IS READ OFF THE ADDRESS (operator, 2026-10-11: "exact is quoted. broad is unquoted."). A phrase
# in double quotation marks is the exact-match operator. The mt slot had come to hold CAPTURE, ADOPTION and descriptive titles, so
# the match type was recorded for 56 addresses of 574; it has its own field now and is never typed in by hand.
QUOTED = re.compile(r'["\u201c\u201d][^"\u201c\u201d]{2,}["\u201c\u201d]')
def match_of(q):
    return "EXACT MATCH" if QUOTED.search(q or "") else "BROAD MATCH"

def extract_defects(obs):
    """The same defect vocabulary, computed the same way, on every capture."""
    d = []
    cs = obs.get("citations_and_sources", {}) or {}
    cits = [c for c in (cs.get("citations") or []) if c.get("relation") != "unresolvable"]
    cc = (obs.get("classification") or {}).get("capture_conditions") or {}
    if cc.get("interaction_required_to_reveal_more"):
        d.append("truncated-by-interface")
    if (cs.get("citation_summary") or {}).get("_do_not_count"):
        d.append("unsupported-citations")
    if not cits:
        d.append("citations-null")
    if not obs.get("observed_on") or obs.get("observed_on") == "null":
        d.append("date-unresolved")
    anl = max((str(r.get("value") or "") for r in ((obs.get("analysis") or {}).get("records") or [])),
              key=len, default="")
    if anl and not (obs.get("classification") or {}).get("finding"):
        d.append("analysis-without-finding")
    return sorted(set(d))


def per_vector(obs):
    """PER is a FOUR-UNIT VECTOR. The scalar is a projection of it, never the record.

    Two receptions can both score 0.5 and be semantically opposite: author lost
    with institution kept is not institution lost with author kept.
    """
    mf = obs.get("measurement_flags") or {}
    if mf.get("per_score") is None:
        return None
    return {"author": mf.get("author_retained"), "institution": mf.get("institution_retained"),
            "identifier": mf.get("doi_retained"), "own_source": mf.get("composition_source_included"),
            "scalar": mf.get("per_score")}


# ---------------------------------------------------------------- 4. EMIT
def fingerprint(obj):
    """Deterministic fingerprint. Same input, same bytes, every run."""
    return hashlib.sha256(
        json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()
    ).hexdigest()


def _flat_defects(e):
    """The same derived vocabulary, on the flat record shape the file actually uses (2026-09-05)."""
    d = []
    if e.get("cites") is None: d.append("citations-null")
    # 2026-10-12: counted but never extracted. Citation extraction is an intake step; a count with no cards
    # means the step was skipped, and nothing on the capture can be resolved to a deposit. Recorded, not refused.
    if (e.get("cites") or 0) > 0 and not e.get("cite_list"): d.append("citations-unextracted")
    if (e.get("surface") or "").upper() in ("UNDETERMINED", "UNRESOLVED"): d.append("surface-unresolved")
    if not e.get("date") or e.get("date") == "null": d.append("date-unresolved")
    tc = (e.get("transcript_complete") or "").lower()
    if "truncat" in tc or "cut" in tc: d.append("truncated-by-interface")
    if (e.get("analysis") or "") and not (e.get("d") or ""): d.append("analysis-without-finding")
    # 2026-11-13: 36 observations seated 2026-10-25 to 11-13 carried the reading copied into the analysis, and the
    # record pages printed it twice (operator: "lets just write the analysis and do so going forward"). Recorded.
    if (e.get("reading") or "") and e.get("analysis") == e.get("reading"): d.append("analysis-duplicates-reading")
    return sorted(set(d))


def link_cards(e, cards, date=None):
    """Resolve source cards to deposits and add them to the entry's related_deposits (2026-10-12).
    Citation extraction records cards as shown; this is the step that joins them to the registry, so a
    capture's deposit links no longer depend on a session writing them in by hand. Each resolution is
    written on its card (deposit, deposit_basis); see scripts/capture_deposit_links.py for the rules."""
    sys.path.insert(0, str(ROOT / "scripts")); import capture_deposit_links as L
    idx = L.Index(json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"])
    rel = list(e.get("related_deposits") or [])
    for c in cards or []:
        n, basis, cands = idx.resolve(c, date or e.get("date"))
        if n is not None:
            c["deposit"], c["deposit_basis"] = n, basis
            if n not in rel: rel.append(n)
        elif cands:
            c["deposit_candidates"] = cands
    e["related_deposits"] = rel or e.get("related_deposits")


EXTERNAL_SCOPE_FROM = "2026-10-29"   # the first intake of external entities as such (the meta-aggregator census)
ARCHIVE_RELS = {"archive_controlled", "authored_surface"}


def derive_scope(e):
    """Archive scope or external scope, recoverable (ruled 2026-11-05, Lee Sharks: 'the distinction should be recoverable if
    needed, between the original scope of captures that engage with archive sources vs the now-expanded-to-include-external-
    entities'; 'everything before the first expansion to include external ... can be tagged archive'). Not sealed: no AXN moves."""
    first = min([str(e.get("date") or "9999")] + [str(o.get("date")) for o in (e.get("observations") or []) if o.get("date")])
    if first < EXTERNAL_SCOPE_FROM:
        return "archive", f"seated before {EXTERNAL_SCOPE_FROM}, the first intake of external entities; the registry's original scope"
    obs = [e] + list(e.get("observations") or [])
    engages = any((o.get("archive_controlled_cites") or 0) > 0 or any((c or {}).get("rel") in ARCHIVE_RELS for c in (o.get("cite_list") or [])) for o in obs)
    rel = (e.get("originator") or {}).get("relation")
    if rel == "external" and not engages:
        return "external", "originator external; no composition cites an archive-controlled or authored source"
    if rel == "external":
        return "archive", "originator external; a composition cites an archive-controlled or authored source"
    return "archive", f"originator {rel or 'not recorded'}" + ("; archive sources cited" if engages else "")


# AIO INTERFACE QUALITIES (operator, 2027-01-01: "the interface changed at some point. what we need is an aio interface qualities
# tracker or metadata field. i cant specify when the interface changed ... but yet now select all selects organic, not source panels.
# leave things as they are and distinguish going forward"). Forward-only, like the surface rule: captures seated before the rule keep
# interface absent (not recorded, never inferred) and their cite_list as it stands. From 2027-01-01 every capture carries the field; a
# draft that brings none is seated with interface.recorded = false, so the absence is in the output (laws record; they do not prevent).
# Organic results go to organic_results, never to cite_list. The qualities in force are logged by date in data/aio-interface-tracker.json.
INTERFACE_RULE_FROM = "2027-01-01"
def interface_of(draft):
    if draft.get("interface") is not None:
        return draft["interface"]
    if str(draft.get("date") or "") >= INTERFACE_RULE_FROM:
        print("   RECORD     no interface record in the draft: seated with interface.recorded = false")
        return {"recorded": False, "basis": "the intake draft carried no interface record (rule of 2027-01-01)"}
    return None


def seat_flat(draft, registry, schema):
    """ADMIT → ROUTE → NORMALISE → VALIDATE → INSERT, on the flat record shape. Returns (kind, entry)."""
    import jsonschema
    req = ["q", "date", "surface", "auth", "ev", "s", "transcript", "d", "originator"]  # originator required for new intake (2026-09-25)
    if draft.get("null_basis"):   # a specifically marked null is exempt from the transcript, and only it (2026-11-19)
        req.remove("transcript")
    missing = [k for k in req if draft.get(k) in (None, "", "null")]
    # DIMENSIONAL PER AT INTAKE (cutover 2026-10-19, rubric rebuild/capture-registry/per-atoms/templates.json). Recorded, not
    # refused (laws record): a new capture without per_dim is seated and named here, so the backlog cannot grow unseen.
    # STANDARD AT INTAKE (operator, 2026-10-29: "we do dimensional per scoring on intake now"; the ruling to make it standard
    # followed the finding that 57 captures, 2026-10-20 to 10-29, had been seated with the scalar alone). Still recorded, not
    # refused: a capture seated without per_dim carries per_dim_pending on its record — since, reason (a draft may state one
    # in per_dim_pending.reason, e.g. "no atom set for the target yet") and breach (no reason given) — and
    # check_capture_registry.py counts every unscored observation and every one that carries no pending record.
    # SCORED AT INTAKE FROM THE READER'S SPANS (operator, 2026-11-28 13:41: atom sets at deposit intake "so that dimensional scoring can be
    # standard capture intake"). A draft that carries per_reading (the target, what was reached, a verbatim span or null per atom) and no
    # per_dim is scored here by scripts/per_intake_score.py against the target's atom set. Where it cannot be scored (no set, an atom
    # unread, a span not in the transcript) the reason is recorded as the pending reason; nothing is refused.
    if not draft.get("per_dim") and draft.get("per_reading"):
        sys.path.insert(0, str(ROOT / "scripts")); import per_intake_score as _pis
        _pd, _why = _pis.score(draft.get("slug") or "draft", draft.get("transcript") or "", draft.get("q"), draft.get("date"), draft.get("surface"), draft["per_reading"])
        if _pd:
            draft["per_dim"] = _pd; print("   PER-DIM    scored at intake: %s" % _pd["scores"])
        else:
            draft["per_dim_pending"] = dict(draft.get("per_dim_pending") or {}, reason="per_reading supplied and not scored: " + _why)
            print("   PER-DIM    per_reading supplied and not scored: " + _why)
    # per_reading is the intake's input and is consumed here: its spans stand in per_dim (atoms, inversions, standing substitutions,
    # after_challenge, read.brief). Left on the draft it was refused below as a field outside the schema, so the hook could score a draft
    # and never seat it (found at the first draft sent through it end to end, 2026-11-28).
    draft.pop("per_reading", None)
    if not draft.get("per_dim"):
        import datetime as _dt0
        _pend = dict(draft.get("per_dim_pending") or {})
        _pend = {"since": _pend.get("since") or _dt0.date.today().isoformat(), "reason": _pend.get("reason") or None}
        _pend["breach"] = _pend["reason"] is None
        draft["per_dim_pending"] = _pend
        if _pend["breach"]:
            print("   BREACH: no per_dim and no stated reason. Dimensional PER is standard at intake (PER-dim rubric v1.1): score the capture against its target's atom set before seating (see the per_dim of any capture seated since 2026-10-29), or state why it cannot be scored yet in per_dim_pending.reason. Seated with per_dim_pending.breach = true; it is counted by check_capture_registry.py until scored.")
        else:
            print("   PENDING: no per_dim; reason stated: %s. Seated with per_dim_pending; counted by check_capture_registry.py until scored." % _pend["reason"])
    else:
        draft["per_dim_pending"] = None
    if missing: raise Refused("ADMIT refused — missing: %s (transcript, date, surface, auth are the contract; q, ev, s, d are the record; originator says whose entity it is)" % missing)
    # ERASURE SKEW AT INTAKE, AN OPTION WITH A SCREEN (operator, 2026-11-21 13:47: "add it as an intake option"; 13:52: "add a check for erasure
    # skew calculation appropriateness at intake - not every capture needs erasure skew calculated"). Codebook ES-CREDIT-v0
    # (rebuild/capture-registry/erasure-skew/, frozen). Every draft is screened and carries es_applicability {verdict, codebook, reasons}.
    # A draft that carries an `es` coding is computed here (alpha_T, Pi_d, credit-scale Omega, p), whatever the screen says; a coding that
    # does not reconstruct its answer is recorded as a breach inside es, never refused. A draft screened INDICATED without a coding carries
    # es_pending {since, reason, breach} as per_dim_pending does; the reason may be that the screen misfired. Laws record.
    sys.path.insert(0, str(ROOT / "scripts")); import erasure_skew as _es
    draft["es_applicability"] = _es.applicability(draft)
    if draft.get("es"):
        _coding = draft["es"]; _r = _es.compute(_coding, draft.get("transcript")); _r["coding"] = _coding; draft["es"] = _r
        draft["es_pending"] = None
        print("   ES         %s: alpha_T %s · Pi_d^w+ %s · credit-scale Omega %s (p %s, floor %s) · warranted source last: %s%s" % (
            _r["codebook"], _r["alpha_T"], _r["Pi_d"]["w+"], _r.get("Omega"), _r.get("p_perm"), _r.get("p_floor"), _r.get("warranted_rank_last"),
            ("  BREACH " + "; ".join(_r["breaches"])) if _r["breach"] else ""))
    else:
        draft["es"] = None
        if draft["es_applicability"]["verdict"] == "indicated":
            import datetime as _dt1
            _ep = dict(draft.get("es_pending") or {})
            _ep = {"since": _ep.get("since") or _dt1.date.today().isoformat(), "reason": _ep.get("reason") or None}
            _ep["breach"] = _ep["reason"] is None; draft["es_pending"] = _ep
            print("   ES         screened INDICATED and not coded; " + ("reason stated: " + _ep["reason"] if _ep["reason"] else "BREACH: no reason stated") + ". Seated with es_pending.")
        else:
            draft["es_pending"] = None
            print("   ES         screened %s: %s" % (draft["es_applicability"]["verdict"].upper(), draft["es_applicability"]["reasons"][0]))
    # THE SCALAR IS DERIVED (2026-10-20, ruling: "yes lets correct those 38 and patch intake"). per is the share of per_v's
    # four units lost, never a figure entered beside it: 38 observations seated 2026-10-16 to 10-19 stored a hand-entered
    # scalar that disagreed with their vector. A disagreeing figure is replaced and recorded as per_corrected.
    import datetime as _dt; sys.path.insert(0, str(ROOT / "scripts")); from per_scalar import derive as _derive_per
    _ch = _derive_per(draft, _dt.date.today().isoformat())
    if _ch: print("   NOTICE: per %s disagreed with per_v; derived %s (per_corrected recorded)" % _ch)
    if (draft.get("reading") or "") and draft.get("analysis") == draft.get("reading"):
        print("   NOTICE: analysis duplicates reading — write the analysis (2026-11-13 ruling); recorded as analysis-duplicates-reading")
    # ROUTE: exact issued string on the same surface → observation on the existing entry
    for e in registry["entries"]:
        if e.get("q") == draft["q"] and e.get("surface") == draft["surface"]:
            obs = {"date": draft["date"], "auth": draft["auth"], "ev": draft["ev"], "transcript": draft["transcript"], "imgs": draft.get("imgs") or [], "img_urls": draft.get("img_urls") or [], "d": draft["d"], "cites": draft.get("cites"), "obs_id": "OBS-" + hashlib.sha256((draft["q"] + draft["date"] + draft["surface"]).encode()).hexdigest()[:12]}
            # SAME-DAY RECOMPOSITION (2026-11-25). obs_id hashes (string, date, surface), so a second composition at one address on
            # one day took the id of the first. Met on the Alexanarch valuation pair of 2026-11-25: one query, one open results
            # page, and the Overview recomposed itself a few minutes later with different text and different figures (the staging
            # note: "Treat the replacement as a measured property of the ephemeral Google surface"). Two compositions are two
            # observations and need two ids. The first keeps the id it has, so nothing seated moves; a later one whose id is
            # already held on the entry is hashed with its transcript as well. The same transcript on the same day is the same
            # observation and is refused. First drafted as an in-run patch inside .github/workflows/capture-seat-20261125.yml;
            # placed here, in the seat path itself, so the script that seats is the script in the repository.
            _held = list(e.get("observations") or []) or [e]
            _root_id = e.get("obs_id") or "OBS-" + hashlib.sha256((e["q"] + str((e.get("dates") or [e.get("date")])[0]) + str(e["surface"])).encode()).hexdigest()[:12]
            _ids = {x.get("obs_id") for x in _held} | {_root_id}
            if obs["obs_id"] in _ids:
                if any(x.get("date") == obs["date"] and x.get("transcript") == obs["transcript"] for x in _held):
                    raise Refused("same address, same day, same transcript: this observation is already seated; nothing admitted.")
                obs["obs_id"] = "OBS-" + hashlib.sha256((draft["q"] + draft["date"] + draft["surface"] + "\n" + draft["transcript"]).encode()).hexdigest()[:12]
                if obs["obs_id"] in _ids:
                    raise Refused("observation id collision after hashing with the transcript: " + obs["obs_id"])
                print("   OBS-ID     same address and day as a held observation; id taken from string, date, surface and transcript: " + obs["obs_id"])
            # A longitudinal observation is a citable unit (2026-08-27) and a measurable one: it carries
            # its own slug (so build_capture_links derives its canonical citation instead of skipping it),
            # its presented set, and its reading. Found missing on the 11 Sept seatings and repaired by hand
            # at the mint of #1611; fixed here at intake so it is never missing again (2026-09-15).
            obs["slug"] = draft.get("slug") or f"{e['slug']}-{draft['date'].replace('-', '')}"
            for k in ("surface", "cite_list", "archive_controlled_cites", "reading", "findings", "analysis", "sf", "transcript_class", "transcript_complete", "transcript_read", "per", "per_note", "longitudinal_priors", "per_v", "per_corrected", "per_dim", "per_dim_pending", "availability", "es", "es_applicability", "es_pending", "organic_results"):
                if draft.get(k) is not None:
                    obs[k] = draft[k]
            obs["interface"] = interface_of(draft)
            # 2026-09-21: an entry seated before observations existed has no `observations` list, and its root
            # IS its first observation. Appending to an empty list and counting it gave n_observations = 1 for
            # an entry with two dates. 357 of 370 multi-observation entries carry the root duplicated as
            # observations[0]; do the same here, so the count is the count.
            if not e.get("observations"):
                root = {k: e.get(k) for k in ("addr_id", "analysis", "auth", "citable_unit", "cite", "cite_list", "cites", "collisions", "d", "date", "defects", "ev", "img_urls", "imgs", "mt", "obs_id", "oq", "per", "per_v", "q", "q_kind", "reading", "rerun", "rounds", "s", "series", "slug", "surface", "surface_basis", "transcript", "transcript_class", "transcript_cleaned", "transcript_complete", "transcript_raw", "transcript_read") if k in e}
                root["date"] = (e.get("dates") or [e.get("date")])[0]
                root["obs_id"] = e.get("obs_id") or "OBS-" + hashlib.sha256((e["q"] + str(root["date"]) + str(e["surface"])).encode()).hexdigest()[:12]
                e["observations"] = [root]
            link_cards(e, obs.get("cite_list"), obs.get("date"))
            e["observations"].append(obs); e["n_observations"] = len(e["observations"])
            e.setdefault("dates", []); e["dates"].append(draft["date"]) if draft["date"] not in e["dates"] else None
            return "observation", e
    # NORMALISE: the record, every schema key present, derived fields derived
    e = {k: None for k in schema["properties"]}
    e.update({k: v for k, v in draft.items() if k in schema["properties"]})
    e["slug"] = draft.get("slug") or (re.sub(r"[^a-z0-9]+", "-", draft["q"].lower()).strip("-")[:44].strip("-") + "-" + draft["date"].replace("-", ""))
    e["surfaces"] = e.get("surfaces") or [draft["surface"]]; e["dates"] = e.get("dates") or [draft["date"]]
    e["imgs"] = e.get("imgs") or []; e["img_urls"] = e.get("img_urls") or ["https://www.alexanarch.org/" + p for p in e["imgs"]]
    # the record page is the citation (ruling 2026-10-01); build_capture_links.py writes the full link set
    e["links"] = e.get("links") or [{"url": "https://www.alexanarch.org/captures/" + e["slug"] + "/", "authority": "canonical", "note": "the capture's own record page; cite this form"}]
    e["cite"] = e.get("cite") or "https://www.alexanarch.org/captures/" + e["slug"] + "/"
    # ADDR_ID MUST IMPLEMENT THE SURFACE RULE (2026-09-10). address_key() has keyed on
    # (string, surface) for captures dated on or after 2026-08-15 since MANUS ruled it, but
    # addr_id hashed the STRING ALONE — so four surfaces collapsed to one address id, which
    # is exactly what the rule forbids. Found when the same valuation prompt, already seated
    # on Perplexity, was refused on Google AI Overview as "the same address". It is not the
    # same address; it is the same string on a different composition layer, which is the
    # comparison the registry exists to make.
    #
    # FORWARD-ONLY, like the rule itself. Entries dated before 2026-08-15 keep the
    # string-only key and are never re-keyed; retroactive re-keying was the 2026-08-13
    # defect and is not repeated here.
    e["addr_id"] = "ADDR-" + hashlib.sha256(
        address_key(draft["q"], draft.get("surface"), draft.get("date")).encode()).hexdigest()[:12]
    e["obs_id"] = "OBS-" + hashlib.sha256((draft["q"] + draft["date"] + draft["surface"]).encode()).hexdigest()[:12]
    e["n_observations"] = 1; e["observations"] = e.get("observations") or []
    e["d_full"] = e.get("d_full") or e["d"]; e["d_truncated"] = False
    e["mt"] = e.get("mt") or "CAPTURE"; e["cites"] = e.get("cites")
    e["match"] = match_of(draft["q"]); e["match_note"] = None
    e["transcript_class"] = e.get("transcript_class") or "CAPTURE-TIME VERBATIM RECORD"; e["transcript_complete"] = e.get("transcript_complete") or "complete as supplied"; e["transcript_read"] = e.get("transcript_read") or ("READ IN FULL " + draft["date"])
    link_cards(e, e.get("cite_list"))
    e["interface"] = interface_of(draft)
    e["findings"] = list(draft.get("findings") or []); e["defects"] = _flat_defects(e)
    e["scope"], e["scope_basis"] = derive_scope(e)
    e["citable_unit"] = e.get("citable_unit") or "address — the exact issued string on one surface, per the Surface Rule (MANUS, 2026-08-15)"
    extra = [k for k in draft if k not in schema["properties"]]
    if extra: raise Refused("NORMALISE refused — fields not in the schema: %s. A new field is a schema change in its own commit." % extra)
    errs = [err.message for err in jsonschema.Draft7Validator(schema).iter_errors(e)]
    if errs: raise Refused("VALIDATE refused — " + "; ".join(errs[:5]))
    # SLUG COLLISION ON DISTINCT ADDRESSES (2026-09-10). The slug truncates the issued
    # string at 44 characters, so two DIFFERENT addresses can produce the same slug —
    # "what does the crimson hexagonal archive have to say about jesus?" and "...about
    # data?" both truncate to "what-does-the-crimson-hexagonal-archive-have". Before this,
    # the second was simply refused and could not be seated at all, which silently caps
    # the registry at one capture per 44-character prefix per day.
    #
    # SLUGS ARE PERMANENT (see _FLOW.slugs_are_permanent): the seated one is never renamed,
    # because a rename breaks every citation to it. The NEW capture is disambiguated instead,
    # with the first six characters of its address hash — which is already distinct, since
    # addr_id hashes the full issued string.
    clash = next((x for x in registry["entries"] if x.get("slug") == e["slug"]), None)
    if clash is not None:
        if clash.get("addr_id") == e["addr_id"]:
            raise Refused("slug already seated at the same address: " + e["slug"])
        e["slug"] = e["slug"] + "-" + e["addr_id"].replace("ADDR-", "")[:6]
        if any(x.get("slug") == e["slug"] for x in registry["entries"]):
            raise Refused("slug still collides after disambiguation: " + e["slug"])
        print(f"   slug disambiguated: distinct address collided on the 44-char prefix with {clash['slug']}")

    # ENFORCE THE CAPTURE RULE (2026-09-11). A NEW address requires evidence of source
    # engagement in composition. An EXISTING address may record non-engagement, because a
    # baseline is what makes a null meaningful. See the rule at the head of this file.
    _new_address = not any(x.get("addr_id") == e["addr_id"] for x in registry["entries"])
    _no_engagement = re.search(
        r"NO PANEL|no panel rendered|did not search|no composed answer|"
        r"returned nothing|no transcript held|organic (?:results )?only",
        str(draft.get("transcript", "")) + " " + str(draft.get("ev", "")), re.I) is not None
    _nb = draft.get("null_basis")
    if _nb:   # THE SIGNIFICANT NULL (2026-11-19): admitted on a baseline of engaged entries in this registry, checked here
        _by = {x.get("slug"): x for x in registry["entries"]}
        _bad = [b for b in _nb.get("baseline") or [] if b not in _by or _by[b].get("null_basis")]
        if not _nb.get("baseline") or _bad:
            raise Refused("SIGNIFICANT NULL refused — its baseline must name engaged entries already in the registry (slugs), "
                          "none of them itself a null. Not found or null: %s" % (_bad or "(no baseline)"))
        print("   NULL       significant null, marked; baseline of %d engaged entr%s checked" % (len(_nb["baseline"]), "y" if len(_nb["baseline"]) == 1 else "ies"))
    elif _new_address and _no_engagement:
        # RECORDED, NOT PREVENTED (operator, 2026-11-28 13:19, on a composed answer refused here because its own words matched the
        # pattern: "yes, it should - and weve already moved well beyond that rule, there are many seated transcripts that dont
        # directly engage archive sources. now that is something the status of which should be recorded in metadata, not prevented.")
        # Until 2026-11-28 this branch refused the draft as NOT A CAPTURE. It now seats it and records the status on the entry's
        # notes: the words the pattern matched, where they stand (the transcript or the ev field), and the draft's own statement of
        # what was composed (notes.engagement_basis), with breach true where the draft states none. Laws record.
        _txt = str(draft.get("transcript", "")) + " " + str(draft.get("ev", ""))
        _hit = re.search(r"NO PANEL|no panel rendered|did not search|no composed answer|returned nothing|no transcript held|organic (?:results )?only", _txt, re.I)
        _basis = str((draft.get("notes") or {}).get("engagement_basis") or "").strip() or None
        e["notes"] = dict(e.get("notes") or {})
        e["notes"]["engagement"] = {"status": "non-engagement pattern matched at a new address; seated and recorded",
                                    "matched": _hit.group(0) if _hit else None,
                                    "context": _txt[max(0, _hit.start() - 80):_hit.end() + 80].replace("\n", " ") if _hit else None,
                                    "basis": _basis, "breach": _basis is None, "rule": "operator, 2026-11-28 13:19: recorded in metadata, not prevented"}
        print("   ENGAGEMENT recorded, not refused: pattern %r matched; %s" % (_hit.group(0) if _hit else None, ("basis stated: " + _basis) if _basis else "BREACH: the draft states no engagement_basis"))
    # THE SECTION IS ONE OF THE DEFINED SECTIONS (ruled 2026-11-05: "lets keep current categories and tags but do a sweep to get
    # them accurate, currently and going forward"). The draft names its section; it must be one of registry._section_taxonomy.sections,
    # chosen by those definitions and their precedence (a domain section takes an address whose subject lies in it; otherwise the kind
    # section of the object named). A new section is not created at intake. The chosen section's definition is printed at INSERT so
    # the author sees it against the query.
    _tax = registry.get("_section_taxonomy") or {}
    _secs = _tax.get("sections") or {}
    if isinstance(_secs, dict) and _secs and e["s"] not in _secs:
        raise Refused(f"section «{e['s']}» is not a defined section; choose one of: " + ", ".join(sorted(_secs)) +
                      ". Definitions and precedence: registry._section_taxonomy.")
    if isinstance(_secs, dict) and e["s"] in _secs:
        print(f"   SECTION    «{e['s']}»: {_secs[e['s']]}")
    # INSERT at the end of its section (sections alphabetical; a new section goes where the alphabet puts it)
    E = registry["entries"]; pos = len(E)
    if any(x["s"] == e["s"] for x in E):
        pos = max(i for i, x in enumerate(E) if x["s"] == e["s"]) + 1
    else:
        for i, x in enumerate(E):
            if x["s"] > e["s"]: pos = i; break
    E.insert(pos, e)
    tag_cross_surface(e, E)
    return "new", e


def tag_cross_surface(e, E):
    """CROSS-SURFACE TAG (2026-12-07). Operator: 'one address, one surface, one capture... tho they should be
    tagged for easy cross surface comparison.' The same issued string on another surface is another address;
    each carries the slugs of its siblings in `cross_surface`, both ways. Compared by address_key without the
    surface (NFC, trimmed, case and punctuation kept), so case variants stay apart while case-folding is held."""
    k = address_key(e.get("q"))
    if k is None:
        return
    sib = [x for x in E if x is not e and x.get("surface") != e.get("surface") and address_key(x.get("q")) == k]
    if not sib:
        return
    e["cross_surface"] = sorted({x["slug"] for x in sib})
    for x in sib:
        x["cross_surface"] = sorted(set(x.get("cross_surface") or []) | {e["slug"]})
    print("   CROSS      same string on " + ", ".join(sorted({str(x.get('surface')) for x in sib})) + ": " + ", ".join(e["cross_surface"]))


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        print("usage: capture_intake.py <draft.json> [--seat]   (draft = flat record; minimum q, date, surface, auth, ev, s, transcript, d)")
        return 0
    draft = json.loads(pathlib.Path(sys.argv[1]).read_text())
    reg = json.loads(CANON.read_text())
    schema = json.loads((ROOT / "rebuild/capture-registry/EA-WG-CAPTURES-01.schema.json").read_text())
    try:
        kind, e = seat_flat(draft, reg, schema)
    except Refused as ex:
        print(ex); return 1
    print(f"1. ADMIT      ok\n2. ROUTE      {kind.upper()} — «{e['q']}» on {e['surface']}\n3. NORMALISE  {len(e['defects'])} derived defect(s) {e['defects']}; {len(e.get('findings') or [])} finding(s)\n4. VALIDATE   ok against {schema['title'][:40]}…\n5. INSERT     section «{e['s']}», slug {e['slug']}")
    if "--seat" not in sys.argv:
        print("dry run — pass --seat to write"); return 0
    reg["total_captures"] = len(reg["entries"]); reg["address_count"] = len(reg["entries"]); reg["observation_count"] = sum(int(x.get("n_observations") or 1) for x in reg["entries"])
    # 2026-09-25: _version_rule — the version moves when the content moves. It sat at 11.7 through ~30 intakes,
    # so no downstream copy could detect staleness. Every seat now bumps the minor version and dates the file.
    import datetime as _dt, re as _re
    _m = _re.fullmatch(r"(\d+)\.(\d+)", str(reg.get("version") or ""))
    if _m:
        reg["version"] = f"{_m.group(1)}.{int(_m.group(2)) + 1}"
    else:
        print(f"   note: version {reg.get('version')!r} is not MAJOR.MINOR; left unchanged")
    reg["date"] = _dt.date.today().isoformat()
    CANON.write_text(json.dumps(reg, ensure_ascii=False, indent=1))
    print(f"6. EMIT       written; v{reg.get('version')} ({reg.get('date')}); totals {reg['total_captures']} entries / {reg['observation_count']} observations. Now: build_capture_gallery.py → seat_capture_postflight.py (runs check_capture_registry.py)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
