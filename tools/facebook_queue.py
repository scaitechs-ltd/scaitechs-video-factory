#!/usr/bin/env python3
"""Build the English Facebook queue from the factory's own records (v2.0, 2 January 2027).

usage: facebook_queue.py QUEUE LINKS
QUEUE  reels and shorts, in the order Maximo, MRI Evolution, Power BI and data, the rest. Built again at every run.
LINKS  separate list: article pages without a reel or short. The posting tool leaves it alone unless a monthly number is set.

What counts as published: the newest version of each English clip in uploads/reels_uploaded.json (a clip gets there only after its reviews
and checks), plus the presenter reels allowed in data/presenter_videos.json. Left out: everything in status/content_holds.json, clips whose
planned day has not come, and social/facebook_en_blocked.json. The id has no version number, so a corrected clip is not posted again.
Facebook allows this Page only a few links a month, so a caption never has an address in it: only the article title and plain words.
The notes come from data/legal_notes.json through tools/legal_notes.py. SCAITECHS LTD."""
import datetime, glob, hashlib, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import legal_notes  # noqa: E402

SITE = "https://www.scaitechs.com/"
STORE = "https://scaitechsvideos.blob.core.windows.net/videos/"
DRAWING = "origin/shorts-render"          # branch with kit/TITLES.tsv and the title of each clip
GROUPS = ("maximo", "mri", "data", "rest")
TAGS = {"maximo": "#Maximo #SCAITECHS", "mri": "#MRIEvolution #SCAITECHS", "data": "#Data #SCAITECHS", "rest": "#IT #SCAITECHS"}
FULL = "Full article on the SCAITECHS website"
LINK = re.compile(r"https?:|www|scaitechs\.com|youtu\.?be|\S@\S|\b[a-z0-9-]+\.(?:com|net|org|io|ai|co|uk|gov|eu|dev|app|info)\b", re.I)
PRESENTERS = {"ada-reel": "ACADEMY_CAFM_EAM_Welcome_Reel_EN", "mei-beautiful-but-wrong": "ACADEMY_DATA_Short_Beautiful_But_Wrong_EN",
              "mei-one-pump-three-names": "ACADEMY_DATA_Short_One_Pump_Three_Names_EN", "mei-ai-writes-the-query": "ACADEMY_DATA_Short_AI_Writes_The_Query_EN"}


def load(path, root=None):
    with open(os.path.join(root or ROOT, path), encoding="utf-8") as f:
        return json.load(f)


def base(name):
    return re.split(r"_v\d", name, maxsplit=1)[0]


def version(name):
    return [int(x) for x in re.search(r"_Reel_v(\d+(?:\.\d+)*)", name)[1].split(".")]


def subject(b):
    """NW_69_R2_60s -> NW_69: the article behind the clip."""
    return re.sub(r"(?:_R\d+)?(?:_60s)?$", "", b) if not re.match(r"(?:ADA|TRAP)_R\d+", b) else b.replace("_60s", "")


def english(name, rec):
    return not re.search(r"_(?:IT|ES|FR|DE|PT)(?:_|$)", base(name)) and not re.search(r"/reels/(?:it|es|fr)/", rec.get("url", ""))


def newest(uploaded):
    out = {}
    for name, rec in uploaded.items():
        if "_v4.0_Reel_v3" not in name or rec.get("mp4_status") != 201 or not rec.get("url", "").startswith(STORE) or not english(name, rec):
            continue                      # older looks were replaced on the website
        b = base(name)
        if b not in out or version(name) > version(out[b]):
            out[b] = name
    return out


def held(b, page, holds):
    s = subject(b)
    m = re.match(r"NW_(\d+)", s)
    keys = {b, s} | ({f"LIB_Ep{m[1]}"} if m else set())
    for k, v in holds.items():
        v = v if isinstance(v, dict) else {}
        pages = {str(p).split(".com/")[-1].strip("/").removesuffix(".html") for p in v.get("pages", [])}
        if {base(k), base(v.get("base") or k)} & keys or (page and page in pages):
            return True
    return False


