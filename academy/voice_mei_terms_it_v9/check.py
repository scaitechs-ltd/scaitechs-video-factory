"""English terms inside the Italian Aoede takes, cut with wide margins (word timings run early), plus one repair sentence if quota allows."""
import os,re,json,base64,subprocess,urllib.request,urllib.error
import numpy as np
K=os.environ["GEMINI_API_KEY"];words=json.load(open(os.path.join(os.path.dirname(__file__),"words.json")));res={}
def save():json.dump(res,open("out/terms_MEI.json","w"),ensure_ascii=False,indent=1)
def ff(*a):subprocess.run(["ffmpeg","-y","-v","error",*map(str,a)],check=True)
def pcm(f):return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ar","16000","-ac","1","-"],check=True,capture_output=True).stdout,dtype=np.float32)
T=[("Skytex Academy","Skytex Academy"),("analytics","analytics"),("asset","asset"),("dashboard","dashboard"),("Power BI","Power BI"),("Microsoft Fabric","Microsoft Fabric"),("Azure Data Factory","Azure Data Factory"),("SQL Server","SQL Server"),("Oracle","Oracle"),("DB2","D B two"),("BIRT|BERT","Burt"),("Cognos","Cognos"),("MRI Evolution","M R I Evolution")]
REP="Vedremo anche Burt, Cognos e i report di M.R.I. Evolution."
p="Voice: a Chinese woman of about 29 who lives in London and speaks beautiful native-level Italian. Bright, warm, clear, friendly, expressive, calm unhurried pace. Language: Italian. Burt is a software name said exactly like the English first name Burt (rhymes with 'hurt', silent R, never 'beert'). M.R.I. is said as English letters 'em-ar-eye', then Evolution as in British English. All other words perfect native Italian. Read aloud only this text:\n\n"+REP
b=json.dumps({"contents":[{"parts":[{"text":p}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":"Aoede"}}}}}).encode()
for m in ["gemini-3.1-flash-tts-preview","gemini-2.5-flash-preview-tts"]:
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=b,headers={"Content-Type":"application/json","x-goog-api-key":K}),timeout=150))
        open("r.pcm","wb").write(base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]));ff("-f","s16le","-ar",24000,"-ac",1,"-i","r.pcm","out/MEI_Aoede_repair.wav");print("REPAIR OK",m,flush=True);break
    except urllib.error.HTTPError as e:print("REPAIR",m,e.code,flush=True)
    except Exception as e:print("REPAIR",m,repr(e)[:150],flush=True)
def azure(wav,ref):
    k,rg=os.environ["AZURE_SPEECH_KEY"],os.environ["AZURE_SPEECH_REGION"]
    h=base64.b64encode(json.dumps({"ReferenceText":ref,"GradingSystem":"HundredMark","Granularity":"Word","Dimension":"Comprehensive","EnableMiscue":"True"}).encode()).decode()
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request(f"https://{rg}.stt.speech.microsoft.com/speech/recognition/conversation/cognitiveservices/v1?language=en-GB&format=detailed",data=open(wav,"rb").read(),headers={"Ocp-Apim-Subscription-Key":k,"Content-Type":"audio/wav; codecs=audio/pcm; samplerate=16000","Pronunciation-Assessment":h}),timeout=60))["NBest"][0];g=lambda x:x.get("PronunciationAssessment",x)
        return [r["Display"],[(w["Word"],g(w).get("AccuracyScore")) for w in r["Words"] if g(w).get("ErrorType")!="Insertion"]]
    except Exception as e:return [repr(e)[:80],[]]
from faster_whisper import WhisperModel
W=WhisperModel("large-v3",device="cpu",compute_type="int8",cpu_threads=4)
if os.path.exists("out/MEI_Aoede_repair.wav"):
    s,_=W.transcribe(pcm("out/MEI_Aoede_repair.wav"),language="it",word_timestamps=True);words["MEI_Aoede_repair"]=[(w.word.strip(),w.start,w.end) for x in s for w in x.words];print("REPAIR HEARD",words["MEI_Aoede_repair"],flush=True)
import torch
from transformers import Wav2Vec2FeatureExtractor,Wav2Vec2ForCTC
from huggingface_hub import hf_hub_download
M="facebook/wav2vec2-lv-60-espeak-cv-ft";fe=Wav2Vec2FeatureExtractor.from_pretrained(M);md=Wav2Vec2ForCTC.from_pretrained(M).eval()
inv={v:k for k,v in json.load(open(hf_hub_download(M,"vocab.json"))).items()}
def ipa(f):
    with torch.no_grad():ids=[int(i) for i in md(fe(pcm(f),sampling_rate=16000,return_tensors="pt").input_values).logits[0].argmax(-1)]
    return "".join(inv[i] for k,i in enumerate(ids) if (k==0 or ids[k-1]!=i) and not inv[i].startswith("<"))
for n,ws in words.items():
    src=f"in/{n}.wav" if os.path.exists(f"in/{n}.wav") else f"out/{n}.wav";res[n]=[]
    for pat,ref in T:
        for i in range(len(ws)):
            pp=pat.split(" ")
            if i+len(pp)<=len(ws) and all(re.fullmatch(a,re.sub(r"\W","",ws[i+j][0]),re.I) for j,a in enumerate(pp)):
                s,e=ws[i][1],ws[i+len(pp)-1][2];ff("-i",src,"-ss",max(0,s),"-to",e+.42,"-af","adelay=250,apad=pad_dur=0.4","-ar",16000,"-ac",1,"/tmp/t.wav")
                g,_=W.transcribe(pcm("/tmp/t.wav"),language="en",beam_size=5,condition_on_previous_text=False)
                r=[pat," ".join(x.text.strip() for x in g),*azure("/tmp/t.wav",ref),ipa("/tmp/t.wav")];res[n].append(r);print("TERM",n,r,flush=True);save();break
save()
