# push.sh JOBS_PER_MACHINE NAME... : compile, check for private media, push, print
cd /home/claude/w/gh; n=$1; shift
for x in "$@"; do cp ../kit/timed/$x.json kit/timed/; done; cp ../kit/{render.py,base.js,kit.js} kit/
python3 - $n "$@" <<'E2'
import sys,json; n=int(sys.argv[1]);a=sys.argv[2:]; json.dump([' '.join(a[i:i+n]) for i in range(0,len(a),n)],open('kit/jobs.json','w'))
E2
date +%s > kit/run.txt; git add -A
git ls-files | grep -Ei '\.(jpg|jpeg|mp4|mp3|wav|zip)$' && { echo "PRIVATE MEDIA, not pushed"; exit 1; }
git -c user.name="SCAITECHS" -c user.email="scaitechs@gmail.com" commit -qm "Drawing jobs" ; git push -q -u origin shorts-render && git rev-parse HEAD
