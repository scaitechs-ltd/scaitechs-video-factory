#!/usr/bin/env python3
"""Flavio's approval -> website, one item at a time (v1.0, 21 Dec 2026).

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


def listed():
    """Items in approved.txt, in order, once each ('#' starts a comment)."""
    out = []
    if os.path.exists(TRIGGER):
        for line in open(TRIGGER, encoding="utf-8"):
            it = line.split("#", 1)[0].strip().strip("/")
            if it and it not in out:
                out.append(it)
    return out


def is_bulk(item):
    """The item's line ends with '# bulk': approved as part of a batch, not after its own preview was watched."""
    for line in open(TRIGGER, encoding="utf-8"):
        body, _, comment = line.partition("#")
        if body.strip().strip("/") == item:
            return comment.strip().lower().startswith("bulk")
    return False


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
        if n and rec.get("name") == n and rec.get("state") in ("published", "approved"):
            continue
        if rec.get("state") == "blocked" and rec.get("name") == n:
            continue  # blocked by a house rule (or unknown): delete its record in status/approvals.json to try again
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


def find_artifact(item):
    """Newest non-expired azure-preview-<id>-<run_number>-<attempt> artifact of the preview workflow made after the
    item's current narration audio was committed, or None."""
    pat = re.compile(r"^azure-preview-%s-(\d+)-(\d+)$" % re.escape(item.replace("/", "-")))
    since = audio_since(item)
    runs = _gh(f"actions/workflows/{WORKFLOW}/runs", params={"per_page": 20}).json().get("workflow_runs", [])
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
    changes["verdicts"][name] = {"verdict": "GREEN", "approved_by": "Flavio", "approved_at": rec["at"], "item": item,
                                 "note": f"approved by Flavio {rec['at'][:10]} "
                                         + ("(bulk approval)" if is_bulk(item) else "(preview review)")}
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
        rec.update(state="waiting", reason=f"no preview of {WORKFLOW} rendered from the current narration yet")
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
            e = eps.get(n, {})
            e.update({"title": t or e.get("title", ""), "folder": folder or e.get("folder", ""), "review": "GREEN (manual)",
                      "website_storage": r["url"], "youtube": e.get("youtube", ""),
                      "pronunciation": listen.get(n, {}).get("gate", "not run"),
                      "next": "on the website (approved by Flavio); YouTube and LinkedIn by hand"})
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
    elif a[:1] == ["--run"] and len(a) >= 2:
        do_run(a[1], a[2:])
    elif a[:1] == ["--apply"] and len(a) == 2:
        do_apply(a[1])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
