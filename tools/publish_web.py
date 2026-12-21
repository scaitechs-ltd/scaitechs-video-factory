#!/usr/bin/env python3
"""Upload GREEN episodes (MP4 + WebVTT captions) to the website's Azure blob container.

usage: python3 tools/publish_web.py <dir with rendered mp4/srt>
env:   AZ_LOGIN=success      keyless mode: the workflow signed in with azure/login (GitHub OIDC federated
                             credential, no stored key); uploads use `az storage blob upload --auth-mode login`
                             into AZURE_STORAGE_ACCOUNT (default scaitechsvideos) / AZURE_CONTAINER (default videos)
       AZURE_VIDEOS_SAS_URL  fallback only, used when the keyless login did not succeed
GREEN = latest reviews/review_<episode>_<version>.json says GREEN, or reviews/manual_verdicts.json
        has {"<name>": {"verdict": "GREEN", ...}} for the exact name and version.
Blob paths: mas92/<file> for the Moving to Maximo Application Suite 9.2 series, int/<file> for the Integration series.
Results go to uploads/web_uploaded.json. A tiny test blob is written first; a 403 there is recorded as
"SAS lacks write" and nothing else is attempted.
"""
import datetime, glob, json, os, re, subprocess, sys, tempfile, urllib.parse
import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "uploads", "web_uploaded.json")
VER = "2021-08-06"
APPROVED_EXTRA = set()  # names approved by Flavio in the current tools/approve_publish.py run (not yet committed)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def green_names():
    latest = {}
    for p in glob.glob(os.path.join(ROOT, "reviews", "review_*.json")):
        try:
            r = json.load(open(p, encoding="utf-8"))
        except Exception:
            continue
        n = r.get("name")
        if n and (n not in latest or r.get("reviewed_at", "") > latest[n].get("reviewed_at", "")):
            latest[n] = r
    g = {n for n, r in latest.items() if r.get("verdict") == "GREEN"}
    mp = os.path.join(ROOT, "reviews", "manual_verdicts.json")
    if os.path.exists(mp):
        for n, v in json.load(open(mp, encoding="utf-8")).items():
            if str(v.get("verdict", "")).upper() == "GREEN":
                g.add(n)
            else:
                g.discard(n)
    return g


def gate_blocks(name):
    """Reasons an episode version may not be published even when Gemini says GREEN (13 Dec 2026 gate)."""
    why = []
    lc = load_json_safe(os.path.join(ROOT, "status", "listen_check.json")).get(name, {})
    if lc.get("gate") != "PASS" or not lc.get("whisper"):
        why.append("pronunciation gate " + (lc.get("gate") or "not run"))
    # 21 Dec 2026: an episode.json "publish_hold" (e.g. Mei v3 previews, gate G1) blocks publishing until removed,
    # or until Flavio approves the preview of this exact name (tools/approve_publish.py: manual verdict approved_by Flavio)
    mv = load_json_safe(os.path.join(ROOT, "reviews", "manual_verdicts.json")).get(name, {})
    approved = name in APPROVED_EXTRA or (mv.get("approved_by") == "Flavio" and str(mv.get("verdict", "")).upper() == "GREEN")
    for ep in glob.glob(os.path.join(ROOT, "episodes", "*", "episode.json")) + glob.glob(os.path.join(ROOT, "episodes", "*", "*", "episode.json")):
        cfg = load_json_safe(ep)
        if cfg.get("publish_hold") and not approved and str(name).startswith(str(cfg.get("name", "\0"))):
            why.append("publish hold: " + str(cfg["publish_hold"])[:80])
            break
    sr = load_json_safe(os.path.join(ROOT, "reviews", f"second_{name}.json"))
    if sr.get("gate") == "BLOCK":
        why.append("second review BLOCK")
    return why


def load_json_safe(p):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return {}


def publishable_names():
    """GREEN (Gemini or manual) AND pronunciation gate PASS AND no second-review BLOCK."""
    out = set()
    for n in green_names():
        why = gate_blocks(n)
        if why:
            print(f"- {n}: GREEN but held back ({'; '.join(why)})", file=sys.stderr)
        else:
            out.add(n)
    return out


def _ver(name):
    m = re.match(r"^(.*)_v([\d.]+)$", name)
    return (m.group(1), tuple(int(x) for x in m.group(2).split(".") if x.isdigit())) if m else (name, ())


def newest_of(name, names):
    """True if no other name of the same episode in `names` has a higher version."""
    b, v = _ver(name)
    return all(_ver(o)[1] <= v for o in names if _ver(o)[0] == b)


def mark_superseded(state, name):
    """Older uploaded versions of the same episode are superseded: the website and the YouTube feed use the newest."""
    b, v = _ver(name)
    for old in list(state.get("uploaded", {})):
        ob, ov = _ver(old)
        if ob == b and ov < v:
            state.setdefault("superseded", {})[old] = name


