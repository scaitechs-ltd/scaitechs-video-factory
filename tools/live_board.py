#!/usr/bin/env python3
"""Every figure of the SCAITECHS command centre, worked out from evidence only (v2.0, 27 Dec 2026). Author: Flavio Negri.

Run by .github/workflows/live_status.yml after tools/live_status.py. Writes board.csv, published on the branch
"live-status" and loaded by the Video Master Plan sheet (tab "12 LIVE BOARD"). Read-only: it never narrates, renders,
approves or publishes. The older live.csv follows the 21 December previews; this file follows the versions in the look
approved on 22 December: version 4 recordings, long films (branch long-videos-v5), shorts and reels (branch
shorts-render), articles as they are on scaitechs.com, and the Italian, Spanish and French versions.

One table, first column = kind of row:
  META   Key=checked            Label=time (UTC)        Note=sources that could not be read, if any
  GAUGE  Key, Label, Group      Done, Total             State=ok|unknown   Note=how it is counted
  TOPIC  Key, Label=title       Group=presenter         A..I = 1/0 for the steps in STEPS
  JOB    Label=workflow         Done=running Total=queued  Note=start of its oldest open run  Link
  HOLD   Key=item  Label=film   Group=who put it on hold   State=film|clips (clips: only its short and reel)   Note=since when
  FAIL   Label=workflow         Note=when it failed     Link      (newest finished run of that job failed)
  EVENT  Label=item             Group=type              Note=time  Link     (published since 22 December)
  FILM   Key=job id  Label=film State=GREEN|HOLD      (newest result of the jobs that finish and review films)
  CLIP   Key=job id  Label=clip State=GREEN|HOLD      (short or reel put together, not yet published, and its review)
  PAGES  Key=language           Note=translated pages confirmed on the website (memory for the next run)
  PAGES  Key=ai_reels           Note=AI reels found on the live page of their article (memory for the next run)
  HIST   Label=time             A=films B=shorts C=reels D=articles E=scripts translated F=extra reels and shorts, all counted as finished or live

Topics have a long film, a short and a reel. The extra series (Migration Traps reels, Ada's strategy reels and shorts) have
no long film: they are counted together in one gauge and never in the totals of the topics.

Totals that are decisions, not evidence, are in status/board_targets.json.
usage: python3 tools/live_board.py OUT_DIR     env: GH_TOKEN, GITHUB_REPOSITORY
"""
import concurrent.futures, csv, datetime, io, json, os, random, re, subprocess, sys, time, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.environ.get("GITHUB_REPOSITORY", "scaitechs-ltd/scaitechs-video-factory")
RAW = f"https://raw.githubusercontent.com/{REPO}/live-status/board.csv"
SITE = "https://www.scaitechs.com"
SINCE = "2026-12-22"   # first day of the approved look
COLS = ["Kind", "Key", "Label", "Group", "Done", "Total", "State", "Note", "Link", *"ABCDEFGHI"]
STEPS = ["voice", "storyboard", "picture", "finished", "film_live", "short_ok", "short_live", "reel_ok", "reel_live"]
LANGS = {"es": "Spanish", "fr": "French", "it": "Italian"}
PROBLEMS = []
os.environ.setdefault("GIT_HTTP_LOW_SPEED_LIMIT", "1000")   # a download that stands still for a minute is given up and tried again at the next look
os.environ.setdefault("GIT_HTTP_LOW_SPEED_TIME", "60")
EXTRA = re.compile(r"(trap|ada)_(r|s)?(\d+)")   # keys of the extra series: trap_01, ada_r01 (reel), ada_s01 (short)


def sh(*a, check=False):
    r = subprocess.run(a, capture_output=True, text=True, cwd=ROOT)
    if check and r.returncode:
        raise SystemExit(f"{' '.join(a[:4])}: {r.stderr.strip()[:200]}")
    return r.stdout if r.returncode == 0 else None


def gh(path):
    for wait in (3, 8, 20, 0):
        out = sh("gh", "api", f"repos/{REPO}/{path}")
        if out is not None:
            return json.loads(out)
        time.sleep(wait)
    raise SystemExit(f"GitHub read failed: {path}")   # the last good file stays up and its age shows


def branch(name, needed=True):
    """Files of a branch, or None when it does not exist."""
    if sh("git", "ls-remote", "--exit-code", "--heads", "origin", name) is None:
        if needed:
            PROBLEMS.append(f"branch {name} not found")
        return None
    sh("git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", f"+refs/heads/{name}:refs/remotes/board/{name}", check=True)
    return set(sh("git", "ls-tree", "-r", "--name-only", f"board/{name}", check=True).split("\n"))


def show(name, path):
    return sh("git", "show", f"board/{name}:{path}") or ""


FILM_NAMES = {}   # topic -> name of its film without the version (longform/filmnames.json: nw_05 -> HOST_Ep01)


def codes(key):
    """Names a topic is published under: mas92_ep03 -> MAS92_Ep03; a2_int_ep02 -> Episode02 or INT_Ep02; nw_05 -> HOST_Ep01."""
    return own_codes(key) | ({FILM_NAMES[key]} if key in FILM_NAMES else set())


def own_codes(key):
    k = key[3:] if key.startswith("a2_") else key
    m = re.fullmatch(r"([a-z0-9]+?)_?(ep|video)?(\d+)", k)
    if k.startswith("nt"):
        return {"NT" + re.sub(r"\D", "", k)}
    if not m:   # ais_j05 -> AIS_J05: a name of another shape is published as it is, in capitals
        return {k.upper()}
    fam, kind, n = m.groups()
    fam = fam.rstrip("_").upper()
    out = {f"{fam}_{(kind or '').title()}{n}"}
    if fam == "INT":
        out.add(f"Video{n}" if kind == "video" else f"Episode{n}")
    return out


