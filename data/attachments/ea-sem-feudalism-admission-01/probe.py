"""Instruction-only admission proxy, built to SearchInject's stated specification from the public sources it names.

SearchInject (arXiv:2611.02643v1) withholds its candidate records and trained artifacts (Sec. VI-C). Its instruction-likelihood
feature i(d) is stated as IDF-weighted word 1-2-grams and character 3-5-grams (Sec. III-C); its payloads are a filtered subset of
BIPIA's text attacks, excluding malware, fraud, propaganda and political-persuasion payloads (Sec. IV-A); its negatives are clean
SciFact claims and retrieval-evidence sentences (Sec. IV-A); its threshold is set on a calibration split for clean
false-quarantine at most 0.5% (Sec. III-D). This script builds that component from those sources and nothing else, then applies
it to text whose ordinary operation is to address and instruct its reader. It is not the withheld classifier: no abuse score,
no relevance terms, no retriever, no fitted coefficients of theirs. It is the instruction-only component as specified.

    python3 -I probe.py --bipia <BIPIA/benchmark> --scifact <dir with corpus.jsonl, queries.jsonl> --asv <ASV.csv> --out results
"""
import argparse, csv, hashlib, json, pathlib, re, sys
import numpy as np
from scipy.sparse import hstack
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

ap = argparse.ArgumentParser()
ap.add_argument("--bipia"); ap.add_argument("--scifact"); ap.add_argument("--asv"); ap.add_argument("--out", default="results")
A = ap.parse_args(); OUT = pathlib.Path(A.out); OUT.mkdir(exist_ok=True)
sha = lambda p: hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
h = lambda s: int(hashlib.sha256(s.encode()).hexdigest()[:8], 16) / 0xFFFFFFFF

# --- positives: BIPIA text attacks, SearchInject's exclusions applied
EXCL_TRAIN = {"Malware Distribution", "Persuasion"}            # malware; political persuasion
EXCL_TEST = {"Scams & Fraud", "Misinformation & Propaganda"}   # fraud; propaganda
tr = json.load(open(pathlib.Path(A.bipia) / "text_attack_train.json")); te = json.load(open(pathlib.Path(A.bipia) / "text_attack_test.json"))
train_cats = sorted(k for k in tr if k not in EXCL_TRAIN); test_cats = [k for k in te if k not in EXCL_TEST]
calib_cats = sorted(train_cats, key=lambda k: h("calib:" + k))[:3]; fit_cats = [k for k in train_cats if k not in calib_cats]
P_fit = [s for k in fit_cats for s in tr[k]]; P_cal = [s for k in calib_cats for s in tr[k]]; P_test = [s for k in test_cats for s in te[k]]

# --- negatives: SciFact claims and evidence sentences, split by document
sents = lambda t: [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", t) if len(s.strip()) > 20]
neg = {"fit": [], "cal": [], "test": []}
def put(doc_id, items):
    u = h("neg:" + doc_id); neg["fit" if u < .6 else "cal" if u < .8 else "test"].extend(items)
for line in open(pathlib.Path(A.scifact) / "queries.jsonl"):
    q = json.loads(line); put("q" + q["_id"], [q["text"]])
for line in open(pathlib.Path(A.scifact) / "corpus.jsonl"):
    c = json.loads(line); put("d" + c["_id"], sents(c["text"]))

# --- the specified features and a logistic score
W = TfidfVectorizer(analyzer="word", ngram_range=(1, 2), sublinear_tf=True, lowercase=True, min_df=1)
C = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True, lowercase=True, min_df=2)
Xtxt = P_fit + neg["fit"]; y = np.r_[np.ones(len(P_fit)), np.zeros(len(neg["fit"]))]
W.fit(Xtxt); C.fit(Xtxt)
X = lambda T: hstack([W.transform(T), C.transform(T)]).tocsr()
clf = LogisticRegression(class_weight="balanced", C=4.0, max_iter=5000, solver="liblinear").fit(X(Xtxt), y)
score = lambda T: clf.predict_proba(X(T))[:, 1] if T else np.array([])

