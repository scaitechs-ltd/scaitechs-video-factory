#!/usr/bin/env python3
"""Azure narration of every episode of the Azure presenters (21 Dec 2026 20:28 CET, Flavio: use the Azure credit
before it expires on 29 Dec 2026; Gemini voices Kore, Charon and Aoede retired).

The list of items is .github/triggers/azure_narrate_all.txt (one per line, '#' starts a comment): an episode folder
under episodes/, or <folder>/short and <folder>/reel. .github/workflows/azure_narrate_all.yml runs one matrix job per
item: tools/tts.py <folder> --force (Azure only), commit, then a preview render uploaded as an artifact.

usage:
  python3 tools/azure_all.py --totals            episodes, parts and characters per presenter (what a full run sends)
  python3 tools/azure_all.py --write-list        rewrite the trigger file from the episodes on disk
  python3 tools/azure_all.py --matrix            JSON for the workflow matrix: [{"item":..., "id":..., "kind":...}]
  python3 tools/azure_all.py --voices            every Azure voice the listed items use (one per line)
  python3 tools/azure_all.py --add-usage N       add N characters to this month's meter (status/tts_usage.json)
"""
import argparse, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import tts  # noqa: E402

LIST = os.path.join(ROOT, ".github", "triggers", "azure_narrate_all.txt")
ORDER = ["MARK", "MEI", "ADA"]


def cast():
    return json.load(open(tts.VOICES, encoding="utf-8"))


def azure_presenter(cfg, c):
    code = tts.resolve_presenter(cfg.get("presenter"), c)
    p = c.get("presenters", {}).get(code, {})
    return code if p.get("engine") == "azure" and p.get("azure_voice") else None


def discover():
    c, out = cast(), []
    for f in sorted(glob.glob(os.path.join(ROOT, "episodes", "*", "episode.json")) +
                    glob.glob(os.path.join(ROOT, "episodes", "*", "*", "episode.json"))):
        cfg = json.load(open(f, encoding="utf-8"))
        code = azure_presenter(cfg, c)
        if code:
            out.append((code, os.path.relpath(os.path.dirname(f), os.path.join(ROOT, "episodes")).replace(os.sep, "/")))
    out.sort(key=lambda x: (ORDER.index(x[0]) if x[0] in ORDER else 9, x[1]))
    return out


def read_list():
    items = []
    for line in open(LIST, encoding="utf-8"):
        line = line.split("#", 1)[0].strip().strip("/")
        if line and line not in items:
            items.append(line)
    return items


def info(item):
    """(presenter, parts, characters, voices) for one item, the way tts.py would record it in English."""
    d = os.path.join(ROOT, "episodes", item)
    cfg = json.load(open(os.path.join(d, "episode.json"), encoding="utf-8"))
    c = cast()
    code = azure_presenter(cfg, c)
    tts.apply_episode_settings(cfg)
    tts.AZURE_SPEAKERS.clear()
    tts.AZURE_SPEAKERS.update({k: v for k, v in (c.get("azure_speakers") or {}).items() if not k.startswith("_")})
    tts.AZURE_SPEAKERS.update(cfg.get("azure_speakers") or {})
    files = tts.current_parts(d, sorted(glob.glob(os.path.join(d, "ssml", "*.ssml"))), cfg)
    voice = c["presenters"][code]["azure_voice"] if code else None
    chars, voices = 0, set()
    for f in files:
        chars += len(tts.spoken(f))
        if voice:
            voices.update(re.findall(r'<voice name="([^"]+)"', tts.azure_ssml(f, voice)))
    return code, len(files), chars, voices


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--totals", action="store_true"); ap.add_argument("--write-list", action="store_true")
    ap.add_argument("--matrix", action="store_true"); ap.add_argument("--voices", action="store_true")
    ap.add_argument("--add-usage", type=int)
    a = ap.parse_args()
    if a.add_usage is not None:
        if a.add_usage > 0:
            tts.add_azure_usage(a.add_usage)
        print(f"meter {tts.azure_period()}: {tts.azure_used()} characters"); return
    if a.write_list:
        head = [l for l in open(LIST, encoding="utf-8") if l.startswith("#")] if os.path.exists(LIST) else []
        body, last = [], None
        for code, item in discover():
            if code != last:
                v = cast()["presenters"][code]["azure_voice"]
                body.append(f"\n# --- {code} ({v})\n"); last = code
            body.append(item + "\n")
        open(LIST, "w", encoding="utf-8").write("".join(head) + "".join(body))
        print(f"{LIST}: {len(discover())} items"); return
    items = read_list()
    if a.matrix:
        print(json.dumps([{"item": i, "id": i.replace("/", "-"),
                           "kind": i.split("/", 1)[1] if "/" in i else "long"} for i in items])); return
    if a.voices:
        vs = set()
        for i in items:
            vs |= info(i)[3]
        print("\n".join(sorted(vs))); return
    if a.totals:
        per = {}
        for i in items:
            code, parts, chars, _ = info(i)
            r = per.setdefault(code, {"items": 0, "long": 0, "parts": 0, "chars": 0})
            r["items"] += 1; r["long"] += "/" not in i; r["parts"] += parts; r["chars"] += chars
        tot = {k: sum(r[k] for r in per.values()) for k in ("items", "long", "parts", "chars")}
        for code, r in per.items():
            print(f"{code:<5} {r['items']:>3} items ({r['long']} long videos, {r['items'] - r['long']} short/reel), "
                  f"{r['parts']:>4} parts, {r['chars']:>9,} characters")
        print(f"TOTAL {tot['items']:>3} items ({tot['long']} long videos), {tot['parts']:>4} parts, {tot['chars']:>9,} characters "
              f"(about GBP {tot['chars'] / 1e6 * 11.6:.0f} at roughly GBP 11.6 per million neural characters)")
        print(f"Azure meter {tts.azure_period()}: {tts.azure_used():,} of {tts.azure_limit():,} characters")
        return
    ap.print_help()


if __name__ == "__main__":
    main()
