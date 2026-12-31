#!/usr/bin/env python3
"""Record narration for an episode, with a free-allowance meter and an unlimited fallback engine.

  python3 tools/tts.py episodes/<episode> [--force] [--engine azure|kokoro|auto] [--dry-run]

Engines (v2, 12 Dec 2026)
  azure   Azure AI Speech, voice en-GB-RyanNeural. Free F0 tier: 0.5 million characters a month.
          Key and region come from the environment only (GitHub secrets AZURE_SPEECH_KEY, AZURE_SPEECH_REGION).
  kokoro  Kokoro-82M (Apache 2.0 open-weight model) run on the GitHub runner itself.
          No account, no key, no monthly limit. Default voice bm_george (British male).
  auto    Azure while the month's metered usage covers the whole episode, otherwise Kokoro (default for
          episodes with a "presenter"). Azure uses the voice matching the presenter's sex
          (tools/voices.json "azure_voices": Ryan male, Sonia female).

Which engine an episode uses
  episode.json "engine": "azure" | "kokoro" | "auto"  (default "azure", so published series keep their voice)
  episode.json "presenter": a house presenter code from tools/voices.json (M1, F1, M2, F2: blended voices),
           or "auto" to use the series' presenter (new series take the next code, alternating male/female).
  episode.json "kokoro_voice": alternatively a voice or blend, e.g. "bm_george" or "bm_george:0.6+bm_lewis:0.4"
  episode.json "fallback": true lets an "azure" episode switch to Kokoro when the allowance is used up.
  One engine is chosen per episode run, never per part, so voices are never mixed inside a video.

Azure presenters (21 Dec 2026 20:28 CET, Flavio)
  tools/voices.json presenters with "engine": "azure" and "azure_voice" (ADA, MARK alias "gemini:Charon", MEI) are
  recorded with that Azure multilingual voice whatever episode.json "engine" says; no Gemini, no Kokoro fallback.
  Gemini-style v3 scripts (<p speaker="...">) become <voice> blocks (challengers: voices.json "azure_speakers").
  --lang it-IT|es-ES|fr-FR (or episode.json "language") makes the same voice read text written in that language.
  The hard stop is AZURE_TTS_HARD_CAP characters per month (status/tts_usage.json meter).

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
#  - the company name is always said "Sky Teck", never spelled out: <sub alias="Sky Teck">SCAITECHS</sub>;
#    web addresses say "Sky Teck dot com"; Kokoro receives the alias text.
#  - a narration never opens with the company name: a leading spoken "SCAITECHS." is removed (the title slide shows it).
BRAND = "Sky Teck"
BRAND_HOUSE = BRAND   # BRAND itself may be switched per episode (apply_episode_settings); this stays the house form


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
    (r"\bSQL Server\b", "\u02c8si\u02d0kw\u0259l \u02c8s\u025c\u02d0v\u0259", "s\u02c8ikw\u0259l s\u02c8\u025cv\u0259"),  # "SEQUEL server"
]
LEXICON_VERSION = "kokoro-lex-4"  # 13 Dec 2026: Azure, Agile, Oracle option 1 chosen by Flavio; 13 Dec 2026: Maximo stressed on the first syllable, PostgreSQL, MIF; 13 Dec 2026: length marks removed from Kokoro phonemes (DB2 was heard as "DB2u")
_KOKORO_PH = {ipa: kph for _, ipa, kph in IT_TERMS}


def it_terms(t):
    """Wrap IT terms found in plain text (between tags) in <phoneme> markup."""
    # unwrap aliases that only spelled the terms out, e.g. <sub alias="D B 2">Db2</sub>
    t = re.sub(r'<sub\s+alias="[^"]*"\s*>\s*((?:DB2|Db2|JSON|SaaS|OAuth|YAML|GUID|SQL Server|[Gg]o-[Ll]ive|Agile|Azure|Oracle))\s*</sub>', r"\1", t)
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


def lexicon(t, brand=None):
    """brand: per-episode spoken company name (episode.json "brand_say"); default the house BRAND.
    21 Dec 2026: the Moving to Maximo Application Suite 9.2 v3.1 scripts say "Sky Tecks" (final S)."""
    BRAND = brand or globals()["BRAND"]
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = it_terms(t)
    t = re.sub(r'(<sub\s+alias=")([^"]*)("\s*>)', lambda m: m.group(1) + re.sub(r"(?i)sky[- ]?techs?", BRAND, m.group(2)) + m.group(3), t)
    t = re.sub(r'<sub\s+alias="[^"]*"\s*>\s*SCAITECHS\s*</sub>', f'<sub alias="{BRAND}">SCAITECHS</sub>', t)
    t = re.sub(r'(?<![">\w])SCAITECHS(?![\w<])', f'<sub alias="{BRAND}">SCAITECHS</sub>', t)
    # no company name at the start: drop a leading spoken brand sentence in the first paragraph
    t = re.sub(r'(<voice[^>]*>(?:\s*<mstts:silence[^>]*/>)?(?:\s*<!--.*?-->)?\s*<p>)\s*<sub alias="' + BRAND + r'">SCAITECHS</sub>\s*[.,:]?\s*(?:<break[^>]*/>\s*)?', r'\1', t, count=1, flags=re.S)
    return t


def brand_for(path):
    """episode.json "brand_say" next to the ssml/ folder, if any (else None = house BRAND)."""
    cfg = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(path))), "episode.json")
    try:
        return json.load(open(cfg, encoding="utf-8")).get("brand_say")
    except (OSError, ValueError):
        return None


def apply_episode_settings(cfg):
    """21 Dec 2026 (from remake/ada-v3), v3 sections: episode.json "brand_say" (how the company name is said, e.g.
    "Sky Tecks" as the final scripts write it; brand_for() also reads it per file) and "gemini_presenter" (speaker name
    of the presenter's turns in <p speaker="...">). Defaults keep earlier episodes as they were."""
    global BRAND
    BRAND = cfg.get("brand_say") or BRAND_HOUSE
    PRESENTER_SPEAKER[0] = cfg.get("gemini_presenter") or "Mei"


def read_ssml(path):
    return lexicon(open(path, encoding="utf-8").read(), brand_for(path))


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

def azure_budget():
    return load_json(os.path.join(ROOT, "status", "azure_budget.json"), {})

def azure_period(today=None):
    """Meter bucket for Azure characters: the calendar month while the Azure credit lasts, then ONE bucket that never
    restarts (Flavio, 22 Dec 2026: the money paid after the credit is a total, not a monthly amount)."""
    until = azure_budget().get("credit", {}).get("until")
    today = today or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    return f"after-credit-{until}" if until and today > until else today[:7]

def azure_limit(today=None):
    """Characters allowed in the current bucket (status/azure_budget.json); AZURE_TTS_HARD_CAP can only lower it."""
    b = azure_budget()
    env = os.environ.get("AZURE_TTS_HARD_CAP")
    if not b:
        return int(env or "1500000")
    n = b["after"]["total"] if azure_period(today).startswith("after-credit") else b["credit"]["ceiling"]
    return min(int(n), int(env)) if env else int(n)

def azure_used():
    return int(load_json(USAGE, {}).get(azure_period(), {}).get("azure_chars", 0))

def add_azure_usage(n):
    data = load_json(USAGE, {})
    m = data.setdefault(azure_period(), {"azure_chars": 0})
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
# 21 Dec 2026 (Flavio): Azure moves to the paid Standard S0 tier with a spending cap. This is the factory's own hard
# stop, independent of the Azure budget alert: no Azure request is sent once this month's metered characters would
# pass azure_limit() (status/azure_budget.json since 22 Dec 2026). Raise it only on his OK.


AZURE_SPEAKERS = {}          # speaker name in <p speaker="..."> -> Azure voice (voices.json "azure_speakers" + episode.json)


def _wrap_tag(inner, open_, close):
    """Wrap the content of each <p> (or the whole voice content when it has no <p>) in open_ ... close."""
    if '<p' in inner:
        return re.sub(r'(<p\b[^>]*>)(.*?)(</p>)', lambda m: m.group(1) + open_ + m.group(2) + close + m.group(3), inner, flags=re.S)
    lead = re.match(r'\s*(?:<mstts:silence[^>]*/>\s*)*', inner).group(0)    # mstts:silence must stay a child of <voice>
    return lead + open_ + inner[len(lead):] + close


def _wrap_lang(inner, lang):
    """Azure multilingual voices: the text to read in another language goes inside <lang xml:lang="..">. <lang> holds
    text (not <p>), so each paragraph's content is wrapped; a voice without paragraphs has its whole content wrapped."""
    return _wrap_tag(inner, f'<lang xml:lang="{lang}">', "</lang>")


def azure_ssml(ssml_path, voice, lang=None, speakers=None, host=None, rate=None):
    """The SSML document sent to Azure for one part (21 Dec 2026, all presenters on Azure).
    - Azure scripts (<voice name="...">): the voice name is replaced by the presenter's voice.
    - v3 scene plans written for Gemini (<p speaker="..."> turns, no <voice>): consecutive turns are grouped into
      <voice> elements, the presenter's turns (host = episode.json "gemini_presenter", Mei by default) with `voice`,
      a challenger with AZURE_SPEAKERS / `speakers`.
    - plain <p> without <voice>: wrapped in one <voice>.
    lang (e.g. "it-IT", "es-ES", "fr-FR"): the same multilingual voice reads the text in that language
    (<lang xml:lang> inside <voice>); the text itself must already be in that language. None/en-* = as written."""
    t = re.sub(r"<!--.*?-->", "", read_ssml(ssml_path), flags=re.S)
    m = re.search(r"(<speak\b[^>]*>)(.*)(</speak>)", t, flags=re.S)
    if not m:
        raise SystemExit(f"{ssml_path}: no <speak> element")
    head, inner, tail = m.groups()
    if "mstts:" in inner and "xmlns:mstts" not in head:
        head = head[:-1] + ' xmlns:mstts="http://www.w3.org/2001/mstts">'
    speakers = dict(AZURE_SPEAKERS, **(speakers or {}))
    host = host or PRESENTER_SPEAKER[0]
    if 'speaker="' in inner and "<voice" in inner:
        inner = re.sub(r"</?voice\b[^>]*>", "", inner)      # turns decide the voices
    if "<voice" in inner:
        inner = re.sub(r'<voice\s+name="[^"]+"', f'<voice name="{voice}"', inner)
    elif 'speaker="' in inner:
        groups, pre = [], ""          # [[voice, xml]]
        pos = 0
        for pm in re.finditer(r'<p\s+speaker="([^"]+)"\s*>(.*?)</p>', inner, flags=re.S):
            between = inner[pos:pm.start()]
            pos = pm.end()
            sp = pm.group(1)
            v = voice if sp == host else speakers.get(sp)
            if not v:
                raise SystemExit(f"{ssml_path}: no Azure voice for speaker {sp!r} (tools/voices.json azure_speakers)")
            if groups and groups[-1][0] == v:
                groups[-1][1] += between
            else:
                if groups and between.strip():   # pauses between two speakers stay with the one who just spoke
                    groups[-1][1] += between
                elif not groups:
                    pre += between
                groups.append([v, ""])
            groups[-1][1] += f"<p>{pm.group(2)}</p>"
        rest = inner[pos:]
        if not groups:
            raise SystemExit(f"{ssml_path}: speaker turns found but none parsed")
        groups[0][1] = pre + groups[0][1]
        groups[-1][1] += rest
        inner = "\n".join(f'<voice name="{v}">{x}</voice>' for v, x in groups)
    else:
        inner = f'<voice name="{voice}">{inner}</voice>'
    if rate:
        # 21 Dec 2026 (Flavio): calm, clear delivery, presenter's "azure_rate" (e.g. "-5%") on the presenter's voice only
        inner = re.sub(r'(<voice name="' + re.escape(voice) + r'">)(.*?)(</voice>)',
                       lambda vm: vm.group(1) + _wrap_tag(vm.group(2), f'<prosody rate="{rate}">', "</prosody>") + vm.group(3),
                       inner, flags=re.S)
    if lang and not lang.lower().startswith("en"):
        inner = re.sub(r'(<voice\b[^>]*>)(.*?)(</voice>)', lambda vm: vm.group(1) + _wrap_lang(vm.group(2), lang) + vm.group(3),
                       inner, flags=re.S)
        head = re.sub(r'xml:lang="[^"]*"', f'xml:lang="{lang}"', head)
    return head + inner + tail


def synth_azure(ssml_path, mp3_path, key, region, voice=None, lang=None, rate=None):
    url = f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1"
    body = azure_ssml(ssml_path, voice or AZURE_VOICE, lang, rate=rate).encode("utf-8")
    if azure_used() + len(body) > azure_limit():
        raise SystemExit(f"{ssml_path}: Azure spending cap reached ({azure_used()} of {azure_limit()} characters in "
                         f"{azure_period()}). Nothing sent. Raising the cap needs Flavio's OK.")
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


def azure_check_voices(key, region, voices):
    """Free call: the region's voice list. Returns the voices from `voices` that the region does not offer."""
    req = urllib.request.Request(f"https://{region}.tts.speech.microsoft.com/cognitiveservices/voices/list",
                                 headers={"Ocp-Apim-Subscription-Key": key, "User-Agent": "scaitechs-video-factory"})
    with urllib.request.urlopen(req, timeout=60) as r:
        have = {v.get("ShortName") for v in json.loads(r.read())}
    return sorted(v for v in set(voices) if v not in have)


def resolve_presenter(code, cast):
    """A presenter code, or an alias listed in tools/voices.json presenters.<CODE>.aliases (e.g. "gemini:Charon" ->
    MARK, 21 Dec 2026), so episodes keep their presenter code while the voice moves to Azure."""
    pres = cast.get("presenters", {})
    if code in pres:
        return code
    for c, p in pres.items():
        if code in (p.get("aliases") or []):
            return c
    return code

# ---------------------------------------------------------------- Kokoro
_PIPE = None
# Azure-style aliases that read badly through Kokoro's phonemiser.
KOKORO_FIX = {"SKY-techs": "Sky Teck", "Sky techs": "Sky Teck"}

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
GEMINI_MODELS_OVERRIDE = []   # 21 Dec 2026 (ada-v3): per presenter (tools/voices.json "gemini_models"), best free-tier model first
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
    "'D B 2' is 'dee bee two'; 'JSON' is 'JAY-son'; 'SaaS' is 'sass'; 'Sky Teck' is two words, 'sky' and 'tech'; "
    "'Maximo' is 'MAX-ih-moh'; 'CAFM' is 'CAFF-em'; 'Azure' is 'AZH-er'; other acronyms such as API, REST, SQL, ETL "
    "and SLA are spelled letter by letter.\n\nTRANSCRIPT:\n")