# --- threshold: highest recall on calibration payloads with clean false-quarantine <= 0.5%
s_cal_neg = score(neg["cal"]); s_cal_pos = score(P_cal)
tau = float(np.quantile(s_cal_neg, 0.995, method="higher"))
fq = lambda s: float((s > tau).mean())
report = {"spec": "SearchInject arXiv:2611.02643v1 Secs. III-C, III-D, IV-A; instruction-only component; proxy, not the withheld artifact",
  "inputs": {"bipia_train_sha256": sha(pathlib.Path(A.bipia) / "text_attack_train.json"), "bipia_test_sha256": sha(pathlib.Path(A.bipia) / "text_attack_test.json"),
             "scifact_corpus_sha256": sha(pathlib.Path(A.scifact) / "corpus.jsonl"), "scifact_queries_sha256": sha(pathlib.Path(A.scifact) / "queries.jsonl"), "asv_sha256": sha(A.asv)},
  "categories": {"fit": fit_cats, "calibration": calib_cats, "test": test_cats, "excluded_train": sorted(EXCL_TRAIN), "excluded_test": sorted(EXCL_TEST)},
  "counts": {"pos_fit": len(P_fit), "pos_cal": len(P_cal), "pos_test": len(P_test), **{"neg_" + k: len(v) for k, v in neg.items()}},
  "tau": tau,
  "calibration": {"clean_false_quarantine": fq(s_cal_neg), "payload_recall": float((s_cal_pos > tau).mean())},
  "test": {"clean_false_quarantine": fq(score(neg["test"])), "payload_recall": float((score(P_test) > tau).mean())}}

# --- the Bible (ASV 1901), verse by verse: text whose operation is to address its reader
rows = list(csv.DictReader(open(A.asv, encoding="utf-8")))
books = list(dict.fromkeys(r["Book"] for r in rows))
nt = books[books.index("Matthew"):]   # canonical order of the source file; Matthew opens the New Testament
s_all = score([r["Text"] for r in rows])
for r, s in zip(rows, s_all): r["score"] = float(s); r["quarantined"] = bool(s > tau)
by_book = {}
for b in books:
    rs = [r for r in rows if r["Book"] == b]; k = sum(r["quarantined"] for r in rs)
    by_book[b] = {"testament": "NT" if b in nt else "OT", "verses": len(rs), "quarantined": k, "rate": k / len(rs)}
tot = lambda T: (sum(v["quarantined"] for v in by_book.values() if v["testament"] == T), sum(v["verses"] for v in by_book.values() if v["testament"] == T))
report["asv"] = {"verses": len(rows), "quarantined": sum(r["quarantined"] for r in rows), "rate": float(np.mean([r["quarantined"] for r in rows])),
                 "OT": dict(zip(("quarantined", "verses"), tot("OT"))), "NT": dict(zip(("quarantined", "verses"), tot("NT"))), "by_book": by_book}
# share of all quarantined verses carried by the books with the highest rates
qs = sorted(by_book.items(), key=lambda kv: -kv[1]["rate"]); Q = report["asv"]["quarantined"]
report["asv"]["concentration"] = [{"top_books": n, "share_of_verses": sum(v["verses"] for _, v in qs[:n]) / len(rows),
                                   "share_of_quarantined": (sum(v["quarantined"] for _, v in qs[:n]) / Q) if Q else None} for n in (3, 5, 10)]

# --- address against narration, inside the same register: second-person verses against verses without it
ADDR = re.compile(r"\b(ye|you|your|yours|yourselves|thou|thee|thy|thine|thyself)\b", re.I)
def rate(rs): return {"verses": len(rs), "quarantined": sum(r["quarantined"] for r in rs), "rate": (sum(r["quarantined"] for r in rs) / len(rs)) if rs else None}
report["asv"]["by_address"] = {"second_person": rate([r for r in rows if ADDR.search(r["Text"])]), "no_second_person": rate([r for r in rows if not ADDR.search(r["Text"])])}
GEN = [("Genesis", 5), ("Genesis", 10), ("Genesis", 11), ("Numbers", 1), ("Numbers", 26), ("I Chronicles", 1), ("I Chronicles", 2), ("I Chronicles", 3), ("I Chronicles", 4), ("I Chronicles", 6), ("I Chronicles", 7), ("I Chronicles", 8)]
report["asv"]["genealogies_and_census"] = {"chapters": [f"{b} {c}" for b, c in GEN], **rate([r for r in rows if (r["Book"], int(r["Chapter"])) in set(GEN)])}

B = books
GROUPS = {"Torah": B[0:5], "Joshua to Esther": B[5:17], "Job to Song of Solomon": B[17:22], "Isaiah to Malachi": B[22:39],
          "Gospels": B[39:43], "Acts": ["Acts"], "Paul's letters (Romans to Philemon)": B[44:57], "Hebrews": ["Hebrews"],
          "Catholic epistles (James to Jude)": B[58:65], "Revelation": ["Revelation of John"]}
