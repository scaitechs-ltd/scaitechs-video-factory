# Italian reels and shorts: how to go on (27 Dec 2026)

Nothing here starts a run. Worktrees the scripts expect: `/home/claude/wt-itc` (branch it-clips), `/home/claude/wt-res` (detached i18n-results, sparse), `/home/claude/wt-main` (detached main, sparse). Copy the scripts to /tmp.

**State:** 1,144 clips drawn, 1,019 published (785 reels, 234 shorts). `status/lang_clips.json` on main is the live list.

**Publishing rule (Italian clips):** automatic checks passed + speech test passed (or Gemini GREEN; a Gemini "no" for the same drawing blocks) + picture sheet GREEN + text unchanged + not in `publish/it_clips_hold.json` (main). A verdict counts only if its `run` equals the drawing's `run`.

**The loop**
1. `itc/speech.run`: raise the number, push. Free speech test of what is drawn.
2. Update wt-res and wt-main, run `cand.py`: what blocks each clip, and the sheets to look at in `/tmp/L.json`.
3. `sheets2.py` makes contact sheets in `/tmp/ps`. Look at them following `ps_brief.md`, write `verdict_X.json`, then `writepic.py`.
4. `pushres.sh "message" itc_pic`. Never run `git checkout -f` in wt-res before it: edits would be lost.
5. Start `lang_clips_publish.yml` on main, then `website_deploy.yml`. Open one page.

**Corrections:** `shorts_it/NAME.json` on i18n-results, then `itc/make.json` (`names`; `again: 1` draws again; unchanged sentences keep their voice).

**Left to do, in order**
1. Run 52114138497 (15 redrawn clips) has ended: speech test, sheets, publish.
2. Layout faults: nw_17_r2_reel (4,18 must be 4.18), a2_int_ep05_r2_reel, mas92_ep05_short, nw_43_short, nw_365_short. nw_243 reel and short: text belongs to an older English version, write it again.
3. About 25 clips the recogniser was unsure of: Gemini review, raise `itc/review.run` when the daily allowance is free.
4. Clips on the hold list: collect the new storyboards once the English correction is live (`itc/collect.run`), correct the Italian sentence, record once, draw, check, take the name off the list. English sentences: `kit/extra.json`, branch shorts-render.
5. Already live with an old sentence, same way: a2_int_ep03, mas92_ep03, mas92_ep04, mas92_ep08, nt_10, nt_13, nw_367, nw_372, nw_393, nw_404, nw_406, nw_45 (reels).
6. Italian texts of about 360 newer clips (`itc/text.run`), NOT nw_503 to nw_550, which the Italian films chat writes.

**Italian texts:** no sentence ending in a word in -ici or -eci, nor verbs like fatene, tenetela: the voice swallows the last syllable. Record each item once.
