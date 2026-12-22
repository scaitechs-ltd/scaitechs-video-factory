import os,json,re,sys
from html import escape
from concurrent.futures import ThreadPoolExecutor
import azure.cognitiveservices.speech as S
os.makedirs("out",exist_ok=True)
D="academy/voice_full_it_v2/"
MEI=["zh-CN-XiaoxiaoMultilingualNeural","zh-CN-XiaochenMultilingualNeural","zh-CN-XiaoyuMultilingualNeural"]
ADA=["it-IT-Isabella:DragonHDLatestNeural","it-IT-IsabellaMultilingualNeural","it-IT-FiammaNeural","it-IT-PalmiraNeural","en-NG-EzinneNeural"]
def go(a):
    who,v,f=a
    ps=[p.strip() for p in open(D+f,encoding="utf-8").read().split("\n\n") if p.strip()]
    body='<break time="900ms"/>'.join(escape(p) for p in ps)
    x=f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="it-IT"><voice name="{v}"><lang xml:lang="it-IT">{body}</lang></voice></speak>'
    if v.startswith("it-IT"): x=x.replace('<lang xml:lang="it-IT">','').replace('</lang>','')
    n=f"v3_{who}_{re.sub(r'[^A-Za-z]','_',v)}_{f[:-4]}"
    c=S.SpeechConfig(subscription=os.environ["AZURE_SPEECH_KEY"],region=os.environ["AZURE_SPEECH_REGION"])
    c.set_speech_synthesis_output_format(S.SpeechSynthesisOutputFormat.Riff48Khz16BitMonoPcm)
    s=S.SpeechSynthesizer(c,S.audio.AudioOutputConfig(filename=f"out/{n}.wav"));w=[]
    s.synthesis_word_boundary.connect(lambda e:w.append([round(e.audio_offset/1e7,3),round(e.audio_offset/1e7+e.duration.total_seconds(),3),e.text,e.boundary_type.name]))
    r=s.speak_ssml_async(x).get()
    if r.reason!=S.ResultReason.SynthesizingAudioCompleted: return f"ERR {n} {r.cancellation_details.error_details[:200]}"
    json.dump(w,open(f"out/{n}.json","w"),ensure_ascii=False);return f"OK {n} {r.audio_duration.total_seconds():.1f}s words {len(w)}"
J=[("MEI",v,f"mei_it_part{p}.txt") for v in MEI for p in (1,2,3,4)]+[("ADA",v,"ada_it.txt") for v in ADA]
with ThreadPoolExecutor(4) as e:
    for r in e.map(go,J): print(r,flush=True)
