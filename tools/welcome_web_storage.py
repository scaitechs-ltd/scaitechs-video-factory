#!/usr/bin/env python3
"""Welcome videos to the website's video storage (v1.0, 22 Dec 2026). Used by .github/workflows/welcome_web_storage.yml.
  check    every file in web_storage/welcome.json has the size and SHA-256 written there and an allowed address
  upload   uploads what is missing, never replaces different content, then downloads each file back and compares it"""
import hashlib, json, os, re, subprocess, sys, tempfile, time, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://scaitechsvideos.blob.core.windows.net/videos/"
NAME = re.compile(r"academy/(?:(?:cafm-eam|data)|shorts/(?:en|it|es|fr))/[a-z0-9-]+\.mp4")


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return os.path.getsize(path), h.hexdigest()


def stored(blob):
    """Size, SHA-256 and content type of the file at its public address, or None when there is none."""
    for wait in (0, 5, 15):
        time.sleep(wait)
        try:
            with urllib.request.urlopen(BASE + blob, timeout=60) as r, tempfile.NamedTemporaryFile() as t:
                while b := r.read(1 << 20): t.write(b)
                t.flush()
                return (*digest(t.name), r.headers.get("Content-Type"))
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            err = e
        except OSError as e:
            err = e
    sys.exit(f"::error::{blob}: storage could not be read ({err})")


def main(mode):
    items, bad = json.load(open(f"{ROOT}/web_storage/welcome.json", encoding="utf-8"))["files"], 0
    for i in items:
        src, blob, want = f'{ROOT}/web_storage/{i["file"]}', i["blob"], (i["bytes"], i["sha256"])
        if not NAME.fullmatch(blob): sys.exit(f"::error::{blob}: address not allowed")
        if i.get("from") and not os.path.exists(src):   # 25 Dec 2026: file taken from the website itself, not kept in this repository
            if not i["from"].startswith("https://www.scaitechs.com/media/"): sys.exit(f"::error::{i['file']}: source not allowed")
            if mode != "upload": print(f"{i['file']}: taken from the website at upload"); continue
            if (stored(blob) or ())[:2] == want: print(f"VERIFIED {BASE}{blob}, already in storage"); continue
            src = os.path.join(tempfile.mkdtemp(), i["file"])
            urllib.request.urlretrieve(i["from"], src)
        if digest(src) != want: sys.exit(f"::error::{i['file']}: size or SHA-256 differs from the list")
        print(f"{i['file']}: {want[0]} bytes, SHA-256 as listed")
        if mode != "upload": continue
        now = stored(blob)
        if now and now[:2] != want:
            print(f"::error::{blob}: another file is already there ({now[0]} bytes, {now[1][:12]}); not replaced"); bad = 1; continue
        if not now:
            subprocess.run(["az", "storage", "blob", "upload", "--auth-mode", "login", "--account-name", "scaitechsvideos", "--container-name", "videos",
                            "--name", blob, "--file", src, "--content-type", "video/mp4", "--content-cache-control", "public, max-age=86400",
                            "--metadata", f"sha256={want[1]}", "--overwrite", "false", "--only-show-errors", "--output", "none"], check=True)
            now = stored(blob)
        if not now or now[:2] != want or now[2] != "video/mp4":
            print(f"::error::{blob}: check after upload failed: {now}"); bad = 1
        else:
            print(f"VERIFIED {BASE}{blob} {now[0]} bytes sha256 {now[1]} {now[2]}")
    sys.exit(bad)


main(sys.argv[1])
