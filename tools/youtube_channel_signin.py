#!/usr/bin/env python3
"""One-time sign-in for a language channel, then its uploads in the same run. Nothing is stored.

The owner signs in at Google for one channel and pastes the address he lands on into the workflow form.
The single-use code in it is exchanged here, with the client secret that only GitHub holds, for a
short-lived access token. No refresh token is requested. The token stays in memory and is never printed.
The uploader checks that the sign-in belongs to the expected channel before anything is uploaded.
usage: youtube_channel_signin.py it|es|fr     (reads the pasted address from the event file)
       youtube_channel_signin.py --selftest   (sends a made-up code: Google must answer invalid_grant)
"""
import json, os, sys
from urllib.parse import parse_qs, urlparse
import requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

REDIRECT = "https://developers.google.com/oauthplayground"
NEEDED = {"https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube.force-ssl"}


def code_from(address):
    u = urlparse(address.strip())
    if u.scheme != "https" or u.netloc != "developers.google.com" or not u.path.startswith("/oauthplayground"):
        sys.exit("The pasted text is not the address Google sent you to: nothing uploaded.")
    code = parse_qs(u.query).get("code", [""])[0]
    if not code:
        sys.exit("The pasted address has no sign-in code (access refused?): nothing uploaded.")
    return code


def exchange(code):
    r = requests.post("https://oauth2.googleapis.com/token", timeout=60, data={
        "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
        "code": code, "redirect_uri": REDIRECT, "grant_type": "authorization_code"})
    try:
        d = r.json()
    except ValueError:
        d = {}
    return r.status_code, d


def main(arg):
    if arg == "--selftest":
        status, d = exchange("4/made-up-code-for-the-test")
        print("Google answered", status, d.get("error"))
        sys.exit(0 if d.get("error") == "invalid_grant" else 1)
    if arg not in ("it", "es", "fr"):
        sys.exit("Unknown channel: nothing uploaded.")
    with open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8") as f:
        code = code_from(json.load(f)["inputs"]["address"])
    print(f"::add-mask::{code}")
    status, d = exchange(code)
    if status != 200 or "access_token" not in d:
        sys.exit(f"Google refused the sign-in ({d.get('error', status)}): nothing uploaded.")
    tok = d["access_token"]
    print(f"::add-mask::{tok}")
    if not NEEDED <= set(d.get("scope", "").split()):
        sys.exit("Not all permissions were ticked at the sign-in: nothing uploaded.")
    import youtube_upload as yu
    import youtube_upload_direct as direct
    yu.access_token = lambda: tok
    os.environ[f"YT_REFRESH_TOKEN_{arg.upper()}"] = "not-used"
    direct.main(f"academy/channel-{arg}/upload.json")


if __name__ == "__main__":
    main(sys.argv[1])
