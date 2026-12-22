import glob,json,os,sys
from faster_whisper import WhisperModel
w=WhisperModel("large-v3",device="cpu",compute_type="int8");R={}
for f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__))+"/*.wav")):
    n=os.path.basename(f)[:-4];s,_=w.transcribe(f,language=n[:2],word_timestamps=True,beam_size=5)
    R[n]=[[round(float(x.start),2),round(float(x.end),2),x.word.strip(),round(float(x.probability),2)] for g in s for x in g.words]
    print("RES",n," ".join(x[2] for x in R[n]));print("TIM",n,json.dumps(R[n],ensure_ascii=False),flush=True)
