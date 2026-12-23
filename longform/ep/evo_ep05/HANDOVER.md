# Handover: corrected sentences and screens, evo_ep05

Text side finished on 23 December 2026 (RunBook row SR-05, and the evo_ep05 part of CR-02). Nothing is rendered or published. The film on the website stays until the corrected one has passed every check.

- Seven new sentences, 2,644 characters with markup, presenter voice of the film. They are in `longform/patches.json`; the push of this commit records them (workflow "Long videos, corrected sentences (nothing published)", artifact `patches`). Do not record them twice.
- One earlier correction is kept ("The pack itself was built..."): its recording is already in `patch/`, and `fixes.json` was missing until now.
- Main point: "a month of slack" is now "about three weeks of slack" (10 May to 2 June is 23 days). The article already says so in all four languages.
- Screens changed: 29, 49, 51, 54, 56, 82, 88. No scene added or removed, so the chapter scene numbers stay.
- `words.json` still describes the present recording, so `build.py check` gives errors until `fix.py apply` has run. Checked with estimated times: every cue found, 0 errors.
- To look at: scene 56 has five nodes now, and scene 51 has six steps.
- If `fix.py apply` finds no pause at "due date:" or "Fix statutory", move the cut to the sentence before.

## Remaining steps
The same as `ep/evo_ep08/HANDOVER.md`, step 2 to step 10, with KEY = evo_ep05: fetch the recordings, `prep` (original narration, FAC = branch content-v4), `fix.py apply`, chapter times, check, picture, sound, finish and review, publish on the website. Expect 8 OUT/IN pairs.
These steps need downloads from GitHub artifact storage, which the scaitechs account cannot reach.
After publishing: close SR-05 in the Changes RunBook. The Italian, Spanish and French films and subtitles need the same sentences. In the short, the sentences "Fix statutory intervals" and "The lifting equipment regulations" are still the old ones (task 6).
