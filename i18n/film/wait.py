"""Waits until the voice of this film is recorded with the current text (at most 100 minutes). python3 wait.py KEY LANG   Author: Flavio Negri."""
import sys,json,time,subprocess,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); import saysig
k,l=sys.argv[1:3]
for n in range(100):
    f=f'res/texts_{l}/{k}.json'; v=f'res/voice/{l}/{k}_{l}.json'
    if os.path.exists(v) and json.load(open(v)).get('sig')==saysig.sig(json.load(open(f)),l): print('voice ready'); sys.exit(0)
    if n==0: print('waiting for the voice',flush=True)
    time.sleep(60); subprocess.run('cd res && git fetch -q --depth 1 origin i18n-results && git reset -q --hard FETCH_HEAD',shell=True)
sys.exit('no voice after 100 minutes')
