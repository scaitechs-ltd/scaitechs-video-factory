#!/usr/bin/env python3
"""The picture library of visual v4 and the rules about pictures in a film. No AI, no network.

  python3 -m variety.pictures [story.json ...]  checks stories; without a story, checks the library itself
  pictures.get('id')                            one record of variety/photos/library.json
  pictures.problems(story, recent)              every broken rule in plain sentences; empty = pass

A beat names its pictures with "photo": id or "photos": [ids], and a moving clip with "clip": id or "clips": [ids]; a record whose kind is
'clip' or whose file is a video is a clip wherever it is named. Pictures and clips are counted separately; people and places in both.
recent: films already out, oldest first: {"id", "photos": [ids], "date": "2026-12-30"}. File: variety/photos/used.json, see recent_films().
Extra fields a record may have: face_ok (a visible face may be shown), person (a name-free id, the same for every picture of one
person), minors, uniform and logo (what the vision check found; true refuses the picture)."""
import datetime, json, os, re, sys
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); LIBRARY, USED = (os.path.join(ROOT, 'variety', 'photos', f) for f in ('library.json', 'used.json'))
LEAST = {'long': dict(real=14, people=5, place=4, clips=5), 'short': dict(real=6, people=2, place=2, clips=2), 'reel': dict(real=4, people=1, place=1, clips=2)}
WORDS = dict(real='real pictures', people='with people', place='with a city or real place', clips='moving clips')
LICENCES = re.compile(r'^(CC0( 1\.0)?|Public domain|CC BY( \d\.\d)?|Pexels( Licen[cs]e)?|Pixabay( (Content )?Licen[cs]e)?|Unsplash( Licen[cs]e)?|AI-generated)$', re.I)
AI_LABEL = 'Acted scene, AI-generated people'; SIDE, GAP, DAYS, VERSION = 1080, 20, 92, 'Version 4.0'
PEOPLE = ('none', 'back', 'far', 'side', 'face')
MONTH = re.compile(r'\b(January|February|March|April|May|June|July|August|September|October|November|December) 20\d\d\b')
# words next to which nobody recognisable may be seen
NEGATIVE = re.compile(r'\b(mistak(e|es|en)|errors?|wrong(ly)?|fail(s|ed|ing|ures?)?|breach(es|ed)?|(cost )?overr[ua]ns?|over budget|overspen(d|t|ding)|ill|illness(es)?|sick(ness)?|disease|injur(y|ies|ed)|accidents?|deaths?|died'
                      r'|crim(e|es|inal|inals)|fraud(ulent)?|theft|stolen|steal(s|ing)?|corrupt(ed|ion)?|negligen(t|ce)|blam(e|ed|es)|guilty|lawsuits?|arrest(ed)?|hack(ed|ers?))\b', re.I)
BANNED = re.compile(r'\b(child|children|kids?|bab(y|ies)|toddlers?|teen(s|agers?)?|schoolchildren|pupils?|patients?|police(man|men|woman|women)?|military|soldiers?|army|troops)\b', re.I)
BRAND = re.compile(r'\b(logos?|liver(y|ies)|trademarks?|brand names?|branded)\b', re.I)
_T = r'(visible |readable |recognisable )?(' + BANNED.pattern.replace(r'\b', '') + '|' + BRAND.pattern.replace(r'\b', '') + ')'
CLEARED = re.compile(rf'\b(no|without|not any) {_T}((, (no )?{_T})*,? (or|and|nor) (no )?{_T})?\b|\b(logos?|brand names?) (\w+ )?(removed|blurred|hidden|painted out|cropped)\b', re.I)       # 'no logos', 'logo blurred'
OURS = re.compile(r"\b(?i:our|my) (\w+ )?(teams?|staff|engineers?|technicians?|colleagues?|people|consultants?|experts?|specialists?|clients?|customers?|founder|director)\b|\b(?i:meet|my name is) [A-Z][a-z]+|\b(?i:this is) [A-Z][a-z]+,")
NAMED = re.compile(r'\b[A-Z][a-z]+ [A-Z][a-z]+, (the )?([A-Za-z]+ )?(?i:engineer|manager|director|technician|analyst|supervisor|planner|consultant|CEO|CFO|CIO|officer|head)\b')
INVENTED = re.compile(r'\b(invented|imaginary|fictional|scenario|worked example|case study|example (company|client|site))\b', re.I)
NOT_WORDS = {'kind', 'photo', 'photos', 'clip', 'clips', 'icon', 'credit', 'credits', 'music', 'mp3', 'ssml', 'sfx', 'tone', 'focus'}

