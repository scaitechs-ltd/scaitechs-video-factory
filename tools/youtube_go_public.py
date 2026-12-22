#!/usr/bin/env python3
"""Flavio's OK -> the SAME Unlisted YouTube preview goes public (v1.1, 22 Dec 2026). No second upload, never deletes.

v1.1 (Flavio, 22 Dec 2026 02:43 CET): YouTube does NOT wait for LinkedIn. Default order: scaitechs.com, then YouTube
public straight away in the same approval run (approve_publish.yml; opt-out: repository variable
YT_PUBLIC_ON_APPROVAL = false). LinkedIn is a later, separate step: tools/linkedin_queue_v4.py lists each published
item in status/linkedin_queue.json for a LinkedIn poster; nothing here posts to LinkedIn.
Also runs from .github/workflows/youtube_go_public.yml when Flavio starts it by hand (catch-up for held items).
Playlists: EVO -> "MRI Evolution", SUP -> "Support and Hypercare" (no playlist in the v4 cards). A playlist that does not
exist yet is created Unlisted and switched public only once its first video is public.

Items: every item of status/approvals.json (or of one run's change file) in state "published" that is not yet public
on YouTube (uploads/uploaded.json). Reels (40-60 s) are skipped: they have their own rule. For each item:
  1. the Unlisted preview of exactly this file: the private preview state (.preview_state/previews.json, restored from
     the Actions cache by the workflow; the repo is public so links are never committed or printed while unlisted),
     else a search of the channel's uploads for the title "PREVIEW - <name with spaces>". Its size must equal the MP4
     published to the website (record "bytes"; checked with YouTube's fileDetails when the state has no size).
     Different or missing -> "yt-held", nothing changes.
  2. final title, description, captions (SRT of the same render; re-downloaded from the run's artifact when this is a
     separate run), playlist, then privacy public, verified by reading it back.
     Description: v4 items -> composed from data/v4_articles.json (first two sentences of the v4 article, article link,
     AI-presenter line, MRI non-affiliation line when the episode covers MRI, disclaimer); other items ->
     tools/youtube_upload.description_for (no description -> held).
  3. older versions of the same episode on the channel (uploads/uploaded.json) -> Unlisted, with
     "NEW VERSION: https://youtu.be/<id>" at the top of their description (gate G3). Never deleted.

  youtube_go_public.py --run OUT.json [CHANGES.json]   YouTube calls; records to OUT.json only
                                                       (CHANGES.json = approve_publish.py change file; default: approvals)
  youtube_go_public.py --apply OUT.json                merge OUT.json into uploads/uploaded.json, status/approvals.json
                                                       and the private preview state (repeatable after a rebase)
AFTER_LINKEDIN=true (optional, off by default): only items put on the website before the newest LinkedIn post (status/linkedin_posted.json "last").
env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN; GITHUB_TOKEN + GITHUB_REPOSITORY (captions from the artifact).
Quota: about 700 units per video (captions 400, search ~2 per 50 uploads).
"""
import glob, io, json, os, re, sys, zipfile
import requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import youtube_upload as yu  # noqa: E402
import youtube_meta as ym  # noqa: E402

ROOT = yu.ROOT
PREV_PRIVATE = os.path.join(ROOT, ".preview_state", "previews.json")  # Actions cache, never committed
PREV_OLD = os.path.join(ROOT, "status", "previews.json")              # older runs kept it in the repo
APPROVALS = os.path.join(ROOT, "status", "approvals.json")
V4 = os.path.join(ROOT, "data", "v4_articles.json")
MEDIA = os.environ.get("APPROVED_MEDIA", "/tmp/approved_media")
SITE = "https://www.scaitechs.com"
# remade episodes whose older uploads have another code (G3 must still find them)
# series without a playlist in data/v4_articles.json (Flavio, 22 Dec 2026)
SERIES_PLAYLIST = {"EVO": "MRI Evolution", "SUP": "Support and Hypercare"}
OLD_CODES = {"INT_Ep02": "Episode02", "INT_Ep03": "Episode03", "INT_Ep04": "Episode04", "INT_Ep05": "Episode05",
             "INT_Ep00": "Episode00", "INT_Video01": "Video01"}


def load(p, d):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return d


def ep_meta(item):
    d = os.path.join(ROOT, "episodes", item.split("/")[0])
    f = os.path.join(d, "reel.json") if "/" in item and os.path.exists(os.path.join(d, "reel.json")) else os.path.join(d, "episode.json")
    return load(f, {})


