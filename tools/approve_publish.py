#!/usr/bin/env python3
"""Flavio's approval -> website, one item at a time (v1.1, 22 Dec 2026; v1.0 21 Dec 2026).

v1.1 (22 Dec 2026), the v4 remake:
  * a line may pin the preview Flavio watched and may override a failed render gate:
        <item> [@<run id>] [force-gate]          e.g.  nt_19 @20412345678
    With a pin, ONLY that run's preview is published (a newer render he has not seen never is). A later line for the same
    item with a new pin re-publishes it (lines are never removed; the newest pin wins).
  * v4 renders: the artifact azure-preview-v4-<item> (mp4 + srt + gate.json) of "Render v4 previews (nothing published)"
    is looked up first, by artifact name across all runs (any workflow file or branch), newest first or the pinned run.
    Its gate.json must pass ({"pass": true} / gate|verdict|status PASS|GREEN|OK); a failed or missing gate holds the item
    unless the line says force-gate. The version name is the MP4's own (gate.json "name" if given), and its episode code
    must match episodes/<item>/episode.json. For v4 the render gate replaces the old pronunciation gate (the repo audio
    is the old narration). No v4 artifact -> the v1.0 path below (azure_narrate_all.yml previews), unchanged.
  * records carry "content": "v4", the MP4 byte size and the SRT copy for the YouTube step (tools/youtube_go_public.py).
v1.2 (22 Dec 2026, Flavio 02:43 CET): YouTube does not wait for LinkedIn. approve_publish.yml switches the same Unlisted
preview public right after the website by default (opt-out: variable YT_PUBLIC_ON_APPROVAL = false); LinkedIn is only
queued (status/linkedin_queue.json, tools/linkedin_queue_v4.py) for a later poster. Nothing here posts to LinkedIn.

Flavio reviews each preview of the Azure narration run (.github/workflows/azure_narrate_all.yml) and replies OK.
The orchestrator then appends ONE line to .github/triggers/approved.txt: the item exactly as in
.github/triggers/azure_narrate_all.txt (an episode folder such as mas92_ep05, or nt_19/short, nt_19/reel).
.github/workflows/approve_publish.yml runs this script for every listed item not yet published:

  1. reviews/manual_verdicts.json: the item's exact name+version -> GREEN, note "approved by Flavio <date>"
  2. the newest azure-preview-<item>-<run>-<attempt> artifact of azure_narrate_all.yml is downloaded (GITHUB_TOKEN)
     and must hold the file of the CURRENT version (<name>.mp4 / <name>_916.mp4 + <name>.srt), or nothing happens
  3. the house gates still apply (tools/publish_web.py gate_blocks): Building Safety is blocked; second review BLOCK
     holds; the pronunciation gate (status/listen_check.json PASS with whisper, run by the workflow just before this
     script) holds long videos; a G1 "publish_hold" is lifted by Flavio's approval (that is what it waits for).
     Shorts and reels need no pronunciation gate (same rule as tools/publish_reels.py: Flavio's approval is the gate)
  4. upload, keyless (azure/login OIDC, same Entra ID app and helpers as tools/publish_web.py):
       long video -> <series>/<name>.mp4 + .vtt and the version-free alias <series>/<base>.mp4 (+ .vtt);
                     record in uploads/web_uploaded.json; status/pipeline.json gets the item (website_storage set,
                     older versions "superseded"), which is what the website's hourly build reads
       short      -> reels/<series>/<name>_916.mp4 + .vtt and alias reels/latest/<base>.mp4;
                     record in uploads/reels_uploaded.json (the website shows it as the card's 3-minute summary)
       reel (40-60 s) -> approval recorded only: the website has no slot for reels (LinkedIn / YouTube use them)
  5. status/approvals.json: one record per item (state published / held / waiting / blocked, reason, artifact, urls)

Idempotent: an item already published with the same name+version is skipped. Nothing that is not listed in
approved.txt is touched. Records are written in two phases so a push race never loses them:
  approve_publish.py --pending                     items still to do (one per line)
  approve_publish.py --run OUT.json ITEM...        fetch, gate, upload; writes the record changes to OUT.json only
  approve_publish.py --apply OUT.json              merges OUT.json into the repository files (repeatable after a rebase)
"""
import datetime, glob, io, json, os, re, sys, tempfile, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import publish_web as P  # noqa: E402

