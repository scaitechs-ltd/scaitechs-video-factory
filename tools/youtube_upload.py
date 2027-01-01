#!/usr/bin/env python3
"""Upload reviewed episodes to the SCAITECHS LTD YouTube channel (YouTube Data API v3, resumable upload).

usage: python3 tools/youtube_upload.py [--episodes "episode02 MAS92_Ep03"] [--privacy public] [--playlist "Name"]
                                       [--unlist-old true] [--require-green true]
With no --episodes it uploads every episode whose latest review is GREEN and that is not in uploads/uploaded.json.
env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (secrets), GITHUB_TOKEN, GITHUB_REPOSITORY, GITHUB_STEP_SUMMARY.
Stops cleanly on quotaExceeded / uploadLimitExceeded and records the time in uploads/uploaded.json;
the next run carries on where this one stopped.
"""
import argparse, datetime, glob, io, json, os, re, sys, tempfile, time, zipfile
import importlib.util
import requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import legal_notes  # noqa: E402  (1 Jan 2027: the notes of data/legal_notes.json)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "uploads", "uploaded.json")
YT = "https://www.googleapis.com/youtube/v3"
YT_UP = "https://www.googleapis.com/upload/youtube/v3"
CHUNK = 16 * 1024 * 1024
STOP_REASONS = {"quotaExceeded", "uploadLimitExceeded", "dailyLimitExceeded", "rateLimitExceeded"}
NOW = lambda: datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
REPORT = []


class StopForToday(Exception):
    pass


def say(line):
    print(line, flush=True); REPORT.append(line)


def vkey(v):
    return tuple(int(x) for x in re.findall(r"\d+", v)) or (0,)


def split_name(name):
    m = re.match(r"^(.*)_(v\d+(?:\.\d+)*)$", name)
    return (m.group(1), m.group(2)) if m else (name, "v0")


# ---------------- Google auth and API errors ----------------
def access_token():
    r = requests.post("https://oauth2.googleapis.com/token", timeout=60, data={
        "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"})
    if r.status_code != 200:
        sys.exit(f"Could not get a YouTube access token ({r.status_code}): {r.text[:300]}\n"
                 "Check the three YT_ secrets; a refresh token from an OAuth app left in 'Testing' expires after 7 days.")
    return r.json()["access_token"]


def check(r, what):
    if r.status_code < 300:
        return r
    reasons = set()
    try:
        err = r.json().get("error", {})
        reasons = {e.get("reason") for e in err.get("errors", [])}
    except Exception:
        pass
    # 22 Dec 2026: a video already in the playlist (409 alreadyExists, seen 20 Dec) is the wanted end state, not a failure
    if r.status_code == 409 and "alreadyExists" in reasons and what.startswith("Playlist insert"):
        say(f"  {what}: already there, nothing to do")
        return r
    if reasons & STOP_REASONS:
        raise StopForToday(f"{what}: {', '.join(sorted(reasons & STOP_REASONS))}")
    raise RuntimeError(f"{what} failed ({r.status_code}): {r.text[:400]}")


# ---------------- episode metadata ----------------
def episode_index():
    idx = {}
    for p in glob.glob(os.path.join(ROOT, "episodes", "*", "episode.json")):
        j = json.load(open(p, encoding="utf-8"))
        idx[j["name"]] = {"folder": os.path.basename(os.path.dirname(p)), "title": j.get("title", "")}
    return idx


def latest_reviews():
    best = {}
    for p in glob.glob(os.path.join(ROOT, "reviews", "review_*.json")):
        r = json.load(open(p, encoding="utf-8"))
        k = (vkey(r["version"]), r.get("reviewed_at", ""))
        if r["episode"] not in best or k > best[r["episode"]][0]:
            best[r["episode"]] = (k, r)
    return {ep: r for ep, (k, r) in best.items()}