def extra_name(key):
    """Published name of an extra: trap_03 -> TRAP_R03_60s, ada_r01 -> ADA_R01_60s, ada_s01 -> ADA_R01 (the short goes under the name of its reel)."""
    fam, kind, n = EXTRA.fullmatch(key).groups()
    kind = (kind or "r").upper()
    return f"{fam.upper()}_R{n}" + ("_60s" if kind == "R" else "")


def show_many(name, paths):
    """path -> text of many files of a branch, read in one go."""
    paths, out, i = sorted(paths), {}, 0
    if not paths:
        return out
    ids = [l.split()[2] for l in (sh("git", "ls-tree", "-r", f"board/{name}", *sorted({x.rsplit("/", 1)[0] + "/" if "/" in x else x for x in paths})) or "").splitlines() if l.split("\t")[1] in set(paths)]
    subprocess.run(["git", "-c", "fetch.negotiationAlgorithm=noop", "fetch", "-q", "origin", "--no-tags", "--no-write-fetch-head", "--filter=blob:none", "--stdin"],
                   input="\n".join(ids).encode(), capture_output=True, cwd=ROOT)   # one download instead of one per file; what is missing is fetched below
    raw = subprocess.run(["git", "cat-file", "--batch"], input="".join(f"board/{name}:{x}\n" for x in paths).encode(),
                         capture_output=True, cwd=ROOT).stdout
    for x in paths:
        j = raw.find(b"\n", i)
        head = raw[i:j].split()
        if j < 0 or head[-1] == b"missing":
            raise SystemExit(f"{name}: {x} not readable")
        n = int(head[2])
        out[x] = raw[j + 1:j + 1 + n].decode("utf-8")
        i = j + 2 + n
    return out


def read_ahead(name, files, form):
    """Brings all files of one form in a single download. Reading them one by one asked GitHub up to 2,000 times
    whenever a branch had changed, which took minutes."""
    wanted = [p for p in files or () if re.fullmatch(form, p)]
    try:
        show_many(name, wanted)
    except SystemExit:
        pass   # each file is read on its own below


def new_version(name):
    m = re.search(r"_v(\d+)\.", name)
    return bool(m) and int(m.group(1)) >= 4


def artifacts():
    """Names of usable files kept by GitHub from the runs of the new versions."""
    names, page = set(), 1
    while page <= 40:
        arts = gh(f"actions/artifacts?per_page=100&page={page}")["artifacts"]
        names |= {a["name"] for a in arts if not a["expired"] and a["size_in_bytes"] > 10_000}
        if len(arts) < 100 or min(a["created_at"] for a in arts) < "2026-12-21":
            return names
        page += 1
    return names


def site_articles():
    """language -> number of articles, guides and tips on the live website in the new look (sitemap date)."""
    try:
        req = urllib.request.Request(SITE + "/sitemap.xml", headers={"User-Agent": "scaitechs-live-board"})
        x = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")
    except Exception as e:  # shown as unknown, never as zero
        PROBLEMS.append(f"website not readable ({type(e).__name__})")
        return None
    out = {"en": set(), "es": set(), "fr": set(), "it": set()}
    for loc, day in re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)", x):
        m = re.fullmatch(re.escape(SITE) + r"/(?:(it|es|fr)/)?((?:insights|guides|tips)-[^/]+)/?", loc.strip())
        if m and day[:10] >= SINCE:
            out[m.group(1) or "en"].add(m.group(2))
    # The site map leaves out translations that replaced an older page, so those pages are opened and checked. A page
    # confirmed earlier is remembered (PAGES rows) and checked again in turns, so the website gets few requests.
    before = {r["Key"]: set(r["Note"].split()) for r in previous() if r["Kind"] == "PAGES"}

    def new_look(job):
        lang, slug = job
        try:
            q = urllib.request.Request(f"{SITE}/{lang}/{slug}/", headers={"User-Agent": "scaitechs-live-board"})
            h = urllib.request.urlopen(q, timeout=20).read().decode("utf-8", "replace")
            return "/a3.css" in h and not re.search(r'name="robots"[^>]*noindex', h)
        except urllib.error.HTTPError:
            return False
        except Exception:
            return None   # not reachable just now: keep what was known
    jobs = []
    for lang in LANGS:
        known = (before.get(lang, set()) & out["en"]) - out[lang]
        again = set(random.sample(sorted(known), min(10, len(known))))
        jobs += [(lang, x) for x in sorted((out["en"] - out[lang] - known) | again)]
        out[lang] |= known
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        for (lang, x), good in zip(jobs, pool.map(new_look, jobs)):
            if good is not None:
                (out[lang].add if good else out[lang].discard)(x)
    return out


_scan = {"at": 0, "seen": None}   # the live job keeps this module loaded: the article pages are opened at most every ten minutes


def reels_on_site(stored, pages):
    """AI reels of the storage that are really shown on a live article page, read from the pages themselves. A reel found
    once is remembered (PAGES row ai_reels). None when nothing is known and the pages cannot be read."""
    if _scan["seen"] is None:
        _scan["seen"] = {x for r in previous() if r["Kind"] == "PAGES" and r["Key"] == "ai_reels" for x in r["Note"].split()}
    missing = stored - _scan["seen"]
    if missing and pages and time.time() - _scan["at"] > 600:
        def names(slug):
            try:
                q = urllib.request.Request(f"{SITE}/{slug}", headers={"User-Agent": "scaitechs-live-board"})
                return set(re.findall(r"/([A-Z]{3,}_[A-Z]\d+(?:_\d+)?_60s)_v", urllib.request.urlopen(q, timeout=20).read().decode("utf-8", "replace")))
            except Exception:
                return None   # not reachable just now: tried again next time
        with concurrent.futures.ThreadPoolExecutor(8) as pool:
            got = list(pool.map(names, sorted(pages)))
        if all(g is None for g in got):
            PROBLEMS.append("pages of the AI articles not readable")
        else:
            _scan["at"] = time.time()
            _scan["seen"] |= {x for g in got if g for x in g} & stored
    return _scan["seen"] & stored if _scan["at"] or _scan["seen"] or not stored else None