class Drawing:
    """Titles on the branch that draws the clips, for clips that have no record on main yet."""
    def __init__(self, root):
        self.root = root
        r = self.git("show", f"{DRAWING}:kit/TITLES.tsv")
        self.rows = {p[0]: p[1:] for p in (l.split("\t") for l in (r or "").splitlines()) if len(p) == 3}

    def git(self, *a):
        r = subprocess.run(["git", "-C", self.root, *a], capture_output=True, text=True)
        return r.stdout if r.returncode == 0 else None

    def key(self, b):
        k = subject(b).lower()
        for c in (k, "a2_" + k, re.sub(r"^nt(\d)", r"nt_\1", k), k.replace("episode", "a2_int_ep")):
            if c in self.rows:
                return c

    def title(self, b):
        k = self.key(b); extra = re.search(r"_R(\d+)_60s$", b)
        if not k:
            return None
        kind = f"r{extra[1]}reel" if extra and subject(b) != b.replace("_60s", "") else "reel" if b.endswith("_60s") else "short"
        try:
            return json.loads(self.git("show", f"{DRAWING}:kit/boards/{k}_{kind}.json") or "{}").get("title") or self.rows[k][1].strip()
        except ValueError:
            return self.rows[k][1].strip()


def clean(text):
    """First paragraph, without any sentence that has an address in it."""
    first = next((p for p in re.split(r"\n\s*\n", str(text or "").strip()) if p.strip()), "")
    return " ".join(s for s in re.split(r"(?<=[.!?])\s+|\n", first) if s.strip() and not LINK.search(s)).strip()


def plain_title(t):
    """Without the series or article name after the bar (the article has its own line) and without hashtags."""
    return re.sub(r"\s*#\w+", "", re.sub(r"\s+\|\s.*$", "", str(t or ""))).strip()


def group(theme, *words):
    w = " ".join(str(x or "") for x in words).replace("-", " ").lower()
    mx, mri = bool(re.search(r"\bmaximo\b|\bmas ?9", w)), bool(re.search(r"\bmri\b|\bconcept evolution\b", w))
    if mx and mri:
        return "mri" if theme in ("mri", "evolution") else "maximo"
    if mx or mri:
        return "maximo" if mx else "mri"
    if theme in ("powerbi", "oracle") or re.search(r"\b(?:power bi|dashboards?|sql|ssrs|ssis|etl|dax|databases?|oracle|postgresql|data|dbt|fabric|bi|birt|cognos|pentaho)\b", w):
        return "data"
    return {"maximo": "maximo", "mri": "mri", "evolution": "mri"}.get(theme, "rest")


def caption(title, summary, article, kind, grp):
    parts = [title] + ([summary] if summary else [])
    parts.append("More on the SCAITECHS website." if kind == "presenter" and not article else f"{FULL}: {article}" if article and article != title else f"{FULL}.")
    text = legal_notes.description_with_notes("\n\n".join(parts) + "\n\n" + TAGS[grp], "en", kind)
    if LINK.search(text):
        raise ValueError(f"address in the caption: {LINK.search(text)[0]}")
    return text


