#!/usr/bin/env python3
"""Pronunciation gate v2 (13 Dec 2026, after Flavio found "go leave", a badly read "Db2" and "Agile" in published videos).

Checks the CURRENT narration of each episode (episode.json "parts") before anything can be published:
  1. Phoneme check (Kokoro parts, deterministic): every IT dictionary term in the SSML (tools/tts.py IT_TERMS) must
     appear in the phonemes Kokoro actually spoke (audio/<part>.phonemes.txt) with the dictionary phonemes.
     Azure parts get the dictionary as <phoneme> markup, which Azure honours; they are covered by step 2.
  2. Listening check (faster-whisper, whole narration, word timestamps): red-flag mis-hearings anywhere
     ("go leave", "dib two", the company name spelled out...), no company name in the first 15 s,
     company name heard as "Sky Tecks" where the script says it.
  3. Similarity of what was heard to what the script says, per part (warning only: numbers and acronyms differ).
Result per episode version in status/listen_check.json: {"gate": "PASS"|"FAIL", "findings": [...]} .
Publishing (tools/publish_web.py, tools/pipeline_status.py) requires gate PASS for the exact name and version.

usage: python3 tools/listen_check.py ep_folder [ep_folder ...]      (folders under episodes/)
       python3 tools/listen_check.py --no-whisper ep_folder ...      (phoneme check only)
"""
import datetime, difflib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import tts  # noqa: E402

OUT = os.path.join(ROOT, "status", "listen_check.json")
GATE_VERSION = "2.0"

# Heard text that must never occur (lower-case, after normalising). Each: (regex, message)
RED_FLAGS = [
    (r"\bgo[- ]?leave\b", 'go-live read as "go leave"'),
    (r"\bgo[- ]?liv\b", 'go-live read as "go liv"'),
    (r"\bdib ?(two|2)\b", 'DB2 read as "dib two"'),
    (r"\bdeb ?(two|2)\b", 'DB2 read as "deb two"'),
    (r"\bs\.? ?c\.? ?a\.? ?i\.? ?t", "company name spelled letter by letter"),
    (r"\bscai[- ]?techs?\b", 'company name read as written, not "Sky Tecks"'),
    (r"\bsky[- ]?techs\b", 'company name with a trailing "s"'),
    (r"\bmaxi ?mow\b", "Maximo misread"),
    (r"\bcaff ?m\b|\bc a f m\b", "CAFM spelled out instead of \"caff-em\""),
]
# Kokoro phoneme fragments that betray a wrong reading even if the dictionary failed to apply.
# 13 Dec 2026: the broad "leave" pattern also matched real words such as "leave" and "leaving" (false FAILs);
# go-live is now checked only through the dictionary phoneme count above and the "go leave" listening flag.
BAD_PHONEMES = []


