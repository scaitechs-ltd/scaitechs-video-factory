"""review.py ITEM FILM_DIR OUT_DIR: Gemini watches and hears the whole finished film. Writes the files that the two existing publishers read
(long films: result.json, tools/publish_long_v5.py; shorts and reels: NAME.review.json and NAME.txt, nw_clips_web_storage.yml). Publishes nothing."""
import datetime, glob, json, os, re, shutil, subprocess, sys, time, requests
import common as C
API = 'https://generativelanguage.googleapis.com'; KEY = os.environ['GEMINI_API_KEY']; MODELS = ['gemini-flash-lite-latest'] if '-long' not in sys.argv[1] else ['gemini-flash-latest', 'gemini-flash-lite-latest']   # the strong model has 20 calls a day, shared with the Italian films
P = '''You are an independent, strict reviewer of films by SCAITECHS LTD, a UK IT consultancy, about testing, workflows around an ERP and trust in data. Watch and LISTEN to the whole film (review copy, small, 4 pictures a second). Judge:
1 Picture against words: wrong, misleading or contradicting pictures; a clip that does not fit the words at all; a real person's face shown beside words that blame, accuse or speak of fraud, illness or crime; a visible brand, logo, child, patient, police or military; anything at the wrong time (over 2 seconds).
2 Accuracy: is what is said and written right, and supported by the ARTICLE below? Numbers must add up. No promise, no advice on the law of the viewer's own case.
3 Text: British spelling, cut off, overlapping, unreadable, empty scenes, leftover production notes.
4 Voice: cut or repeated words, mispronounced terms. SCAITECHS is spoken Sky Tecks, SQL may be sequel.
5 Rhythm: static, boring, confusing or crowded parts. Does the first scene hook within 3 seconds?
Do not report: low picture quality or choppy movement of the review copy, items that appear one by one, that the voice is AI-generated, that examples are invented (both are labelled), DB2, ORACLE, SQL SERVER in capitals, the closing card.
Severity: high = a viewer would be misled, hurt or could not read or understand; medium = should be fixed; low = taste. verdict GREEN only if nothing is high. score 1 to 10 for how engaging and clear it is.
Before judging, prove that you watched: for the moments under CHECK POINTS give the exact on-screen text you see and the words you hear. Name the weakest moments as low issues even when the film is good. JSON only.'''
if C.LANG == 'it': P = P.replace('3 Text: British spelling,', '3 Text: the film is in ITALIAN. Judge as a strict native Italian editor: grammar, agreement, natural spoken Italian, no translated English, words on the screen that fit the speech; English product and IT terms are correct in English; slogans stay in English. Also').replace('4 Voice:', '4 Voice: native Italian, English terms understandable;') + ' Write the details in English and quote the Italian words.'
S = {'type': 'OBJECT', 'properties': {'verdict': {'type': 'STRING', 'enum': ['GREEN', 'NOT_GREEN']}, 'score': {'type': 'NUMBER'}, 'best': {'type': 'STRING'}, 'proof': {'type': 'ARRAY', 'items': {'type': 'OBJECT', 'properties': {x: {'type': 'STRING'} for x in ('time', 'seen', 'heard')}, 'required': ['time', 'seen', 'heard']}}, 'issues': {'type': 'ARRAY', 'items': {'type': 'OBJECT', 'properties': {**{x: {'type': 'STRING'} for x in ('time', 'type', 'detail')}, 'severity': {'type': 'STRING', 'enum': ['low', 'medium', 'high']}}, 'required': ['time', 'type', 'detail', 'severity']}}}, 'required': ['proof', 'verdict', 'score', 'issues']}
H = {'x-goog-api-key': KEY}
def ask(parts):
    why = []
    for m in MODELS:
        for a in range(6):
            r = requests.post(f'{API}/v1beta/models/{m}:generateContent', headers=H, json={'contents': [{'role': 'user', 'parts': parts}], 'generationConfig': {'responseMimeType': 'application/json', 'responseSchema': S, 'temperature': .2, 'mediaResolution': 'MEDIA_RESOLUTION_LOW'}}, timeout=900)
            if r.status_code == 200:
                try: t = ''.join(p.get('text', '') for p in r.json()['candidates'][0]['content']['parts'] if not p.get('thought')); return m, json.loads(t[t.index('{'):t.rindex('}') + 1])
                except Exception as e: why.append(f'{m}: unusable answer {type(e).__name__}'); continue
            q = re.findall(r'"quota(?:Id|Value)": "([^"]+)', r.text); d = re.search(r'"retryDelay": "(\d+)', r.text); why.append(f'{m}: {r.status_code} {q or r.text[:160]!r}'); print(why[-1], flush=True)
            if r.status_code == 429 and any('PerDay' in x for x in q): break
            if r.status_code in (429, 500, 503): time.sleep(int(d[1]) + 3 if d else 30 * (a + 1)); continue
            break
    return None, {'verdict': 'NOT_REVIEWED', 'why': why}