TRIGGER = os.path.join(ROOT, ".github", "triggers", "approved.txt")
APPROVALS = os.path.join(ROOT, "status", "approvals.json")
MANUAL = os.path.join(ROOT, "reviews", "manual_verdicts.json")
WEB = os.path.join(ROOT, "uploads", "web_uploaded.json")
REELS = os.path.join(ROOT, "uploads", "reels_uploaded.json")
PIPE = os.path.join(ROOT, "status", "pipeline.json")
LISTEN = os.path.join(ROOT, "status", "listen_check.json")
WORKFLOW = os.environ.get("PREVIEW_WORKFLOW", "azure_narrate_all.yml")
V4_PREFIX = "azure-preview-v4-"  # artifacts of "Render v4 previews (nothing published)": mp4 + srt + gate.json
PINS = {}    # item -> run id of the preview Flavio watched ("nt_19 @20412345678")
FORCE = set()  # items whose line says force-gate (publish although the v4 render gate failed)
MEDIA = os.environ.get("APPROVED_MEDIA", "/tmp/approved_media")  # SRT of each published item, for the YouTube step
# Building Safety (8 Ada videos) is not approved for publishing (Flavio, 21 Dec 2026): never published from here.
BLOCKED = {"BSAD_": "Building Safety series not approved for publishing (Flavio, 21 Dec 2026)"}
BASE_URL = f"https://{P.ACCOUNT}.blob.core.windows.net/{P.CONTAINER}"


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load(p, d):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return d


def save(p, d):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(d, open(p, "w", encoding="utf-8"), indent=1, ensure_ascii=False)  # same layout as the other writers


def parse_line(line):
    """'<item> [@<run id>] [force-gate]' -> (item, pin or None, force). '#' starts a comment."""
    words = line.split("#", 1)[0].split()
    if not words:
        return None, None, False
    item, pin, force = words[0].strip("/"), None, False
    for w in words[1:]:
        if re.fullmatch(r"@\d+", w):
            pin = int(w[1:])
        elif w.lower() == "force-gate":
            force = True
        else:
            print(f"::warning::approved.txt: '{w[:40]}' after {item[:40]} is not '@<run id>' or 'force-gate'; ignored", file=sys.stderr)
    return item, pin, force


def listed():
    """Items in approved.txt, in order, once each. The newest line of an item sets its pin and force-gate."""
    out = []
    PINS.clear(); FORCE.clear()
    if os.path.exists(TRIGGER):
        for line in open(TRIGGER, encoding="utf-8"):
            it, pin, force = parse_line(line)
            if not it:
                continue
            if it not in out:
                out.append(it)
            PINS.pop(it, None); FORCE.discard(it)
            if pin:
                PINS[it] = pin
            if force:
                FORCE.add(it)
    return out


def kind(item):
    return item.split("/", 1)[1] if "/" in item else "long"


def item_name(item):
    """Exact name+version of the item as rendered (reel.json name for shorts/reels, episode.json name otherwise)."""
    d = os.path.join(ROOT, "episodes", item)
    if not re.fullmatch(r"[a-z0-9_]+(/(short|reel))?", item) or not os.path.exists(os.path.join(d, "episode.json")):
        return None
    if kind(item) != "long" and os.path.exists(os.path.join(d, "reel.json")):
        return json.load(open(os.path.join(d, "reel.json"), encoding="utf-8"))["name"]
    return json.load(open(os.path.join(d, "episode.json"), encoding="utf-8"))["name"]


