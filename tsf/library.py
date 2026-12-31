"""library.py OUT: candidates for the picture library. For each line of lib_queries.txt up to 6 clips, three frames each, on numbered sheets to be judged by eye."""
import json, os, re, subprocess, sys, concurrent.futures as cf
import common as C, pixabay as M
out = sys.argv[1]
BAD = re.compile(r'\b(child|children|kids?|baby|boys?|girls?|teen\w*|school|patients?|hospital|doctor|nurse|police|soldier|military|army|war|weapon|gun|logo|flag|religion|church|bikini|sexy|green ?screen|chroma\w*|vector|illustration|cartoon|animation|animated|3d|render|game|bitcoin|crypto\w*|mask|covid\w*|corona\w*|virus|surgery|alcohol|beer|wine|smoking|horror)\b', re.I)
px = M.Pixabay(os.environ['PIXABAY_API_KEY'], '.media_cache'); seen = {}; os.makedirs(out + '/v', exist_ok=True)
for q in [l.strip() for l in open(C.H + '/lib_queries.txt') if l.strip()]:
    n = 0
    for h in px.search(q, 'video').get('hits', []):
        if h['id'] in seen or BAD.search(h.get('tags', '')) or h.get('duration', 0) < 6: continue
        if h.get('isAiGenerated'): continue
        v = h['videos'].get('tiny') or h['videos']['small']; seen[h['id']] = dict(id=h['id'], q=q, tags=h['tags'], author=h['user'], page=h['pageURL'], dur=h['duration'], tiny=v['url']); n += 1
        if n >= 6: break
def get(c):
    f = f"{out}/v/{c['id']}"
    try:
        open(f + '.mp4', 'wb').write(M.fetch(c['tiny'])); T = [c['dur'] * x for x in (.12, .5, .85)]
        for i, t in enumerate(T): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', f + '.mp4', '-frames:v', '1', '-vf', 'scale=320:180:force_original_aspect_ratio=increase,crop=320:180', f + f'_{i}.jpg'], check=True)
        return c
    except Exception as e: print(c['id'], e); return None
with cf.ThreadPoolExecutor(8) as x: L = [c for c in x.map(get, seen.values()) if c]
from PIL import Image, ImageDraw, ImageFont
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20); json.dump(L, open(out + '/candidates.json', 'w'), indent=1); W = 3 * 320 + 10
for s in range(0, len(L), 16):
    im = Image.new('RGB', (2 * W, 8 * 212), 'white'); d = ImageDraw.Draw(im)
    for k, c in enumerate(L[s:s + 16]):
        x, y = (k % 2) * W, (k // 2) * 212; d.text((x + 4, y + 4), f"{c['id']}  {c['q']}  {c['dur']}s", fill='black', font=F)
        for i in range(3): im.paste(Image.open(f"{out}/v/{c['id']}_{i}.jpg"), (x + i * 320, y + 30))
    im.save(f'{out}/sheet_{s // 16:02d}.jpg', quality=85)
print(len(L), 'candidates')