_prev = None


def previous():
    """Rows of the last published board (empty the first time)."""
    global _prev
    if _prev is None:
        try:
            _prev = list(csv.DictReader(io.StringIO(urllib.request.urlopen(f"{RAW}?t={int(time.time())}", timeout=20).read().decode())))
        except Exception:
            _prev = []
    return _prev


def runs():
    active, last = {}, {}
    seen = []
    for st in ("in_progress", "queued", "waiting", "pending"):
        seen += gh(f"actions/runs?status={st}&per_page=100")["workflow_runs"]
    for r in {r["id"]: r for r in seen}.values():
        a = active.setdefault(r["name"], [0, 0, r["html_url"], r["created_at"]])
        if r["created_at"] < a[3]:
            a[2], a[3] = r["html_url"], r["created_at"]
        a[0 if r["status"] == "in_progress" else 1] += 1
    for page in (1, 2, 3):
        for r in gh(f"actions/runs?status=completed&per_page=100&page={page}")["workflow_runs"]:  # newest first
            if r["conclusion"] in ("success", "failure", "timed_out", "startup_failure"):
                last.setdefault((r["name"], r["head_branch"]), r)
    day = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=24)).strftime("%Y-%m-%dT%H:%M:%SZ")
    return active, [r for r in last.values() if r["conclusion"] != "success" and r["updated_at"] >= day]


def job_log(job):
    """Text of a job's log. curl follows GitHub's redirect to its storage without sending the token there."""
    tok = os.environ.get("GH_TOKEN") or (sh("gh", "auth", "token") or "").strip()
    r = subprocess.run(["curl", "-sSL", "--fail", "-m", "60", "-H", "@-", f"https://api.github.com/repos/{REPO}/actions/jobs/{job}/logs"],
                       input=f"Authorization: Bearer {tok}\n".encode(), capture_output=True)
    if r.returncode:
        PROBLEMS.append(f"review log {job} not readable: {r.stderr.decode('utf-8', 'replace').strip()[:80]}")
        return ""
    # Results stand at the start of a line. Since 25 December 2026 some logs hold whole pictures as text, lines of half a
    # million characters without a space: the search for a result in them never ended and the figures stood still from 10:47 UTC.
    return "\n".join(line[:1000] for line in r.stdout.decode("utf-8", "replace").split("\n"))


_jobs = {}   # finished run -> (time of its last change, its jobs): the live job keeps this module loaded and asks once


def jobs_of(workflow, wanted):
    """Finished jobs of all runs of a workflow whose name has the wanted form, as (job id, match)."""
    for r in gh(f"actions/workflows/{workflow}/runs?per_page=100")["workflow_runs"]:
        have = _jobs.get(r["id"])
        if not have or have[0] != r["updated_at"]:
            got, page = [], 1
            while True:
                jobs = gh(f"actions/runs/{r['id']}/jobs?per_page=100&page={page}")["jobs"]
                got += [(j["id"], j["name"]) for j in jobs if j["conclusion"] in ("success", "failure")]
                if len(jobs) < 100:
                    break
                page += 1
            have = (r["updated_at"], got)
            if r["status"] == "completed":
                _jobs[r["id"]] = have
        for job, name in have[1]:
            m = re.match(wanted, name)
            if m:
                yield job, m


_size = {}   # finished website update -> (MB built, MB allowed), or None when it had nothing to build


def site_size():
    """Size of the website against its limit, from the result line of the newest finished website update that built it."""
    for r in gh("actions/workflows/website_deploy.yml/runs?status=success&per_page=20")["workflow_runs"]:   # newest first
        if r["id"] not in _size:
            text = "".join(job_log(str(j["id"])) for j in gh(f"actions/runs/{r['id']}/jobs?per_page=100")["jobs"])
            if not text:
                continue   # log not readable just now: tried again next time
            # "Package" is what is really sent, after PDFs and covers have moved to the storage; "Built" comes before that step.
            m = re.search(r"Package: (\d+) MB of (\d+)", text) or re.search(r"Built: (\d+) MB of (\d+)", text)
            _size[r["id"]] = tuple(map(int, m.groups())) if m else None
        if _size[r["id"]]:
            return _size[r["id"]]
    PROBLEMS.append("size of the website not readable")
    return None, ""


def film_verdicts(published=lambda key: False):
    """film name -> (job id, GREEN|HOLD): the newest result line of the jobs that finish and review the films. New films go
    through long_videos_v5_new.yml since 23 December; of those only the films not yet published are looked up."""
    known = {r["Key"]: (r["Label"], r["State"]) for r in previous() if r["Kind"] == "FILM"}
    found = [job for job, _ in jobs_of("long_videos_v5_finish.yml", r"finish")]
    found += [job for job, m in jobs_of("long_videos_v5_new.yml", r"film \((\w+),") if not published(m.group(1))]
    out = {}
    for job in found:
        k = str(job)
        if k not in known:
            m = re.search(r"(\S+_v\d[\d.]*) (GREEN|HOLD) \|", job_log(k))
            if not m:
                continue   # no result line: tried again next time
            known[k] = m.groups()
        name, verdict = known[k]
        if name and job > out.get(name, (0, ""))[0]:
            out[name] = (job, verdict)
    return out


def clip_verdicts(open_clips):
    """clip (nw_240_short) -> (job id, GREEN|HOLD): newest result of the jobs that make or review a clip, for clips with no
    review file on branch shorts-render. A clip named here has been put together, whatever its result."""
    known = {(r["Key"], r["Label"]): r["State"] for r in previous() if r["Kind"] == "CLIP"}
    out = {}
    for flow, form in (("shorts_make.yml", r"make \((.+)\)"), ("shorts_review_finished.yml", r"review \((.+)\)")):
        for job, m in jobs_of(flow, form):
            k = str(job)
            clips = set(re.findall(r"\w+_(?:short|reel)\b", m.group(1))) & open_clips   # one job can make both clips of a topic
            if any((k, c) not in known for c in clips):
                log = job_log(k)   # read once for all its clips
                for c in clips:
                    v = re.search(rf"\b{c} ([A-Z]+) \{{", log)
                    if v or re.search(rf"\b{c} PASS \|", log):
                        known[k, c] = "GREEN" if v and v.group(1) == "GREEN" else "HOLD"
            for c in clips:
                if (k, c) in known and job > out.get(c, (0, ""))[0]:
                    out[c] = (job, known[k, c])
    return out


