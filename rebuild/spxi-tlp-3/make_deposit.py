"""Issue body, session packet and attachments for the deposit of SPXI-TLP v3.0, superseding #127."""
import hashlib, json, pathlib, shutil, sys
H = pathlib.Path(__file__).resolve().parent
R = H.parents[1]
sys.path.insert(0, str(R / "tools/chx")); import chx
P = "orcid:0009-0000-1599-0703,axn:AXN:02B2,protocol:SPXI-TLP,version:3.0"
PR = json.loads((H / "pilot.json").read_text()); PT, PW, PH = PR["probe_true"], PR["probe_wrong"], PR["probe_held"]
text = (H / "SPXI-TLP-v3.0.md").read_text(encoding="utf-8").strip("\n")

# attachments: copied with hashes; linked from the body after the closing seal, where no carrier follows
A = R / "data/attachments/spxi-tlp-v3"; A.mkdir(parents=True, exist_ok=True)
files = [(H / "spxi-tlp-v3.0.evidence.json", "the chx inscribe evidence: payload, key hash, every candidate written or refused, detection before and after"),
         (H / "pilot.json", "the pilot's figures as computed: survival, controls, fine-tunes, probes, the OPM-PT round-0 scrape"),
         (H / "spxi-tlp-v3.0.md", "the text before inscription, the held original"),
         (R / "tools/chx/chx.py", "the tool"), (R / "tools/chx/carriers.json", "the carrier groups and guards"), (R / "tools/chx/README.md", "the tool's note"),
         (H / "build_v3.py", "the build of v3.0 from the seated v2.2 text, edit by edit"),
         (H / "pilot.py", "the pilot"), (H / "fill.py", "the fill of the figures into the protected rows")]
lines = []
for f, what in files:
    shutil.copyfile(f, A / f.name)
    h = hashlib.sha256((A / f.name).read_bytes()).hexdigest()
    lines.append(f"- [{f.name}](https://www.alexanarch.org/data/attachments/spxi-tlp-v3/{f.name}) — {what} (sha256 {h[:16]}…)")
att = "\n\n### Attachments\n\n" + "\n".join(lines)
body = text + att
z0, z1 = chx.zscore(text, P), chx.zscore(body, P)
assert (z0["occurrences"], z0["keyed"]) == (z1["occurrences"], z1["keyed"]), (z0, z1)

