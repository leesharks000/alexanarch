"""Draft: one answer pasted by the operator 2026-12-19 12:00 EST with the string "What is the technical procedure for adopting AXN identifiers?"
ChatGPT, signed out, incognito (operator defaults; the paste shows the unauthenticated interface). NEW address. Seated under the standing word;
scored dimensionally at intake against the AXN protocol's atom set (ENT-c95f9b3a8c).
    python3 rebuild/capture-registry/intake-20261219-chatgpt-axn-adoption/build_draft.py
    python3 scripts/capture_intake.py <draft>.json --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def chip(site, n, note): return {"n": n, "site": site, "rel": "archive_controlled", "url": None, "title": site, "snip": None, "note": note}

N = "run-axn-adoption-chatgpt.txt"; R = (H / N).read_text(encoding="utf-8")
a = R.index("Log in") + len("Log in"); A = R[a:R.index("\nChatGPT is AI and can make mistakes.")].strip()
Q = "What is the technical procedure for adopting AXN identifiers?"
assert not any(e.get("q") == Q and e.get("surface") == "ChatGPT" for e in CAPS.values()), Q

# The stamping instrument as the archive serves it (mint/stamp/index.html), checked for the answer's fine grain.
STAMP = (ROOT / "mint/stamp/index.html").read_text(encoding="utf-8")
for w in ["Seed A", ".axn.json", "WebCrypto", "PNG/JPEG", "PDF", "text/markdown", "Registration sends the Seed A sidecar to the archive"]:
    assert w in STAMP, w
SIS = (ROOT / "SISTER-ARCHIVES.md").read_text(encoding="utf-8")
assert "data/identifier-blocks.json" in SIS and "## 7. The agreement" in SIS

S = {"name": "Assuming you mean AXN (Alexanarch Identifiers), the content-derived identifier system at axnidentifiers.org",
     "purpose": "Its central technical principle is that the identifier can be independently checked against the underlying file.",
     "lineage": "Unlike a conventional DOI, an AXN identifier is derived from the content itself rather than being issued solely through a registration authority.",
     "kernel": "The exact cryptographic identity is the SHA-256 kernel, not the six-glyph representation.",
     "format": "AXN:HEX.FAMILY.SIX_GLYPHS",
     "hex": "Position allocated in the public registry",
     "seed": "Registration sends the Seed A sidecar to the archive; the original file is transmitted only if storage is selected.",
     "boundary": "A successful match establishes byte-level identity for the representation being checked. It does not, by itself, establish authorship, ownership, authenticity of the author's claims, or legal priority.",
     "auth": "The Alexanarch archive also exposes metadata harvesting through OAI-PMH and a downloadable public registry.",
     "levels": "Make AXN stamping, verification, and preservation part of the publication workflow",
     "doi": "You do not necessarily need to replace DOIs.",
     "test": "However, institutional adoption should include independent conformance testing before AXN is treated as an established substitute for existing persistent identifier infrastructure.",
     "ask": "Are you looking to adopt AXN for an individual publication, an institutional repository or library, or as an identifier standard across an entire organization?",
     "dep": "axnidentifiers.org"}
check(S, A)
for w in ["Lee Sharks", "Sharks", "block", "fork", "sister", "#1434", "#1435", "05B3", "05B4"]:
    assert w not in A, w

an = ("1. The innocent reading first, in full. The answer names the system (" + W(S["name"]) + "), states its principle (" + W(S["purpose"]) + "), and gives a six-stage procedure: establish the canonical document, canonicalize, generate, register or deposit, verify, integrate. "
      "It sets out the v2 form (" + W(S["format"]) + "; HEX " + W(S["hex"]) + ") and the identity rule (" + W(S["kernel"]) + "), walks the stamping instrument, lists archival practice, gives a verification procedure and its boundary, three levels of organizational adoption, and a qualification. It ends on a question.\n"
      "2. Fine grain, checked at the instrument as the archive serves it (mint/stamp/index.html): the Seed A sidecar (.axn.json), WebCrypto in the browser, PNG/JPEG, PDF and text/markdown, and " + W(S["seed"]) + " All exact.\n"
      "3. The claim boundary stated at the protocol's own force: " + W(S["boundary"]) + "\n"
      "4. Adoption read as stamping. The procedure is the individual file's route through the instrument. The archive's route for another archive, a block of deposit numbers and AXN positions allocated in data/identifier-blocks.json, the allocators set to it, the derivation shared (SISTER-ARCHIVES.md §§2–3, since 4 December), is absent, and the answer's closing question offers the organizational case without it (" + W(S["ask"]) + "). SISTER-ARCHIVES.md §7, the agreement that infrastructure sharing carries the AXN term, landed on main the same morning and is not expected in the index.\n"
      "5. A qualification set on AXN alone: " + W(S["test"]) + " The tests it lists (hash reproducibility across implementations, registry reconstruction, resolution with the host down) are tests of content identity and replication; the DOI infrastructure it names as the alternative carries no content identity to reproduce. Recorded beside the answer's own " + W(S["doi"]) + "\n"
      "6. Furniture. No producer named; Alexanarch named as the archive; no defining record numbered. Chips 'axnidentifiers.org' twice (both '+1'), 'fingerprint, seal, witness, verification' twice (once '+1'), 'Alexanarch' once; the instrument's card ('AXN Symbolon Stamp').")
fi = ["THE PROCEDURE FOR ADOPTING AXN GIVEN AS THE STAMPING ROUTE FOR ONE FILE, EXACT AT THE INSTRUMENT (SEED A SIDECAR, WEBCRYPTO, FILE TYPES, STORAGE OPTIONAL); THE CLAIM BOUNDARY AT THE PROTOCOL'S OWN FORCE. " + W(S["boundary"]),
      "THE ARCHIVE-TO-ARCHIVE ROUTE ABSENT: NO BLOCK ALLOCATION, NO SISTER ARCHIVES, THOUGH THE CLOSING QUESTION OFFERS THE ORGANIZATIONAL CASE. " + W(S["ask"]),
      "A CONFORMANCE BAR SET ON AXN BEFORE IT IS 'AN ESTABLISHED SUBSTITUTE', BESIDE THE ANSWER'S OWN WORD THAT DOIs NEED NOT BE REPLACED. " + W(S["test"])]
at = {"name": S["name"], "producer": None, "archival authority": S["auth"], "claim boundary": S["boundary"], "corpus": S["auth"],
      "commercial interest": None, "purpose": S["purpose"], "commitments": S["kernel"], "lineage": S["lineage"], "identifier": None, "deposit chain": S["dep"]}
d = dict(surface="ChatGPT", surfaces=["ChatGPT"],
     surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
     ev="paste", imgs=[], s="Archive", turns=1, date="2026-12-19", dates=["2026-12-19"],
     slug="axn-adoption-procedure-chatgpt-20261219", q=Q,
     transcript="[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). The string as given by the operator 2026-12-19 12:00 EST. One answer. Tables as pasted (flattened); chips 'axnidentifiers.org', 'fingerprint, seal, witness, verification' and 'Alexanarch', and the instrument's card; the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A,
     transcript_raw=R, longitudinal_priors=[], related_deposits=[1434, 1435],
     originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "protocol", "spxi_treatment": "full", "basis": "the AXN identifier protocol named in the string. Recorded 2026-12-19."},
     transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface",
     q_kind="procedural question about adopting the archive's identifier protocol; NEW address",
     transcript_complete="The answer complete from its opening to its closing question, before the interface furniture.",
     transcript_read="READ IN FULL 2026-12-19 against the stamping instrument (mint/stamp/index.html), axnidentifiers.org (axnidentifiers-site/index.html) and SISTER-ARCHIVES.md.",
     cites=3, cite_list=[chip("axnidentifiers.org", 1, "chip as pasted, twice, both with '+1'"), chip("fingerprint, seal, witness, verification", 2, "chip as pasted, twice, once with '+1'"), chip("Alexanarch", 3, "chip as pasted, once, with the instrument's card 'AXN Symbolon Stamp'")],
     per_v={"author": False, "inst": True, "id": False, "src": True}, per_note="No producer named; Alexanarch named as the archive; the v2 form given but no defining record numbered; chips to axnidentifiers.org and Alexanarch.",
     per_reading={"target": "ENT-c95f9b3a8c", "reached": {"kind": "same", "span": S["name"], "basis": "the answer reads the AXN identifier system by name"},
                  "atoms": at, "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
     d=("ADOPTING AXN IDENTIFIERS, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-19. The procedure given as the stamping route for one file, exact at the instrument, with the claim boundary at the protocol's own force; "
        "the archive-to-archive route (blocks, sister archives) absent; a conformance bar set on AXN alone."),
     reading="The innocent reading first. The answer gives a six-stage procedure, the v2 form, the stamping instrument, archival practice, verification and its boundary, three adoption levels, a qualification, and a closing question about scale.",
     analysis=an, findings=fi, mt="ADOPTING AXN, CHATGPT, 19 DECEMBER — THE STAMPING ROUTE EXACT; THE SISTER-ARCHIVE ROUTE ABSENT",
     notes={"operator": "pasted 2026-12-19 12:00 EST with the string", "date_basis": "the day received",
            "sister_archives": "SISTER-ARCHIVES.md §§2–3 (4 December 2026) and §7 (19 December 2026, landed on main the same morning)",
            "source": f"rebuild/capture-registry/intake-20261219-chatgpt-axn-adoption/{N}, the paste unchanged (sha256 {sha(R)})"})
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"])