def description_for(folder, ep):
    """Repo publish metadata first (episodes/<folder>/youtube_description.txt), then the mirrored publish/ files."""
    own = os.path.join(ROOT, "episodes", folder, "youtube_description.txt") if folder else ""
    if own and os.path.exists(own):
        return open(own, encoding="utf-8").read().strip()
    c = glob.glob(os.path.join(ROOT, "publish", f"{ep}_v*_YouTube_Description_v*.txt"))
    if not c:
        return ""
    def k(p):
        m = re.search(r"_(v[\d.]+)_YouTube_Description_(v\d+)\.txt$", p)
        return (vkey(m.group(1)), vkey(m.group(2))) if m else ((0,), (0,))
    return open(max(c, key=k), encoding="utf-8").read().strip()


def playlist_from(desc):
    m = re.search(r"^Playlist:\s*(.+?),\s*on the SCAITECHS", desc, re.M)
    return m.group(1).strip() if m else ""


def tags_from(desc):
    tags = re.findall(r"#(\w+)", desc)
    return list(dict.fromkeys(tags))[:15]


# ---------------- getting the MP4 and SRT from the render run ----------------
def fetch_render(run_id, name, dest):
    repo, tok = os.environ["GITHUB_REPOSITORY"], os.environ["GITHUB_TOKEN"]
    h = {"Authorization": f"Bearer {tok}", "Accept": "application/vnd.github+json"}
    arts = []
    for rid in str(run_id).split():  # older reviews may list several render runs
        arts += requests.get(f"https://api.github.com/repos/{repo}/actions/runs/{rid}/artifacts",
                             headers=h, timeout=60).json().get("artifacts", [])
    for a in arts:
        if a.get("expired") or not a["name"].startswith("video-"):
            continue
        z = requests.get(a["archive_download_url"], headers=h, timeout=1800)
        z.raise_for_status()
        with zipfile.ZipFile(io.BytesIO(z.content)) as zf:
            members = {os.path.basename(m): m for m in zf.namelist()}
            if f"{name}.mp4" in members:
                for ext in (".mp4", ".srt"):
                    if f"{name}{ext}" in members:
                        with open(os.path.join(dest, f"{name}{ext}"), "wb") as f:
                            f.write(zf.read(members[f"{name}{ext}"]))
                return os.path.join(dest, f"{name}.mp4")
    raise RuntimeError(f"{name}.mp4 not found in render run {run_id} (artifacts are kept 30 days: re-run Render video)")


def backlog_index():
    """status/youtube_backlog_full.json: one entry per long video and short with g (name), t (title), u (MP4 in
    website storage) and d (description). Used when a render artifact has expired (kept 30 days) and for shorts."""
    p = os.path.join(ROOT, "status", "youtube_backlog_full.json")
    if not os.path.exists(p):
        return {}
    return {x["g"]: x for x in json.load(open(p, encoding="utf-8")) if x.get("g") and x.get("u")}


def fetch_storage(url, name, dest):
    out = os.path.join(dest, f"{name}.mp4")
    with requests.get(url, stream=True, timeout=1800) as r:
        r.raise_for_status()
        with open(out, "wb") as f:
            for part in r.iter_content(4 * 1024 * 1024):
                f.write(part)
    if os.path.getsize(out) < 100_000:
        raise RuntimeError(f"{name}.mp4 from website storage is too small ({os.path.getsize(out)} bytes)")
    return out


def fetch_mp4(rev, name, dest, backlog):
    """Render artifact first; if it is missing or expired, the MP4 already published to website storage."""
    err = None
    if str(rev.get("render_run_id") or "").strip():
        try:
            return fetch_render(rev["render_run_id"], name, dest)
        except Exception as e:
            err = e
    b = backlog.get(name)
    if b:
        say(f"  {name}: using the website-storage MP4 {b['u']}")
        return fetch_storage(b["u"], name, dest)
    raise err or RuntimeError(f"{name}.mp4: no render run and no website-storage entry in status/youtube_backlog_full.json")


