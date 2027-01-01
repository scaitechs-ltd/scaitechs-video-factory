# How alike voice samples are across languages, and to the film voice. Author: Flavio Negri, SCAITECHS LTD
cd ~; pip install -q --user sherpa-onnx librosa >/dev/null 2>&1; mkdir -p p g; [ -f spk.onnx ] || curl -sL -o spk.onnx https://github.com/k2-fsa/sherpa-onnx/releases/download/speaker-recongition-models/wespeaker_en_voxceleb_resnet34_LM.onnx
V=https://resource2.heygen.ai/voice_preview; for x in craig:xIftCkLXwMlzZ83I0CZf pelayo:nzcQvZTZtaTR2vQlUhyX emiliano_MX:w5rS9EKr5K9wa2TqmeqB hernando_CO:vieyOVLwrjAKPFJ03PKC facundo_AR:ql1SrunVbOiRPg4oEf5P patricio_CL:wyVa2PxgqcYGlkDeIS99; do curl -s -o p/${x%%:*}.mp3 $V/${x##*:}.mp3; done
B=https://raw.githubusercontent.com/scaitechs-ltd/scaitechs-video-factory/film-voice; for d in pedro_Achird pedro_Umbriel marco_Algieba marco_Sadaltager; do for l in en it es fr; do curl -sf -o g/${d}_$l.mp3 $B/film_voice/out/presenters_4lang/$d/$l.mp3; done; done
for n in Algenib Alnilam Charon Enceladus Orus Schedar Zubenelgenubi; do curl -sf -o g/other_$n.mp3 $B/samples/presenter_m1/london/${n}_london.mp3; done
cat > e.py <<'E'
import sherpa_onnx,subprocess,numpy as np,glob,itertools,librosa
X=sherpa_onnx.SpeakerEmbeddingExtractor(sherpa_onnx.SpeakerEmbeddingExtractorConfig(model="spk.onnx",num_threads=2))
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-t","15","-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.float32)
def emb(x):
    s=X.create_stream();s.accept_waveform(16000,x);s.input_finished();v=np.array(X.compute(s));return v/np.linalg.norm(v)
def f0(x):
    f,v,_=librosa.pyin(x[:128000],fmin=60,fmax=350,sr=16000,frame_length=1024);return round(float(np.nanmedian(f)))
film=[load(f) for f in sorted(glob.glob("hg/FILM*.mp3"))]; C=[emb(x) for x in film]
print("film self",[round(float(a@b),2) for a,b in itertools.combinations(C,2)],"pitch",[f0(x) for x in film])
m=sum(C);m/=np.linalg.norm(m)
for n in ["Pedro Ignacio","Claire Pascale","Lucia MaryAnn","Marco A Alessandro","Marco B Lorenzo","Marco C Marco"]:
    w=[load(f"hg/{n} {l}.wav") for l in ("1 English","2 Italian","3 Spanish","4 French")];e=[emb(x) for x in w]
    print(n,"en-it en-es en-fr it-es it-fr es-fr",[round(float(a@b),2) for a,b in itertools.combinations(e,2)],"pitch",[f0(x) for x in w],"film",[round(float(x@m),2) for x in e],flush=True)
for f in sorted(glob.glob("g/*.mp3"))+sorted(glob.glob("p/*")):
    x=load(f);print(f,"film",round(float(emb(x)@m),2),"pitch",f0(x),flush=True)
E
/usr/bin/python3.14 e.py
