#!/usr/bin/env python3
"""Writes a story file for an episode outside Claude (Gemini API), checks it, and lets it correct itself.

  python3 -m variety.storyboard EPISODE [--edition N] [--dry-run]

The narration is fixed: the model only decides what is SEEN on which spoken words, using the kinds of the chosen format.
Loop: write -> variety/check.py and the format's own validation -> send the errors back -> at most 4 rounds -> save to
variety/stories/<episode>_e<N>.json, or stop with the errors (nothing half-right is kept).
Cost: a month-to-date meter in variety/storyboard_meter.json stops before VARIETY_GEMINI_CAP_USD (default 0 = switched off)."""
import argparse, datetime, glob, importlib, json, os, re, sys, urllib.request
from variety import core, story as S
from variety.render import SIZES
ROOT = S.REPO; METER = os.path.join(ROOT, 'variety', 'storyboard_meter.json')
MODEL = os.environ.get('VARIETY_MODEL', 'gemini-2.5-pro'); PRICE = (1.25, 10.0)      # USD per million tokens; check when the model changes

def audio(ep):
    c = json.load(open(os.path.join(ROOT, 'episodes', ep, 'episode.json'), encoding='utf-8')); pat = c['parts']; out = []; n = 1
    while True:
        m = pat.format(n=n); s = os.path.join(c.get('ssml_dir', 'ssml'), os.path.basename(m)[:-4] + '.ssml')
        if not all(os.path.exists(os.path.join(ROOT, 'episodes', ep, f)) for f in (m, s)): break
        out.append(dict(mp3=f'episodes/{ep}/{m}', ssml=f'episodes/{ep}/{s}')); n += 1
    if not out: raise SystemExit(f'{ep}: no narration found')
    return c, out

def problems(st, path):
    json.dump(st, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    try: s = S.load(path); F = importlib.import_module('variety.formats.' + s['format']).make(s, core.style(s['theme'], s['ground']), SIZES[s['size']])
    except Exception as e: return [str(e)[:400]]
    g = core.G(*SIZES[s['size']], scale=.25); bad = []
    for b in s['beats']:
        for t in (b['t0'] + .1, (b['t0'] + b['t1']) / 2, b['t1'] - .1):
            try: F.draw(g, max(0, t))
            except Exception as e: bad.append(f"beat {b.get('on')!r}: {str(e)[:200]}"); break
    long = [f"beat {b['on']!r} lasts {b['t1'] - b['t0']:.0f} s: add a beat" for b in s['beats'] if b['t1'] - b['t0'] > 12]
    try:
        from variety import check; bad += [str(x) for x in check.story_problems(path)]
    except (ImportError, AttributeError): pass
    return bad[:20] + long[:20]

def ask(prompt, key):
    m = json.load(open(METER)) if os.path.exists(METER) else {}; mo = datetime.date.today().isoformat()[:7]; cap = float(os.environ.get('VARIETY_GEMINI_CAP_USD') or 0)
    if m.get(mo, 0) + .15 > cap: raise SystemExit(f'cost limit reached or switched off (used {m.get(mo, 0):.2f} of {cap:.2f} USD this month)')
    body = dict(contents=[dict(role='user', parts=[dict(text=prompt)])], generationConfig=dict(responseMimeType='application/json', temperature=.7, maxOutputTokens=30000))
    r = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent', json.dumps(body).encode(), {'Content-Type': 'application/json', 'x-goog-api-key': key})
    d = json.load(urllib.request.urlopen(r, timeout=300)); u = d.get('usageMetadata', {}); inp = u.get('promptTokenCount', 0)
    m[mo] = round(m.get(mo, 0) + (inp * PRICE[0] + (u.get('totalTokenCount', inp) - inp) * PRICE[1]) / 1e6, 4); json.dump(m, open(METER, 'w'), indent=1)
    return ''.join(p.get('text', '') for p in d['candidates'][0]['content']['parts'])

def main():
    a = argparse.ArgumentParser(); a.add_argument('episode'); a.add_argument('--edition', type=int, default=1); a.add_argument('--dry-run', action='store_true'); a = a.parse_args()
    if not re.fullmatch(r'[a-z0-9_]+', a.episode) or a.episode.startswith('bsad'): raise SystemExit('unknown or not approved episode')
    from variety import director
    p = director.plan_for(a.episode, a.edition); c, parts = audio(a.episode); M = importlib.import_module('variety.formats.' + p['format'])
    demo = open(os.path.join(ROOT, 'variety', 'stories', f"demo_{p['format']}.json"), encoding='utf-8').read()
    base = dict(id=f'{a.episode}_e{a.edition}', title=c['title'], format=p['format'], theme=p['theme'], ground=p['ground'], size='16:9', speed=p.get('speed') or 1.2, audio=parts)
    if any('flavio' in S.spoken(os.path.join(ROOT, x['ssml'])).lower() for x in parts): sys.exit(f'{a.episode}: narration still names a real person as presenter; record it again first')
    text = '\n\n'.join(S.spoken(os.path.join(ROOT, x['ssml'])) for x in parts)
    prompt = f"""You are the storyboard artist of a technical academy. The narration below is final. Decide what the viewer SEES on which words.
Format: {M.TITLE}. Kinds and their data fields: {json.dumps(M.KINDS, ensure_ascii=False)}
Opening for this film: {p.get('opening', 'the problem, already moving')}.
Return only a JSON array of beats: {{"on": "4 to 8 consecutive words copied exactly from the narration, in order", "kind": "...", ...fields}}.
Rules: a new beat every 4 to 9 seconds (about 12 to 25 spoken words). Each beat shows what those words teach: an object, a change, a cause, a comparison. The world develops through the whole film. Labels of 7 words at most, never the sentence being read. Only facts that are in the narration. Made-up example values are allowed only if marked with "Invented data". DB2, ORACLE, SQL SERVER in capitals; "Maximo Application Suite" in full; British English; no company, client or person names.
A good example of this format, for its craft only:
{demo}

NARRATION:
{text}"""
    if a.dry_run: return print(prompt[:3000], f'\n... {len(prompt)} characters, {len(parts)} audio parts')
    key = os.environ.get('GEMINI_API_KEY') or sys.exit('GEMINI_API_KEY is not set'); out = os.path.join(ROOT, 'variety', 'stories', base['id'] + '.json'); err = []; last = ''
    for r in range(4):
        last = ask(prompt + ('' if not err else f'\n\nYOUR LAST ANSWER:\n{last}\n\nFIX THESE PROBLEMS and return the whole corrected array:\n- ' + '\n- '.join(err)), key)
        try: beats = json.loads(last)
        except ValueError as e: err = [f'not valid JSON: {e}']; continue
        beats = beats.get('beats', []) if isinstance(beats, dict) else beats; err = problems(dict(base, beats=beats), out); print(f'round {r + 1}: {len(beats)} beats, {len(err)} problems')
        if not err: return print('saved', out)
    os.path.exists(out) and os.remove(out); sys.exit('not good enough after 4 rounds:\n' + '\n'.join(err))
if __name__ == '__main__': main()
