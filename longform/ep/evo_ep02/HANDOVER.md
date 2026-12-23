# Handover: corrected sentences and screens, evo_ep02

Text side finished on 23 December 2026. Nothing is recorded, rendered or published. The film stays on hold until the corrected film has passed every check.

- New sentences to record: 3 (1077 characters with markup), same presenter voice, already listed in `longform/patches.json`.
- Earlier corrections kept: 0.
- `words.json` and `meta.json` are NOT changed yet: they still describe the present recording. `sb.json` already quotes the new words, so `build.py check` gives errors until `fix.py apply` has run.

## Sentences, in film order

**2:20** (LOW)
- Old: In the builds we've worked with, a building has to be associated with a contract before anyone can log work against it.
- New: In some set-ups, a building has to be associated with a contract before anyone can log work against it.
- Why: An AI presenter does not claim experience of its own.

**9:21** (HIGH)
- Old: When a building closes for a while, suspend it and check that its planned maintenance stops issuing.
- New: When a building closes for a while, stop only the maintenance it no longer needs. Water hygiene, fire safety and other legal checks may have to continue, so the duty holder approves the list.
- Why: Stopping all planned maintenance in a closed building can stop water hygiene, fire and statutory checks.

**9:50** (LOW)
- Old: At the next re-tender you re-point the associations, and the tree, and its history, stay exactly where they were.
- New: At the next re-tender you re-point the associations, and the tree stays exactly where it was. Before you do, test that old jobs keep the old contract.
- Why: Whether old jobs keep the old contract must be tested, not assumed.

Times are those of the original recording and can differ by a few seconds.

## Screens (scene numbers of the new sb.json)

- Scene 24 (flow): cues moved to the new words, texts unchanged (Contract first, then jobs / Building / Contract / associated / Log work).
- Scene 88 (flow): old: Closed for a while / Building closes / Suspend it / Maintenance stops / check it; new: Closed for a while / Building closes / Review each task / Water, fire safety / Legal checks continue / duty holder approves.
- Scene 91 (flow): old: Re-point, do not rebuild / Old contract / New contract / The tree / and its history; new: Re-point, do not rebuild / Old contract / New contract / The tree / stays as it was / test first: old jobs keep the old contract.

Every cue ("from", "at") that used changed words was moved. Scenes now: 115 (before: 115); chapters start at scenes 1, 10, 27, 42, 59, 82, 100, 110.

## Checked without the audio

- Every "sentence" was found exactly once, at the start of a sentence, against the words of the original recording.
- The scene cues and the text rules of build.py were run with estimated times: 0 errors. The changed scenes were drawn and looked at (photos replaced by a plain colour).
- To be checked again with the real recording: pauses at the cuts, scene lengths, and how DB2, ORACLE and U T C sound where they occur.

## Remaining steps

The five films evo_ep02, a2_int_ep03, a2_nt01, ai92_ep01 and evo_ep08 can go through these steps together; `KEY` below is `evo_ep02`.

1. **Record.** Bring the branch `corrections-held-films-23dec` into `long-videos-v5` and push. The change of `longform/patches.json` starts the workflow "Long videos, corrected sentences (nothing published)" (`long_videos_v5_sentences.yml`). If `patches.json` was changed by others in the meantime, make it again first (`fix.py want`, below) and do not record twice.
2. **Fetch the recordings:** `gh run download RUN -n patches -D /tmp/patches`, then `mkdir -p longform/ep/KEY/patch && cp /tmp/patches/KEY/*.mp3 longform/ep/KEY/patch/`. File names must stay as they are.
3. **Get the original narration and its word times.** The scripts (SSML) of these recordings are on branch `content-v4`, NOT on `long-videos-v5`, where some are older. Do not edit the SSML there: a push would start a full narration.
   ```
   git clone --depth 1 --branch content-v4 https://github.com/scaitechs-ltd/scaitechs-video-factory /tmp/v4
   export FAC=/tmp/v4
   cd longform
   touch /tmp/art22.tsv
   rm -f ep/KEY/words0.json
   python3 build.py prep KEY
   ```
   **Do not leave out `prep`.** The stored `words.json` can already contain an earlier correction; `fix.py apply` would then take the edited times as the original and lose or misplace that correction. `prep` needs `gh` signed in (it fetches the narration by its number in `audio_artifacts.json`).
4. **Apply the corrections:** `python3 fix.py apply KEY` (same `FAC`). It must print 3 OUT/IN pairs and no "skipped" and no "no pause to cut on". To list what is still to record: `python3 fix.py want KEY` (it rewrites patches.json with the keys given).
5. **Chapter times in meta.json:**
   ```
   python3 - KEY <<'E'
   import sys,json,build
   k=sys.argv[1]; ch=build.resolve(k)[4]; p=build.EP+'/'+k+'/meta.json'; m=json.load(open(p))
   m['chapters']=[dict(at=round(c['start']+.7,1),title=c['title']) for c in ch]
   json.dump(m,open(p,'w'),indent=1,ensure_ascii=False)
   E
   ```
6. **Check:** `python3 build.py check KEY` (needs the licensed media in `longform/lib`). Correct every ERROR; look at the sheets of the scenes listed above.
7. **Picture.** Commit only `fixes.json`, `sb.json`, `words.json`, `meta.json` and `patch/*.mp3` (never the narration, the music or the photos). Put the keys in `longform/queue.json` ("keys", keep "media_run", raise "n") and push to `long-videos-v5`: workflow "Long videos, picture render (nothing published)" (`long_videos_v5.yml`), artifact `picture-KEY`.
8. **Sound,** where the narration, music and effects are in `longform/audio` (`music.mp3`, effects, `sync_points.json`):
   ```
   python3 -c "import build;from mix import mix;d,w,sb,S,ch,e=build.resolve('KEY');mix(d,w,S,S[-1]['end']+.7)"
   ffmpeg -y -i ep/KEY/mix.wav -c:a aac -b:a 160k KEY.m4a
   ```
   Push `KEY.m4a` to a new branch `long-videos-v5-sound-HHMM`, as for the other films, and note its commit.
9. **Finish and review.** In `longform/finish_queue.json` set `{"items":[{"key":"KEY","run":"PICTURE_RUN","sound":"SOUND_COMMIT"}]}` and push to `long-videos-v5`: workflow "Long videos, finish and review (nothing published)" (`long_videos_v5_finish.yml`): film, captions, thumbnail, automatic checks, listening check and Gemini review, artifact `film-KEY`. For another Gemini review only: `longform/gemini_queue.json` (`long_videos_v5_gemini.yml`).
10. **Only when every check is green:** publish in the usual way, then take the hold away. The Italian, Spanish and French subtitles or films, the shorts and the article need the same corrections where they repeat a sentence; they are not part of this handover.