def pending():
    done = load(APPROVALS, {}).get("items", {})
    out = []
    for it in listed():
        if not re.fullmatch(r"[a-z0-9_]+(/(short|reel))?", it):
            print(f"::warning::approved.txt: '{it[:60]}' is not an item name (folder, folder/short or folder/reel); ignored", file=sys.stderr)
            continue
        n = item_name(it)
        rec = done.get(it, {})
        pin = PINS.get(it)
        same_pin = pin is None or str(rec.get("artifact", {}).get("run_id", "")) == str(pin)
        if rec.get("state") in ("published", "approved") and same_pin and (rec.get("name") == n or rec.get("content") == "v4"):
            continue
        if rec.get("state") == "blocked" and (rec.get("name") == n or rec.get("content") == "v4") and same_pin:
            continue  # blocked by a house rule (or unknown): delete its record in status/approvals.json to try again
        if (rec.get("state") == "held" and str(rec.get("reason", "")).startswith("render gate") and same_pin
                and pin is not None and it not in FORCE):
            continue  # the pinned v4 render failed its gate: only a new pin or 'force-gate' changes that
        out.append(it)
    return out


def pending_long():
    """Long items still to do whose preview is NOT a v4 render: only these need the old pronunciation gate on the repo
    narration (a v4 render carries its own gate.json). Without a token every long item is listed (v1.0 behaviour)."""
    out = []
    for it in pending():
        if "/" in it:
            continue
        try:
            if os.environ.get("GITHUB_TOKEN") and find_v4_artifact(it):
                continue
        except Exception:
            pass
        out.append(it)
    return out


# ---------------------------------------------------------------- GitHub artifacts (GITHUB_TOKEN, actions: read)
def _gh(path, **kw):
    import requests
    r = requests.get(f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}/{path}", timeout=60,
                     headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
                              "Accept": "application/vnd.github+json"}, **kw)
    r.raise_for_status()
    return r


def audio_since(item):
    """Time of the newest commit that changed the item's narration audio ('' if unknown). A preview made before it
    was rendered from older audio (e.g. a voice Flavio did not choose) and is never published."""
    try:
        c = _gh("commits", params={"path": f"episodes/{item}/audio", "per_page": 1}).json()
        return c[0]["commit"]["committer"]["date"] if c else ""
    except Exception:
        return ""


def find_v4_artifact(item):
    """Newest non-expired azure-preview-v4-<item> artifact (any run, any branch), or the one of the pinned run, or None."""
    name = V4_PREFIX + item.replace("/", "-")
    arts = _gh("actions/artifacts", params={"name": name, "per_page": 100}).json().get("artifacts", [])
    arts = [a for a in arts if a.get("name") == name and not a.get("expired")]
    if item in PINS:
        arts = [a for a in arts if str(a.get("workflow_run", {}).get("id")) == str(PINS[item])]
    if not arts:
        return None
    a = max(arts, key=lambda a: a.get("created_at", ""))
    run_id = a.get("workflow_run", {}).get("id")
    return {"id": a["id"], "name": a["name"], "run_id": run_id, "created_at": a.get("created_at", ""),
            "branch": a.get("workflow_run", {}).get("head_branch", ""),
            "run_url": f"https://github.com/{os.environ.get('GITHUB_REPOSITORY', '')}/actions/runs/{run_id}"}


def gate_result(d):
    """(passed, summary) from the v4 artifact's gate.json; a missing or unreadable file counts as failed."""
    g = glob.glob(os.path.join(d, "**", "gate.json"), recursive=True)
    if not g:
        return False, "no gate.json in the artifact", {}
    try:
        j = json.load(open(g[0], encoding="utf-8"))
    except Exception as e:
        return False, f"gate.json unreadable ({e})", {}
    ok = j.get("pass", j.get("ok"))
    if ok is None:
        ok = str(j.get("gate") or j.get("verdict") or j.get("status") or "").upper() in ("PASS", "GREEN", "OK")
    fails = [k for k, v in (j.get("checks") or {}).items() if isinstance(v, dict) and v.get("ok") is False or v is False]
    summary = "passed" if ok else ("failed" + (": " + ", ".join(fails[:6]) if fails else ""))
    return bool(ok), summary, j


