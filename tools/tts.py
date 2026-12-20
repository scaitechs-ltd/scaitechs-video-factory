#!/usr/bin/env python3
"""Record narration for an episode, with a free-allowance meter and an unlimited fallback engine.

  python3 tools/tts.py episodes/<episode> [--force] [--engine azure|kokoro|auto] [--dry-run]

Engines (v2, 12 Dec 2026)
  azure   Azure AI Speech, voice en-GB-RyanNeural. Free F0 tier: 0.5 million characters a month.
          Key and region come from the environment only (GitHub secrets AZURE_SPEECH_KEY, AZURE_SPEECH_REGION).
  kokoro  Kokoro-82M (Apache 2.0 open-weight model) run on the GitHub runner itself.
          No account, no key, no monthly limit. Default voice bm_george (British male).
  google  Google Cloud Text-to-Speech, Chirp 3: HD British voices (20 Dec 2026). First 1 million characters a month
          free; metered as "google_chars", capped by GOOGLE_TTS_CAP (default 950000). Key from GOOGLE_TTS_API_KEY.
          Presenters C1 (male) and C2 (female) in tools/voices.json, falling back to Kokoro M3 / F3.
  auto    Azure while the month's metered usage covers the whole episode, then Google (only when GOOGLE_TTS_API_KEY
          is set and its cap covers the whole episode), otherwise Kokoro (default for
          episodes with a "presenter"). Azure uses the voice matching the presenter's sex
          (tools/voices.json "azure_voices": Ryan male, Sonia female).

Which engine an episode uses
  episode.json "engine": "azure" | "kokoro" | "auto"  (default "azure", so published series keep their voice)
  episode.json "presenter": a house presenter code from tools/voices.json (M1, F1, M2, F2: blended voices),
           or "auto" to use the series' presenter (new series take the next code, alternating male/female).
  episode.json "kokoro_voice": alternatively a voice or blend, e.g. "bm_george" or "bm_george:0.6+bm_lewis:0.4"
  episode.json "fallback": true lets an "azure" episode switch to Google (key set, within its cap) or else Kokoro
           when the allowance is used up, keeping the presenter's sex.
  One engine is chosen per episode run, never per part, so voices are never mixed inside a video.

Allowance meter
  status/tts_usage.json keeps the Azure characters sent per calendar month (UTC). The cap used for decisions
  is AZURE_TTS_CAP (default 470000, a safety margin under the 500000 free characters). The F0 tier never bills;
  when it runs out Azure refuses requests, so the meter exists to switch engine before that happens.

Characters are only spent on parts whose spoken text changed:
  audio/.tts_hashes.json records the hash of the spoken SSML (comments ignored), engine and voice behind
  each MP3. A part whose hash, engine and voice match is skipped, even with --force (used by the workflow).
  A part with the same spoken text as another part that already has audio is copied, not recorded.
"""
import argparse, glob, hashlib, json, os, re, shutil, subprocess, sys, tempfile, time
import urllib.request, urllib.error
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
USAGE = os.path.join(ROOT, "status", "tts_usage.json")
AZURE_VOICE = "en-GB-RyanNeural"

# ---------------------------------------------------------------- helpers
# ---------------------------------------------------------------- house pronunciation lexicon (12 Dec 2026, Flavio)
# One rule for every video, applied to the SSML just before synthesis (and in the change hash):
#  - the company name is always said "Sky Tecks", never spelled out: <sub alias="Sky Tecks">SCAITECHS</sub>;
#    web addresses say "Sky Tecks dot com"; Kokoro receives the alias text.
#  - a narration never opens with the company name: a leading spoken "SCAITECHS." is removed (the title slide shows it).
BRAND = "Sky Tecks"  # 20 Dec 2026 (Flavio): final S always pronounced