def captions_for(name, folder, dest):
    src = os.path.join(dest, f"{name}.srt")
    if not os.path.exists(src) and folder:
        src = os.path.join(ROOT, "episodes", folder, f"{name}.srt")
    if not os.path.exists(src):
        c = glob.glob(os.path.join(ROOT, "publish", f"{name}_captions_v*.srt"))
        if not c:
            return ""
        return max(c, key=lambda p: vkey(re.search(r"_captions_(v\d+)", p).group(1)))  # already fixed
    spec = importlib.util.spec_from_file_location("fixsrt", os.path.join(ROOT, "tools", "fix_srt_names_v3.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    out = os.path.join(dest, f"{name}_captions.srt")
    mod.main(src, out)
    return out


def captions_paused():
    """Subtitles cost 400 units each. While status/youtube_captions_pause.json has a date in the future, and the notes job is not finished,
    they wait and are added later. Never an error: a missing or damaged file means no pause."""
    try:
        until = json.load(open(os.path.join(ROOT, "status", "youtube_captions_pause.json"), encoding="utf-8"))["until"]
        if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", until) or NOW() >= until:
            return False
    except (OSError, ValueError, KeyError, TypeError):
        return False
    try:
        return not json.load(open(os.path.join(ROOT, "status", "youtube_notes_state.json"), encoding="utf-8")).get("finished")
    except (OSError, ValueError, AttributeError):
        return True


# ---------------- YouTube calls ----------------
def upload_video(tok, path, title, desc, tags, privacy, lang="en-GB", ai_label=None, ai_kind=None):
    """1 Jan 2027: the last place before YouTube, so every waiting upload gets the AI note and the protection line here.
    When they cannot be added (unknown language, too long, no wording file) this stops and nothing is uploaded.
    ai_label None = on: every voice of this factory is AI. False only for a real person's own voice. ai_kind: presenter, presenter_m, voice."""
    try:
        desc, ai_label = legal_notes.for_upload(desc, lang, ai_label, ai_kind)
    except legal_notes.NotesError as e:
        raise RuntimeError(f"not uploaded, the notes cannot be added: {e}") from e
    size = os.path.getsize(path)
    body = {"snippet": {"title": title[:100], "description": desc, "tags": tags, "categoryId": "28",
                        "defaultLanguage": lang, "defaultAudioLanguage": lang},
            "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": False, "embeddable": True,
                       # 24 Dec 2026: label sent with the upload, so no video is ever public without it
                       **({"containsSyntheticMedia": True} if ai_label else {})}}
    r = check(requests.post(f"{YT_UP}/videos", params={"uploadType": "resumable", "part": "snippet,status"},
                            json=body, timeout=60, headers={
                                "Authorization": f"Bearer {tok}", "X-Upload-Content-Type": "video/mp4",
                                "X-Upload-Content-Length": str(size)}), "Start upload")
    url, pos, tries = r.headers["Location"], 0, 0
    with open(path, "rb") as f:
        while True:
            f.seek(pos); data = f.read(CHUNK)
            end = pos + len(data) - 1
            try:
                r = requests.put(url, data=data, timeout=600, headers={
                    "Authorization": f"Bearer {tok}", "Content-Length": str(len(data)),
                    "Content-Range": f"bytes {pos}-{end}/{size}"})
            except requests.RequestException:
                r = None
            if r is not None and r.status_code in (200, 201):
                return r.json()
            if r is not None and r.status_code == 308:
                rng = r.headers.get("Range")
                pos = int(rng.split("-")[1]) + 1 if rng else 0; tries = 0
                continue
            if r is not None and r.status_code not in (500, 502, 503, 504):
                check(r, "Upload")
            tries += 1
            if tries > 6:
                raise RuntimeError("Upload kept failing; it will be retried on the next run")
            time.sleep(min(60, 2 ** tries))
            q = requests.put(url, timeout=60, headers={"Authorization": f"Bearer {tok}", "Content-Length": "0",
                                                       "Content-Range": f"bytes */{size}"})
            if q.status_code in (200, 201):
                return q.json()
            rng = q.headers.get("Range")
            pos = int(rng.split("-")[1]) + 1 if (q.status_code == 308 and rng) else 0


def upload_captions(tok, vid, srt):
    meta = json.dumps({"snippet": {"videoId": vid, "language": "en-GB", "name": "English (United Kingdom)"}})
    boundary = "scaitechs-captions-boundary"
    body = (f"--{boundary}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{meta}\r\n"
            f"--{boundary}\r\nContent-Type: application/octet-stream\r\n\r\n").encode() + \
        open(srt, "rb").read() + f"\r\n--{boundary}--\r\n".encode()
    check(requests.post(f"{YT_UP}/captions", params={"uploadType": "multipart", "part": "snippet"}, data=body,
                        timeout=300, headers={"Authorization": f"Bearer {tok}",
                                              "Content-Type": f"multipart/related; boundary={boundary}"}), "Captions")


def playlist_id(tok, title, state, privacy):
    cache = state.setdefault("playlists", {})
    if title in cache:
        return cache[title]
    page = None
    while True:
        r = check(requests.get(f"{YT}/playlists", params={"part": "snippet", "mine": "true", "maxResults": 50,
                                                          **({"pageToken": page} if page else {})},
                               headers={"Authorization": f"Bearer {tok}"}, timeout=60), "List playlists").json()
        for p in r.get("items", []):
            if p["snippet"]["title"].strip().lower() == title.strip().lower():
                cache[title] = p["id"]; return p["id"]
        page = r.get("nextPageToken")
        if not page:
            break
    r = check(requests.post(f"{YT}/playlists", params={"part": "snippet,status"}, timeout=60,
                            headers={"Authorization": f"Bearer {tok}"},
                            json={"snippet": {"title": title, "defaultLanguage": "en-GB",
                                              "description": f"{title}, a SCAITECHS LTD series."},
                                  "status": {"privacyStatus": "public" if privacy == "public" else privacy}}),
              "Create playlist").json()
    say(f"Created playlist '{title}'")
    cache[title] = r["id"]; return r["id"]


def add_to_playlist(tok, pid, vid):
    check(requests.post(f"{YT}/playlistItems", params={"part": "snippet"}, timeout=60,
                        headers={"Authorization": f"Bearer {tok}"},
                        json={"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": vid}}}),
          "Playlist insert")


