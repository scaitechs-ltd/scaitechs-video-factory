#!/usr/bin/env python3
"""The AI note (line 1) and the protection line (line 2) for everything the factory makes. v1.0, 1 January 2027.

The sentences are NOT here. They are read from data/legal_notes.json: change them there and the next build uses the new words.

  line1(kind, lang)                          kind: presenter, presenter_m, voice, image. ONLY where AI was really used.
  line2(lang)                                goes on everything.
  description_with_notes(text, lang, kind)   text of a video or post with both notes, each once. kind=None: line 2 only.
  check(text, lang, kind)                    list of problems in plain words; empty = complete.
  kind_from(text)                            which AI note fits, read from what the text itself says; None = it says nothing.

Rules: language = language of the item (en, it, es, fr; "en-GB" is fine), any other language stops with an error.
A note that the text already has word for word is not written twice. An older sentence with the same meaning ("older_line1" in the wording
file) is taken out and the present words go in; a sentence that says more, such as who the presenter is, stays and line 1 is added. Nothing is ever cut to make room: too long stops with an error.
Old words of a note can be kept in legal_notes.json under "previous": {"line2": {"en": ["old sentence"]}, "line1": {"voice": {"en": [..]}}};
they are then replaced by the present words wherever a text still has them.

  python3 tools/legal_notes.py check FILE LANG [KIND]     exit code 1 when a note is missing
  python3 tools/legal_notes.py dry-run [details.json]     counts over the prepared descriptions, changes nothing
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.environ.get("LEGAL_NOTES", os.path.join(ROOT, "data", "legal_notes.json"))
LANGS = ("en", "it", "es", "fr")
KINDS = ("presenter", "presenter_m", "voice", "image")
LIMIT = 5000          # YouTube takes 5,000 characters; counted here in bytes (an accented letter is two) to stay on the safe side
_CACHE = {}


class NotesError(ValueError):
    """The notes cannot be added truthfully and completely: the caller must stop."""


def data():
    if PATH not in _CACHE:
        try:
            with open(PATH, encoding="utf-8") as fh:
                d = json.load(fh)
            missing = [f"line2 {l}" for l in LANGS if not d["line2"].get(l, "").strip()] + \
                      [f"line1 {k} {l}" for k in KINDS for l in LANGS if not d["line1"].get(k, {}).get(l, "").strip()]
        except (OSError, ValueError, KeyError, AttributeError) as e:
            raise NotesError(f"the wording file {PATH} cannot be read: {type(e).__name__} {e}") from e
        if missing:
            raise NotesError("the wording file has no text for: " + ", ".join(missing))
        _CACHE[PATH] = d
    return _CACHE[PATH]


def language(lang):
    l = str(lang or "").strip().lower().replace("_", "-").split("-")[0]
    if l not in LANGS:
        raise NotesError(f"no notes in language {lang!r}: only {', '.join(LANGS)}")
    return l


def line1(kind, lang="en"):
    if kind not in KINDS:
        raise NotesError(f"unknown kind {kind!r}: only {', '.join(KINDS)}")
    return data()["line1"][kind][language(lang)]


def line2(lang="en"):
    return data()["line2"][language(lang)]


def line2_short(lang="en"):
    """Line 2 cut into its sentences, for a layout that shows them on separate lines. Never leave one out."""
    return re.split(r"(?<=[.!?])\s+", line2(lang))


# ---------------- what a text already has ----------------
def _flat(s):
    return re.sub(r"\s+", " ", str(s).replace("’", "'").replace("‘", "'").replace("\u00a0", " ").replace("\u202f", " ")).strip().lower()


_AI = r"(?:\bai\b|\bia\b|artificial intelligence|intelligenza artificiale|inteligencia artificial|intelligence artificielle)"
_GEN = r"(?:generat\w+|generad\w+|génér\w+|gener\w+|synthetic|sintetic\w+|sintétic\w+|synthétique\w*)"
_PRES = r"(?:presenters?|presentatric\w+|presentator\w+|presentador\w*|présentatric\w+|présentateur\w*)"
_VOICE = r"(?:voices?|voc[ei]|voz|voces|voix)"
_NOTREAL = r"(?:not (?:a )?real pe\w+|not (?:an? )?real person|non (?:è|sono) (?:una )?person[ae] real[ei]|no (?:es|son) (?:una )?personas? reale?s?|pas (?:une |des )?personnes? réelles?)"
_NEG = re.compile(r"\b(?:no|not|without|never|non|nessun\w*|senza|sin|ningun\w*|ningún|sans|ne|aucune?)\b[^.]{0,60}" + _AI, re.I)


def _sentences(text):
    return [s for s in re.split(r"(?<=[.!?])\s+|\n+", str(text)) if s.strip()]


def _says(text, what):
    """One sentence that says: <what> is made with AI (presenter or voice), and does not deny it."""
    for s in _sentences(text):
        f = _flat(s)
        if re.search(_AI, f) and re.search(_GEN, f) and re.search(what, f) and not _NEG.search(f):
            return True
        # a question, a title or a subject about AI is not a note: "An AI voice agent for the help desk" has no "generated"
    return False


def has_line1(text, kind, lang=None):
    """The note is there: word for word in this language, or an older sentence with the full same meaning."""
    f = _flat(text); langs = [language(lang)] if lang else LANGS
    if any(_flat(line1(kind, l)) in f for l in langs):
        return True
    if kind in ("presenter", "presenter_m"):
        other = "presenter_m" if kind == "presenter" else "presenter"
        return any(_flat(line1(other, l)) in f for l in langs) or \
            (_says(text, _PRES) and _says(text, _VOICE) and bool(re.search(_NOTREAL, f)))
    if kind == "voice":
        return any(_flat(line1(k, l)) in f for k in ("presenter", "presenter_m") for l in langs) or _says(text, _VOICE)
    return False


def has_line2(text, lang):
    return _flat(line2(lang)) in _flat(text)


def kind_from(text):
    """presenter when the text says that an AI-generated presenter is shown, voice when it says only the voice is, None when it says neither.
    The masculine form is used for Mark; in English both are the same words."""
    if any(_flat(line1(k, l)) in _flat(text) for k in ("presenter", "presenter_m") for l in LANGS) or _says(text, _PRES):
        if re.search(r"presenter voices? (?:is|are) ", _flat(text)) and not re.search(r"\b(?:is|are) an? ai-generated presenter", _flat(text)):
            return "voice"                       # "The presenter voices are AI-generated": nobody is shown
        men = re.search(r"\bmark\b", _flat(text)) and not re.search(r"\b(?:ada|mei)\b", _flat(text))
        return "presenter_m" if men else "presenter"
    return "voice" if _says(text, _VOICE) else None


# ---------------- adding ----------------
def _renew(text):
    """Old words of a note (kept under "previous" in the wording file) become the present words."""
    prev = data().get("previous") or {}
    pairs = [(o, line2(l)) for l, v in (prev.get("line2") or {}).items() for o in v] + \
            [(o, line1(k, l)) for k, q in (prev.get("line1") or {}).items() for l, v in q.items() for o in v]
    for old, new in sorted(pairs, key=lambda p: -len(p[0])):
        if old.strip() and old != new:
            text = text.replace(old, new)
    return text


def has_exact_line1(text, kind, lang):
    """The present words of the wording file are there. The presenter note also covers the voice."""
    return any(_flat(line1(k, lang)) in _flat(text) for k in {kind, *(("presenter", "presenter_m") if kind != "image" else ())})


def drop_older(text):
    """The text without the older sentences that say the same as the voice note."""
    old = [s for l in LANGS for s in (data().get("older_line1") or {}).get(l, [])]
    new = text
    for s in old:
        new = re.sub(r"(?<!\w)" + re.escape(s).replace("'", "['’]") + r"[ \t]*", "", new)
    return text if new == text else re.sub(r"\n{3,}", "\n\n", re.sub(r"[ \t]+\n", "\n", new)).strip()


_COPY = re.compile(r"[ \t]*(?:©|\(c\))[ \t]*(?:20\d\d[ \t]+)?SCAITECHS LTD\.?(?=[ \t]*(?:\n|$))", re.I)


def description_with_notes(text, lang="en", kind="voice", limit=LIMIT, hashtags_last=True):
    """The text with line 1 (only when kind is given) and line 2, each once, before a closing line of #hashtags."""
    lang = language(lang)
    if kind is not None and kind not in KINDS:
        raise NotesError(f"unknown kind {kind!r}: only {', '.join(KINDS)}, or None when no AI was used")
    t = _renew(str(text or "").replace("\r\n", "\n")).strip(); add = []
    if kind in ("voice", "presenter", "presenter_m"):
        t = drop_older(t)
    if kind and not has_exact_line1(t, kind, lang):
        add.append(line1(kind, lang))
    if not has_line2(t, lang):
        t = re.sub(r"\n{3,}", "\n\n", "\n".join(_COPY.sub("", x) for x in t.split("\n"))).strip()    # the same copyright is not shown twice
        add.append(line2(lang))
    if add:
        m = re.search(r"(?:^|\n)[ \t]*((?:#\w+[ \t]*)+)$", t) if hashtags_last else None
        body, tail = (t[:m.start()].rstrip(), m.group(1).strip()) if m else (t, "")
        t = "\n\n".join(x for x in (body, "\n".join(add), tail) if x)
    bad = check(t, lang, kind, limit)
    if bad:
        raise NotesError("; ".join(bad))
    return t


