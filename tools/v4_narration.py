#!/usr/bin/env python3
"""SCAITECHS Academy v4 narration (22 Dec 2026, Flavio's go at 02:26 CET): English previews only, nothing published.

Source:  episodes/<key>/v4/narration.md  (## Part N sections, **SPEAKER:** lines; header lines before the first part
         and the closing "Total ..." line are notes, never spoken).
Output:  episodes/<key>/v4/ssml/<PREFIX>_Narration_v4_part<n>.ssml  (final Azure documents: voices, house lexicon and
         the presenter's configured "azure_rate" already applied, so the synth step posts them as they are)
         episodes/<key>/v4/narration_parts.json

Voices (tools/voices.json, unchanged): ADA en-GB-OliviaNeural, MARK en-GB-OllieMultilingualNeural, MEI en-GB-BellaNeural,
each with its configured azure_rate (the current speed, nothing faster). NARRATION lines = the presenter's voice.
CHALLENGER lines = one neutral voice, en-GB-ThomasNeural (no rate change).

Hard rules checked by `build` (the build FAILS for the episode, nothing is written for it):
  - "Flavio" never spoken (case-insensitive), in any part;
  - the self-introduction says "I'm <presenter>" for the episode's presenter, and never another presenter's name;
  - every part builds as well-formed XML, under Azure's 50 voice elements and ~10 minutes of audio per request.

usage:
  python3 tools/v4_narration.py build [keys...]      auto-fix any "Flavio" in narration.md (logged in docs/rewrite_v4/flavio_fixes.md),
                                                     then write SSML + narration_parts.json (all episodes by default)
  python3 tools/v4_narration.py check [keys...]      validate only (no writes)
  python3 tools/v4_narration.py chars [keys...]      JSON {key: characters} of the committed SSML (what Azure is sent)
  python3 tools/v4_narration.py synth <key> <outdir> [--budget N]   post each part to Azure (AZURE_SPEECH_KEY/REGION)
"""
import glob, json, os, re, sys, time, urllib.error, urllib.request
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import tts  # noqa: E402  (house lexicon, meter, voice check)

CHALLENGER_VOICE = "en-GB-ThomasNeural"
BRAND_SAY = "Sky Tecks"
PRESENTERS = ("ADA", "MARK", "MEI")
WPM = 150
MAX_PART_WORDS = 1350          # ~9.3 min at 145 wpm; Azure real-time synthesis stops at 10 minutes per request
SPK = re.compile(r"^\*\*\s*\[?([A-Za-z]+)\]?\s*:\s*\*\*\s*(.*)$")
PART = re.compile(r"^##\s+Part\s+(\d+)\b(.*)$", re.I)


def cast():
    return json.load(open(os.path.join(ROOT, "tools", "voices.json"), encoding="utf-8"))["presenters"]


def keys_on_disk():
    return sorted(os.path.basename(os.path.dirname(os.path.dirname(p)))
                  for p in glob.glob(os.path.join(ROOT, "episodes", "*", "v4", "narration.md")))


# ---------------------------------------------------------------- parsing
def parse(md):
    """-> (meta_text, presenter or None, parts=[{n,title,target,blocks=[(speaker, [paragraphs], section_break)]}])"""
    lines = md.splitlines()
    meta, parts, cur, spk, new_section = [], [], None, None, False
    for raw in lines:
        s = raw.strip()
        m = PART.match(s)
        if m:
            tw = re.search(r"(\d[\d,]*)\s*(?:spoken\s+)?words", s)
            cur = {"n": int(m.group(1)), "title": re.sub(r"^[\s:—–-]+", "", m.group(2)).strip(),
                   "target": int(tw.group(1).replace(",", "")) if tw else None, "blocks": []}
            parts.append(cur); spk = None; new_section = False
            continue
        if cur is None:
            meta.append(raw); continue
        if not s:
            continue
        if s.startswith("#"):                       # ### section headings: a longer pause, never spoken
            new_section = True; continue
        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", s) or re.match(r"^\**\s*total\b", s, re.I):
            spk = "__END__"; continue               # closing notes: nothing after this in the part is spoken
        if spk == "__END__":
            continue
        m = SPK.match(s)
        if m:
            spk = m.group(1).upper(); text = m.group(2).strip()
            cur["blocks"].append([spk, [text] if text else [], new_section]); new_section = False
            continue
        if s.startswith(">") or (s.startswith("[") and s.endswith("]")) or (s.startswith("(") and s.endswith(")")):
            continue                                 # stage directions / notes
        if spk is None or not cur["blocks"]:
            raise ValueError(f"part {cur['n']}: unlabelled line before any speaker: {s[:80]!r}")
        cur["blocks"][-1][1].append(s)               # continuation paragraph of the current speaker
    meta_t = "\n".join(meta)
    pm = re.search(r"[Pp]resenter\s*[:\s]\s*\**\s*(Ada|Mark|Mei)\b", meta_t)
    return meta_t, (pm.group(1).upper() if pm else None), parts


