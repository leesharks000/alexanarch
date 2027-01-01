"""Operator, 2027-01-01 16:47 EST, on the three held captures: "i guess cut them but its relevant that location
personalization is leaking so strongly, that contaminates the capture".

Applied once, 2027-01-01, to run-genesis-fiat.txt, run-lhc-trigger-foreclosure.txt and run-howl-and-other-poems.txt:
each place-identifying string (place names, street addresses, postal codes, phone numbers, a dealer's site address, the
nearby-library list, a store distance) was replaced with the marker [location removed]. The patterns used named the
places themselves, so this file does not keep them: a script that listed them would keep what was cut. What is kept is
in location-removal.json: each file's hash before and after, the number of replacements and the kinds of place signal
(genesis-fiat 44: street address, phone number, dealer site address, road, region, county, township, city, state, postal
code; lhc-trigger-foreclosure 1: state; howl-and-other-poems 2: nearby libraries, store distance).

The first run stopped on a false positive (ISBNs read as phone numbers) after writing two files and before writing the
log; those two before-hashes were restored from the drafts' own notes.source, the hash of each paste as first taken in.

Check that nothing is left, with no place named here: the marker count in each file is at most the recorded replacements
(adjacent markers were collapsed into one), the hashes match the log, and the files are read by eye before seating."""
import json, pathlib, hashlib
H = pathlib.Path(__file__).resolve().parent
L = json.loads((H / "location-removal.json").read_text())
for fn in ("run-genesis-fiat.txt", "run-lhc-trigger-foreclosure.txt", "run-howl-and-other-poems.txt"):
    t = (H / fn).read_text(encoding="utf-8"); e = L[fn]
    assert hashlib.sha256(t.encode("utf-8")).hexdigest() == e["sha256"], fn
    print(fn, "markers", t.count("[location removed]"), "recorded", e["location_personalization"]["replacements"], e["location_personalization"]["kinds"])