# ---------- library ----------
def load(path=None):
    try: L = json.load(open(path or LIBRARY, encoding='utf-8'))
    except FileNotFoundError: return []
    return L if isinstance(L, list) else L.get('photos', [])
def get(id, library=None): return next((r for r in (load() if library is None else library) if r.get('id') == id), None)
def recent_films(path=None):
    """Films already out, oldest first. The file does not have to exist."""
    try: return json.load(open(path or USED, encoding='utf-8'))
    except FileNotFoundError: return []

def is_clip(r): return r.get('kind') == 'clip' or str(r.get('file', '')).lower().endswith(('.mp4', '.mov', '.webm'))
def shown(beat):
    """Ids named by one beat, in order."""
    out = []
    for k in ('photo', 'photos', 'clip', 'clips'): v = beat.get(k) or []; out += [v] if isinstance(v, str) else list(v)
    return out
def used(story):
    """Ids shown in the whole film. A picture that simply stays on screen in the next beat counts once."""
    out, before = [], []
    for b in story.get('beats', []): now = shown(b); out += [i for i in now if i not in before]; before = now
    return out
def strings(x):
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for k, v in x.items():
            if k not in NOT_WORDS: yield from strings(v)
    elif isinstance(x, (list, tuple)):
        for v in x: yield from strings(v)
def words_of(story, b):
    """Everything read or heard during a beat, without photo credits."""
    said = ' '.join(w[0] for w in story.get('words', []) if b.get('t0', 0) <= w[1] < b.get('t1', 0)) if 't0' in b else ''
    return ' | '.join([s for s in strings(b) if not s.startswith('Photo:') and s != AI_LABEL] + [said])

# ---------- one picture ----------
def record_problems(r):
    """Whether a picture may be used at all, in any film."""
    out = []; n = f"picture {r.get('id', '?')}"; lic = str(r.get('licence') or '').strip(); px = r.get('px') or []; who = r.get('people')
    if r.get('kind') not in ('photo', 'ai_people', 'clip'): out.append(f"{n}: kind must be photo, ai_people or clip, not {r.get('kind')!r}")
    if who not in PEOPLE: out.append(f'{n}: people must be one of {", ".join(PEOPLE)}, not {who!r}')
    if not lic: out.append(f'{n} has no licence')
    elif not LICENCES.match(lic): out.append(f'{n}: the licence {lic!r} is not on the allowed list')
    elif (lic.lower() == 'ai-generated') != (r.get('kind') == 'ai_people'): out.append(f"{n}: the licence {lic} does not fit the kind {r.get('kind')}")
    if lic.upper().startswith('CC BY') and not r.get('author'): out.append(f'{n}: CC BY needs the name of the author')
    if len(px) != 2: out.append(f'{n}: the size in pixels is missing')
    elif min(px) < SIDE: out.append(f'{n}: the shortest side is {min(px)} px, minimum {SIDE}')
    if who == 'face' and r.get('kind') != 'ai_people' and r.get('face_ok') is not True: out.append(f'{n} shows a real face without face_ok')
    text = CLEARED.sub(' ', f"{r.get('title', '')}. {r.get('note', '')}")
    if r.get('minors') or r.get('uniform') or BANNED.search(text): out.append(f'{n} shows children, patients, police or military')
    if r.get('logo') or BRAND.search(text): out.append(f'{n} shows a brand')
    return out

# ---------- one film ----------
def _day(x):
    try: return datetime.date.fromisoformat(str(x)[:10])
    except ValueError: return None

def end_problems(story, drawn=None):
    B = story.get('beats') or [{}]; b = B[-1]; out = []
    if b.get('kind') != 'end': return ['the last beat must be the end card (kind end)']
    if str(b.get('version')) != VERSION.split()[1]: out.append(f'the end card must have version "{VERSION.split()[1]}"')
    d = MONTH.search(f"{b.get('month', '')} {b.get('year', '')} {b.get('date', '')}")
    if not d: out.append('the end card needs a month and a year, for example December 2026')
    elif drawn is not None and not (VERSION in ' | '.join(drawn.get('end', ())) and d.group() in ' | '.join(drawn.get('end', ()))): out.append(f'the end card does not show "{VERSION}" and "{d.group()}"')
    return out

