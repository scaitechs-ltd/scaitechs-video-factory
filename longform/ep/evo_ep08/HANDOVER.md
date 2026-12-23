# Handover: corrected sentences and screens, evo_ep08

Text side finished on 23 December 2026. Nothing is recorded, rendered or published. The film stays on hold until the corrected film has passed every check.

- New sentences to record: 7 (2352 characters with markup), same presenter voice, already listed in `longform/patches.json`.
- Earlier corrections kept: 1 (its recording is already in `patch/`; it is not recorded again).
- `words.json` and `meta.json` are NOT changed yet: they still describe the present recording. `sb.json` already quotes the new words, so `build.py check` gives errors until `fix.py apply` has run.

## Sentences, in film order

**0:12** (LOW)
- Old: Across all twelve open jobs, it has no answer.
- New: Across all twelve open jobs, the answer may be harder to see.
- Why: No proof that the product app cannot show it.

**6:02** (LOW)
- Old: A one-row table written at every refresh, so each page can say how old its data is.
- New: A one-row table with the time of the last good load, so each page can say how old its data is.
- Why: After a failed load, a refresh time would look fresh on old data.

**7:02** (LOW)
- Old: Count only jobs whose target time has already passed.
- New: Count only jobs whose target time had passed at the last refresh.
- Why: The report cannot know about visits after the last refresh.

**8:23** (MEDIUM)
- Old: Our synthetic year showed it: the management report said ninety point three per cent, the first version of the dashboard ninety point two. The gap was forty-two jobs with targets in the last hour of summer evenings.
- New: Our synthetic year showed it: of ten thousand targets, the management report said nine thousand were met, ninety per cent. The first version of the dashboard said eight thousand nine hundred and fifty, eighty-nine point five per cent. The gap was fifty jobs with targets in the last hour of summer evenings.
- Why: Round invented figures: 9,000 and 8,950 of 10,000, 90% and 89.5%, a gap of 50 jobs.

**8:49** (LOW)
- Old: Compare UK times with a UK clock, never the service's own, and test both clock-change weekends.
- New: Compare dates with the UK date, keep U T C for comparing times, and test both clock-change weekends.
- Why: A UK clock is right for dates but wrong for a two-hour window on clock-change nights.

**9:22** (LOW)
- Old: Power BI Desktop's view as role lets you become engineer seven: one open job.
- New: Start with Power BI Desktop's view as role, then use test accounts in the app. Become engineer seven: one open job.
- Why: View as only simulates the role; test accounts prove it.

**10:19** (earlier correction, kept)
- Old: When someone joins or moves team, the next refresh fixes their access, and nobody edits security by hand.
- New: When someone moves team, the next refresh changes what they see, and a new starter only needs adding to the right security group.
- Why: earlier correction, see fixes.json

**12:37** (LOW)
- Old: In the pilot, supervisors checked breach watch at ten and at two, and moved work between engineers before targets were missed, not after.
- New: In the pilot, the supervisor checked breach watch at ten and at two, and moved work between engineers before targets were missed, not after.
- Why: The pilot had one supervisor.

Times are those of the original recording and can differ by a few seconds.

## Screens (scene numbers of the new sb.json)

- Scene 3 (compare): old: The job in front / Excellent / All 12 open jobs / No answer; new: The job in front / Excellent / All 12 open jobs / Harder to see.
- Scene 43 (columns): old: Two additions / Refresh stamp / how old is the data? / Date table / weeks start on Monday; new: Two additions / Last good load / how old is the data? / Date table / weeks start on Monday.
- Scene 48 (code): old: Late jobs / Late jobs = CALCULATE ( / COUNTROWS ( Jobs ), / Jobs[IsOpen] = TRUE (), / Jobs[TargetDate] < [UK Today], / REMOVEFILTERS ( 'Calendar' ) / ) / Late is late, whichever week you look at; new: Late jobs / Late jobs = VAR UkToday = [UK Today] / RETURN CALCULATE ( COUNTROWS ( Jobs ), / Jobs[IsOpen] = TRUE (), / Jobs[TargetDate] < UkToday, / NOT ISBLANK ( Jobs[TargetDate] ), / REMOVEFILTERS ( 'Calendar' ) ) / Late is late, whichever week you look at.
- Scene 49 (flow): cues moved to the new words, texts unchanged (Count only targets that have passed / All jobs / Target passed / count these / Not yet due / leave these out / A fair figure).
- Scene 59 (metric): old: The same year, two answers / 90.3 / management report / 90.2 / first dashboard / 42 / jobs in the gap; new: The same year, two answers / 90 / management report: 9,000 met / 89.5 / first dashboard: 8,950 met / 50 / jobs in the gap / of 10,000 targets in the year.
- Scene 60 (checks): old: Three clock rules / Convert once, in staging / Compare with a UK clock / Test both clock changes; new: Three clock rules / Convert once, in staging / UK dates, UTC times / Test both clock changes.
- Scene 65 (columns): NEW: Test it twice / View as role / in Desktop, first / Test accounts / in the app.
- Scene 66 (compare): cues moved to the new words, texts unchanged (Engineer seven / 1 open job / Their supervisor / 5 open jobs / Across the team).
- Scene 91 (flow): cues moved to the new words, texts unchanged (Moved before the target, not after / Breach watch / 10:00 and 14:00 / Engineer A / too much / Engineer B / takes the job / Target met).

Every cue ("from", "at") that used changed words was moved. Scenes now: 101 (before: 100); chapters start at scenes 1, 7, 16, 25, 39, 47, 61, 75, 89, 96.

## Notes for the reviewer

- Figures are now 9,000 and 8,950 of 10,000 (90% and 89.5%), a gap of 50 jobs. This is scene S30 of the old scene list and scene 59 of sb.json.
- "Keep U T C for comparing times" replaces "compare times in U T C": the sentence before says to convert timestamps, so the U T C value must be kept as well.
- The correction of "view as role" replaces two sentence parts ("sentences": 2). Without that, "one open job" would be heard twice.

## Checked without the audio

- Every "sentence" was found exactly once, at the start of a sentence, against the words of the original recording.
- The scene cues and the text rules of build.py were run with estimated times: 0 errors. The changed scenes were drawn and looked at (photos replaced by a plain colour).
- To be checked again with the real recording: pauses at the cuts, scene lengths, and how DB2, ORACLE and U T C sound where they occur.

## Remaining steps

The five films evo_ep02, a2_int_ep03, a2_nt01, ai92_ep01 and evo_ep08 can go through these steps together; `KEY` below is `evo_ep08`.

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
4. **Apply the corrections:** `python3 fix.py apply KEY` (same `FAC`). It must print 8 OUT/IN pairs and no "skipped" and no "no pause to cut on". To list what is still to record: `python3 fix.py want KEY` (it rewrites patches.json with the keys given).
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
