#!/usr/bin/env python3
"""Daily totals of the website's own visit counter (26 Dec 2026, Flavio Negri). Private container "web-visits", keyless login.
Adds up each finished day into totals/DATE.json and deletes single visits older than 30 days, as the privacy notice says.
1 Jan 2027: also the use of the chat and the words of the site search (counts/DATE.jsonl). A search word is kept in the totals only if it was
searched at least 3 times that day or in the 30 days up to it; all others become "(other)". Every total is copied to days/DATE.json in the
private container "web-totals", the only one that the owner's statistics page can read: it never sees a single visit.
This repository is public: no figures and no words are printed. usage: web_visits.py run | test"""
import collections, contextlib, datetime, io, json, os, subprocess, sys, tempfile

BOX, SHOW, KEEP, OFTEN = "web-visits", "web-totals", 30, 3
LOGIN = ["--auth-mode", "login", "--account-name", "scaitechsvideos", "--only-show-errors"]


def az(*a, of="blob"):
    r = subprocess.run(["az", "storage", of, *a, *LOGIN], capture_output=True, text=True)
    if r.returncode: sys.exit(f"::error::storage: {a[0]} failed")
    return r.stdout


def listed(box): return json.loads(az("list", "-c", box, "--num-results", "*", "--query", "[].name", "-o", "json") or "[]")


def lines(blob):
    """The records of one file and the number of lines that cannot be read."""
    out, bad = [], 0
    with tempfile.TemporaryDirectory() as t:
        az("download", "-c", BOX, "-n", blob, "-f", f"{t}/v", "--overwrite", "true", "--no-progress", "-o", "none")   # a real file: the download needs one it can seek in
        for line in open(f"{t}/v", encoding="utf-8", errors="replace"):
            if not line.strip(): continue
            try: v = json.loads(line)
            except ValueError: v = None
            if isinstance(v, dict): out.append(v)
            else: bad += 1
    return out, bad


def often(records):
    """Search words that occur often enough to be kept."""
    n = collections.Counter(c["words"] for c in records if c.get("kind") == "search")
    return {w for w, k in n.items() if k >= OFTEN}


def add_up(day, visits, counts=(), keep=frozenset()):
    pages, events, chat, found = {}, collections.Counter(), collections.Counter(), {}
    for v in visits:
        k = (v["path"], v["source"], v.get("campaign", ""), v["device"])
        p = pages.setdefault(k, dict(path=k[0], lang=v["lang"], source=k[1], campaign=k[2], device=k[3], views=0, entries=0, seconds_total=0, scroll_total=0, read_views=0))
        p["views"] += 1; p["entries"] += v["entry"]; p["seconds_total"] += v["seconds"]; p["scroll_total"] += v["scroll"]
        p["read_views"] += v["seconds"] >= 30 and v["scroll"] >= 50
        for e, target in v["events"]: events[(e, v["path"], target)] += 1
    for c in counts:
        if c.get("kind") == "chat": chat[(c["what"], c.get("who", ""), c["lang"], c.get("test", 0))] += 1
        elif c.get("kind") == "search":
            w = c["words"] if c["words"] in keep else "(other)"
            s = found.setdefault((w, c["lang"]), dict(words=w, lang=c["lang"], total=0, none=0, results_total=0))
            s["total"] += 1; s["none"] += c["results"] == 0; s["results_total"] += c["results"]
    return {"day": day, "pages": list(pages.values()), "events": [dict(event=e, path=p, target=t, total=n) for (e, p, t), n in events.items()],
            "chat": [dict(what=w, who=p, lang=l, test=t, total=n) for (w, p, l, t), n in chat.items()], "searches": list(found.values())}


def run():
    names = listed(BOX); have = set(names); day_of = datetime.date.fromisoformat
    today = datetime.datetime.now(datetime.timezone.utc).date(); days = collections.defaultdict(list)
    for n in names:
        if n.startswith("visits/"): days[n.split("/")[1]].append(n)
        elif n.startswith("counts/"): days[n[7:17]].append(n)
    made = gone = 0; fresh = {}; read = {}

    def counts(day):
        """Chat and search records of one day, each file read once."""
        n = f"counts/{day}.jsonl"
        if n not in have: return []
        if n not in read: read[n] = lines(n)
        return read[n][0]

    for day, blobs in sorted(days.items()):
        if day >= today.isoformat(): continue
        if f"totals/{day}.json" not in have:
            visits, bad = [], 0
            for b in blobs:
                if b.startswith("visits/"): v, k = lines(b); visits += v; bad += k
            own = counts(day); bad += read.get(f"counts/{day}.jsonl", ([], 0))[1]
            if bad: print(f"::warning::{bad} lines not readable")
            month = [c for i in range(KEEP) for c in counts((day_of(day) - datetime.timedelta(days=i)).isoformat())] if own else []
            fresh[day] = add_up(day, visits, own, often(month))
            with tempfile.TemporaryDirectory() as t:
                json.dump(fresh[day], open(f"{t}/d.json", "w"), ensure_ascii=False)
                az("upload", "-c", BOX, "-n", f"totals/{day}.json", "-f", f"{t}/d.json", "--content-type", "application/json", "--no-progress", "-o", "none")
            made += 1
        elif day < (today - datetime.timedelta(days=KEEP)).isoformat():
            for b in blobs: az("delete", "-c", BOX, "-n", b, "-o", "none")
            gone += 1
    print(f"Totals made for {made} day(s), single visits of {gone} old day(s) deleted. Visits saved today: {'yes' if days.get(today.isoformat()) else 'none yet'}")
    show({n[7:17] for n in have if n.startswith("totals/")} | set(fresh))


