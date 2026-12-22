"""one picture per topic from the drawn pieces: end of every scene; photo scenes shown grey until drawn"""
import sys,os,glob,json,cv2,numpy as np,render
def grab(n,d):
    S=sorted(glob.glob(f'seg/{n}/?????.mp4')); st=[int(os.path.basename(s)[:5]) for s in S]; o=[]
    for s in d['scenes']:
        f=max(0,round((s['e']-.12)*30)); i=max([k for k,a in enumerate(st) if a<=f],default=None); im=None
        if i is not None:
            c=cv2.VideoCapture(S[i]); c.set(cv2.CAP_PROP_POS_FRAMES,f-st[i]); ok,im=c.read(); im=im if ok else None
        o.append(cv2.resize(im,(216,384),interpolation=cv2.INTER_AREA) if im is not None else np.full((384,216,3),90,np.uint8))
    return o
def one(key):
    rows=[]
    for kind in('reel','short'):
        n=f'{key}_{kind}'
        if not glob.glob(f'seg/{n}/*.mp4'): continue
        im=grab(n,json.load(open(f'timed/{n}.json')))
        while len(im)%9: im.append(np.zeros((384,216,3),np.uint8))
        rows+=[np.hstack(im[i:i+9]) for i in range(0,len(im),9)]
    return np.vstack(rows)
if __name__=='__main__':
    for a in range(1,len(sys.argv),2):
        I=[one(k) for k in sys.argv[a:a+2]]; cv2.imwrite('stills/r_'+'_'.join(sys.argv[a:a+2])+'.jpg',np.vstack(I),[1,85]); print(sys.argv[a:a+2])
