# Clean sound files, word check and voice likeness for the film texts of the four presenters. Author: Flavio Negri, SCAITECHS LTD
cd ~; pip install -q --user sherpa-onnx faster-whisper >/dev/null 2>&1; [ -f spk.onnx ] || curl -sL -o spk.onnx https://github.com/k2-fsa/sherpa-onnx/releases/download/speaker-recongition-models/wespeaker_en_voxceleb_resnet34_LM.onnx
mkdir -p snd; for f in fv/*.mp4; do b=$(basename "$f" .mp4 | tr ' ' '_'); [ -f snd/$b.mp3 ] || ffmpeg -v error -y -i "$f" -vn -ac 1 -ar 48000 -b:a 192k snd/$b.mp3; done
cat > cf.py <<'E'
import sherpa_onnx,subprocess,numpy as np,glob,itertools
X=sherpa_onnx.SpeakerEmbeddingExtractor(sherpa_onnx.SpeakerEmbeddingExtractorConfig(model="spk.onnx",num_threads=2))
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.float32)
def emb(x):
    s=X.create_stream();s.accept_waveform(16000,x);s.input_finished();v=np.array(X.compute(s));return v/np.linalg.norm(v)
F=sorted(glob.glob("snd/FILM*.mp3"));A={f:load(f) for f in F};E={f:emb(x) for f,x in A.items()}
for p in ("Pedro","Claire","Lucia","Marco"):
    k=[f for l in("EN","IT","ES","FR") for f in F if f"{p}_{l}" in f]
    print(p,"likeness",[round(float(E[a]@E[b]),2) for a,b in itertools.combinations(k,2)],"sec",[round(len(A[f])/16000,1) for f in k],"peak",[round(float(abs(A[f]).max()),2) for f in k],flush=True)
from faster_whisper import WhisperModel
M=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2)
for f in F:
    s,i=M.transcribe(A[f],language=f.split("_")[4].lower(),beam_size=1);print("##",f[4:-4],"|"," ".join(y.text.strip() for y in s),flush=True)
E
/usr/bin/python3.14 cf.py 2>/dev/null
