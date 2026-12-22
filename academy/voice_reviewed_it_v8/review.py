"""Independent checks of finished takes. usage: review.py <wav folder> <out.json> <ADA|MEI>"""
import os,sys,re,json,base64,subprocess,glob,difflib,unicodedata,urllib.request,urllib.error
SRC,OUT,WHO=sys.argv[1:4];K=os.environ["GEMINI_API_KEY"]
cfg=json.load(open(os.path.join(os.path.dirname(__file__),"texts.json")));TEXT=cfg[WHO]["text"]
takes=sorted(glob.glob(f"{SRC}/{WHO}*.wav"));N=lambda t:os.path.basename(t)[:-4];res={N(t):{} for t in takes}
def save():json.dump(res,open(OUT,"w"),ensure_ascii=False,indent=1)
def ff(*a):subprocess.run(["ffmpeg","-y","-v","error",*map(str,a)],check=True)
RUB="""You are a severe Italian voice director (native) and an IT expert who also speaks British English natively. The numbered recordings are takes of the same narration. Judge only what you really hear. An Italian IT director must approve at first hearing.
Text (Sky-tex is a brand, must sound SKY-teks): %s
Wanted: %s Perfect native Italian (double consonants, vowels, stress), a light trace of London is welcome in the voice only. IT terms exactly as a British person says them (CAFM = caff-em, EAM, IBM, MRI, DB2, SQL in English letters or 'sequel', BIRT = burt, Maximo = MAX-ih-moh, Suite = sweet), then straight back to Italian. Pace calm, about 135 words a minute. Expressive, warm, entertaining, no artefacts.
Return JSON only, a list with one object per recording in order: {"n":number,"italian_native":0-10,"italian_faults":["word: what you heard"],"english_terms":0-10,"bad_terms":["term: what you heard"],"pace":0-10,"expressiveness":0-10,"character_fit":0-10,"artefacts":["..."],"overall":0-10,"fix":"one short instruction"}. 9 or 10 only for broadcast quality."""
def gemini():
    parts=[{"text":RUB%(TEXT,cfg[WHO]["who"])}]
    for i,t in enumerate(takes):
        ff("-i",t,"-b:a","64k","/tmp/g.mp3");parts+=[{"text":f"Recording {i+1}:"},{"inlineData":{"mimeType":"audio/mp3","data":base64.b64encode(open("/tmp/g.mp3","rb").read()).decode()}}]
    b=json.dumps({"contents":[{"parts":parts}],"generationConfig":{"responseMimeType":"application/json","temperature":0.1}}).encode()
    for m in ["gemini-3.8-flash","gemini-3.6-flash","gemini-2.5-pro"]:
        try:
            r=json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=b,headers={"Content-Type":"application/json","x-goog-api-key":K}),timeout=240))
            for x in json.loads(r["candidates"][0]["content"]["parts"][-1]["text"]):res[N(takes[int(x["n"])-1])]["gemini"]=x|{"model":m}
            print("GEMINI OK",m,flush=True);return save()
        except urllib.error.HTTPError as e:print("GEMINI",m,e.code,re.sub(r"\s+"," ",e.read().decode())[:500],flush=True)
        except Exception as e:print("GEMINI",m,repr(e)[:200],flush=True)
if os.environ.get('USE_GEMINI'):gemini()
def azure(wav,ref,lang):
    k,rg=os.environ["AZURE_SPEECH_KEY"],os.environ["AZURE_SPEECH_REGION"]
    h=base64.b64encode(json.dumps({"ReferenceText":ref,"GradingSystem":"HundredMark","Granularity":"Phoneme","Dimension":"Comprehensive","EnableMiscue":"True"}).encode()).decode()
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request(f"https://{rg}.stt.speech.microsoft.com/speech/recognition/conversation/cognitiveservices/v1?language={lang}&format=detailed",data=open(wav,"rb").read(),headers={"Ocp-Apim-Subscription-Key":k,"Content-Type":"audio/wav; codecs=audio/pcm; samplerate=16000","Pronunciation-Assessment":h}),timeout=90))
        if not r.get("NBest"):return {"err":r.get("RecognitionStatus")}
        r=r["NBest"][0];g=lambda x:x.get("PronunciationAssessment",x)
        return {"acc":g(r).get("AccuracyScore"),"flu":g(r).get("FluencyScore"),"comp":g(r).get("CompletenessScore"),"heard":r["Display"],"weak":[(w["Word"],g(w).get("AccuracyScore"),g(w).get("ErrorType")) for w in r["Words"] if (g(w).get("AccuracyScore") or 0)<85]}
    except urllib.error.HTTPError as e:return {"err":f"{e.code} {e.read()[:200]}"}
    except Exception as e:return {"err":repr(e)[:200]}
