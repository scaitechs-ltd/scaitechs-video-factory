#!/usr/bin/env python3
"""Render ONE v4 episode preview (Visual Standard v3 engine) from its scene cues + recorded narration (22 Dec 2026).

  python3 tools/render_v4_job.py --key mas92_ep03 --audio-dir in/audio --media-dir in/media --out out [--jobs 4]
  python3 tools/render_v4_job.py --key mas92_ep03 --silent --to 30 --out out      # plumbing test, placeholder audio

Previews only: nothing is published here. Steps
  1. scene cues episodes/<key>/v4/scenecues.md (front matter: series, title, next); presenter = the one who says
     "I'm Ada / Mark / Mei" in the narration (never an old episode.json field)
  2. narration audio: every audio file of the episode's artifact, natural order, joined; leading silence trimmed
  3. timings measured: every spoken sentence is one section; sentence boundaries are placed on the narration's
     pauses by dynamic programming (expected length from word weights vs measured pause positions)
  4. plan (tools/cues_v3_plan.py) -> render (renderer/v3, 1080p H.264 veryfast) -> gate (tools/gate_v3.py)
  5. <Key>_v4.mp4, <Key>_v4.srt, gate.json in --out
Exit 1 only for a broken build or the presenter-name rule (Flavio, 22 Dec 2026 02:29: on-screen presenter is only ever
Ada, Mark or Mei, never "Flavio"; the end-card author credit is the one allowed mention). A gate FAIL is recorded in
gate.json (pass=false) and the exit code stays 0, so one weak episode never stops the others.
"""
import argparse, csv, glob, json, os, re, shutil, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools")); sys.path.insert(0, os.path.join(ROOT, "episodes", "_series"))
import yaml  # noqa: E402
from mas92_v3_from_scenecues import load  # noqa: E402  (same cue parser the plan builder uses)

PRESENTERS = ("Ada", "Mark", "Mei")
ALLOWED_CREDIT = "Flavio Negri, Director and Chief Architect, SCAITECHS LTD"
CREDIT_RX = re.compile(r"Flavio Negri\s*(?:,|·)\s*(?:Director and Chief Architect\s*(?:,|·)\s*)?SCAITECHS LTD")  # end-card author credit forms
MAX_LEN = 900.0                  # 15:00 including the end card
AUDIO_EXT = (".mp3", ".wav", ".m4a", ".ogg", ".flac", ".opus")
SENT_RX = r"(?<=[.!?:;])\s+"     # the same sentence split as tools/cues_v3_plan.py
# cue keys that are production notes, never drawn on screen (they may name Flavio as the person who decides)
NOT_ON_SCREEN = {"motion", "broll", "photo", "kw", "query", "src", "fallback", "slide_style", "beats", "sfx", "hold", "family",
                 "id", "layout", "note", "notes", "illustrative_note", "brief", "style", "voice", "music"}


def sh(cmd, **kw):
    print("+", " ".join(cmd) if isinstance(cmd, list) else cmd, flush=True)
    return subprocess.check_call(cmd, **kw)


def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).strip())


def natkey(s):
    return [int(x) if x.isdigit() else x.lower() for x in re.split(r"(\d+)", s)]


def front(path):
    src = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---", src, re.S)
    fm = {}
    if m:
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError:
            for ln in m.group(1).splitlines():
                k, _, v = ln.partition(":")
                if v: fm[k.strip()] = v.strip().strip('"')
    h1 = re.search(r"^# (.+)$", src, re.M)
    return fm, (h1.group(1).strip() if h1 else ""), src


def key_name(key):
    p = key.split("_")
    return "_".join([p[0].upper()] + [x[:1].upper() + x[1:] for x in p[1:]])


# ------------------------------------------------------------------ audio
def silences(path, noise="-42dB", mind=0.14):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", f"silencedetect=n={noise}:d={mind}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", err)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    if len(st) > len(en): en.append(dur(path))
    return [(max(0.0, a), b) for a, b in zip(st, en)]