def clean(t):
    t = re.sub(r"\*\*?|`|__", "", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)   # markdown links -> text
    return re.sub(r"\s+", " ", t).strip()


# ---------------------------------------------------------------- pronunciations (house rules + episode notes)
HANDLED = {"SCAITECHS", "DB2", "SERVER", "SQL", "CAFM", "MRI", "ORACLE"}


HOUSE_FORMS = {"ora2pg": "ora two P G", "SFG20": "S F G twenty", "PPM": "P P M", "BIRT": "birt", "IOPS": "eye ops", "PM": "P M",
               "PMs": "P Ms"}   # house defaults (from the v4 notes); an episode's own note wins


def episode_forms(meta):
    """Acronym = "spoken" pairs from the episode's own pronunciation notes (e.g. PPM, BIRT, SFG20, IOPS)."""
    out = dict(HOUSE_FORMS)
    for k, v in re.findall(r"\b([A-Z][A-Z0-9]{1,7})\s*(?:=|as)\s*[\"']([^\"']+)[\"']", meta):
        if k not in HANDLED:
            out[k] = v
    for k, v in re.findall(r"\b([A-Z][A-Z0-9]{1,7})\s+[\"']([a-z][^\"']*)[\"']", meta):   # 'IOPS "eye ops"'
        if k not in HANDLED:
            out.setdefault(k, v)
    return out


def speak(text, forms):
    """Escaped SSML text with <sub> substitutions; tts.lexicon adds the IT phonemes and the brand later."""
    t = escape(clean(text))
    subs = []

    def sub(alias):
        return lambda m: (subs.append(f'<sub alias="{alias}">{m.group(0)}</sub>'), f"\x00{len(subs) - 1}\x00")[1]
    t = re.sub(r"\bPL/SQL\b", sub("P L sequel"), t)
    t = re.sub(r"\bSQL\s+SERVER\b|\bSql\s+Server\b|\bsql\s+server\b", sub("sequel server"), t)   # "SQL Server" left to the lexicon phoneme
    t = re.sub(r"\bSQL\b(?!\s+Server)", sub("sequel"), t)
    t = re.sub(r"\bCAFM\b", sub("CAF M"), t)
    t = re.sub(r"\bCAF-M\b", sub("CAF M"), t)
    t = re.sub(r"\b(\d+(?:\.\d+)+)\.x\b", lambda m: sub(m.group(1))(m), t)            # 7.6.1.x -> "7.6.1"
    for k, v in forms.items():
        t = re.sub(r"\b" + re.escape(k) + r"\b", sub(escape(v)), t)
    return re.sub(r"\x00(\d+)\x00", lambda m: subs[int(m.group(1))], t)


# ---------------------------------------------------------------- building
def voice_for(spk, presenter):
    if spk in ("CHALLENGER",):
        return "challenger"
    if spk in ("NARRATION", "NARRATOR", "VO") or spk == presenter:
        return "presenter"
    raise ValueError(f"speaker {spk!r} is neither the presenter {presenter}, NARRATION nor CHALLENGER")


