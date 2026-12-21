# Video engine v3 (Visual Standard v3)

Built 21–22 Dec 2026. Replaces the "boxes and cards" preview look for v3 scene-cue episodes. Local, free, no paid APIs.

```
scene cues (.md) ──tools/cues_v3_plan.py──> plan.json ──renderer/v3/director.py──> shots.json ──tools/gate_v3.py──> PASS/FAIL
   + narration parts (committed audio)                      └──renderer/v3/engine.py──> mp4 (1080p H.264 + narration, ducked bed, SFX)
```

## Run (MAS92 Ep00 example)

```
pip install pycairo
python3 renderer/retime.py --script episodes/mas92_ep00/script.md --parts "episodes/mas92_ep00/audio/MAS92_Ep00_Narration_v3.1_part{n}.mp3" \
    --base episodes/mas92_ep00/timings_est.json --out work/ep00_timings.json --audio-out work/tmp.wav
python3 tools/cues_v3_plan.py episodes/mas92_ep00 --cues episodes/mas92_ep00/source/MAS92_Ep00_SceneCues_v3.1.md \
    --timings work/ep00_timings.json --parts "episodes/mas92_ep00/audio/MAS92_Ep00_Narration_v3.1_part{n}.mp3" \
    --cut 2:0:3.70 --drop "I'm {PRESENTER_NAME}, an AI-generated presenter." --presenter Mark \
    --series "Moving to Maximo Application Suite 9.2" --next "Moving IBM Maximo 7.6.1.2 from ORACLE to DB2" \
    --out work/ep00_plan.json --audio-out work/ep00_narration.wav
python3 -m renderer.v3.engine --plan work/ep00_plan.json --out out/ep00.mp4 --jobs 2 --shots episodes/mas92_ep00/v3/shots.json
python3 tools/gate_v3.py episodes/mas92_ep00/v3/shots.json
```
`--stills 5,30,60 --height 720` writes PNG frames instead of a video. `--to 60` renders the first minute.
`--cut/--drop` remove a recorded line (here the old self-introduction) from audio and plan together, so sync holds.

## What it draws (scenes.py)

| cue kind | class / layout templates |
|---|---|
| hook_burst | `Hook` – drawn B-roll push-in, words punch in (style per episode), chapter tiles |
| title_slide | `Title` – countdown ring, or `title_roadmap` ("What you'll get") when the episode has no intro timeline |
| timeline (intro) / timeline | `Roadmap` / `Timeline` – line draws, milestones pop |
| photo, broll | `Photo` – Ken Burns on a drawn plate; `photo_full`, `photo_split`, `photo_frame`, `photo_band`; route bar; lower third |
| kinetic | `Kinetic` – word-synced punch; `kt_center`, `kt_stack`, `kt_plate`, `kt_block` |
| migration_path | `Migration` – `morph` (ORACLE→DB2→Maximo Application Suite on OpenShift, isometric) or `lanes` |
| architecture | `Arch` (`arch_iso` operator loop + snapping DB2 blocks, `arch_map` one-to-one) or `ArchMorph` (old blocks morph to new) |
| code / code_diff | `Code` – `code_editor` typewriter with highlighted ORACLE-only tokens, or `code_swap` old job → new command |
| chart / metric | `Chart` (`chart_duo` paired bars, `chart_stack` stacked bars + ceiling), `Metric` (`metric_dots`), `Counters` (`metric_cards`) |
| matrix / risk_heatmap | `Matrix` (ticks/crosses build) / `Heatmap` (5×5, dropping risks) |
| pitfall | `Pitfall` – card shakes, flips to the fix |
| comparison | `Compare` – split screen + merge |
| checklist | `Checklist` – items tick on the spoken word, progress ring |
| challenger | `Challenger` – viewer-question card, words appear with the voice (no names, no faces) |
| presenter, pip | `Presenter` name-card placeholder (voice-reactive, "AI-generated" label, no face); in the last chapter → `Recap` (key takeaways) and `recap_site` |
| end_card | `EndCard` – thanks, AI notice, author block, disclaimer, next-episode teaser |

Furniture (kit.py): episode motif background, logo bug, chapter progress bar (3 styles), karaoke captions, lower thirds,
PiP name card, chapter wipes ≤ 0.8 s (4 designs), camera punch-ins wherever a shot would hold > 4.5 s.

## Every video different (identity.py)
Episode n of a series takes combination n of: motif × title sequence × chapter-card design × diagram style × progress style ×
accent tint × photo/kinetic layout rotation. The gate fails an episode whose (title sequence, chapter card, motif) equals
another episode's of the same series, or whose layout order is ≥ 0.85 similar.

## Real assets later
See `assets/manifest.csv`: music bed, SFX and B-roll stills/clips have slots; a file placed there replaces the procedural one.
B-roll: Pexels/Pixabay/Unsplash only, no logos, no recognisable people. Presenter: placeholder until a decision on faces.