def build(root=None, today=None, drawing=None):
    """(queue, links, left out {id: reason})"""
    root = root or ROOT
    today = today or datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    uploaded = load("uploads/reels_uploaded.json", root)["uploaded"]
    holds, blocked = load("status/content_holds.json", root)["holds"], load("social/facebook_en_blocked.json", root)
    titles, articles = load("social/facebook_en_titles.json", root), load("social/facebook_en_articles.json", root)
    drawing = drawing or Drawing(root)
    info = {}                                                     # clip -> title, description, page, theme
    for f in sorted(glob.glob(os.path.join(root, "academy", "*", "job.json"))):
        for i in json.load(open(f, encoding="utf-8")).get("items", []):
            if (i.get("language") or "en").startswith("en"):
                info[base(i["name"])] = {"title": i["title"], "description": i.get("description", "")}
    early = {}
    for f in ("ada_strategy_clips_details.json", "nw_clips_details.json"):
        for n, r in load(f"uploads/{f}", root).items():
            info[base(n)] = r
            early[base(n)] = r.get("not_before") or ""
    rows, out, covered = [], {}, set()

    def add(b, url, d, how, kind=None):
        desc = d.get("description", "")
        page = (d.get("page") or next(iter(re.findall(r"scaitechs\.com/((?:insights|guides)-[a-z0-9-]+)", desc)), "")).split(".com/")[-1].strip("/")
        art = articles.get(page) or {}
        covered.add(page)                                         # also for a held clip: no link post instead of it
        if b in blocked["clips"] or subject(b) in blocked["clips"]:
            out[b] = "on the list of things never to post"; return
        if held(b, page, holds):
            out[b] = "held for review"; return
        if early.get(b, "") > today:
            out[b] = "planned for a later day"; return
        title = plain_title(d.get("title")) or drawing.title(b)
        if not title:
            out[b] = "NO TITLE"; return
        k = drawing.key(b); row = drawing.rows.get(k) if k else None
        article = art.get("title") or (row[1].strip() if row else "")
        theme = art.get("theme") or d.get("theme") or (row[0] if row else "")
        g = group(theme, title, article, page)
        try:
            text = caption(title, clean(desc), article, kind or legal_notes.kind_from(desc) or "voice", g)
        except ValueError as e:
            out[b] = f"CAPTION: {e}"; return
        rows.append({"id": b, "type": how, "group": g, "subject": subject(b), "title": title, "text": text, "video": url})

    for b, name in newest(uploaded).items():
        d = info.get(b) or ({k: v for k, v in titles[b].items()} if b in titles else {})
        add(b, uploaded[name]["url"], d, "reel" if b.endswith("_60s") else "video")     # Facebook takes reels up to 90 seconds this way, shorts are longer
    stored = {f["file"]: f["blob"] for f in load("web_storage/welcome.json", root)["files"]}
    for f in load("data/presenter_videos.json", root)["allowed"]:
        m = re.fullmatch(r"(.+)-en-v\d+\.mp4", f)
        if m and m[1] in PRESENTERS and stored.get(f, "").startswith("academy/shorts/en/"):
            add("PRESENTER_" + m[1], STORE + stored[f], {"title": info[PRESENTERS[m[1]]]["title"], "description": info[PRESENTERS[m[1]]]["description"],
                                                         "theme": "maximo" if m[1].startswith("ada") else "powerbi"}, "reel", "presenter")

    # Inside a group: the main reel of every article first, then its short, then the extra reels, so one article does not fill a day.
    def place(r):
        h = hashlib.sha256(r["subject"].encode()).hexdigest()
        extra = re.search(r"_R(\d+)_60s$", r["id"])
        step = int(extra[1]) if extra and r["subject"] != r["id"].replace("_60s", "") else 0 if r["type"] == "reel" else 1
        return GROUPS.index(r["group"]), step, h, r["id"]
    rows.sort(key=place)

    links = []
    for page, a in articles.items():
        if page.startswith("_") or page in covered or page in blocked["links"] or held("", page, holds):
            continue
        g = group(a.get("theme"), a["title"], page)
        links.append({"id": "LINK_" + page, "type": "link", "group": g, "title": a["title"], "link": SITE + page,
                      "text": legal_notes.description_with_notes(f"{a['title']}\n\n{TAGS[g]}", "en", None)})
    links.sort(key=lambda r: (GROUPS.index(r["group"]), r["id"]))
    return rows, links, out


def main(queue, links):
    d = Drawing(ROOT)
    rows, pages, out = build(drawing=d)
    for path, data in ((queue, rows), (links, pages)):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1); f.write("\n")
    n = {(g, t): sum(r["group"] == g and r["type"] == t for r in rows) for g in GROUPS for t in ("reel", "video")}
    print(f"{len(rows)} in the queue: " + ", ".join(f"{g} {n[g, 'reel']} reels + {n[g, 'video']} shorts" for g in GROUPS) + f". Separate link list: {len(pages)}")
    for b, why in sorted(out.items()):
        print(("::warning::" if why.isupper() or why.startswith("CAPTION") else "") + f"left out {b}: {why}")
    if not d.rows:
        print("::warning::the title list of the drawing branch was not readable: new clips without a title wait")
    if not rows:
        sys.exit("The queue is empty: the records could not be read as expected")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