def build_episode(key):
    d = os.path.join(ROOT, "episodes", key)
    md = open(os.path.join(d, "v4", "narration.md"), encoding="utf-8").read()
    meta, presenter, parts = parse(md)
    errors, warnings = [], []
    labels = [b[0] for p in parts for b in p["blocks"]]
    named = [l for l in labels if l in PRESENTERS]
    if not presenter and named:
        presenter = max(set(named), key=named.count)
    if not presenter:
        presenter = "ADA" if "NARRATION" not in labels else None
        warnings.append(f"presenter not stated, assumed {presenter}")
    if presenter not in PRESENTERS:
        return None, [f"no presenter (Ada, Mark or Mei) found"], warnings
    if set(named) - {presenter}:
        errors.append(f"lines labelled {sorted(set(named) - {presenter})} but presenter is {presenter}")
    pc = cast()[presenter]
    pvoice, rate = pc["azure_voice"], pc.get("azure_rate")
    forms = episode_forms(meta)
    cfg = tts.load_json(os.path.join(d, "episode.json"), {})
    pat = cfg.get("parts") or ""
    stem = os.path.splitext(os.path.basename(pat))[0] if "{n}" in pat else ""
    prefix = re.sub(r"_?(Narration)?_?v[\d.]+_?part\{n\}$|_?part\{n\}$", "", stem) if stem else key.upper()
    prefix = prefix or key.upper()

    spoken_all, out_parts, docs = [], [], {}
    for p in parts:
        if not p["blocks"]:
            errors.append(f"part {p['n']} has no spoken lines"); continue
        groups = []                                   # [voice_kind, [xml paragraphs]]
        words = 0
        for spk, paras, sect in p["blocks"]:
            try:
                kind = voice_for(spk, presenter)
            except ValueError as e:
                errors.append(f"part {p['n']}: {e}"); continue
            for i, para in enumerate(paras):
                spoken_all.append(clean(para)); words += len(clean(para).split())
                x = speak(para, forms)
                if kind == "presenter" and rate:
                    x = f'<prosody rate="{rate}">{x}</prosody>'
                x = (f'<break time="700ms"/>' if sect and i == 0 and groups else "") + f"<p>{x}</p>"
                if groups and groups[-1][0] == kind:
                    groups[-1][1].append(x)
                else:
                    groups.append([kind, [x]])
        body = []
        for gi, (kind, xs) in enumerate(groups):
            v = pvoice if kind == "presenter" else CHALLENGER_VOICE
            lead = '<mstts:silence type="Leading-exact" value="400ms"/>' if gi == 0 else ""
            tail = '<break time="500ms"/>' if gi < len(groups) - 1 else '<break time="600ms"/>'
            body.append(f'<voice name="{v}">{lead}\n' + '\n<break time="350ms"/>'.join(xs) + f"\n{tail}</voice>")
        doc = ('<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" '
               'xmlns:mstts="http://www.w3.org/2001/mstts" xml:lang="en-GB">\n' + "\n".join(body) + "\n</speak>\n")
        doc = tts.lexicon(doc, BRAND_SAY)
        try:
            ET.fromstring(doc)
        except ET.ParseError as e:
            errors.append(f"part {p['n']}: SSML does not parse: {e}")
        if len(groups) > 50:
            errors.append(f"part {p['n']}: {len(groups)} voice elements (Azure allows 50)")
        if words > MAX_PART_WORDS:
            errors.append(f"part {p['n']}: {words} words, over one Azure request (~10 min)")
        if len(doc.encode()) > 60000:
            errors.append(f"part {p['n']}: SSML {len(doc.encode())} bytes (Azure limit 64 KB)")
        if p["target"] and abs(words - p["target"]) > max(8, 0.1 * p["target"]):
            warnings.append(f"part {p['n']}: {words} words vs {p['target']} stated")
        name = f"{prefix}_Narration_v4_part{p['n']}"
        docs[name + ".ssml"] = doc
        out_parts.append({"n": p["n"], "title": p["title"], "ssml": f"v4/ssml/{name}.ssml", "mp3": f"{name}.mp3",
                          "words": words, "target_words": p["target"], "characters": len(doc),
                          "voices": sorted(set(re.findall(r'<voice name="([^"]+)"', doc))),
                          "challenger_lines": sum(1 for b in p["blocks"] if b[0] == "CHALLENGER")})
    full = " ".join(spoken_all)
    if re.search(r"flavio", full, re.I) or any(re.search(r"flavio", x, re.I) for x in docs.values()):
        errors.append('"Flavio" is spoken (hard rule: never)')
    intro = re.findall(r"\b(?:I'm|I am|I’m)\s+(Ada|Mark|Mei)\b", full)
    if not intro:
        errors.append(f"no self-introduction \"I'm {presenter.title()}\"")
    elif any(n.upper() != presenter for n in intro):
        errors.append(f"self-introduction names {sorted(set(intro))}, presenter is {presenter.title()}")
    ns = [p["n"] for p in parts]
    if ns != list(range(1, len(ns) + 1)):
        errors.append(f"parts numbered {ns}")
    st = re.search(r"(?:Spoken words|Words|Total)\**:?\**\s*:?\s*(\d[\d,]*)", meta + "\n" + md[-400:])
    total_words = sum(p["words"] for p in out_parts)
    target = int(st.group(1).replace(",", "")) if st else None
    if target and abs(total_words - target) > max(15, 0.05 * target):
        warnings.append(f"{total_words} spoken words vs {target} stated")
    info = {"key": key, "presenter": presenter.title(), "presenter_voice": pvoice, "presenter_rate": rate,
            "challenger_voice": CHALLENGER_VOICE, "brand_say": BRAND_SAY, "lexicon": tts.LEXICON_VERSION,
            "source": "v4/narration.md", "total_words": total_words, "target_words": target,
            "minutes_at_150wpm": round(total_words / WPM, 2), "total_characters": sum(len(x) for x in docs.values()),
            "parts": out_parts, "warnings": warnings,
            "note": "Previews only, nothing published. Generated by tools/v4_narration.py; do not edit the SSML by hand."}
    return (info, docs), errors, warnings


