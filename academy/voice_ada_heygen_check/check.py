import glob,json,os,sys,subprocess,numpy as np
from faster_whisper import WhisperModel
w=WhisperModel("large-v3",device="cpu",compute_type="int8");R={}
for f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__))+"/*.wav")):
    n=os.path.basename(f)[:-4];a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ar","16000","-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32);s,_=w.transcribe(a,language=n[:2],word_timestamps=True,beam_size=5)
    R[n]=[[round(float(x.start),2),round(float(x.end),2),x.word.strip(),round(float(x.probability),2)] for g in s for x in g.words]
    print("RES",n," ".join(x[2] for x in R[n]));print("TIM",n,json.dumps(R[n],ensure_ascii=False),flush=True)
