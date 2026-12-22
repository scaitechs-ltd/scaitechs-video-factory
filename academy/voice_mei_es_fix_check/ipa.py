import glob,os,subprocess,numpy as np,torch
from faster_whisper import WhisperModel
from transformers import AutoModelForCTC,AutoFeatureExtractor
from huggingface_hub import hf_hub_download
import json
M="facebook/wav2vec2-lv-60-espeak-cv-ft";m=AutoModelForCTC.from_pretrained(M);fe=AutoFeatureExtractor.from_pretrained(M);V={v:k for k,v in json.load(open(hf_hub_download(M,"vocab.json"))).items()}
w=WhisperModel("large-v3",device="cpu",compute_type="int8")
for f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__))+"/seg*.wav")):
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ar","16000","-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).copy()
    with torch.no_grad():ids=m(**fe(a,sampling_rate=16000,return_tensors="pt")).logits[0].argmax(-1).tolist()
    o=[];p=None
    for k,i in enumerate(ids):
        if i!=p and not V[i].startswith("<"):o.append(f"{V[i]}@{k*.02:.2f}")
        p=i
    print("RES",os.path.basename(f),"IPA"," ".join(o))
    if "_ref_" in f:continue
    for l in("es","en"):
        s,_=w.transcribe(a,language=l,word_timestamps=True);print("RES",os.path.basename(f),l," ".join(f"{q.word.strip()}@{q.start:.2f}" for x in s for q in x.words))
