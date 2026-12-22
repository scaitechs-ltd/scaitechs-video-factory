import json,os,base64,subprocess,urllib.request,urllib.error,time
K=os.environ['GEMINI_API_KEY']; os.makedirs('/tmp/res',exist_ok=True)
t={'it':"Un ordine di lavoro nasce in Maximo, e finisce in Power BI. Ma in mezzo? In mezzo c'è DB2, c'è ORACLE, e qualche report in BIRT che nessuno apre più! Sono Mei. Pronti? Partiamo.",'es':"Una orden de trabajo nace en Maximo y termina en Power BI. ¿Y en medio? En medio está DB2, está ORACLE, ¡y algún informe en BIRT que ya nadie abre! Soy Mei. ¿Preparados? Empezamos.",'fr':"Un bon de travail naît dans Maximo et finit dans Power BI. Et entre les deux ? Il y a DB2, il y a ORACLE, et quelques rapports BIRT que plus personne n'ouvre ! Je suis Mei. Prêts ? C'est parti."}
for m in ['gemini-3.8-flash-tts','gemini-3.8-flash-lite-tts','gemini-3.1-flash-tts-preview','gemini-2.5-flash-preview-tts']:
    for l in t:
        b={'contents':[{'parts':[{'text':f"Warm, bright, expressive professional presenter, native speaker, about 135 words a minute, playful on the contrast. English product names exactly as a British speaker says them (Maximo MAX-ih-moh, DB2 dee-bee-two, BIRT burt, Power BI power bee-eye). Read aloud only this:\n\n{t[l]}"}]}],'generationConfig':{'responseModalities':['AUDIO'],'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':'Aoede'}}}}}
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',data=json.dumps(b).encode(),headers={'Content-Type':'application/json','x-goog-api-key':K}),timeout=200)); open('x.pcm','wb').write(base64.b64decode(d['candidates'][0]['content']['parts'][0]['inlineData']['data'])); f=f'/tmp/res/{m}_{l}.mp3'; subprocess.run(['ffmpeg','-y','-v','error','-f','s16le','-ar','24000','-ac','1','-i','x.pcm','-b:a','96k',f],check=True); print('OK',m,l,os.path.getsize(f))
        except urllib.error.HTTPError as e:
            x=e.read().decode(); import re; print('NO',m,l,e.code,re.findall(r'limit: \d+[^"\\]{0,60}|"quotaId": "[^"]+"|"quotaValue": "[^"]+"',x)[:4] or x[:200])
            if e.code in(429,404): break
        except Exception as e: print('NO',m,l,repr(e)[:150])
        time.sleep(8)
