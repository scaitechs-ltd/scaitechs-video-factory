#!/usr/bin/env python3
"""Scene-cue script v3.x -> v3 engine plan (plan.json), keeping EVERY cue key (21 Dec 2026).

The older converters (tools/mas92_v3_from_scenecues.py, tools/cues_v3.py, episodes/_series/series_v3.py) reduce each
cue to title/cards/flow/check/code. This one passes the whole cue through (photo, broll, kw, motion, beats, pip,
slot, lower_third, sfx, hold, chapter wipes, challenger, illustrative, payload data ...) and times every scene,
build step and word against the recorded narration, so renderer/v3 can draw what the cue actually asks for.

  python3 tools/cues_v3_plan.py episodes/mas92_ep00 --cues episodes/mas92_ep00/source/MAS92_Ep00_SceneCues_v3.1.md \
      --timings timings_measured.json --parts "episodes/mas92_ep00/audio/MAS92_Ep00_Narration_v3.1_part{n}.mp3" \
      --cut 2:0:3.70 --drop "I'm {PRESENTER_NAME}, an AI-generated presenter." --next "Moving IBM Maximo 7.6.1.2 from ORACLE to DB2" \
      --out work/plan.json --audio-out work/narration.wav

--cut P:A:B removes seconds A..B of narration part P (e.g. a self-introduction line) and --drop removes the same
words from the plan, so captions, kinetic words and scene cuts stay in sync with the edited audio.
"""
import argparse, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "episodes", "_series"))
from mas92_v3_from_scenecues import load, tokenise  # noqa: E402  (same cue parser as the production converter)
from series_mas92_v3 import written  # noqa: E402

PRESENTER_RX = re.compile(r"\{PRESENTER_NAME\}")


def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).strip())


def silences(path, noise="-45dB", mind=0.22):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", f"silencedetect=n={noise}:d={mind}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    return list(zip(st, en))


def build_audio(parts_fmt, nparts, cuts, out):
    """Concatenate narration parts, removing the cut spans. Returns (total, [(part, offset_in_out, removed_at, removed_len)])."""
    tmp = out + ".parts"; os.makedirs(tmp, exist_ok=True); files = []; edits = []; t = 0.0
    for n in range(1, nparts + 1):
        f = parts_fmt.format(n=n); d = dur(f)
        o = os.path.join(tmp, f"p{n}.wav")
        cut = [c for c in cuts if c[0] == n]
        if cut:
            _, a, b = cut[0]
            flt = f"aselect='not(between(t,{a},{b}))',asetpts=N/SR/TB"
            subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", f, "-af", flt, "-ar", "48000", "-ac", "2", o])
            edits.append((n, t + a, b - a))
        else:
            subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", f, "-ar", "48000", "-ac", "2", o])
        files.append(o); t += dur(o)
    lst = out + ".txt"; open(lst, "w").write("".join(f"file '{os.path.abspath(f)}'\n" for f in files))
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])
    return dur(out), edits


def norm(w):
    return re.sub(r"[^a-z0-9{}_]", "", w.lower())