def join_audio(files, out, work):
    os.makedirs(work, exist_ok=True); parts = []
    for i, f in enumerate(files):
        o = os.path.join(work, f"a{i:03d}.wav")
        sh(["ffmpeg", "-v", "error", "-y", "-i", f, "-ar", "48000", "-ac", "2", o]); parts.append(o)
    lst = os.path.join(work, "list.txt"); open(lst, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    raw = os.path.join(work, "joined.wav")
    sh(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", raw])
    sil = silences(raw)
    lead = sil[0][1] if sil and sil[0][0] <= 0.05 else 0.0
    trim = max(0.0, lead - 0.10) if lead < 10.0 else 0.0   # a 'silent' file is never trimmed away
    sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{trim:.3f}", "-i", raw, "-ar", "48000", "-ac", "2", out])
    return dur(out)


def placeholder_audio(sentences, out, wpm=150):
    """Plumbing test only: a soft tone per sentence at ~150 wpm with 0.45 s pauses (never uploaded)."""
    parts = []
    for s in sentences:
        d = max(0.6, len(s.split()) * 60.0 / wpm)
        parts.append(f"sine=frequency=220:duration={d:.2f}:sample_rate=48000,volume=1.5")
        parts.append("anullsrc=r=48000:cl=mono,atrim=duration=0.45")
    work = out + "_ph"; os.makedirs(work, exist_ok=True)
    o = os.path.join(work, "placeholder.wav")
    flt = ";".join(f"{p}[a{i}]" for i, p in enumerate(parts)) + ";" + "".join(f"[a{i}]" for i in range(len(parts))) + \
        f"concat=n={len(parts)}:v=0:a=1[out]"
    fp = os.path.join(work, "filter.txt"); open(fp, "w").write(flt)
    sh(["ffmpeg", "-v", "error", "-y", "-filter_complex_script", fp, "-map", "[out]", "-ar", "48000", "-ac", "2", o])
    return [o]


def weight(w):
    return len(w) + 1 + 3 * len(re.findall(r"\d", w))


def align(sents, total, sil):
    """Sentence boundaries on narration pauses. Returns per-sentence durations (sum = total)."""
    n = len(sents)
    wts = [sum(weight(w) for w in s.split()) for s in sents]
    s0 = sil[0][1] if sil and sil[0][0] <= 0.05 else 0.0
    s1 = sil[-1][0] if sil and sil[-1][1] >= total - 0.05 else total
    cand = [(a, b) for a, b in sil if s0 + 0.2 < a and b < s1 - 0.2]
    rate = (s1 - s0) / max(1, sum(wts))
    exp = [w * rate for w in wts]
    pts = [b - 0.10 for a, b in cand]          # boundary just before the next sentence's voice
    lens = [b - a for a, b in cand]
    S = len(pts)
    if n <= 1:
        return [total]
    if S < n - 1:   # not enough pauses: proportional split
        print(f"note: {S} pauses for {n - 1} sentence boundaries; proportional timing")
        b = []; acc = 0
        for w in wts[:-1]:
            acc += w; b.append(s0 + (s1 - s0) * acc / sum(wts))
    else:
        INF = float("inf"); WIN = 40
        skip = [max(0.0, l - 0.28) * 6.0 for l in lens]       # skipping a long pause is expensive
        cs = [0.0]
        for x in skip: cs.append(cs[-1] + x)
        def cost(i, p, q):   # sentence i spans p..q
            e = exp[i]; return ((q - p) - e) ** 2 / max(0.8, e)
        # dp[i][j]: boundary i (after sentence i) at pause j
        dp = [[INF] * S for _ in range(n - 1)]; bk = [[-1] * S for _ in range(n - 1)]
        for j in range(S):
            if j <= S - (n - 1):
                dp[0][j] = cost(0, s0, pts[j]) + cs[j]
        for i in range(1, n - 1):
            lo = i
            for j in range(lo, S - (n - 2 - i)):
                best, bj = INF, -1
                for jp in range(max(i - 1, j - WIN), j):
                    v = dp[i - 1][jp]
                    if v == INF: continue
                    v += cost(i, pts[jp], pts[j]) + (cs[j] - cs[jp + 1])
                    if v < best: best, bj = v, jp
                dp[i][j], bk[i][j] = best, bj
        last = n - 2; best, bj = INF, -1
        for j in range(S):
            v = dp[last][j]
            if v == INF: continue
            v += cost(n - 1, pts[j], s1) + (cs[S] - cs[j + 1])
            if v < best: best, bj = v, j
        if bj < 0:
            print("note: alignment failed; proportional timing")
            return align(sents, total, [])
        idx = [bj]
        for i in range(last, 0, -1):
            idx.append(bk[i][idx[-1]])
        idx.reverse(); b = [pts[j] for j in idx]
    edges = [0.0] + b + [total]
    return [max(0.3, edges[i + 1] - edges[i]) for i in range(n)]


# ------------------------------------------------------------------ media
def install_media(media_dir, key):
    """media-library artifact (tools/media_fill.py) -> assets/media/v4 + engine manifest. Placeholders are dropped, so a
    photo cue without real media falls back to its drawn illustration."""
    mdir = os.path.join(ROOT, "assets", "media"); man = os.path.join(mdir, "manifest.csv")
    backup = man + ".bak_v4"
    if os.path.exists(man) and not os.path.exists(backup): shutil.copy(man, backup)
    rows, mine = [], 0
    src = os.path.join(media_dir or "", "manifest.csv")
    if media_dir and os.path.exists(src):
        for r in csv.DictReader(open(src, encoding="utf-8")):
            if r.get("status") != "matched" or not r.get("file"): continue
            # publishing rule (22 Dec 2026): only photos that passed the AI face/logo/relevance check; an unchecked or
            # rejected row falls back to the drawn illustration
            if "ai_checked" in r and (r.get("ai_checked") != "yes" or str(r.get("face")) == "True" or str(r.get("logo")) == "True"): continue
            f = os.path.join(media_dir, r["file"])
            if not os.path.exists(f): continue
            dst = os.path.join(mdir, "v4", os.path.basename(f)); os.makedirs(os.path.dirname(dst), exist_ok=True)
            if not os.path.exists(dst): shutil.copy(f, dst)
            ours = r.get("episode") == key; mine += ours
            tags = "; ".join(x for x in [r.get("query", ""), r.get("tags", "").replace(",", ";")] if x)
            rows.append({"file": "v4/" + os.path.basename(f), "source_url": r.get("source_url", ""), "licence": r.get("licence", ""),
                         "topic": r.get("query", ""), "tags": tags, "kind": r.get("kind") or "photo", "author": r.get("author", ""),
                         "placeholder": "no", "notes": f"v4 {r.get('episode')} {r.get('cue')}", "_ours": ours})
    rows.sort(key=lambda r: not r["_ours"])        # this episode's own picks first
    seen, out = set(), []
    for r in rows:
        if r["file"] in seen: continue
        seen.add(r["file"]); r.pop("_ours"); out.append(r)
    with open(man, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, ["file", "source_url", "licence", "topic", "tags", "kind", "author", "placeholder", "notes"])
        w.writeheader(); w.writerows(out)
    print(f"media: {len(out)} real files in the library ({mine} picked for {key}); placeholders dropped")
    return backup, len(out), mine


def restore_media(backup):
    man = backup.replace(".bak_v4", "")
    if os.path.exists(backup): shutil.move(backup, man)


# ------------------------------------------------------------------ captions
def fmt(t):
    t = max(0.0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}"


def srt(plan, maxc=42):
    cues = []
    for s in plan["sentences"]:
        ws = s.get("words") or [[w, s["t0"], s["t1"]] for w in s["written"].split()]
        lines, cur, chunk = [], "", []
        for w, a, b in ws:
            if len(cur) + len(w) + 1 > maxc and cur:
                lines.append(cur); cur = ""
                if len(lines) == 2:
                    cues.append((chunk[0][1], chunk[-1][2], "\n".join(lines))); lines, chunk = [], []
            cur = (cur + " " + w).strip(); chunk.append((w, a, b))
        if cur: lines.append(cur)
        if lines and chunk: cues.append((chunk[0][1], chunk[-1][2], "\n".join(lines)))
    out = []
    for i, (a, b, txt) in enumerate(cues, 1):
        out.append(f"{i}\n{fmt(a)} --> {fmt(max(b, a + 0.8))}\n{txt}\n")
    return "\n".join(out)


FLAVIO_RX = re.compile(r"\bFlavio(?:\s+Negri)?\b", re.I)


def _fix_text(txt, presenter, end_card=False):
    if end_card and CREDIT_RX.search(txt):
        keep = CREDIT_RX.findall(txt); parts = CREDIT_RX.split(txt); out = ""
        for i, x in enumerate(parts):
            out += FLAVIO_RX.sub(presenter, x) + (keep[i] if i < len(keep) else "")
        return out
    return FLAVIO_RX.sub(presenter, txt)


def _fix_value(v, presenter, end_card):
    if isinstance(v, str): return _fix_text(v, presenter, end_card)
    if isinstance(v, list): return [_fix_value(x, presenter, end_card) for x in v]
    if isinstance(v, dict): return {k: _fix_value(x, presenter, end_card) for k, x in v.items()}
    return v


def name_fix(plan, presenter):
    """Presenter rule (Flavio, 22 Dec 2026 02:29 / 02:34): on screen the presenter is only ever Ada, Mark or Mei, never
    "Flavio" (the end-card author credit is the one allowed mention). On-screen text is AUTO-FIXED to the episode's
    presenter. Returns (fixes, spoken): spoken lists sentences where the AUDIO says "Flavio" (needs re-narration)."""
    fixes, spoken = [], []
    if plan.get("presenter_name") != presenter:
        fixes.append(f"presenter name card/lower third/PiP: {plan.get('presenter_name')!r} -> {presenter}")
        plan["presenter_name"] = presenter
    for s in plan["sentences"]:
        if FLAVIO_RX.search(s["spoken"]):
            spoken.append(s["spoken"][:120]); continue
        if FLAVIO_RX.search(s["written"]):
            old = s["written"]; s["written"] = _fix_text(old, presenter)
            s["words"] = [[_fix_text(w, presenter), a, b] for w, a, b in s.get("words", [])]
            fixes.append(f"caption: {old[:90]!r} -> {s['written'][:90]!r}")
    for sc in plan["scenes"]:
        ec = sc.get("kind") == "end_card"
        for holder in ("attrs", "payload", "carry"):
            d = sc.get(holder)
            if not isinstance(d, dict): continue
            for k, v in list(d.items()):
                if holder == "attrs" and k in NOT_ON_SCREEN: continue
                nv = _fix_value(v, presenter, ec)
                if nv != v:
                    d[k] = nv; fixes.append(f"scene {sc.get('id')} ({sc.get('kind')}) {holder}.{k}: Flavio -> {presenter}")
        for st in sc.get("steps", []):
            if isinstance(st.get("text"), str) and FLAVIO_RX.search(st["text"]):
                st["text"] = _fix_text(st["text"], presenter); fixes.append(f"scene {sc.get('id')} build step text: Flavio -> {presenter}")
    for k in ("title", "series", "next_title"):
        if FLAVIO_RX.search(plan.get(k) or ""):
            plan[k] = _fix_text(plan[k], presenter); fixes.append(f"{k}: Flavio -> {presenter}")
    return fixes, spoken


def name_problems(plan, srt_text):
    """Final check after the auto-fix: anything left fails the job."""
    bad = []
    if plan.get("presenter_name") not in PRESENTERS:
        bad.append(f"presenter_name is {plan.get('presenter_name')!r}, not one of {PRESENTERS}")
    rx = re.compile(r"flavio", re.I)
    for s in plan["sentences"]:
        if rx.search(s["written"]) or rx.search(s["spoken"]): bad.append(f"caption: {s['written'][:90]}")
    for ln in srt_text.splitlines():
        if rx.search(ln): bad.append(f"SRT: {ln[:90]}")
    for sc in plan["scenes"]:
        for k, v in list(sc.get("attrs", {}).items()) + [("payload", sc.get("payload")), ("carry", sc.get("carry"))]:
            if k in NOT_ON_SCREEN or v in (None, "", {}): continue
            txt = json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v
            if sc.get("kind") == "end_card": txt = CREDIT_RX.sub("", txt)
            if rx.search(txt): bad.append(f"scene {sc.get('id')} ({sc.get('kind')}) {k}: {txt[:90]}")
    for k in ("title", "series", "next_title"):
        if rx.search(plan.get(k) or ""): bad.append(f"{k}: {plan.get(k)}")
    return bad


def meta(key, fm, h1, src):
    epdir = os.path.join(ROOT, "episodes", key)
    title = fm.get("episode_title") or (h1 if h1 and "scene-cue" not in h1.lower() else "") or fm.get("title") or key
    title = re.sub(r"\s*[:—-]\s*scene[- ]cues?.*$", "", str(title), flags=re.I)
    nxt = fm.get("next") or ""
    if not nxt:
        mm = re.search(r'end_card [^\]]*?\bnext="(?:Next:\s*)?([^"]+)"', src) or \
            re.search(r'end_card [^\]]*?\bpointers="Next:\s*([^";]+)', src)
        nxt = mm.group(1).strip() if mm else ""
    series = str(fm.get("series") or "")
    if not series:
        ms = re.search(r"\*\*Series:\*\*\s*(.+?)(?:\.\s|\.?\s*$)", src, re.M)
        series = ms.group(1).strip() if ms else ""
    if not series:
        try:
            series = json.load(open(os.path.join(epdir, "episode.json"), encoding="utf-8")).get("playlist") or ""
        except (OSError, ValueError):
            pass
    theme = "maximo"
    try:
        theme = json.load(open(os.path.join(epdir, "episode.json"), encoding="utf-8")).get("theme") or theme
    except (OSError, ValueError):
        pass
    return title, series, nxt, theme


# ------------------------------------------------------------------ main
def engine_shim(argv):
    """Run renderer/v3/engine with v4 compatibility patches (renderer files are not changed here):
    Matrix scenes accept payload rows written as lists ([label, cell, ...]) as well as dicts."""
    sys.path.insert(0, ROOT)
    from renderer.v3 import scenes as S, engine as E
    orig = S.Matrix.setup

    def setup(self):
        rows = self.p.get("rows") if isinstance(self.p, dict) else None
        if rows and any(not isinstance(r, dict) for r in rows):
            cols = [str(c) for c in (self.p.get("columns") or [])]
            fixed = []
            for r in rows:
                if isinstance(r, dict): fixed.append(r); continue
                if not isinstance(r, (list, tuple)): fixed.append({"row": str(r)}); continue
                r = [str(x) for x in r]
                cc = cols[1:] if len(cols) == len(r) else cols[:max(0, len(r) - 1)]
                d = {"row": r[0] if r else ""}; d.update(dict(zip(cc, r[1:]))); fixed.append(d)
            self.p = dict(self.p, rows=fixed)
            r0 = next((r for r in rows if isinstance(r, (list, tuple))), None)
            if r0 is not None and len(cols) == len(r0): self.p["columns"] = cols[1:]
        return orig(self)
    S.Matrix.setup = setup
    # zero-size marks (first frame of a pop-in) divide by zero in gfx.check_mark / cross_mark: skip them
    from renderer.v3 import gfx as G, slides as SL, kit as KT
    for fn in ("check_mark", "cross_mark"):
        f0 = getattr(G, fn, None)
        if not f0: continue
        def guard(cr, cx, cy, s_, *aa, _f=f0, **kk):
            if not s_ or s_ <= 0.01: return None
            return _f(cr, cx, cy, s_, *aa, **kk)
        for mod in (G, S, SL, KT):
            if getattr(mod, fn, None) is f0: setattr(mod, fn, guard)
    # any other drawing error on one frame: log it, show the frame without that scene's drawing, keep rendering
    orig_draw = E.Film.draw_scene
    seen = set()

    def draw_scene(self, cr, o, t):
        try:
            cr.save(); orig_draw(self, cr, o, t); cr.restore()
        except Exception as e:  # noqa: BLE001
            try: cr.restore()
            except Exception: pass
            k = (str(o.sc.get("id") or o._idx), type(e).__name__)   # o.id is not always hashable
            if k not in seen:
                seen.add(k); msg = f"draw error in scene {o.sc.get('id')} ({type(o).__name__}) at {t:.2f}s: {type(e).__name__}: {e}"
                print("V4-DRAW-ERROR " + msg, flush=True)
                if os.environ.get("V4_DRAW_ERRORS"): open(os.environ["V4_DRAW_ERRORS"], "a").write(msg + "\n")
            gfx_bg = getattr(o, "bg", None)
            try:
                if gfx_bg: gfx_bg(cr, t)
            except Exception: pass
    E.Film.draw_scene = draw_scene
    sys.argv = ["renderer.v3.engine"] + argv
    E.main()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--key", required=True); ap.add_argument("--audio-dir", default=""); ap.add_argument("--media-dir", default="")
    ap.add_argument("--out", default="out"); ap.add_argument("--work", default="")
    ap.add_argument("--jobs", type=int, default=os.cpu_count() or 2); ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--to", type=float, default=None, help="render only the first N seconds (tests)")
    ap.add_argument("--silent", action="store_true", help="placeholder audio (plumbing test; never for previews)")
    a = ap.parse_args()
    key = a.key; K = key_name(key) + "_v4"
    try:   # the published name must be a version of the episode's own name (episode.json), e.g. NT01_v4, EVOM_Ep01_v4
        K = re.sub(r"_v[\d.]+$", "", json.load(open(os.path.join(ROOT, "episodes", key, "episode.json"), encoding="utf-8"))["name"]) + "_v4"
    except (OSError, ValueError, KeyError):
        pass
    epdir = os.path.join(ROOT, "episodes", key); cues = os.path.join(epdir, "v4", "scenecues.md")
    work = os.path.abspath(a.work or os.path.join(ROOT, "work_v4", key)); os.makedirs(work, exist_ok=True)
    out = os.path.abspath(a.out); os.makedirs(out, exist_ok=True)
    gate = {"episode": key, "name": K, "file": K + ".mp4", "pass": False, "renarrate": False, "name_fixes": [], "gate_pass": None, "length_ok": None, "names_ok": None,
            "problems": [], "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}

    def finish(code):
        gate["finished"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        json.dump(gate, open(os.path.join(out, "gate.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print(json.dumps({k: gate[k] for k in ("episode", "pass", "gate_pass", "length_ok", "names_ok", "problems")}, indent=1))
        sys.exit(code)

    fm, h1, src = front(cues)
    secs, _ = load(cues)
    say = [it[2] for s in secs for it in s["items"] if it[0] == "say"]
    narr_md = os.path.join(epdir, "v4", "narration.md")
    narr = open(narr_md, encoding="utf-8").read() if os.path.exists(narr_md) else ""
    m = re.search(r"\bI'm (Ada|Mark|Mei|Flavio)\b", " ".join(say)) or re.search(r"\bI'm (Ada|Mark|Mei|Flavio)\b", narr)
    presenter = m.group(1) if m else None
    if presenter not in PRESENTERS:
        gate["names_ok"] = False; gate["problems"].append(f"presenter from narration is {presenter!r}: must be Ada, Mark or Mei")
        finish(1)
    gate["presenter"] = presenter
    title, series, nxt, theme = meta(key, fm, h1, src)
    gate.update({"title": title, "series": series, "next": nxt})

    # sentences exactly as the plan builder will split them
    sents = [x for t in say for x in re.split(SENT_RX, t.strip()) if x]
    narration = os.path.join(work, "narration.wav")
    if a.silent:
        files = placeholder_audio(sents, os.path.join(work, "ph"))
        gate["problems"].append("placeholder audio (plumbing test)")
    else:
        files = sorted([f for f in glob.glob(os.path.join(a.audio_dir, "**", "*"), recursive=True) if f.lower().endswith(AUDIO_EXT)],
                       key=lambda f: natkey(os.path.relpath(f, a.audio_dir)))
        if not files:
            gate["problems"].append(f"no narration audio in {a.audio_dir!r}"); finish(1)
        # tools/v4_narration.py synth writes narration_parts.json (part order) + azure_usage.json (parts_ok / parts)
        pj = glob.glob(os.path.join(a.audio_dir, "**", "narration_parts.json"), recursive=True)
        if pj:
            order = [x.get("mp3") for x in json.load(open(pj[0], encoding="utf-8")).get("parts", [])]
            byname = {os.path.basename(f): f for f in files}
            missing = [m for m in order if m and m not in byname]
            if missing:
                gate["problems"].append(f"narration incomplete: missing {missing}"); finish(1)
            files = [byname[m] for m in order if m] + [f for f in files if os.path.basename(f) not in order]
        uj = glob.glob(os.path.join(a.audio_dir, "**", "azure_usage.json"), recursive=True)
        if uj:
            u = json.load(open(uj[0], encoding="utf-8"))
            if u.get("parts_ok", 0) < u.get("parts", 0):
                gate["problems"].append(f"narration incomplete: {u.get('parts_ok')}/{u.get('parts')} parts"); finish(1)
    print(f"{key}: presenter {presenter}; {len(files)} audio file(s); {len(sents)} sentences; title {title!r}; next {nxt!r}")
    total = join_audio(files, narration, os.path.join(work, "audio"))
    sil = silences(narration)
    durs = align(sents, total, sil)
    ids = [f"s{i:04d}" for i in range(len(sents))]
    tmp_ep = os.path.join(work, "series", key); os.makedirs(os.path.join(tmp_ep, "source"), exist_ok=True)
    json.dump({"title": title, "theme": theme, "presenter_name": presenter}, open(os.path.join(tmp_ep, "episode.json"), "w"), indent=1)
    json.dump(dict(zip(ids, sents)), open(os.path.join(tmp_ep, "source", "spoken_sections.json"), "w", encoding="utf-8"), indent=0, ensure_ascii=False)
    tim = os.path.join(work, "timings_measured.json"); json.dump(dict(zip(ids, [round(d, 3) for d in durs])), open(tim, "w"), indent=0)
    plan = os.path.join(work, "plan.json")
    sh([sys.executable, os.path.join(ROOT, "tools", "cues_v3_plan.py"), tmp_ep, "--cues", cues, "--timings", tim,
        "--parts", narration, "--nparts", "1", "--presenter", presenter, "--series", series, "--next", nxt,
        "--out", plan, "--audio-out", os.path.join(work, "narration_plan.wav")])
    P = json.load(open(plan, encoding="utf-8"))
    fixes, spoken = name_fix(P, presenter)            # presenter from the narration, never from old episode fields
    gate["name_fixes"] = fixes
    if spoken:
        gate["names_ok"] = False; gate["renarrate"] = True
        gate["problems"] += ["the narration AUDIO says 'Flavio' (re-narrate this episode after the text fix): " + x for x in spoken[:10]]
        finish(1)
    json.dump(P, open(plan, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    gate["aligned"] = P.get("aligned"); gate["narration_s"] = round(total, 1)

    srt_text = srt(P)
    bad = name_problems(P, srt_text)
    gate["names_ok"] = not bad
    if bad:
        gate["problems"] += ["presenter-name rule: " + b for b in bad[:20]]; finish(1)
    open(os.path.join(out, K + ".srt"), "w", encoding="utf-8").write(srt_text)

    # render (media installed only for the render, the repo manifest is restored afterwards)
    backup, nmedia, mine = install_media(a.media_dir, key)
    gate["media_files"] = nmedia; gate["media_for_episode"] = mine
    shots = os.path.join(tmp_ep, "v3", "shots.json")
    mp4 = os.path.join(out, K + ".mp4")
    try:
        cmd = [sys.executable, os.path.abspath(__file__), "--engine", "--plan", plan, "--out", mp4, "--jobs", str(a.jobs),
               "--height", str(a.height), "--shots", shots, "--work", os.path.join(work, "render")]
        if a.to: cmd += ["--to", str(a.to)]
        errf = os.path.join(work, "draw_errors.txt")
        if os.path.exists(errf): os.remove(errf)
        sh(cmd, cwd=ROOT, env=dict(os.environ, V4_DRAW_ERRORS=errf))
        if os.path.exists(errf):
            errs = sorted(set(open(errf).read().splitlines()))
            gate["draw_errors"] = errs[:30]; gate["problems"].append(f"{len(errs)} scene drawing error(s), frames kept without that drawing")
    finally:
        restore_media(backup)
    length = dur(mp4); full = P["duration"] + 3.0
    gate["video_s"] = round(length, 1); gate["full_length_s"] = round(full, 1)
    gate["length_ok"] = full <= MAX_LEN
    if not gate["length_ok"]: gate["problems"].append(f"length {full / 60:.1f} min is over the 15:00 cap")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "gate_v3.py"), shots, "--json", "--series-dir", os.path.join(work, "series")],
                       capture_output=True, text=True)
    try:
        g = json.loads(r.stdout)
        gate["gate_pass"] = bool(g["pass"]); gate["checks"] = g["checks"]; gate["counts"] = g["counts"]
        gate["gate_fails"] = [c[0] for c in g["checks"] if c[3] == "FAIL"]
    except (ValueError, KeyError):
        gate["gate_pass"] = False; gate["problems"].append("gate_v3 did not run: " + (r.stderr or r.stdout)[-400:])
    gate["pass"] = bool(gate["gate_pass"] and gate["length_ok"] and gate["names_ok"])
    sp = os.environ.get("GITHUB_STEP_SUMMARY")
    if sp:
        with open(sp, "a") as f:
            f.write(f"### {K}\n\n{'PASS' if gate['pass'] else 'FAIL'} · presenter {presenter} · {length / 60:.1f} min · "
                    f"media {mine} own / {nmedia} library · gate fails: {', '.join(gate.get('gate_fails') or []) or 'none'}\n\n")
    finish(0)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--engine":
        engine_shim(sys.argv[2:])
    else:
        main()
