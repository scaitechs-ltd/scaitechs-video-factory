"""Record ssml/<KEY>.ssml with Azure AI Speech -> audio/<KEY>.mp3. Only changed files are sent.
Stops before the monthly limit kept on main (status/azure_budget.json, status/tts_usage.json)."""
import glob, hashlib, json, os, sys, time, urllib.error, urllib.request, datetime
key, region = os.environ["AZURE_SPEECH_KEY"], os.environ["AZURE_SPEECH_REGION"]
J = lambda p, d: json.load(open(p)) if os.path.exists(p) else d
bud, use = J("main/status/azure_budget.json", {}), J("main/status/tts_usage.json", {})
today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"); until = bud["credit"]["until"]
per, cap = (f"after-credit-{until}", bud["after"]["total"]) if today > until else (today[:7], bud["credit"]["ceiling"])
used = int(use.get(per, {}).get("azure_chars", 0)); done = J("audio/hashes.json", {}); led = J("audio/usage.json", {"characters_sent": 0})
for f in sorted(glob.glob("ssml/*.ssml")):
    k = os.path.basename(f)[:-5]; doc = open(f, encoding="utf-8").read(); h = hashlib.sha256(doc.encode()).hexdigest()
    if done.get(k) == h and os.path.exists(f"audio/{k}.mp3"): print("unchanged", k); continue
    if len(doc) > 6000 or used + led["characters_sent"] + len(doc) > cap: sys.exit(f"{k}: limit reached, nothing sent")
    rq = urllib.request.Request(f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1", data=doc.encode(), method="POST", headers={
        "Ocp-Apim-Subscription-Key": key, "Content-Type": "application/ssml+xml",
        "X-Microsoft-OutputFormat": "audio-48khz-192kbitrate-mono-mp3", "User-Agent": "scaitechs-video-factory"})
    for a in range(4):
        try: data = urllib.request.urlopen(rq, timeout=300).read(); break
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and a < 3: time.sleep(15 * (a + 1)); continue
            sys.exit(f"{k}: HTTP {e.code} {e.read().decode(errors='replace')[:200]}")
    if len(data) < 5000: sys.exit(f"{k}: only {len(data)} bytes")
    open(f"audio/{k}.mp3", "wb").write(data); done[k] = h; led["characters_sent"] += len(doc)
    json.dump(done, open("audio/hashes.json", "w"), indent=1); json.dump(led, open("audio/usage.json", "w"), indent=1); print("recorded", k, len(doc), "characters")
