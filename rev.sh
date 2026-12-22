# rev.sh PER_MACHINE NAME... : ask GitHub for the Gemini review of these videos
cd /home/claude/w/gh; n=$1; shift; cp ../kit/review.py ../kit/render.py kit/; for x in "$@"; do cp ../kit/timed/$x.json kit/timed/; done; cp ../m/audio_version.json kit/
python3 -c "
import sys,json;n=int(sys.argv[1]);a=sys.argv[2:];json.dump([' '.join(a[i:i+n]) for i in range(0,len(a),n)],open('kit/review_jobs.json','w'))" $n "$@"
date +%s > kit/review_run.txt; git add -A; git -c user.name="SCAITECHS" -c user.email="scaitechs@gmail.com" commit -qm "Peer review jobs"; git push -q origin shorts-render 2>&1 | grep -i "reject\|error"; git log --oneline | head -1
