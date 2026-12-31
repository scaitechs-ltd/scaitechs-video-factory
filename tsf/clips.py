"""clips.py ITEM DIR: one moving clip from Pixabay for every 'scene' (Pixabay Content License). Writes DIR/clips.json {line: {file, page, author}}."""
import json, os, re, subprocess, sys
import common as C
import pixabay as M
BAD = re.compile(r'\b(child|children|kid|kids|baby|boy|girl|teen|school|patient|hospital|doctor|nurse|police|soldier|military|army|war|weapon|gun|logo|brand|apple|iphone|macbook|google|facebook|tesla|flag|religion|church|bikini|sexy|beach|alcohol|beer|wine|smoking|cigarette|horror|cartoon|animation|3d|render|game|money|cash)\b', re.I)
WHO = re.compile(r'\b(woman|women|man|men|people|person|worker|workers|businessman|businesswoman|team|colleagues|engineer|technician|adult|employee|staff|hands?|crowd|pedestrians)\b', re.I)
OFF = re.compile(r'\b(lake|sea|ocean|mountains?|forest|nature|animal|bird|dog|cat|flowers?|sunset|boat|kayak|snow|christmas|wedding|dance|dancing|sport|football|gym|yoga|food|cooking|kitchen|coffee|music|guitar|space|galaxy|abstract|loop|background)\b', re.I)
def length(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout or 0)
def main(item, d):
    os.makedirs(d, exist_ok=True); px = M.Pixabay(os.environ['PIXABAY_API_KEY'], '.media_cache'); got = {}; b_ = f"{C.H}/ban/{item.split('-')[0]}.json"; ban = json.load(open(b_)) if os.path.exists(b_) else []; used = {'pixabay_v' + str(x) for x in ban}; seed = sum(map(ord, item))
    for i, l in enumerate(C.load(item)['lines']):
        s = l.get('show') or {}; best = None
        if s.get('kind') != 'scene': continue
        if s.get('clip'):                                                  # chosen by eye from library.json
            z = px.search_id(s['clip']); v = z['videos'].get('medium') or z['videos']['small']; best = dict(id='pixabay_v' + str(s['clip']), dl=v['url'], page=z['pageURL'], author=z['user'], tags=z['tags'])
        w = s['query'].split() if not best else []
        for q in [] if best else dict.fromkeys([s['query'], ' '.join(w[:3]), ' '.join(w[:2]), ' '.join(w[-2:]), 'people office work' if s.get('people') else 'city night lights']):
            H = [h for h in M.hits_for(px, q, 'video') if h['id'] not in used and not BAD.search(h['tags']) and (not s.get('people') or WHO.search(h['tags']))]
            stem = lambda x: {re.sub(r'(ing|ers|er|s)$', '', y) for y in re.findall(r'[a-z]{3,}', x.lower())}; Q = stem(s['query']); fit = lambda h: len(Q & stem(h['tags']))
            H = [h for h in H if fit(h) and not (OFF.search(h['tags']) and not OFF.search(s['query']))]; H.sort(key=lambda h: -fit(h))
            if H: H = [h for h in H if fit(h) == fit(H[0])][:3]; best = H[(seed + i) % len(H)]; break
        if not best: print('::warning::no clip for', item, i, s['query']); continue
        used.add(best['id']); f = f"{d}/{best['id']}.mp4"; raw = f + '.raw'; open(raw, 'wb').write(M.fetch(best['dl']))
        r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '1.2' if length(raw) > 7 else '0', '-i', raw, '-t', '14', '-an', '-vf', 'scale=-2:1080,fps=25', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-g', '12', f]); os.remove(raw)
        if r.returncode == 0: got[i] = dict(file=os.path.abspath(f), page=best['page'], author=best['author'], tags=best['tags'], query=s['query'])
    json.dump(got, open(f'{d}/clips.json', 'w'), indent=1); print(item, len(got), 'clips')
if __name__ == '__main__': main(*sys.argv[1:3])
