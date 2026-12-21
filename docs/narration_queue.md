# Shared narration queue (21 Dec 2026)

One workflow, `.github/workflows/narration_queue.yml`, owns the Gemini TTS free-tier quota for every section.
It narrates the episodes listed in `.github/triggers/narration_queue.txt` in order. It uses only Gemini, with each episode's own voice, and never Kokoro or Azure.
It then renders preview MP4s and SRTs as workflow artifacts. Nothing is reviewed, uploaded or published.

## Start and resume
- Start: a push to `main` that changes `.github/triggers/narration_queue.txt`.
- Resume: daily at 08:17 UTC, just after the free-tier day resets at midnight Pacific time, plus a catch-up run at 20:23 UTC. A run that finds nothing to do ends in seconds.
- Runs never overlap (concurrency group `narration-queue`).
- When the day's quota is used up, `tools/tts.py --strict` exits with code 75. The run then renders whatever is complete and ends, and the next scheduled run carries on.
- Every recorded part is committed straight away. Only parts whose spoken text, engine or voice changed are recorded again.

## Plan without spending anything
```
python3 tools/narration_queue.py --plan [--per-day 10]
```
This lists the requests in queue order and estimates the free-tier day for each. It makes no request, no render and no write.

## Who may narrate
- `tools/tts.py` records a strict Gemini episode only when `GEMINI_QUOTA_OWNER=narration_queue` is set. The queue sets it.
  Samples (`--out-dir`) and dry runs are exempt.
- `tts.yml` (push of SSML) skips every episode that the queue owns: `python3 tools/narration_queue.py --owns <ep>` (listed, `narration_locked`/`gemini_strict`, or a Gemini presenter). A Gemini presenter can therefore never be recorded with Kokoro.
- `mei_v3.yml` is retired. Mei's 18 items are in the list, and `tools/mei_v3_queue.py` is a stub that exits at once.

## Adding episodes
Append one line per folder to `.github/triggers/narration_queue.txt`: `folder`, `folder/short` or `folder/reel`.
Items whose folder is not on `main` yet, or whose voice is `"TBD"`, are skipped without blocking the rest.
- **Solution Architecture other series** (`remake/mark-int-evom-nt-v3`, the 22 `a2_*` folders): already listed. They start on the first daily run after that branch reaches `main`.
- **Ada** (`remake/ada-v3`, 31 folders): already listed. They start once that branch is on `main` **and** `tools/voices.json` `presenters.ADA.gemini_voice` is changed from `"TBD"` to the chosen voice. That one-line change on `main` is all it takes. Before merging that branch, delete the push trigger of its own `.github/workflows/ada_section.yml`, or drop its narration step, so that only this queue spends quota. Its `tools/tts.py` and `tools/voices.json` changes are already merged here, so on conflict keep this branch's versions.