def show(totals):
    """Copies of the totals for the owner's page; missing ones are made up for, older days included."""
    az("create", "--name", SHOW, "--public-access", "off", "-o", "none", of="container")
    if az("show", "--name", SHOW, "--query", "properties.publicAccess", "-o", "tsv", of="container").strip() not in ("", "None"): sys.exit("::error::storage: container not private")
    there = set(listed(SHOW)); n = 0
    for day in sorted(totals):
        if f"days/{day}.json" in there: continue
        with tempfile.TemporaryDirectory() as t:
            az("download", "-c", BOX, "-n", f"totals/{day}.json", "-f", f"{t}/d.json", "--overwrite", "true", "--no-progress", "-o", "none")
            az("upload", "-c", SHOW, "-n", f"days/{day}.json", "-f", f"{t}/d.json", "--content-type", "application/json", "--no-progress", "-o", "none")
        n += 1
    print(f"Statistics page: {n} day(s) added")


def test():
    global az
    v = dict(path="/a", lang="en", source="google.com", campaign="", device="mobile", entry=1, seconds=40, scroll=60, events=[["video", "x.mp4"]])
    r = add_up("2026-12-26", [v, {**v, "seconds": 5}, {**v, "device": "computer", "events": []}])
    assert [p["views"] for p in r["pages"]] == [2, 1] and r["pages"][0]["read_views"] == 1 and r["events"][0]["total"] == 2 and r["chat"] == r["searches"] == []
    chat = lambda what, who="", test=0: dict(kind="chat", what=what, who=who, lang="en", test=test)
    find = lambda w, n=4, lang="en": dict(kind="search", words=w, results=n, lang=lang)
    own = [chat("open"), chat("open"), chat("open", test=1), chat("answer", "mei"), find("power bi"), find("rare"), find("gone", 0), find("gone", 0, "it"), find("gone", 0)]
    r = add_up("2027-01-02", [v], own, often(own + [find("power bi"), find("power bi")]))
    assert sorted((c["what"], c["who"], c["test"], c["total"]) for c in r["chat"]) == [("answer", "mei", 0, 1), ("open", "", 0, 2), ("open", "", 1, 1)]
    assert {(s["words"], s["lang"]): (s["total"], s["none"], s["results_total"]) for s in r["searches"]} == {("power bi", "en"): (1, 0, 4), ("(other)", "en"): (1, 0, 4), ("gone", "en"): (2, 2, 0), ("gone", "it"): (1, 1, 0)}
    assert "rare" not in json.dumps(r)

    # the whole run with a played storage: new and old records, totals made before this version, an old day, a day that is not finished
    real = az; today = datetime.datetime.now(datetime.timezone.utc).date(); ago = lambda n: (today - datetime.timedelta(days=n)).isoformat()
    J = lambda *x: "".join(json.dumps(i) + "\n" for i in x)
    store = {BOX: {f"visits/{ago(1)}/10.jsonl": J(v) + "broken\n[1]\n", f"counts/{ago(1)}.jsonl": J(chat("first"), find("power bi"), find("rare")), f"counts/{ago(9)}.jsonl": J(find("power bi"), find("power bi")),
                   f"visits/{ago(9)}/08.jsonl": J(v), f"totals/{ago(9)}.json": '{"day":"old","pages":[],"events":[]}', f"visits/{ago(40)}/08.jsonl": J(v), f"counts/{ago(40)}.jsonl": J(find("rare"), find("rare")), f"totals/{ago(40)}.json": "{}",
                   f"totals/{ago(60)}.json": "{}", f"visits/{today}/01.jsonl": J(v), f"counts/{today}.jsonl": J(chat("open"))}}

    def az(verb, *a, of="blob"):
        o = dict(zip(a[::2], a[1::2])); box = o.get("-c")
        if of == "container": store.setdefault(SHOW, {}); return ""
        if verb == "list": return json.dumps(list(store[box]))
        if verb == "download": open(o["-f"], "w").write(store[box][o["-n"]])
        elif verb == "upload": store[box][o["-n"]] = open(o["-f"]).read()
        elif verb == "delete": del store[box][o["-n"]]
        return ""
    with contextlib.redirect_stdout(io.StringIO()): run()
    new = json.loads(store[BOX][f"totals/{ago(1)}.json"])
    assert new["pages"][0]["views"] == 1 and new["chat"][0]["what"] == "first" and {s["words"] for s in new["searches"]} == {"power bi", "(other)"}
    assert not [n for n in store[BOX] if ago(40) in n and not n.startswith("totals/")] and f"visits/{ago(9)}/08.jsonl" in store[BOX] and f"totals/{today}.json" not in store[BOX]
    assert set(store[SHOW]) == {f"days/{ago(n)}.json" for n in (1, 9, 40, 60)} and json.loads(store[SHOW][f"days/{ago(9)}.json"])["day"] == "old"
    before = json.dumps(store, sort_keys=True)
    with contextlib.redirect_stdout(io.StringIO()): run()
    assert json.dumps(store, sort_keys=True) == before      # a second run changes nothing
    az = real; print("ok")


if __name__ == "__main__": {"run": run, "test": test}[sys.argv[1]]()
