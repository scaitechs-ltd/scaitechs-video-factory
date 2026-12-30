"""Allowance lock (Flavio, 30 Dec 2026: "wasting allowance every day... this now must change").
python3 film_voice/allowance.py MODEL TEXTS.json ID:SCENE ...   Runs once before any recording. Books the recordings in allowance.json; refuses the whole run if it does not fit,
or if a scene with exactly this text is already recorded with this model. FORCE="reason" only for a scene that is proved bad. Author: Flavio Negri, SCAITECHS LTD."""
import datetime as D, hashlib, json, os, sys
LIMIT = {"gemini-3.1-flash-tts-preview": 100, "gemini-2.5-flash-preview-tts": 100}; RESERVE = 10  # kept free for repairs
F = "film_voice/allowance.json"; L = json.load(open(F)) if os.path.exists(F) else []
m, src, ids = sys.argv[1], sys.argv[2], sys.argv[3:]; T = json.load(open(src)); now = D.datetime.now(D.timezone.utc)
used = sum(1 for x in L if x["model"] == m and now - D.datetime.fromisoformat(x["at"]) < D.timedelta(hours=24))  # last 24 hours, the careful count
new = []
for i in ids:
    k, n = i.split(":"); h = hashlib.sha256((m + T[int(n)]).encode()).hexdigest()[:16]
    if any(x["text"] == h for x in L) and not os.environ.get("FORCE"): sys.exit(f"::error::ALLOWANCE LOCK: {k} is already recorded with this text. Nothing spent")
    new.append({"at": now.isoformat(timespec="seconds"), "model": m, "id": k, "text": h, "why": os.environ.get("FORCE") or "first take"})
if used + len(new) > LIMIT.get(m, 10) - (0 if os.environ.get("FORCE") else RESERVE): sys.exit(f"::error::ALLOWANCE LOCK: {used} booked in 24 hours, {len(new)} asked, limit {LIMIT.get(m, 10)}. Nothing spent")
json.dump(L + new, open(F, "w"), indent=0); print(f"{m}: {used} booked before, {len(new)} now, {LIMIT.get(m, 10) - used - len(new)} left")
