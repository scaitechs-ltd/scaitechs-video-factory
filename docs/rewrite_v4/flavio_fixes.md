# Flavio fixes in v4 narration

Hard rule (22 Dec 2026): the name Flavio is never spoken or shown as presenter; presenters are Ada, Mark and Mei. Each fix below was made by tools/v4_narration.py (spoken lines -> the episode's presenter; notes -> "the owner"), then the SSML was rebuilt; an episode is re-narrated only when its spoken text changed (note-only fixes change no audio).

## 2026-12-22 01-35 UTC

- `episodes/a2_evom_ep01/v4/narration.md` line 3
  - before: Presenter: **Mark** (AI-generated presenter). Challenger lines: **CHALLENGER** (placeholder name, voice to be confirmed by Flavio).
  - after: Presenter: **Mark** (AI-generated presenter). Challenger lines: **CHALLENGER** (placeholder name, voice to be confirmed by the owner).
- `episodes/a2_evom_ep02/v4/narration.md` line 3
  - before: Presenter: **Mark** (AI-generated presenter). Challenger lines: **CHALLENGER** (placeholder name, voice to be confirmed by Flavio).
  - after: Presenter: **Mark** (AI-generated presenter). Challenger lines: **CHALLENGER** (placeholder name, voice to be confirmed by the owner).
- `episodes/a2_evom_ep03/v4/narration.md` line 3
  - before: Presenter: **Mark** (AI-generated presenter). Challenger lines: **CHALLENGER** (placeholder name, voice to be confirmed by Flavio).
  - after: Presenter: **Mark** (AI-generated presenter). Challenger lines: **CHALLENGER** (placeholder name, voice to be confirmed by the owner).
- `episodes/a2_evom_ep04/v4/narration.md` line 3
  - before: Presenter: **Mark** (AI-generated presenter). Challenger lines: **CHALLENGER** (placeholder name, voice to be confirmed by Flavio).
  - after: Presenter: **Mark** (AI-generated presenter). Challenger lines: **CHALLENGER** (placeholder name, voice to be confirmed by the owner).
- `episodes/a2_evom_ep05/v4/narration.md` line 3
  - before: Presenter: **Mark** (AI-generated presenter). Challenger lines: **CHALLENGER** (placeholder name, voice to be confirmed by Flavio).
  - after: Presenter: **Mark** (AI-generated presenter). Challenger lines: **CHALLENGER** (placeholder name, voice to be confirmed by the owner).
- `episodes/a2_evom_ep06/v4/narration.md` line 3
  - before: Presenter: **Mark** (AI-generated presenter). Challenger lines: **CHALLENGER** (placeholder name, voice to be confirmed by Flavio).
  - after: Presenter: **Mark** (AI-generated presenter). Challenger lines: **CHALLENGER** (placeholder name, voice to be confirmed by the owner).
- `episodes/a2_evom_ep07/v4/narration.md` line 3
  - before: Presenter: **Mark** (AI-generated presenter). Challenger lines: **CHALLENGER** (placeholder name, voice to be confirmed by Flavio).
  - after: Presenter: **Mark** (AI-generated presenter). Challenger lines: **CHALLENGER** (placeholder name, voice to be confirmed by the owner).

Note: the same 7 note lines were also cleaned at source in commit 3cd7968 (re-copy of narration and scene cues); that version is kept. No spoken text contained Flavio, so no SSML or audio changed.