def main(item, d, out):
    os.makedirs(out, exist_ok=True); R = json.load(open(d + '/result.json')); N = R['name']; f = f'{d}/{N}.mp4'; k = item.split('-')[0]; dur = R['automatic']['duration']; sm = '/tmp/small.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-vf', 'scale=%s,fps=4' % ('960:-2' if item.endswith('long') else '540:-2'), '-c:v', 'libx264', '-crf', '28', '-preset', 'veryfast', '-ac', '1', '-c:a', 'aac', '-b:a', '64k', sm], check=True)
    CP = [dur * q for q in (.06, .17, .29, .41, .53, .66, .78, .9)]; srt = open(f'{d}/{N}.srt', encoding='utf-8').read()
    r = requests.post(f'{API}/upload/v1beta/files', headers={**H, 'X-Goog-Upload-Protocol': 'resumable', 'X-Goog-Upload-Command': 'start', 'X-Goog-Upload-Header-Content-Length': str(os.path.getsize(sm)), 'X-Goog-Upload-Header-Content-Type': 'video/mp4'}, json={'file': {'display_name': item}}, timeout=60); r.raise_for_status()
    i = requests.post(r.headers['X-Goog-Upload-URL'], data=open(sm, 'rb'), headers={'X-Goog-Upload-Offset': '0', 'X-Goog-Upload-Command': 'upload, finalize'}, timeout=900).json()['file']
    for _ in range(120):
        if i.get('state') != 'PROCESSING': break
        time.sleep(5); i = requests.get(f"{API}/v1beta/{i['name']}", headers=H, timeout=60).json()
    art = open(f'{C.H}/articles/{k}.md', encoding='utf-8').read()[:40000] if os.path.exists(f'{C.H}/articles/{k}.md') else ''
    m, v = ask([{'file_data': {'mime_type': 'video/mp4', 'file_uri': i['uri']}}, {'text': P + f"\nTitle: {R['title']}. Length {dur / 60:.1f} minutes. Today is {datetime.date.today()}. CHECK POINTS: {', '.join(f'{int(x // 60):02d}:{int(x % 60):02d}' for x in CP)}\n\nARTICLE:\n{art}"}])
    requests.delete(f"{API}/v1beta/{i['name']}", headers=H, timeout=60)
    cue = [(sum(float(x) * y for x, y in zip(a.replace(',', '.').split(':'), (3600, 60, 1))), t) for a, t in re.findall(r'(\d\d:\d\d:\d\d,\d+) --> [^\n]+\n((?:.+\n?)+)', srt)]
    def ok(p, t): a = set(re.findall('[a-zàèéìòù]{4,}', p.get('heard', '').lower())); b = {w for s, x in cue if t - 14 <= s <= t + 14 for w in re.findall('[a-zàèéìòù]{4,}', x.lower())}; return bool(a) and len(a & b) / len(a) >= .5
    n = sum(ok(p, t) for p, t in zip(v.get('proof', []), CP)); v['proof_ok'] = f'{n}/8'; high = [x for x in v.get('issues', []) if x.get('severity') == 'high']; R['film'] = dict(model=m, **v); R['when'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    R['verdict'] = 'GREEN' if v.get('verdict') == 'GREEN' and not high and n >= 5 and R['automatic']['pass'] and R['listening']['pass'] else 'NOT_REVIEWED' if m is None else 'NOT_GREEN'
    for x in glob.glob(d + '/*'): shutil.copy(x, out)
    ch = []
    for c in json.load(open(d + '/meta.json')).get('chapters', []):
        if not ch or c['at'] - ch[-1]['at'] >= 32: ch.append(dict(title=c['title'][:60], at=round(c['at'], 1) if ch else 0))
    R['chapters'] = ch; json.dump(R, open(out + '/result.json', 'w'), indent=1, ensure_ascii=False)
    J = json.load(open(out + '/meta.json')); z = json.load(open(C.H + '/meta.json'))[k]; J.update(tags=z['tags'], area=z['area'], description=z['description'], page='https://www.scaitechs.com/' + z['slug']); json.dump(J, open(out + '/meta.json', 'w'), indent=1, ensure_ascii=False)
    if not item.endswith('long'): json.dump(dict(name=N, verdict=R['verdict'], model=m, at=R['when'], seconds=dur, issues=v.get('issues', []), score=v.get('score')), open(f'{out}/{N}.review.json', 'w'), indent=1); open(f'{out}/{N}.txt', 'w').write(f"{N} {'PASS' if R['automatic']['pass'] and R['listening']['pass'] else 'FAIL'} | {json.dumps(R['automatic'])}\n")
    print(item, N, R['verdict'], 'score', v.get('score'), 'proof', v['proof_ok'], 'high', len(high)); [print('  ', x['severity'], x['time'], x['type'], '|', x['detail']) for x in v.get('issues', [])]
if __name__ == '__main__': main(*sys.argv[1:4])
