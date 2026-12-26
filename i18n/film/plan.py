"""Every film not made yet, in the order of the languages. Author: Flavio Negri."""
import json,os
Q=json.load(open('i18n/films_queue.json')); K=Q.get('keys') or json.load(open('i18n/narrate_queue.json'))['keys']; J=[]
for l in Q['langs']:
    for k in K:
        if Q.get('keys') and k not in Q['keys']: continue
        f=f'res/films/{l}/{k}_{l}.result.json'; v=f'res/voice/{l}/{k}_{l}.json'
        if os.path.exists(f):
            s=json.load(open(f)).get('voice_sig'); 
            if not Q.get('again') and (s is None or not os.path.exists(v) or json.load(open(v)).get('sig')==s): continue
        J.append(dict(key=k,lang=l))
print('m='+json.dumps(J[:250]))
