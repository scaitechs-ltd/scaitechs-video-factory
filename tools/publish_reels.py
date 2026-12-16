#!/usr/bin/env python3
"""Publish approved reels to the website's video storage (v1.0, 13 Dec 2026).

usage: python3 tools/publish_reels.py publish/reels
Uploads every <Name>_Reel_vX.Y_916.mp4 in the folder (plus its .srt as WebVTT) that is not yet in
uploads/reels_uploaded.json to blob reels/<series>/<file>, keyless (azure/login OIDC, as tools/publish_web.py).
A reel only lands in publish/reels after Flavio approved it, so there is no review gate here.
Each record keeps the public URL, used by the YouTube and LinkedIn steps (Zapier).
"""
import datetime, glob, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import publish_web as P

STATE = os.path.join(ROOT, "uploads", "reels_uploaded.json")


def main(folder):
    st = json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {"uploaded": {}}
    base = f"https://{P.ACCOUNT}.blob.core.windows.net/{P.CONTAINER}"
    for mp4 in sorted(glob.glob(os.path.join(folder, "*_Reel_v*_916.mp4"))):
        name = os.path.basename(mp4)[:-4]
        if name in st["uploaded"] and st["uploaded"][name].get("alias_url"):
            print(f"{name}: already published"); continue
        path = f"reels/{P.series_path(name)}/{name}.mp4"
        code, err = P.az_put(path, mp4, "video/mp4")
        rec = {"mp4": path, "mp4_status": code, "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
        srt = mp4.replace("_916.mp4", ".srt")
        if code == 201 and os.path.exists(srt):
            vtt = mp4[:-4] + ".vtt"
            subprocess.run([sys.executable, os.path.join(HERE, "srt2vtt.py"), srt, vtt], check=True)
            rec["vtt"] = path[:-4] + ".vtt"; rec["vtt_status"] = P.az_put(rec["vtt"], vtt, "text/vtt")[0]
        if code == 201:
            # stable alias per episode (newest reel wins), used by the LinkedIn queue: reels/latest/<Series_EpNN>.mp4
            key = name.split("_v")[0]
            acode = P.az_put(f"reels/latest/{key}.mp4", mp4, "video/mp4")[0]
            if acode == 201:
                rec["alias_url"] = f"{base}/reels/latest/{key}.mp4"
            rec["url"] = f"{base}/{path}"; st["uploaded"][name] = rec
            print(f"{name}: {rec['url']}")
        else:
            print(f"::warning::{name}: upload failed {code} {err}")
    # rebuild: reels uploaded by parallel reel runs whose record commit lost the race (list the storage itself)
    r = subprocess.run(["az", "storage", "blob", "list", "--auth-mode", "login", "--account-name", P.ACCOUNT,
                        "--container-name", P.CONTAINER, "--prefix", "reels/", "--query", "[].name", "-o", "json",
                        "--only-show-errors"], capture_output=True, text=True)
    if r.returncode == 0:
        for path in json.loads(r.stdout or "[]"):
            nm = os.path.basename(path)[:-4]
            if path.startswith("reels/latest/") or not path.endswith("_916.mp4") or nm in st["uploaded"]:
                continue
            st["uploaded"][nm] = {"mp4": path, "mp4_status": 201, "url": f"{base}/{path}",
                                  "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
            print(f"{nm}: recorded from storage")
    else:
        print(f"::warning::blob list failed {r.stderr[-200:]}")
    # backfill: reels published by runs that predate the alias get it now (server-side copy, newest reel per episode)
    newest = {}
    for name, rec in st["uploaded"].items():
        key = name.split("_v")[0]
        if rec.get("url") and (key not in newest or rec.get("at", "") > st["uploaded"][newest[key]].get("at", "")):
            newest[key] = name
    for key, name in newest.items():
        rec = st["uploaded"][name]
        if rec.get("alias_url"):
            continue
        r = subprocess.run(["az", "storage", "blob", "copy", "start", "--auth-mode", "login", "--account-name", P.ACCOUNT,
                            "--destination-container", P.CONTAINER, "--destination-blob", f"reels/latest/{key}.mp4",
                            "--source-uri", rec["url"], "--only-show-errors", "--output", "none"], capture_output=True, text=True)
        if r.returncode == 0:
            rec["alias_url"] = f"{base}/reels/latest/{key}.mp4"; print(f"{name}: alias {rec['alias_url']}")
        else:
            print(f"::warning::{name}: alias copy failed {r.stderr[-200:]}")
    json.dump(st, open(STATE, "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "publish", "reels"))
