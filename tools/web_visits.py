#!/usr/bin/env python3
"""Daily totals of the website's own visit counter (26 Dec 2026, Flavio Negri). Private container "web-visits", keyless login.
Adds up each finished day into totals/DATE.json and deletes single visits older than 30 days, as the privacy notice says.
This repository is public: no figures are printed. usage: web_visits.py run | test"""
import collections, datetime, json, os, subprocess, sys, tempfile

BOX, KEEP = "web-visits", 30


def az(*a):
    r = subprocess.run(["az", "storage", "blob", *a, "--auth-mode", "login", "--account-name", "scaitechsvideos", "--only-show-errors"], capture_output=True, text=True)
    if r.returncode: sys.exit(f"::error::storage: {a[0]} failed")
    return r.stdout


def add_up(day, visits):
    pages, events = {}, collections.Counter()
    for v in visits:
        k = (v["path"], v["source"], v.get("campaign", ""), v["device"])
        p = pages.setdefault(k, dict(path=k[0], lang=v["lang"], source=k[1], campaign=k[2], device=k[3], views=0, entries=0, seconds_total=0, scroll_total=0, read_views=0))
        p["views"] += 1; p["entries"] += v["entry"]; p["seconds_total"] += v["seconds"]; p["scroll_total"] += v["scroll"]
        p["read_views"] += v["seconds"] >= 30 and v["scroll"] >= 50
        for e, target in v["events"]: events[(e, v["path"], target)] += 1
    return {"day": day, "pages": list(pages.values()), "events": [dict(event=e, path=p, target=t, total=n) for (e, p, t), n in events.items()]}


def run():
    names = json.loads(az("list", "-c", BOX, "--num-results", "*", "--query", "[].name", "-o", "json") or "[]")
    today = datetime.datetime.now(datetime.timezone.utc).date(); days = collections.defaultdict(list)
    for n in names:
        if n.startswith("visits/"): days[n.split("/")[1]].append(n)
    made = gone = 0
    for day, blobs in sorted(days.items()):
        if day >= today.isoformat(): continue
        if f"totals/{day}.json" not in names:
            visits, bad = [], 0
            with tempfile.TemporaryDirectory() as t:
                for b in blobs:
                    az("download", "-c", BOX, "-n", b, "-f", f"{t}/v", "--overwrite", "true", "--no-progress", "-o", "none")   # a real file: the download needs one it can seek in
                    for line in open(f"{t}/v", encoding="utf-8"):
                        if not line.strip(): continue
                        try: visits.append(json.loads(line))
                        except ValueError: bad += 1
                if bad: print(f"::warning::{bad} lines not readable")
                json.dump(add_up(day, visits), open(f"{t}/d.json", "w"), ensure_ascii=False)
                az("upload", "-c", BOX, "-n", f"totals/{day}.json", "-f", f"{t}/d.json", "--content-type", "application/json", "--no-progress", "-o", "none")
            made += 1
        elif day < (today - datetime.timedelta(days=KEEP)).isoformat():
            for b in blobs: az("delete", "-c", BOX, "-n", b, "-o", "none")
            gone += 1
    print(f"Totals made for {made} day(s), single visits of {gone} old day(s) deleted. Visits saved today: {'yes' if days.get(today.isoformat()) else 'none yet'}")


def test():
    v = dict(path="/a", lang="en", source="google.com", campaign="", device="mobile", entry=1, seconds=40, scroll=60, events=[["video", "x.mp4"]])
    r = add_up("2026-12-26", [v, {**v, "seconds": 5}, {**v, "device": "computer", "events": []}])
    assert [p["views"] for p in r["pages"]] == [2, 1] and r["pages"][0]["read_views"] == 1 and r["events"][0]["total"] == 2; print("ok")


{"run": run, "test": test}[sys.argv[1]]()
