"""Scene 1 read by the newest Azure British male voices (HD and MAI). Samples only."""
import json, os, re, sys, urllib.request, urllib.error
from xml.sax.saxutils import escape
K, R = os.environ["AZURE_SPEECH_KEY"].strip(), os.environ["AZURE_SPEECH_REGION"].strip(); O = "film_voice/out/azure_new_v11"; os.makedirs(O, exist_ok=True)
V = json.load(urllib.request.urlopen(urllib.request.Request(f"https://{R}.tts.speech.microsoft.com/cognitiveservices/voices/list", headers={"Ocp-Apim-Subscription-Key": K}), timeout=60))
new = [v for v in V if re.search(r"MAI-|DragonHD", v["ShortName"])]; json.dump([[v["ShortName"], v["Gender"], v["Locale"], v.get("Status")] for v in new], open(f"{O}/voices_available.json", "w"), indent=0)
pick = [v["ShortName"] for v in new if v["Gender"] == "Male" and v["Locale"] == "en-GB"]; pick.sort(key=lambda s: "MAI-" not in s); pick = pick[:5]
text = "SCAITECHS is a UK IT consultancy. We advise, and we do the work. We move, modernise and connect whole systems across finance, utilities, transport, property, facilities and the public sector. Our core, built on decades of experience, is system and application migration, not just data. From mainframe, IBM i and AS 400 to modern platforms. Across Oracle, SQL Server and DB2. From your servers to the cloud.".replace("SCAITECHS", "Sky Tecks")
log = {"region": R, "new_voices": len(new), "picked": pick, "chars": 0}
for v in pick:
    x = f"<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='en-GB'><voice name='{v}'>{escape(text)}</voice></speak>"
    try:
        a = urllib.request.urlopen(urllib.request.Request(f"https://{R}.tts.speech.microsoft.com/cognitiveservices/v1", x.encode(), {"Ocp-Apim-Subscription-Key": K, "Content-Type": "application/ssml+xml", "X-Microsoft-OutputFormat": "audio-24khz-160kbitrate-mono-mp3", "User-Agent": "scaitechs"}), timeout=180).read()
        open(f"{O}/{re.sub(r'[^A-Za-z0-9]+', '_', v)}.mp3", "wb").write(a); log["chars"] += len(text); log[v] = len(a)
    except urllib.error.HTTPError as e: log[v] = f"HTTP {e.code} {e.read().decode()[:150]}"
json.dump(log, open(f"{O}/log.json", "w"), indent=1); print(json.dumps(log, indent=1))