def problems(story, recent=(), library=None, drawn=None):
    """drawn: what variety/check.py saw on screen, {"all": texts, "end": texts, beat number: texts}. Without it, the label for AI people
    and the credit of a CC BY picture are looked for in the story itself."""
    try: lib = {r.get('id'): r for r in (load() if library is None else library)}
    except ValueError as e: return [f'the picture library cannot be read: {e}']
    out, ids, B = [], used(story), story.get('beats', []); sample = bool(story.get('sample')); have = {i: lib[i] for i in ids if i in lib}; labelled = set()
    out += [f'picture {i} is not in variety/photos/library.json' for i in dict.fromkeys(ids) if i not in lib]
    for i, r in have.items(): out += record_problems(r) + ([f'picture {i} is for samples only'] if r.get('sample_only') and not sample else [])
    out += [f'picture {i} is used {k} times in this film' for i, k in Counter(ids).items() if k > 1]
    for k, b in enumerate(B):
        text = words_of(story, b); said = NEGATIVE.search(text)
        for i in shown(b):
            r = lib.get(i)
            if not r or r.get('people') in (None, 'none'): continue
            real = r.get('kind') != 'ai_people'; where = f'beat {k + 1}, picture {i}'
            if real and r['people'] in ('face', 'side') and said: out.append(f'{where}: a recognisable person next to the word {said.group()!r}: show hands, a back, a silhouette or a machine')
            if OURS.search(text) or NAMED.search(text) or any(b.get(f) for f in ('name', 'role', 'speaker')): out.append(f'{where}: the person must not be introduced by name, as our staff or as a client')
            if real and r['people'] == 'face' and INVENTED.search(text): out.append(f'{where}: a real face must not stand for a person of an invented story')
            if not real:
                if AI_LABEL in (drawn.get(k, ()) if drawn is not None else list(strings(b))): labelled.add(i)
                else: out.append(f'{where}: the words "{AI_LABEL}" must be on screen')
    seen = ' | '.join(drawn['all']) if drawn is not None else json.dumps(story, ensure_ascii=False)
    out += [f"picture {i} is CC BY: the credit \"Photo: {r['author']}\" must be shown" for i, r in have.items() if str(r.get('licence')).upper().startswith('CC BY') and r.get('author') and r['author'] not in seen]
    # earlier films
    R = [f for f in recent if f.get('id') != story.get('id')]
    for n, f in enumerate(reversed(R[-GAP:]), 1): out += [f"picture {i} was in {f.get('id', '?')}, {n} films ago: {GAP} films must come between" for i in dict.fromkeys(ids) if i in (f.get('photos') or ())]
    today = _day(story.get('date'))
    for p in sorted({r['person'] for r in have.values() if r.get('person')}):
        near = [f for f in R if any((lib.get(i) or {}).get('person') == p for i in f.get('photos') or ()) and not (today and _day(f.get('date')) and abs((today - _day(f['date'])).days) > DAYS)]
        if len(near) >= 2: out.append(f'person {p} was already in {len(near)} films in three months, maximum 2')
    # how many
    length = story.get('length') or ('long' if story.get('size', '16:9') == '16:9' else 'short')
    if length not in LEAST: out.append(f'length must be long, short or reel, not {length!r}')
    elif not sample:
        real = [r for r in have.values() if r.get('kind') != 'ai_people']; n = dict(real=sum(not is_clip(r) for r in real), clips=sum(is_clip(r) for r in real), people=sum(r.get('people') in PEOPLE[1:] for r in real), place=sum(bool(r.get('place')) for r in real))
        if length == 'reel': n['people'] += sum(r.get('people') == 'face' and i in labelled for i, r in have.items() if r.get('kind') == 'ai_people')
        out += [f'{n[k]} {WORDS[k]}, a {length} film needs {v}' for k, v in LEAST[length].items() if n[k] < v]
    return out + end_problems(story, drawn)

def main():
    bad = 0
    for p in sys.argv[1:]: x = problems(json.load(open(p, encoding='utf-8')), recent_films()); bad += len(x); print(f"{'FAIL' if x else 'PASS'} {p}"); [print('  FAIL', y) for y in x]
    if not sys.argv[1:]:
        L = load(); x = [y for r in L for y in record_problems(r)] + [f'the id {i} is used {k} times' for i, k in Counter(r.get('id') for r in L).items() if k > 1]
        x += [f"picture {r.get('id')}: the file {r['file']} is missing" for r in L if r.get('file') and not any(os.path.exists(os.path.join(d, r['file'])) for d in (ROOT, os.path.dirname(LIBRARY)))]
        bad = len(x); print(f'{len(L)} pictures, {bad} problems'); [print('  FAIL', y) for y in x]
    sys.exit(bool(bad))
if __name__ == '__main__': main()