# ---------------------------------------------------------------- Flavio auto-fix (22 Dec 2026 02:34 CET, Flavio)
def fix_flavio(key):
    """Rewrite every "Flavio" in episodes/<key>/v4/narration.md: spoken lines get the episode's presenter
    ("I'm Flavio, ..." -> "I'm Mark, ..."), note lines say "the owner". Returns [(line_no, before, after)]."""
    path = os.path.join(ROOT, "episodes", key, "v4", "narration.md")
    md = open(path, encoding="utf-8").read()
    if not re.search(r"flavio", md, re.I):
        return []
    meta, presenter, parts = parse(md)
    named = [b[0] for p in parts for b in p["blocks"] if b[0] in PRESENTERS]
    presenter = (presenter or (max(set(named), key=named.count) if named else "ADA")).title()
    lines, fixes, in_parts = md.split("\n"), [], False
    for i, line in enumerate(lines):
        if PART.match(line.strip()):
            in_parts = True
        if not re.search(r"flavio", line, re.I):
            continue
        new = line
        if in_parts and not line.strip().startswith("#"):
            new = re.sub(r"\b(I'm|I am|I’m|my name is|this is)\s+Flavio(\s+Negri)?\b", rf"\1 {presenter}", new, flags=re.I)
            new = re.sub(r"\bFlavio(\s+Negri)?\b", presenter, new, flags=re.I)
        else:
            new = re.sub(r"\b(?:confirmed|approved|chosen|picked) by Flavio\b",
                         lambda m: m.group(0).rsplit(" ", 1)[0] + " the owner", new, flags=re.I)
            new = re.sub(r"\bFlavio(\s+Negri)?\b", "the owner", new, flags=re.I)
        if new != line:
            fixes.append((i + 1, line, new)); lines[i] = new
    open(path, "w", encoding="utf-8").write("\n".join(lines))
    return fixes