def norm(t):
    t = t.lower().replace("&", " and ")
    t = re.sub(r"[^a-z0-9' ]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def expected_text(ssml_path):
    """What the narration should say, aliases applied, as plain words."""
    segs = tts.ssml_segments(ssml_path)
    t = " ".join(s for s, _ in segs if s)
    t = re.sub(r"\[([^\]]+)\]\(/[^)]*/\)", r"\1", t)   # misaki inline phonemes -> the word
    return t


def ssml_terms(ssml_path):
    """IT dictionary terms present in the spoken SSML, with the Kokoro phonemes expected for each."""
    t = re.sub(r"<!--.*?-->", "", open(ssml_path, encoding="utf-8").read(), flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    out = []
    for rx, ipa, kph in tts.IT_TERMS:
        n = len(re.findall(rx, t))
        if n:
            out.append({"term": rx, "count": n, "kokoro": kph})
    return out


_model = None


def heard(mp3):
    global _model
    if _model is None:
        from faster_whisper import WhisperModel
        _model = WhisperModel(os.environ.get("LISTEN_MODEL", "base.en"), device="cpu", compute_type="int8")
    # no prompt: a prompt would bias the model towards the right word and hide a mispronunciation
    segs, _ = _model.transcribe(mp3, beam_size=1, word_timestamps=True, condition_on_previous_text=False)
    words = []
    for s in segs:
        for w in (s.words or []):
            words.append((w.start, w.word))
    return words


def ts(sec):
    return f"{int(sec // 60):02d}:{sec % 60:04.1f}"


def check_episode(folder, use_whisper=True):
    ep = os.path.join(ROOT, "episodes", folder)
    cfg = json.load(open(os.path.join(ep, "episode.json"), encoding="utf-8"))
    pat = cfg["parts"]
    hashes = tts.load_json(os.path.join(ep, "audio", ".tts_hashes.json"), {})
    findings, warnings, parts = [], [], []
    offset = 0.0
    n = 1
    while os.path.exists(os.path.join(ep, pat.format(n=n))):
        mp3 = os.path.join(ep, pat.format(n=n))
        stem = os.path.splitext(os.path.basename(mp3))[0]
        ssml = os.path.join(ep, "ssml", stem + ".ssml")
        engine = hashes.get(os.path.basename(mp3), {}).get("engine", "")
        info = {"part": n, "engine": engine}
        # 1. phonemes (Kokoro)
        phf = os.path.splitext(mp3)[0] + ".phonemes.txt"
        if engine.startswith("kokoro") and os.path.exists(ssml):
            if not os.path.exists(phf):
                warnings.append({"part": n, "issue": "no phoneme log (recorded before the gate existed); listening check only"})
            else:
                ph = open(phf, encoding="utf-8").read()
                for term in ssml_terms(ssml):
                    got = ph.count(term["kokoro"].replace(" ", "")) + ph.count(term["kokoro"])
                    if got < term["count"]:
                        findings.append({"part": n, "at": "", "issue": f"dictionary term {term['term']} spoken {term['count']}x, "
                                         f"expected phonemes /{term['kokoro']}/ found {got}x"})
                for rx, msg in BAD_PHONEMES:
                    if re.search(rx, ph):
                        findings.append({"part": n, "at": "", "issue": msg + " (phoneme log)"})
        # 2. listening
        if use_whisper:
            words = heard(mp3)
            text = norm(" ".join(w for _, w in words))
            joined = [(st, norm(w)) for st, w in words]
            for rx, msg in RED_FLAGS:
                for m in re.finditer(rx, text):
                    # timestamp of the word where the match starts
                    pos = len(text[:m.start()].split())
                    at = joined[min(pos, len(joined) - 1)][0] + offset if joined else offset
                    findings.append({"part": n, "at": ts(at), "issue": msg, "heard": m.group(0)})
            if n == 1:
                first = " ".join(w for st, w in joined if st < 15)
                if re.search(r"\b(sky|scai)", first):
                    findings.append({"part": 1, "at": "00:00", "issue": "company name spoken in the first 15 s", "heard": first[:80]})
            if os.path.exists(ssml):
                exp = norm(expected_text(ssml))
                if "sky teck" in exp and not re.search(r"sky[- ]?te(c|k)", text):
                    # speech-to-text spells the brand many ways (Skytech, Sky Tech, Scitech); a miss here is a warning, not a FAIL.
                    # Spelled-out or "SCAITECHS"-as-written readings are still blocked by RED_FLAGS.
                    warnings.append({"part": n, "issue": 'company name not recognised as "Sky Tecks" by speech-to-text; listen to this part'})
                ratio = difflib.SequenceMatcher(None, exp.split(), text.split()).ratio()
                info["similarity"] = round(ratio, 3)
                if ratio < 0.80:
                    warnings.append({"part": n, "issue": f"heard text differs from the script (similarity {ratio:.2f}); listen to this part"})
            info["heard_start"] = text[:160]
            if words:
                offset += words[-1][0] + 1.0
        parts.append(info)
        n += 1
    if n == 1:
        findings.append({"part": 0, "at": "", "issue": "no narration found for episode.json parts"})
    return cfg["name"], {
        "checked_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "gate_version": GATE_VERSION, "whisper": bool(use_whisper),
        "gate": "PASS" if not findings else "FAIL", "pass": not findings,
        "findings": findings, "warnings": warnings, "parts": parts}


def main():
    args = sys.argv[1:]
    use_whisper = "--no-whisper" not in args
    folders = [a.strip("/").split("/")[-1] for a in args if not a.startswith("--")]
    res = tts.load_json(OUT, {})
    rc = 0
    for f in folders:
        name, r = check_episode(f, use_whisper)
        res[name] = r
        print(f"{name}: {r['gate']}" + "".join(f"\n  - part {x['part']} {x['at']} {x['issue']}" for x in r["findings"]))
        if r["gate"] != "PASS":
            rc = 1
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as s:
            s.write("## Pronunciation gate\n\n" + "".join(f"- {f}: **{res.get(json.load(open(os.path.join(ROOT,'episodes',f,'episode.json')))['name'],{}).get('gate')}**\n" for f in folders))
    return rc


def gate_pass(name):
    """True only if the exact episode name+version passed the current pronunciation gate."""
    r = tts.load_json(OUT, {}).get(name, {})
    return r.get("gate") == "PASS" and r.get("gate_version") == GATE_VERSION and r.get("whisper", False)


if __name__ == "__main__":
    sys.exit(main())