def gemini_turns(path):
    """v3 scene plans (21 Dec 2026): [(speaker, text)] when the SSML marks turns with <p speaker="...">, else None."""
    raw = re.sub(r"<!--.*?-->", "", open(path, encoding="utf-8").read(), flags=re.S)
    if 'speaker="' not in raw:
        return None
    out = []
    for m in re.finditer(r'<p\s+speaker="([^"]+)"\s*>(.*?)</p>', raw, flags=re.S):
        out.append((m.group(1), _gemini_plain(lexicon(m.group(2), brand_for(path)))))
    return out


def _gemini_plain(t):
    t = re.sub(r'<sub\s+alias="([^"]*)"\s*>.*?</sub>', r"\1", t, flags=re.S)
    t = re.sub(r'<phoneme[^>]*ph="([^"]*)"[^>]*>(.*?)</phoneme>', lambda m: GEMINI_SAY.get(m.group(1), m.group(2)), t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = t.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"').replace("&apos;", "'")
    return re.sub(r"\s+", " ", t).strip()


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

PRESENTER_SPEAKER = ["Mei"]   # name of the presenter's turns in <p speaker="..."> (episode.json "gemini_presenter"; Mei by default)

def gemini_request(ssml_path, voice, style=None, speakers=None, hints=None):
    """Request body for one part. Single voice by default; with <p speaker="..."> turns and a second speaker in the
    part (v3 scene plans: Mei + one challenger), Gemini multi-speaker TTS with two prebuilt voices."""
    turns = gemini_turns(ssml_path)
    note = ""
    if hints:
        note = "Pronunciation: " + "; ".join(f"'{w}' is said '{h}'" for w, h in hints.items()) + ".\n"
    if style is None:
        # per-episode spoken brand (episode.json "brand_say", e.g. MAS92 v3.1 "Sky Tecks"); house default "Sky Teck"
        b = brand_for(ssml_path)
        style_txt = GEMINI_STYLE if not b or b == BRAND_HOUSE else \
            GEMINI_STYLE.replace("'Sky Teck' is two words, 'sky' and 'tech'", f"'{b}' is two words, 'sky' and '{b.split()[-1].lower()}'")
    else:
        style_txt = ("Narrate the transcript below for a professional technology explainer video. Read ONLY the transcript, "
                     "never these notes.\n" + style.strip() + "\nLeave a clear pause of about one second between paragraphs.\n"
                     + note + "\nTRANSCRIPT:\n")
    if not turns:
        return {"contents": [{"parts": [{"text": style_txt + gemini_text(ssml_path)}]}],
                "generationConfig": {"responseModalities": ["AUDIO"],
                                     "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    host = PRESENTER_SPEAKER[0]
    others = sorted({sp for sp, _ in turns if sp != host})
    if len(others) > 1:
        raise ValueError(f"{os.path.basename(ssml_path)}: more than two speakers in one part ({others})")
    if not others:
        return {"contents": [{"parts": [{"text": style_txt + "\n\n".join(t for _, t in turns)}]}],
                "generationConfig": {"responseModalities": ["AUDIO"],
                                     "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    guest = others[0]
    gvoice = (speakers or {}).get(guest)
    if not gvoice:
        raise ValueError(f"no Gemini voice for speaker {guest} (episode.json gemini_speakers)")
    who = {"FRENCH CHALLENGER": "a young French man with a light French accent",
           "SPANISH CHALLENGER": "a young Spanish woman with a light Spanish accent"}.get(guest, "a viewer")
    txt = (style_txt.replace("TRANSCRIPT:\n", "") +
           f"This is a conversation. {host} is the presenter described above. Guest is {who}, asking a short, curious question "
           "in English. Each line starts with the speaker's name: never read the names aloud.\n\nTRANSCRIPT:\n" +
           "\n".join(f"{host if sp == host else 'Guest'}: {t}" for sp, t in turns))
    return {"contents": [{"parts": [{"text": txt}]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"multiSpeakerVoiceConfig": {"speakerVoiceConfigs": [
                {"speaker": host, "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}},
                {"speaker": "Guest", "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": gvoice}}}]}}}}


def synth_gemini(ssml_path, mp3_path, voice, style=None, speakers=None, hints=None):
    """One request per part. Raises GeminiQuotaExhausted when every model's daily quota is used up."""
    import base64
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise GeminiQuotaExhausted("GEMINI_API_KEY not set")
    body = json.dumps(gemini_request(ssml_path, voice, style, speakers, hints)).encode("utf-8")
    last_err = ""
    for model in (GEMINI_MODELS_OVERRIDE or GEMINI_TTS_MODELS):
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

# ---------------------------------------------------------------- planning helper (shared narration queue)
def voice_chosen(v):
    return bool(v) and str(v).strip().upper() not in ("TBD", "NONE", "NULL", "?")


def gemini_plan(episode):
    """What tools/tts.py --strict --force would record for this episode folder, without calling anything.
    Mirrors main(): {"engine", "voice", "parts": [mp3 names], "pending": [mp3 names], "error"}."""
    cfg = load_json(os.path.join(episode, "episode.json"), None)
    if cfg is None:
        return {"error": "no episode.json"}
    files = sorted(glob.glob(os.path.join(episode, "ssml", "*.ssml")))
    if not files:
        return {"error": "no SSML files"}
    try:
        files = current_parts(episode, files, cfg)
    except SystemExit as e:
        return {"error": str(e)}
    p = cfg.get("presenter")
    if p == "auto":
        return {"engine": "auto", "voice": None, "parts": [], "pending": [], "error": "presenter 'auto' is not a Gemini presenter"}
    kvoice = p or cfg.get("kokoro_voice", "M2")
    engine = cfg.get("engine", "auto" if p else "azure")
    cast = load_json(VOICES, {})
    kvoice = resolve_presenter(kvoice, cast)
    pres = cast.get("presenters", {}).get(kvoice, {})
    sex = pres.get("sex")
    gvoice = None
    if pres.get("engine") == "azure" and pres.get("azure_voice"):
        # 21 Dec 2026: Azure presenters (ADA, MARK, MEI) are never narrated by the Gemini queue
        return {"engine": "azure", "voice": pres["azure_voice"], "parts": [], "pending": [], "signature": "",
                "error": f"presenter {kvoice} is narrated with Azure ({pres['azure_voice']}), not by the Gemini queue"}
    if kvoice.startswith("gemini:"):
        gvoice = kvoice.split(":", 1)[1]; engine = "gemini"
    elif pres.get("engine") == "gemini":
        gvoice = pres.get("gemini_voice")
        if engine in ("auto", "gemini", "azure"):
            engine = "gemini"
    elif engine == "gemini":
        gvoice = "Sadaltager" if sex != "female" else "Erinome"
    hashes = load_json(os.path.join(episode, "audio", ".tts_hashes.json"), {})
    parts, pending = [], []
    for f in files:
        name = os.path.splitext(os.path.basename(f))[0] + ".mp3"
        h = hashlib.sha256((spoken(f) + LEXICON_VERSION).encode()).hexdigest()[:16]
        prev = hashes.get(name, {})
        parts.append(name)
        if not (os.path.exists(os.path.join(episode, "audio", name)) and prev.get("hash") == h
                and prev.get("engine") == f"gemini:{gvoice}"):
            pending.append(name)
    return {"engine": engine, "voice": gvoice, "parts": parts, "pending": pending,
            "signature": hashlib.sha256(json.dumps([hashes.get(n) for n in parts], sort_keys=True).encode()).hexdigest()[:16]}


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode"); ap.add_argument("--force", action="store_true")
    ap.add_argument("--all", action="store_true", help="record every SSML file, including old versions")
    ap.add_argument("--engine", choices=["azure", "kokoro", "auto", "gemini"], help="override episode.json engine")
    ap.add_argument("--voice", help="override the Kokoro voice")
    ap.add_argument("--out-dir", help="write MP3s here instead of the episode's audio/ (samples; no hash or meter update)")
    ap.add_argument("--dry-run", action="store_true", help="show what would be recorded, call nothing")
    ap.add_argument("--lang", help="Azure multilingual voices: language the SSML text is written in (it-IT, es-ES, fr-FR; "
                                   "default episode.json \"language\", else English as written). Nothing is translated here.")
    ap.add_argument("--show-ssml", action="store_true", help="with --dry-run: print the SSML each part would send to Azure")
    ap.add_argument("--strict", action="store_true",
                    help="Gemini only, never another engine (shared narration queue, 21 Dec 2026): refuses non-Gemini "
                         "episodes (exit 2) and voices not chosen yet (exit 4); quota used up = exit 75")
    a = ap.parse_args()

    cfg = load_json(os.path.join(a.episode, "episode.json"), {})
    apply_episode_settings(cfg)
    files = sorted(glob.glob(os.path.join(a.episode, "ssml", "*.ssml")))
    if not files: raise SystemExit(f"no SSML files in {a.episode}/ssml")
    allfiles = files
    if not a.all:
        files = current_parts(a.episode, files, cfg)
    _lang = a.lang or cfg.get("language")
    _sub = [_lang] if _lang and not _lang.lower().startswith("en") else []
    # 21 Dec 2026: non-English narration goes to audio/<lang>/ (own hashes file), never over the English MP3s
    audio = a.out_dir or os.path.join(a.episode, "audio", *_sub)
    os.makedirs(audio, exist_ok=True)
    mp3 = lambda f, d=audio: os.path.join(d, os.path.splitext(os.path.basename(f))[0] + ".mp3")
    hashes_path = os.path.join(a.episode, "audio", *_sub, ".tts_hashes.json")
    hashes = {} if a.out_dir else load_json(hashes_path, {})

    # Episodes with a presenter default to "auto": Azure first while the allowance covers the episode.
    engine = a.engine or cfg.get("engine", "auto" if cfg.get("presenter") else "azure")
    kvoice = a.voice or presenter_for(cfg) or cfg.get("kokoro_voice", "M2")
    cap = int(os.environ.get("AZURE_TTS_CAP", "470000"))
    cast = load_json(VOICES, {})
    kvoice = resolve_presenter(kvoice, cast)      # e.g. "gemini:Charon" -> MARK (Azure since 21 Dec 2026)
    sex = cast.get("presenters", {}).get(kvoice, {}).get("sex")
    avoice = cast.get("azure_voices", {}).get(sex, AZURE_VOICE) if sex else AZURE_VOICE
    lang = a.lang or cfg.get("language")
    AZURE_SPEAKERS.update({k: v for k, v in (cast.get("azure_speakers") or {}).items() if not k.startswith("_")})
    AZURE_SPEAKERS.update(cfg.get("azure_speakers") or {})
    # 21 Dec 2026 20:28 CET (Flavio): presenters with "azure_voice" (ADA, MARK, MEI) are Azure only, whatever the
    # episode.json engine still says ("gemini" in older files): never Gemini, never Kokoro, never a mix inside an episode.
    azure_only = False
    _p = cast.get("presenters", {}).get(kvoice, {})
    arate = None
    if _p.get("azure_voice") and (_p.get("engine") == "azure") and a.engine in (None, "azure"):
        avoice, engine, azure_only = _p["azure_voice"], "azure", True
        arate = _p.get("azure_rate")

    # Gemini presenters (G1/G2): engine gemini, Kokoro blend named in "fallback" when the free quota runs out.
    # --voice gemini:<Name> records a Gemini sample with that prebuilt voice.
    pres = cast.get("presenters", {}).get(kvoice, {})
    gvoice = None
    if kvoice.startswith("gemini:"):
        gvoice = kvoice.split(":", 1)[1]; kvoice = "M3"; engine = "gemini"
    elif pres.get("engine") == "gemini":
        gvoice = pres.get("gemini_voice"); kvoice = pres.get("fallback", "M3")
        if engine in ("auto", "gemini", "azure"):
            engine = "gemini"
        # 21 Dec 2026 (ada-v3): a section presenter whose voice is not chosen yet carries gemini_voice "TBD" (Ada): never record
        if not voice_chosen(gvoice):
            print(f"Presenter {cfg.get('presenter')}: voice not chosen yet (tools/voices.json gemini_voice = {gvoice!r}). "
                  "Nothing recorded.", flush=True); sys.exit(4)
        GEMINI_MODELS_OVERRIDE[:] = pres.get("gemini_models") or []
    elif engine == "gemini":
        gvoice = "Sadaltager" if sex != "female" else "Erinome"
    gstyle = cfg.get("gemini_style") or pres.get("style")
    gspeakers = cfg.get("gemini_speakers") or {}
    ghints = cfg.get("gemini_hints") or {}
    # strict Gemini presenters (21 Dec 2026, Mei): never another engine; each part is kept as soon as it is recorded,
    # and a used-up free-tier day ends the run with exit code 75 so the next run carries on where this one stopped
    strict = engine == "gemini" and (cfg.get("gemini_strict") or pres.get("strict") or a.strict)
    if a.strict and engine != "gemini":
        print(f"{a.episode}: engine {engine!r} is not Gemini; --strict refuses to record it", flush=True); sys.exit(2)
    if a.strict and not voice_chosen(gvoice):
        print(f"{a.episode}: Gemini voice not chosen yet ({gvoice!r}); skipped", flush=True); sys.exit(4)
    # ONE owner of the Gemini free-tier quota for episode narration (21 Dec 2026): strict episode recording runs only
    # inside the shared queue (tools/narration_queue.py sets GEMINI_QUOTA_OWNER). Samples (--out-dir) and dry runs are exempt.
    if strict and not a.dry_run and not a.out_dir and os.environ.get("GEMINI_QUOTA_OWNER") != "narration_queue":
        print(f"{a.episode}: Gemini episode narration is owned by the shared narration queue "
              "(.github/triggers/narration_queue.txt -> narration_queue.yml). Append the episode there; nothing recorded here. "
              "(Set GEMINI_QUOTA_OWNER=narration_queue to run it by hand.)", flush=True); sys.exit(5)

    def tag(eng):
        t = f"{eng}:{avoice if eng == 'azure' else (gvoice if eng == 'gemini' else kvoice)}"
        if eng == "azure" and arate:
            t += f"~{arate}"          # a rate change re-records the part
        return t + (f"@{lang}" if eng == "azure" and lang and not lang.lower().startswith("en") else "")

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
    if strict and not a.dry_run:
        todo_g = pending("gemini")
        done = 0
        for f, h in todo_g:
            try:
                synth_gemini(f, mp3(f), gvoice, gstyle, gspeakers, ghints)
            except (GeminiQuotaExhausted, urllib.error.HTTPError) as e:
                if isinstance(e, urllib.error.HTTPError) and e.code != 429:
                    raise
                print(f"Gemini free tier used up for today ({str(e)[:200]}): {done} of {len(todo_g)} part(s) recorded, "
                      f"{len(todo_g) - done} left for the next run. No other engine is used.", flush=True)
                sys.exit(75)
            done += 1
            if not a.out_dir:
                hashes[os.path.basename(mp3(f))] = {"hash": h, "engine": tag("gemini")}
                save_json(hashes_path, hashes)
            print(f"ok {mp3(f)} (gemini {gvoice}, strict)", flush=True)
        print(f"Engine: {tag('gemini')} strict, {done} part(s) recorded, all parts present")
        return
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
    if engine == "auto":
        engine = "azure" if used + need_chars <= cap else "kokoro"
    elif engine == "azure" and used + need_chars > cap:
        if cfg.get("fallback") and not azure_only:
            print(f"Azure allowance: {used} used + {need_chars} needed > cap {cap}; this episode falls back to Kokoro.")
            engine = "kokoro"
        else:
            raise SystemExit(
                f"Azure allowance: {used} characters used this month, {need_chars} needed, cap {cap}. "
                f"Not recording, to avoid a half-recorded episode. Set \"fallback\": true or \"engine\": \"kokoro\" "
                f"in episode.json, or wait for the monthly reset.")
    print(f"Engine: {tag(engine)}  (Azure used this month: {used} / cap {cap})", flush=True)

    key, region = os.environ.get("AZURE_SPEECH_KEY"), os.environ.get("AZURE_SPEECH_REGION")
    if engine == "azure" and not a.dry_run and (not key or not region):
        raise SystemExit("AZURE_SPEECH_KEY and AZURE_SPEECH_REGION must be set (GitHub repository secrets).")

    sent = 0
    for f, h in pending(engine):
        out = mp3(f)
        same = [g for g in allfiles if g != f and os.path.exists(mp3(g, os.path.join(a.episode, "audio", *_sub)))
                and spoken(g) == spoken(f)
                and hashes.get(os.path.basename(mp3(g)), {}).get("engine") == tag(engine)]
        if same:
            if not a.dry_run:
                shutil.copyfile(mp3(same[0], os.path.join(a.episode, "audio", *_sub)), out)
                hashes[os.path.basename(out)] = {"hash": h, "engine": tag(engine)}
            print(f"copy (same text as {os.path.basename(same[0])}): {out}", flush=True); continue
        n_chars = len(spoken(f))
        if a.dry_run:
            if engine == "azure":
                body = azure_ssml(f, avoice, lang, rate=arate)     # proves the Azure document builds (speakers, voices, language)
                vs = sorted(set(re.findall(r'<voice name="([^"]+)"', body)))
                print(f"would record {out} with {tag(engine)} ({n_chars} SSML characters; voices {', '.join(vs)})")
                if a.show_ssml:
                    print(body)
            else:
                print(f"would record {out} with {tag(engine)} ({n_chars} SSML characters)")
            sent += n_chars if engine == "azure" else 0
            continue
        if engine == "azure":
            n = synth_azure(f, out, key, region, avoice, lang, arate)
            sent += n_chars
            if not a.out_dir:
                add_azure_usage(n_chars)
        else:
            n = synth_kokoro(f, out, kvoice)
        if not a.out_dir:
            hashes[os.path.basename(out)] = {"hash": h, "engine": tag(engine)}
            save_json(hashes_path, hashes)
        print(f"ok {out} ({n // 1024} KB)", flush=True)
    print(f"Azure characters {'needed' if a.dry_run else 'sent'} this run: {sent}" + (" (dry run)" if a.dry_run else ""))

if __name__ == "__main__":
    main()