norm=lambda s:re.sub(r"[^a-z0-9 ]"," ",unicodedata.normalize("NFD",s.lower().replace("'"," ")).encode("ascii","ignore").decode()).split()
from faster_whisper import WhisperModel
W=WhisperModel("large-v3",device="cpu",compute_type="int8",cpu_threads=4)
A=norm(TEXT)
import numpy as np
def pcm(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ar','16000','-ac','1','-'],check=True,capture_output=True).stdout,dtype=np.float32)
TERMS={"sky tex academy":"Skytex Academy","cafm":"caff em","eam":"E A M","ibm maximo":"IBM Maximo","maximo application suite":"Maximo Application Suite","mri evolution":"MRI Evolution","asset":"asset","dashboard":"dashboard","workflow":"workflow","sql server":"SQL Server","oracle":"Oracle","db2":"D B two","analytics":"analytics","power bi":"Power BI","microsoft fabric":"Microsoft Fabric","azure data factory":"Azure Data Factory","birt":"Burt","cognos":"Cognos"}
for t in takes:
    n=N(t);seg,_=W.transcribe(pcm(t),language="it",beam_size=5,word_timestamps=True,condition_on_previous_text=False)
    ws=[w for s in seg for w in s.words];own=[];H=[]
    for i,w in enumerate(ws):
        for x in norm(w.word):H.append(x);own.append(i)
    ops=difflib.SequenceMatcher(None,A,H,autojunk=False).get_opcodes();m={}
    for o,i,j,k,l in ops:
        for q in range(i,j):
            if l>k:m[q]=(k+(q-i)*(l-k)//(j-i),max(k+(q-i)*(l-k)//(j-i),k+((q-i+1)*(l-k)+(j-i)-1)//(j-i)-1))
    at=lambda q,e:own[m[q][e]] if q in m else None
    dur=ws[-1].end-ws[0].start;gaps=[(x.word.strip(),round(y.start-x.end,2)) for x,y in zip(ws,ws[1:]) if y.start-x.end>.25]
    r=res[n];r["whisper"]={"heard":"".join(w.word for w in ws).strip(),"diff":[(" ".join(A[i:j])," ".join(H[k:l])) for o,i,j,k,l in ops if o!="equal"],"wpm":round(len(A)/dur*60),"seconds":round(dur,1),"pauses":gaps,"low":[(w.word.strip(),round(w.probability,2)) for w in ws if w.probability<.5],"words":[(w.word.strip(),round(w.start,2),round(w.end,2)) for w in ws]}
    print("WHISPER",n,r["whisper"]["wpm"],r["whisper"]["diff"],r["whisper"]["low"],flush=True)
    r["azure"]=[];q0=0
    for p in TEXT.split("\n\n"):
        q1=q0+len(norm(p));a,b=at(q0,0),at(q1-1,1);q0=q1
        if a is None or b is None:r["azure"].append({"err":"not aligned"});continue
        s=(ws[a-1].end+ws[a].start)/2 if a else 0;e=(ws[b].end+ws[b+1].start)/2 if b+1<len(ws) else 999
        ff("-i",t,"-ss",s,"-to",e,"-ar",16000,"-ac",1,"/tmp/a.wav");r["azure"].append(azure("/tmp/a.wav",p,"it-IT"))
    print("AZURE",n,json.dumps(r["azure"],ensure_ascii=False),flush=True)
    r["terms"]=[]
    for q in range(len(A)):
        for term,ref in TERMS.items():
            tt=term.split()
            if A[q:q+len(tt)]==tt and q in m and q+len(tt)-1 in m:
                a,b=at(q,0),at(q+len(tt)-1,1);s=max(0,ws[a].start-.12);e=ws[b].end+.15
                ff("-i",t,"-ss",s,"-to",e,"-af","adelay=300,apad=pad_dur=0.4","-ar",16000,"-ac",1,"/tmp/t.wav")
                sg,_=W.transcribe(pcm("/tmp/t.wav"),language="en",beam_size=5,condition_on_previous_text=False);sg=list(sg)
                z=azure("/tmp/t.wav",ref,"en-GB");r["terms"].append({"term":term,"whisper_en":" ".join(x.text.strip() for x in sg),"azure_en":z.get("acc"),"azure_heard":z.get("heard",z.get("err")),"weak":z.get("weak")})
    print("TERMS",n,[(x["term"],x["whisper_en"],x["azure_en"],x["azure_heard"]) for x in r["terms"]],flush=True);save()
# raw phonemes: what was really said, with no language model tidying it up
try:
    import torch,soundfile as sf
    from transformers import Wav2Vec2FeatureExtractor,Wav2Vec2ForCTC
    from huggingface_hub import hf_hub_download
    M="facebook/wav2vec2-xlsr-53-espeak-cv-ft";fe=Wav2Vec2FeatureExtractor.from_pretrained(M);md=Wav2Vec2ForCTC.from_pretrained(M).eval()
    inv={v:k for k,v in json.load(open(hf_hub_download(M,"vocab.json"))).items()}
    for t in takes:
        n=N(t);ff("-i",t,"-ar",16000,"-ac",1,"/tmp/p.wav");x,_=sf.read("/tmp/p.wav",dtype="float32")
        with torch.no_grad():ids=[int(i) for i in md(fe(x,sampling_rate=16000,return_tensors="pt").input_values).logits[0].argmax(-1)]
        ph=[(inv[i],k*len(x)/16000/len(ids)) for k,i in enumerate(ids) if (k==0 or ids[k-1]!=i) and not inv[i].startswith("<") and inv[i]!="|"]
        res[n]["ipa"]=[(w,"".join(p for p,s in ph if a-.03<=s<e)) for w,a,e in res[n]["whisper"]["words"]]
        print("IPA",n," ".join(f"{w}/{p}/" for w,p in res[n]["ipa"]),flush=True);save()
except Exception as e:print("IPA",repr(e)[:400])
save()
