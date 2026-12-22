#!/bin/bash
# Free presenter-opening test: existing Ada footage + the narration of a published film, only the mouth is redrawn.
# Kaggle, accelerator GPU T4 x2, internet on. LatentSync 1.5 (256 px) on card 0 and 1.6 (512 px) on card 1, side by side.
#   !curl -sSL -o /tmp/t.sh https://raw.githubusercontent.com/scaitechs-ltd/scaitechs-video-factory/main/lipsync/opening_test.sh; bash /tmp/t.sh < /dev/null
set -e; export MPLBACKEND=agg
W=/tmp/w; OUT=/kaggle/working/out; mkdir -p $W $OUT; cd $W; T0=$(date +%s)
LEN=11.5; SS=25; X=620; Y=0; S=640
FILM=https://scaitechsvideos.blob.core.windows.net/videos/evo/EVO_Ep02_v5.0.mp4
ADA=https://raw.githubusercontent.com/scaitechs-ltd/scaitechs-video-factory/main/academy/cafm-eam-welcome-v10/Ada_CAFM_EAM_Academy_Welcome_EN_1080p_v10.mp4
nvidia-smi --query-gpu=index,name,memory.total --format=csv
echo "== 1 footage and voice"
curl -sSfL -o ada.mp4 $ADA
ffmpeg -v error -y -t $LEN -i $FILM -vn -ac 2 -ar 48000 mix.wav
ffmpeg -v error -y -ss $SS -t $LEN -i ada.mp4 -an -r 25 -c:v libx264 -crf 10 base.mp4
ffmpeg -v error -y -i base.mp4 -vf "crop=$S:$S:$X:$Y" -r 25 -c:v libx264 -crf 8 crop.mp4
echo "== 2 tools"
pip install -q uv 2>&1 | tail -1 || true
[ -d ls ] || git clone -q --depth 1 https://github.com/bytedance/LatentSync ls
[ -d /tmp/ve ] || uv venv -q -p 3.10 /tmp/ve
grep -v -i '^gradio' ls/requirements.txt | sed 's/mediapipe==0.10.11/mediapipe==0.10.21/' > req.txt
uv pip install -q --index-strategy unsafe-best-match -p /tmp/ve/bin/python -r req.txt setuptools\<81 > inst.txt 2>&1 || { tail -8 inst.txt; echo "INSTALL FAILED"; exit 1; }
pip install -q demucs 2>&1 | tail -1 || true
(python -m demucs --two-stems vocals -o sep mix.wav > demucs.txt 2>&1 && cp sep/*/mix/vocals.wav voice.wav) || { echo "voice split failed, using the full sound"; cp mix.wav voice.wav; }
ffmpeg -v error -y -i voice.wav -ac 1 -ar 16000 drive.wav
/tmp/ve/bin/python - <<'P'
from huggingface_hub import hf_hub_download as h
for v in ("1.5","1.6"):
    for f in ("whisper/tiny.pt","latentsync_unet.pt"): h(f"ByteDance/LatentSync-{v}",f,local_dir=f"/tmp/w/ck{v}")
P
sed -i 's/get_device_capability()\[0\] > 7/get_device_capability()[0] >= 7/' ls/scripts/inference.py; grep -c '>= 7' ls/scripts/inference.py  # T4: half precision, half the memory
mkdir -p ls/checkpoints/whisper; cp ck1.5/whisper/tiny.pt ls/checkpoints/whisper/
echo "== 3 lips, both versions at once"
run() { v=$1; g=$2; c=$3; rm -rf ls$g; cp -r ls ls$g; cd ls$g; s=$(date +%s)
  CUDA_VISIBLE_DEVICES=$g PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True PATH=/tmp/ve/bin:$PATH /tmp/ve/bin/python -m scripts.inference --unet_config_path configs/unet/$c \
   --inference_ckpt_path /tmp/w/ck$v/latentsync_unet.pt --inference_steps 25 --guidance_scale 1.5 --enable_deepcache \
   --video_path $W/crop.mp4 --audio_path $W/drive.wav --video_out_path $W/lips$v.mp4 > $OUT/log_$v.txt 2>&1 && echo "version $v: done in $(( $(date +%s)-s )) s" || { echo "version $v: FAILED"; tail -4 $OUT/log_$v.txt; }; }
(run 1.5 0 stage2.yaml) & (run 1.6 1 stage2_512.yaml) & wait
echo "== 4 put the face back, soft edge, film sound"
for v in 1.5 1.6; do [ -f lips$v.mp4 ] || continue
 ffmpeg -v error -y -i base.mp4 -i lips$v.mp4 -i mix.wav -filter_complex "[1:v]scale=$S:$S,format=yuva420p,geq=lum='p(X,Y)':cb='p(X,Y)':cr='p(X,Y)':a='255*min(1,min(min(X,W-1-X),H-1-Y)/24)'[f];[0:v][f]overlay=$X:$Y:eof_action=pass,format=yuv420p[v]" -map "[v]" -map 2:a -shortest -c:v libx264 -crf 17 -c:a aac -b:a 192k $OUT/Ada_opening_free_$v.mp4; done
A=$OUT/Ada_opening_free_1.5.mp4; B=$OUT/Ada_opening_free_1.6.mp4
[ -f $A ] && [ -f $B ] && ffmpeg -v error -y -i $A -i $B -filter_complex "[0:v]crop=$S:$S:$X:$Y[a];[1:v]crop=$S:$S:$X:$Y[b];[a][b]hstack[v]" -map "[v]" -map 0:a -c:v libx264 -crf 19 -c:a copy $OUT/compare_15_left_16_right.mp4
ls -la $OUT; echo "ALL DONE in $(( $(date +%s)-T0 )) s"