def latest_reviews():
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


def source_run(mp4, vdir):
    first = os.path.relpath(mp4, vdir).split(os.sep)[0]
    return first if first.isdigit() else ""


def already_done(state, name, run):
    rec = state.get("uploaded", {}).get(name)
    if not rec or os.environ.get("FORCE_PUBLISH") == "1":
        return False
    ok = str(rec.get("mp4_status")) in ("200", "201")
    return ok and (not run or not rec.get("source_run") or rec.get("source_run") == run)


def plan():
    """Print the render run ids that still hold GREEN episodes not yet in website storage."""
    state = json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}
    revs, ids, need_fallback = latest_reviews(), [], False
    for n in sorted(publishable_names()):
        runs = str(revs.get(n, {}).get("render_run_id", "")).split()
        if not runs:
            need_fallback = need_fallback or n not in state.get("uploaded", {})
            continue
        if any(already_done(state, n, r) for r in runs):
            continue
        ids += [r for r in runs if r not in ids]
    if need_fallback:
        tp = os.path.join(ROOT, ".github", "triggers", "render_runs.txt")
        if os.path.exists(tp):
            for line in open(tp):
                t = line.strip().split(" ")[0]
                if t.isdigit() and t not in ids:
                    ids.append(t)
    print(" ".join(ids))


def blob_url(sas, path):
    u = urllib.parse.urlsplit(sas.strip())
    base = u.path.rstrip("/")
    if base == "":
        base = "/videos"  # account-level SAS: use the videos container
    return urllib.parse.urlunsplit((u.scheme, u.netloc, f"{base}/{path}", u.query, ""))


def put(sas, path, data, ctype):
    r = requests.put(blob_url(sas, path), data=data, timeout=1800, headers={
        "x-ms-blob-type": "BlockBlob", "x-ms-version": VER, "x-ms-blob-content-type": ctype,
        "x-ms-blob-cache-control": "public, max-age=86400"})
    return r.status_code, r.text[:300]


ACCOUNT = os.environ.get("AZURE_STORAGE_ACCOUNT", "scaitechsvideos")
CONTAINER = os.environ.get("AZURE_CONTAINER", "videos")


def az_put(path, src, ctype, tries=3):
    """Keyless upload with retries (transient network or throttling errors)."""
    import time
    for i in range(tries):
        code, err = _az_put(path, src, ctype)
        if code in (201, 403):
            return code, err
        time.sleep(20 * (i + 1))
    return code, err


def _az_put(path, src, ctype):
    """Keyless upload with the Azure CLI (Entra ID token from azure/login). src is a file path."""
    r = subprocess.run(["az", "storage", "blob", "upload", "--auth-mode", "login", "--account-name", ACCOUNT,
                        "--container-name", CONTAINER, "--name", path, "--file", src, "--overwrite", "true",
                        "--content-type", ctype, "--content-cache-control", "public, max-age=86400",
                        "--only-show-errors", "--output", "none"], capture_output=True, text=True)
    return (201 if r.returncode == 0 else 403 if "AuthorizationPermissionMismatch" in r.stderr else 500), r.stderr[-300:]


def az_delete(path):
    subprocess.run(["az", "storage", "blob", "delete", "--auth-mode", "login", "--account-name", ACCOUNT,
                    "--container-name", CONTAINER, "--name", path, "--only-show-errors"], capture_output=True)


def series_path(name):
    """Blob folder per series: mas92/, bsad/, evo/, sup/, otherwise int/ (Integration series)."""
    u = name.upper()
    for pre, folder in (("MAS92", "mas92"), ("BSAD_", "bsad"), ("EVO_", "evo"), ("SUP_", "sup")):
        if u.startswith(pre):
            return folder
    return "int"


