"""assemble.py NAME... : photo scenes drawn here, pieces joined, sound added, every technical check, 720p copy"""
import sys,os,json,glob,subprocess,re,render,mix
FF=render.FF; H=render.H
T={l.split('\t')[0]:l.strip().split('\t')[2] for l in open(f'{H}/TITLES.tsv')}
def probe(f): return subprocess.run([FF,'-hide_banner','-i',f],capture_output=True,text=True).stderr
def one(n):
    d=json.load(open(f'{H}/timed/{n}.json')); key,kind=n.rsplit('_',1); kind=kind.rstrip('0123456789'); N=round(d['dur']*30)
    render.main(n,'media',2)
    S=sorted(glob.glob(f'{H}/seg/{n}/?????.mp4')); need=[]
    for a,b,k in render.segments(d):
        z=a
        while z<b: e=b if b-z<450 else z+300; need.append(z); z=e
    if [int(os.path.basename(s)[:5]) for s in S]!=need: return 'pieces missing or extra'
    open(f'{H}/work/{n}.txt','w').write(''.join(f"file '{s}'\n" for s in S)); I,P,W=mix.mix(n)
    o=f'{H}/out/{n}.mp4'; title=(d['title'] if n[-1].isdigit() else T[key])+(' (reel)' if kind=='reel' else ' (short)')
    subprocess.run([FF,'-v','error','-y','-f','concat','-safe','0','-i',f'{H}/work/{n}.txt','-i',f'{H}/work/{n}.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-metadata','artist='+d.get('by','Flavio Negri'),'-metadata','title='+title,o],check=True)
    r=subprocess.run([FF,'-hide_banner','-i',o,'-vf','fps=10,scale=180:-2:flags=fast_bilinear,freezedetect=n=0.0008:d=1.2,blackdetect=d=0.05:pix_th=0.05','-map','0:v','-f','null','-'],capture_output=True,text=True).stderr
    fr=sum(1 for _ in [0])*N; fr=int(re.findall(r'"nb_read_packets": "(\d+)"',subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','json',o],capture_output=True,text=True).stdout)[0]); fz=re.findall(r'freeze_start: ([\d.]+)',r); bl=re.findall(r'black_start:([\d.]+)',r); bad=list(W)
    if abs(fr-N)>1: bad.append(f'{fr} frames, expected {N}')
    if fz: bad.append('still picture at '+', '.join(fz))
    if bl: bad.append('black at '+', '.join(bl))
    if P>-1: bad.append(f'peak {P}')
    return f"{'PASS' if not bad else 'CHECK '+'; '.join(bad)} | {fr/30:.1f} s | {I} LUFS, peak {P} | {os.path.getsize(o)>>20} MB"
if __name__=='__main__':
    for n in sys.argv[1:]:
        try: print(n,one(n),flush=True)
        except Exception as e: print(n,'ERR',repr(e)[:300],flush=True)
