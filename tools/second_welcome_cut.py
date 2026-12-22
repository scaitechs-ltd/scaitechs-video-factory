"""Cuts the spoken second welcome and changes the bottom right note. No redraw, nothing published.
python3 tools/second_welcome_cut.py KEY film.mp4 out.mp4 [seconds of the film to use, for a sample]
Needs branch long-videos-v5 fetched as origin/long-videos-v5, and the Inter font (apt: fonts-inter).
Approved by Flavio Negri, 22 December 2026; to be used only when the shared log says OPENINGS APPROVED. Ada and Mei films only: Mark keeps his sentence.
Tested on evo_ep02. P0 and P1 depend on the scene changes, so look at the join of every film.
Captions and chapters after the cut move earlier by (b - a). Author: Flavio Negri, SCAITECHS LTD."""
import json,re,subprocess,sys
k,src,out=sys.argv[1:4]; lim=sys.argv[4:] 
g=lambda f:json.loads(subprocess.check_output(['git','show',f'origin/long-videos-v5:longform/ep/{k}/{f}']))
w=g('words.json')['words']; n=lambda x:re.sub(r"[^\w']",'',x.replace('’',"'"))
i=next(i for i in range(len(w)) if n(w[i][0])=="I'm" and n(w[i+1][0]) in('Ada','Mei','Mark'))
j=next(j for j in range(i,len(w)) if re.search(r'[.!?]$',w[j][0]))
L=.7; F=lambda t:round(t*30)/30; a=F(w[i][1]+L-.12); b=F(w[j+1][1]+L-.12)
print('cut',a,b,'| before:',' '.join(x[0] for x in w[i-4:i]),'| cut:',' '.join(x[0] for x in w[i:j+1]),'| after:',' '.join(x[0] for x in w[j+1:j+7]))
# picture: leave before the wipe into the old card, hold that frame, come back after the wipe out of it
P0,P1=.30,.40
pa=F(a-P0); pb=F(b+P1); hold=round((a+(pb-b)-pa)*30)
note='AI-generated presenter and voice'
font='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
v=(f"[0:v]split[v1][v2];[v1]trim=0:{pa},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop={hold}[x];[v2]trim=start={pb},setpts=PTS-STARTPTS[y];[x][y]concat=n=2:v=1[z];"
   f"[z]drawbox=x=1400:y=1027:w=520:h=53:color=0x0b1023:t=fill,drawtext=fontfile={font}:text='{note}':fontsize=28:fontcolor=0xc4d3ee:x=1880-tw:y=1052-ascent/2+2[v];"
   f"[0:a]asplit[a1][a2];[a1]atrim=0:{a+.06},asetpts=PTS-STARTPTS[p];[a2]atrim=start={b-.06},asetpts=PTS-STARTPTS[q];[p][q]acrossfade=d=0.12:c1=tri:c2=tri[s]")
subprocess.run(['ffmpeg','-v','error','-y']+(['-t',lim[0]] if lim else [])+['-i',src,'-filter_complex',v,'-map','[v]','-map','[s]','-c:v','libx264','-crf','18','-preset','veryfast','-profile:v','high','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart','-metadata','artist=Flavio Negri','-metadata','copyright=SCAITECHS LTD',out],check=True)
