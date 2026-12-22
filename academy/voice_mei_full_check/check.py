import glob,json,os,subprocess,sys,numpy as np
from faster_whisper import WhisperModel
A=sys.argv[1];w=WhisperModel("large-v3",device="cpu",compute_type="int8",cpu_threads=4);H=[]
for f in sorted(glob.glob(A+"/*_A_part*.wav")):
    n=os.path.basename(f)[:-4];a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ar","16000","-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
    s,_=w.transcribe(a,language=n.split("_")[1].lower(),word_timestamps=True,beam_size=5);W=[x for g in s for x in g.words]
    print("RES",n," ".join(x.word.strip() for x in W),flush=True)
    print("LOW",n,[(round(float(x.start),1),x.word.strip(),round(float(x.probability),2)) for x in W if x.probability<.5],flush=True)
    for x in W:
        if x.word.strip(" .,;:").lower() in("maximo","máximo","máximo.","evolution","dashboard","cafm","eam","birt","cognos","copilot","ada"):H.append((n,x.word.strip(),float(x.start),float(x.end),a[max(0,int((x.start-.12)*16000)):int((x.end+.12)*16000)]))
import torch
from transformers import AutoProcessor,AutoModelForCTC
M="facebook/wav2vec2-lv-60-espeak-cv-ft"
try:
    from huggingface_hub import hf_hub_download
    v={i:k for k,i in json.load(open(hf_hub_download(M,"vocab.json"))).items()};m=AutoModelForCTC.from_pretrained(M).eval()
    for n,t,s,e,a in H:
        x=torch.tensor((a-a.mean())/(a.std()+1e-6))[None]
        with torch.no_grad():i=m(x).logits.argmax(-1)[0].tolist()
        o=[v[k] for j,k in enumerate(i) if (j==0 or k!=i[j-1])];print("IPA",n,round(s,1),t,"".join(c for c in o if c not in("<pad>","<s>","</s>","|")),flush=True)
except Exception as e:print("IPA failed",repr(e))