# IT pronunciation dictionary (13 Dec 2026, Flavio: "Go Leave", "Db2" and "Agile" were read wrongly; narration
# must sound like an IT professional). Each entry: regex on plain narration text -> (IPA for Azure, Kokoro/misaki
# phonemes, British). Applied only to text outside tags, so existing <sub>/<phoneme> markup is left alone.
IT_TERMS = [
    (r"\b[Gg]o[- ][Ll]ive\b", "\u02cc\u0261\u0259\u028a \u02c8la\u026av", "\u0261\u02ccQ l\u02c8Iv"),        # go-live: "go LYVE", never "go leave"
    (r"\b(?:AGILE|Agile|agile)\b", "\u02c8\u00e6d\u0292\u0259l", "\u02c8a\u02a4\u0259l"),           # Agile: "AJ-ul" (Flavio, 13 Dec 2026, option 1)
    (r"\b(?:AZURE|Azure)\b", "\u02c8\u00e6\u0292\u0259", "\u02c8a\u0292\u0259\u0279"),                 # Azure: "AZH-er" (Flavio, 13 Dec 2026, option 1)
    (r"\b(?:ORACLE|Oracle)\b", "\u02c8\u0254\u02d0r\u0259k\u0259l", "\u02c8\u0254\u02d0\u0279\u0259k\u1d4al"),  # Oracle: "OR-uh-kul", long "or" (Flavio, 13 Dec 2026, option 1)
    (r"\b(?:DB2|Db2)\b", "\u02ccdi\u02d0 \u02ccbi\u02d0 \u02c8tu\u02d0", "d\u02cci b\u02cci t\u02c8u"),  # DB2: "dee bee two"
    (r"\bJSON\b", "\u02c8d\u0292e\u026as\u0259n", "\u02a4\u02c8As\u0259n"),                     # "JAY-son"
    (r"\bSaaS\b", "s\u00e6s", "s\u02c8\u00e6s"),                                      # "sass"
    (r"\bOAuth\b", "\u02c8\u0259\u028a\u0254\u02d0\u03b8", "\u02c8Q\u0254\u03b8"),                  # "OH-auth"
    (r"\bYAML\b", "\u02c8j\u00e6m\u0259l", "j\u02c8\u00e6m\u0259l"),                          # "YAM-ul"
    (r"\bGUID\b", "\u02c8\u0261u\u02d0\u026ad", "\u0261\u02c8u\u026ad"),                        # "GOO-id"
    (r"\bSQL (?:Server|SERVER)\b", "\u02c8si\u02d0kw\u0259l \u02c8s\u025c\u02d0v\u0259", "s\u02c8ikw\u0259l s\u02c8\u025cv\u0259"),  # "SEQUEL server"
]
LEXICON_VERSION = "kokoro-lex-5"  # 13 Dec 2026: Azure, Agile, Oracle option 1 chosen by Flavio; 13 Dec 2026: Maximo stressed on the first syllable, PostgreSQL, MIF; 13 Dec 2026: length marks removed from Kokoro phonemes (DB2 was heard as "DB2u")
_KOKORO_PH = {ipa: kph for _, ipa, kph in IT_TERMS}


def it_terms(t):
    """Wrap IT terms found in plain text (between tags) in <phoneme> markup."""
    # unwrap aliases that only spelled the terms out, e.g. <sub alias="D B 2">Db2</sub>
    t = re.sub(r'<sub\s+alias="[^"]*"\s*>\s*((?:DB2|Db2|JSON|SaaS|OAuth|YAML|GUID|SQL Server|SQL SERVER|[Gg]o-[Ll]ive|Agile|Azure|Oracle|ORACLE))\s*</sub>', r"\1", t)
    parts = re.split(r"(<[^>]+>)", t)
    inside = 0
    for i, seg in enumerate(parts):
        if seg.startswith("<"):
            if re.match(r"<(sub|phoneme)\b", seg) and not seg.endswith("/>"):
                inside += 1
            elif re.match(r"</(sub|phoneme)>", seg):
                inside = max(0, inside - 1)
            continue
        if inside or seg.lstrip().startswith("!--"):
            continue
        for rx, ipa, _ in IT_TERMS:
            seg = re.sub(rx, lambda m, ipa=ipa: f'<phoneme alphabet="ipa" ph="{ipa}">{m.group(0)}</phoneme>', seg)
        parts[i] = seg
    return "".join(parts)


def lexicon(t):
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = it_terms(t)
    t = re.sub(r'(<sub\s+alias=")([^"]*)("\s*>)', lambda m: m.group(1) + re.sub(r"(?i)sky[- ]?techs?", BRAND, m.group(2)) + m.group(3), t)
    t = re.sub(r'<sub\s+alias="[^"]*"\s*>\s*SCAITECHS\s*</sub>', f'<sub alias="{BRAND}">SCAITECHS</sub>', t)
    t = re.sub(r'(?<![">\w])SCAITECHS(?![\w<])', f'<sub alias="{BRAND}">SCAITECHS</sub>', t)
    # no company name at the start: drop a leading spoken brand sentence in the first paragraph
    t = re.sub(r'(<voice[^>]*>(?:\s*<mstts:silence[^>]*/>)?(?:\s*<!--.*?-->)?\s*<p>)\s*<sub alias="' + BRAND + r'">SCAITECHS</sub>\s*[.,:]?\s*(?:<break[^>]*/>\s*)?', r'\1', t, count=1, flags=re.S)
    return t


def read_ssml(path):
    return lexicon(open(path, encoding="utf-8").read())


def spoken(path):
    """SSML without XML comments or whitespace differences: what the engine actually reads (after the lexicon)."""
    t = re.sub(r"<!--.*?-->", "", read_ssml(path), flags=re.S)
    return re.sub(r"\s+", " ", t).strip()

def month():
    return datetime.now(timezone.utc).strftime("%Y-%m")

def load_json(p, default):
    try:
        return json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        return default

def save_json(p, data):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(data, open(p, "w", encoding="utf-8"), indent=1, sort_keys=True)

def azure_used():
    return int(load_json(USAGE, {}).get(month(), {}).get("azure_chars", 0))

