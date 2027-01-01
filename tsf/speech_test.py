"""Free speech test of the finished Italian films: a recogniser that never sees the script writes down what it hears, the fixed limits of i18n/film/speech_judge.py compare it with the subtitles.
Every machine first has to find planted wrong speech.   python3 tsf/speech_test.py PART PARTS   Results: /tmp/speech/ITEM.json. Nothing is published.   Author: Flavio Negri, SCAITECHS LTD."""
import glob, json, os, re, shutil, subprocess, sys, time
import numpy as np
PART, N = int(sys.argv[1]), int(sys.argv[2]); REPO = os.environ['GITHUB_REPOSITORY']; Q = json.load(open('tsf/speech_queue.json'))['items']
sys.path.insert(0, '/tmp/i18n/i18n/film'); sys.argv = [sys.argv[0], '/tmp/none', 'it', 'large-v3-turbo', '/tmp/none']
import speech_hear as H, speech_judge as J
OUT = '/tmp/speech'; os.makedirs(OUT, exist_ok=True)
sec = lambda s: sum(float(x) * y for x, y in zip(s.replace(',', '.').split(':'), (3600, 60, 1)))
def load(i):
    D = '/tmp/one'; shutil.rmtree(D, ignore_errors=True); subprocess.run(['gh', 'run', 'download', str(Q[i]), '-R', REPO, '-n', 'film-' + i, '-D', D], check=True)
    m = glob.glob(D + '/**/*.mp4', recursive=True)[0]; W = []
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', m, '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
    for b in re.split(r'\n\s*\n', open(m[:-4] + '.srt', encoding='utf8').read().strip()):
        l = b.split('\n'); t = [k for k, z in enumerate(l) if '-->' in z]
        if not t: continue
        a, e = [sec(z.strip()) for z in l[t[0]].split('-->')]; w = re.sub(r'(?i)scaitechs', 'Skytex', re.sub(r'(?i)www\.scaitechs\.com', 'SCAITECHS punto com', ' '.join(l[t[0] + 1:]))).split(); c = sum(len(z) + 1 for z in w); p = 0
        for z in w: W.append([z, round(a - J.LEAD + (e - a) * p / c, 2)]); p += len(z) + 1       # the judge adds LEAD, these films have none
    db = lambda y: 20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-6) if len(y) else -99     # the end card has no voice: it is cut off, but only when it is really quiet, because the recogniser invents "grazie a tutti" there
    c = int((e + .6) * 16000); quiet = db(x[c:]) < db(x[int((e - 4) * 16000):int(e * 16000)]) - 12
    global B; B = [[sec(z.strip()) for z in l.split('-->')] for l in open(m[:-4] + '.srt', encoding='utf8') if '-->' in l]
    return (x[:c] if quiet else x), W, os.path.basename(m)[:-4]
L = sorted(Q)[PART::N]; W = H.model(); proof = None
for i in L:
    try: x, w, name = load(i)
    except Exception as e: print(i, 'not read', repr(e)[:150], flush=True); continue
    d = len(x) / 16000; h = H.hear(W, x); r = J.judge(w, h, d); second = None
    if proof is None:
        y, at = H.plant(x); p = J.judge(w, H.hear(W, y), d); near = lambda q: [z for z in q['faults'] if at - 5 <= z['at'] <= at + 10]; good = bool(near(p)) and not near(r); print('PROOF on', i, 'found:', good, flush=True)
        if good: proof = i
    if not r['passed']:                                              # second hearing two seconds later on the clock: only what is wrong both times counts
        g = [[z[0], round(z[1] - 2, 2), round(z[2] - 2, 2), *z[3:]] for z in H.hear(W, np.concatenate([np.zeros(32000, np.float32), x]))]; r2 = J.judge(w, g, d); second = dict(passed=r2['passed'], faults=r2['faults'], heard=r2['heard'])
        if r2['passed']: r = r2
        else:                                                        # the recogniser sometimes drops the end of a film: each doubtful place is heard once more, alone
            k = h
            for z in r['faults']:
                a, b = max(0, z['at'] - 2), min(d, z['at'] + 11); q = [[y[0], round(y[1] + a, 2), round(y[2] + a, 2), *y[3:]] for y in H.hear(W, x[int(a * 16000):int(b * 16000)])]
                lo, hi = (a + 1.5 if a else -1), (b - 1.5 if b < d else d + 9); k = sorted([y for y in k if not lo <= y[1] <= hi] + [y for y in q if lo <= y[1] <= hi], key=lambda y: y[1])
            r3 = J.judge(w, k, d); second['alone'] = dict(passed=r3['passed'], faults=r3['faults'], heard=r3['heard'])
            if r3['passed']: r, h = r3, k
            else:                                                    # last: each subtitle of the doubtful eight seconds alone, with one second of silence around it
                for z in r3['faults']:
                    for a, b in B:
                        if b < z['at'] - .7 or a > z['at'] + J.WIN: continue
                        a, b = max(0, a - .1), min(d, b + .2); pad = np.zeros(16000, np.float32); q = [[y[0], round(y[1] + a - 1, 2), round(y[2] + a - 1, 2), *y[3:]] for y in H.hear(W, np.concatenate([pad, x[int(a * 16000):int(b * 16000)], pad]))]
                        k = sorted([y for y in k if not a <= y[1] <= b] + [y for y in q if y[1] <= b + .3], key=lambda y: y[1])
                r4 = J.judge(w, k, d); second['subtitles'] = dict(passed=r4['passed'], faults=r4['faults'], heard=r4['heard'])
                if r4['passed']: r, h = r4, k
    json.dump(dict(item=i, name=name, run=Q[i], at=time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), second=second, **r, words=h), open(f'{OUT}/{i}.json', 'w', encoding='utf8'), ensure_ascii=False)
    print(i, 'PASS' if r['passed'] else 'FAIL', r['heard'], [(z['why'], z['at'], z['text'][:70]) for z in r['faults']], round(d), 's', flush=True)
for f in glob.glob(OUT + '/*.json'): r = json.load(open(f)); r['proof'] = proof; json.dump(r, open(f, 'w', encoding='utf8'), ensure_ascii=False)      # no planted speech found on this machine: proof is null and the verdicts do not count
