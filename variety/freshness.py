#!/usr/bin/env python3
"""Decides, every week, what each video and article needs. No AI, no cost, nothing published.

  python3 -m variety.freshness --out DIR [--research rd/research] [--today 2026-12-29] [--limit 10]

Every video is CHECKED each run, but gets only the refresh it really needs:
  CONTENT  a new HIGH research finding since its last version: correct the script, record again, new version
  LOOK     its look is 14+ days old: next edition (another format, ground and opening) for the WEBSITE player,
           same address, same narration. Never a new YouTube upload: a YouTube file cannot be swapped behind its link,
           and near-identical re-uploads are what YouTube's inauthentic-content rule is about.
  LIGHT    MED findings only: description, chapters, thumbnail, one new vertical short
  NONE     still fresh
Articles follow their video: CONTENT changes the text and its date; LOOK only swaps the graphics and keeps the date."""
import argparse, datetime, glob, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOOK_DAYS, WEEKLY = 14, 10

def load(p, d):
    try: return json.load(open(p, encoding='utf-8'))
    except (OSError, ValueError): return d
def day(s): return datetime.date.fromisoformat(s[:10])

def findings(research, topics):
    """{episode: [(impact, date, text)]} from the research sweep's state.json."""
    st = load(os.path.join(research or '', 'state.json'), {}).get('topics', {}); out = {}
    for t in topics:
        for f in st.get(t['id'], {}).get('new_findings', []):
            for e in t['episodes']: out.setdefault(e, []).append((f.get('impact', 'LOW'), f.get('date', '1970-01-01'), f.get('text', '')))
    return out

def decide(ep, state, found, today):
    s = state.get(ep, {}); look, content = s.get('look_at'), s.get('content_at') or s.get('look_at')
    new = [f for f in found.get(ep, []) if not content or f[1] > content]
    if any(f[0] == 'HIGH' for f in new): return 'CONTENT', 1000 + 10 * sum(f[0] == 'HIGH' for f in new), next(f[2] for f in new if f[0] == 'HIGH')
    age = (today - day(look)).days if look else None
    if age is None: return 'LOOK', 900, 'first version in the new engine'
    if age >= LOOK_DAYS: return 'LOOK', 100 + age, f'same look for {age} days'
    if any(f[0] == 'MED' for f in new): return 'LIGHT', 50, next(f[2] for f in new if f[0] == 'MED')
    return 'NONE', 0, f'refreshed {age} days ago'

def queue(plan, state, found, today, limit=WEEKLY):
    rows = []
    for ep in plan:
        if ep.startswith('bsad'): continue          # Building Safety is not approved
        a, score, why = decide(ep, state, found, today); s = state.get(ep, {})
        rows.append(dict(episode=ep, action=a, score=score, why=why[:240], edition=s.get('edition', 0) + (a in ('LOOK', 'CONTENT')), last=s.get('look_at')))
    rows.sort(key=lambda r: (-r['score'], r['episode'])); n = 0
    for r in rows:
        r['this_run'] = r['action'] in ('LOOK', 'CONTENT') and n < limit; n += r['this_run']
        if r['action'] == 'LIGHT': r['this_run'] = True
    return rows

def main():
    a = argparse.ArgumentParser(); a.add_argument('--out', required=True); a.add_argument('--research'); a.add_argument('--today'); a.add_argument('--limit', type=int, default=WEEKLY); a = a.parse_args()
    today = day(a.today) if a.today else datetime.datetime.now(datetime.timezone.utc).date()
    plan = load(os.path.join(ROOT, 'variety', 'plan.json'), {}); plan = plan.get('episodes', plan)
    eps = [p['episode'] for p in plan] if isinstance(plan, list) else list(plan)
    if not eps: raise SystemExit('variety/plan.json is missing or empty')
    topics = load(os.path.join(ROOT, 'data', 'research_topics.json'), {}).get('topics', [])
    state = load(os.path.join(ROOT, 'variety', 'refresh_state.json'), {})
    rows = queue(eps, state, findings(a.research, topics), today, a.limit); os.makedirs(a.out, exist_ok=True)
    json.dump(dict(date=str(today), research_connected=bool(topics and a.research and os.path.exists(os.path.join(a.research, 'state.json'))), items=rows), open(os.path.join(a.out, 'QUEUE.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    now = [r for r in rows if r['this_run']]; c = {k: sum(r['action'] == k for r in rows) for k in ('CONTENT', 'LOOK', 'LIGHT', 'NONE')}
    L = [f'# Refresh queue, {today}', '', f"{len(rows)} videos checked. Correct the content: {c['CONTENT']}. New look: {c['LOOK']}. Light refresh: {c['LIGHT']}. Still fresh: {c['NONE']}.", '', '## This run', '', '| Video | Action | Edition | Why |', '|---|---|---|---|'] + [f"| {r['episode']} | {r['action']} | {r['edition']} | {r['why'].replace('|', '/')} |" for r in now]
    open(os.path.join(a.out, 'QUEUE.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('\n'.join(L[:3]), f'\n{len(now)} in this run')
if __name__ == '__main__': main()
