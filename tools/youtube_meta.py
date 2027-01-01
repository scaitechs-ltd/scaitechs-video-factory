#!/usr/bin/env python3
"""Read and correct the metadata of videos already on the SCAITECHS LTD channel (v1.0, 21 Dec 2026).
Used by the post-publish auto-review loop (tools/post_publish_review.py); never uploads or deletes a video.

  get(ids)                         -> {id: {"title", "description", "privacy"}}     (videos.list, 1 unit per call)
  update_text(id, title, desc)     keeps category, tags and language; changes only title/description (50 units)
  set_privacy(id, privacy)         public / unlisted / private, verified by reading it back (50 units)
  replace_captions(id, srt)        deletes the English tracks this channel uploaded, inserts the corrected SRT
                                   (50 + 400 units). Auto-generated YouTube tracks are left alone.
env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (repository secrets). Nothing secret is printed.
Provided as internal tooling without warranty. SCAITECHS LTD.
"""
import os, sys, time
import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import youtube_upload as yu  # noqa: E402  (same OAuth client, error handling and caption upload)
import legal_notes  # noqa: E402

_TOK = {}


def token():
    if "t" not in _TOK:
        _TOK["t"] = yu.access_token()
    return _TOK["t"]


def _h():
    return {"Authorization": f"Bearer {token()}"}


def get(ids):
    out = {}
    ids = [i for i in ids if i]
    for k in range(0, len(ids), 50):
        r = yu.check(requests.get(f"{yu.YT}/videos", params={"part": "snippet,status", "id": ",".join(ids[k:k + 50])},
                                  headers=_h(), timeout=60), "Read videos").json()
        for it in r.get("items", []):
            out[it["id"]] = {"title": it["snippet"].get("title", ""), "description": it["snippet"].get("description", ""),
                             "privacy": it["status"].get("privacyStatus", "")}
    return out


def update_text(vid, title=None, description=None):
    r = yu.check(requests.get(f"{yu.YT}/videos", params={"part": "snippet", "id": vid}, headers=_h(), timeout=60), "Read snippet").json()
    if not r.get("items"):
        raise RuntimeError(f"{vid}: not found")
    sn = r["items"][0]["snippet"]
    body = {"id": vid, "snippet": {k: sn[k] for k in ("title", "description", "categoryId", "tags", "defaultLanguage",
                                                       "defaultAudioLanguage") if k in sn}}
    if title is not None:
        body["snippet"]["title"] = title[:100]
    if description is not None:
        # 1 Jan 2027: a corrected text keeps the notes. The AI note only when the old or the new text says that AI was used.
        lang = sn.get("defaultLanguage") or sn.get("defaultAudioLanguage") or "en"
        kind = legal_notes.kind_from(description) or legal_notes.kind_from(sn.get("description", ""))
        body["snippet"]["description"] = legal_notes.description_with_notes(description, lang, kind)
    yu.check(requests.put(f"{yu.YT}/videos", params={"part": "snippet"}, json=body, headers=_h(), timeout=60), "Update snippet")
    return True


def set_privacy(vid, privacy):
    for attempt in range(4):
        yu.check(requests.put(f"{yu.YT}/videos", params={"part": "status"}, timeout=60, headers=_h(),
                              json={"id": vid, "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": False}}), "Set privacy")
        time.sleep(10)
        now = get([vid]).get(vid, {}).get("privacy")
        if now == privacy:
            return True
    return False


def replace_captions(vid, srt):
    if yu.captions_paused():      # before the old ones are deleted
        raise RuntimeError("subtitles are paused, the present ones stay")
    r = yu.check(requests.get(f"{yu.YT}/captions", params={"part": "snippet", "videoId": vid}, headers=_h(), timeout=60), "List captions").json()
    for c in r.get("items", []):
        sn = c.get("snippet", {})
        if sn.get("language", "").startswith("en") and sn.get("trackKind") != "asr":
            yu.check(requests.delete(f"{yu.YT}/captions", params={"id": c["id"]}, headers=_h(), timeout=60), "Delete old captions")
    yu.upload_captions(token(), vid, srt)
    return True
