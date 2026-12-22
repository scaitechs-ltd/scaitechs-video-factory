import kit,sys
for k in sys.argv[1:]:
  for z in('reel','short'):
    try: d,p=kit.lint(f'{k}_{z}'); print(k,z,d and d['dur'],[x[:230] for x in p])
    except Exception as e: print(k,z,'ERR',repr(e)[:200])
