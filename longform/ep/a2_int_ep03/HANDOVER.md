# Handover: corrected sentences and screens, a2_int_ep03

Text side finished on 23 December 2026. Nothing is recorded, rendered or published. The film stays on hold until the corrected film has passed every check.

- New sentences to record: 4 (1626 characters with markup), same presenter voice, already listed in `longform/patches.json`.
- Earlier corrections kept: 0.
- `words.json` and `meta.json` are NOT changed yet: they still describe the present recording. `sb.json` already quotes the new words, so `build.py check` gives errors until `fix.py apply` has run.

## Sentences, in film order

**1:08** (MEDIUM)
- Old: What they did in the first forty-eight hours is a good template.
- New: Treat the unknown address as a possible breach: keep the logs, and tell your security and data protection leads at once. Then the team's first forty-eight hours are a good template.
- Why: The template left out evidence and reporting: an administrator key used from an unknown address may be a breach.

**2:33** (HIGH)
- Old: Turn on header logging at the proxy for a short, approved window, or ask every partner in writing how they authenticate today.
- New: Have the proxy log only whether a max auth header is present, never its value, for a short, approved window, or ask every partner in writing how they authenticate today.
- Why: Full header logging writes live passwords and keys to the log.

**5:15** (MEDIUM)
- Old: For that to work, the certificate's chain must be trusted in the Manage workspace, and the route must pass the client certificate through to Manage, which is a setting in the workspace's configuration.
- New: For that to work, the certificate's chain must be trusted in the Manage workspace, and the route must pass the client certificate through to Manage. Confirm with IBM how to set that for your release.
- Why: The setting was stated as fact; it must be confirmed with IBM.

**5:36** (MEDIUM)
- Old: Use it first for the partners that carry money or personal data, and for any caller outside your own network.
- New: Check the certificate authority first, because many public ones are ending client certificates. Then start with partners that carry money or personal data, and callers outside your network.
- Why: Many public certificate authorities no longer issue client certificates.

Times are those of the original recording and can differ by a few seconds.

## Screens (scene numbers of the new sb.json)

- Scene 11 (checks): NEW: First: a possible breach / Keep the logs / Tell security / Tell data protection.
- Scene 12 (metric): cues moved to the new words, texts unchanged (48 / a good template to copy).
- Scene 25 (columns): old: Log headers / short, approved window / Ask partners / in writing / Two ways to find them; new: Log header names only / short, approved window / Never the value / it holds a password / Ask partners / in writing / Find them without logging secrets.
- Scene 48 (checks): old: Two conditions / Chain trusted in the workspace / Route passes the certificate / Set in workspace configuration; new: Two conditions, one check / Chain trusted in the workspace / Route passes the certificate / Confirm the setting with IBM.
- Scene 51 (grid): old: Use it here first / Money / Personal data / Outside your network; new: Check first, then start here / Certificate authority / still issues client ones? / Money / Personal data / Outside your network.

Every cue ("from", "at") that used changed words was moved. Scenes now: 100 (before: 99); chapters start at scenes 1, 5, 18, 26, 39, 53, 61, 74, 87, 96.

## Notes for the reviewer

- "Confirm that setting with IBM" was reworded to "Confirm with IBM how to set that": the setting is no longer named in the sentence before it.

## Checked without the audio

- Every "sentence" was found exactly once, at the start of a sentence, against the words of the original recording.
- The scene cues and the text rules of build.py were run with estimated times: 0 errors. The changed scenes were drawn and looked at (photos replaced by a plain colour).
- To be checked again with the real recording: pauses at the cuts, scene lengths, and how DB2, ORACLE and U T C sound where they occur.

## Remaining steps

The five films evo_ep02, a2_int_ep03, a2_nt01, ai92_ep01 and evo_ep08 can go through these steps together; `KEY` below is `a2_int_ep03`.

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
4. **Apply the corrections:** `python3 fix.py apply KEY` (same `FAC`). It must print 4 OUT/IN pairs and no "skipped" and no "no pause to cut on". To list what is still to record: `python3 fix.py want KEY` (it rewrites patches.json with the keys given).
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