def make_unlisted(tok, vid):
    check(requests.put(f"{YT}/videos", params={"part": "status"}, timeout=60,
                       headers={"Authorization": f"Bearer {tok}"},
                       json={"id": vid, "status": {"privacyStatus": "unlisted", "selfDeclaredMadeForKids": False}}),
          "Make old version unlisted")


# ---------------- main ----------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--episodes", default="")
    ap.add_argument("--privacy", default="public", choices=["public", "unlisted", "private"])
    ap.add_argument("--playlist", default="")
    ap.add_argument("--unlist-old", default="true")
    ap.add_argument("--require-green", default="true")
    a = ap.parse_args()
    for s in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"):
        if not os.environ.get(s):
            print(f"::notice::Secret {s} is not set yet: nothing uploaded."); return
    state = json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}
    state.setdefault("uploaded", {}); state.setdefault("state", {})
    idx, reviews, backlog = episode_index(), latest_reviews(), backlog_index()
    by_folder = {v["folder"]: n for n, v in idx.items()}

    # what to upload
    todo = []
    if a.episodes.strip():
        for e in a.episodes.split():
            name = by_folder.get(e, e)
            ep, ver = split_name(name)
            rev = reviews.get(ep) or reviews.get(e)
            if not rev and "_Reel_" in e and e in backlog:
                # a short (3-minute reel) named explicitly by its full backlog name, e.g. EVO_Ep01_v1.3_Reel_v1.1_916
                b = backlog[e]
                rev = {"name": e, "episode": e, "version": split_name(e.split("_Reel_")[0])[1], "verdict": "GREEN",
                       "title": b.get("t", ""), "render_run_id": "", "short": True}
            if not rev:
                say(f"- {e}: no review found, skipped"); continue
            if a.require_green == "true" and rev["verdict"] != "GREEN":
                say(f"- {rev['name']}: latest review is {rev['verdict']}, skipped"); continue
            todo.append(rev)
    elif os.environ.get("YT_ALLOW_ALL", "").lower() != "true":
        # 14 Dec 2026: a blank list duplicated videos uploaded earlier by Zapier. Name episodes explicitly
        #; 'ALL' sets YT_ALLOW_ALL and needs Flavio's OK.
        say("No episodes named: nothing uploaded. Dispatch with an explicit episode list.")
        finish(state); return
    else:
        for ep, rev in sorted(reviews.items()):
            if rev["verdict"] == "GREEN" and rev["name"] not in state["uploaded"]:
                todo.append(rev)
    if not todo:
        say("Nothing to upload."); finish(state); return

    tok = access_token()
    try:
        for rev in todo:
            name, ep = rev["name"], rev["episode"]
            if name in state["uploaded"]:
                say(f"- {name}: already uploaded ({state['uploaded'][name]['url']}), skipped"); continue
            meta = idx.get(name, {"folder": rev.get("episode_folder", ""), "title": rev.get("title", "")})
            title = meta["title"] or rev.get("title") or name
            desc = "" if rev.get("short") else description_for(meta["folder"], ep)
            if not desc and name in backlog:
                desc = backlog[name].get("d", "").strip()
            if not desc:
                say(f"- {name}: no YouTube description found (episodes/{meta['folder']}/youtube_description.txt "
                    f"or publish/{ep}_v*_YouTube_Description_v*.txt), skipped"); continue
            try:
                with tempfile.TemporaryDirectory() as td:
                    mp4 = fetch_mp4(rev, name, td, backlog)
                    srt = "" if rev.get("short") else captions_for(name, meta["folder"], td)
                    v = upload_video(tok, mp4, title, desc, tags_from(desc), a.privacy)
                    vid = v["id"]
                    rec = {"video_id": vid, "url": f"https://youtu.be/{vid}", "title": title, "uploaded_at": NOW(),
                           "privacy_requested": a.privacy, "privacy_now": v.get("status", {}).get("privacyStatus", ""),
                           "review": "" if rev.get("short") else f"review_{ep}_{rev['version']}.json", "captions": False, "playlist": "",
                           "notes": "2027-01-01", **({"ai_label": True} if v.get("status", {}).get("containsSyntheticMedia") is True else {})}
                    state["uploaded"][name] = rec
                    say(f"- {name}: uploaded {rec['url']} ({rec['privacy_now'] or a.privacy})")
                    if a.privacy == "public" and rec["privacy_now"] and rec["privacy_now"] != "public":
                        say(f"  YouTube kept it {rec['privacy_now']}: the Google Cloud project has not passed the YouTube "
                            "API audit yet, so make it public in YouTube Studio for now.")
                    if srt:   # kept in publish/, so that subtitles that have to wait are never lost
                        kept = os.path.join(ROOT, "publish", f"{name}_captions_v1.srt")
                        new = not glob.glob(os.path.join(ROOT, "publish", f"{name}_captions_v*.srt"))
                        if new:
                            open(kept, "wb").write(open(srt, "rb").read())
                        rec["captions_waiting"] = ["en-GB"]
                    if srt and captions_paused():
                        say("  captions wait (status/youtube_captions_pause.json), added later by the daily run")
                    elif srt:
                        upload_captions(tok, vid, srt); rec["captions"] = True; rec.pop("captions_waiting")
                        if new:
                            os.remove(kept)
                        say(f"  captions added from {os.path.basename(srt)}")
                    pl = a.playlist.strip() or playlist_from(desc)
                    if pl:
                        add_to_playlist(tok, playlist_id(tok, pl, state, a.privacy), vid); rec["playlist"] = pl
                        say(f"  added to playlist '{pl}'")
                    if a.unlist_old == "true":
                        for old, o in state["uploaded"].items():
                            if old != name and split_name(old)[0] == ep and not o.get("unlisted"):
                                make_unlisted(tok, o["video_id"]); o["unlisted"] = NOW()
                                say(f"  older version {old} made unlisted (not deleted)")
            except StopForToday:
                raise
            except Exception as e:
                say(f"- {name}: FAILED: {e}")
            finally:
                save(state)
        state["state"].pop("stopped_at", None); state["state"].pop("stop_reason", None)
    except StopForToday as e:
        state["state"]["stopped_at"] = NOW(); state["state"]["stop_reason"] = str(e)
        say(f"Stopped for today: {e}. The next scheduled run carries on (the YouTube quota resets at midnight Pacific time).")
    finish(state)


def save(state):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    json.dump(state, open(STATE, "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def finish(state):
    state["state"]["last_run"] = NOW(); save(state)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8").write("## YouTube upload\n\n" + "\n".join(REPORT) + "\n")


if __name__ == "__main__":
    main()
