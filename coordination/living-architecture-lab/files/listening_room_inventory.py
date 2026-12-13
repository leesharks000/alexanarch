#!/usr/bin/env python3
"""Listening Room inventory — runs on your own computer; nothing is uploaded.

What it does
  Walks the folders you name and finds every file that may carry sound: audio files, and video files
  (TikTok saves, Google Photos clips, phone videos) that have a sound track. For each file it records its
  SHA-256 fingerprint, size, carrier (audio or video), format, measured length where it can be measured,
  a recording date only where the filename states one, the file's modified time kept separately, and
  every place a byte-identical copy lives.

  Byte-identical copies are merged into one row: a row is a distinct FILE CONTENT, not a distinct
  performance. Two encodings of one performance stay two rows. Relating them is a later step.

What it writes (into the output folder, default ./inventory)
  summary-public.txt      counts only, sources labelled "source 1", "source 2"…: no paths, no filenames.
                          This is the file that can be shared, if Alice chooses.
  summary-private.txt     the same with folder paths; stays with Alice
  inventory.csv / .json   one row per distinct file content, with every path; stays with Alice
  media-candidates.json   rows in the shape of data/media.json in how-to-save-the-world-alexanarch,
                          url empty, rights "pending", consent false, so build.py refuses them until
                          Alice clears each one. "file-…" ids name file contents; they are not
                          identifiers, not AXNs, and do not replace the room's own recording ids.
  cache.jsonl             fingerprints already taken, so a re-run skips unchanged files; files that
                          could not be probed before are probed again once ffprobe is available

Needs
  Python 3.8 or later. ffprobe (part of ffmpeg) on the PATH, to tell audio-bearing videos from silent
  ones and to measure lengths. Without it the script still fingerprints and counts, marks every file
  "not probed", and fills the gaps on a later run.

Use
  python3 listening_room_inventory.py ~/Dropbox/Music "/Volumes/Drive A" ~/Takeout/Google\\ Photos
  python3 listening_room_inventory.py --out ~/Desktop/inventory <folders...>
  python3 listening_room_inventory.py --silence <folders...>     also flags near-silent files (slow)
Google Photos: export with Google Takeout first, then point the script at the unpacked folder.
The script only reads. It never moves, renames, deletes or uploads anything.

v0.2, 13 December 2026, after LABOR's review on issue #1 (audiovisual carriers kept; rows called file
contents; recording date kept apart from modified time; public summary without paths; probe status recorded).
"""
import argparse, csv, datetime as dt, hashlib, json, os, re, shutil, subprocess, sys, time
from collections import Counter, defaultdict

AUDIO = {".mp3", ".m4a", ".aac", ".wav", ".aif", ".aiff", ".flac", ".ogg", ".opus", ".oga", ".wma",
         ".amr", ".3ga", ".caf", ".m4b", ".mka"}
VIDEO = {".mp4", ".mov", ".webm", ".3gp", ".m4v", ".mkv", ".avi"}
SKIP_DIRS = {".git", "node_modules", "__MACOSX", ".Trash", ".Trashes", "$RECYCLE.BIN", "System Volume Information"}
DATE_PATTERNS = [
    re.compile(r"(?<!\d)(20\d{2}|19\d{2})[-_. ]?(0[1-9]|1[0-2])[-_. ]?(0[1-9]|[12]\d|3[01])(?!\d)"),   # 20230514, 2023-05-14
    re.compile(r"(?<!\d)(0[1-9]|1[0-2])[-_. ](0[1-9]|[12]\d|3[01])[-_. ](20\d{2}|19\d{2})(?!\d)"),   # 05-14-2023
]

