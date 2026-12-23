"""Independent Gemini review of the finished reels in review/ (picture and sound). One request for each film; waits and tries again on 429, 500, 503.
review/run.txt: the films to review, one line. Result: review/<KEY>.json"""
import base64, datetime, json, os, re, time, urllib.error, urllib.request
KEY = os.environ["GEMINI_API_KEY"]; MODELS = os.environ.get("MODELS", "gemini-flash-latest,gemini-flash-lite-latest").split(",")
PROMPT = """You are the independent peer reviewer of a finished vertical reel (YouTube Shorts, LinkedIn, Instagram) by SCAITECHS LTD, series "People First in IT", for IT staff in the UK. Be strict and honest. Watch every second and LISTEN to the voice with full attention. It is a small copy (540x960) of the final film, with music and effects. The voice is AI-generated and labelled; this is allowed. The article itself is not part of this review.
First do this: write down word for word only what the VOICE SAYS (do not copy the script or text that is only on screen; list a word under "pronunciation" only if it is spoken, with the true time), and five moments that prove you watched and listened, each with time, what is on screen, and what is said.
Then check:
1. Pronunciation: SCAITECHS must sound like "sky tecks". Numbers, years, "AI", "UK" and, if they are spoken, "Acas", "APA", "ONS". Say how each one sounds and at what time.
2. Voice: natural, warm and calm? Clicks, cut words, wrong stress, robotic or too cheerful parts? Is the music too loud under the voice?
3. Spoken words equal to the CAPTIONS below (subtitles are a separate file, not burned in). Name every difference.
4. Every figure and claim on screen agrees with the SCRIPT and is not stronger than it. Every real statistic shows source and year on screen.
5. Text on screen: British English spelling, cut, covered, overlapping, too small, or on screen for too short a time.
6. First and last screen: SCAITECHS logo and www.scaitechs.com. Small logo and "AI-generated voice" in the other scenes.
7. Phone buttons and captions: no text that matters in the lowest 18 per cent of the picture, or at the far right edge.
8. Tone: kind and calm. No joke about loneliness, no diagnosis, no blame, no fear.
Severity: critical or high = wrong fact, misleading claim, unreadable text, wrong pronunciation of the company name, cut speech, unkind tone. medium = weak but not wrong. low = taste. Do not invent faults: if a point is good, say so in "checks".
Verdict GREEN only if there is no critical or high issue.
Answer with JSON only: {"verdict":"GREEN"|"NOT_GREEN","heard":"...","proof":[{"time":"mm:ss","screen":"...","said":"..."}],"pronunciation":[{"word":"...","time":"mm:ss","sounds_like":"...","ok":true}],"checks":{"voice":"...","captions":"...","facts":"...","screen_text":"...","logo":"...","safe_area":"...","tone":"..."},"scores":{"hook":n,"voice":n,"clarity":n,"tone":n},"issues":[{"time":"mm:ss","type":"...","detail":"...","severity":"low|medium|high|critical"}]}
"""
# films K..: series "Palantir Foundry and AI in IT", same checks with the rules of that series
PK = PROMPT.replace('series "People First in IT"', 'series "Palantir Foundry and AI in IT"').replace('"Acas", "APA", "ONS"', '"Palantir", "Foundry", "Maximo", "lineage", "API"')
PK = re.sub(r"8\. Tone:.*", '8. Tone and independence: calm, no hype, no fear. The words "SCAITECHS is independent and not a partner of Palantir." must be readable on the last screen. No Palantir logo, product screen or diagram. What the vendor says is named as the vendor\'s claim; invented examples are labelled; no price, no forecast; nothing suggests that the author worked with the product.', PK)
# films J..: series "AI in IT, Made Simple", for beginners
PJ = PROMPT.replace('series "People First in IT", for IT staff', 'series "AI in IT, Made Simple", for beginners in IT').replace('"Acas", "APA", "ONS"', '"SQL", "300 pounds", "500", "1956"')
PJ = re.sub(r"8\. Tone:.*", '8. Tone and level: calm and friendly, no hype, no fear. A beginner in IT understands every sentence at the first hearing; invented examples are labelled; a real case shows its source.', PJ)
def ask(k):
    v = base64.b64encode(open(f"review/{k}.mp4", "rb").read()).decode()
    t = ({"K": PK, "J": PJ}.get(k[0], PROMPT)) + "\n\nSCRIPT:\n" + open(f"review/{k}.txt", encoding="utf-8").read() + "\n\nCAPTIONS:\n" + open(f"review/{k}.srt", encoding="utf-8").read()
    body = json.dumps({"contents": [{"role": "user", "parts": [{"inline_data": {"mime_type": "video/mp4", "data": v}}, {"text": t}]}],
                       "generationConfig": {"responseMimeType": "application/json", "temperature": .2}}).encode()
    why = []
    for m in MODELS:
        for a in range(5):
            rq = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", data=body, headers={"x-goog-api-key": KEY, "Content-Type": "application/json"})
            try:
                d = json.load(urllib.request.urlopen(rq, timeout=600)); x = "".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"])
                return d.get("modelVersion", m), json.loads(re.sub(r"^```(?:json)?|```$", "", x.strip()).strip()), why
            except urllib.error.HTTPError as e:
                b = e.read().decode(errors="replace"); why.append(f"{m}: HTTP {e.code}")
                if e.code == 429 and "PerDay" in b: break
                if e.code not in (429, 500, 502, 503): break
                time.sleep(30 * (a + 1))
            except (KeyError, IndexError, ValueError): why.append(f"{m}: no usable answer"); time.sleep(20)
            except OSError as e: why.append(f"{m}: {type(e).__name__}"); time.sleep(30)
    return None, None, why
for k in open("review/run.txt").readline().split():
    m, r, why = ask(k); o = {"film": k, "model": m, "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "tries": why}
    o |= r if r else {"verdict": "NOT_REVIEWED"}
    if any(str(i.get("severity")).lower() in ("high", "critical") for i in o.get("issues", [])): o["verdict"] = "NOT_GREEN"
    json.dump(o, open(f"review/{k}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(k, m, o["verdict"], len(o.get("issues", [])), why, flush=True); time.sleep(8)
