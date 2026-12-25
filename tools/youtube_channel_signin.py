#!/usr/bin/env python3
"""One sign-in for a language channel, kept locked for later uploads, then its waiting uploads in the same run.

The owner signs in at Google for one channel and pastes the address he lands on into the workflow form.
The single-use code in it is exchanged here, with the client secret that only GitHub holds, for a
short-lived access token and a lasting sign-in. The first stays in memory. The second is saved only in locked form
(tools/channel_key.py), so later uploads need no new sign-in. Neither is ever printed.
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
    # YouTube only: a sign-in that could also reach Drive, Gmail or anything else is refused and cancelled
    extra = [s for s in d["scope"].split() if not s.startswith("https://www.googleapis.com/auth/youtube")]
    if extra:
        requests.post("https://oauth2.googleapis.com/revoke", data={"token": tok}, timeout=60)
        sys.exit("The sign-in link asked for more than YouTube: sign-in cancelled, nothing kept, nothing uploaded.")
    import channel_key
    import youtube_upload as yu
    import youtube_upload_direct as direct
    yu.access_token = lambda: tok
    os.environ[f"YT_REFRESH_TOKEN_{arg.upper()}"] = "not-used"
    lasting = d.get("refresh_token", "")
    if lasting:
        print(f"::add-mask::{lasting}")
    try:
        direct.right_channel(tok, arg)
    except yu.StopForToday:
        # the daily allowance is used up: keep the sign-in, every upload checks the channel again before it starts
        print("The daily allowance is used up: the channel is checked and the videos go up at the next daily run.")
        if lasting:
            channel_key.lock(arg, lasting)
        return
    if lasting:
        channel_key.lock(arg, lasting); print("Sign-in kept, locked: later uploads need no new sign-in.")
    else:
        print("::warning::Google sent no lasting sign-in: today's videos go up, later ones need a new sign-in.")
    direct.main(f"academy/channel-{arg}/upload.json")


if __name__ == "__main__":
    main(sys.argv[1])