def find_artifact(item):
    """Newest non-expired azure-preview-<id>-<run_number>-<attempt> artifact of the preview workflow made after the
    item's current narration audio was committed, or None. A pin restricts it to that run."""
    pat = re.compile(r"^azure-preview-%s-(\d+)-(\d+)$" % re.escape(item.replace("/", "-")))
    since = audio_since(item)
    runs = _gh(f"actions/workflows/{WORKFLOW}/runs", params={"per_page": 20}).json().get("workflow_runs", [])
    if item in PINS:  # only the run Flavio reviewed; a newer render he has not seen is never published
        runs = [r for r in runs if r["id"] == PINS[item]] or [_gh(f"actions/runs/{PINS[item]}").json()]
    for run in runs:  # newest first
        arts = _gh(f"actions/runs/{run['id']}/artifacts", params={"per_page": 100}).json().get("artifacts", [])
        hits = [a for a in arts if pat.match(a["name"]) and not a.get("expired") and a.get("created_at", "") >= since]
        if hits:
            a = max(hits, key=lambda a: int(pat.match(a["name"]).group(2)))
            return {"id": a["id"], "name": a["name"], "run_id": run["id"], "run_url": run.get("html_url", ""),
                    "created_at": a.get("created_at", "")}
    return None


def download(art, dest):
    r = _gh(f"actions/artifacts/{art['id']}/zip")
    zipfile.ZipFile(io.BytesIO(r.content)).extractall(dest)


# ---------------------------------------------------------------- gates
def gate_reasons(item, name, approved_names):
    why = [msg for pre, msg in BLOCKED.items() if name.upper().startswith(pre) or item.upper().startswith(pre)]
    P.APPROVED_EXTRA = set(approved_names)  # publish_hold (G1) is lifted by Flavio's approval of this exact name
    for r in P.gate_blocks(name):
        if kind(item) != "long" and r.startswith("pronunciation gate"):
            continue  # shorts/reels: Flavio's approval is the gate (tools/publish_reels.py rule)
        why.append(r)
    return why


# ---------------------------------------------------------------- one item
def run_item(item, work, changes):
    name = item_name(item)
    rec = {"item": item, "name": name, "at": now(), "approved_by": "Flavio"}
    if not name:
        rec.update(state="blocked", reason="unknown item (not an episode folder, short or reel)")
        return rec
    if item in PINS:
        rec["pin"] = PINS[item]
    if kind(item) == "long":
        art = find_v4_artifact(item)
        if art:
            return run_v4(item, name, art, work, changes, rec)
    changes["verdicts"][name] = {"verdict": "GREEN", "approved_by": "Flavio", "approved_at": rec["at"], "item": item,
                                 "note": f"approved by Flavio {rec['at'][:10]} (preview review)"}
    blocked = [msg for pre, msg in BLOCKED.items() if name.upper().startswith(pre)]
    if blocked:
        changes["verdicts"].pop(name)
        rec.update(state="blocked", reason="; ".join(blocked))
        return rec
    if kind(item) == "reel":
        rec.update(state="approved", reason="approval recorded; 40-60 s reels have no website slot (LinkedIn/YouTube)")
        return rec
    why = gate_reasons(item, name, set(changes["verdicts"]))
    if why:
        rec.update(state="held", reason="; ".join(why))
        return rec
    art = find_artifact(item)
    if not art:
        rec.update(state="waiting", reason=(f"run {PINS[item]} has no preview of this item (neither {V4_PREFIX}{item.replace('/', '-')} "
                                            f"nor a {WORKFLOW} preview); check the @run id") if item in PINS else
                   f"no v4 render ({V4_PREFIX}{item.replace('/', '-')}) and no preview of {WORKFLOW} rendered from the current narration yet")
        return rec
    rec["artifact"] = art
    d = os.path.join(work, str(art["run_id"]), item.replace("/", "-"))
    download(art, d)
    mp4 = os.path.join(d, f"{name}.mp4" if kind(item) == "long" else f"{name}_916.mp4")
    srt = os.path.join(d, f"{name}.srt")
    if not os.path.exists(mp4):
        found = ", ".join(sorted(os.path.basename(f) for f in glob.glob(os.path.join(d, "*.mp4")))) or "none"
        rec.update(state="waiting", reason=f"newest preview ({art['name']}) has no {os.path.basename(mp4)} (found: {found})")
        return rec
    return upload(item, name, mp4, srt, art, changes, rec)