def log_fixes(all_fixes):
    if not all_fixes:
        return
    d = os.path.join(ROOT, "docs", "rewrite_v4"); os.makedirs(d, exist_ok=True)
    p = os.path.join(d, "flavio_fixes.md")
    head = "" if os.path.exists(p) else ("# Flavio fixes in v4 narration\n\nHard rule (22 Dec 2026): the name Flavio is never "
                                         "spoken or shown as presenter; presenters are Ada, Mark and Mei. Each fix below was made by "
                                         "tools/v4_narration.py (spoken lines -> the episode's presenter; notes -> \"the owner\"), "
                                         "then the SSML was rebuilt; an episode is re-narrated only when its spoken text changed (note-only fixes change no audio).\n")
    from datetime import datetime, timezone
    with open(p, "a", encoding="utf-8") as f:
        f.write(head + f"\n## {datetime.now(timezone.utc).strftime('%Y-%m-%d %H-%M')} UTC\n\n")
        for key, fx in all_fixes.items():
            for n, a, b in fx:
                f.write(f"- `episodes/{key}/v4/narration.md` line {n}\n  - before: {a.strip()}\n  - after: {b.strip()}\n")


def cmd_build(keys, write):
    if write:
        fixed = {k: f for k in keys for f in [fix_flavio(k)] if f}
        log_fixes(fixed)
        for k, f in fixed.items():
            print(f"FIXED {k}: {len(f)} Flavio line(s) rewritten (see docs/rewrite_v4/flavio_fixes.md)")
    bad, tot_w, tot_c = 0, 0, 0
    for k in keys:
        try:
            res, errors, warnings = build_episode(k)
        except Exception as e:  # noqa: BLE001
            res, errors, warnings = None, [f"{type(e).__name__}: {e}"], []
        if errors or res is None:
            bad += 1
            print(f"FAIL {k}: " + "; ".join(errors)); continue
        info, docs = res
        tot_w += info["total_words"]; tot_c += info["total_characters"]
        print(f"ok   {k}: {info['presenter']:<4} {len(docs)} parts, {info['total_words']} words "
              f"({info['minutes_at_150wpm']} min), {info['total_characters']:,} chars"
              + (f"  [warn: {'; '.join(warnings)}]" if warnings else ""))
        if write:
            sd = os.path.join(ROOT, "episodes", k, "v4", "ssml")
            os.makedirs(sd, exist_ok=True)
            for f in glob.glob(os.path.join(sd, "*.ssml")):
                if os.path.basename(f) not in docs:
                    os.unlink(f)
            for n, doc in docs.items():
                open(os.path.join(sd, n), "w", encoding="utf-8").write(doc)
            json.dump(info, open(os.path.join(ROOT, "episodes", k, "v4", "narration_parts.json"), "w", encoding="utf-8"),
                      indent=1, ensure_ascii=False)
    print(f"{len(keys) - bad} built, {bad} failed; {tot_w:,} words, {tot_c:,} characters for Azure")
    return 1 if bad else 0


def committed_chars(key):
    return sum(len(open(f, encoding="utf-8").read())
               for f in glob.glob(os.path.join(ROOT, "episodes", key, "v4", "ssml", "*.ssml")))


# ---------------------------------------------------------------- synthesis (workflow)
def post(doc, key_, region):
    url = f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1"
    req = urllib.request.Request(url, data=doc.encode("utf-8"), method="POST", headers={
        "Ocp-Apim-Subscription-Key": key_, "Content-Type": "application/ssml+xml",
        "X-Microsoft-OutputFormat": "audio-48khz-192kbitrate-mono-mp3", "User-Agent": "scaitechs-video-factory"})
    # 22 Dec 2026 first run: 7 of 69 jobs failed on HTTP 429 throttling and "Connection reset by peer" while reading
    # the audio (20 jobs in parallel); every transient error is now retried with a longer, jittered back-off.
    import random
    for attempt in range(8):
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                data = r.read()
            if len(data) < 2000:
                raise ConnectionError(f"Azure returned only {len(data)} bytes")
            return data
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:300]
            if e.code in (408, 429, 500, 502, 503, 504) and attempt < 7:
                w = 30 * (attempt + 1) + random.randint(0, 20)
                print(f"  HTTP {e.code}, retry in {w}s", flush=True); time.sleep(w); continue
            raise SystemExit(f"Azure TTS failed with HTTP {e.code}: {msg}")
        except (urllib.error.URLError, OSError, TimeoutError, ConnectionError, __import__("http.client").client.HTTPException) as e:
            if attempt < 7:
                w = 30 * (attempt + 1) + random.randint(0, 20)
                print(f"  {type(e).__name__}: {e}; retry in {w}s", flush=True); time.sleep(w); continue
            raise SystemExit(f"Azure TTS unreachable: {e}")


