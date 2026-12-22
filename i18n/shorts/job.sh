#!/bin/bash
# one topic, one language: records, times, draws, mixes and checks its reel and short. Nothing is published. Author: Flavio Negri.
set -u; G=$GITHUB_WORKSPACE; KIT=$G/src/kit; OUT=/tmp/out; mkdir -p $OUT $G/res/voice/${LG}_shorts $G/res/films_shorts/$LG; bad=0; mkdir -p $KIT/work $KIT/out
cd $G; if [ -f res/vault/pack.enc ]; then python3 i18n/film/vault.py open res/vault/pack.enc /tmp/pack.tar && mkdir -p src/m $KIT/r/hdd $KIT/r/net && tar xf /tmp/pack.tar -C /tmp && mv /tmp/pack/music2.mp3 src/m/audiodollar.mp3 && mv /tmp/pack/*.jpg $KIT/r/ && for c in hdd net; do ffmpeg -v error -i /tmp/pack/$c.mp4 -frames:v 126 -q:v 4 $KIT/r/$c/%03d.jpg; done; fi; rm -rf /tmp/pack.tar /tmp/pack
python3 - <<P
p='$KIT/mix.py'; s=open(p).read(); s=s.replace("SY={x['id']:x['sync']['at'] for x in json.load(open(f'{W}/open/sound_effects/sync_points.json'))}","SY={}").replace("for _,n,t,db in cues(d):","for _,n,t,db in []:"); open(p,'w').write(s)
P
for z in $NAMES; do
  n=${z%%:*}; r=${z#*:}; sig=${r%%:*}; b=${r#*:}; echo "== $n"; V=/tmp/v/$n
  T=$(python3 -c "import json,hashlib;d=json.load(open('res/shorts_$LG/$n.json'));print(hashlib.sha1('|'.join(u['t']['$LG'] for u in d['units']).encode()).hexdigest()[:12])")
  old=$(python3 -c "import json;d=json.load(open('res/voice/${LG}_shorts/${n}_$LG.json'));print(d['artifact_run'] if d['sig']=='$T' else '')" 2>/dev/null)
  [ -n "$old" ] && gh run download $old -R $GITHUB_REPOSITORY -n short-$LG-$KEY -D /tmp/old 2>/dev/null; mkdir -p $V
  if [ -f /tmp/old/${n}_${LG}_part1.mp3 ]; then cp /tmp/old/${n}_${LG}_part1.mp3 $V/; echo "voice kept"
  else (cd i18n && python3 -u narrate.py ../res/shorts_$LG/$n.json $V --budget $b --lang $LG) || { bad=1; continue; }
    python3 - <<P
import json; f='$V/${n}_$LG.json'; d=json.load(open(f)); d['artifact_run']=$GITHUB_RUN_ID; json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
P
    cp $V/*.json res/voice/${LG}_shorts/; fi
  cp $V/*.mp3 $OUT/
  python3 -u i18n/shorts/retime.py $n $LG $KIT $G/res $V || { bad=1; continue; }
  (cd $KIT && python3 render.py $n public && python3 assemble.py $n | tee /tmp/a.txt; python3 -c "
import kit,json; d=json.load(open('timed/$n.json')); f=kit.visual('$n',d); json.dump(f,open('/tmp/f.json','w'),ensure_ascii=False); print('layout faults:',len(f)); print('\n'.join(f[:20]))")
  mv $KIT/out/$n.mp4 $OUT/${n}_$LG.mp4 && mv $KIT/out/$n.srt $OUT/${n}_$LG.srt || { bad=1; continue; }
  ffmpeg -v error -y -i $OUT/${n}_$LG.mp4 -vf "fps=1/$( [[ $n == *reel ]] && echo 3 || echo 6 ),scale=216:-2,tile=8x4" -frames:v 1 -q:v 4 $OUT/${n}_$LG.jpg
  python3 - <<P
import json; a=open('/tmp/a.txt').read().strip().split('\n')[-1]; f=json.load(open('/tmp/f.json')); d=json.load(open('$KIT/timed/$n.json')); json.dump(dict(name='$n',lang='$LG',sig='$sig',run=$GITHUB_RUN_ID,title=d['title'],next=d['next'],seconds=d['dur'],check=a,layout=f),open('$OUT/$n.json','w'),ensure_ascii=False,indent=1)
P
  cp $OUT/$n.json $OUT/${n}_$LG.jpg $OUT/${n}_$LG.srt res/films_shorts/$LG/
done
exit $bad
