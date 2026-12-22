import glob,os,kit,json,re,sys
ic=set(json.load(open('r/icons.json'))); ok=[]
for f in sorted(glob.glob('boards/*.json')):
    n=os.path.basename(f)[:-5]; k=n.rsplit('_',1)[0]
    if not os.path.exists(f'words/{k}.json') or os.path.exists(f'sent/{n}'): continue
    try: d,p=kit.lint(n)
    except Exception as e: print(n,'ERR',repr(e)[:100],file=sys.stderr); continue
    p=[x for x in p if not re.match('hook scene lasts',x)]
    bad=set(re.findall(r'"icon": ?"([^"]+)"',open(f).read()))-ic
    if p or bad or not d['real']: print(n,p[:3],bad,file=sys.stderr); continue
    ok.append(n)
print(' '.join(ok))