CHUNK_WORDS = 300


def chunks(doc):
    """22 Dec 2026: long parts (about 4.5 minutes of audio) made Azure reset the connection after ~4 minutes in run
    50950023432, so a part over CHUNK_WORDS words is sent as several smaller documents, split between paragraphs
    (each keeps its voice and prosody); the MP3s (same CBR format) are joined in order into the part's file."""
    m = re.match(r"(<speak\b[^>]*>)(.*)(</speak>\s*)$", doc, flags=re.S)
    if not m or len(re.sub(r"<[^>]+>", " ", doc).split()) <= CHUNK_WORDS:
        return [doc]
    head, inner, tail = m.groups()
    out, cur, words = [], [], 0
    for vm in re.finditer(r'(<voice name="[^"]+">)(.*?)(</voice>)', inner, flags=re.S):
        vopen, body, vclose = vm.groups()
        for para in re.findall(r"(?:<break[^>]*/>\s*)?<p>.*?</p>", body, flags=re.S):
            w = len(re.sub(r"<[^>]+>", " ", para).split())
            if cur and words + w > CHUNK_WORDS:
                out.append(cur); cur, words = [], 0
            if cur and cur[-1][0] == vopen:
                cur[-1][1].append(para)
            else:
                cur.append([vopen, [para]])
            words += w
    if cur:
        out.append(cur)
    docs = [head + "\n".join(v + "\n".join(ps) + '<break time="300ms"/></voice>' for v, ps in c) + "\n" + tail for c in out]
    for d in docs:
        ET.fromstring(d)
    return docs


def cmd_synth(key, outdir, budget):
    k, region = os.environ.get("AZURE_SPEECH_KEY"), os.environ.get("AZURE_SPEECH_REGION")
    if not k or not region:
        raise SystemExit("AZURE_SPEECH_KEY / AZURE_SPEECH_REGION are not set")
    info = json.load(open(os.path.join(ROOT, "episodes", key, "v4", "narration_parts.json"), encoding="utf-8"))
    os.makedirs(outdir, exist_ok=True)
    sent, ok = 0, 0
    usage_path = os.path.join(outdir, "azure_usage.json")
    for p in info["parts"]:
        doc = open(os.path.join(ROOT, "episodes", key, p["ssml"]), encoding="utf-8").read()
        if re.search(r"flavio", doc, re.I):
            raise SystemExit(f"{p['ssml']}: contains Flavio, refused")
        if budget is not None and sent + len(doc) > budget:
            print(f"::error::{key}: budget of {budget} characters reached, part {p['n']} not sent (cap honoured)")
            break
        data = b"".join(post(c, k, region) for c in chunks(doc))
        sent += len(doc); ok += 1
        open(os.path.join(outdir, p["mp3"]), "wb").write(data)
        json.dump({"key": key, "characters_sent": sent, "parts_ok": ok, "parts": len(info["parts"])},
                  open(usage_path, "w"), indent=1)
        print(f"ok {p['mp3']} ({len(data) // 1024} KB, {len(doc)} chars)", flush=True)
    json.dump({"key": key, "characters_sent": sent, "parts_ok": ok, "parts": len(info["parts"])},
              open(usage_path, "w"), indent=1)
    import shutil
    shutil.copy(os.path.join(ROOT, "episodes", key, "v4", "narration_parts.json"), outdir)
    print(f"{key}: {ok}/{len(info['parts'])} parts, {sent} characters sent")
    return 0 if ok == len(info["parts"]) else 1


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); return 0
    cmd, rest = a[0], a[1:]
    if cmd in ("build", "check"):
        return cmd_build(rest or keys_on_disk(), cmd == "build")
    if cmd == "chars":
        print(json.dumps({k: committed_chars(k) for k in (rest or keys_on_disk())})); return 0
    if cmd == "synth":
        budget = None
        if "--budget" in rest:
            i = rest.index("--budget"); budget = int(rest[i + 1]); rest = rest[:i] + rest[i + 2:]
        return cmd_synth(rest[0], rest[1], budget)
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main())
