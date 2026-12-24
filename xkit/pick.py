"""pick.py NAME... : preview pictures of the chosen candidates (small, for the stills only) -> r/stock/ID.jpg"""
import json,sys,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); C=json.load(open('/home/claude/air/stock/candidates.json'))
for n in sys.argv[1:]:
    b=json.load(open(f'{H}/boards/{n}.json')); k0=n.rsplit('_',1)[0]
    for i,m in b.get('stock',{}).items():
        k=m.get('from',k0); L=list(C[k]); y=L.index(str(m['line'])); p=int(m['pick']); c=C[k][str(m['line'])][p-1]
        assert c['kind']==m['kind'],f'{i}: candidate {p} is a {c["kind"]}'
        im=Image.open(f'/home/claude/w/sheets/{k}.jpg').crop(((p-1)*186,y*346+18,(p-1)*186+180,y*346+338)); im.resize((540,960)).save(f'{H}/r/stock/{i}.jpg'); print(i,c['kind'],c['user'],c['tags'][:80])
