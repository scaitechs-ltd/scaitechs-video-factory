import glob,os,kit
for f in sorted(glob.glob('boards/*.json')):
    n=os.path.basename(f)[:-5]
    try: d,p=kit.lint(n)
    except Exception as e: print(n,'ERR',repr(e)[:150]); continue
    if p: print(n,round(d['dur']) if d else '','real' if d and d['real'] else 'est'); [print('   ',x[:170]) for x in p]