def size(text):
    return len(str(text).encode("utf-8"))


def check(text, lang="en", kind="voice", limit=LIMIT):
    """Problems in plain words; empty = the text has what it must have."""
    lang = language(lang); out = []
    if kind and not has_line1(text, kind, lang):
        out.append(f"the AI note ({kind}, {lang}) is missing")
    if not has_line2(text, lang):
        out.append(f"the protection line ({lang}) is missing")
    for l in LANGS:
        n = _flat(text).count(_flat(line2(l)))
        if n > 1 or (n and l != lang):
            out.append(f"the protection line ({l}) is there {n} times" if l == lang else f"the protection line is in {l}, the text is {lang}")
    if limit and size(text) > limit:
        out.append(f"the text is {size(text)} bytes long with the notes, the limit is {limit}: shorten it by hand")
    return out


# ---------------- upload ----------------
# older sentences that say exactly the same as the voice note: an upload gets the central words in their place, as youtube_notes.py does for
# the videos already on YouTube. So one change of the wording file reaches the waiting uploads too. Any other older wording stays.
OLD_VOICE = re.compile(r"The (?:voice in this video is|presenter voices are) AI-generated\.[ \t]*")


def renew_voice(text, lang, kind):
    if kind and _flat(line1(kind, lang)) not in _flat(text) and (kind == "voice" or not has_line1(text, kind, lang)):
        text = re.sub(r"\n{3,}", "\n\n", re.sub(r"[ \t]+\n", "\n", OLD_VOICE.sub("", text))).strip()
    return text


