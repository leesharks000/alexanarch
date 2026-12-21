#!/usr/bin/env python3
"""account_backup.py — custody copy of the whole leesharks000 GitHub account, held off GitHub, in a private Hugging Face dataset.

At the operator's word, 20 December 2026 (18:15): "lets do hugging face... and can we do a backup of the whole account?" The purpose is
that a takedown on GitHub interrupts one channel and does not take custody of the archive with it. Nothing here changes any repository.

For every repository the account owns (public; private too when BACKUP_READ_TOKEN is set):
  - a git bundle of the full history, every ref (`git clone --mirror`, then `git bundle create --all`), verified with `git bundle verify`;
  - the wiki, if the repository has one;
  - every issue and pull request with its comments, as JSON;
  - every release with its assets (assets over 2 GB are listed, not copied).
Each repository is cloned, bundled, uploaded and deleted before the next, so the runner never holds more than one at a time.
MANIFEST.json records, per repository, the head commit of every branch, the bundle's size and SHA-256, and what was not reached and why.

Restore one repository:  git clone <name>.bundle <name>      (then: git remote set-url origin <new host>)

Runs in .github/workflows/account-backup.yml with HF_TOKEN (the key the dataset jobs already use). The dataset keeps only the latest
copy (its history is squashed after each run), so the free private quota (100 GB) holds it run after run.
"""
import hashlib, json, os, pathlib, shutil, subprocess, sys, time, urllib.request, urllib.error

OWNER = "leesharks000"
HF_REPO = os.environ.get("BACKUP_HF_REPO", "leesharks/github-custody")
GH_TOKEN = os.environ.get("BACKUP_READ_TOKEN") or ""
API_TOKEN = GH_TOKEN or os.environ.get("GITHUB_TOKEN", "")
WORK = pathlib.Path(os.environ.get("BACKUP_WORK", "/mnt/backup-work")); WORK.mkdir(parents=True, exist_ok=True)
ASSET_CAP = 2 * 1024**3
STAMP = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

from huggingface_hub import HfApi
import requests
api = HfApi(token=os.environ["HF_TOKEN"])
api.create_repo(HF_REPO, repo_type="dataset", private=True, exist_ok=True)
# Bundles and release assets are binary; the Hub refuses binary files outside LFS/Xet unless .gitattributes routes them there.
for attempt in range(8):
    try:
        api.upload_file(path_or_fileobj=("*.bundle filter=lfs diff=lfs merge=lfs -text\n"
                                         "repos/*/releases/** filter=lfs diff=lfs merge=lfs -text\n").encode(),
                        path_in_repo=".gitattributes", repo_id=HF_REPO, repo_type="dataset", commit_message="route bundles and release assets to Xet")
        break
    except Exception as e:                                     # the hourly commit limit clears within the hour
        print("  .gitattributes retry", attempt + 1, str(e)[:200], flush=True); time.sleep(300)


def gh(path, token=API_TOKEN):
    """GET every page of a GitHub API list."""
    out, url = [], f"https://api.github.com{path}{'&' if '?' in path else '?'}per_page=100"
    while url:
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "alexanarch-backup",
                                                   **({"Authorization": f"Bearer {token}"} if token else {})})
        for attempt in range(5):
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    data = json.load(r); link = r.headers.get("Link", "")
                break
            except urllib.error.HTTPError as e:
                if e.code in (403, 429) and attempt < 4: time.sleep(60 * (attempt + 1)); continue
                raise
        out.extend(data if isinstance(data, list) else [data])
        url = next((p.split(";")[0].strip(" <>") for p in link.split(",") if 'rel="next"' in p), None)
    return out


def sh(*cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, check=True, capture_output=True, text=True).stdout


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""): h.update(b)
    return h.hexdigest()


# The Hub allows 128 commits an hour per repository, so files are staged under STAGE (laid out as they will sit in the dataset) and
# committed in batches: one commit per ~2 GB, and one for any repository larger than that.
STAGE = WORK / "stage"; STAGE.mkdir(parents=True, exist_ok=True)
BATCH_BYTES = 2 * 1024**3