def main_login(vdir):
    state = json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}
    state.setdefault("uploaded", {})
    state["checked_at"], state["auth"] = now(), "keyless (GitHub OIDC -> Entra ID)"
    summary = []
    with tempfile.TemporaryDirectory() as td:
        t = os.path.join(td, "t.txt")
        open(t, "w").write("scaitechs keyless write test\n")
        code, body = az_put("_oidc_test.txt", t, "text/plain")
    if code != 201:
        print(f"::warning::keyless upload test failed ({code}): {body}")
        return False
    az_delete("_oidc_test.txt")
    state["sas_write"] = "ok (keyless)"
    green = publishable_names()
    print("GREEN:", " ".join(sorted(green)) or "none")
    base = f"https://{ACCOUNT}.blob.core.windows.net/{CONTAINER}"
    for mp4 in sorted(glob.glob(os.path.join(vdir, "**", "*.mp4"), recursive=True)):
        name = os.path.splitext(os.path.basename(mp4))[0]
        if name not in green:
            continue
        run = source_run(mp4, vdir)
        if already_done(state, name, run):
            print(f"- {name}: already in website storage, skipped")
            continue
        series = series_path(name)
        rec = {"series": series, "mp4": f"{series}/{name}.mp4", "at": now(), "source_run": run}
        rec["mp4_status"], _ = az_put(rec["mp4"], mp4, "video/mp4")
        srt = os.path.splitext(mp4)[0] + ".srt"
        vtt_keep = None
        if os.path.exists(srt):
            vtt_keep = os.path.join(tempfile.mkdtemp(), name + ".vtt")
            subprocess.run([sys.executable, os.path.join(ROOT, "tools", "srt2vtt.py"), srt, vtt_keep], check=True)
            rec["vtt"] = f"{series}/{name}.vtt"
            rec["vtt_status"], _ = az_put(rec["vtt"], vtt_keep, "text/vtt")
        rec["url"] = f"{base}/{rec['mp4']}"
        if newest_of(name, green | set(state["uploaded"])):
            # stable, version-free address of the newest version (the website can link this and never go stale)
            ep = _ver(name)[0]
            rec["latest_mp4"] = f"{series}/{ep}.mp4"
            rec["latest_status"], _ = az_put(rec["latest_mp4"], mp4, "video/mp4")
            if vtt_keep:
                az_put(f"{series}/{ep}.vtt", vtt_keep, "text/vtt")
        state["uploaded"][name] = rec
        mark_superseded(state, name)
        summary.append(f"- {name}: mp4 {rec['mp4_status']}, vtt {rec.get('vtt_status', 'n/a')}")
        print(summary[-1])
    json.dump(state, open(STATE, "w", encoding="utf-8"), indent=1)
    text = "## Publish to website storage (keyless)\n\n" + ("\n".join(summary) or "No GREEN episode in these renders.") + "\n"
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8").write(text)
    return True


def main():
    if sys.argv[1:2] == ["--plan"]:
        return plan()
    if os.environ.get("AZ_LOGIN") == "success" and main_login(sys.argv[1]):
        return
    print("Using the SAS URL fallback")
    vdir = sys.argv[1]
    sas = os.environ.get("AZURE_VIDEOS_SAS_URL", "").strip()
    state = json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}
    state.setdefault("uploaded", {})
    summary = []
    if not sas:
        state["sas_write"] = "secret AZURE_VIDEOS_SAS_URL not set"
        state["checked_at"] = now()
        json.dump(state, open(STATE, "w", encoding="utf-8"), indent=1)
        print("::warning::AZURE_VIDEOS_SAS_URL is not set; nothing uploaded")
        return
    code, body = put(sas, "_sas_test.txt", b"scaitechs sas write test\n", "text/plain")
    state["checked_at"] = now()
    if code in (401, 403):
        state["sas_write"] = f"SAS lacks write (HTTP {code})"
        json.dump(state, open(STATE, "w", encoding="utf-8"), indent=1)
        print(f"::warning::SAS lacks write (HTTP {code}): {body}")
        return
    if code not in (200, 201):
        state["sas_write"] = f"test PUT failed (HTTP {code})"
        json.dump(state, open(STATE, "w", encoding="utf-8"), indent=1)
        sys.exit(f"Test PUT failed: HTTP {code} {body}")
    state["sas_write"] = "ok"
    green = publishable_names()
    print("GREEN:", " ".join(sorted(green)) or "none")
    for mp4 in sorted(glob.glob(os.path.join(vdir, "**", "*.mp4"), recursive=True)):
        name = os.path.splitext(os.path.basename(mp4))[0]
        if name not in green:
            continue
        series = series_path(name)
        rec = {"series": series, "mp4": f"{series}/{name}.mp4", "at": now()}
        with open(mp4, "rb") as f:
            c, b = put(sas, rec["mp4"], f, "video/mp4")
        rec["mp4_status"] = c
        srt = os.path.splitext(mp4)[0] + ".srt"
        if os.path.exists(srt):
            with tempfile.TemporaryDirectory() as td:
                vtt = os.path.join(td, name + ".vtt")
                subprocess.run([sys.executable, os.path.join(ROOT, "tools", "srt2vtt.py"), srt, vtt], check=True)
                c2, _ = put(sas, f"{series}/{name}.vtt", open(vtt, "rb").read(), "text/vtt")
            rec["vtt"], rec["vtt_status"] = f"{series}/{name}.vtt", c2
        rec["url"] = blob_url(sas, rec["mp4"]).split("?")[0]
        state["uploaded"][name] = rec
        mark_superseded(state, name)
        summary.append(f"- {name}: mp4 HTTP {rec['mp4_status']}, vtt HTTP {rec.get('vtt_status', 'n/a')}")
        print(summary[-1])
    json.dump(state, open(STATE, "w", encoding="utf-8"), indent=1)
    text = "## Publish to website storage\n\n" + ("\n".join(summary) or "No GREEN episode in these renders.") + "\n"
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8").write(text)


if __name__ == "__main__":
    main()
