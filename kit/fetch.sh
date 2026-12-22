# fetch.sh RUN_ID : download the drawn pieces
R=repos/scaitechs-ltd/scaitechs-video-factory/actions; cd /home/claude/w/kit; mkdir -p dl/$1
RD=" $(cat redo.txt | tr '\n' ' ') "; NEW=${2:-old}
gh api --paginate "$R/runs/$1/artifacts?per_page=100" --jq '.artifacts[]|[.id,.name]|@tsv' | while read i n; do
 [ -f dl/$1/$n.zip ] && continue; gh api $R/artifacts/$i/zip > dl/$1/$n.part && mv dl/$1/$n.part dl/$1/$n.zip && python3 -I -c "
import zipfile,tarfile,io,sys
z=zipfile.ZipFile(sys.argv[1]);t=tarfile.open(fileobj=io.BytesIO(z.read('seg.tar')));t.extractall('.',filter='data')" dl/$1/$n.zip && echo got $n
done
