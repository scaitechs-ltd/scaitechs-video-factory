# save.sh "message" : put kit, storyboards, timings and the status list on the public branch (never recordings, music or licensed media)
cd /home/claude/w/kit; python3 status.py > ../gh/STATUS.md
cp GUIDE.md TITLES.tsv base.js kit.js kit.py align.py mix.py render.py assemble.py dsl.py ready.py lintall.py lt.py sheet2.py status.py fetch.sh save.sh RESUME.md review.py ../gh/kit/ ; cp boards/*.json ../gh/kit/boards/; cp words/*.json ../gh/kit/words/; cp mk/*.py ../gh/kit/mk/; cp script/*.txt ../gh/kit/script/
cp ../getaudio.py ../gh/kit/; mkdir -p ../gh/kit/reviews ../gh/kit/srt; cp reviews/* ../gh/kit/reviews/ 2>/dev/null; cp out/*.srt ../gh/kit/srt/ 2>/dev/null
cd ../gh; git add -A
git ls-files | grep -Eiv '\.(js|py|json|md|txt|tsv|sh|yml|srt|html|woff2)$|^kit/r/logo\.png$|^kit/r/(base\.js|kit\.js|timed)$' && { echo "UNEXPECTED FILE TYPE, not pushed"; exit 1; }
git -c user.name="SCAITECHS" -c user.email="scaitechs@gmail.com" commit -qm "$1" && git push -q origin shorts-render 2>&1 | grep -v -i "push\|acknowledg"; git log --oneline | head -1