def put(local, remote):
    """Stage a file at its place in the dataset (moved, not copied)."""
    dest = STAGE / remote; dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(local), dest)


def staged_bytes():
    return sum(f.stat().st_size for f in STAGE.rglob("*") if f.is_file())


def flush(label):
    if not any(f.is_file() for f in STAGE.rglob("*")): return
    for attempt in range(6):
        try:
            api.upload_folder(folder_path=str(STAGE), path_in_repo="", repo_id=HF_REPO, repo_type="dataset",
                              commit_message=f"{label} ({STAMP})"); break
        except Exception as e:
            print("  upload retry", attempt + 1, str(e)[:300], flush=True); time.sleep(120 * (attempt + 1))
    else:
        raise SystemExit(f"upload failed: {label}")
    shutil.rmtree(STAGE); STAGE.mkdir(parents=True, exist_ok=True)


def clone_url(name, private):
    tok = GH_TOKEN if private else ""
    return f"https://{'x-access-token:' + tok + '@' if tok else ''}github.com/{OWNER}/{name}.git"


repos = gh("/user/repos?affiliation=owner", GH_TOKEN) if GH_TOKEN else gh(f"/users/{OWNER}/repos?type=owner")
repos = sorted(repos, key=lambda r: r.get("size", 0))           # small first: a failure late in the run still leaves most repositories held
only = [s for s in os.environ.get("BACKUP_ONLY", "").split(",") if s]
if only: repos = [r for r in repos if r["name"] in only]
manifest = {"owner": OWNER, "taken_at": STAMP, "hf_dataset": HF_REPO, "private_repos_included": bool(GH_TOKEN),
            "restore": "git clone <name>.bundle <name>", "repositories": {}}
print(f"{len(repos)} repositories; private included: {bool(GH_TOKEN)}", flush=True)

