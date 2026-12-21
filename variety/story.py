"""A story file says WHAT happens and on which words; the format module decides HOW it looks.

{"id": "evo_ep01", "title": "...", "format": "follow_token", "theme": "mri", "ground": "night", "size": "16:9",
 "speed": 1.2, "audio": [{"mp3": "episodes/x/audio/..part1.mp3", "ssml": "episodes/x/ssml/..part1.ssml"}],
 "beats": [{"on": "exact words from the narration", "kind": "<a kind of this format>", ...data for that kind...}]}

Each beat starts when its "on" words are spoken (searched forward from the previous beat; the first beat starts at 0).
load() adds "t0" and "t1" (seconds, after the speed change) to every beat and "total" to the story."""
import html, json, os, re, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def norm(s): return re.sub(r'[^a-z0-9 ]+', '', re.sub(r'\s+', ' ', s.lower().replace('-', ' '))).strip()
def spoken(path): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', open(path, encoding='utf-8').read()))).strip()
def duration(path): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]))

def words(story):
    """[(word, start, end)] over all audio parts, in seconds after the speed change."""
    try:
        from variety import align
        return align.words(story)
    except ImportError: pass
    out, t0, sp = [], 0.0, story.get('speed', 1.0)
    for a in story['audio']:
        d = duration(os.path.join(REPO, a['mp3'])) / sp; W = spoken(os.path.join(REPO, a['ssml'])).split()
        cost = [len(w) + 1.5 + (7 if w[-1] in '.?!' else 3 if w[-1] in ',;:' else 0) for w in W]; tot = sum(cost); t = t0
        for w, c in zip(W, cost): e = t + d * c / tot; out.append((w, t, e)); t = e
        t0 += d
    return out

def load(path, repo=REPO):
    s = json.load(open(path, encoding='utf-8')); w = words(s); toks = [(n, i) for i, x in enumerate(w) for n in norm(x[0]).split()]
    pos = 0; B = s['beats']
    for k, b in enumerate(B):
        q = norm(b.get('on', '')).split()
        if k == 0 and not q: b['t0'] = 0.0; continue
        for i in range(pos, len(toks) - len(q) + 1):
            if all(toks[i + j][0] == q[j] for j in range(len(q))): break
        else: raise ValueError(f"beat {k}: words not found after the previous beat: {b.get('on')!r}")
        b['t0'] = 0.0 if k == 0 else w[toks[i][1]][1]; pos = i + 1
    end = w[-1][2] if w else B[-1]['t0'] + 5
    if s.get('stop_on'):   # demo clips: stop before these words
        q = norm(s['stop_on']).split()
        for i in range(pos, len(toks) - len(q) + 1):
            if all(toks[i + j][0] == q[j] for j in range(len(q))): end = w[toks[i][1]][1]; break
    s['total'] = end
    for k, b in enumerate(B): b['t1'] = B[k + 1]['t0'] if k + 1 < len(B) else end
    s['words'] = [x for x in w if x[1] < end]
    return s