def add_azure_usage(n):
    data = load_json(USAGE, {})
    m = data.setdefault(month(), {"azure_chars": 0})
    m["azure_chars"] = int(m.get("azure_chars", 0)) + n
    m["updated"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    save_json(USAGE, data)

def current_parts(episode, files, cfg):
    """Keep only SSML files whose MP3 name matches episode.json "parts"; all files if no pattern."""
    pat = cfg.get("parts")
    if not pat or "{n}" not in pat:
        return files
    stem = os.path.splitext(os.path.basename(pat))[0]
    rx = re.compile("^" + re.escape(stem).replace(re.escape("{n}"), r"\d+") + "$")
    keep = [f for f in files if rx.match(os.path.splitext(os.path.basename(f))[0])]
    if not keep:
        raise SystemExit(f"no SSML in {episode}/ssml matches episode.json parts {pat}")
    return keep

# ---------------------------------------------------------------- Azure
def synth_azure(ssml_path, mp3_path, key, region, voice=None):
    url = f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1"
    body = read_ssml(ssml_path).encode("utf-8")
    if voice and voice != AZURE_VOICE:
        body = re.sub(rb'<voice name="[^"]+"', b'<voice name="' + voice.encode() + b'"', body)
    req = urllib.request.Request(url, data=body, method="POST", headers={
        "Ocp-Apim-Subscription-Key": key,
        "Content-Type": "application/ssml+xml",
        "X-Microsoft-OutputFormat": "audio-48khz-192kbitrate-mono-mp3",
        "User-Agent": "scaitechs-video-factory"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                data = r.read()
            if len(data) < 2000:
                raise SystemExit(f"{ssml_path}: Azure returned only {len(data)} bytes")
            open(mp3_path, "wb").write(data)
            ph = os.path.splitext(mp3_path)[0] + ".phonemes.txt"
            if os.path.exists(ph):
                os.unlink(ph)   # Azure honours the <phoneme> markup; no Kokoro phoneme log for this part
            return len(data)
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:300]
            if e.code in (429, 500, 502, 503) and attempt < 3:
                wait = 15 * (attempt + 1); print(f"  HTTP {e.code}, retrying in {wait}s", flush=True); time.sleep(wait); continue
            raise SystemExit(f"{ssml_path}: Azure TTS failed with HTTP {e.code}: {msg}")

# ---------------------------------------------------------------- Kokoro
_PIPE = None
# Azure-style aliases that read badly through Kokoro's phonemiser.
KOKORO_FIX = {"SKY-techs": "Sky Tecks", "Sky techs": "Sky Tecks", "Sky Tecks": "Sky Tecks"}

# Kokoro-only readings, applied to the final spoken text so words inside <sub alias> are covered too (13 Dec 2026:
# Maximo was read "mak-SIM-oh"). (regex, British misaki phonemes)
KOKORO_SAY = [
    (r"\bMaximo\b", "m\u02c8aks\u026amQ"),                     # "MAX-ih-moh"
    (r"\bPostgreSQL\b", "p\u02c8Qst\u0261\u0279\u025bs kj\u02cc"+"u\u02c8\u025bl"),  # "post-gres cue ell"
    (r"\bMIF\b", "m\u02c8\u026af"),                               # "miff"
]


def kokoro_say(text):
    for rx, ph in KOKORO_SAY:
        text = re.sub(r"(?<!\[)" + rx, lambda m, ph=ph: f"[{m.group(0)}](/{ph}/)", text)
    return text


def ssml_segments(path):
    """Turn SSML into [(text, pause_after_seconds)] for an engine without SSML support.
    <sub alias> becomes its alias, <break time> and paragraph ends become pauses, other tags are dropped."""
    t = re.sub(r"<!--.*?-->", "", read_ssml(path), flags=re.S)
    t = re.sub(r'<sub\s+alias="([^"]*)"\s*>.*?</sub>', r"\1", t, flags=re.S)
    # IT dictionary terms go to Kokoro as misaki inline phonemes "[word](/phonemes/)"; other <phoneme> tags keep their text
    t = re.sub(r'<phoneme[^>]*ph="([^"]*)"[^>]*>(.*?)</phoneme>',
               lambda m: f"[{m.group(2)}](/{_KOKORO_PH[m.group(1)]}/)" if m.group(1) in _KOKORO_PH else m.group(2), t, flags=re.S)
    t = re.sub(r"<phoneme[^>]*>(.*?)</phoneme>", r"\1", t, flags=re.S)
    lead = re.search(r'Leading-exact"\s+value="(\d+)ms"', t)
    def brk(m):
        v = m.group(1); ms = float(v[:-2]) if v.endswith("ms") else float(v[:-1]) * 1000
        return f"\u0000{ms / 1000:.3f}\u0000"
    t = re.sub(r'<break\s+time="([\d.]+m?s)"\s*/>', brk, t)
    t = re.sub(r"</p>", "\u00000.450\u0000", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = t.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"').replace("&apos;", "'")
    for a_, b_ in KOKORO_FIX.items():
        t = t.replace(a_, b_)
    bits = t.split("\u0000")
    segs = [("", int(lead.group(1)) / 1000)] if lead else []
    for i in range(0, len(bits), 2):
        text = kokoro_say(re.sub(r"\s+", " ", bits[i]).strip())
        pause = float(bits[i + 1]) if i + 1 < len(bits) else 0.0
        if text:
            segs.append((text, pause))
        elif segs:
            segs[-1] = (segs[-1][0], segs[-1][1] + pause)
        else:
            segs.append(("", pause))
    return segs

VOICES = os.path.join(ROOT, "tools", "voices.json")

def resolve_voice(spec):
    """A presenter code from tools/voices.json (e.g. "M1"), a blend "bm_george:0.6+bm_lewis:0.4",
    or a single Kokoro voice name. Returns ({voice: weight}, speed, label)."""
    cast = load_json(VOICES, {}).get("presenters", {})
    if spec in cast:
        p = cast[spec]; return dict(p["blend"]), float(p.get("speed", 1.0)), spec
    blend = {}
    for part in spec.split("+"):
        name, _, w = part.partition(":")
        blend[name.strip()] = float(w) if w else 1.0
    return blend, 1.0, spec

def presenter_for(cfg):
    """episode.json "presenter": a code, or "auto" = the series' presenter, assigning the next free
    code in the rotation the first time a series is seen (written back to tools/voices.json)."""
    p = cfg.get("presenter")
    if p != "auto":
        return p
    data = load_json(VOICES, {})
    series = cfg.get("series") or cfg.get("name", "default").split("_Ep")[0]
    assigned = data.setdefault("series", {})
    if series not in assigned:
        rot = data.get("rotation", ["M1", "F1"])
        assigned[series] = rot[len(assigned) % len(rot)]
        save_json(VOICES, data)
    return assigned[series]

def synth_kokoro(ssml_path, mp3_path, voice, speed=None):
    global _PIPE
    import numpy as np, soundfile as sf
    if _PIPE is None:
        from kokoro import KPipeline
        _PIPE = KPipeline(lang_code="b", repo_id="hexgrad/Kokoro-82M")  # 'b' = British English
    blend, vspeed, _ = resolve_voice(voice)
    speed = speed or vspeed
    if len(blend) == 1 and abs(list(blend.values())[0] - 1.0) < 1e-9:
        voice = list(blend)[0]
    else:
        total = sum(blend.values())
        voice = sum(_PIPE.load_single_voice(n) * (w / total) for n, w in blend.items())
    sr = 24000
    chunks, phon = [], []
    for text, pause in ssml_segments(ssml_path):
        if text:
            for _, ps, audio in _PIPE(text, voice=voice, speed=speed):
                chunks.append(np.asarray(audio, dtype=np.float32))
                phon.append(ps or "")
        if pause > 0:
            chunks.append(np.zeros(int(sr * pause), dtype=np.float32))
    if not chunks:
        raise SystemExit(f"{ssml_path}: nothing to say")
    wav = tempfile.NamedTemporaryFile(suffix=".wav", delete=False).name
    sf.write(wav, np.concatenate(chunks), sr)
    # Same container as Azure output (48 kHz mono MP3) so the renderer needs no change.
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-ar", "48000", "-ac", "1", "-b:a", "192k", mp3_path], check=True)
    os.unlink(wav)
    # phonemes actually spoken, checked by tools/listen_check.py (pronunciation gate)
    open(os.path.splitext(mp3_path)[0] + ".phonemes.txt", "w", encoding="utf-8").write("\n".join(phon) + "\n")
    return os.path.getsize(mp3_path)

# ---------------------------------------------------------------- Gemini (Google AI Studio key, free tier)
# 13 Dec 2026: engine "gemini" (Flavio wants a more natural, native British narrator under the Google umbrella).
# Uses the existing GEMINI_API_KEY. Free-tier TTS quota is small (reported ~3 requests/minute, ~10 requests/day per
# model), so one request = one narration part, models are tried in order, and when the daily quota runs out the
# whole episode falls back to the presenter's Kokoro blend (parts are recorded to a temp folder first, so engines
# are never mixed inside a video).
GEMINI_TTS_MODELS = [m for m in os.environ.get("GEMINI_TTS_MODELS", "gemini-2.5-flash-preview-tts,gemini-3.1-flash-tts-preview").split(",") if m]
# IT dictionary terms as plain respellings the model reads correctly (keyed by the IPA used in IT_TERMS)
GEMINI_SAY = {
    "\u02cc\u0261\u0259\u028a \u02c8la\u026av": "go-live",
    "\u02c8\u00e6d\u0292a\u026al": "Agile",
    "\u02ccdi\u02d0 \u02ccbi\u02d0 \u02c8tu\u02d0": "D B 2",
    "\u02c8d\u0292e\u026as\u0259n": "JSON",
    "s\u00e6s": "SaaS",
    "\u02c8\u0259\u028a\u0254\u02d0\u03b8": "OAuth",
    "\u02c8j\u00e6m\u0259l": "YAML",
    "\u02c8\u0261u\u02d0\u026ad": "GUID",
    "\u02c8si\u02d0kw\u0259l \u02c8s\u025c\u02d0v\u0259": "Sequel Server",
}
GEMINI_STYLE = (
    "Narrate the transcript below for a professional technology explainer video. Read ONLY the transcript, never these notes.\n"
    "Voice and accent: native British English, standard Southern English (Received Pronunciation), as a calm, confident "
    "senior IT consultant and solution architect explaining to other IT professionals. Natural, unhurried pace, clear "
    "articulation, warm but authoritative, no exaggerated emotion; a short natural pause at each paragraph break.\n"
    "Pronunciation: 'go-live' is said 'go LYVE' (rhymes with 'drive', never 'go leave'); 'Agile' is 'AJ-ile'; "
    "'D B 2' is 'dee bee two'; 'JSON' is 'JAY-son'; 'SaaS' is 'sass'; 'Sky Tecks' is two words, 'sky' and 'tecks'; "
    "'Maximo' is 'MAX-ih-moh'; 'CAFM' is 'CAFF-em'; 'Azure' is 'AZH-er'; other acronyms such as API, REST, SQL, ETL "
    "and SLA are spelled letter by letter.\n\nTRANSCRIPT:\n")


def gemini_text(path):
    """Plain transcript for Gemini: aliases spoken, IT terms respelled, paragraphs kept, other tags dropped."""
    t = re.sub(r"<!--.*?-->", "", read_ssml(path), flags=re.S)
    t = re.sub(r'<sub\s+alias="([^"]*)"\s*>.*?</sub>', r"\1", t, flags=re.S)
    t = re.sub(r'<phoneme[^>]*ph="([^"]*)"[^>]*>(.*?)</phoneme>', lambda m: GEMINI_SAY.get(m.group(1), m.group(2)), t, flags=re.S)
    t = re.sub(r"</p>", "\n\n", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = t.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"').replace("&apos;", "'")
    return "\n\n".join(re.sub(r"[ \t]+", " ", p).strip() for p in t.split("\n\n") if p.strip())


class GeminiQuotaExhausted(Exception):
    pass


_GEMINI_LAST = [0.0]

def synth_gemini(ssml_path, mp3_path, voice):
    """One request per part. Raises GeminiQuotaExhausted when every model's daily quota is used up."""
    import base64
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise GeminiQuotaExhausted("GEMINI_API_KEY not set")
    body = json.dumps({
        "contents": [{"parts": [{"text": GEMINI_STYLE + gemini_text(ssml_path)}]}],
        "generationConfig": {"responseModalities": ["AUDIO"],
                             "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}},
    }).encode("utf-8")
    last_err = ""
    for model in GEMINI_TTS_MODELS:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        for attempt in range(4):
            wait = 21 - (time.time() - _GEMINI_LAST[0])          # free tier: about 3 requests per minute
            if wait > 0: time.sleep(wait)
            _GEMINI_LAST[0] = time.time()
            req = urllib.request.Request(url, data=body, method="POST",
                                         headers={"x-goog-api-key": key, "Content-Type": "application/json"})
            try:
                with urllib.request.urlopen(req, timeout=600) as r:
                    data = json.loads(r.read())
                part = data["candidates"][0]["content"]["parts"][0]["inlineData"]
                pcm = base64.b64decode(part["data"])
                if len(pcm) < 48000:
                    raise ValueError(f"only {len(pcm)} bytes of audio")
                rate = int(re.search(r"rate=(\d+)", part.get("mimeType", "")).group(1)) if "rate=" in part.get("mimeType", "") else 24000
                raw = tempfile.NamedTemporaryFile(suffix=".pcm", delete=False).name
                open(raw, "wb").write(pcm)
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", raw,
                                "-af", "adelay=400,loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "1", "-b:a", "192k",
                                mp3_path], check=True)
                os.unlink(raw)
                print(f"  gemini {model} voice {voice}", flush=True)
                return os.path.getsize(mp3_path)
            except urllib.error.HTTPError as e:
                msg = e.read().decode(errors="replace")[:400]; last_err = f"{model} HTTP {e.code}: {msg}"
                if e.code == 429 and re.search(r"(?i)per.?day|daily|RequestsPerDay", msg):
                    print(f"  {model}: daily quota used up", flush=True); break        # try the next model
                if e.code in (429, 500, 502, 503) and attempt < 3:
                    print(f"  {model}: HTTP {e.code}, retrying in 60s", flush=True); time.sleep(60); continue
                if e.code in (400, 404):
                    print(f"  {model}: HTTP {e.code} {msg[:160]}", flush=True); break
                raise
            except (KeyError, IndexError, ValueError) as e:
                last_err = f"{model}: unexpected response ({e})"
                if attempt < 3: time.sleep(10); continue
                break
    raise GeminiQuotaExhausted(last_err)

# ---------------------------------------------------------------- Google Cloud Text-to-Speech, Chirp 3: HD (20 Dec 2026)
# Free engine with native British voices: the first 1 million Chirp 3: HD characters a month are free; the meter
# (status/tts_usage.json "google_chars") stops at GOOGLE_TTS_CAP (default 950000) so the free amount is never passed.
# Key from the environment only (GitHub secret GOOGLE_TTS_API_KEY). Chirp 3: HD takes plain text (no <break> or
# <phoneme>), so the text comes from ssml_segments() exactly as for Kokoro (same lexicon and pauses); Kokoro's inline
# phonemes "[word](/.../)" become plain respellings the voice reads correctly.
GOOGLE_TTS_URL = "https://texttospeech.googleapis.com/v1/text:synthesize"
GOOGLE_MAX_BYTES = 4500          # API limit is 5000 bytes per request
GOOGLE_SR = 24000
GOOGLE_SAY = {                   # lower-case word -> what Chirp 3: HD is given instead
    "db2": "D B 2",
    "saas": "sass",
    "sql server": "Sequel Server",
    "postgresql": "Postgres Q L",
    "mif": "Miff",
}


def google_plain(text):
    return re.sub(r"\[([^\]]+)\]\(/[^)]*/\)", lambda m: GOOGLE_SAY.get(m.group(1).lower(), m.group(1)), text)


def google_chunks(text, limit=GOOGLE_MAX_BYTES):
    """Split text into pieces under `limit` UTF-8 bytes, on sentence boundaries (then commas, then words)."""
    if len(text.encode("utf-8")) <= limit:
        return [text] if text else []
    out, cur = [], ""
    for unit_re in (r"(?<=[.!?])\s+", r"(?<=[,;:])\s+", r"\s+"):
        units = re.split(unit_re, text)
        if all(len(u.encode("utf-8")) <= limit for u in units):
            break
    for u in units:
        while len(u.encode("utf-8")) > limit:          # a single word longer than the limit (never in practice)
            out.append(u[:limit // 4]); u = u[limit // 4:]
        cand = (cur + " " + u).strip()
        if len(cand.encode("utf-8")) <= limit:
            cur = cand
        else:
            if cur: out.append(cur)
            cur = u
    if cur: out.append(cur)
    return out


def google_requests(ssml_path, max_chars=None):
    """[(text_or_empty, pause_after)] exactly as sent: one request per text chunk, pauses as silence."""
    out, total = [], 0
    for text, pause in ssml_segments(ssml_path):
        if max_chars and total >= max_chars:
            break                                       # samples: stop after about max_chars characters
        pieces = google_chunks(google_plain(text)) if text else []
        if max_chars:
            keep = []
            for p in pieces:
                if total >= max_chars: break
                keep.append(p); total += len(p)
            pieces = keep
        for i, p in enumerate(pieces):
            out.append((p, pause if i == len(pieces) - 1 else 0.0))
        if not pieces:
            out.append(("", pause))
    return out


def google_chars(ssml_path, max_chars=None):
    return sum(len(t) for t, _ in google_requests(ssml_path, max_chars))


def google_used():
    return int(load_json(USAGE, {}).get(month(), {}).get("google_chars", 0))


def add_google_usage(n):
    data = load_json(USAGE, {})
    m = data.setdefault(month(), {})
    m["google_chars"] = int(m.get("google_chars", 0)) + n
    m["updated"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    save_json(USAGE, data)


def _google_pcm(text, voice, key):
    """One request; returns raw 16-bit mono PCM at GOOGLE_SR."""
    import base64, io, wave
    body = json.dumps({"input": {"text": text},
                       "voice": {"languageCode": "en-GB", "name": voice},
                       "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": GOOGLE_SR}}).encode("utf-8")
    for attempt in range(6):
        req = urllib.request.Request(GOOGLE_TTS_URL, data=body, method="POST", headers={
            "x-goog-api-key": key, "Content-Type": "application/json", "User-Agent": "scaitechs-video-factory"})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                data = json.loads(r.read())
            audio = base64.b64decode(data["audioContent"])
            if audio[:4] == b"RIFF":
                with wave.open(io.BytesIO(audio)) as w:
                    if w.getframerate() != GOOGLE_SR or w.getsampwidth() != 2 or w.getnchannels() != 1:
                        raise SystemExit(f"Google TTS returned {w.getframerate()} Hz / {w.getsampwidth() * 8} bit / "
                                         f"{w.getnchannels()} ch, expected {GOOGLE_SR} Hz 16 bit mono")
                    return w.readframes(w.getnframes())
            return audio
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:400]
            if (e.code == 429 or e.code >= 500) and attempt < 5:
                wait = 10 * 2 ** attempt; print(f"  Google TTS HTTP {e.code}, retrying in {wait}s", flush=True)
                time.sleep(wait); continue
            raise SystemExit(f"Google TTS failed with HTTP {e.code} (voice {voice}): {msg}")
        except urllib.error.URLError as e:
            if attempt < 5:
                wait = 10 * 2 ** attempt; print(f"  Google TTS network error ({e.reason}), retrying in {wait}s", flush=True)
                time.sleep(wait); continue
            raise SystemExit(f"Google TTS unreachable: {e.reason}")
        except (KeyError, ValueError) as e:
            if attempt < 5:
                time.sleep(10); continue
            raise SystemExit(f"Google TTS: unexpected response ({e})")


def synth_google(ssml_path, mp3_path, voice, max_chars=None, meter=True):
    """Chirp 3: HD narration of one part. Returns (mp3_bytes, characters_sent)."""
    import wave
    key = os.environ.get("GOOGLE_TTS_API_KEY")
    if not key:
        raise SystemExit("GOOGLE_TTS_API_KEY is not set (GitHub repository secret).")
    pcm, sent = [], 0
    for text, pause in google_requests(ssml_path, max_chars):
        if text:
            pcm.append(_google_pcm(text, voice, key))
            sent += len(text)
            if meter:
                add_google_usage(len(text))     # billed per request, so metered as soon as each one succeeds
        if pause > 0:
            pcm.append(b"\x00\x00" * int(GOOGLE_SR * pause))
    if not sent:
        raise SystemExit(f"{ssml_path}: nothing to say")
    wav = tempfile.NamedTemporaryFile(suffix=".wav", delete=False).name
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(GOOGLE_SR); w.writeframes(b"".join(pcm))
    # Same container and loudness as Kokoro output (48 kHz mono MP3) so retime and render behave identically.
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-ar", "48000", "-ac", "1", "-b:a", "192k", mp3_path], check=True)
    os.unlink(wav)
    ph = os.path.splitext(mp3_path)[0] + ".phonemes.txt"
    if os.path.exists(ph):
        os.unlink(ph)   # no Kokoro phoneme log for this part (as for Azure)
    return os.path.getsize(mp3_path), sent

# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode"); ap.add_argument("--force", action="store_true")
    ap.add_argument("--all", action="store_true", help="record every SSML file, including old versions")
    ap.add_argument("--engine", choices=["azure", "kokoro", "auto", "gemini", "google"], help="override episode.json engine")
    ap.add_argument("--voice", help="override the Kokoro voice (or google:<Chirp 3 HD voice>, gemini:<voice>)")
    ap.add_argument("--max-chars", type=int, help="Google samples only: stop each part after about this many characters")
    ap.add_argument("--out-dir", help="write MP3s here instead of the episode's audio/ (samples; no hash or meter update)")
    ap.add_argument("--dry-run", action="store_true", help="show what would be recorded, call nothing")
    a = ap.parse_args()

    cfg = load_json(os.path.join(a.episode, "episode.json"), {})
    files = sorted(glob.glob(os.path.join(a.episode, "ssml", "*.ssml")))
    if not files: raise SystemExit(f"no SSML files in {a.episode}/ssml")
    allfiles = files
    if not a.all:
        files = current_parts(a.episode, files, cfg)
    audio = a.out_dir or os.path.join(a.episode, "audio")
    os.makedirs(audio, exist_ok=True)
    mp3 = lambda f, d=audio: os.path.join(d, os.path.splitext(os.path.basename(f))[0] + ".mp3")
    hashes_path = os.path.join(a.episode, "audio", ".tts_hashes.json")
    hashes = {} if a.out_dir else load_json(hashes_path, {})

    # Episodes with a presenter default to "auto": Azure first while the allowance covers the episode.
    engine = a.engine or cfg.get("engine", "auto" if cfg.get("presenter") else "azure")
    kvoice = a.voice or presenter_for(cfg) or cfg.get("kokoro_voice", "M2")
    cap = int(os.environ.get("AZURE_TTS_CAP", "470000"))
    cast = load_json(VOICES, {})
    sex = cast.get("presenters", {}).get(kvoice, {}).get("sex")
    avoice = cast.get("azure_voices", {}).get(sex, AZURE_VOICE) if sex else AZURE_VOICE

    # Gemini presenters (G1/G2): engine gemini, Kokoro blend named in "fallback" when the free quota runs out.
    # --voice gemini:<Name> records a Gemini sample with that prebuilt voice.
    pres = cast.get("presenters", {}).get(kvoice, {})
    gvoice = None
    # Google Chirp 3: HD presenters (C1/C2): engine google, Kokoro blend named in "fallback" when there is no key or the
    # month's free characters would not cover the whole episode. --voice google:<voice> records a Google sample.
    govoice = None
    if kvoice.startswith("gemini:"):
        gvoice = kvoice.split(":", 1)[1]; kvoice = "M3"; engine = "gemini"
    elif kvoice.startswith("google:"):
        govoice = kvoice.split(":", 1)[1]; kvoice = "M3"; engine = "google"
    elif pres.get("engine") == "google":
        govoice = pres.get("google_voice"); kvoice = pres.get("fallback", "F3" if sex == "female" else "M3")
        if engine in ("auto", "google", "azure"):
            engine = "google"
    elif pres.get("engine") == "gemini":
        gvoice = pres.get("gemini_voice"); kvoice = pres.get("fallback", "M3")
        if engine in ("auto", "gemini", "azure"):
            engine = "gemini"
    elif engine == "gemini":
        gvoice = "Sadaltager" if sex != "female" else "Erinome"

    if not govoice:   # Google voice of the presenter's sex (tools/voices.json "google_voices")
        govoice = cast.get("google_voices", {}).get(sex or "male",
                  "en-GB-Chirp3-HD-Aoede" if sex == "female" else "en-GB-Chirp3-HD-Charon")

    def tag(eng):
        return f"{eng}:" + {"azure": avoice, "gemini": gvoice, "google": govoice}.get(eng, kvoice)

    # Work out what needs recording before choosing the engine, so the choice covers the whole episode.
    todo = []
    for f in files:
        h = hashlib.sha256((spoken(f) + LEXICON_VERSION).encode()).hexdigest()[:16]
        todo.append((f, h))

    def pending(eng):
        out = []
        for f, h in todo:
            o = mp3(f)
            prev = hashes.get(os.path.basename(o), {})
            if os.path.exists(o) and prev.get("hash") == h and prev.get("engine") == tag(eng):
                continue
            if not a.force and not hashes and os.path.exists(o) and os.path.getmtime(o) > os.path.getmtime(f):
                continue
            out.append((f, h))
        return out

    need_chars = sum(len(spoken(f)) for f, _ in pending("azure"))
    used = azure_used()
    if engine == "gemini" and not a.dry_run:
        # record every pending part to a temp folder first; only a complete set is kept (never mixed engines)
        todo_g = pending("gemini")
        tmpd = tempfile.mkdtemp()
        try:
            for f, h in todo_g:
                synth_gemini(f, mp3(f, tmpd), gvoice)
            for f, h in todo_g:
                shutil.move(mp3(f, tmpd), mp3(f))
                if not a.out_dir:
                    hashes[os.path.basename(mp3(f))] = {"hash": h, "engine": tag("gemini")}
                print(f"ok {mp3(f)} (gemini {gvoice})", flush=True)
            if not a.out_dir and todo_g:
                save_json(hashes_path, hashes)
            print(f"Engine: {tag('gemini')}, {len(todo_g)} part(s) recorded")
            return
        except GeminiQuotaExhausted as e:
            print(f"Gemini not available for the whole episode ({str(e)[:200]}); falling back to Kokoro {kvoice}.", flush=True)
            engine = "kokoro"
        finally:
            shutil.rmtree(tmpd, ignore_errors=True)
    elif engine == "gemini":
        print(f"Engine: {tag('gemini')}"); 
        for f, _ in pending("gemini"): print(f"would record {mp3(f)} with {tag('gemini')}")
        return
    # Google Chirp 3: HD meter: the whole episode must fit inside the month's cap, otherwise Google is not used at all.
    gcap = int(os.environ.get("GOOGLE_TTS_CAP", "950000"))
    gused = google_used()
    def google_ok():
        if not os.environ.get("GOOGLE_TTS_API_KEY"):
            return False, "GOOGLE_TTS_API_KEY not set"
        gneed = sum(google_chars(f, a.max_chars) for f, _ in pending("google"))
        if gused + gneed > gcap:
            return False, f"Google allowance: {gused} used + {gneed} needed > cap {gcap}"
        return True, f"Google allowance: {gused} used + {gneed} needed <= cap {gcap}"
    if engine == "google":
        ok, why = google_ok()
        if not ok:
            print(f"{why}; this episode uses Kokoro {kvoice}.", flush=True)
            engine = "kokoro"
    if engine == "auto":
        if used + need_chars <= cap:
            engine = "azure"
        else:
            ok, why = google_ok()
            engine = "google" if ok else "kokoro"
            if ok: print(f"Azure allowance used up; {why}: this episode uses Google {govoice}.", flush=True)
    elif engine == "azure" and used + need_chars > cap:
        if cfg.get("fallback"):
            ok, why = google_ok()
            engine = "google" if ok else "kokoro"
            print(f"Azure allowance: {used} used + {need_chars} needed > cap {cap}; this episode falls back to "
                  + (f"Google {govoice} ({why})." if ok else "Kokoro."))
        else:
            raise SystemExit(
                f"Azure allowance: {used} characters used this month, {need_chars} needed, cap {cap}. "
                f"Not recording, to avoid a half-recorded episode. Set \"fallback\": true or \"engine\": \"kokoro\" "
                f"in episode.json, or wait for the monthly reset.")
    print(f"Engine: {tag(engine)}  (Azure used this month: {used} / cap {cap}; Google: {gused} / cap {gcap})", flush=True)

    key, region = os.environ.get("AZURE_SPEECH_KEY"), os.environ.get("AZURE_SPEECH_REGION")
    if engine == "azure" and not a.dry_run and (not key or not region):
        raise SystemExit("AZURE_SPEECH_KEY and AZURE_SPEECH_REGION must be set (GitHub repository secrets).")

    sent = gsent = 0
    for f, h in pending(engine):
        out = mp3(f)
        same = [g for g in allfiles if g != f and os.path.exists(mp3(g, os.path.join(a.episode, "audio")))
                and spoken(g) == spoken(f)
                and hashes.get(os.path.basename(mp3(g)), {}).get("engine") == tag(engine)]
        if same:
            if not a.dry_run:
                shutil.copyfile(mp3(same[0], os.path.join(a.episode, "audio")), out)
                hashes[os.path.basename(out)] = {"hash": h, "engine": tag(engine)}
            print(f"copy (same text as {os.path.basename(same[0])}): {out}", flush=True); continue
        n_chars = google_chars(f, a.max_chars) if engine == "google" else len(spoken(f))
        if a.dry_run:
            print(f"would record {out} with {tag(engine)} ({n_chars} {'' if engine == 'google' else 'SSML '}characters)"); continue
        if engine == "azure":
            n = synth_azure(f, out, key, region, avoice)
            sent += n_chars
            if not a.out_dir:
                add_azure_usage(n_chars)
        elif engine == "google":
            n, nsent = synth_google(f, out, govoice, a.max_chars)   # metered per request, samples included
            gsent += nsent
        else:
            n = synth_kokoro(f, out, kvoice)
        if not a.out_dir:
            hashes[os.path.basename(out)] = {"hash": h, "engine": tag(engine)}
            save_json(hashes_path, hashes)
        print(f"ok {out} ({n // 1024} KB)", flush=True)
    print(f"Azure characters sent this run: {sent}; Google characters sent: {gsent}" + (" (dry run)" if a.dry_run else ""))

if __name__ == "__main__":
    main()
