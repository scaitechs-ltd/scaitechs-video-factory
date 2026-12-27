import json,glob,os,subprocess,cv2,numpy as np
os.chdir('/home/claude/wt-res'); rd=lambda f:json.load(open(f)); L=rd('/tmp/L.json')
subprocess.run(['git','sparse-checkout','set','--no-cone','--stdin'],input='\n'.join(['/itc/*.json','/itc_rev/','/itc_pic/','/shorts_it/','/itc_speech/']+[f'/itc/{n}.sheet.jpg' for n in L]),text=True,check=True)
os.makedirs('/tmp/ps',exist_ok=True); [os.remove(x) for x in glob.glob('/tmp/ps/*')]; A=[]
for n in L:
    m=cv2.imread(f'itc/{n}.sheet.jpg'); h,w=m.shape[:2]; c=8; tw=w//c; th=480 if h%480==0 else h//round(h/480); T=[m[r*th:(r+1)*th,k*tw:(k+1)*tw] for r in range(h//th) for k in range(c)]
    while T and T[-1].max()<20: T.pop()
    E=T[1::2]; k=len(E); E+=[np.zeros_like(E[0])]*(-k%8); A.append((n,np.vstack([np.hstack(E[q:q+8]) for q in range(0,len(E),8)]),k))
A.sort(key=lambda x:x[1].shape[0]); G=0; i=0
while i<len(A):
    o=[]; T={}; H=0
    while i<len(A) and (not o or H+A[i][1].shape[0]<=2000):
        n,m,k=A[i]; b=np.full((40,m.shape[1],3),255,np.uint8); cv2.putText(b,f'{n}   {k} scenes',(10,30),0,1,(0,0,255),3); o+=[b,m]; H+=m.shape[0]; T[n]=rd(f'shorts_it/{n}.json')['labels']; i+=1
    cv2.imwrite(f'/tmp/ps/{G:03d}.jpg',np.vstack(o),[1,90]); json.dump(T,open(f'/tmp/ps/{G:03d}.txt','w'),ensure_ascii=False,indent=0); G+=1
print('files',G,'clips',len(A),sorted({x[1].shape for x in A}))
