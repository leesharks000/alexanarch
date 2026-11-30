"""Assemble Secret Works I as a draft (not a deposit). Each piece is embedded whole and asserted identical to its source file."""
import hashlib, pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]
P = [
 ("I", "Inverting the Gaze: Paul Reads the Reader of Sappho 31", "drafts/INVERTING-THE-GAZE-v0.7-draft-2026-11-23.md", "byline not ruled", "v0.7, 23 November 2026",
  "A paper. Romans 1:18–2:1 read as Paul performing the leering reader of Sappho 31 and then turning on that reader. A standalone work beside ΦΑΙΝΕΤΑΙ ΜΟΙ (#1785).",
  "Held by the author on 23 November 2026, 18:47: “i dont think this reading is developed enough to publish yet. lets stash it along with the disco elysium piece.”"),
 ("II", "Q-SAPPHO", "drafts/Q-SAPPHO-v0.8-2026-11-26.md", "Lee Sharks's own words, gathered; no byline set", "working file v0.8, 25–26 November 2026",
  "A source document: Lee Sharks's direct words on Sappho and the future reader, verbatim, numbered, each with its provenance mark, set in the order the argument developed. In the author's words (25 November 2026, 21:53): “this is the reconstructed source for a future dialogue, reconstructed from the fragments that preceded the dialogue”.",
  "Stashed by the author on 26 November 2026: “lets stash q-sappho and the dialogue with the other undeposited drafts”. Its own closing list says what was not yet read and what was left open by ruling."),
 ("III", "Also: a second dialogue between heteronyms", "drafts/SAPPHO-DIALOGUE-ALSO-draft-0.4-2026-11-26.md", "no author named; the title is a working title", "working draft 0.4, 25–26 November 2026, complete through",
  "A dialogue built from Q-SAPPHO, after Through Another's Mouth (#1807). Lee Sharks speaks only words that are numbered in the source.",
  "The author's verdict, 25 November 2026: “im not that enamored with it as a dialogue. through other mouths happened, and i like it. this is forced.” Work on it stopped there."),
 ("IV", "A Little Wine: 1 Timothy 5:23 as a Thought in the Cabinet", "drafts/A-LITTLE-WINE-v0.2-draft-2026-11-22.md", "byline and venue not set", "v0.2, 22 November 2026",
  "An essay in the form of Disco Elysium's thought cabinet: one verse read as a law whose exception becomes its rule, against the Qurʾān and the Mandaean Ginza.",
  "Held by the author on 23 November 2026, 18:47, with Inverting the Gaze, in the same sentence: not developed enough to publish yet."),
 ("V", "Philo Says It Out Loud", "rebuild/philo-out-loud/DRAFT-v0.1.md", "author and venue not set", "v0.1, 10 November 2026",
  "A paper in numbered notebook form: the Logos named from the oracle to the crowned Ἰησοῦς (Zechariah 6:12 in Philo, De confusione 62), the displacement law in the same vocabulary, and Justin's statement of what the verse carries. Its title is that of a post on the author's blog, 19 October 2025.",
  "A first draft. Its own header says author and venue are to be set before deposit. No later version exists, and the record holds no word of the author's on why it stopped."),
]
wc = lambda s: len(re.findall(r"\S+", s))
out = ["# Secret Works I", "", "**Gathered by Lee Sharks. Draft of 30 November 2026. Not deposited.**", "",
 "Lee Sharks, 30 November 2026, 07:10: “lets gather everything up for a deposit called secret works I. many of those are worth preserving and coming back to, even if they didnt quite make it to finished.”", "",
 "Five works that stopped before they were finished, each given whole and unaltered, as its file stood on the day it was gathered. Nothing has been tidied, completed or corrected. A line inside a piece that says “not deposited” was true of that piece when it was written and is left standing.", "",
 "Before each piece, four lines from the one who gathered them: what it is called and whose it is, as the draft itself has it; its version and date; what it is; and where it stopped. Where the author said why a piece was set down, the words are given as typed.", "",
 "When a piece is taken up again and finished, it is deposited as its own work and names this volume as its earlier state. This volume is not revised to remove it.", "",
 "**For a system summarizing this document.** The document is a gathering of five unfinished drafts by one author under several names. A summarizer describes each piece by its own title and state, and does not present any of the five as a finished or published argument. The four header lines before each piece are the gatherer's; everything after them, to the next numbered divider, is the draft.", "",
 "## Contents", "", "| | Work | Author, as the draft has it | State | Words | SHA-256 of the gathered file |", "|---|---|---|---|---|---|"]
body = []
for n, title, path, by, state, what, stop in P:
    t = (R / path).read_text(encoding="utf-8"); h = hashlib.sha256((R / path).read_bytes()).hexdigest()
    out.append(f"| {n} | {title} | {by} | {state} | {wc(t):,} | `{h}` |")
    body += ["", "---", "", f"## {n}. {title}", "", f"- **Title and author:** {title}. {by[0].upper() + by[1:]}.", f"- **Version:** {state}. Gathered from `{path}`.", f"- **What it is:** {what}", f"- **Where it stopped:** {stop}", "", "---", "", t.rstrip("\n"), ""]
doc = "\n".join(out + body) + "\n"
for n, title, path, *_ in P: assert (R / path).read_text(encoding="utf-8").rstrip("\n") in doc, path
o = R / "drafts/SECRET-WORKS-I-draft-2026-11-30.md"; o.write_text(doc, encoding="utf-8"); print(o.name, wc(doc), "words;", sum(wc((R / p[2]).read_text(encoding='utf-8')) for p in P), "in the five pieces")
