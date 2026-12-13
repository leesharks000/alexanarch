#!/usr/bin/env python3
"""Listening Room inventory — runs on your own computer; nothing is uploaded.

What it does
  Walks the folders you name, finds every audio file, and records for each one:
  its SHA-256 (the file's fingerprint), size, length, format, a date (from the filename
  if it carries one, otherwise the file's modified time), and every place a copy lives.
  Copies of the same recording in Dropbox, a Google Takeout export and a hard drive
  are collapsed into one row with all their paths.

What it writes (into the output folder, default ./inventory)
  summary.txt             total hours, distinct recordings, duplicates, by year, by format, by folder
  inventory.csv           one row per distinct recording (opens in any spreadsheet)
  inventory.json          the same, with every path of every copy
  media-candidates.json   rows in the shape of data/media.json in how-to-save-the-world-alexanarch,
                          with url empty, rights "pending" and consent false — so build.py will refuse
                          them until each one is cleared by you. Nothing here is a release.
  cache.jsonl             fingerprints already taken; a re-run skips files that have not changed

Needs
  Python 3.8 or later. For lengths and formats, ffprobe (part of ffmpeg) on the PATH;
  without it the script still fingerprints and counts, and leaves length blank.

Use
  python3 listening_room_inventory.py ~/Dropbox/Music "/Volumes/Drive A" ~/Takeout/Google\\ Photos
  python3 listening_room_inventory.py --out ~/Desktop/inventory <folders...>
  python3 listening_room_inventory.py --silence <folders...>     also flags near-silent recordings
                                                                  (reads every file through; slow)
Google Photos: export with Google Takeout first, then point the script at the unpacked folder.
The script only reads. It never moves, renames, deletes or uploads anything.
"""
import argparse, csv, datetime as dt, hashlib, json, os, re, shutil, subprocess, sys, time
from collections import Counter, defaultdict

AUDIO = {".mp3", ".m4a", ".aac", ".wav", ".aif", ".aiff", ".flac", ".ogg", ".opus", ".oga", ".wma",
         ".amr", ".3gp", ".3ga", ".caf", ".m4b", ".webm", ".mka", ".mp4", ".mov"}
VIDEO_LIKE = {".mp4", ".mov", ".webm", ".3gp"}          # kept only if ffprobe finds an audio stream and no video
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
    if not ffprobe:
        return {}
    try:
        r = subprocess.run([ffprobe, "-v", "error", "-show_entries",
                            "format=duration,bit_rate,format_name:stream=codec_type,codec_name,sample_rate,channels",
                            "-of", "json", path], capture_output=True, text=True, timeout=120)
        j = json.loads(r.stdout or "{}")
    except Exception as e:
        return {"probe_error": type(e).__name__}
    fmt = j.get("format") or {}
    streams = j.get("streams") or []
    a = next((s for s in streams if s.get("codec_type") == "audio"), {})
    out = {"has_audio": bool(a), "has_video": any(s.get("codec_type") == "video" and s.get("codec_name") not in ("mjpeg", "png") for s in streams)}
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

def silence(path, ffmpeg):
    """Mean and peak level in dB over the whole file (ffmpeg volumedetect)."""
    try:
        r = subprocess.run([ffmpeg, "-hide_banner", "-nostats", "-i", path, "-vn", "-af", "volumedetect", "-f", "null", "-"],
                           capture_output=True, text=True, timeout=3600)
        mean = re.search(r"mean_volume: (-?[\d.]+) dB", r.stderr)
        peak = re.search(r"max_volume: (-?[\d.]+) dB", r.stderr)
        return {"mean_db": float(mean.group(1)) if mean else None, "peak_db": float(peak.group(1)) if peak else None}
    except Exception as e:
        return {"level_error": type(e).__name__}

def date_of(name, mtime):
    for i, p in enumerate(DATE_PATTERNS):
        m = p.search(name)
        if m:
            y, mo, d = (m.group(1), m.group(2), m.group(3)) if i == 0 else (m.group(3), m.group(1), m.group(2))
            try:
                return dt.date(int(y), int(mo), int(d)).isoformat(), "filename"
            except ValueError:
                pass
    return dt.datetime.fromtimestamp(mtime).date().isoformat(), "modified time"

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
                if os.path.splitext(f)[1].lower() in AUDIO:
                    p = os.path.join(d, f)
                    if not os.path.islink(p):
                        yield root, p

def hours(s):
    return round(s / 3600, 1)

