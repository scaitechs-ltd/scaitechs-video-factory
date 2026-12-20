#!/bin/bash
# Lip-sync repair on a free Kaggle GPU (LatentSync 1.6, ByteDance, Apache 2.0).
# Regenerates ONLY Ada's mouth so it follows the clip's own HeyGen voice. Picture elsewhere and voice untouched.
# Usage inside a Kaggle notebook (GPU on, internet on):
#   !git clone -q --depth 1 https://github.com/scaitechs-ltd/scaitechs-video-factory /kaggle/working/vf
#   !bash /kaggle/working/vf/lipsync/kaggle_run.sh clip1
set -e
N=${1:-clip1}
VF=/kaggle/working/vf; D=$VF/lipsync/$N; OUT=/kaggle/working/out; mkdir -p $OUT
ORIG="$(ls $D/*_original.mp4)"; VOICE="$(ls $D/*_voice.wav)"
read W H X Y S < $D/crop.txt
nvidia-smi --query-gpu=name,memory.total --format=csv

echo "== 1/4 LatentSync and models"
cd /kaggle/working
[ -d ls ] || git clone -q --depth 1 https://github.com/bytedance/LatentSync ls
cd ls
grep -v -E '^(torch|torchvision|--extra-index-url|gradio)' requirements.txt | sed 's/mediapipe==0.10.11/mediapipe==0.10.21/' > req_k.txt
pip install -q -r req_k.txt 2>&1 | tail -3 || true
pip install -q "huggingface_hub[cli]" 2>&1 | tail -1 || true
python - <<'PY'
from huggingface_hub import hf_hub_download
for f in ["whisper/tiny.pt","latentsync_unet.pt"]:
    print(hf_hub_download("ByteDance/LatentSync-1.6", f, local_dir="checkpoints"))
PY

echo "== 2/4 Face crop (enlarged so the detector finds the face)"
ffmpeg -v error -y -i "$ORIG" -an -vf "crop=$W:$H:$X:$Y,scale=$((W*S)):$((H*S)):flags=lanczos" -r 25 -c:v libx264 -crf 12 -preset medium /tmp/in.mp4

echo "== 3/4 Lip-sync on GPU"
time python -m scripts.inference --unet_config_path configs/unet/stage2_512.yaml \
  --inference_ckpt_path checkpoints/latentsync_unet.pt --inference_steps 20 --guidance_scale 1.5 \
  --enable_deepcache --video_path /tmp/in.mp4 --audio_path "$VOICE" --video_out_path /tmp/out.mp4

echo "== 4/4 Paste back, keep the ORIGINAL voice bit for bit, build the comparison"
R=$OUT/${N}_lipsync_latentsync_v1.mp4
ffmpeg -v error -y -i "$ORIG" -i /tmp/out.mp4 -filter_complex "[1:v]scale=$W:$H:flags=lanczos,setsar=1[f];[0:v][f]overlay=$X:$Y:eof_action=pass,format=yuv420p[v]" \
  -map "[v]" -map 0:a -c:v libx264 -crf 16 -preset medium -c:a copy "$R"
# comparison: original face (left) and repaired face (right), enlarged, with the voice
ffmpeg -v error -y -i "$ORIG" -i "$R" -filter_complex \
 "[0:v]crop=$W:$H:$X:$Y,scale=540:540,drawtext=text='BEFORE (HeyGen)':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[a];\
  [1:v]crop=$W:$H:$X:$Y,scale=540:540,drawtext=text='AFTER (repaired)':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[b];[a][b]hstack,format=yuv420p[v]" \
 -map "[v]" -map 0:a -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 128k $OUT/${N}_before_after_v1.mp4

python - "$ORIG" "$R" $W $H $X $Y > $OUT/${N}_report_v1.txt <<'PY'
import subprocess, numpy as np, sys, hashlib
o, r, W, H, X, Y = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:])
def mouth(f):  # motion energy in the lower-middle part of the face crop (the mouth)
    x=X+W//4; y=Y+int(0.58*H); w=W//2; h=int(0.27*H)
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'crop={w}:{h}:{x}:{y},scale=64:32,format=gray','-r','25','-f','rawvideo','-'],capture_output=True).stdout
    F=np.frombuffer(b,np.uint8).reshape(-1,2048).astype(np.float32); return np.abs(np.diff(F,axis=0)).mean(1)
def env(f):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)
    n=len(a)//320; return np.sqrt((a[:n*320].reshape(n,320)**2).mean(1))
def lag(m,e):
    n=min(len(m),len(e)); m=(m[:n]-m[:n].mean())/m[:n].std(); e=(e[:n]-e[:n].mean())/e[:n].std(); best=(0,-9)
    for L in range(-40,41):
        a=e[max(0,L):n+min(0,L)]; b=m[max(0,-L):n-max(0,L)]; c=float((a*b).mean())
        if c>best[1]: best=(L,c)
    return best
def amd5(f): return subprocess.run(['ffmpeg','-v','error','-i',f,'-map','0:a','-c','copy','-f','md5','-'],capture_output=True,text=True).stdout.strip()
e=env(o)
for name,f in [('BEFORE (HeyGen original)',o),('AFTER  (repaired)       ',r)]:
    L,c=lag(mouth(f),e); print(f'{name}: lips vs voice offset {L*40:+5d} ms, match strength {c:.2f}')
a1,a2=amd5(o),amd5(r); print('Voice identical to HeyGen original:', 'YES' if a1==a2 else 'NO', a1, a2)
for f in (o,r):
    print(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_type,duration,nb_frames','-of','compact',f],capture_output=True,text=True).stdout.strip())
PY
cat $OUT/${N}_report_v1.txt
ls -la $OUT