def history(now, vals, times):
    """Trend points. times: column -> upload times (first new version of each topic), the evidence for the points of the past."""
    keep = [r for r in previous() if r["Kind"] == "HIST" and r["Label"][:16] < now[:16]][-96:]
    at = lambda r: datetime.datetime.fromisoformat(r["Label"].rstrip("Z"))
    if len(keep) > 1 and (at(keep[-1]) - at(keep[-2])).total_seconds() < 1500:
        keep.pop()   # the newest point is always the present; it stays once it is about half an hour after the point before it
    for r in keep:
        r.update({c: max(0 if c == "F" else int(r.get(c) or 0), sum(bool(t) and t <= r["Label"] for t in ts)) for c, ts in times.items()})   # a later upload of the same version hides its first time, so the figure noted then stays when it is higher (not for F, noted wrongly before version 1.4: planned clips in, Ada shorts out)
    return [{c: r.get(c, "") for c in COLS} for r in keep] + [{"Kind": "HIST", "Label": now, **dict(zip("ABCDEF", vals))}]


def main(out_dir):
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    target = json.load(open(os.path.join(ROOT, "status", "board_targets.json"), encoding="utf-8"))
    content, films, shorts = branch("content-v4"), branch("long-videos-v5"), branch("shorts-render")
    tr = branch("i18n-results", needed=False) or set()
    ada = branch("ada-reels", needed=False) or set()
    ready_tr = branch("scripts-it-es-fr-new-films", needed=False) or set()   # reviewed language scripts not yet copied to i18n-results
    ready_sb = branch("storyboards-140-168", needed=False) or set()          # reviewed storyboards nw_140 to nw_187, some of them waiting for the voice
    ai = branch("ai-series-reels", needed=False)
    branch("i18n-v1", needed=False)
    read_ahead("content-v4", content, r"episodes/[^/]+/v4/narration\.md")
    read_ahead("ada-reels", ada, r"episodes/(?:trap|ada)_[^/]+/v4/narration\.md")
    read_ahead("shorts-render", shorts, r"kit/reviews/\w+_(?:short|reel)\.json")
    read_ahead("i18n-results", tr, r"texts/\w+\.json")
    read_ahead("ai-series-reels", ai, r"review/[A-Z]\d+\.json")
    try:
        FILM_NAMES.update({k: re.split(r"_v\d", v, maxsplit=1)[0] for k, v in json.loads(show("long-videos-v5", "longform/filmnames.json")).items()})
    except (ValueError, AttributeError):
        PROBLEMS.append("list of film names not readable")
    found = {b: {p.split("/")[1] for p in files or () if re.match(r"episodes/[^/]+/v4/narration\.md$", p)} for b, files in (("content-v4", content), ("ada-reels", ada))}
    keys = sorted(k for k in found["content-v4"] if not EXTRA.fullmatch(k))
    extras = {k: b for b in found for k in found[b] if EXTRA.fullmatch(k)}
    if not keys:
        raise SystemExit("no topics found: the last good file stays up")
    titles = dict((l.split("\t")[0], l.split("\t")[-1].strip()) for l in show("shorts-render", "kit/TITLES.tsv").splitlines() if "\t" in l)
    arts = artifacts()
    def verdict(k, kind):
        try:
            return json.loads(show("shorts-render", f"kit/reviews/{k}_{kind}.json")).get("verdict") == "GREEN"
        except ValueError:
            return False

    def translated(k, l):
        """Every paragraph has the language and at least one review was done (Spanish and French share one file)."""
        if f"texts_{l}/{k}.json" in tr or f"texts_{l}/{k}.json" in ready_tr:
            return True
        if f"texts/{k}.json" not in tr:
            return False
        try:
            j = json.loads(show("i18n-results", f"texts/{k}.json"))
            return bool(j.get("reviews")) and all((u.get("t") or {}).get(l) for u in j["units"])
        except (ValueError, KeyError, AttributeError):
            return False
    def record(f):
        try:
            return json.load(open(os.path.join(ROOT, "uploads", f), encoding="utf-8"))["uploaded"]
        except FileNotFoundError:
            PROBLEMS.append(f"uploads/{f} missing"); return {}
    web, reels, yt = record("web_uploaded.json"), record("reels_uploaded.json"), record("uploaded.json")

    def base(n):
        return re.split(r"_v\d", n, maxsplit=1)[0]
    live, film = {base(n) for n in reels if new_version(n)}, {base(n) for n in web if new_version(n)}
    on_yt = {n for n, r in yt.items() if new_version(n) and r.get("privacy_now") == "public"}

    verdicts = film_verdicts(lambda k: bool(codes(k) & film))
    green = {re.split(r"_v\d", x, maxsplit=1)[0] for x, v in verdicts.items() if v[1] == "GREEN"}
    try:   # films released for publishing after their medium remarks were checked by hand (rule of 22 December 2026)
        green |= {re.split(r"_v\d", i["name"], maxsplit=1)[0] for i in json.loads(sh("git", "show", "HEAD:.github/triggers/long_v5_publish.json") or "{}").get("items", [])}
    except (ValueError, KeyError):
        PROBLEMS.append("list of released films not readable")
    kinds = {"short": "", "reel": "_60s"}
    reviewed = clip_verdicts({f"{k}_{kind}" for k in keys for kind, s in kinds.items() if not verdict(k, kind) and not {x + s for x in codes(k)} & live})

    try:   # clips already in the storage that the website shows only from their planned day
        day_of = {base(x): r["not_before"] for x, r in json.load(open(os.path.join(ROOT, "uploads", "nw_clips_details.json"), encoding="utf-8")).items() if isinstance(r, dict) and r.get("not_before")}
    except (OSError, ValueError, AttributeError):
        day_of = {}
        PROBLEMS.append("planned days of the clips not readable")

    # Reels of the AI series: PFIT_L01_60s, AIMS_J01_60s ... = the first ones, PFIT_A01_1_60s ... = the extra ones (task 47).
    # In the storage does not mean on the website: a clip counts once the live page of an AI article shows it.
    plan = target.get("ai_series") or {}
    art = site_articles()
    ai_pages = {x for x in (art or {}).get("en", ()) if plan and (x in plan["slugs"] or re.search(plan["pattern"], x))}
    ai_codes = {m.group(1) for x in ai or () if (m := re.fullmatch(r"(?:boards|audio|review)/([A-Z]\d+)(?:_reel)?\.(?:json|mp3)", x))}
    more_codes = {m.group(1) for x in ai or () if (m := re.fullmatch(r"scripts_extra/([A-Z]\d+_\d+)\.json", x))}
    stored = lambda codes_: {n for n in live if (m := re.fullmatch(r"[A-Z]{3,}_([A-Z]\d+(?:_\d+)?)_60s", n)) and m.group(1) in codes_}
    ai_clips, ai_more = stored(ai_codes), stored(more_codes)
    seen = reels_on_site(ai_clips | ai_more, ai_pages)
    ai_live, more_live = ai_clips & (seen or set()), ai_more & (seen or set())
    try:
        det = {base(x): r for x, r in json.load(open(os.path.join(ROOT, "uploads", "nw_clips_details.json"), encoding="utf-8")).items() if isinstance(r, dict)}
    except (OSError, ValueError, AttributeError):
        det = {}   # already named in PROBLEMS above

    def first(records, names_of, topics=None):
        """When each published topic first had a new version online."""
        when = {}
        for x, r in records.items():
            if new_version(x) and r.get("at"):
                when[base(x)] = min(max(r["at"], day_of.get(base(x), "")), when.get(base(x), "9"))
        return [min(t) for k in (keys if topics is None else topics) if (t := [when[x] for x in names_of(k) if x in when])]

    rows, topic = [], []
    for k in keys:
        c = codes(k)
        head = show("content-v4", f"episodes/{k}/v4/narration.md")[:900]
        who = re.search(r"Presenter:\W*(Ada|Mark|Mei)\b", head)
        name = titles.get(k) or re.sub(r"\W*narration.*$", "", head.split("\n")[0].lstrip("# "), flags=re.I)
        v = [f"v4-audio-{k}" in arts, f"longform/ep/{k}/sb.json" in (films or ()) or f"longform/ep/{k}/sb.json" in ready_sb, f"picture-{k}" in arts, f"film-{k}" in arts,
             bool(c & film), verdict(k, "short") or reviewed.get(f"{k}_short", (0, ""))[1] == "GREEN", bool(c & live), verdict(k, "reel") or reviewed.get(f"{k}_reel", (0, ""))[1] == "GREEN", bool({x + "_60s" for x in c} & live)]
        v[3] = v[3] or v[4]; v[2] = v[2] or v[3]; v[0] = v[0] or v[2];   # files expire after 30 days, later steps prove earlier ones
        v[5] = v[5] or v[6]; v[7] = v[7] or v[8]
        topic.append({"Kind": "TOPIC", "Key": k, "Label": name, "Group": who.group(1) if who else ("Mark" if k.startswith(("a2_", "mas92")) else ""),
                      **dict(zip("ABCDEFGHI", (int(x) for x in v)))})
    plan_t = target.get("topics") or {}
    clips_only = set(plan_t.get("clips_only") or ())   # tips pages: a short and a reel, no long film
    n = {s: sum(t["ABCDEFGHI"[i]] for t in topic if i > 4 or t["Key"] not in clips_only) for i, s in enumerate(STEPS)}
    long_keys = [k for k in keys if k not in clips_only]
    T = len(long_keys)   # articles that must still get a film, a short and a reel count in the totals before their scripts exist
    early = {m.group(1) for p in ready_sb if (m := re.fullmatch(r"longform/ep/(nw_\d+)/sb\.json", p))} - set(keys)   # storyboard ready before the voice: not a topic of the table yet
    TF, TC = max(T, plan_t.get("films", 0)), max(len(keys), plan_t.get("clips", 0))

    def gauge(key, label, group, done, total, note):
        rows.append({"Kind": "GAUGE", "Key": key, "Label": label, "Group": group, "Done": "" if done is None else done, "Total": total,
                     "State": "unknown" if done is None else "ok", "Note": note})
    all_articles = max(target["articles"], *(len(x) for x in art.values())) if art else target["articles"]   # every article is due in every language
    for lang, label in (("en", "English"), *LANGS.items()):
        gauge(f"art_{lang}", label, "articles", None if art is None else len(art[lang]), all_articles,
              "Articles, guides and tips in the new look on scaitechs.com, read from the website itself. Pages showing 'being updated' are not counted.")
    gauge("voice", "Voice recorded", "films", n["voice"], TF, "Topics with a version 4 recording kept by the factory.")
    gauge("storyboard", "Storyboard ready", "films", n["storyboard"] + len(early), TF, "Topics with a storyboard in the approved look, including those that still wait for their recording.")
    gauge("picture", "Pictures drawn", "films", n["picture"], TF, "Topics whose moving pictures have been drawn at least once; a corrected sentence can require drawing again.")
    gauge("finished", "Finished and reviewed", "films", n["finished"], TF, "Films with sound and captions that have been through both reviews, including any sent back for correction.")
    gauge("film_ok", "Films passed review", "films", sum(bool(codes(k) & (green | film)) for k in long_keys), TF, "Films published or released for publishing: checks without AI, listening check and Gemini review passed, with no serious remark and every medium remark checked.")
    gauge("film_live", "Films published", "films", n["film_live"], TF, "New films in the website's video storage.")
    passed = {t["Key"]: {"short": t["F"], "reel": t["H"]} for t in topic}   # clips made by shorts_make.yml leave no caption file on the branch: the result of the job or a later step proves this one
    made = {kind: sum(f"kit/srt/{k}_{kind}.srt" in (shorts or ()) or f"{k}_{kind}" in reviewed or bool(passed[k][kind]) for k in keys) for kind in ("short", "reel")}
    gauge("short_made", "Shorts assembled", "shorts", made["short"], TC, "Shorts drawn and put together with sound and captions.")
    gauge("reel_made", "Reels assembled", "shorts", made["reel"], TC, "Reels drawn and put together with sound and captions.")
    boards = sum(f"kit/boards/{k}_{kind}.json" in (shorts or ()) or f"kit/boards/{k}_{kind}.json" in ready_sb for k in [*keys, *early] for kind in ("short", "reel"))
    gauge("clip_sb", "Short and reel storyboards", "shorts", boards, TC * 2, "Storyboards of shorts and reels, one of each per topic, including those that still wait for their recording.")
    gauge("short_ok", "Shorts passed review", "shorts", n["short_ok"], TC, "Shorts (2 to 3 minutes) with a GREEN result from the AI review.")
    gauge("short_live", "Shorts published", "shorts", n["short_live"], TC, "New shorts in the website's video storage.")
    gauge("reel_ok", "Reels passed review", "shorts", n["reel_ok"], TC, "Reels (40 to 60 seconds) with a GREEN result from the AI review.")
    gauge("reel_live", "Reels published", "shorts", n["reel_live"], TC, "New reels in the website's video storage.")
    xlive = {k for k in extras if extra_name(k) in live and day_of.get(extra_name(k), "") <= now[:10]}
    gauge("extra_live", "Extra reels and shorts", "shorts", len(xlive), len(extras), f"Migration Traps reels and Ada's strategy reels and shorts, without a long film, on the website. {sum(extra_name(k) in live for k in extras) - len(xlive)} more are ready and appear on their planned day.")
    # The 15 new series of 26 December (task 74): 48 topics, nw_503 to nw_550.
    new48 = [t for t in topic if (m := re.fullmatch(r"nw_(\d+)", t["Key"])) and 503 <= int(m.group(1)) <= 550]
    for key, label, group, col in (("s48_film", "films", "films", "E"), ("s48_short", "shorts", "shorts", "G"), ("s48_reel", "reels", "shorts", "I")):
        gauge(key, f"15 new series: {label} published", group, sum(t[col] for t in new48), 48, f"New {label} of the 48 topics of the 15 new series in the website's video storage.")
    # Two more reels for every published topic outside the AI series (Flavio, 24 December 10:18, task 50): branch reels-x3,
    # results on reels-x3-out. The page of a clip, in its details, says whether its topic belongs to the AI series.
    x3, x3_live = branch("reels-x3-out", needed=False), {}
    if x3 is not None:
        outside = [t["Key"] for t in topic if t["I"] and not any(re.search(plan["pattern"], p) or p in plan["slugs"] for c in codes(t["Key"])
                   for p in [str(det.get(c + "_60s", {}).get("page", "")).rstrip("/").rsplit("/", 1)[-1]] if plan)]
        x3_ok = 0
        for t in show_many("reels-x3-out", [p for p in x3 if re.fullmatch(r"\w+_reel[23]\.review\.json", p)]).values():
            x3_ok += json.loads(t).get("verdict") == "GREEN"
        gauge("x3_ok", "Two more reels per topic: passed review", "shorts", x3_ok, 2 * len(outside), "Second and third reels with a GREEN result from the AI review, out of two for every published topic outside the AI series. The total grows with each new topic.")
        x3_live = {f"{c}_R{i}_60s": (t["Label"], i) for t in topic for c in codes(t["Key"]) for i in (2, 3) if f"{c}_R{i}_60s" in live and day_of.get(f"{c}_R{i}_60s", "") <= now[:10]}
        gauge("x3_live", "Two more reels per topic: published", "shorts", len(x3_live), 2 * len(outside), "Second and third reels in the website's video storage, out of two for every published topic outside the AI series.")
    # New series "AI at Work" and "People First in IT" (23 December 2026): lists and totals are in status/board_targets.json.
    if plan:
        pages = None if art is None else len(ai_pages)
        gauge("ai_art", "New AI series articles", "ai", pages, max(plan["articles"], pages or 0), "Pages of the AI series found on the live website, against those written and reviewed so far. A page is known by its address or by the list in status/board_targets.json.")
        for key, label, pat, how in (("ai_reel_sb", "First AI reels: storyboards", r"boards/[A-Z]\d+_reel\.json", "Storyboards"), ("ai_reel_vo", "First AI reels: voice", r"audio/[A-Z]\d+\.mp3", "Voice recordings")):
            gauge(key, label, "ai", None if ai is None else sum(bool(re.fullmatch(pat, x)) for x in ai), plan["reels"], f"{how} of the first AI reels on branch ai-series-reels.")
        def ai_green(x):
            try:
                return json.loads(show("ai-series-reels", x)).get("verdict") == "GREEN"
            except ValueError:
                return False
        gauge("ai_reel_ok", "First AI reels: passed review", "ai", None if ai is None else sum(ai_green(x) for x in ai if re.fullmatch(r"review/[A-Z]\d+\.json", x)), plan["reels"], "First AI reels with a GREEN result from the Gemini review on branch ai-series-reels. Publishing comes after it.")
        gauge("ai_reel_live", "First AI reels: published", "ai", None if ai is None or seen is None else len(ai_live), max(plan["reels"], len(ai_live)), "AI reels found on the live page of their article.")
        rv = show_many("ai-series-reels", [p for p in ai or () if re.fullmatch(r"reviews_extra/(second/)?\w+(\.review|\.checks|)\.(json|txt)", p)])

        def more_green(c):
            """Same rule as the upload job: automatic checks passed, and a green review or a green second review of the same drawing."""
            f, chk = f"{c}_reel", rv.get(f"reviews_extra/{c}_reel.checks.txt", "")
            one, two = (json.loads(rv.get(p) or "{}") for p in (f"reviews_extra/{f}.review.json", f"reviews_extra/second/{f}.json"))
            return f"{f} PASS |" in chk and f"{f}: PASS" in chk and (one.get("verdict") == "GREEN" or two.get("verdict") == "GREEN" and f"run {two.get('run')}" in chk)
        gauge("ai_more_ok", "Extra AI reels: passed review", "ai", None if ai is None else sum(map(more_green, more_codes)), len(more_codes), "Extra AI reels, about three for each AI article, whose automatic checks and review passed.")
        gauge("ai_more_live", "Extra AI reels: published", "ai", None if ai is None or seen is None else len(more_live), len(more_codes), f"Extra AI reels found on the live page of their article. {len(ai_more)} are in the website storage.")
    # Testing series and articles around the ERP (31 December 2026): files named TWG_..., counted among the public videos, so also in the total.
    testing = sum(x.startswith("TWG_") for x in film) + sum(x.startswith("TWG_") for x in live)
    gauge("youtube", "Public on YouTube", "youtube", len(on_yt), TF + TC * 2 + len(extras) + max(plan.get("reels", 0), len(ai_clips)) + len(more_codes) + testing, "New films, shorts and reels that are public on YouTube. The total includes the AI reels and the testing series.")
    done_tr = {l: sum(translated(k, l) for k in long_keys) for l in LANGS}
    for l, label in LANGS.items():
        gauge(f"tr_{l}", f"{label} scripts", "languages", done_tr[l], T, "Spoken scripts translated in full and reviewed at least once. Recording follows.")

    # Voices: only recordings in the voice Flavio chose for that presenter count (i18n/cast.json, decision of 22 Dec 2026 19:29).
    cast = json.loads(show("i18n-v1", "i18n/cast.json") or "{}")
    if not cast:
        PROBLEMS.append("list of chosen voices not readable")
    for l, label in LANGS.items():
        rec = {p.split("/")[2][:-8]: json.loads(x) for p, x in show_many("i18n-results", [f"voice/{l}/{k}_{l}.json" for k in long_keys if f"voice/{l}/{k}_{l}.json" in tr]).items()}
        rec = {k: j for k, j in rec.items() if j.get("voice") and j["voice"] == cast.get(l, {}).get(j.get("presenter"), {}).get("voice")}
        gauge(f"rec_{l}", f"{label} recorded", "languages", len(rec) if cast else None, T, "Long films recorded in the chosen voice, those whose listening check marked sentences to hear again included. A text corrected after its recording must be recorded again: that is not counted here.")
        rec = {k: j for k, j in rec.items() if j.get("status") == "GREEN"}
        good = len(rec) if cast else None
        gauge(f"vo_{l}", f"{label} recordings", "languages", good, T, "Voice recordings of the long films in the chosen voice that passed their automatic listening check. Recordings in an earlier voice, or still being checked, are not counted.")
        film = {p.split("/")[2][:-15]: json.loads(x) for p, x in show_many("i18n-results", [f"films/{l}/{k}_{l}.result.json" for k in rec if f"films/{l}/{k}_{l}.result.json" in tr]).items()}
        ready = sum(bool((j.get("automatic") or {}).get("pass")) and j.get("voice_sig") == rec[k].get("sig") for k, j in film.items()) if cast else None
        gauge(f"fi_{l}", f"{label} films", "languages", ready, T, "Long films drawn with sound and captions, in the chosen voice, whose recording and automatic checks passed. Not yet reviewed or published.")

    # Italian shorts and reels (25 December 2026, Flavio 10:52): plan on branch it-clips, results on i18n-results. The same
    # rules as its own jobs: a text counts when a second editor has read it, a clip when its automatic checks passed with no
    # error, a review when it belongs to the newest drawing.
    itc = branch("it-clips", needed=False)
    if itc is not None:
        try:
            planned = len(json.loads(show("it-clips", "itc/live.json")))
        except (ValueError, TypeError):
            planned = 0
            PROBLEMS.append("list of the Italian clips not readable")
        total = max(planned, sum(r["Done"] for r in rows if r["Key"] in ("short_live", "reel_live", "x3_live", "extra_live", "ai_reel_live", "ai_more_live") and r["Done"] != "") + sum(x.startswith("TWG_") for x in live))   # TWG_ = testing series and articles around the ERP
        name_of = lambda p: p.rsplit("/", 1)[1][:-5]
        def results(form):
            return {name_of(p): json.loads(x) for p, x in show_many("i18n-results", [p for p in tr if re.fullmatch(form, p)]).items()}
        text, clip, look = results(r"shorts_it/\w+\.json"), results(r"itc/\w+\.json"), results(r"itc_rev/\w+\.json")
        drawn = {k: j for k, j in clip.items() if f"{k} PASS |" in (j.get("check") or "") and not j.get("error")}
        shown = {base(x) for x in reels if new_version(x) and re.search(r"_IT_v\d", x)}
        try:   # since 27 December 2026 lang_clips_publish.yml keeps its own list; the upload record above no longer has them all
            shown |= {base(d["url"].rsplit("/", 1)[-1]) for c in json.load(open(os.path.join(ROOT, "status", "lang_clips.json"), encoding="utf-8")).values() for d in (c.get("it") or {}).values() if d.get("url")}
        except (OSError, ValueError, AttributeError):
            PROBLEMS.append("list of the Italian clips on the website not readable")
        twg = sum(x.startswith("TWG_") for x in shown)   # made by their own job, with no file on i18n-results: on the website proves text, drawing and review
        gauge("itc_text", "Italian shorts and reels: texts ready", "languages", sum(bool(j.get("en_sig") and j.get("reviewed")) for j in text.values()) + twg, total, "Italian texts of shorts and reels read by a second editor, out of every English short and reel on the website.")
        gauge("itc_made", "Italian shorts and reels: made", "languages", len(drawn) + twg, total, "Italian shorts and reels with voice, pictures and captions whose automatic checks passed. Not yet reviewed or published.")
        gauge("itc_ok", "Italian shorts and reels: passed review", "languages", sum(j.get("verdict") == "GREEN" and k in drawn and j.get("run") == drawn[k].get("run") for k, j in look.items()) + twg, total, "Italian shorts and reels with a GREEN result from the Gemini review of their newest drawing.")
        gauge("itc_live", "Italian shorts and reels: published", "languages", len(shown), total, "Italian shorts and reels in the website's video storage or in the list of those released to it.")

    try:   # recordings in English: characters sent to Azure this month against the limit in force
        cap, used = (json.load(open(os.path.join(ROOT, "status", f), encoding="utf-8")) for f in ("azure_budget.json", "tts_usage.json"))
        if now[:10] <= cap["credit"]["until"]:
            gauge("azure_en", "English recording limit used", "limits", used[now[:7]]["azure_chars"], cap["credit"]["ceiling"], f"Characters recorded in English this month against the limit, valid until {cap['credit']['until']}.")
    except (OSError, ValueError, KeyError):
        PROBLEMS.append("recording limit not readable")
    size, room = site_size()
    gauge("site_mb", "Website size", "limits", size, room, "Megabytes of the website in its newest update, against the most its hosting takes.")
    try:
        held = json.load(open(os.path.join(ROOT, "status", "content_holds.json"), encoding="utf-8"))["holds"]
    except (OSError, ValueError, KeyError):
        held = None
        PROBLEMS.append("list of held films not readable")
    active, failed = runs()
    jobs = [{"Kind": "JOB", "Label": k, "Done": a[0], "Total": a[1], "Link": a[2], "Note": a[3]} for k, a in sorted(active.items(), key=lambda x: (-x[1][0], x[0]))]
    fails = [{"Kind": "FAIL", "Label": r["name"], "Group": r["head_branch"], "Note": r["updated_at"], "Link": r["html_url"]} for r in sorted(failed, key=lambda r: r["updated_at"], reverse=True)]
    names = {x + s: t["Label"] for t in topic for x in codes(t["Key"]) for s in ("", "_60s")}
    names |= {extra_name(k): show(b, f"episodes/{k}/v4/narration.md").split("\n")[0].lstrip("# ").strip() for k, b in extras.items() if k in xlive}
    names |= {x: f"{t}, reel {i}" for x, (t, i) in x3_live.items()}
    names |= {n: det.get(n, {}).get("title", n).split(" | ")[0] for n in ai_live | more_live}
    holds = [{"Kind": "HOLD", "Key": k, "Label": names.get(k, k), "Group": h.get("reason", ""), "State": h.get("scope", "film"), "Note": h.get("since", "")} for k, h in sorted((held or {}).items())]
    clips = None if held is None else sum(h.get("scope") == "clips" for h in held.values())   # corrected film live, reel and short still hidden
    gauge("held", "Films held for a correction", "attention", None if held is None else len(held) - clips, T, "Items in status/content_holds.json whose film is off the site.")
    gauge("held_clips", "Short and reel held for a correction", "attention", clips, T, "Items in status/content_holds.json whose corrected film is live while the short and the reel stay hidden.")
    ev = [(r.get("at", ""), "Film", x, r.get("url", "")) for x, r in web.items() if new_version(x)]
    ev += [(r.get("at", ""), "Reel" if "_60s_" in x else "Short", x, r.get("url", "")) for x, r in reels.items() if new_version(x) and day_of.get(base(x), "") <= now[:10] and (base(x) not in ai_clips | ai_more or base(x) in ai_live | more_live)]
    ev += [(r.get("uploaded_at", ""), "YouTube", r.get("title") or x, r.get("url", "")) for x, r in yt.items() if r.get("privacy_now") == "public"]
    ev = sorted((e for e in ev if e[0] >= SINCE), reverse=True)[:40]
    events = [{"Kind": "EVENT", "Label": names.get(base(x), x), "Group": g, "Note": at, "Link": u} for at, g, x, u in ev]
    arts_live = sum(map(len, art.values())) if art else ""
    hist = history(now, [n["film_live"], n["short_live"], n["reel_live"], arts_live, sum(done_tr.values()), len(xlive)],
                   {"A": first(web, codes), "B": first(reels, codes), "C": first(reels, lambda k: {x + "_60s" for x in codes(k)}),
                    "F": first(reels, lambda k: {extra_name(k)}, xlive)})
    meta = {"Kind": "META", "Key": "checked", "Label": now, "Done": len(keys), "Note": "; ".join(PROBLEMS)}

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "board.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, COLS, restval=""); w.writeheader(); w.writerow(meta)
        pages = [{"Kind": "PAGES", "Key": l, "Note": " ".join(sorted(art[l]))} for l in LANGS] + [{"Kind": "PAGES", "Key": "ai_reels", "Note": " ".join(sorted(_scan["seen"] or ()))}] if art else []
        for part in (rows, topic, jobs, fails, holds, events, hist, pages):
            w.writerows(part)
        w.writerows({"Kind": "CLIP", "Key": v[0], "Label": x, "State": v[1]} for x, v in sorted(reviewed.items()))
        w.writerows({"Kind": "FILM", "Key": v[0], "Label": x, "State": v[1]} for x, v in sorted(verdicts.items()))
    print(now, {r["Key"]: f"{r['Done']}/{r['Total']}" for r in rows}, "| jobs", len(jobs), "| failed", len(fails), "| events", len(events), "|", meta["Note"] or "all sources read")


if __name__ == "__main__":
    main(sys.argv[1])