def fingerprint(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()

def probe(path, ffprobe):
    """-> dict with probe_status: ok | failed | unavailable."""
    if not ffprobe:
        return {"probe_status": "unavailable"}
    try:
        r = subprocess.run([ffprobe, "-v", "error", "-show_entries",
                            "format=duration,bit_rate:stream=codec_type,codec_name,sample_rate,channels:stream_disposition=attached_pic",
                            "-of", "json", path], capture_output=True, text=True, timeout=120)
    except Exception as e:
        return {"probe_status": "failed", "probe_error": type(e).__name__}
    if r.returncode != 0:
        return {"probe_status": "failed", "probe_error": (r.stderr.strip().splitlines() or ["exit %d" % r.returncode])[-1][:200]}
    try:
        j = json.loads(r.stdout or "{}")
    except ValueError:
        return {"probe_status": "failed", "probe_error": "unreadable ffprobe output"}
    fmt = j.get("format") or {}
    streams = j.get("streams") or []
    a = next((s for s in streams if s.get("codec_type") == "audio"), None)
    moving = [s for s in streams if s.get("codec_type") == "video" and not (s.get("disposition") or {}).get("attached_pic")]
    out = {"probe_status": "ok", "has_audio": a is not None, "has_video": bool(moving)}
    try:
        out["seconds"] = round(float(fmt.get("duration")), 2)
    except (TypeError, ValueError):
        pass
    if fmt.get("bit_rate"):
        out["kbps"] = int(int(fmt["bit_rate"]) / 1000)
    if a:
        out["codec"] = a.get("codec_name")
        if a.get("sample_rate"):
            out["sample_rate"] = int(a["sample_rate"])
        if a.get("channels"):
            out["channels"] = a["channels"]
    return out

def levels(path, ffmpeg):
    """Mean and peak level in dB over the whole file (ffmpeg volumedetect)."""
    try:
        r = subprocess.run([ffmpeg, "-hide_banner", "-nostats", "-i", path, "-vn", "-af", "volumedetect", "-f", "null", "-"],
                           capture_output=True, text=True, timeout=3600)
        mean = re.search(r"mean_volume: (-?[\d.]+) dB", r.stderr)
        peak = re.search(r"max_volume: (-?[\d.]+) dB", r.stderr)
        return {"mean_db": float(mean.group(1)) if mean else None, "peak_db": float(peak.group(1)) if peak else None}
    except Exception as e:
        return {"level_error": type(e).__name__}

def filename_date(name):
    for i, p in enumerate(DATE_PATTERNS):
        m = p.search(name)
        if m:
            y, mo, d = (m.group(1), m.group(2), m.group(3)) if i == 0 else (m.group(3), m.group(1), m.group(2))
            try:
                return dt.date(int(y), int(mo), int(d)).isoformat()
            except ValueError:
                pass
    return None

def walk(roots):
    for root in roots:
        root = os.path.abspath(os.path.expanduser(root))
        if not os.path.isdir(root):
            print(f"  not a folder, skipped: {root}", file=sys.stderr)
            continue
        for d, subdirs, files in os.walk(root):
            subdirs[:] = [s for s in subdirs if s not in SKIP_DIRS and not s.startswith(".")]
            for f in files:
                if f.startswith("._"):
                    continue
                ext = os.path.splitext(f)[1].lower()
                if ext in AUDIO or ext in VIDEO:
                    p = os.path.join(d, f)
                    if not os.path.islink(p):
                        yield root, p

def hours(s):
    return round(s / 3600, 1)

def carrier(r):
    ext = os.path.splitext(r["path"])[1].lower()
    if r.get("probe_status") == "failed":
        return "unreadable (probe failed)"
    if r.get("probe_status") != "ok":
        return "video (not probed)" if ext in VIDEO else "audio (not probed)"
    if not r.get("has_audio"):
        return "no sound track"
    return "video" if r.get("has_video") else "audio"

def main():
    ap = argparse.ArgumentParser(description="Inventory sound-bearing files across folders (read-only, local).")
    ap.add_argument("folders", nargs="+")
    ap.add_argument("--out", default="inventory")
    ap.add_argument("--silence", action="store_true", help="also measure levels to flag near-silent files (slow)")
    ap.add_argument("--quiet-db", type=float, default=-50.0, help="peak level below which a file is flagged near-silent")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    ffprobe, ffmpeg = shutil.which("ffprobe"), shutil.which("ffmpeg")
    if not ffprobe:
        print("ffprobe not found: files are fingerprinted and counted, and marked 'not probed' (install ffmpeg and re-run to fill them).", file=sys.stderr)
    cache_path = os.path.join(a.out, "cache.jsonl")
    cache = {}
    if os.path.exists(cache_path):
        with open(cache_path, encoding="utf-8") as f:
            for line in f:
                try:
                    r = json.loads(line)
                    cache[(r["path"], r["bytes"], r["mtime"])] = r
                except Exception:
                    pass
    files = list(walk(a.folders))
    print(f"{len(files)} candidate files found in {len(a.folders)} folder(s).")
    rows, t0 = [], time.time()
    with open(cache_path, "a", encoding="utf-8") as cf:
        for i, (root, p) in enumerate(files, 1):
            try:
                st = os.stat(p)
            except OSError:
                continue
            key = (p, st.st_size, int(st.st_mtime))
            r = dict(cache.get(key) or {})
            changed = False
            if not r:
                r = {"path": p, "root": root, "bytes": st.st_size, "mtime": int(st.st_mtime), "sha256": fingerprint(p)}
                changed = True
            # probe if never probed (or cached by v0.1), or if it was cached before ffprobe was available
            if "probe_status" not in r or (r["probe_status"] == "unavailable" and ffprobe):
                for k in ("has_audio", "has_video", "seconds", "kbps", "codec", "sample_rate", "channels", "probe_error"):
                    r.pop(k, None)
                r.update(probe(p, ffprobe)); changed = True
            if a.silence and ffmpeg and r.get("has_audio") and "peak_db" not in r and "level_error" not in r:
                r.update(levels(p, ffmpeg)); changed = True
            r["root"] = root
            if changed:
                cf.write(json.dumps(r, ensure_ascii=False) + "\n"); cf.flush()
            rows.append(r)
            if i % 100 == 0 or i == len(files):
                print(f"  {i}/{len(files)}  ({(time.time() - t0)/60:.1f} min)", flush=True)
    for r in rows:
        r["carrier"] = carrier(r)
    kept = [r for r in rows if r["carrier"] != "no sound track"]
    by = defaultdict(list)
    for r in kept:
        by[r["sha256"]].append(r)
    roots = sorted({r["root"] for r in rows})
    label = {root: f"source {i}" for i, root in enumerate(roots, 1)}
    rec = []
    for h, copies in by.items():
        copies.sort(key=lambda r: (r["mtime"], r["path"]))
        dated = [(filename_date(os.path.basename(c["path"])), c) for c in copies]
        dated = [(d, c) for d, c in dated if d]
        first = dated[0][1] if dated else copies[0]
        e = {"file_id": "file-" + h[:12], "sha256": h, "name": os.path.splitext(os.path.basename(first["path"]))[0],
             "recording_date": dated[0][0] if dated else None, "date_basis": "filename" if dated else "unknown",
             "file_modified": dt.datetime.fromtimestamp(min(c["mtime"] for c in copies)).date().isoformat(),
             "carrier": first["carrier"], "seconds": first.get("seconds"), "bytes": first["bytes"], "codec": first.get("codec"),
             "kbps": first.get("kbps"), "sample_rate": first.get("sample_rate"), "channels": first.get("channels"),
             "probe_status": first.get("probe_status"), "probe_error": first.get("probe_error"),
             "copies": len(copies), "paths": [c["path"] for c in copies], "sources": sorted({label[c["root"]] for c in copies})}
        if a.silence:
            e["peak_db"], e["mean_db"] = first.get("peak_db"), first.get("mean_db")
            e["near_silent"] = first.get("peak_db") is not None and first["peak_db"] < a.quiet_db
        rec.append(e)
    rec.sort(key=lambda e: (e["recording_date"] or "9999", e["file_modified"], e["name"]))
    with open(os.path.join(a.out, "inventory.json"), "w", encoding="utf-8") as f:
        json.dump(rec, f, ensure_ascii=False, indent=1)
    cols = ["file_id", "recording_date", "date_basis", "file_modified", "name", "carrier", "seconds", "bytes", "codec", "kbps",
            "copies", "probe_status", "sha256"] + (["peak_db", "near_silent"] if a.silence else []) + ["first_path"]
    with open(os.path.join(a.out, "inventory.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(cols)
        for e in rec:
            w.writerow([e.get(c) if c != "first_path" else e["paths"][0] for c in cols])
    cand = [{"id": e["file_id"], "title": e["name"], "date": e["recording_date"] or "", "url": "", "bytes": e["bytes"],
             "sha256": e["sha256"], "rights": "pending", "consent": False} for e in rec]
    with open(os.path.join(a.out, "media-candidates.json"), "w", encoding="utf-8") as f:
        json.dump(cand, f, ensure_ascii=False, indent=1)

    def summary(private):
        secs = [e["seconds"] for e in rec if e.get("seconds")]
        ps = Counter(r.get("probe_status") for r in rows)
        car = Counter(r["carrier"] for r in rows)
        L = [f"Listening Room inventory — {dt.datetime.now().isoformat(timespec='minutes')} — "
             + ("PRIVATE: contains folder paths; keep with the custodian" if private else "public summary: counts only")]
        L.append("Sources read: " + ("; ".join(f"{label[r]} = {r}" for r in roots) if private else ", ".join(label[r] for r in roots)))
        L += ["",
              f"Candidate files found:               {len(rows)}",
              f"  audio files:                       {car.get('audio', 0)}",
              f"  video files with a sound track:    {car.get('video', 0)}",
              f"  not probed (audio / video):        {car.get('audio (not probed)', 0)} / {car.get('video (not probed)', 0)}",
              f"  unreadable (probe failed):         {car.get('unreadable (probe failed)', 0)}",
              f"  no sound track (left out):         {car.get('no sound track', 0)}",
              f"Probe status: ok {ps.get('ok', 0)}, failed {ps.get('failed', 0)}, ffprobe unavailable {ps.get('unavailable', 0)}",
              "",
              f"Distinct file contents:              {len(rec)}   (byte-identical copies merged; not a count of performances:",
              f"                                     two encodings of one performance remain two)",
              f"Byte-identical extra copies:         {len(kept) - len(rec)}",
              f"Length measured:                     {len(secs)} of {len(rec)}, {hours(sum(secs))} hours",
              f"Length unknown:                      {len(rec) - len(secs)}",
              f"Total size (distinct contents):      {round(sum(e['bytes'] for e in rec) / 1e9, 1)} GB",
              f"Recording date from filename:        {sum(1 for e in rec if e['recording_date'])}; unknown: {sum(1 for e in rec if not e['recording_date'])}"]
        if secs:
            s = sorted(secs)
            L.append(f"Length: shortest {round(s[0])} s, median {round(s[len(s)//2])} s, longest {hours(s[-1])} h; "
                     f"under 30 s: {sum(x < 30 for x in s)}; over 1 h: {sum(x >= 3600 for x in s)}")
        if a.silence:
            L.append(f"Near-silent (peak under {a.quiet_db} dB): {sum(1 for e in rec if e.get('near_silent'))}")
        L += ["", "By recording year (filename dates only; contents, measured hours):"]
        yr = defaultdict(lambda: [0, 0.0])
        for e in rec:
            y = (e["recording_date"] or "unknown")[:4] if e["recording_date"] else "unknown"
            yr[y][0] += 1; yr[y][1] += e.get("seconds") or 0
        L += [f"  {y:<8} {n:>6}  {hours(sx):>8} h" for y, (n, sx) in sorted(yr.items())]
        L += ["", "By carrier and format:"] + [f"  {k[0]:<22} {k[1] or 'unknown':<10} {v}" for k, v in
                                               Counter((e["carrier"], e.get("codec")) for e in rec).most_common()]
        L += ["", "By source (files found; distinct contents there; contents found only there):"]
        for root in roots:
            n = sum(1 for r in rows if r["root"] == root)
            d = sum(1 for e in rec if label[root] in e["sources"])
            only = sum(1 for e in rec if e["sources"] == [label[root]])
            L.append(f"  {label[root] if not private else label[root] + ' (' + root + ')'}: {n} files, {d} contents, {only} only here")
        L += ["", "A row is a distinct file content. The room's own recording ids are untouched; file-… ids are not identifiers.",
              "media-candidates.json is not a release: every row is rights pending, consent false."]
        return "\n".join(L) + "\n"
    open(os.path.join(a.out, "summary-private.txt"), "w", encoding="utf-8").write(summary(True))
    pub = summary(False)
    open(os.path.join(a.out, "summary-public.txt"), "w", encoding="utf-8").write(pub)
    print(pub)
    print(f"Written to {os.path.abspath(a.out)}  (share only summary-public.txt, if Alice chooses)")

if __name__ == "__main__":
    main()