for r in repos:
    name, private = r["name"], r.get("private", False)
    if (r.get("size") or 0) * 1024 >= BATCH_BYTES: flush(f"before {name}")   # a large repository gets its own commit
    rec = {"private": private, "size_kb_reported": r.get("size"), "default_branch": r.get("default_branch"), "fork": r.get("fork", False),
           "description": r.get("description"), "homepage": r.get("homepage")}
    t0 = time.time(); print(f"── {name} ({r.get('size')} KB{', private' if private else ''})", flush=True)
    d = WORK / name
    try:
        mirror = d / "mirror.git"; d.mkdir(parents=True, exist_ok=True)
        sh("git", "clone", "--mirror", "--quiet", clone_url(name, private), str(mirror))
        heads = sh("git", "for-each-ref", "--format=%(refname) %(objectname)", cwd=mirror).split("\n")
        rec["refs"] = {h.split(" ")[0]: h.split(" ")[1] for h in heads if h.strip()}
        if not rec["refs"]: raise FileNotFoundError("empty")      # a repository with no commits has nothing to bundle
        b = d / f"{name}.bundle"
        sh("git", "bundle", "create", str(b), "--all", cwd=mirror)
        shutil.rmtree(mirror)
        sh("git", "bundle", "verify", str(b))
        rec["bundle"] = {"path": f"repos/{name}/{name}.bundle", "bytes": b.stat().st_size, "sha256": sha256(b)}
        put(b, rec["bundle"]["path"])
    except FileNotFoundError:
        rec["empty"] = True; shutil.rmtree(d / "mirror.git", ignore_errors=True); print("  empty repository: no commits", flush=True)
    except subprocess.CalledProcessError as e:
        rec["bundle_error"] = (e.stderr or "")[-500:].replace(GH_TOKEN, "***") if GH_TOKEN else (e.stderr or "")[-500:]
        print("  bundle failed:", rec["bundle_error"][-200:], flush=True)
    if r.get("has_wiki"):
        try:
            w = d / "wiki.git"
            sh("git", "clone", "--mirror", "--quiet", clone_url(name, private).replace(".git", ".wiki.git"), str(w))
            wb = d / f"{name}.wiki.bundle"; sh("git", "bundle", "create", str(wb), "--all", cwd=w); shutil.rmtree(w)
            rec["wiki_bundle"] = {"path": f"repos/{name}/{name}.wiki.bundle", "sha256": sha256(wb)}; put(wb, rec["wiki_bundle"]["path"])
        except subprocess.CalledProcessError:
            rec["wiki_bundle"] = None                          # has_wiki is on by default; most have no wiki pages
    try:
        if True:
            issues = gh(f"/repos/{OWNER}/{name}/issues?state=all")
            comments = gh(f"/repos/{OWNER}/{name}/issues/comments") if issues else []
            p = d / "issues.json"; p.write_text(json.dumps({"issues": issues, "comments": comments}, ensure_ascii=False), encoding="utf-8")
            rec["issues"] = {"count": len(issues), "comments": len(comments), "path": f"repos/{name}/issues.json", "sha256": sha256(p)}
            put(p, rec["issues"]["path"])
    except Exception as e:
        rec["issues_error"] = str(e)[:300]
    try:
        rels = gh(f"/repos/{OWNER}/{name}/releases")
        if rels:
            p = d / "releases.json"; p.write_text(json.dumps(rels, ensure_ascii=False), encoding="utf-8"); put(p, f"repos/{name}/releases.json")
            rec["releases"] = {"count": len(rels), "assets": [], "assets_not_copied": []}
            for rel in rels:
                for a in rel.get("assets", []):
                    entry = {"release": rel.get("tag_name"), "name": a["name"], "bytes": a["size"]}
                    if a["size"] > ASSET_CAP: rec["releases"]["assets_not_copied"].append(entry); continue
                    ap = d / "asset"
                    # requests drops the Authorization header when GitHub redirects the asset to its storage host
                    url, hdr = (a["url"], {"Accept": "application/octet-stream", "Authorization": f"Bearer {GH_TOKEN}"}) if private else (a["browser_download_url"], {})
                    with requests.get(url, headers={"User-Agent": "alexanarch-backup", **hdr}, stream=True, timeout=600) as resp, open(ap, "wb") as f:
                        resp.raise_for_status(); shutil.copyfileobj(resp.raw, f)
                    entry["sha256"] = sha256(ap); entry["path"] = f"repos/{name}/releases/{rel.get('tag_name')}/{a['name']}"
                    put(ap, entry["path"]); rec["releases"]["assets"].append(entry)
    except Exception as e:
        rec["releases_error"] = str(e)[:300]
    shutil.rmtree(d, ignore_errors=True)
    rec["seconds"] = round(time.time() - t0)
    manifest["repositories"][name] = rec
    (STAGE / "MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")   # each commit carries the manifest so far
    if staged_bytes() >= BATCH_BYTES: flush(f"through {name}")

readme = STAGE / "README.md"
readme.write_text(f"""# Custody copy of github.com/{OWNER}

Private. Taken {STAMP} by .github/workflows/account-backup.yml in leesharks000/alexanarch. One folder per repository under `repos/`:
the full history as a git bundle (every branch and tag), the issues and pull requests with their comments, and the releases with their assets.
MANIFEST.json gives, for each repository, the commit of every branch at the time of the copy and the SHA-256 of each file.

Restore a repository: download `repos/<name>/<name>.bundle`, then `git clone <name>.bundle <name>`.
Check a copy: `git bundle verify <name>.bundle`, and compare `sha256sum` with MANIFEST.json.
""", encoding="utf-8")
(STAGE / "MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
flush("README and final manifest")
try:
    api.super_squash_history(repo_id=HF_REPO, repo_type="dataset")   # keep the latest copy only, so the private quota holds
except Exception as e:
    print("squash skipped:", e)
missing = [n for n, v in manifest["repositories"].items() if "bundle" not in v and not v.get("empty")]
print(f"done: {len(manifest['repositories']) - len(missing)} of {len(manifest['repositories'])} bundled; not bundled: {missing}")
sys.exit(1 if missing else 0)
