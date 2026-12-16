"""Google OAuth helper for the free (Zapier-free) workers. v1.0, 14 Dec 2026.

One Google OAuth client serves YouTube, Gmail and Calendar. Secrets (repo -> Settings -> Secrets -> Actions):
  GOOGLE_CLIENT_ID / GOOGLE_CLIENT_SECRET   (fall back to YT_CLIENT_ID / YT_CLIENT_SECRET)
  GMAIL_REFRESH_TOKEN                       (falls back to YT_REFRESH_TOKEN when that token was granted the Gmail scopes)
See tools/zapier_exit_setup.md. Nothing secret is ever printed: this repo and its run logs are public.
"""
import json
import os
import urllib.error
import urllib.parse
import urllib.request


def env(*names):
    for n in names:
        v = os.environ.get(n, "").strip()
        if v:
            return v
    return ""


def access_token(kind="gmail"):
    cid = env("GOOGLE_CLIENT_ID", "YT_CLIENT_ID")
    sec = env("GOOGLE_CLIENT_SECRET", "YT_CLIENT_SECRET")
    rt = env("GMAIL_REFRESH_TOKEN", "YT_REFRESH_TOKEN") if kind == "gmail" else env("YT_REFRESH_TOKEN")
    if not (cid and sec and rt):
        return None
    data = urllib.parse.urlencode({"client_id": cid, "client_secret": sec, "refresh_token": rt,
                                   "grant_type": "refresh_token"}).encode()
    req = urllib.request.Request("https://oauth2.googleapis.com/token", data=data, method="POST")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["access_token"]


def api(token, method, url, body=None, params=None):
    if params:
        url += "?" + urllib.parse.urlencode(params, doseq=True)
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method,
                                 headers={"Authorization": "Bearer " + token, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{method} {url.split('?')[0]} -> HTTP {e.code}") from None
