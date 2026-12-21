# Ada blind voice test (kit J27 v1.0)

Six Gemini prebuilt voices under blind codes VA to VF, six lines each (three English, Italian, Spanish, French): 36 samples,
Gemini TTS free tier only (no billing, no batch). Not narration: test samples only.

Start (one action, on branch remake/ada-v3, never main):
- GitHub > Actions > "Free narrator trials" > Run workflow > branch `remake/ada-v3` > engine `gemini-ada-blind`, or
- add or change the file `samples/voice_trials/ada_blind_v1/RUN.txt` on branch `remake/ada-v3` and push.

Result: `samples/voices/ada_blind_v1/J27_<code>_<line>_v1.wav` and `.mp3` (loudness-matched), committed to the same branch
and kept as a 14-day run artifact. A run stopped by the daily free quota keeps what it recorded; run it again after the reset.

Scoring: Drive kit `J27_scoring_sheet_v1.0.csv` (Flavio, Gemini listen, Claude transcript check, native es-ES and fr-FR
listeners). Spanish and French are judged by native listeners. Open the key only after scoring.

After the choice: set `tools/voices.json` presenters.ADA.gemini_voice to the chosen voice name and push remake/ada-v3;
`.github/workflows/ada_section.yml` then narrates and renders Ada's section.
