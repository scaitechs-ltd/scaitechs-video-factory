# Italian reels and shorts: how to go on (28 Dec 2026)

Nothing here starts a run. Worktrees the scripts expect: `/home/claude/wt-itc` (branch it-clips), `/home/claude/wt-res` (detached i18n-results, sparse), `/home/claude/wt-main` (detached main, sparse). Copy the scripts to /tmp.

**State:** of the first 1,144 clips 1,126 are published; with 9 newer ones 1,135 in all (830 reels, 305 shorts). `status/lang_clips.json` on main is the live list.

**Publishing rule (Italian clips):** automatic checks passed + speech test passed (or Gemini GREEN; a Gemini "no" for the same drawing blocks) + picture sheet GREEN + text unchanged + not in `publish/it_clips_hold.json` (main). A verdict counts only if its `run` equals the drawing's `run`.

**The loop**
1. `itc/speech.run`: raise the number, push. Free speech test of what is drawn.
2. Update wt-res and wt-main, run `cand.py`: what blocks each clip, and the sheets to look at in `/tmp/L.json`.
3. `sheets2.py` makes contact sheets in `/tmp/ps`. Look at them following `ps_brief.md`, write `verdict_X.json`, then `writepic.py`.
4. `pushres.sh "message" itc_pic`. Never run `git checkout -f` in wt-res before it: edits would be lost.
5. Start `lang_clips_publish.yml` on main, then `website_deploy.yml`. Open one page.

**Corrections:** `shorts_it/NAME.json` on i18n-results, then `itc/make.json` (`names`; `again: 1` draws again; unchanged sentences keep their voice).

**Left to do, in order**
1. 13 clips where the recogniser heard something else (mostly numbers and English names): mas92_ep04_short, mas92_ep08_short, ai92_ep04_short, nw_06_short, nw_168_short, nw_17_reel, nw_219_short, nw_269_short, nw_63_short, nw_89_r2_reel, nw_89_reel, nw_90_short, sup_ep03_short, and nw_406_reel (live, but hidden: its English is newer). They need a Gemini GREEN: raise `itc/review.run` after the daily allowance is renewed (about 09:00 CET), from 09:50.
2. Hold list, one line in doubt, same Gemini review and only then off the list: pfit_f02_2_reel, pfit_j07_2_reel, nw_11_short, nw_83_short, nw_13_short.
3. Hold list, safety correction: nw_226 (short, reel), nw_474 (short, reel), nw_482_short. Once the corrected English is live: `itc/collect.run`, correct the Italian, second reader, draw, check, take the name off.
4. 28 shorts have a text and no drawing; 10 of them still need the second reader: nw_07, nw_12, nw_17, nw_18, nw_19, nw_52, nw_56, nw_58, nw_202, nw_206. `make.py` says why it leaves one out ("open faults": `lib.check`, `lib.bad_label`).
5. Italian texts of 422 newer clips (`itc/text.run`), NOT nw_503 to nw_550, which the Italian films chat writes.
   - 30 Dec 2026: 8 of the 422 written by Claude (nw_362, 405, 407, 366, 32, 148, 183, 187, all shorts), automatic checks without faults. They have no `reviewed` field: `tr.py` gives them to the second reader by itself, before new translations when 8 or more wait. No text run was started: the free Gemini allowance is kept for the Italian and English film reviews.
   - 30 Dec 2026, second group: 8 more written by Claude (nw_188, 82, 146, 134, 140, 117, 128, 160, all shorts), automatic checks without faults, no `reviewed` field, second read still to do.
   - 30 Dec 2026, third group: 8 more written by Claude (nw_165, 162, 161, 158, 154, 141, 126, 251, all shorts), automatic checks without faults, no `reviewed` field, second read still to do. nw_161: the voice says "cinquantamila", "settantaduemila" and "centottantamila sterline" where the English says only fifty, seventy-two and a hundred and eighty; the screen of the English shows £50,000 and £72,000.
   - 30 Dec 2026, fourth group: 8 more written by Claude (nw_254, 257, 265, 268, 186, 302, 303, 304, all shorts), automatic checks without faults, no `reviewed` field, second read still to do. For the second reader: nw_302 to 304 say "diritto d'uso" for entitlement, "assistenza" for support, "Start Center" for start centres; nw_268 keeps "business case". Next: nw_305 short (order.json has the reel before the short of each number; the reels nw_186, 302, 303, 304 are not written yet).
   - 30 Dec 2026, fifth group: 8 more written by Claude (nw_305 short, 306 reel and short, 307 reel and short, 308 reel and short, 309 reel), automatic checks without faults, no `reviewed` field, second read still to do. From here the reels are written too, in the order of order.json. For the second reader: nw_308 short, the shared label "published" is "online", because the drawing uses it for one file and for two; nw_307 reel, "planner" is "una persona della pianificazione". Next: nw_309 short.
   - 30 Dec 2026, sixth group: 8 more written by Claude (nw_309 short, 310 reel and short, 311 reel and short, 312 reel and short, 313 reel), automatic checks without faults, no `reviewed` field, second read still to do. For the second reader: "staging layer" is "area di staging", "load file" is "file di caricamento" in the voice and "file di carico" on screen for space, "cut-off date" is "data limite", "release" is "versione". Next: nw_313 short.
   - 30 Dec 2026, seventh group: 8 more written by Claude (nw_313 short, 314 reel and short, 315 reel and short, 316 reel and short, 317 reel), automatic checks without faults, no `reviewed` field, second read still to do. For the second reader: "estate" (of code) is "sistema", "unit" is "unità", "pilot" is "progetto pilota" in the voice and "pilota" on screen, "flat" and "cloud home" are "casa", "invoice run" is "fatturazione", "rights" is "permessi", "job" is "processo pianificato" ("processo" on screen). Next: nw_317 short.
   - 31 Dec 2026, eighth group: 8 more written by Claude (nw_317 short, 318 reel and short, 319 reel and short, 320 reel and short, 321 reel), automatic checks without faults, no `reviewed` field, second read still to do. For the second reader: "bill" is "fattura" in nw_318 reel and "conto" in the short, "target" is "destinazione", "linked servers" is "server collegati", "stand-in catalogue" is "catalogo sostitutivo" ("catalogo minimo" on screen), "flat" in nw_320 is "appartamento", "packaged product" is "prodotto pronto"; nw_318 short, S3 opens with "Alcune guide", because the English "They" points back to the title. Next: nw_321 short.
   - Left: 358. For 324 the storyboard is in `en/`; 34 (24 ada_r, 3 pfit_l, 4 aims_j, 3 fndr_k) are in `itc/lost.json` without one and need `itc/collect.run` first. nw_482 short is on the hold list: leave it out.
   - To write by hand: `lib.skeleton()` gives the lines and labels, fill `units[].t.it` and `labels`, leave `reviewed` out, run `lib.check` and `lib.bad_label`, push to shorts_it on i18n-results. It needs `i18n` and `tools` of branch i18n-v1 in `tl/`.
6. Every few days: an English clip that was corrected gets a new url and its Italian one disappears from the site. `holdst.py` shows them as LIVEOLD. Collect, renew the sentence, draw, check.

**Good to know:** `shorts_it/NAME.json` may carry `"edit": {"scene number": {"dotted.path": value}}` to correct a value in the drawing. After `writepic.py` push itc_pic and shorts_it in ONE `pushres.sh` call: a push drops local edits in the other folders. The shortener may turn a plain Italian word into English: read the labels on the sheet.

**Italian texts:** no sentence ending in a word in -ici or -eci, nor verbs like fatene, tenetela: the voice swallows the last syllable. Record each item once.
