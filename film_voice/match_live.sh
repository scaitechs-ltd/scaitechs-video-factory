# Film recordings of Ada and Mei against their live welcome videos, per language. Author: Flavio Negri, SCAITECHS LTD
cd ~; cat > ml.py <<'E'
import sherpa_onnx,subprocess,numpy as np,glob,itertools
X=sherpa_onnx.SpeakerEmbeddingExtractor(sherpa_onnx.SpeakerEmbeddingExtractorConfig(model="spk.onnx",num_threads=2))
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-vn","-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.float32)
def emb(x):
    s=X.create_stream();s.accept_waveform(16000,x);s.input_finished();v=np.array(X.compute(s));return v/np.linalg.norm(v)
L=("en","it","es","fr");V={};G={}
for p,k in(("Ada","ada"),("Mei","mei")):
    for l in L:
        g=sorted(glob.glob(f"lv/{k}-welcome-{l}-v*.mp4"));s="04" if p=="Ada" else "05"
        G[p,l]=emb(load(f"snd/FILM_v20_S{s}_{p}_{l.upper()}_voice_v1.mp3"))
        if g:
            x=load(g[-1]);n=16000*28;c=[emb(x[i:i+n]) for i in range(0,max(1,len(x)-n//2),n)];V[p,l]=c
            a=[float(u@w) for u,w in itertools.combinations(c,2)]
            print(p,l,g[-1][3:],"live with itself",round(np.mean(a),2) if a else None,"| film vs live",[round(float(G[p,l]@u),2) for u in c],flush=True)
for p in("Ada","Mei"): print(p,"film across languages",[(a+b,round(float(G[p,a]@G[p,b]),2)) for a,b in itertools.combinations(L,2)])
print("Ada film vs Mei live",[round(float(G["Ada",l]@np.mean(V["Mei",l],0)),2) for l in L if ("Mei",l) in V])
E
/usr/bin/python3.14 ml.py 2>/dev/null
