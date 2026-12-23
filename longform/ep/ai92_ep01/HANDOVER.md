# Handover: corrected sentences and screens, ai92_ep01

Text side finished on 23 December 2026. Nothing is recorded, rendered or published. The film stays on hold until the corrected film has passed every check.

- New sentences to record: 5 (1837 characters with markup), same presenter voice, already listed in `longform/patches.json`.
- Earlier corrections kept: 1 (its recording is already in `patch/`; it is not recorded again).
- `words.json` and `meta.json` are NOT changed yet: they still describe the present recording. `sb.json` already quotes the new words, so `build.py check` gives errors until `fix.py apply` has run.

## Sentences, in film order

**3:58** (MEDIUM)
- Old: There's no separate AI database of your assets. The agent reads Manage live, every time, through the same doors your users already have.
- New: There's no separate AI database behind these questions. The agent reads Manage live, through the same doors your users already have. Other AI features may store prepared data, so check those.
- Why: Too absolute: true for the assistant's questions, not for every AI feature.

**6:01** (MEDIUM)
- Old: If a group can approve through workflow and through Change Status, decide which one is the policy, and remove the other.
- New: If a group can approve through workflow and through Change Status, decide which one is the policy. Remove the other on a test system first, and check that the assistant is refused.
- Why: The change affects every status change, and only a test proves that the assistant is refused.

**6:14** (MEDIUM)
- Old: A pattern that works: keep Change Status for a small data-fix group, and don't give that group access to the assistant at all.
- New: A pattern that works: keep Change Status for a small data-fix group, and keep its members out of every group that has the assistant.
- Why: Rights of Maximo groups combine, so the members matter, not only the group.

**7:51** (earlier correction, kept)
- Old: An asset with no location can't be found by site.
- New: An asset with no location can't be traced to a building or a room.
- Why: earlier correction, see fixes.json

**9:16** (MEDIUM)
- Old: Stage one, read only, for a named pilot group of perhaps twenty people.
- New: Stage one, read only, for a named pilot group of perhaps twenty people. Switch the write tools off, and test that they really are off.
- Why: The assistant borrows the user's rights, so it is read only only when the write tools are off.

**10:45** (HIGH)
- Old: Run the pack after every update, and keep each run's results with the release notes, so you can compare one month with the next.
- New: Run the pack after every update, on a test system and never on live work, and keep each run's results so you can compare one month with the next.
- Why: The pack tries to approve and create records; on live data a failed test would do real work.

Times are those of the original recording and can differ by a few seconds.

## Screens (scene numbers of the new sb.json)

- Scene 11 (code): old: Plain English in, a query out / you:  overdue work at site NORTH / template:  nl2oslc / siteid="NORTH" and status!="COMP" / and targcompdate<"<today>"; new: Plain English in, a query out / you:  overdue work at site NORTH / template:  nl2oslc / siteid="NORTH" and status!="COMP" and historyflag=0 / and targcompdate<"<today>".
- Scene 31 (lines): old: What's missing? / No separate / AI database; new: What's missing? / No separate / AI database / behind these questions.
- Scene 32 (flow): old: The same doors / Agent / Manage, live / The same doors / Your users; new: The same doors / Agent / Manage, live / The same doors / Your users / Other AI features / may store data.
- Scene 49 (pitfall): old: Two routes to approval / Choose the policy, remove the other; new: Two routes to approval / Choose one as the policy.
- Scene 50 (checks): NEW: Then remove the other / On a test system first / Assistant is refused.
- Scene 51 (flow): old: Separate the fixers / Data-fix group / small / Change Status / The assistant / no access; new: Separate the fixers / Data-fix group / small / Change Status / The assistant / for none of its members.
- Scene 79 (columns): old: Stage one / Read only / Pilot group / about 20 people / Exit test / same as saved queries / 4 weeks / every time; new: Stage one / Read only / Pilot group / about 20 people / Write tools off / and tested.
- Scene 80 (steps): NEW: The exit test / The assistant's answers / Match saved queries / Every time / For 4 weeks.
- Scene 90 (cycle): old: After every update / Run it / Each update / Keep results / Compare; new: After every update / Each update / Run on a test system / Keep results / Compare / never on live work.

Every cue ("from", "at") that used changed words was moved. Scenes now: 112 (before: 110); chapters start at scenes 1, 9, 28, 40, 60, 77, 94, 103.

## Notes for the reviewer

- Two scenes are new, because the longer sentences would have left a picture still for more than six seconds.

## Checked without the audio

- Every "sentence" was found exactly once, at the start of a sentence, against the words of the original recording.
- The scene cues and the text rules of build.py were run with estimated times: 0 errors. The changed scenes were drawn and looked at (photos replaced by a plain colour).
- To be checked again with the real recording: pauses at the cuts, scene lengths, and how DB2, ORACLE and U T C sound where they occur.

## Remaining steps

The five films evo_ep02, a2_int_ep03, a2_nt01, ai92_ep01 and evo_ep08 can go through these steps together; `KEY` below is `ai92_ep01`.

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
4. **Apply the corrections:** `python3 fix.py apply KEY` (same `FAC`). It must print 6 OUT/IN pairs and no "skipped" and no "no pause to cut on". To list what is still to record: `python3 fix.py want KEY` (it rewrites patches.json with the keys given).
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
