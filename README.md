# SCAITECHS video factory

> **About this repository.** This is the SCAITECHS video production pipeline.
> All content (scripts, narration, videos, captions, artwork and code) is © SCAITECHS LTD. All rights reserved.
> No licence is granted to copy, modify, reuse or redistribute any part of it; the repository is public only so that it can be viewed.
> General information only, not professional advice.

Repository that turns an episode's script and SSML narration into a finished explainer video,
fully in the cloud (GitHub Actions) and on free tiers: Azure AI Speech F0 for the voice, GitHub Actions minutes for rendering.
No laptop is needed. Nothing is published automatically: the result is a downloadable artifact for review.

## How it works
1. Push or edit `episodes/<episode>/ssml/*.ssml` (or run **Record narration (Azure TTS)** by hand).
   The workflow records one MP3 per SSML part with the British voice en-GB-RyanNeural and commits them to `episodes/<episode>/audio/`.
2. When recording succeeds, **Render video** starts on its own. It measures the MP3s, re-times every scene and caption
   from the real audio, renders 1920x1080 H.264, muxes the narration and uploads `<name>.mp4` + `<name>.srt` as an artifact
   (Actions tab, the run, "Artifacts"). Captions are also committed next to the episode.
3. Review, then publish by hand (YouTube, website, LinkedIn). Old versions are made unlisted, never deleted.

A silent draft (estimated timings, no audio) can be rendered any time: run **Render video** with "silent" ticked.

## Narration engines (tools/tts.py v2, 12 Dec 2026)
- `azure` (default): Azure AI Speech, en-GB-RyanNeural, free F0 tier (0.5 million characters a month).
- `kokoro`: Kokoro-82M, an Apache 2.0 open-weight model run on the GitHub runner. No account, no key, no monthly limit.
- House presenters (tools/voices.json): M2 (male) and F2 (female) blended Kokoro voices, chosen 12 Dec 2026; each series gets one, new series alternate M2/F2. M1 and F1 stay defined but out of rotation. `"presenter": "auto"` assigns it.
- Rule (12 Dec 2026): episodes with a presenter use Azure first (Ryan for male, Sonia for female) while the month's allowance covers the whole episode, otherwise the presenter's Kokoro blend.
- `auto`: Azure while `status/tts_usage.json` shows the month under the cap (`AZURE_TTS_CAP`, default 470,000), otherwise Kokoro.
- Set `"engine"`, `"kokoro_voice"` (default `bm_george`) and optionally `"fallback": true` in `episode.json`.
  One engine per episode run, so voices are never mixed inside a video.
- `audio/.tts_hashes.json` records what each MP3 was made from; unchanged parts are never re-recorded.
- Voice comparison: edit `samples/request.json`; the **Voice samples** workflow commits MP3s to `samples/voices/`.

## Second reviewer for new content (v1.0, 12 Dec 2026)
- **Second review (Gemma + lint)** runs after every Gemini review, only for episodes first committed after 12 Dec 2026 18:00 UTC.
- `tools/content_lint.js`: deterministic checks (British spelling, product names in full, AI traces, claims, disclaimer,
  Title Case, SEO and metadata). No AI, no key. The same file runs in Node and in Google Apps Script.
- `tools/second_review.py`: Gemma, an open-weights model family, on the Gemini API with the existing `GEMINI_API_KEY`
  (fallback `gemini-flash-lite-latest`). Results: `reviews/second_<name>.json/.md`, and the `second_review` field in `status/pipeline.json`.
- Gate: a HIGH finding from either check holds a new episode back from publishing; the Gemini gate is unchanged.
- `status/dashboard_v1.csv`: open items first, read by the private master dashboard sheet.

## One-time set-up
- Azure portal: create an **Azure AI Speech** resource on the **Free F0** pricing tier, in a region such as UK South or West Europe.
  Copy **Key 1** and the **region** (for example `uksouth`).
- GitHub: Settings, Secrets and variables, Actions, New repository secret:
  `AZURE_SPEECH_KEY` = Key 1, `AZURE_SPEECH_REGION` = the region. Keys live only in GitHub secrets, never in files.
- Free tier limits: 0.5 million characters of neural voice per month (one 13-minute episode is about 13,000 characters);
  GitHub Actions on a private repository includes 2,000 free minutes a month (one 13-minute render is about 20 to 30 minutes).

## Layout
```
renderer/                 the engine (pure Python: Pillow + numpy, plus ffmpeg)
  render.py               scenes, camera, spotlight, captions; --from/--to chunks, --srt, --total
  render_episode.py       end to end: retime from audio (if present), parallel chunks, join, mux, SRT
  retime.py               measures narration parts, shares each part's length between its sections by word count
tools/tts.py              Azure AI Speech REST client (key from the environment only)
episodes/<episode>/
  episode.json            name, title, file names, narration part pattern, max length
  script.md               table: section, part, narration (caption text), on-screen notes
  ssml/                   narration SSML, one file per part (en-GB, pronunciation fixed by SSML)
  audio/                  recorded MP3s (written by the TTS workflow)
  make_spec.py            generates spec.json (scenes, elements, timed steps anchored to narration phrases)
  spec.json, timings_est.json
assets/brand/             SCAITECHS logos
assets/music/             optional background music (empty by default; only add tracks you hold a licence for)
.github/workflows/        tts.yml, render.yml
```

## Episodes
- `video01_v3`: MIF, REST API or MxLoader in Maximo Application Suite 9: synchronous vs asynchronous, the full guide (v3.2 narration, about 13:40).
- `episode00`: Maximo Application Suite 9 Integration: the series in under 4 minutes (draft scenes).

## Rules built in (SCAITECHS Video Production Standard v1)
British spelling, product names in full, captions one line (max 60 characters, product names never split),
inactive elements at 48% opacity, camera pans with soft edge fades so nothing is sliced at the frame edge,
synthetic mock-ups only (no real screenshots, no third-party logos, no client names or data),
last ~20 s of each episode kept clear for YouTube end-screen elements, hard length limit per episode (episode.json `max_seconds`).

## Run locally (optional)
    sudo apt-get install ffmpeg fonts-inter && pip install -r requirements.txt
    python3 episodes/video01_v3/make_spec.py
    python3 renderer/render_episode.py episodes/video01_v3 --silent --jobs 2      # silent draft
    AZURE_SPEECH_KEY=... AZURE_SPEECH_REGION=uksouth python3 tools/tts.py episodes/video01_v3 --force
    python3 renderer/render_episode.py episodes/video01_v3                        # with narration
