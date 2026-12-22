#!/usr/bin/env python3
"""Machine-readable pipeline status and the YouTube hand-off feed.

usage: python3 tools/pipeline_status.py
env:   GITHUB_TOKEN, GITHUB_REPOSITORY (optional: adds the latest run of every stage and the Actions minutes used)
Writes:
  status/pipeline.json     one file the cloud watchdog reads: stages, every episode's state, blockers, what needs attention
  status/feed_youtube.xml  RSS feed of GREEN episodes that are in website storage and not yet on YouTube.
                           The workflow copies it to the public blob videos/feeds/youtube.xml, where a two-step
                           Zapier Zap (RSS by Zapier -> YouTube Upload Video) picks each new item up in the cloud.
Item guid = episode name with version, so an episode is handed to YouTube once per version.
"""
import datetime, glob, json, os, re, sys
from xml.sax.saxutils import escape

def _short_title(t):
    """YouTube Shorts title (v1.5, 13 Dec 2026): no doubled 'in N Minutes', whole words, 100 characters at most."""
    tail = " #Shorts" if re.search(r"\bminutes?\b", t, re.I) else " in 3 Minutes #Shorts"
    if len(t) + len(tail) > 100:   # keep the full title (product names never cut); drop the duration first
        tail = " #Shorts"
    room = 100 - len(tail)
    if len(t) > room:
        t = t[:room].rsplit(" ", 1)[0].rstrip(" :,-")
    return t + tail


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
BLOB = os.environ.get("VIDEOS_PUBLIC_BASE", "https://scaitechsvideos.blob.core.windows.net/videos")
STAGES = {"tts": "tts.yml", "render": "render.yml", "review": "review.yml", "publish_web": "publish_web.yml",
          "youtube_api": "youtube_upload.yml", "status": "pipeline_status.yml"}
NOW = datetime.datetime.now(datetime.timezone.utc)


def load(p, default):
    try:
        return json.load(open(os.path.join(ROOT, p), encoding="utf-8"))
    except Exception:
        return default


def episodes():
    idx = {}
    for p in glob.glob(os.path.join(ROOT, "episodes", "*", "episode.json")):
        j = json.load(open(p, encoding="utf-8"))
        idx[j["name"]] = {"folder": os.path.basename(os.path.dirname(p)), "title": j.get("title", "")}
    return idx


def reviews():
    latest = {}
    for p in glob.glob(os.path.join(ROOT, "reviews", "review_*.json")):
        try:
            r = json.load(open(p, encoding="utf-8"))
        except Exception:
            continue
        n = r.get("name")
        if n and (n not in latest or r.get("reviewed_at", "") > latest[n].get("reviewed_at", "")):
            latest[n] = r
    return latest


def gh_runs():
    tok, repo = os.environ.get("GITHUB_TOKEN"), os.environ.get("GITHUB_REPOSITORY")
    if not (tok and repo):
        return {}, None
    import requests
    h = {"Authorization": f"Bearer {tok}", "Accept": "application/vnd.github+json"}
    out = {}
    for k, wf in STAGES.items():
        try:
            r = requests.get(f"https://api.github.com/repos/{repo}/actions/workflows/{wf}/runs?per_page=1",
                             headers=h, timeout=30).json().get("workflow_runs", [])
            if r:
                x = r[0]
                out[k] = {"status": x["status"], "conclusion": x["conclusion"], "at": x["created_at"],
                          "event": x["event"], "url": x["html_url"]}
        except Exception as e:
            out[k] = {"error": str(e)[:200]}
    minutes = 0.0
    try:
        start = NOW.strftime("%Y-%m-01")
        for page in range(1, 6):
            rs = requests.get(f"https://api.github.com/repos/{repo}/actions/runs?per_page=100&page={page}&created=>={start}",
                              headers=h, timeout=30).json().get("workflow_runs", [])
            for x in rs:
                if x.get("run_started_at") and x.get("updated_at"):
                    a = datetime.datetime.fromisoformat(x["run_started_at"].replace("Z", "+00:00"))
                    b = datetime.datetime.fromisoformat(x["updated_at"].replace("Z", "+00:00"))
                    minutes += max(0, (b - a).total_seconds()) / 60
            if len(rs) < 100:
                break
    except Exception:
        minutes = None
    return out, (round(minutes) if minutes is not None else None)


def description(folder, ep):
    try:
        from youtube_upload import description_for
        return description_for(folder, ep)
    except Exception:
        return ""


