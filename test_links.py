"""One ordinary read of each public address in links.txt. Changes nothing."""
import concurrent.futures as cf, time, urllib.error, urllib.request
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0 Safari/537.36','Accept':'text/html,application/xhtml+xml,application/pdf,*/*;q=0.8','Accept-Language':'en-GB,en;q=0.9'}
def get(u):
    code=0
    for n in range(2):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30) as r: r.read(65536); return 'ok',r.status,u,r.geturl()
        except urllib.error.HTTPError as x:
            code=x.code
            if code in(404,410): return 'broken',code,u,u
        except Exception: pass
        time.sleep(2)
    return 'person',code,u,u
for r in sorted(cf.ThreadPoolExecutor(6).map(get,[l.strip() for l in open('links.txt') if l.strip()])): print('LINK',*r)