def for_upload(desc, lang="en-GB", ai=None, kind=None):
    """(description, AI label true/false) for an upload. ai: True or False as the job says it; None = not said, then AI, because every
    voice of this factory is AI. False (a real person's own voice) never gets line 1, and stops when the text itself says AI."""
    said = kind_from(desc)
    if ai is False:
        if said or kind:
            raise NotesError("the job says no AI, but the description says AI: correct one of them")
        return description_with_notes(desc, lang, None), False
    kind = kind or said or "voice"
    return description_with_notes(renew_voice(str(desc or ""), lang, kind), lang, kind), True


def main(a):
    if len(a) >= 3 and a[0] == "check":
        bad = check(open(a[1], encoding="utf-8").read(), a[2], a[3] if len(a) > 3 else None)
        print("\n".join(bad) or "complete"); return 1 if bad else 0
    if a and a[0] == "dry-run":
        for p in a[1:] or [os.path.join(ROOT, "uploads", x) for x in ("nw_clips_details.json", "ada_strategy_clips_details.json")]:
            n = dict(items=0, line1_new=0, line1_replaces_older_sentence=0, line1_already=0, line2_added=0, line2_already=0, too_long_bytes=0, over_5000_characters=0, longest_characters=0, longest_bytes=0)
            for k, r in json.load(open(p, encoding="utf-8")).items():
                if not isinstance(r, dict) or "description" not in r:
                    continue
                d = r["description"]; l = r.get("lang") or r.get("language") or "en"; kd = kind_from(d) or "voice"; n["items"] += 1
                n["line1_already" if _flat(line1(kd, l)) in _flat(d) else "line1_replaces_older_sentence" if OLD_VOICE.search(d) else "line1_new"] += 1
                n["line2_already" if has_line2(d, l) else "line2_added"] += 1
                t = description_with_notes(renew_voice(d, l, kd), l, kd, limit=None); n["longest_characters"] = max(n["longest_characters"], len(t)); n["longest_bytes"] = max(n["longest_bytes"], size(t))
                n["over_5000_characters"] += len(t) > 5000
                if size(t) > LIMIT:
                    n["too_long_bytes"] += 1; print("too long:", k, size(t))
                assert description_with_notes(t, l, kd, limit=None) == t, f"{k}: a second pass changed the text"
            print(os.path.basename(p), json.dumps(n))
        return 0
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
