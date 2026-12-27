"""Record one translated script paragraph by paragraph, check each recording, re-record what fails, join the parts.
python3 i18n/narrate.py TEXT.json OUTDIR --budget N   Nothing is published. Author: Flavio Negri.
Checks per paragraph, none of them by the voice maker: transcription (Whisper) against the text, every product name heard,
pace, silences, clipping, length. At most 4 takes; the best take is kept and anything below the line is listed for a person or a second AI."""
import os,sys,json,re,time,unicodedata,subprocess,argparse,urllib.request,urllib.error,difflib
from concurrent.futures import ThreadPoolExecutor
import numpy as np,soundfile as sf
import say
a=argparse.ArgumentParser(); a.add_argument('text'); a.add_argument('out'); a.add_argument('--budget',type=int,required=True); a.add_argument('--lang',required=True); a.add_argument('--keep',default=''); a.add_argument('--azure',action='store_true'); a=a.parse_args()
import spend; spend.check(a.lang,a.budget,a.text)   # Flavio's limit for each language, 27 Dec 2026: refuses before anything is sent
D=json.load(open(a.text)); L=a.lang
for u in D['units']: u['tr']=u['t'][L]; u['faults']=[f for i,l,f in D.get('faults',[]) if i==u['id'] and l==L]
C=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/cast.json'))[L]; os.makedirs(a.out+'/p',exist_ok=True)
K,G=os.environ['AZURE_SPEECH_KEY'],os.environ['AZURE_SPEECH_REGION']; SR=48000; sent=0
import atexit; atexit.register(lambda:spend.write(L,D['key'],sent,a.text))
bill=lambda b:len(re.sub(r'</?(?:speak|voice)[^>]*>','',b.decode()))   # what Azure charges: everything except the speak and voice tags
if any(u.get('faults') for u in D['units']): print('WARNING text faults still open:',[u['id'] for u in D['units'] if u.get('faults')])
import saysig; SIG=saysig.sig(D,L); BAD=saysig.bad(D['presenter']) if L=='it' else None
bad=[u for u in D['units'] if re.search('flavio',u['tr'],re.I)]
if bad: sys.exit('the name Flavio is in the text: nothing recorded')
GEM=False   # 23 Dec 2026: the free Gemini voice read its own directions aloud in eight recordings, so Mei speaks with her Azure voice everywhere
GV=['gemini-3.8-flash-tts','gemini-3.1-flash-tts-preview','gemini-3.8-flash-lite-tts','gemini-2.5-flash-preview-tts']; gone=set()
NAME={'it':'Italian as spoken in Italy','es':'Spanish as spoken in Spain','fr':'French as spoken in France'}[L]
def gem(u,n):
    import base64
    q=f'''Voice: a young woman of about 29 who lives in London and speaks beautiful, native-level {NAME} to professional clients. Bright, warm, clear, clever and friendly.
Director's notes: calm unhurried pace, about 135 words a minute, clear pauses at commas and full stops, a longer pause between paragraphs. Maximum expressiveness: curiosity, small emphasis on the key words, a playful touch on contrasts. Entertaining and very easy to follow. Never rushed, never flat, never like reading.
English product and IT names are said exactly as a native British speaker says them, letters included: CAFM = caff-em, EAM = ee-ay-em, IBM = eye-bee-em, Maximo = MAX-ih-moh, MRI = em-ar-eye, DB2 = dee-bee-two, SQL = sequel, BIRT = burt, Power BI = power bee-eye, SCAITECHS = SKY-teks. Then straight back to perfect {NAME}.
Keep one identical voice, distance and energy from start to end. Read aloud only this text:

{u['tr']}'''
    for m in GV:
        if m in gone: continue
        for t in range(3):
            try:
                d=json.load(urllib.request.urlopen(urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',data=json.dumps({'contents':[{'parts':[{'text':q}]}],'generationConfig':{'responseModalities':['AUDIO'],'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':'Aoede'}}}}}).encode(),headers={'Content-Type':'application/json','x-goog-api-key':os.environ['GEMINI_API_KEY']}),timeout=400)); f=f"{a.out}/p/{u['id']}_{n}"; open(f+'.pcm','wb').write(base64.b64decode(d['candidates'][0]['content']['parts'][0]['inlineData']['data']))
                subprocess.run(['ffmpeg','-y','-v','error','-f','s16le','-ar','24000','-ac','1','-i',f+'.pcm','-ar','48000',f+'.wav'],check=True); x,_=sf.read(f+'.wav',dtype='float32'); return x,m
            except urllib.error.HTTPError as e:
                b=e.read().decode()
                if e.code==429 and 'PerDay' in b or e.code==404: gone.add(m); print(m,'allowance used up',flush=True); break
                time.sleep(35)
            except Exception as e: print('voice',m,repr(e)[:120]); time.sleep(10)
    return None
if GEM:
    J=[]
    for u in D['units']:
        p=J[-1] if J else None
        if p and p['part']==u['part'] and p['spk']==u['spk']=='P' and len(p['tr'])+len(u['tr'])<3000: p['tr']+='\n\n'+u['tr']; p['ids'].append(u['id'])
        else: J.append({**u,'ids':[u['id']]})
    D['units']=J; print(len(J),'recordings for',D['key'])
def take(u,n):
    global sent
    if GEM and len(gone)==len(GV): return None
    if GEM and u['spk']=='P': return gem(u,n) if n<2 else None
    v=C[D['presenter']] if u['spk']=='P' else C['challenger'+('_f' if D['presenter']=='Mark' else '_m')]; modes=v['modes']; m=modes[n%len(modes)]; rate=['-4%','-4%','-8%','-2%'][n] if v.get('rate') is None else v['rate']
    b=say.doc(u['tr'],L,v['voice'],m,rate).encode()
    if sent+bill(b)>a.budget: return None
    for t in range(7):
        try:
            r=urllib.request.urlopen(urllib.request.Request(f'https://{G}.tts.speech.microsoft.com/cognitiveservices/v1',data=b,headers={'Ocp-Apim-Subscription-Key':K,'User-Agent':'scaitechs','Content-Type':'application/ssml+xml','X-Microsoft-OutputFormat':'riff-48khz-16bit-mono-pcm'}),timeout=150).read()
            sent+=bill(b); f=f"{a.out}/p/{u['id']}_{n}.wav"; open(f,'wb').write(r); x,_=sf.read(f,dtype='float32'); return x,m
        except urllib.error.HTTPError as e:
            if e.code==400: print(u['id'],m,'refused',e.read()[:200]); return None
            time.sleep(3*(t+1))
        except Exception: time.sleep(3*(t+1))
    return None
from faster_whisper import WhisperModel
W=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4)
fold=lambda s:re.sub(r'[^a-z0-9]+',' ',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')).split()
NUM=re.compile({'it':r'^(\d+|[a-z]?\d+[a-z]?|[a-z]|uno|una|due|doppio|zero|punto|virgola|(?:venti|trent|quarant|cinquant|sessant|settant|ottant|novant|cento|mille|duecent|trecent|quattrocent|cinquecent|seicent|settecent|ottocent|novecent|\w*mila|\w*cento)\w*|tre|quattro|cinque|sei|sette|otto|nove|dieci|undici|dodici|tredici|quattordici|quindici|sedici|diciassette|diciotto|diciannove|per|percento)$',
'es':r'^(\d+|[a-z]?\d+[a-z]?|[a-z]|un|una|uno|dos|doble|cero|punto|coma|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce|trece|catorce|quince|dieci\w+|veint\w*|treinta|cuarenta|cincuenta|sesenta|setenta|ochenta|noventa|cien\w*|\w*cient[oa]s|quinient[oa]s|mil|por|y)$',
'fr':r'^(\d+|[a-z]?\d+[a-z]?|[a-z]|un|une|deux|double|zero|point|virgule|trois|quatre|cinq|six|sept|huit|neuf|dix|onze|douze|treize|quatorze|quinze|seize|vingts?|trente|quarante|cinquante|soixante|cents?|mille|pour|et)$'}[L])
def score(u,x):
    y=x[::3]                                   # 48 -> 16 kHz is enough for the listener after a light filter
    y=np.convolve(x,np.ones(3)/3,'same')[::3].astype(np.float32)
    seg,_=W.transcribe(y,language=L,beam_size=3,condition_on_previous_text=False,word_timestamps=True,initial_prompt=', '.join(sorted({m[1] for m in say.R.finditer(u['tr'])})[:12]) or None)
    seg=list(seg); HW=[(w.word.strip(),w.start) for s in seg for w in (s.words or [])]; h=' '.join(s.text for s in seg); t=say.R.sub(' ',u['tr']); hh=say.R.sub(' ',h)
    q=lambda w:[z for z in w if not NUM.match(z)]
    A,B=q(fold(t)),q(fold(hh)); r=difflib.SequenceMatcher(None,A,B,autojunk=False).ratio() if A else 1.
    e=np.sqrt(np.add.reduceat(x*x,np.arange(0,len(x),480))/480); on=np.where(e>.004)[0]; dur=(on[-1]-on[0])/100 if len(on) else 0
    syl=len(re.findall(r'[aeiouyàèéìòùáíóúâêîôûëïüœ]+',u['tr'].lower())); rate=syl/max(.3,float((np.convolve(e[on[0]:on[-1]+1]>.004,np.ones(25),'same')>0).sum())/100) if len(on) else 0; gap=0;c=0
    for z in e[on[0]:on[-1]]:
        c=c+1 if z<.004 else 0; gap=max(gap,c)
    f=[]
    if r<.9 and len(A)>4 or r<.6: f.append(f'words heard {r:.2f}')
    if dur>3 and not 3.0<rate<8.6: f.append(f'pace {rate:.1f} syllables/s')
    if gap>(260 if GEM else 160): f.append(f'gap {gap/100:.1f}s')
    if np.abs(x).max()>.995: f.append('clipping')
    return round(r,3),f,h.strip(),round(rate,2),HW,(max(0,on[0]*480-1440),min(len(x),on[-1]*480+3840)) if len(on) else (0,len(x))
def times(t,hw,cut):
    # time of every written word: matched words take the heard time, the rest are placed between them by length
    ref=t.split(); a=[''.join(fold(w)) for w in ref]; b=[''.join(fold(w)) for w,_ in hw]; T=[None]*len(ref); o=cut[0]/SR; end=(cut[1]-cut[0])/SR
    for m in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        for k in range(m.size):
            if a[m.a+k]: T[m.a+k]=max(0,hw[m.b+k][1]-o)
    # 27 Dec 2026: one wrong late time pushed a whole paragraph behind it; only the longest rising row of heard times is kept
    I=[i for i,x in enumerate(T) if x is not None]; B=[1]*len(I); V=[-1]*len(I)
    for p in range(len(I)):
        for q in range(p):
            if T[I[q]]<=T[I[p]] and B[q]+1>B[p]: B[p]=B[q]+1; V[p]=q
    p=max(range(len(I)),key=B.__getitem__) if I else -1; K=set()
    while p>=0: K.add(I[p]); p=V[p]
    for i in I:
        if i not in K: T[i]=None
    if T[0] is None or T[0]>.6: T[0]=0.
    i=0
    while i<len(T):
        if T[i] is None:
            j=i
            while j<len(T) and T[j] is None: j+=1
            t0=T[i-1]; t1=T[j] if j<len(T) else end; L=[len(ref[q])+2 for q in range(i-1,j)]; acc=0
            for q in range(i,j): acc+=L[q-i]; T[q]=t0+max(0,t1-t0)*acc/sum(L)
            i=j
        i+=1
    for q in range(1,len(T)): T[q]=max(T[q],T[q-1]+.02)
    return [round(x,3) for x in T]
U=D['units']; best={}
def keep():
    # paragraphs whose words did not change and that hold none of the corrected terms are taken from the last recording
    g=f"{a.keep}/{D['key']}_{L}"; O=json.load(open(g+'.json')); WO=json.load(open(g+'.words.json'))['words']; F={}
    if O['voice']!=C[D['presenter']]['voice']: return
    old={p['id']:p for p in O['paragraphs']}; P0={p['part']:p for p in O['parts']}; seq=[x for p in O['paragraphs'] for x in [p]]; i=0; T={}
    for p in O['paragraphs']:
        lo=P0[p['part']]['t0']+p['start']-.02; hi=lo+p['dur']+.03; T[p['id']]=[w for w in WO if lo<=w[1]<hi]
    for u in U:
        p=old.get(u['id']); w=T.get(u['id'],[])
        if not p or p['faults'] or p['part']!=u['part'] or [x[0] for x in w]!=u['tr'].split() or BAD and BAD.search(u['tr']): continue
        q=P0[p['part']]
        if q['file'] not in F: subprocess.run(['ffmpeg','-v','error','-y','-i',f"{a.keep}/{q['file']}",'-ac','1','-ar',str(SR),'/tmp/keep.wav'],check=True); F[q['file']]=sf.read('/tmp/keep.wav',dtype='float32')[0]
        x=F[q['file']]; s0=int(p['start']*SR); x=x[s0:s0+int(p['dur']*SR)].copy()
        if len(x)<p['dur']*SR*.98: continue
        best[u['id']]=dict(x=x,r=p['heard'],f=[],h='',rate=p['rate'],take=p['take'],mode='kept',w=[round(z[1]-q['t0']-p['start'],3) for z in w])
if a.keep:
    try: keep()
    except Exception as e: best={}; print('nothing kept:',repr(e)[:200])
print('kept',len(best),'of',len(U),'paragraphs',flush=True); todo=[u for u in U if u['id'] not in best]
for n in range(4):
    if not todo: break
    with ThreadPoolExecutor(1 if GEM else 5) as ex: X=list(ex.map(lambda u:take(u,n),todo))
    nxt=[]
    for u,z in zip(todo,X):
        if z is None: nxt.append(u); continue
        r,f,h,rt,hw,cut=score(u,z[0])
        if u['id'] not in best or (len(f),-r)<(len(best[u['id']]['f']),-best[u['id']]['r']): best[u['id']]=dict(x=z[0][cut[0]:cut[1]],r=r,f=f,h=h,rate=rt,take=n+1,mode=z[1],w=times(u['tr'],hw,cut))
        if f: nxt.append(u)
    print('take',n+1,'left',len(nxt),flush=True); todo=nxt
miss=[u['id'] for u in U if u['id'] not in best]
if miss and GEM: print('free allowance used up: the whole video goes to Azure, one voice',flush=True); os.execv(sys.executable,[sys.executable,'-u']+sys.argv+['--azure'])
if miss: print('not recorded',miss)
lvl=lambda x:float(np.sqrt(np.mean(x[np.abs(x)>.01]**2))) if (np.abs(x)>.01).any() else 1.
ref=np.median([lvl(b['x']) for b in best.values()]); parts={}; tl=[]; prev=''
for u in U:
    if u['id'] in miss: continue
    b=best[u['id']]; x=b['x']*(ref/lvl(b['x'])); k=48*12; x[:k]*=np.linspace(0,1,k); x[-k:]*=np.linspace(1,0,k)
    pre=.4 if not parts.get(u['part']) else (.14 if prev and prev[-1] not in '.?!:…»"”)' else 1.0 if u['sect'] else .42); q=parts.setdefault(u['part'],[]); q.append(np.zeros(int(pre*SR),np.float32)); st=sum(map(len,q))/SR; q.append(x.astype(np.float32))
    tl.append(dict(id=u['id'],part=u['part'],start=round(st,3),dur=round(len(x)/SR,3),heard=b['r'],faults=b['f'],take=b['take'],mode=b['mode'],rate=b['rate'],w=b['w'],**({'transcript':b['h']} if b['f'] else {}))); prev=u['tr']
t0=0; P=[]
for p,q in parts.items():
    q.append(np.zeros(int(.6*SR),np.float32)); y=np.concatenate(q); w=f'{a.out}/x.wav'; sf.write(w,np.clip(y,-1,1),SR,subtype='PCM_16'); f=f"{D['key']}_{L}_part{p}.mp3"
    subprocess.run(['ffmpeg','-v','error','-y','-i',w,'-af','loudnorm=I=-17:TP=-1.5:LRA=11','-ar','48000','-b:a','128k','-metadata','artist=Flavio Negri','-metadata','album=SCAITECHS Academy',f'{a.out}/{f}'],check=True); os.remove(w); P.append(dict(part=p,file=f,t0=round(t0,3),dur=round(len(y)/SR,3))); t0+=len(y)/SR
import shutil; shutil.rmtree(a.out+'/p')
pt={p['part']:p['t0'] for p in P}; tr={u['id']:u['tr'] for u in U}; WL=[]
for x in tl:
    for w,t in zip(tr[x['id']].split(),x.pop('w')): WL.append([w,round(pt[x['part']]+x['start']+t,2),2 if re.search(r'[.?!:…]["»”)]*$',w) else 1 if w[-1] in ',;)' else 0])
json.dump(dict(words=WL,parts=[[p['file'],p['t0'],p['dur']] for p in P],dur=round(t0,2)),open(f"{a.out}/{D['key']}_{L}.words.json",'w'),ensure_ascii=False)
R=dict(key=D['key'],lang=L,kept=sum(b['mode']=='kept' for b in best.values()),date=time.strftime('%Y-%m-%d'),sig=SIG,presenter=D['presenter'],voice=C[D['presenter']]['voice'],characters=sent,minutes=round(t0/60,2),parts=P,paragraphs=tl,missing=miss,open=[x['id'] for x in tl if x['faults']],status='GREEN' if not miss and not any(x['faults'] for x in tl) and not any(u.get('faults') for u in U) else 'CHECK')
json.dump(R,open(f'{a.out}/{D["key"]}_{L}.json','w'),ensure_ascii=False,indent=1); print(R['status'],R['minutes'],'min',sent,'characters, open:',R['open'],miss)