def run_v4(item, name0, art, work, changes, rec):
    """v4 render: download, check gate.json, take the MP4's own version name, then the same upload as v1.0."""
    rec.update(content="v4", artifact=art)
    d = os.path.join(work, "v4-" + str(art["run_id"]), item.replace("/", "-"))
    download(art, d)
    ok, summary, gj = gate_result(d)
    rec["gate"] = summary
    mp4s = sorted(f for f in glob.glob(os.path.join(d, "**", "*.mp4"), recursive=True) if not f.endswith("_916.mp4"))
    want = str(gj.get("name") or "")
    pick = [f for f in mp4s if os.path.splitext(os.path.basename(f))[0] == want] if want else mp4s
    if len(pick) != 1:
        rec.update(state="waiting", reason=f"v4 preview {art['name']}: expected one MP4"
                   + (f" named {want}" if want else "") + f", found {len(mp4s)}")
        return rec
    mp4 = pick[0]
    name = os.path.splitext(os.path.basename(mp4))[0]
    rec["name"] = name
    if P._ver(name)[0] != P._ver(name0)[0] or not P._ver(name)[1]:
        rec.update(state="blocked", reason=f"v4 MP4 {name} is not a version of {P._ver(name0)[0]} (episodes/{item}/episode.json)")
        return rec
    blocked = [msg for pre, msg in BLOCKED.items() if name.upper().startswith(pre)]
    if blocked:
        rec.update(state="blocked", reason="; ".join(blocked))
        return rec
    if not ok and item not in FORCE:
        rec.update(state="held", reason=f"render gate {summary} (gate.json of run {art['run_id']}); "
                   f"add 'force-gate' to the line to publish anyway, or approve a newer render with its @run id")
        return rec
    if not ok:
        rec["force_gate"] = True
    changes["verdicts"][name] = {"verdict": "GREEN", "approved_by": "Flavio", "approved_at": rec["at"], "item": item,
                                 "content": "v4", "note": f"approved by Flavio {rec['at'][:10]} (v4 preview, run {art['run_id']}"
                                 + (", render gate overridden" if not ok else "") + ")"}
    P.APPROVED_EXTRA = set(changes["verdicts"])
    why = [r for r in P.gate_blocks(name) if not r.startswith("pronunciation gate")]  # v4: gate.json replaces it
    if why:
        changes["verdicts"].pop(name, None)
        rec.update(state="held", reason="; ".join(why))
        return rec
    srt = os.path.splitext(mp4)[0] + ".srt"
    if not os.path.exists(srt):
        s = glob.glob(os.path.join(d, "**", "*.srt"), recursive=True)
        srt = s[0] if len(s) == 1 else srt
    rec["title"] = str(gj.get("title") or "")
    return upload(item, name, mp4, srt, art, changes, rec)


