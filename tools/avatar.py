#!/usr/bin/env python3
"""AI presenter helper for reels (v1.0, 13 Dec 2026).

face     python3 tools/avatar.py face M3
         Makes, once per house presenter, a photoreal portrait of an invented person (not any real person) with the
         Gemini API (key from GEMINI_API_KEY) and saves assets/presenters/<code>_face_v1.png. An existing file is kept,
         so each presenter keeps the same face across all reels.
segments python3 tools/avatar.py segments episodes/mas92_ep01 work/
         Cuts the reel narration into the presenter segments (hook, title, why, cta, as in reel.json "avatar"),
         writes work/seg_<k>.wav and work/segments.json [{kind, t0, t1, wav}] on the reel's timeline.
assemble python3 tools/avatar.py assemble episodes/mas92_ep01 work/
         Joins the animated segments into episodes/<ep>/reel/presenter.mp4, full reel length, with the still face
         between segments (never shown: the renderer draws the presenter only inside the segments).
"""
import base64, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "renderer"))

PROMPT = ("Photorealistic head-and-shoulders portrait of an invented {sex} British IT solution architect in their "
          "forties, not resembling any real or famous person. Front-facing, looking straight at the camera, mouth closed, "
          "relaxed friendly expression, neutral studio background in soft dark blue, soft natural key light, sharp focus, "
          "smart-casual shirt, no glasses, no jewellery, no text, no logo, square framing with the face centred and "
          "filling about 45 percent of the frame.")


def presenter_code(code, series=None):
    """Turn "auto" (or nothing) into the series' presenter code from tools/voices.json, as tools/tts.py does.
    13 Dec 2026: reels with presenter "auto" failed here with KeyError 'auto'."""
    data = json.load(open(os.path.join(ROOT, "tools", "voices.json")))
    if code and code != "auto" and code in data.get("presenters", {}):
        return code
    return data.get("series", {}).get(series or "", "M3")


def face(code):
    code = presenter_code(code)
    out = os.path.join(ROOT, "assets", "presenters", f"{code}_face_v1.png")
    if os.path.exists(out):
        print(f"{code}: face already exists, kept ({out})"); return out
    sex = json.load(open(os.path.join(ROOT, "tools", "voices.json")))["presenters"][code]["sex"]
    import requests
    key = os.environ["GEMINI_API_KEY"]; prompt = PROMPT.format(sex=sex)
    base = "https://generativelanguage.googleapis.com/v1beta/models/"
    tries = [
        ("gemini-2.5-flash-image:generateContent",
         {"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"responseModalities": ["IMAGE"]}}),
        ("imagen-4.0-fast-generate-001:predict",
         {"instances": [{"prompt": prompt}], "parameters": {"sampleCount": 1, "aspectRatio": "1:1"}}),
        ("imagen-4.0-generate-001:predict",
         {"instances": [{"prompt": prompt}], "parameters": {"sampleCount": 1, "aspectRatio": "1:1"}}),
    ]
    for path, body in tries:
        r = requests.post(base + path, params={"key": key}, json=body, timeout=180)
        if not r.ok:
            print(f"{path.split(':')[0]}: HTTP {r.status_code} {r.text[:200]}"); continue
        j = r.json(); b64 = None
        for c in j.get("candidates", []):
            for p in c.get("content", {}).get("parts", []):
                if p.get("inlineData", {}).get("data"):
                    b64 = p["inlineData"]["data"]
        if not b64 and j.get("predictions"):
            b64 = j["predictions"][0].get("bytesBase64Encoded")
        if b64:
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "wb").write(base64.b64decode(b64))
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out, "-vf", "scale=768:768", out + ".png"], check=True)
            os.replace(out + ".png", out)
            print(f"{code}: face made with {path.split(':')[0]} -> {out}"); return out
    raise SystemExit("No image model answered: the face could not be made (see the HTTP errors above).")


def segments(ep, work):
    import reel
    data, timeline, audio, atempo, total = reel.build_timeline(ep, silent=False)
    want = data.get("avatar", {}).get("segments", ["hook", "title", "why", "cta"])
    os.makedirs(work, exist_ok=True); segs = []
    # merge touching scenes (hook+title, why+cta) into one clip each, so the head motion is continuous
    for kind, _, t0, t1, _ in timeline:
        if kind not in want: continue
        if kind == "cta": t1 = min(t1, total - 0.5)
        if segs and abs(segs[-1]["t1"] - t0) < 0.05:
            segs[-1]["t1"] = t1; segs[-1]["kind"] += "+" + kind
        else:
            segs.append({"kind": kind, "t0": t0, "t1": t1})
    for k, s in enumerate(segs):
        s["wav"] = os.path.join(work, f"seg_{k}.wav")
        af = (f"atempo={atempo:.4f}," if atempo else "") + "apad"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", audio, "-af", af, "-ss", f"{s['t0']:.3f}",
                        "-to", f"{s['t1']:.3f}", "-ac", "1", "-ar", "16000", s["wav"]], check=True)
    json.dump({"total": total, "segments": segs}, open(os.path.join(work, "segments.json"), "w"), indent=1)
    print(f"{ep}: {len(segs)} presenter segments, {sum(s['t1'] - s['t0'] for s in segs):.1f}s of {total:.1f}s")


def assemble(ep, work):
    import reel
    data = json.load(open(os.path.join(ep, "reel", "reel.json"), encoding="utf-8"))
    face_png = os.path.join(ROOT, "assets", "presenters", f"{presenter_code(data.get('presenter'), data.get('series') or os.path.basename(os.path.normpath(ep)).split('_ep')[0].upper())}_face_v1.png")
    meta = json.load(open(os.path.join(work, "segments.json")))
    parts, t = [], 0.0
    lst = os.path.join(work, "concat.txt")
    def still(d, name):
        p = os.path.join(work, name)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", face_png, "-t", f"{d:.3f}",
                        "-vf", "scale=512:512,fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", p], check=True)
        return p
    for k, s in enumerate(meta["segments"]):
        if s["t0"] - t > 0.02: parts.append(still(s["t0"] - t, f"gap_{k}.mp4"))
        clip = os.path.join(work, f"seg_{k}.mp4")
        fixed = os.path.join(work, f"segfix_{k}.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", clip, "-an", "-vf",
                        "scale=512:512,fps=30,format=yuv420p,tpad=stop_mode=clone:stop_duration=2",
                        "-t", f"{s['t1'] - s['t0']:.3f}", "-c:v", "libx264", "-preset", "veryfast", fixed], check=True)
        parts.append(fixed); t = s["t1"]
    if meta["total"] - t > 0.02: parts.append(still(meta["total"] - t, "gap_end.mp4"))
    open(lst, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    out = os.path.join(ep, "reel", "presenter.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], check=True)
    print(f"{ep}: {out}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "face": face(sys.argv[2])
    elif cmd == "segments": segments(sys.argv[2].rstrip("/"), sys.argv[3])
    elif cmd == "assemble": assemble(sys.argv[2].rstrip("/"), sys.argv[3])
    else: raise SystemExit(__doc__)
