"""Builds the article components and the demo page. Run: python3 variety/articles/build.py
1. copies _base.js and the THEMES of variety/core.py into every component, so that each file works alone;
2. writes demo.html from data/*.json, with a readable text version of each component inside its element.
fallback(d) is reusable: embed(d) returns the complete HTML element for any article."""
import ast, json, re
from html import escape as h
from pathlib import Path
HERE = Path(__file__).parent
FILES = dict(zip(('sc-explore', 'sc-decide', 'sc-bench', 'sc-fault', 'sc-steps'), ('explore.js', 'decide.js', 'bench.js', 'fault.js', 'steps.js')))

def themes():
    tree = ast.parse((HERE.parent / 'core.py').read_text())      # read, not imported: core needs cairo
    node = next(n for n in tree.body if isinstance(n, ast.Assign) and n.targets[0].id == 'THEMES')
    return {k.value: {q.arg: q.value.value for q in v.keywords} for k, v in zip(node.value.keys, node.value.values)}

def sync():
    base = (HERE / '_base.js').read_text().rstrip('\n').replace('/*THEMES*/{}', json.dumps(themes()))
    for f in FILES.values():
        p = HERE / f; s = p.read_text(); n = re.sub(r'  // <shared>.*?  // </shared>', lambda m: base, s, count=1, flags=re.S)
        if '</shared>' not in s: raise SystemExit(f'{f}: shared markers missing')
        if n != s: p.write_text(n)

ul = lambda x, t='ul': f'<{t}>' + ''.join(f'<li>{i}</li>' for i in x) + f'</{t}>'
def fallback(d):
    c, out = d['component'], [f'<h3>{h(d["title"])}</h3>']
    if c == 'sc-explore':
        name = {p['id']: p['label'] for p in d['parts']}
        out.append(ul(f'<strong>{h(p["label"])}.</strong> {h(p["what"])}' + (f' <br>When it goes wrong: {h(p["fails"]["when"])} ' + ' '.join(f'{h(name[b])}: {h(t[0].lower() + t[1:])}.' for _, b, t in p['fails']['path']) if 'fails' in p else '') for p in d['parts']))
    elif c == 'sc-decide':
        side = {s['id']: s['label'] for s in d['sides'].values()}; res = {r['id']: r for r in d['results']}
        out.append(ul((f'<strong>{h(q["ask"])}</strong>' + ul(f'{h(o["text"])}: ' + (f'this decides it. {h(res[o["end"]]["title"])}.' if 'end' in o else f'points to {h(side[o["lean"]])}.' if o['lean'] in side else 'points to neither side.') + f' {h(o["why"])}' for o in q['options']) for q in d['questions']), 'ol'))
        out += [f'<p><strong>{h(r["title"])}.</strong> {h(r["text"])} It holds only if:</p>' + ul(map(h, r.get('only_if', []))) for r in d['results']]
    elif c == 'sc-bench':
        out.append('<table><thead><tr><th>Change</th><th>' + '</th><th>'.join(h(f'{d[s]["label"]} ({d[s]["count"]})') for s in ('before', 'after')) + '</th></tr></thead><tbody>' + ''.join(f'<tr><th>{h(k["title"])}</th><td>{h(k["before"][0].upper() + k["before"][1:])}</td><td>{h(k["after"][0].upper() + k["after"][1:])}</td></tr>' for k in d['changes']) + '</tbody></table>')
    elif c == 'sc-fault':
        out += [f'<p><strong>Symptom.</strong> {h(d["symptom"])}</p>', '<p>Suspects:</p>' + ul(h(x['text']) for x in d['causes'])]
        out += [f'<p><strong>{h(k["verdict"])}.</strong> The checks show:</p>' + ul(f'{h(x["text"])}: {h(k["results"][x["id"]]["text"])}' for x in d['checks']) + f'<p>Fix: {h(k["fix"])}</p><p>Root cause note: {h(k["lesson"])}</p>' for k in d['cases']]
    elif c == 'sc-steps':
        out.append(ul((f'<strong>{h(s["title"])}.</strong> {h(s["text"])}' for s in d['steps']), 'ol'))
    if d.get('invented'): out.append('<p><small>Invented data</small></p>')
    return '\n'.join(out)