def main():
    idx, revs = episodes(), reviews()
    manual = load("reviews/manual_verdicts.json", {})
    web = load("uploads/web_uploaded.json", {}).get("uploaded", {})
    yt = load("uploads/uploaded.json", {}).get("uploaded", {})
    zap = load("status/youtube_zap_log.json", {})
    listen = load("status/listen_check.json", {})  # pronunciation gate (tools/listen_check.py), required to publish  # optional: written by the cloud watchdog after Zapier uploads
    second = {}
    for sp in glob.glob(os.path.join(ROOT, "reviews", "second_*.json")):
        try:
            sj = json.load(open(sp, encoding="utf-8"))
            second[sj["name"]] = sj
        except Exception:
            pass
    eps, feed, blockers, needs = {}, [], [], []
    names = sorted(set(idx) | set(revs) | set(manual) | set(web) | set(yt))
    for n in names:
        r = revs.get(n, {})
        verdict = r.get("verdict", "not reviewed")
        mv = manual.get(n, {})
        if mv.get("verdict"):
            verdict = str(mv["verdict"]).upper() + " (manual)"
        w, y = web.get(n), yt.get(n) or zap.get(n)
        e = {"title": idx.get(n, {}).get("title") or r.get("title", ""), "folder": idx.get(n, {}).get("folder", ""),
             "review": verdict, "reviewed_at": r.get("reviewed_at", ""), "render_run_id": r.get("render_run_id", ""),
             "issues_high": sum(1 for i in r.get("issues", []) if str(i.get("severity", "")).lower() in ("high", "critical")),
             "website_storage": (w or {}).get("url", ""), "youtube": (y or {}).get("url", "")}
        sr = second.get(n)
        if sr:  # second reviewer (Gemma + lint), new content only: a HIGH finding holds the episode back
            e["second_review"] = sr.get("gate", "")
            ck = sr.get("checked") or {}
            if ck.get("outcome") in ("CLEARED", "NOTED") and sr.get("gate") in ("FIX", "VERIFY"):
                e["second_review"] = ck["outcome"]  # findings checked by hand (14 Dec 2026); NOTED = minor fix at refresh
                e["second_review_note"] = str(ck.get("note", ""))[:300]
        green = verdict.startswith("GREEN")
        lc = listen.get(n, {})
        e["pronunciation"] = lc.get("gate", "not run") if lc.get("whisper", False) or lc.get("gate") == "FAIL" else "not run"
        if lc.get("gate") == "FAIL":
            e["pronunciation_findings"] = [f"part {x.get('part')} {x.get('at', '')} {x.get('issue', '')}".strip() for x in lc.get("findings", [])][:8]
        if e["pronunciation"] == "FAIL" and not (yt.get(n) or zap.get(n)):
            e["next"] = "fix: pronunciation gate FAIL (dictionary in tools/tts.py, re-record, re-render)"
        elif green and e["pronunciation"] != "PASS" and not (yt.get(n) or zap.get(n)):
            e["next"] = "pronunciation gate pending (runs after narration; publishing held)"
        elif green and sr and sr.get("gate") == "BLOCK" and not w and not (yt.get(n) or zap.get(n)):
            e["next"] = "fix: second reviewer found a HIGH issue (automatic fix loop, then Flavio)"
        elif not green and verdict != "not reviewed":
            e["next"] = "fix and re-render (automatic fix loop, hourly, max three attempts, then Flavio)"
        elif green and not w:
            e["next"] = "publish_web"
        elif green and w and not e["youtube"]:
            e["next"] = "youtube (feed item queued)"
            ep = re.sub(r"_v[\d.]+$", "", n)
            if n.endswith("_v5.0"):   # 22 Dec 2026: long videos v5 are uploaded by tools/publish_long_v5.py, never through the feed
                e["next"] = "youtube (long v5 publisher)"; eps[n] = e; continue
            feed.append({"name": n, "title": e["title"] or n, "url": w["url"], "at": w.get("at", ""),
                         "description": description(e["folder"], ep) or e["title"] or n})
        elif verdict == "not reviewed" and e["youtube"] and "_Reel_" in n:
            # v1.6 (15 Dec 2026, autopilot): shorts recorded in uploads/uploaded.json are finished work. Counting them
            # as "review pending" made the 15-minute review sweep download every render of the last 3 days for nothing.
            e["next"] = "done (short on YouTube)"
        elif verdict == "not reviewed":
            e["next"] = "narration, render and Gemini review pending (automatic)"
        elif e["youtube"]:
            e["next"] = "linkedin post through linkedin.yml (idle until LINKEDIN_TOKEN is set)"
        eps[n] = e
    # YouTube feed: only the newest version of each episode (older versions are superseded, never uploaded twice)
    def _bv(n):
        m = re.match(r"^(.*)_v([\d.]+)$", n)
        return (m.group(1), tuple(int(x) for x in m.group(2).split(".") if x.isdigit())) if m else (n, ())
    newest = {}
    for n in eps:
        b, v = _bv(n)
        if v >= newest.get(b, ()):
            newest[b] = v
    for n, e in eps.items():
        b, v = _bv(n)
        if v < newest[b] and e.get("next", "").startswith(("youtube", "publish_web", "pronunciation gate pending", "fix", "narration")):
            e["next"] = "superseded by a newer version"
    # v1.7 (15 Dec 2026, autopilot): uploads/uploaded.json does not know the older Zapier uploads, so 36 public videos
    # were shown as "queued" and offered again in the feed. An exact title on the channel listing (read-only, kept by
    # youtube_channel_list.yml) now counts as on YouTube. The oldest copy is linked. Nothing is uploaded or changed.
    def _t(x):
        return " ".join(str(x).split()).casefold()
    public = {}
    for v in sorted(load("status/youtube_channel.json", {}).get("public", []), key=lambda v: v.get("published", "")):
        public.setdefault(_t(v.get("title", "")), v.get("id", ""))
    # v1.8 (16 Dec 2026, autopilot): older Shorts carry a cut title ("<first part> in 3 Minutes #Short"), which the exact
    # match misses: 5 public Shorts were still offered for upload. The part before that tail, if 40 characters or more and
    # the start of the full title, also counts. Only Shorts are compared with Shorts.
    short_stems = [m.group(1).strip() for m in (re.match(r"(.*?)\s+in 3 minutes #shorts?$", t) for t in public) if m]
    def _short_public(title):
        return bool(public.get(_t(_short_title(title)))) or any(
            len(s) >= 40 and _t(title).startswith(s) for s in short_stems)
    for n, e in eps.items():
        if e.get("next", "").startswith("youtube") and e["title"] and public.get(_t(e["title"])):
            e["youtube"] = "https://youtu.be/" + public[_t(e["title"])]
            e["next"] = "done (on YouTube, matched by title; do not upload again)"
    feed = [f for f in feed if not eps[f["name"]]["youtube"]]
    feed = [f for f in feed if _bv(f["name"])[1] == newest[_bv(f["name"])[0]]]
    # Upload pacer (v1.4, 13 Dec 2026): YouTube throttled the channel when the whole backlog arrived at once.
    # Items stay in the feed once released (Zapier skips guids it has seen); one new item every RELEASE_GAP_H hours.
    rel_path = os.path.join(ROOT, "status", "feed_release.json")
    rel = load("status/feed_release.json", {})
    gap = float(os.environ.get("RELEASE_GAP_H", "0.5"))  # one per hour; a throttled upload is retried by the uploader next hour
    last = max([datetime.datetime.fromisoformat(t.replace("Z", "+00:00")) for t in rel.values()] or [NOW - datetime.timedelta(days=1)])
    waiting = sorted([f for f in feed if f["name"] not in rel], key=lambda f: f["name"])
    # full episodes before re-uploads of the same series, oldest series first: plain name order keeps Ep00, Ep01 ... together
    if waiting and (NOW - last).total_seconds() >= gap * 3600:
        rel[waiting[0]["name"]] = NOW.strftime("%Y-%m-%dT%H:%M:%SZ")
        waiting = waiting[1:]
    json.dump(rel, open(rel_path, "w", encoding="utf-8"), indent=1)
    held = len(waiting)
    feed = [f for f in feed if f["name"] in rel]
    runs, minutes = gh_runs()
    for k, v in runs.items():
        if v.get("conclusion") == "failure":
            blockers.append(f"{k}: last run failed ({v['url']})")
    # (the repository is public since 12 Dec 2026, so Actions minutes are free: no minutes blocker any more)
    # Stall alarm (v1.4, 13 Dec 2026): a stage that keeps running but moves nothing for over 2 hours is a blocker.
    def _age_h(iso):
        try:
            return (NOW - datetime.datetime.fromisoformat(str(iso).replace("Z", "+00:00"))).total_seconds() / 3600
        except Exception:
            return 99
    pend_rev = [n for n, e in eps.items() if e.get("next", "").startswith("narration, render and Gemini review pending")]
    rv = runs.get("review", {})
    if pend_rev and (rv.get("conclusion") == "failure" or _age_h(rv.get("at")) > 0.75):
        blockers.append(f"STALLED: {len(pend_rev)} video(s) waiting for Gemini review; last review run {rv.get('conclusion') or rv.get('status')} {round(_age_h(rv.get('at')), 1)} h ago (hourly sweep retries)")
    pend_web = [n for n, e in eps.items() if e.get("next") == "publish_web"]
    pw = runs.get("publish_web", {})
    if pend_web and _age_h(pw.get("at")) > 2:
        blockers.append(f"STALLED: {len(pend_web)} GREEN video(s) not in website storage; last publish run {round(_age_h(pw.get('at')), 1)} h ago")
    # 16 Dec 2026: decisions, plans and waiting items are kept in private storage, never in this public file.
    for k, why in load("status/autofix.json", {}).get("needs_attention", {}).items():
        needs.append(f"{k}: automatic fix gave up ({why})")
    if not feed and not pend_rev and any(e.get("next", "").startswith("youtube") for e in eps.values()):
        blockers.append("STALLED: YouTube feed empty while videos are queued for YouTube")
    ws = load("uploads/web_uploaded.json", {})
    if "lacks write" in str(ws.get("sas_write", "")) and ws.get("auth") is None:
        blockers.append("website storage: last upload attempt had no write access")
    status = {
        "schema": "scaitechs.pipeline/1", "generated_at": NOW.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "health": "attention" if blockers else "ok", "stages": runs, "actions_minutes_this_month": minutes,
        "counts": {"episodes": len(eps), "green": sum(1 for e in eps.values() if e["review"].startswith("GREEN")),
                   "in_website_storage": sum(1 for e in eps.values() if e["website_storage"]),
                   "on_youtube": sum(1 for e in eps.values() if e["youtube"]), "youtube_feed_items": len(feed), "youtube_held_by_pacer": held,
                   "pronunciation_fail": sum(1 for e in eps.values() if e.get("pronunciation") == "FAIL")},
        "youtube_route": "GitHub: youtube_upload.yml, manual dispatch with an explicit episode list",
        "blockers": blockers, "needs_attention": needs, "episodes": eps}
    os.makedirs(os.path.join(ROOT, "status"), exist_ok=True)
    write_dashboard_csv(status)
    json.dump(status, open(os.path.join(ROOT, "status", "pipeline.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    # 3-minute reels (Shorts) ride the same feed after the episodes; the uploader skips titles already on the channel
    reels = load("uploads/reels_uploaded.json", {}).get("uploaded", {})
    import glob as _g
    for ej in sorted(_g.glob(os.path.join(ROOT, "episodes", "*", "episode.json"))):
        try:
            r = json.load(open(ej, encoding="utf-8"))
        except Exception:
            continue
        key = str(r.get("name", "")).split("_v")[0]
        hits = sorted((v.get("at", ""), k) for k, v in reels.items() if key and k.startswith(key + "_v") and v.get("url"))
        if not hits or not r.get("title"):
            continue
        rec = reels[hits[-1][1]]
        if yt.get(hits[-1][1]) or _short_public(r["title"]):
            # v1.9 (16 Dec 2026, autopilot): uploads/uploaded.json counts too; MAS92_Ep10 has its own Shorts title.
            continue  # this short is already public on the channel
        series = str(r.get("series_label") or "")
        feed.append({"name": hits[-1][1], "url": rec["url"], "at": rec.get("at", ""),
                     "title": _short_title(r["title"]),
                     "description": (f"The 3-minute summary of {r['title']}.\n\n"
                                     "Full video, with every step and diagram: https://www.scaitechs.com/videos/\n\n"
                                     "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture · info@scaitechs.com\n\n"
                                     "General information only, not professional advice. Product names are trademarks of their "
                                     "respective owners; SCAITECHS LTD is independent.\n\n#Shorts")})
    items = []
    for f in feed:
        items.append(f"""  <item>
   <title>{escape(f['title'])}</title>
   <link>{escape(f['url'])}</link>
   <guid isPermaLink="false">{escape(f['name'])}</guid>
   <pubDate>{escape(rfc822(f.get('at', '')))}</pubDate>
   <description>{escape(f['description'])}</description>
   <enclosure url="{escape(f['url'])}" type="video/mp4" length="0"/>
  </item>""")
    rss = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0">\n <channel>\n'
           '  <title>SCAITECHS LTD videos ready for YouTube</title>\n  <link>https://www.scaitechs.com</link>\n'
           '  <description>GREEN reviewed episodes waiting for YouTube upload</description>\n'
           f'  <lastBuildDate>{NOW.strftime("%a, %d %b %Y %H:%M:%S +0000")}</lastBuildDate>\n'
           + "\n".join(items) + "\n </channel>\n</rss>\n")
    open(os.path.join(ROOT, "status", "feed_youtube.xml"), "w", encoding="utf-8").write(rss)
    print(json.dumps(status["counts"]), status["health"], "; ".join(blockers))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8").write(
            f"## Pipeline status\n\nHealth: **{status['health']}**  \nCounts: {status['counts']}  \n"
            + "".join(f"- {b}\n" for b in blockers))


def rfc822(iso):
    try:
        d = datetime.datetime.fromisoformat(iso.replace("Z", "+00:00"))
    except Exception:
        d = NOW
    return d.strftime("%a, %d %b %Y %H:%M:%S +0000")


def write_dashboard_csv(status):
    """status/dashboard_v1.csv: open items first, read by the private Google Sheet SCAITECHS_Master_Dashboard_v1
    through IMPORTDATA (no script, no trigger). Holds only what this public repository already shows."""
    import csv
    rows = [["area", "item", "state", "next step", "owner", "since"]]
    for b in status["blockers"]:
        rows.append(["videos", b[:120], "BLOCKED", "Claude fixes", "Claude", status["generated_at"]])
    for k, v in status["episodes"].items():
        if v.get("second_review") in ("VERIFY", "FIX"):
            rows.append(["videos", k, "second review " + v["second_review"], "Claude checks the findings in reviews/second_" + k + ".md", "Claude", v.get("reviewed_at", "")])
        elif v.get("second_review") == "NOTED":
            rows.append(["videos", k, "minor fix noted (public video)", "fix at the refresh: " + v.get("second_review_note", "")[:160], "owner", v.get("reviewed_at", "")])
    for k, v in status["episodes"].items():
        if v.get("pronunciation") == "FAIL" and not v.get("youtube"):
            rows.append(["videos", k, "pronunciation gate FAIL", "Claude fixes: " + "; ".join(v.get("pronunciation_findings", []))[:200], "Claude", status["generated_at"]])
    order = {"fix": 0, "publish_web": 1, "youtube": 2, "linkedin": 3}
    def base_ver(n):
        m = re.match(r"^(.*)_v([\d.]+)$", n)
        return (m.group(1), tuple(int(x) for x in m.group(2).split(".") if x.isdigit())) if m else (n, ())
    latest = {}
    for k in status["episodes"]:
        b, v = base_ver(k)
        if v >= latest.get(b, ()):
            latest[b] = v
    # older versions superseded by a newer one are not open items
    open_eps = [(k, v) for k, v in status["episodes"].items() if not v.get("youtube") and base_ver(k)[1] == latest[base_ver(k)[0]]]
    open_eps.sort(key=lambda kv: min([order[o] for o in order if str(kv[1].get("next", "")).startswith(o)] or [9]))
    for k, v in open_eps:
        rows.append(["videos", k, v.get("review", ""), v.get("next", ""), "pipeline", v.get("reviewed_at", "")])
    done = [(k, v) for k, v in status["episodes"].items() if v.get("youtube")]
    for k, v in done:
        rows.append(["videos (done)", k, "on YouTube", v.get("next", ""), "pipeline", v.get("reviewed_at", "")])
    c = status["counts"]
    rows.append(["meters", "GitHub Actions minutes this month", str(status.get("actions_minutes_this_month")), "public repo: free", "", status["generated_at"]])
    rows.append(["meters", "episodes green / web / YouTube", f"{c['green']} / {c['in_website_storage']} / {c['on_youtube']}", "", "", status["generated_at"]])
    try:
        tts = load("status/tts_usage.json", {})
        cur = tts.get(NOW.strftime("%Y-%m"), {})
        rows.append(["meters", "Azure TTS characters this month", f"{cur.get('azure_chars', 0)} of 500000", "Kokoro takes over at the cap", "", cur.get("updated", "")])
    except Exception:
        pass
    with open(os.path.join(ROOT, "status", "dashboard_v1.csv"), "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(rows)


if __name__ == "__main__":
    main()
