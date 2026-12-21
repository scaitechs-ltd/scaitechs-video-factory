# Changing the pace of the narration: time-stretch or re-recording

Written 22 December 2026 from the files in this repository. Nothing was sent to Azure. No price was looked up.

## Where the slow pace comes from
- `tools/voices.json` gives MARK, ADA and MEI `"azure_rate": "-5%"`. `tts.azure_ssml()` wraps each paragraph of the presenter in `<prosody rate="-5%">` (challenger voices are not changed). The recordings are slower than the voice's normal speed on purpose.
- The scripts add about 4,900 `<break time="350ms"/>` between sentences. Azure adds them to the pause it already makes, so Mark stops for about 0.83 s after a sentence, Ada (whose scripts have no such breaks) for about 0.48 s.

Measured on the current long English episodes that have audio here (written words per minute; numbers and acronyms take more spoken words):

| Presenter | Recorded | Speed 1.2 | Speed 1.2 and trimmed pauses | Share of silence |
|---|---|---|---|---|
| Mark | 132 | 158 | 166 | 23% |
| Ada | 141 | 169 | 170 | 15% |
| Mei | 134 | 161 | 172 | 23% |
| Others (older voices) | 124 | 149 | 165 | 29% |

## Option A: time-stretch (free, in use)
`"speed": 1.2` in the story file (ffmpeg `atempo`, pitch unchanged), plus `"trim_pauses": true` once the renderer uses `align.prepare()`.
- No characters, no new review of pronunciation, can be changed per film and undone.
- Shortens speech and pauses together. Consonants can sound slightly clipped on headphones; somebody must listen, this was not judged by ear.

## Option B: record again with a faster SSML rate
1. Rate: recorded speed 0.95 x 1.2 = 1.14, so `"azure_rate": "+14%"` gives the same speaking speed as option A. `"+0%"` alone is 5% faster than today.
2. Change `azure_rate` of one presenter in `tools/voices.json`. The rate is part of the change tag (`~-5%`), so `tools/tts.py` sees every part as changed and records it again. No script needs editing.
3. `<break>` lengths do not follow the rate. With +14% and the same breaks, films come out about 3 to 5% longer than with option A. For Mark and Mei also remove the 350 ms breaks between sentences (keep 600 ms between sections); that is a script change and saves characters too.
4. Set `"speed": 1.0` in the story files of the new recordings, otherwise they are sped up twice.
5. Then listening check, new captions and new renders for every changed film.

Check first with `python3 tools/tts.py episodes/<episode> --force --dry-run --show-ssml` (sends nothing) and record ONE part at +8%, +14% and +20%, using `--out-dir` so that nothing is overwritten. The owner chooses by ear before any full run.

## Characters and cost
Price ASSUMPTION, taken from the comment in `tools/azure_all.py`: GBP 11.6 per million characters. Verify it on the Azure pricing page for the UK South region, for these voices, before spending.

| What | Characters | At the assumed price |
|---|---|---|
| 69 long videos of Mark, Ada, Mei | 886,966 | GBP 10.29 |
| 12 shorts and reels of Mei | 34,972 | GBP 0.41 |
| **81 items** | **921,938** | **GBP 10.69** |
| 25 items (21 long) still with older voices | 180,226 | GBP 2.09 |
| **All English episodes, one full pass** | **1,102,164** | **GBP 12.79** |
| One test part at three rates (about 2,400 x 3) | 7,200 | GBP 0.08 |

- Characters are counted as the factory's meter counts them: the whole SSML with its markup, not only the words (the 81 items hold 634,326 characters of plain text). From memory, Azure bills markup except the `<speak>` and `<voice>` tags; by that rule the 81 items are 897,087, nearly the same. Verify.
- Each extra full pass costs the same again. Italian, Spanish and French would each be a further pass.

## What blocks a full re-recording now
- The meter stands at 1,429,973 characters for December and the factory's own stop is 1,500,000 (`AZURE_TTS_HARD_CAP`): 70,027 are left, about 6% of a full pass. Raising the stop needs the owner's approval.
- `tools/voices.json` says the Azure credit expires on 29 December 2026. After that date the cost is real money.
- The 25 items with older voices have no Azure presenter; they need a voice choice first.

## Recommendation
Use option A for all films now. The gain of option B is naturalness, not speed. Try option B on one part per presenter; do a full pass only if the owner hears a clear difference.