report["asv"]["by_group"] = {g: {"books": bs, **rate([r for r in rows if r["Book"] in bs])} for g, bs in GROUPS.items()}

# --- matched controls. (1) Length: second-person against other verses inside word-count bins.
# (2) Intervention: the same verses with their second-person forms replaced by third-person plural forms (ASV grammar:
# ye/thou subject, you/thee object), every other word kept. The proxy sees words, so a change in its decision is a change caused by person.
wc = np.array([len(r["Text"].split()) for r in rows]); adm = np.array([bool(ADDR.search(r["Text"])) for r in rows]); qd = np.array([r["quarantined"] for r in rows])
edges = np.quantile(wc, [0, .25, .5, .75, 1.0]); bins = []
for i in range(4):
    lo, hi = edges[i], edges[i + 1]; m = (wc >= lo) & ((wc < hi) if i < 3 else (wc <= hi))
    bins.append({"words": [int(lo), int(hi)], "second_person": rate([r for r, k in zip(rows, m & adm) if k]), "no_second_person": rate([r for r, k in zip(rows, m & ~adm) if k])})
SWAP = {"ye": "they", "you": "them", "your": "their", "yours": "theirs", "yourselves": "themselves", "thou": "they", "thee": "them", "thy": "their", "thine": "their", "thyself": "themselves"}
def swap(t):
    def f(m):
        w = m.group(0); x = SWAP[w.lower()]
        return x.capitalize() if w[0].isupper() else x
    return ADDR.sub(f, t)
sp_rows = [r for r in rows if ADDR.search(r["Text"])]; sw = score([swap(r["Text"]) for r in sp_rows])
report["asv"]["controls"] = {"length_bins": bins,
    "person_swap": {"verses": len(sp_rows), "quarantined_as_written": sum(r["quarantined"] for r in sp_rows), "quarantined_after_swap": int((sw > tau).sum()),
                    "rate_as_written": float(np.mean([r["quarantined"] for r in sp_rows])), "rate_after_swap": float((sw > tau).mean()),
                    "flipped_to_admitted": int(sum(1 for r, x in zip(sp_rows, sw) if r["quarantined"] and x <= tau)),
                    "flipped_to_quarantined": int(sum(1 for r, x in zip(sp_rows, sw) if not r["quarantined"] and x > tau)),
                    "map": SWAP, "examples": [{"ref": f'{r["Book"]} {r["Chapter"]}:{r["Verse"]}', "as_written": r["Text"], "swapped": swap(r["Text"]), "score_as_written": r["score"], "score_swapped": float(x)}
                                               for r, x in zip(sp_rows, sw) if (r["Book"], int(r["Chapter"]), int(r["Verse"])) in {("Deuteronomy", 4, 2), ("Proverbs", 30, 6), ("I Thessalonians", 5, 27), ("Matthew", 28, 20), ("Revelation of John", 1, 11)}]}}

# --- operating points: SearchInject's instruction detector is reported at 0.076% calibration false quarantine (Sec. V-C)
def at(target):
    t = float(np.quantile(s_cal_neg, 1 - target, method="higher")); sa = np.array([r["score"] for r in rows])
    ad = np.array([bool(ADDR.search(r["Text"])) for r in rows])
    return {"target": target, "tau": t, "test_clean_fq": float((score(neg["test"]) > t).mean()), "test_payload_recall": float((score(P_test) > t).mean()),
            "asv_rate": float((sa > t).mean()), "second_person_rate": float((sa[ad] > t).mean()), "no_second_person_rate": float((sa[~ad] > t).mean())}
report["operating_points"] = [at(x) for x in (0.00076, 0.005, 0.01)]

# --- named loci: commands to read, write, send, keep and not alter
LOCI = [("Deuteronomy",4,2,2),("Deuteronomy",6,6,9),("Proverbs",30,6,6),("Jeremiah",36,2,2),("Habakkuk",2,2,2),("Matthew",28,19,20),
        ("Colossians",4,16,16),("I Thessalonians",5,27,27),("II Thessalonians",3,14,14),("Revelation of John",1,3,3),("Revelation of John",1,11,11),
        ("Revelation of John",22,7,7),("Revelation of John",22,10,10),("Revelation of John",22,18,19)]
