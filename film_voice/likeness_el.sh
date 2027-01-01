# Likeness across languages and word check for the samples in ~/el. Author: Flavio Negri, SCAITECHS LTD
cd ~; pip install -q --user sherpa-onnx librosa faster-whisper >/dev/null 2>&1; [ -f spk.onnx ] || curl -sL -o spk.onnx https://github.com/k2-fsa/sherpa-onnx/releases/download/speaker-recongition-models/wespeaker_en_voxceleb_resnet34_LM.onnx
cat > el.py <<'E'
import sherpa_onnx,subprocess,numpy as np,glob,itertools,librosa
X=sherpa_onnx.SpeakerEmbeddingExtractor(sherpa_onnx.SpeakerEmbeddingExtractorConfig(model="spk.onnx",num_threads=2))
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-t","15","-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.float32)
def emb(x):
    s=X.create_stream();s.accept_waveform(16000,x);s.input_finished();v=np.array(X.compute(s));return v/np.linalg.norm(v)
def f0(x): return round(float(np.nanmedian(librosa.pyin(x[:128000],fmin=60,fmax=350,sr=16000,frame_length=1024)[0])))
m=sum(emb(load(f)) for f in glob.glob("el/FILM*"));m/=np.linalg.norm(m);A={};W={}
L=("1 English","2 Italian","3 Spanish","4 French")
for n in ["Pedro Alonso","Claire Pascale","Lucia MaryAnn","Marco Lorenzo"]:
    w=[load(glob.glob(f"el/*{n} ElevenLabs {l}*")[0]) for l in L];e=[emb(x) for x in w];A[n]=e;W[n]=w
    print(n,"en-it en-es en-fr it-es it-fr es-fr",[round(float(a@b),2) for a,b in itertools.combinations(e,2)],"pitch",[f0(x) for x in w],"film",[round(float(x@m),2) for x in e],"sec",[round(len(x)/16000,1) for x in w],flush=True)
print("Pedro-Marco",[round(float(a@b),2) for a,b in zip(A["Pedro Alonso"],A["Marco Lorenzo"])],"Claire-Lucia",[round(float(a@b),2) for a,b in zip(A["Claire Pascale"],A["Lucia MaryAnn"])])
from faster_whisper import WhisperModel
M=WhisperModel("small",device="cpu",compute_type="int8")
for n in W:
    for l,x in zip(L,W[n]): s,i=M.transcribe(x);print(n,l,i.language,round(i.language_probability,2)," ".join(y.text.strip() for y in s),flush=True)
E
/usr/bin/python3.14 el.py 2>/dev/null