def upload(item, name, mp4, srt, art, changes, rec):
    """Upload MP4 (+ VTT) to website storage and record it (same rules for v1.0 previews and v4 renders)."""
    import shutil
    rec["bytes"] = os.path.getsize(mp4)  # the YouTube step switches a preview public only if it is this exact file
    if os.path.exists(srt):
        os.makedirs(MEDIA, exist_ok=True)
        shutil.copy(srt, os.path.join(MEDIA, f"{name}.srt"))
    d = os.path.dirname(mp4)
    series = P.series_path(name)
    vtt = None
    if os.path.exists(srt):
        import subprocess
        vtt = os.path.join(d, name + ".vtt")
        subprocess.run([sys.executable, os.path.join(HERE, "srt2vtt.py"), srt, vtt], check=True)
    key = P._ver(name)[0] if kind(item) == "long" else name.split("_v")[0]
    if kind(item) == "long":
        path = f"{series}/{name}.mp4"
        up = {"series": series, "mp4": path, "at": now(), "source_run": str(art["run_id"]), "approved_by": "Flavio"}
        up["mp4_status"], _ = P.az_put(path, mp4, "video/mp4")
        if vtt:
            up["vtt"] = f"{series}/{name}.vtt"
            up["vtt_status"], _ = P.az_put(up["vtt"], vtt, "text/vtt")
        up["url"] = f"{BASE_URL}/{path}"
        if up["mp4_status"] == 201 and P.newest_of(name, set(load(WEB, {}).get("uploaded", {})) | {name}):
            up["latest_mp4"] = f"{series}/{key}.mp4"
            up["latest_status"], _ = P.az_put(up["latest_mp4"], mp4, "video/mp4")
            if vtt:
                P.az_put(f"{series}/{key}.vtt", vtt, "text/vtt")
        up["folder"] = item.split("/")[0]
        if rec.get("content"):
            up["content"] = rec["content"]
        if rec.get("title"):
            up["title"] = rec["title"]
        changes["web"][name] = up
        ok = up["mp4_status"] == 201 and (not vtt or up.get("vtt_status") == 201)
    else:
        rname = f"{name}_916"
        path = f"reels/{series}/{rname}.mp4"
        up = {"mp4": path, "at": now(), "source_run": str(art["run_id"]), "approved_by": "Flavio"}
        up["mp4_status"], _ = P.az_put(path, mp4, "video/mp4")
        if vtt and up["mp4_status"] == 201:
            up["vtt"] = path[:-4] + ".vtt"
            up["vtt_status"], _ = P.az_put(up["vtt"], vtt, "text/vtt")
        if up["mp4_status"] == 201:
            up["url"] = f"{BASE_URL}/{path}"
            if P.az_put(f"reels/latest/{key}.mp4", mp4, "video/mp4")[0] == 201:
                up["alias_url"] = f"{BASE_URL}/reels/latest/{key}.mp4"
            changes["reels"][rname] = up
        ok = up["mp4_status"] == 201 and (not vtt or up.get("vtt_status") == 201)
    rec["url"] = up.get("url", "")
    rec.update(state="published" if ok else "failed",
               reason="" if ok else f"upload mp4 {up['mp4_status']}, vtt {up.get('vtt_status', 'n/a')}")
    return rec


def do_run(out, items):
    allowed = set(listed())
    items = [i.strip("/") for i in items if i.strip("/") in allowed]  # never anything that is not listed
    changes = {"verdicts": {}, "web": {}, "reels": {}, "approvals": {}, "listen": {}}
    with tempfile.TemporaryDirectory() as work:
        for it in items:
            try:
                rec = run_item(it, work, changes)
            except Exception as e:  # one broken item never stops the others
                rec = {"item": it, "name": item_name(it), "at": now(), "state": "failed", "reason": str(e)[:300]}
            changes["approvals"][it] = rec
            print(f"- {it} ({rec.get('name')}): {rec['state']}" + (f" - {rec['reason']}" if rec.get("reason") else ""))
    listen = load(LISTEN, {})
    changes["listen"] = {r["name"]: listen[r["name"]] for r in changes["approvals"].values() if r.get("name") in listen}
    save(out, changes)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as s:
            s.write("## Approved by Flavio -> website\n\n" + "".join(
                f"- **{r['item']}** ({r.get('name')}): {r['state']}{' - ' + r['reason'] if r.get('reason') else ''}"
                f"{' - ' + r['url'] if r.get('url') else ''}\n" for r in changes["approvals"].values()))
    return changes


