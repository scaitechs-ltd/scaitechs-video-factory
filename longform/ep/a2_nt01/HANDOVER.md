# Handover: corrected sentences and screens, a2_nt01

Text side finished on 23 December 2026. Nothing is recorded, rendered or published. The film stays on hold until the corrected film has passed every check.

- New sentences to record: 6 (2724 characters with markup), same presenter voice, already listed in `longform/patches.json`.
- Earlier corrections kept: 1 (its recording is already in `patch/`; it is not recorded again).
- `words.json` and `meta.json` are NOT changed yet: they still describe the present recording. `sb.json` already quotes the new words, so `build.py check` gives errors until `fix.py apply` has run.

## Sentences, in film order

**5:24** (HIGH)
- Old: DB2 has an ORACLE compatibility setting. Some of its parts, like how DATE and VARCHAR2 behave, only take effect if the setting is in place when the database is created. Set it afterwards and those parts silently don't apply.
- New: DB2 has an ORACLE compatibility setting, and it looks like a shortcut. But IBM has said it has no plans to support it for Maximo Manage. So build a standard DB2 database, and rewrite the SQL that needs it.
- Why: The film told viewers to create the database in a mode that IBM has no plans to support for Maximo Manage.

**6:00** (LOW)
- Old: The first of three queries to run this week counts them, table by table.
- New: The first of three queries to run this week counts most of them, table by table. Search the report files separately.
- Why: The query does not read report data sets.

**6:46** (LOW)
- Old: Depending on how your DB2 database was created, it may not. A filter that found blanks on Friday can find nothing on Monday.
- New: A standard DB2 database doesn't. If the load turns NULLs into empty strings, a filter that found blanks on Friday can find nothing on Monday.
- Why: The cause to test is the load, not only the database setting.

**7:51** (MEDIUM)
- Old: The go decision needs five things on one page: row counts match, business totals match, the twenty most used saved queries run, queued integration messages are replayed, and rollback is still possible.
- New: The go decision needs five things on one page: row counts match, business totals match, the twenty most used saved queries run, queued integration messages are safe and counted, and rollback is still possible. Replay the messages only after the go, and keep a copy.
- Why: Replaying the queue before the decision would lose those messages on a rollback.

**8:05** (earlier correction, kept)
- Old: point the application back and release the queue.
- New: point the application back, release the queue, and re-key anything users entered since the switch.
- Why: earlier correction, see fixes.json

**10:11** (MEDIUM)
- Old: Store those keys the same day.
- New: So record your 7.6 keys first, and store the new ones securely the same day.
- Why: Without the 7.6 keys, stored passwords can be lost at first activation.

**10:39** (MEDIUM)
- Old: Before each step two rehearsal: run the Integrity Checker until it's clean, rebuild your customisation archive from source for Java 25, and stop the old 7.6 servers before activation, because once the schema is upgraded the database can't serve 7.6 again.
- New: Before each step two rehearsal: cut the copy off from live interfaces and email, and back it up. Run the Integrity Checker on it until it's clean, and rebuild your customisation archive from source for Java 25. Then stop any 7.6 servers that use that copy, because once the schema is upgraded the database can't serve 7.6 again.
- Why: A copy of production can send real messages, needs a backup, and only the servers on the copy may stop.

Times are those of the original recording and can differ by a few seconds.

## Screens (scene numbers of the new sb.json)

- Scene 52 (code): old: Set it before the database exists / db2set DB2_COMPATIBILITY_VECTOR=ORA / db2stop / db2start / # DATE and VARCHAR2 rules: / # only for databases created after this / CREATE DATABASE ...; new: Do not count on this mode / # ORACLE mode for DB2: / db2set DB2_COMPATIBILITY_VECTOR=ORA / # no IBM support plan for Manage.
- Scene 53 (pitfall): old: Set afterwards: silently ignored / Set it before CREATE DATABASE; new: ORACLE mode: not a shortcut / Build a standard DB2 database.
- Scene 57 (code): old: Query 1: count the ORACLE SQL / SELECT 'QUERY', COUNT(*) / FROM   query / WHERE  UPPER(clause) LIKE '%NVL(%' / OR  UPPER(clause) LIKE '%SYSDATE%' / -- then the next table; new: Query 1: count the ORACLE SQL / SELECT 'QUERY', COUNT(*) / FROM   query / WHERE  UPPER(clause) LIKE '%NVL(%' / OR  UPPER(clause) LIKE '%SYSDATE%' / -- then the next table / -- report files: search separately.
- Scene 62 (compare): old: ORACLE / Empty string / Stored as NULL / DB2 / Depends how it was created / It may keep the blank; new: ORACLE / Empty string / Stored as NULL / DB2 / Stored as a real value / NULL and blank differ.
- Scene 63 (bars): old: The same filter, rows found / Friday, ORACLE / Monday, DB2 / same data, same filter; new: The same filter, rows found / Friday, ORACLE / Monday, DB2 / NULLs loaded as empty text.
- Scene 71 (checks): old: Go needs five things on one page / Row counts match / Business totals match / Top 20 saved queries run / Queued messages replayed / Rollback still possible; new: Go needs five things on one page / Row counts match / Business totals match / Top 20 saved queries run / Queued messages safe, counted / Rollback still possible.
- Scene 72 (lines): NEW: Replay the queue / only after the go / Keep a copy.
- Scene 91 (flow): old: At first activation / New keys / Secrets re-encrypted / Store the keys / the same day; new: At first activation / New keys / Secrets re-encrypted / Record the 7.6 keys / first / Store the new keys / the same day.
- Scene 95 (checks): old: Before each step two rehearsal / Integrity Checker clean / Archive rebuilt for Java 25 / Old 7.6 servers stopped; new: Before each step two rehearsal / Copy cut off, backed up / Integrity Checker clean / Archive rebuilt for Java 25 / Copy's 7.6 servers stopped.

Every cue ("from", "at") that used changed words was moved. Scenes now: 111 (before: 110); chapters start at scenes 1, 11, 23, 34, 49, 67, 75, 85, 97, 105.

## Notes for the reviewer

- The rehearsal sentence puts isolation and backup before the Integrity Checker, because a repair changes data.
- The lines db2stop, db2start and CREATE DATABASE were taken off scene 52, so that nobody follows them as instructions.

## Checked without the audio

- Every "sentence" was found exactly once, at the start of a sentence, against the words of the original recording.
- The scene cues and the text rules of build.py were run with estimated times: 0 errors. The changed scenes were drawn and looked at (photos replaced by a plain colour).
- To be checked again with the real recording: pauses at the cuts, scene lengths, and how DB2, ORACLE and U T C sound where they occur.

## Remaining steps

The five films evo_ep02, a2_int_ep03, a2_nt01, ai92_ep01 and evo_ep08 can go through these steps together; `KEY` below is `a2_nt01`.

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
4. **Apply the corrections:** `python3 fix.py apply KEY` (same `FAC`). It must print 7 OUT/IN pairs and no "skipped" and no "no pause to cut on". To list what is still to record: `python3 fix.py want KEY` (it rewrites patches.json with the keys given).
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