# ---------------------------------------------------------------- finding the preview
def uploads_playlist():
    r = yu.check(requests.get(f"{yu.YT}/channels", params={"part": "contentDetails", "mine": "true"},
                              headers=ym._h(), timeout=60), "Channel").json()
    return r["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]


_UPLOADS = {}


def find_by_title(title):
    """Video id on the channel whose title is exactly `title` (newest first), or None. Unlisted uploads are listed
    because the call is made as the channel owner."""
    if not _UPLOADS:
        pl, page = uploads_playlist(), None
        while True:
            r = yu.check(requests.get(f"{yu.YT}/playlistItems", headers=ym._h(), timeout=60,
                                      params={"part": "snippet", "playlistId": pl, "maxResults": 50,
                                              **({"pageToken": page} if page else {})}), "Uploads").json()
            for it in r.get("items", []):
                t = it["snippet"]["title"]
                _UPLOADS.setdefault(t, it["snippet"]["resourceId"]["videoId"])
            page = r.get("nextPageToken")
            if not page:
                break
    return _UPLOADS.get(title)


def file_size(vid):
    r = yu.check(requests.get(f"{yu.YT}/videos", params={"part": "fileDetails,status", "id": vid},
                              headers=ym._h(), timeout=60), "File details").json()
    it = (r.get("items") or [{}])[0]
    return int(it.get("fileDetails", {}).get("fileSize") or 0), it.get("status", {}).get("privacyStatus", "")


def preview_of(key, want_bytes, prev):
    """(video_id, source) of the Unlisted preview of exactly this file, or (None, why)."""
    p = prev.get(key)
    if p and p.get("video_id"):
        if p.get("bytes") and p["bytes"] != want_bytes:
            return None, f"the preview on YouTube is a different file ({p['bytes']} bytes, website {want_bytes})"
        if p.get("bytes") == want_bytes:
            return p["video_id"], "preview state"
        vid = p["video_id"]
    else:
        vid = find_by_title("PREVIEW - " + key.replace("_", " "))
        if not vid:
            return None, f"no Unlisted preview titled 'PREVIEW - {key.replace('_', ' ')}' on the channel"
    size, _ = file_size(vid)
    if size != want_bytes:
        return None, f"the preview on YouTube is a different file ({size or 'unknown'} bytes, website {want_bytes})"
    return vid, "channel search + file size"


# ---------------------------------------------------------------- text
def v4_description(base):
    c = load(V4, {}).get("cards", {}).get(base)
    if not c:
        return "", ""
    who = {"Ada": "Ada", "Mark": "Mark", "Mei": "Mei"}.get(c.get("presenter"), "")
    lines = [c["en"], "", f"Read the full article: {SITE}{c['article']}", f"All videos: {SITE}/videos", ""]
    pl = c.get("playlist") or series_playlist(base)
    if pl:
        lines += [f"Playlist: {pl}, on the SCAITECHS LTD channel.", ""]
    lines += [(f"Presented by {who}, an AI-generated presenter. " if who else "Presenters are AI-generated. ")
              + "Written by Flavio Negri, SCAITECHS LTD."]
    if c.get("mri"):
        lines.append("SCAITECHS LTD is not affiliated with or endorsed by MRI Software.")
    lines += ["All companies, people, sites and figures in examples are synthetic.",
              "Disclaimer: general information only, not professional advice. SCAITECHS LTD accepts no responsibility for "
              "errors in calculations, information or advice in this video or the article. Check every step against your "
              "own release, licences and vendor documentation."]
    return "\n".join(lines), pl


def series_playlist(base):
    return SERIES_PLAYLIST.get(base.split("_")[0], "")


def playlist_find_or_create(title, state):
    """(playlist id, privacy). A missing playlist is created Unlisted; it goes public with its first public video."""
    cache = state.setdefault("playlists", {})
    page = None
    while True:
        r = yu.check(requests.get(f"{yu.YT}/playlists", headers=ym._h(), timeout=60,
                                  params={"part": "snippet,status", "mine": "true", "maxResults": 50,
                                          **({"pageToken": page} if page else {})}), "List playlists").json()
        for p in r.get("items", []):
            if p["id"] == cache.get(title) or p["snippet"]["title"].strip().lower() == title.strip().lower():
                cache[title] = p["id"]
                return p["id"], p.get("status", {}).get("privacyStatus", "")
        page = r.get("nextPageToken")
        if not page:
            break
    r = yu.check(requests.post(f"{yu.YT}/playlists", params={"part": "snippet,status"}, headers=ym._h(), timeout=60,
                               json={"snippet": {"title": title, "defaultLanguage": "en-GB",
                                                 "description": f"{title}, a SCAITECHS LTD series."},
                                     "status": {"privacyStatus": "unlisted"}}), "Create playlist").json()
    print(f"Created playlist '{title}' (Unlisted until its first video is public)")
    cache[title] = r["id"]
    return r["id"], "unlisted"


def playlist_public(pid, title):
    yu.check(requests.put(f"{yu.YT}/playlists", params={"part": "snippet,status"}, headers=ym._h(), timeout=60,
                          json={"id": pid, "snippet": {"title": title, "defaultLanguage": "en-GB",
                                                       "description": f"{title}, a SCAITECHS LTD series."},
                                "status": {"privacyStatus": "public"}}), "Playlist public")


def captions(name, rec):
    srt = os.path.join(MEDIA, f"{name}.srt")
    if os.path.exists(srt):
        return srt
    art = rec.get("artifact", {})
    if not (art.get("id") and os.environ.get("GITHUB_TOKEN")):
        return ""
    r = requests.get(f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}/actions/artifacts/{art['id']}/zip",
                     headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"}, timeout=600)
    if r.status_code != 200:
        return ""
    z = zipfile.ZipFile(io.BytesIO(r.content))
    srts = [n for n in z.namelist() if n.endswith(".srt") and os.path.basename(n).startswith(name)] or \
           [n for n in z.namelist() if n.endswith(".srt")]
    if len(srts) != 1:
        return ""
    os.makedirs(MEDIA, exist_ok=True)
    open(srt, "wb").write(z.read(srts[0]))
    return srt


# ---------------------------------------------------------------- one item
def go(item, rec, prev, uploaded, out):
    short = item.endswith("/short")
    name = rec["name"]
    key = f"{name}_916" if short else name
    if key in uploaded and uploaded[key].get("privacy_now") == "public":
        return "yt-done", "already public"
    if not rec.get("bytes"):
        return "yt-held", "no byte size in the approval record (published before 22 Dec 2026): switch it by hand"
    vid, how = preview_of(key, rec["bytes"], prev)
    if not vid:
        return "yt-held", how
    folder = item.split("/")[0]
    ep = yu.split_name(name)[0]
    if rec.get("content") == "v4" and not short:
        desc, pl = v4_description(ep)
        pl = pl or series_playlist(ep)
    else:
        desc = yu.description_for(folder, ep)
        pl = yu.playlist_from(desc) or series_playlist(ep)
    if not desc:
        return "yt-held", "no YouTube description (data/v4_articles.json or episodes/<folder>/youtube_description.txt)"
    title = rec.get("title") or ep_meta(item).get("title") or name
    ym.update_text(vid, title, desc)
    caps = False
    if not short:
        srt = captions(name, rec)
        if srt:
            ym.replace_captions(vid, yu.captions_for(name, folder, os.path.dirname(srt)))
            caps = True
    state = load(yu.STATE, {})
    pid, pl_priv = playlist_find_or_create(pl, state) if pl else ("", "")
    if pid:
        yu.add_to_playlist(ym.token(), pid, vid)
    if not ym.set_privacy(vid, "public"):
        return "yt-failed", "YouTube did not confirm public"
    if pid and pl_priv != "public":  # first public video of this playlist -> the playlist goes public too
        playlist_public(pid, pl)
    out["uploaded"][key] = {"video_id": vid, "url": f"https://youtu.be/{vid}", "title": title, "public_at": yu.NOW(),
                            "privacy_now": "public", "captions": caps, "playlist": pl, "found_by": how,
                            "source_run": str(rec.get("artifact", {}).get("run_id", "")), "approved_by": "Flavio"}
    out["playlists"].update(state.get("playlists", {}))
    out["previews"][key] = "approved by Flavio, public"
    bases = {ep, OLD_CODES.get(ep, ep)}
    for old, o in uploaded.items():  # gate G3: older versions Unlisted with a link to the new one, never deleted
        ob = yu.split_name(old.replace("_916", "").split("_Reel_")[0])[0]
        if old != key and ob in bases and short == old.endswith("_916") and "_Reel_" not in old and not o.get("unlisted"):
            cur = ym.get([o["video_id"]]).get(o["video_id"], {})
            d = cur.get("description", "")
            if f"youtu.be/{vid}" not in d:
                ym.update_text(o["video_id"], None, f"NEW VERSION: https://youtu.be/{vid}\n\n{d}")
            ym.set_privacy(o["video_id"], "unlisted")
            out["unlisted"][old] = yu.NOW()
    return "yt-public", f"https://youtu.be/{vid}"


def run(out_path, changes_path=None):
    if changes_path:
        recs = load(changes_path, {}).get("approvals", {})
    else:
        recs = load(APPROVALS, {}).get("items", {})
    prev = {**load(PREV_OLD, {}), **load(PREV_PRIVATE, {})}
    uploaded = load(yu.STATE, {}).get("uploaded", {})
    out = {"uploaded": {}, "unlisted": {}, "previews": {}, "playlists": {}, "log": {}}
    todo = [(i, r) for i, r in recs.items() if r.get("state") == "published" and not i.endswith("/reel")
            and r.get("youtube", {}).get("state") != "yt-public"]
    if os.environ.get("AFTER_LINKEDIN") == "true":  # order: website -> LinkedIn -> YouTube
        li = load(os.path.join(ROOT, "status", "linkedin_posted.json"), {})
        stamps = [str(v) for v in li.get("last", {}).values()] + [str(li.get("announced_at", ""))]
        last = max(re.sub(r"(T\d\d:\d\d)(\+00:00|Z)$", r"\1:00Z", t).replace("+00:00", "Z") for t in stamps)
        later = [(i, r) for i, r in todo if r.get("at", "9") <= last]
        for i, r in todo:
            if (i, r) not in later:
                print(f"- {i}: waiting for its LinkedIn post (last LinkedIn post {last or 'none'}, on the website {r.get('at')})")
        todo = later
    if not todo:
        print("Nothing published on the website is waiting for YouTube.")
    for item, rec in todo:
        try:
            st, why = go(item, rec, prev, uploaded, out)
        except yu.StopForToday as e:
            st, why = "yt-held", f"YouTube quota: {e}"
        except Exception as e:
            st, why = "yt-failed", str(e)[:300]
        out["log"][item] = {"state": st, "reason": why, "at": yu.NOW(), "name": rec.get("name")}
        shown = why if (st == "yt-public" or "youtu" not in why) else "(link not shown: still unlisted)"
        print(f"- {item}: {st} - {shown}")  # the repo is public: never print a link that is still unlisted
        json.dump(out, open(out_path, "w"), indent=1)
        if why.startswith("YouTube quota"):
            break
    json.dump(out, open(out_path, "w"), indent=1)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as s:
            s.write("## YouTube: approved previews made public\n\n" + "".join(
                f"- **{i}**: {l['state']}" + (f" - {l['reason']}" if l["state"] == "yt-public" or "youtu" not in l["reason"] else "")
                + "\n" for i, l in out["log"].items()) + ("" if out["log"] else "Nothing to do.\n"))


def apply(out_path):
    o = load(out_path, {})
    st = load(yu.STATE, {})
    st.setdefault("uploaded", {}).update(o.get("uploaded", {}))
    st.setdefault("playlists", {}).update(o.get("playlists", {}))
    for old, t in o.get("unlisted", {}).items():
        if old in st["uploaded"]:
            st["uploaded"][old]["unlisted"] = t
    yu.save(st)
    if o.get("log"):
        ap = load(APPROVALS, {})
        for it, l in o["log"].items():
            r = ap.get("items", {}).get(it)
            if r and r.get("name") == l.get("name"):
                r["youtube"] = l
        json.dump(ap, open(APPROVALS, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    if os.path.exists(PREV_PRIVATE) and o.get("previews"):  # private state only (saved back to the Actions cache)
        pv = load(PREV_PRIVATE, {})
        for k, v in o["previews"].items():
            if k in pv:
                pv[k]["review"], pv[k]["privacy"] = v, "public"
        json.dump(pv, open(PREV_PRIVATE, "w"), indent=1, sort_keys=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--run"] and len(a) in (2, 3):
        run(a[1], a[2] if len(a) == 3 else None)
    elif a[:1] == ["--apply"] and len(a) == 2:
        apply(a[1])
    else:
        sys.exit(__doc__)