# ---------------------------------------------------------------- records (phase 2, repeatable)
def episode_title(name):
    for f in glob.glob(os.path.join(ROOT, "episodes", "*", "episode.json")):
        c = load(f, {})
        if c.get("name") == name:
            return c.get("title", ""), os.path.basename(os.path.dirname(f))
    return "", ""


def do_apply(src):
    ch = load(src, {})
    if ch.get("listen"):  # pronunciation results of this run (kept when a push race resets the checkout)
        lc = load(LISTEN, {})
        lc.update(ch["listen"])
        save(LISTEN, lc)
    if ch.get("verdicts"):
        mv = load(MANUAL, {})
        mv.update(ch["verdicts"])
        save(MANUAL, mv)
    if ch.get("web"):
        st = load(WEB, {})
        st.setdefault("uploaded", {})
        for n, r in ch["web"].items():
            if r.get("mp4_status") == 201:
                st["uploaded"][n] = r
                P.mark_superseded(st, n)
        save(WEB, st)
        pipe = load(PIPE, {})
        eps = pipe.setdefault("episodes", {})
        listen = load(LISTEN, {})
        for n, r in ch["web"].items():
            if r.get("mp4_status") != 201:
                continue
            t, folder = episode_title(n)
            if not t and r.get("folder"):  # v4: the MP4's version is not in episode.json yet; the folder's title is
                t = load(os.path.join(ROOT, "episodes", r["folder"], "episode.json"), {}).get("title", "")
            e = eps.get(n, {})
            e.update({"title": r.get("title") or t or e.get("title", ""), "folder": folder or r.get("folder") or e.get("folder", ""),
                      "review": "GREEN (manual)", "website_storage": r["url"], "youtube": e.get("youtube", ""),
                      "pronunciation": "render gate (v4 gate.json)" if r.get("content") == "v4" else listen.get(n, {}).get("gate", "not run"),
                      "next": "on the website (approved by Flavio); YouTube public in the same run; LinkedIn later (status/linkedin_queue.json)"})
            if r.get("content"):
                e["content"] = r["content"]
            eps[n] = e
            b, v = P._ver(n)
            for o, oe in eps.items():  # the website shows only the newest version of each episode
                ob, ov = P._ver(o)
                if ob == b and ov < v:
                    oe["next"] = "superseded by a newer version"
        pipe["episodes"] = dict(sorted(eps.items()))
        pipe["approved_patch_at"] = now()
        save(PIPE, pipe)
    if ch.get("reels"):
        st = load(REELS, {"uploaded": {}})
        st.setdefault("uploaded", {}).update(ch["reels"])
        save(REELS, st)
    if ch.get("approvals"):
        ap = load(APPROVALS, {})
        ap["_note"] = ("Flavio's approvals (.github/triggers/approved.txt) and what happened to each item "
                       "(tools/approve_publish.py). States: published, approved (reel: no website slot), held (house gate), "
                       "waiting (no preview yet), blocked, failed.")
        items = ap.setdefault("items", {})
        for it, r in ch["approvals"].items():
            if items.get(it, {}).get("state") == "published" and r["state"] != "published" and items[it].get("name") == r.get("name"):
                continue  # never downgrade a published record
            items[it] = r
        save(APPROVALS, ap)


def main():
    a = sys.argv[1:]
    if a[:1] == ["--pending"]:
        print("\n".join(pending()))
    elif a[:1] == ["--pending-long"]:
        print("\n".join(pending_long()))
    elif a[:1] == ["--run"] and len(a) >= 2:
        do_run(a[1], a[2:])
    elif a[:1] == ["--apply"] and len(a) == 2:
        do_apply(a[1])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