def embed(d):
    j = json.dumps({k: v for k, v in d.items() if k != 'component'}, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    return f'<{d["component"]}>\n<script type="application/json">{j}</script>\n{fallback(d)}\n</{d["component"]}>'

DEMO = [
 ('explore_a2_int_ep03', 'Secure data exchange', 'The findings in a security review are almost never exotic: a key that never expires, a certificate nobody tracks. Each control below is simple on its own. The value comes from applying all of them to every interface.', 'Where would you start on Monday? List every key, who holds it and when it expires.'),
 ('decide_a2_nt05', 'Java customisation or automation scripts', 'For years, customising Maximo meant writing Java. Today the default has flipped, and Java needs a reason. These are the questions we use to find out whether there is one.', 'Whatever the answer, record it in the customisation register. It costs minutes now and saves weeks at upgrade time.'),
 ('bench_nt_07', 'Workflow design', 'Work orders above one limit need the supervisor. Above a second limit, they also need the cost-centre manager. The first draft had a node for almost everything.', 'Workflow only for decisions. Rules in data, roles not people.'),
 ('fault_sup_ep01', 'Level one to level three support', 'These platforms sit in the middle of a web of processes, so one symptom can have five causes and five possible owners. Good support is a chain of habits that gets from the symptom to the cause quickly.', 'The ticket is not closed when the fix is done. It ends with a short root cause note and a recommendation.'),
 ('steps_mas92_ep04', 'OpenShift for Maximo teams', 'In Maximo Application Suite the operator owns the running state. You change the declaration, not the pod. This is what happens when somebody forgets.', 'Declare it, don’t edit it.')]
PAGE = '''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Article components, shown with five Academy lessons</title>
<style>
:root{color-scheme:light;--bg:#fff;--ink:#16202c;--dim:#55606e;--line:#c9cdd3}
@media (prefers-color-scheme:dark){:root:not([data-mode=light]){color-scheme:dark;--bg:#10161e;--ink:#f1f4f8;--dim:#a9b6c6;--line:#3a4654}}
:root[data-mode=dark]{color-scheme:dark;--bg:#10161e;--ink:#f1f4f8;--dim:#a9b6c6;--line:#3a4654}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Inter,"Segoe UI",system-ui,sans-serif}
main,header{max-width:1120px;margin:0 auto;padding:0 16px}
header{padding-top:32px;display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between;align-items:end}
h1{font-size:clamp(28px,4.5vw,42px);line-height:1.12;margin:0;max-width:20ch;text-wrap:balance}
h2{font-size:clamp(23px,3vw,30px);line-height:1.2;margin:0 0 8px}
section{padding:44px 0;border-bottom:1px solid var(--line)}section:last-child{border:0}
section>p{max-width:66ch;margin:0 0 20px}section>p.end{margin:20px 0 0;font-weight:600}
h3{font-size:20px;line-height:1.3}table{border-collapse:collapse;width:100%}th,td{text-align:left;vertical-align:top;padding:8px 8px 8px 0;border-top:1px solid var(--line)}
#mode{font:inherit;font-size:15px;min-height:44px;padding:8px 14px;color:var(--ink);background:none;border:1.5px solid var(--ink);border-radius:4px;cursor:pointer}#mode:focus-visible{outline:3px solid #ff8a3d;outline-offset:2px}
</style>
%SCRIPTS%
</head>
<body>
<header><h1>Five lessons you can take apart</h1><button id="mode" type="button" hidden>Switch light and dark</button></header>
<main>
%BODY%
</main>
<script>
(() => { const b = document.getElementById('mode'), r = document.documentElement; b.hidden = false;
b.addEventListener('click', () => { const now = r.dataset.mode || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'), to = now === 'dark' ? 'light' : 'dark'; r.dataset.mode = to; document.querySelectorAll('sc-explore,sc-decide,sc-bench,sc-fault,sc-steps').forEach(e => e.setAttribute('mode', to)); }); })();
</script>
</body>
</html>
'''
if __name__ == '__main__':
    sync(); body = []
    for f, title, intro, end in DEMO:
        d = json.loads((HERE / 'data' / f'{f}.json').read_text())
        body.append(f'<section id="{d["episode"]}">\n<h2>{h(title)}</h2>\n<p>{h(intro)}</p>\n{embed(d)}\n<p class="end">{h(end)}</p>\n</section>')
    (HERE / 'demo.html').write_text(PAGE.replace('%SCRIPTS%', '\n'.join(f'<script src="{f}" defer></script>' for f in FILES.values())).replace('%BODY%', '\n'.join(body)))
    print('built', len(body), 'components')