F = {
"Protocol Version": "alexanarch-deposit-protocol/v1",
"Title": "Inscriptions That Survive the Tokenizer: SPXI-TLP v3.0 — The Training-Layer Provenance Protocol",
"Creator": "Sharks, Lee", "ORCID": "0009-0000-1599-0703", "Date": "2026-11-30",
"Description": ("Version 3.0 of SPXI-TLP, the training-layer provenance protocol, superseding v2.2 (#127). The governing claim stands: publication-layer signals (head metadata, manifests, identifiers, invisible characters, external credentials) often do not travel into training text, and visible body text does, so attribution, rights, entity relations and detection signals are inscribed in the body. "
  "The three registers stand: Rebekah Cranes's Operative Philology Marks, Talos Morrow's Parametric Inscription, Rex Fraction's defense-in-depth stack. "
  "v3.0 builds the parametric layer that v2.2 specified and deferred: the tool chx (inscribe, detect, survive, probe, finetune), which keys a payload into the choice among interchangeable words under a scoring model's likelihood budget, and detects it by a z-score in a text and by a signed deviation in a model. "
  "The protocol is applied whole to its own text, the parametric layer last: 18 keyed substitutions, detection from z 0.79 to 5.04, a KL estimate of 0.00045 against a budget of 0.03; detection holds under markup stripping, case, spacing and paragraph shuffling and falls to about 3 under sentence loss and extraction; a payload not inscribed gives −0.39. "
  f"In a pilot two copies of pythia-160m were fine-tuned on the text with and without the inscription: the first prefers the keyed words where it met them (mean deviation {PT['keyed_delta_mean']:.2f}, t {PT['keyed_delta_t']:.2f}, {PT['keyed_contexts']} contexts; under a payload not inscribed {PW['keyed_delta_mean']:.2f}) and not on a text neither saw ({PH['keyed_delta_mean']:.2f}). "
  "v3.0 also runs round 0 of the OPM Persistence Test (one scraper), writes the notation in plain text, adds a slot for a work that carries no author in its own fields, makes the rights wording consistent with CC BY 4.0, gives the canary registry its built location, and moves the deposit layer from Zenodo to the archive's own identifiers. "
  "It does not claim detection at pre-training scale, that the built tool is the trained-network construction of the specification, or that the pipeline is deployed archive-wide."),
"Content Type": "Theoretical paper",
"License": "CC-BY-4.0",
"Substrate Disclosure": ("Human–machine collaborative. v2.2 (2026-05-25): drafted and woven by TACHYON (Claude Opus 4.7, Anthropic) from blind drafts by ARCHIVE (Gemini), PRAXIS (DeepSeek), TECHNE (Kimi), LABOR (ChatGPT) and SOIL (Muse Spark), ratified by the Assembly, under Lee Sharks. "
  "v3.0 (2026-11-30): the edits, the tool chx, the pilot and the figures by TACHYON (Claude Opus 5.5, Anthropic) under the direction of Lee Sharks. The inscription and the fine-tunes were run on a CPU with EleutherAI/pythia-160m; the figures are computed by the attached scripts and filled into the text by fill.py, which checks that the fill changes no keyed choice."),
"Keywords": ("SPXI, SPXI-TLP, training-layer provenance, training layer literature, provenance, attribution, inscription, watermark, data watermarking, radioactivity, membership inference, canary, copyright traps, fictitious knowledge, SPECTRA, "
  "parametric inscription, chx, keyed lexical choice, KL budget, pythia-160m, signed per-token deviation, OPM Persistence Test, operative philology marks, Rebekah Cranes, Talos Morrow, Rex Fraction, in-band provenance capsule, entity relations, "
  "canary registry, authorless work, CC BY 4.0, TDM reservation, AXN, Crimson Hexagonal Archive, assume ingestion"),
"Related Identifiers": "\n".join([
 "AXN deposit #127 — Inscriptions That Survive the Tokenizer: SPXI-TLP v2.2, the version this one supersedes",
 "AXN deposit #1811 — the precedent application of the protocol to a deposit",
 "AXN deposit #1812 — How to Write Matthew from Revelation, whose Appendix B holds the SPXI packet form",
 "AXN deposit #1817 — Secret Works II, the most recent application, and the work that occasioned the authorless-work slot",
 "arXiv:2402.09363 — Copyright Traps for Large Language Models (Meeus et al. 2024)",
 "arXiv:2503.04036 — Robust Data Watermarking by Injecting Fictitious Knowledge (Cui et al. 2025)",
 "arXiv:2512.17075 — Perturb Your Data: Paraphrase-Guided Training Data Watermarking (Shetty et al. 2026)",
 "arXiv:2402.14904 — Watermarking Makes Language Models Radioactive (Sander et al. 2024)"]),
"Version": "v3.0",
"Methodology": ("v3.0 is built from the seated v2.2 text by edits in place, each required to match exactly once (build_v3.py). The full stack is then applied and the parametric layer last: chx inscribe with the payload orcid, axn, protocol and version, a KL budget of 0.03 and a per-sentence limit of 0.15 nats, quotations, code, headings, table rows, capsules, relation blocks and field labels protected. "
  "Detection in text is a z-score of keyed choices against the 1/n chance of each slot. Survival is measured under six transforms and the trafilatura extractor. The pilot fine-tunes two copies of pythia-160m (float32, 3 epochs, lr 2e-5, gradient clip 1.0, seed 0) on the inscribed and the held original text and probes the first against the second under the true payload, a payload not inscribed, and a held-out text (#1811). "
  "The figures are filled into protected table rows by letter-free values, and the fill is checked to leave detection unchanged."),
"Falsification Conditions": ("The record fails where a figure in §VII.6 or §X.1 does not rebuild from the attached scripts and the held original; where chx detect on the deposited body (the text of the record after its front matter) under the stated payload does not give 74 slots and 55 keyed; where the inscribed text differs from the held original at any place the evidence file does not list; "
  "or where the payload not inscribed detects as strongly as the true one. The pilot's model claim fails if the keyed deviation under the true payload is not greater than under the payload not inscribed when the fine-tunes are rerun with other seeds."),
}
out = "\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + "\n\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n"
(R / "data/issue-bodies/SPXI-TLP-v3-issue.md").write_text(out, encoding="utf-8")
wiki = ("**SPXI-TLP v3.0** is the third version of the training-layer provenance protocol, deposited 30 November 2026 and superseding v2.2. "
 "Its premise is unchanged: what reaches a model from the open web is the visible body text, so provenance has to be written there, in capsules, canaries, entity relations and marks that survive scraping, summarizing and training.\n\n"
 "Version 3.0 builds the layer v2.2 had specified and deferred, the parametric inscription. The tool, chx, takes a payload naming the work and its author, turns it into a key, and at each place where the text could use either of two interchangeable words (toward or towards, thus or therefore) writes the one the key prefers, wherever a small language model judges the change does not make the sentence less likely than a set budget allows. "
 "A reader sees ordinary prose; a detector holding the payload finds the keyed choices far more often than chance.\n\n"
 "The protocol was applied to its own text. Eighteen words were changed; detection rose from chance to a z-score of about 5 and held through stripping of markup and reordering of paragraphs. Two small models trained on the text with and without the inscription differed where the choices had been made, weakly, and not on a text neither had seen. "
 "The version also adds a slot for works that carry no author in their own fields, aligns the rights language with CC BY 4.0, and moves deposits from Zenodo to the archive's own identifiers.")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "concepts_attested_none": True, "lexical_attested_none": True,
 "related_deposits": [{"deposit": 127, "relation": "SPXI-TLP v2.2, the version this one supersedes"}, {"deposit": 1811, "relation": "the precedent application of the protocol"},
  {"deposit": 1812, "relation": "the SPXI packet form (Appendix B)"}, {"deposit": 1817, "relation": "the most recent application; occasion of the authorless-work slot"}]}}
(R / "data/issue-bodies/SPXI-TLP-v3-packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(out), "chars;", len(body.split()), "body words; detection", z1)