def main():
    ap = argparse.ArgumentParser(description="Inventory audio recordings across folders (read-only, local).")
    ap.add_argument("folders", nargs="+")
    ap.add_argument("--out", default="inventory")
    ap.add_argument("--silence", action="store_true", help="also measure levels to flag near-silent files (slow)")
    ap.add_argument("--quiet-db", type=float, default=-50.0, help="peak level below which a file is flagged near-silent")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    ffprobe, ffmpeg = shutil.which("ffprobe"), shutil.which("ffmpeg")
    if not ffprobe:
        print("ffprobe not found: lengths and formats will be blank (install ffmpeg to fill them).", file=sys.stderr)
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
    print(f"{len(files)} audio files found in {len(a.folders)} folder(s).")
    rows, t0 = [], time.time()
    with open(cache_path, "a", encoding="utf-8") as cf:
        for i, (root, p) in enumerate(files, 1):
            try:
                st = os.stat(p)
            except OSError:
                continue
            key = (p, st.st_size, int(st.st_mtime))
            r = cache.get(key)
            if r is None or (a.silence and "peak_db" not in r and "level_error" not in r):
                r = r or {"path": p, "root": root, "bytes": st.st_size, "mtime": int(st.st_mtime), "sha256": fingerprint(p)}
                if "seconds" not in r and "probe_error" not in r:
                    r.update(probe(p, ffprobe))
                if a.silence and ffmpeg:
                    r.update(silence(p, ffmpeg))
                cf.write(json.dumps(r, ensure_ascii=False) + "\n"); cf.flush()
            rows.append(r)
            if i % 100 == 0 or i == len(files):
                el = time.time() - t0
                print(f"  {i}/{len(files)}  ({el/60:.1f} min)", flush=True)
    # one row per distinct recording
    by = defaultdict(list)
    for r in rows:
        ext = os.path.splitext(r["path"])[1].lower()
        if ext in VIDEO_LIKE and (r.get("has_video") or r.get("has_audio") is False):
            continue                                       # a video, or no sound: not a recording for the room
        by[r["sha256"]].append(r)
    rec = []
    for h, copies in by.items():
        copies.sort(key=lambda r: (r["mtime"], r["path"]))
        # name and date the recording from a copy whose filename carries a date, if any copy does
        dated = [c for c in copies if date_of(os.path.basename(c["path"]), c["mtime"])[1] == "filename"]
        first = (dated or copies)[0]
        name = os.path.basename(first["path"])
        date, basis = date_of(name, min(c["mtime"] for c in copies))
        e = {"sha256": h, "title": os.path.splitext(name)[0], "date": date, "date_from": basis,
             "seconds": first.get("seconds"), "bytes": first["bytes"], "codec": first.get("codec"), "kbps": first.get("kbps"),
             "sample_rate": first.get("sample_rate"), "channels": first.get("channels"),
             "copies": len(copies), "paths": [c["path"] for c in copies], "folders": sorted({c["root"] for c in copies})}
        if a.silence:
            e["peak_db"], e["mean_db"] = first.get("peak_db"), first.get("mean_db")
            e["near_silent"] = (first.get("peak_db") is not None and first["peak_db"] < a.quiet_db)
        rec.append(e)
    rec.sort(key=lambda e: (e["date"], e["title"]))
    with open(os.path.join(a.out, "inventory.json"), "w", encoding="utf-8") as f:
        json.dump(rec, f, ensure_ascii=False, indent=1)
    cols = ["date", "title", "seconds", "bytes", "codec", "kbps", "copies", "sha256", "date_from"] + (["peak_db", "near_silent"] if a.silence else []) + ["first_path"]
    with open(os.path.join(a.out, "inventory.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(cols)
        for e in rec:
            w.writerow([e.get(c) if c != "first_path" else e["paths"][0] for c in cols])
    cand = [{"id": "LR-" + e["sha256"][:12], "title": e["title"], "date": e["date"], "url": "", "bytes": e["bytes"],
             "sha256": e["sha256"], "rights": "pending", "consent": False} for e in rec]
    with open(os.path.join(a.out, "media-candidates.json"), "w", encoding="utf-8") as f:
        json.dump(cand, f, ensure_ascii=False, indent=1)
    # summary
    secs = [e["seconds"] for e in rec if e.get("seconds")]
    tot_files = sum(len(v) for v in by.values())
    L = [f"Listening Room inventory — {dt.datetime.now().isoformat(timespec='minutes')}",
         f"Folders read: {', '.join(os.path.abspath(os.path.expanduser(x)) for x in a.folders)}", "",
         f"Audio files found:        {tot_files}",
         f"Distinct recordings:      {len(rec)}",
         f"Duplicate copies:         {tot_files - len(rec)}",
         f"Total length (distinct):  {hours(sum(secs))} hours" + (f"  ({len(rec) - len(secs)} files without a length)" if len(secs) < len(rec) else ""),
         f"Total size (distinct):    {round(sum(e['bytes'] for e in rec) / 1e9, 1)} GB", ""]
    if secs:
        s = sorted(secs)
        L.append(f"Length: shortest {round(s[0])} s, median {round(s[len(s)//2])} s, longest {hours(s[-1])} h; "
                 f"under 30 s: {sum(x < 30 for x in s)}; over 1 h: {sum(x >= 3600 for x in s)}")
    if a.silence:
        L.append(f"Near-silent (peak under {a.quiet_db} dB): {sum(1 for e in rec if e.get('near_silent'))}")
    L += ["", "By year (distinct recordings, hours):"]
    yr = defaultdict(lambda: [0, 0.0])
    for e in rec:
        yr[e["date"][:4]][0] += 1; yr[e["date"][:4]][1] += e.get("seconds") or 0
    L += [f"  {y}  {n:>6}  {hours(sx):>8} h" for y, (n, sx) in sorted(yr.items())]
    L += ["", "By format:"] + [f"  {k or 'unknown':<10} {v}" for k, v in Counter(e.get("codec") for e in rec).most_common()]
    L += ["", "By folder (files found, distinct recordings found there):"]
    for root in sorted({r["root"] for r in rows}):
        n = sum(1 for r in rows if r["root"] == root)
        d = sum(1 for e in rec if root in e["folders"])
        only = sum(1 for e in rec if e["folders"] == [root])
        L.append(f"  {root}\n      {n} files, {d} recordings, {only} found only here")
    L += ["", "Dates come from the filename where it carries one, otherwise from the file's modified time (column date_from).",
          "media-candidates.json is not a release: every row is rights pending, consent false."]
    open(os.path.join(a.out, "summary.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))
    print(f"\nWritten to {os.path.abspath(a.out)}")

if __name__ == "__main__":
    main()
