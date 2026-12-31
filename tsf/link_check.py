#!/usr/bin/env python3
"""Link check for articles and guides (23 Dec 2026, asked by Flavio many times). Standard library only.

python3 tools/link_check.py inside dist              every internal link and download of the article pages exists in the build
python3 tools/link_check.py gate                     a page added after the rule needs a recorded, passed test of every outside link
python3 tools/link_check.py outside FILE.md ...      test the outside links of these texts (JSON on the last line)
python3 tools/link_check.py live SLUG ...|--all      test the live pages: internal links and downloads with a full GET, then outside links

Outside links: 404, 410 or a site that does not exist = broken, it stops the article.
401, 403, 429, 5xx or a time-out = "person", somebody opens it by hand. Never HEAD: it answered 200 for files that gave 404.
Record: articles/link_check.json {"before_rule":[slugs], "links":{address:{"result","code","date"}}}"""
import concurrent.futures as cf, datetime, glob, html, json, os, re, socket, ssl, sys, time, urllib.error, urllib.parse, urllib.request
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); REC = H + '/articles/link_check.json'
SITE = 'https://www.scaitechs.com'
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0 Safari/537.36', 'Accept': 'text/html,application/xhtml+xml,application/pdf,*/*;q=0.8', 'Accept-Language': 'en-GB,en;q=0.9'}
own = lambda u: re.match(r'https?://(www\.)?scaitechs\.com(/|$)', u)

def get(u, full=False, tries=2):
    """(result, code, address reached, bytes read)"""
    p = urllib.parse.urlsplit(u); q = urllib.parse.urlunsplit((p.scheme, p.netloc, urllib.parse.quote(p.path, safe="/%:@!$&'()*+,;=~-._"), urllib.parse.quote(p.query, safe="=&%/?:@!$'()*+,;~-._"), ''))
    code = 0; why = ''
    for n in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(q, headers=UA), timeout=30) as r:
                d = r.read() if full else r.read(65536); return 'ok', r.status, r.geturl(), len(d)
        except urllib.error.HTTPError as x:
            code = x.code
            if code in (404, 410): return 'broken', code, q, 0
        except Exception as x:
            why = str(getattr(x, 'reason', x))
            if isinstance(getattr(x, 'reason', None), socket.gaierror):
                code = -1
        time.sleep(3 + 4 * n)
    return ('broken' if code == -1 else 'person'), code or why[:80], q, 0

def md_links(t):
    t = re.sub(r'```.*?```', '', t, flags=re.S)
    return sorted({u for u in re.findall(r'\]\((https?://[^)\s]+)\)', t) if not own(u)})

def run(urls, full=False):
    out = {}; host = lambda u: urllib.parse.urlsplit(u).netloc; by = {}
    for u in urls: by.setdefault(host(u), []).append(u)
    def one(us):
        r = {}
        for u in us:
            r[u] = get(u, full)
            if not own(u): time.sleep(.4)
        return r
    parts = [v[i::4] for v in by.values() for i in range(min(4, len(v)))]
    with cf.ThreadPoolExecutor(24) as ex:
        for r in ex.map(one, parts): out.update(r)
    return out

def record(res):
    day = datetime.date.today().isoformat()
    return {u: {'result': r[0], 'code': r[1], 'date': day} for u, r in sorted(res.items())}

def show(res):
    for k in ('broken', 'person'):
        for u, r in sorted(res.items()):
            if r[0] == k: print(f'{k.upper():7} {r[1]} {u}')

def inside(D):
    live = json.load(open(H + '/articles/live.json')); red = {}
    for c in glob.glob(D + '/staticwebapp.config.json'):
        for r in json.load(open(c)).get('routes', []):
            if 'redirect' in r or r.get('rewrite'): red[r['route'].rstrip('/')] = 1
    def there(p):
        p = urllib.parse.unquote(p.split('#')[0].split('?')[0]); b = D + p.rstrip('/')
        return p in ('', '/') or p.rstrip('/') in red or p.startswith('/api/') or os.path.isfile(b) or os.path.isfile(b + '.html') or os.path.isfile(b + '/index.html') or any(k.endswith('*') and p.startswith(k[:-1]) for k in red)
    # pages with a new address keep their old name in live.json
    new = dict(re.findall(r'"([a-z0-9-]+)": "([a-z0-9-]+)"', open(H + '/tools/rename_pages.py').read().split('PAGES')[1].split('}')[0])); bad = {}; n = 0
    for L in ('en', 'it', 'es', 'fr'):
        for s in live[L]:
            s = new.get(s, s); f = f'{D}/{s}.html' if L == 'en' else f'{D}/{L}/{s}/index.html'
            if not os.path.exists(f): bad[f'{L} {s}'] = ['PAGE MISSING']; continue
            t = open(f, encoding='utf-8').read(); m = t[t.find('<main'):t.find('</main>')]
            us = {html.unescape(u) for u in re.findall(r'(?:href|src)="([^"]+)"', m)}
            us = {re.sub(r'^https?://(www\.)?scaitechs\.com', '', u) or '/' if own(u) else u for u in us}
            x = [u for u in us if u.startswith('/') and not u.startswith('//') and not there(u)]; n += len(us)
            ids = set(re.findall(r'\bid="([^"]+)"', t)); x += [u for u in us if u.startswith('#') and len(u) > 1 and html.unescape(u[1:]) not in ids]
            if x: bad[f'{L} {s}'] = sorted(x)
    for k, v in sorted(bad.items()): print('BROKEN', k, *v)
    print(f'{n} links read, {len(bad)} pages with a broken link'); return not bad

def gate():
    live = json.load(open(H + '/articles/live.json')); rec = json.load(open(REC)); ok = True
    for s in live['en']:
        if s in rec['before_rule']: continue
        for u in md_links(open(f'{H}/articles/content/en/{s}.md', encoding='utf-8').read()):
            r = rec['links'].get(u, {'result': 'not tested'})
            if r['result'] == 'person' and r.get('person_ok'): continue
            if r['result'] != 'ok': print('STOP', s, r['result'], u); ok = False
    print('outside links of the new pages: ' + ('all passed' if ok else 'not passed')); return ok

def live(slugs):
    if slugs == ['--all']:
        x = get(SITE + '/sitemap.xml', True); d = urllib.request.urlopen(urllib.request.Request(SITE + '/sitemap.xml', headers=UA), timeout=60).read().decode()
        pages = [u for u in re.findall(r'<loc>([^<]+)</loc>', d) if re.search(r'/(insights|guides|tips)-', u)]
    else: pages = [SITE + '/' + s if '/' not in s else SITE + '/' + s.strip('/') + '/' for s in slugs]
    seen = {}; lost = []
    def read(p):
        for n in range(3):
            try:
                with urllib.request.urlopen(urllib.request.Request(p, headers=UA), timeout=60) as r: return p, r.read().decode('utf-8', 'replace')
            except urllib.error.HTTPError as x:
                if x.code in (404, 410): return p, None
            except Exception: pass
            time.sleep(4)
        return p, None
    with cf.ThreadPoolExecutor(8) as ex:
        for p, t in ex.map(read, pages):
            if t is None: lost.append(p); continue
            m = t[t.find('<main'):t.find('</main>')]
            for u in re.findall(r'(?:href|src)="([^"#][^"]*)"', m):
                u = urllib.parse.urljoin(p, html.unescape(u)).split('#')[0]
                if u.startswith('http') and not re.search(r'linkedin\.com/sharing|/api/|\.mp4|\.vtt|blob\.core\.windows\.net', u): seen.setdefault(u, p)
    ins = {u for u in seen if own(u)}; res = run(ins, True); res.update(run(set(seen) - ins))
    for p in lost: print('BROKEN  page does not open', p)
    print(f'{len(pages)} pages, {len(ins)} own addresses and downloads, {len(seen) - len(ins)} outside links')
    for k in ('broken', 'person'):
        for u, r in sorted(res.items()):
            if r[0] == k: print(f'{k.upper():7} {r[1]} {u}   on {seen[u]}')
    return not lost and not any(r[0] == 'broken' for r in res.values())

if __name__ == '__main__':
    c, a = sys.argv[1], sys.argv[2:]
    if c == 'inside': sys.exit(0 if inside(a[0]) else 1)
    if c == 'gate': sys.exit(0 if gate() else 1)
    if c == 'live': sys.exit(0 if live(a) else 1)
    if c == 'outside':
        us = set()
        for f in a: us |= set(md_links(open(f, encoding='utf-8').read()))
        r = run(us); show(r); print(f'{len(us)} outside links, {sum(x[0] == "ok" for x in r.values())} open'); print('RECORD ' + json.dumps(record(r))); sys.exit(1 if any(x[0] == 'broken' for x in r.values()) else 0)
