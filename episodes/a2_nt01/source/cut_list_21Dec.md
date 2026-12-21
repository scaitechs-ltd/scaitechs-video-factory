# Two-step migration hub: narration cuts, 21 December 2026

Approved by Flavio Negri on 21 December 2026 (12:48 CET): cut about one minute of narration so the video fits the
14:30 cap (estimate before the cuts 15:33 at 145 words a minute). Rule: remove only whole sentences or paragraphs
that nothing else refers to; no rewording, nothing added.

The importer (tools/area2_import.py) reads this file: each `- CUT <chapter> | <text>` line below is removed, word for
word, from both the approved script and the scene plan before the word-for-word check, and any build step or scene
cue that existed only for a removed passage is dropped with it. The check fails if a cut text is not found exactly
once in its chapter.

## Cuts

- CUT 02 | We focus on database first because it is the route most readers choose, and because it lets the upgrade run on the platform the team has already proved.
- CUT 02 | Could we not just move to DB2 during the upgrade and save a weekend? No. IBM's migration documentation, as quoted in the guide, does not support changing the database platform during the upgrade into Maximo Manage. The platform move is a separate migration, so plan it as one.
- CUT 04 | Nine gates sounds heavy, so do we really need all of them? Skip a gate, and the decision still gets made, just later and without the evidence in front of anyone.
- CUT 07 | If you choose step zero, the fix pack goes in between weeks nine and sixteen.
- CUT 08 | The sponsor is accountable for the support position, the platform decision and the budget. The architect is accountable for discovery and remediation. The business owner is accountable for reconciliation and reports.
- CUT 09 | The board wants Maximo Application Suite 9.2 on Azure.
- CUT 09 | At G1, IBM confirms that any support arrangement would require 7.6.1.3, so step zero goes ahead and goes live in week fifteen.