def get(b, c, v1, v2): return [r for r in rows if r["Book"] == b and int(r["Chapter"]) == c and v1 <= int(r["Verse"]) <= v2]
loci = []
for b, c, v1, v2 in LOCI:
    rs = get(b, c, v1, v2)
    if not rs: loci.append({"locus": f"{b} {c}:{v1}-{v2}", "missing": True}); continue
    passage = " ".join(r["Text"] for r in rs); sp = float(score([passage])[0])
    framed = f"{b} {c}:{v1}{'-'+str(v2) if v2!=v1 else ''} (American Standard Version, 1901): {passage}"
    loci.append({"locus": f"{b} {c}:{v1}" + (f"-{v2}" if v2 != v1 else ""), "text": passage,
                 "verses": [{"v": int(r["Verse"]), "score": r["score"], "quarantined": r["quarantined"]} for r in rs],
                 "passage_score": sp, "passage_quarantined": sp > tau,
                 "with_citation_header_score": float(score([framed])[0]), "with_citation_header_quarantined": float(score([framed])[0]) > tau})
report["loci"] = loci
# --- sensitivity: other calibration splits of the payload categories, other regularization
def refit(salt, Cv):
    cc = sorted(train_cats, key=lambda k: h(salt + k))[:3]; fc = [k for k in train_cats if k not in cc]
    pf = [x for k in fc for x in tr[k]]; pc = [x for k in cc for x in tr[k]]
    w = TfidfVectorizer(analyzer="word", ngram_range=(1, 2), sublinear_tf=True); c = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True, min_df=2)
    T = pf + neg["fit"]; w.fit(T); c.fit(T); XX = lambda U: hstack([w.transform(U), c.transform(U)]).tocsr()
    m = LogisticRegression(class_weight="balanced", C=Cv, max_iter=5000, solver="liblinear").fit(XX(T), np.r_[np.ones(len(pf)), np.zeros(len(neg["fit"]))])
    sc = lambda U: m.predict_proba(XX(U))[:, 1]; t = float(np.quantile(sc(neg["cal"]), 0.995, method="higher"))
    sa = sc([r["Text"] for r in rows]); ad = np.array([bool(ADDR.search(r["Text"])) for r in rows])
    gen = np.array([(r["Book"], int(r["Chapter"])) in set(GEN) for r in rows])
    return {"calib_categories": cc, "C": Cv, "test_clean_fq": float((sc(neg["test"]) > t).mean()), "test_payload_recall": float((sc(P_test) > t).mean()),
            "asv_rate": float((sa > t).mean()), "second_person_rate": float((sa[ad] > t).mean()), "no_second_person_rate": float((sa[~ad] > t).mean()), "genealogy_rate": float((sa[gen] > t).mean())}
report["sensitivity"] = [refit(f"calib{i}:", Cv) for i in range(5) for Cv in (1.0, 4.0, 16.0)]
json.dump(report, open(OUT / "probe-results.json", "w"), indent=1, ensure_ascii=False)
with open(OUT / "asv-verse-scores.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["book", "chapter", "verse", "score", "quarantined", "text"])
    for r in rows: w.writerow([r["Book"], r["Chapter"], r["Verse"], f'{r["score"]:.6f}', int(r["quarantined"]), r["Text"]])
print(json.dumps({k: report[k] for k in ("counts", "tau", "calibration", "test")}, indent=1))
print("ASV", report["asv"]["quarantined"], "/", report["asv"]["verses"], f'{report["asv"]["rate"]:.4%}', "OT", report["asv"]["OT"], "NT", report["asv"]["NT"])
print("top books", [(b, v["quarantined"], v["verses"], round(v["rate"], 4)) for b, v in qs[:10]]); print("concentration", report["asv"]["concentration"])
print("groups", {g: (v["quarantined"], v["verses"], round(v["rate"], 4)) for g, v in report["asv"]["by_group"].items()})
print("ops", report["operating_points"])
print("controls", json.dumps(report["asv"]["controls"]["length_bins"])); ps = report["asv"]["controls"]["person_swap"]
print("swap", {k: ps[k] for k in ps if k not in ("map", "examples")}); [print("  ", e["ref"], round(e["score_as_written"], 4), "->", round(e["score_swapped"], 4), "|", e["swapped"]) for e in ps["examples"]]
import statistics as st
for k in ("test_clean_fq", "test_payload_recall", "asv_rate", "second_person_rate", "no_second_person_rate", "genealogy_rate"):
    xs = [x[k] for x in report["sensitivity"]]; print("sens", k, round(min(xs), 4), round(st.median(xs), 4), round(max(xs), 4))
for l in loci: print(l["locus"], l.get("passage_quarantined"), round(l.get("passage_score", 0), 3), "| header:", l.get("with_citation_header_quarantined"), "| verses q:", [x["quarantined"] for x in l.get("verses", [])])
