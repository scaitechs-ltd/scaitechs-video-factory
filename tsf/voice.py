"""voice.py ITEM DIR: records every line that DIR does not hold yet. Azure only, never more than the budget of the plan. Prints SENT n."""
import os, sys, time, urllib.request, urllib.error
import common as C
def post(x, k, r):
    q = urllib.request.Request(f'https://{r}.tts.speech.microsoft.com/cognitiveservices/v1', data=x.encode(), method='POST', headers={'Ocp-Apim-Subscription-Key': k, 'Content-Type': 'application/ssml+xml', 'X-Microsoft-OutputFormat': 'audio-48khz-192kbitrate-mono-mp3', 'User-Agent': 'scaitechs'})
    for a in range(6):
        try:
            d = urllib.request.urlopen(q, timeout=120).read()
            if len(d) > 2000: return d
            raise SystemExit('empty answer')
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and a < 5: time.sleep(8 * (a + 1)); continue
            raise SystemExit(f'HTTP {e.code} {e.read()[:200]}')
def main(item, d, budget):
    os.makedirs(d, exist_ok=True); sent = 0; K, R = os.environ.get('AZURE_SPEECH_KEY'), os.environ.get('AZURE_SPEECH_REGION')
    for l in C.load(item)['lines']:
        f = f'{d}/{C.key(l)}.mp3'
        if os.path.exists(f): continue
        if sent + C.chars(l) > budget: raise SystemExit(f'over the planned characters: {sent}')
        x = post(C.ssml(l), K, R); sent += C.chars(l); open(f'{d}/sent.txt', 'w').write(str(sent)); open(f, 'wb').write(x)
    print('SENT', sent)
if __name__ == '__main__': main(sys.argv[1], sys.argv[2], int(sys.argv[3]))