def weight(w):
    return len(w) + 1 + 3 * len(re.findall(r"\d", w))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("epdir"); ap.add_argument("--cues", required=True); ap.add_argument("--timings", required=True)
    ap.add_argument("--parts", required=True); ap.add_argument("--nparts", type=int, default=0)
    ap.add_argument("--cut", action="append", default=[]); ap.add_argument("--drop", action="append", default=[])
    ap.add_argument("--next", default=""); ap.add_argument("--presenter", default=None); ap.add_argument("--series", default="")
    ap.add_argument("--out", required=True); ap.add_argument("--audio-out", required=True)
    a = ap.parse_args()

    ep = json.load(open(os.path.join(a.epdir, "episode.json"), encoding="utf-8"))
    if a.presenter: ep["presenter_name"] = a.presenter
    spoken = json.load(open(os.path.join(a.epdir, "source", "spoken_sections.json"), encoding="utf-8"))
    timings = json.load(open(a.timings, encoding="utf-8"))
    sec_ids = [k for k in spoken if not k.startswith("_") and k in timings]
    nparts = a.nparts or len([1 for n in range(1, 20) if os.path.exists(a.parts.format(n=n))])
    cuts = [tuple(float(x) if i else int(x) for i, x in enumerate(c.split(":"))) for c in a.cut]
    total, edits = build_audio(a.parts, nparts, cuts, a.audio_out)

    # section start times (measured timings minus removed spans)
    drops = [norm(w) for d in a.drop for w in d.split()]
    t, sec_t = 0.0, {}
    for k in sec_ids:
        d = float(timings[k])
        txt = spoken[k]
        for dtext in a.drop:
            if dtext in txt:
                d -= sum(e[2] for e in edits)
                txt = txt.replace(dtext, "").strip()
        spoken[k] = txt
        sec_t[k] = (t, d); t += d
    sil = [s for s in silences(a.audio_out) if s[1] - s[0] >= 0.22]

    # ---- spoken word stream timed per section: sentences snapped to pauses, words by weight
    words = []          # dict(w, t0, t1, sec)
    sentences = []      # dict(spoken, written, t0, t1, sec)
    for k in sec_ids:
        s0, d = sec_t[k]
        sents = [x for x in re.split(r"(?<=[.!?:;])\s+", spoken[k].strip()) if x]
        if not sents: continue
        wts = [sum(weight(w) for w in x.split()) for x in sents]; tot = sum(wts)
        lead, tail = 0.12, 0.35
        span = max(0.5, d - lead - tail)
        bounds = [s0 + lead]; acc = 0
        for wt in wts[:-1]:
            acc += wt; est = s0 + lead + span * acc / tot
            near = [(abs((x0 + x1) / 2 - est), x0, x1) for x0, x1 in sil if s0 < x0 < s0 + d and abs((x0 + x1) / 2 - est) < 1.4]
            bounds.append(min(near)[2] - 0.05 if near else est)
        bounds.append(s0 + d - tail)
        for i, x in enumerate(sents):
            a0, a1 = bounds[i], bounds[i + 1]
            # the sentence's voice ends at the pause before the next one
            ends = [x0 for x0, x1 in sil if a0 + 0.3 < x0 <= a1 + 0.05]
            v1 = max(ends) if ends and i < len(sents) - 1 else a1
            ws = x.split(); wt = [weight(w) for w in ws]; tw = sum(wt); c = a0
            for w, ww in zip(ws, wt):
                e = c + (v1 - a0) * ww / tw
                words.append({"w": w, "t0": round(c, 3), "t1": round(e, 3), "sec": k}); c = e
            wr = written(PRESENTER_RX.sub(ep.get("presenter_name", "Mark"), x))
            wws = wr.split(); wwt = [weight(w) for w in wws]; tt = sum(wwt); c = a0; wtimes = []
            for w, ww in zip(wws, wwt):
                e = c + (v1 - a0) * ww / tt; wtimes.append([w, round(c, 3), round(e, 3)]); c = e
            sentences.append({"spoken": x, "written": wr, "t0": round(a0, 3), "t1": round(v1, 3), "sec": k, "words": wtimes})

    # ---- cue stream: scenes + steps anchored on the first word after them
    secs, payload = load(a.cues)
    stream = []   # ('cue', dict) | ('w', word)
    sec_titles = []
    for s in secs:
        sec_titles.append((s["num"], s["title"]))
        stream.append(("section", {"num": s["num"], "title": s["title"]}))
        for it in s["items"]:
            if it[0] == "cue": stream.append(("cue", it[1]))
            else:
                txt = tokenise(it[2])
                for dtext in a.drop:
                    txt = txt.replace(dtext, "")
                for w in txt.split(): stream.append(("w", w))
    cw = [x[1] for x in stream if x[0] == "w"]
    ok = [norm(x) for x in cw] == [norm(x["w"]) for x in words]
    if not ok:
        print(f"note: cue narration ({len(cw)} words) differs from spoken_sections ({len(words)} words); mapping by position")
    scenes, cur_sec, wi, pending = [], None, 0, []
    for kind, v in stream:
        if kind == "section":
            cur_sec = v; continue
        if kind == "cue":
            if v["_type"] == "+":
                pending.append({"text": v.get("text"), "motion": v.get("motion"), "step": v.get("step")})
                scenes[-1].setdefault("steps", []).append(pending[-1]) if scenes else None
                continue
            sc = {"id": v.get("id", f"X{len(scenes)}"), "code": v["_type"], "kind": v["_kind"],
                  "chapter": cur_sec["title"], "chapter_num": cur_sec["num"],
                  "attrs": {k: x for k, x in v.items() if not k.startswith("_")}, "w0": None, "steps": []}
            sc["payload"] = payload.get(sc["id"]) or {}
            if v.get("family"): sc["family"] = v["family"]      # drawn | photo | slide (director honours it)
            if v.get("query"): sc["query"] = v["query"]         # media-library search for the photo family
            scenes.append(sc); pending = []
            continue
        j = min(wi, len(words) - 1)
        if scenes and scenes[-1]["w0"] is None: scenes[-1]["w0"] = j
        for st in pending:
            st.setdefault("w", j)
        pending = []
        if scenes: scenes[-1]["w1"] = j
        wi += 1
    # times
    for i, sc in enumerate(scenes):
        if sc["w0"] is not None:
            sc["t0"] = round(max(0.0, words[sc["w0"]]["t0"] - 0.15), 3) if sc["w0"] else 0.0
        for st in sc["steps"]:
            st["t"] = round(words[st["w"]]["t0"] - 0.1, 3) if "w" in st else None
    # scenes without words: chapter wipes sit on the next scene's start; others (dropped lines) hand their attrs on
    timed = []
    carry = {}
    for i, sc in enumerate(scenes):
        if sc["w0"] is None:
            nxt = next((s for s in scenes[i + 1:] if s["w0"] is not None), None)
            if sc["kind"] == "chapter_wipe":
                sc["t0"] = nxt["t0"] if nxt else total; sc["t1"] = sc["t0"]; timed.append(sc); continue
            if sc["kind"] == "end_card":
                sc["t0"] = total; timed.append(sc); continue
            carry = {k: v for k, v in sc["attrs"].items() if k in ("lower_third", "slot", "pip")}
            carry["_from"] = sc["id"]
            print(f"note: {sc['id']} ({sc['kind']}) has no narration after the edit; its {sorted(carry)} move to the next scene")
            continue
        if carry:
            sc["carry"] = carry; carry = {}
        timed.append(sc)
    content = [s for s in timed if s["kind"] != "chapter_wipe"]
    for i, sc in enumerate(content):
        nxt = content[i + 1]["t0"] if i + 1 < len(content) else total
        sc["t1"] = round(max(sc["t0"] + 0.5, nxt), 3)
        sc["text_spoken"] = " ".join(words[k]["w"] for k in range(sc["w0"], (sc.get("w1") or sc["w0"]) + 1)) if sc["w0"] is not None else ""
        sc.pop("w0", None); sc.pop("w1", None)
    for sc in timed:
        sc.pop("w0", None); sc.pop("w1", None)
        for st in sc.get("steps", []): st.pop("w", None)
    chapters = []
    for s in timed:
        if s["kind"] == "chapter_wipe":
            chapters.append({"num": s["chapter_num"], "title": s["attrs"].get("text") or s["chapter"], "t0": s["t0"]})
    plan = {"episode": os.path.basename(os.path.normpath(a.epdir)), "title": ep.get("title", ""), "theme": ep.get("theme", "maximo"),
            "series": a.series, "next_title": a.next, "presenter_name": ep.get("presenter_name", "Mark"),
            "duration": round(total, 3), "audio": os.path.abspath(a.audio_out), "edits": edits,
            "sections": [{"id": k, "t0": round(sec_t[k][0], 3), "dur": round(sec_t[k][1], 3)} for k in sec_ids],
            "chapters": chapters, "scenes": timed, "sentences": sentences, "aligned": ok,
            "source": {"cues": os.path.relpath(a.cues, os.path.join(HERE, "..")), "timings": os.path.basename(a.timings)}}
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump(plan, open(a.out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    kinds = {}
    for s in timed: kinds[s["kind"]] = kinds.get(s["kind"], 0) + 1
    print(f"plan -> {a.out}: {len(timed)} scenes, {len(chapters)} chapters, {total:.1f}s, aligned={ok}; kinds {kinds}")


if __name__ == "__main__":
    main()
