# One listening file per language: the six presenters in film order, name on screen, same loudness. Author: Flavio Negri, SCAITECHS LTD
cd ~; mkdir -p snd mei lst; R=https://raw.githubusercontent.com/scaitechs-ltd/scaitechs-video-factory/film-voice/film_voice/out/company_v20/mei
for l in EN IT ES FR; do [ -f snd/FILM_v20_S05_Mei_${l}_voice_v1.mp3 ] || curl -sfL -o snd/FILM_v20_S05_Mei_${l}_voice_v1.mp3 $R/FILM_v20_S05_Mei_${l}_voice_v1.mp3; f="ad/FILM v20 S04 Ada $l voice v1.mp4"; ffmpeg -v error -y -i "$f" -vn -ac 1 -ar 48000 -b:a 192k snd/FILM_v20_S04_Ada_${l}_voice_v1.mp3; done
cat > lst.py <<'E'
import subprocess,json,sys
from PIL import Image,ImageDraw,ImageFont
import glob
F=(glob.glob("/usr/share/fonts/**/DejaVuSans-Bold.ttf",recursive=True)+glob.glob("/usr/share/fonts/**/*Bold*.ttf",recursive=True))[0]
P=[("04","Ada"),("05","Mei"),("06","Pedro"),("07","Claire"),("08","Lucia"),("09","Marco")]
N={"EN":"English","IT":"Italiano","ES":"Español","FR":"Français"}
def run(a): return subprocess.run(a,capture_output=True,text=True)
for l in N:
    cl=[]
    for s,p in P:
        src=f"snd/FILM_v20_S{s}_{p}_{l}_voice_v1.mp3"
        r=run(["ffmpeg","-hide_banner","-nostats","-i",src,"-af","loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json","-f","null","-"]).stderr
        j=json.loads(r[r.rindex("{"):r.rindex("}")+1]);print(l,p,"loudness",j["input_i"],"peak",j["input_tp"],flush=True)
        out=f"lst/S{s}_{p}_{l}_level.wav"
        run(["ffmpeg","-v","error","-y","-i",src,"-af",f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,apad=pad_dur=0.8","-ar","48000","-ac","1",out])
        im=Image.new("RGB",(1280,720),"#0b1f33");d=ImageDraw.Draw(im)
        d.text((90,230),"Lucía" if p=="Lucia" else p,font=ImageFont.truetype(F,130),fill="white")
        d.text((96,400),f"{N[l]}   |   scene {int(s)}",font=ImageFont.truetype(F,44),fill="#8cc4f5");im.save("lst/c.png")
        c=f"lst/{l}_{s}.mp4";run(["ffmpeg","-v","error","-y","-loop","1","-framerate","25","-i","lst/c.png","-i",out,"-c:v","libx264","-preset","ultrafast","-tune","stillimage","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest",c]);cl.append(c)
    open("lst/l.txt","w").write("".join(f"file '{c[4:]}'\n" for c in cl))
    o=f"lst/FILM_v20_ALL_SIX_{l}_LISTEN_v1.mp4";print(run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","lst/l.txt","-c","copy","-metadata","artist=Flavio Negri",o]).stderr)
    print(o,run(["ffprobe","-v","error","-show_entries","format=duration,size","-of","csv=p=0",o]).stdout.strip(),flush=True)
E
/usr/bin/python3.14 lst.py 2>&1 || python3 lst.py
