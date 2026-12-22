# Independent review: Maximo Application Suite 9 Integration series (rewrite, 22 Dec 2026)

Reviewer: separate agent with no part in the drafting. Read: BRIEF.md (including the 01:40 addendum on visual families), the old peer review (/home/claude/peer/evom_int.md), the research file (/home/claude/research/mas92_int.md), and every article.md, narration.md and scenecues.md in a2_int_ep00, a2_int_video01 and a2_int_ep02 to ep05. I could only edit the rewrite files. Untouched copies of the files as they were before this review are in `_backup_pre_review/`.

## Verdict
This is a real rewrite, not a polish. No episode keeps the version 1 structure (0% of old paragraphs kept, 0–6% of old sentences near-copied). Each episode has one story told properly, a hook in the first five seconds, two challenger questions and a different hero diagram. The peer review's per-episode briefs were followed: the 200-OK bulk call, the A/B failure rig, the four-year-old key, the 20→34 discovery and the grep that finds the caller nobody listed. The stopped-queue story now appears only in the trailer.

What was still wrong:
- One timeline slip in the trailer.
- Two technical imprecisions: the status-synonym filter and the JMS endpoint property in the SQL.
- One claim stated as fact that rests on a single community source.
- No scene cues met the new visual-families rule.
All of these are fixed below.

## Verification of version-specific claims (web, 22 Dec 2026)

| Claim | Result | Source |
|---|---|---|
| Kafka messages not deleted after processing; expire with retention; cron tasks, not MDBs; Kafka 2.8.x clients; skip via Message Reprocessing | Confirmed | IBM Docs, Integration by using Apache Kafka |
| Continuous outbound queue officially supported from Manage 8.7 | Confirmed | IBM Support technote "Maximo Manage outbound continuous queue support" |
| Async file import: `async=1`, `name=`, `API_FILE` cron task from 7.6.1.1, error file of failed rows only, `preview` and `filetype` headers | Confirmed | IBM Maximo REST API guide, file/import |
| Manage 9.1: API key expiry date-time and certificate attached to a key | Confirmed | IBM Docs, What's new in Maximo Manage 9.1 |
| 9.1 "new user management APIs replace the existing ones" | Confirmed (deprecation side) | IBM Docs, What's new in MAS 9.1 |
| 9.2 removes the user creation, workspace assignment and role assignment API families; user sync removed; user data in the relational DB | **Two independent community sources only.** IBM's public 9.2 pages (readme abstract, support notes) say nothing either way, and IBM's what's-new-in-9.2 page could not be fetched. The text already hedges this ("practitioner reports", "confirm for your build"). Kept, and The Maximo Guys watch-list was added as a second source | IBM Community blog (Dec 2026); themaximoguys.ai MAS 9.2 upgrade watch-list |
| `certPassthroughRoute: true` in the ManageWorkspace CR for certificate-bound keys | **Not found in any IBM or other public source.** One community write-up only. The article now says so and tells readers to confirm. The narration only says "a setting in the workspace's configuration", which is safe | Searches of IBM Docs, IBM Community and the web |
| Model context protocol server shipped with 9.2 | Supported by several community and IBM-ecosystem sources (IBM Community blog July 2026, others) | community.ibm.com |
| Azure: Event Hubs not supported with Kafka endpoints; in-cluster Strimzi data likely lost in DR | Confirmed (page updated 18 Aug 2026). Context is IoT/Kafka for the suite; the wording is fine | Microsoft Learn, Deploy IBM Maximo Application Suite on Azure |
| Java 25 only from the April 2026 release | From the research file (IBM announcement, 29 Apr 2026). Not refetched; consistent with the research | IBM Support Java 25 announcement |
| Arithmetic | Checked and correct: 3 per night × 30 nights = 90; 96 calls a day × 365 ≈ 35,000; Kafka lag 20/44/70 h, expiry at 72 h, half-retention alert on Sunday morning; 1,185 → 960 ≈ one fifth; 10,000 − 38 = 9,962; the Base64 samples decode correctly | — |

## Scores (1–5) after the fixes

| Episode | Accuracy | Depth | Hook / interest | Improvement vs v1 | Confidentiality | House style | Runtime @150 wpm (+20 s card) |
|---|---|---|---|---|---|---|---|
| Trailer (ep00) | 4.5 | 4 | 5 | 4.5 | 5 | 4.5 | 4:17 (target ~4) |
| MIF, REST API or MxLoader (video01) | 4.5 | 5 | 4.5 | 4.5 | 5 | 4.5 | 12:15 |
| Patterns that hold up (ep02) | 4.5 | 4.5 | 4.5 | 5 | 5 | 4.5 | 12:05 |
| Secure data exchange (ep03) | 4.5 | 5 | 5 | 4.5 | 5 | 4.5 | 12:07 |
| Lightweight governance (ep04) | 4.5 | 4 | 4 | 5 | 5 | 4.5 | 12:01 |
| What breaks in the move (ep05) | 4.5 | 4.5 | 5 | 4.5 | 5 | 4.5 | 12:05 |

Before (peer review, 21 Dec):
- Interest/hook: 4, 3, 2, 3, 1, 3.
- Improvement vs v1: 3, 3, 2, 3, 1, 3.

Evidence for the scores:
- **Hooks:**
  - "Every pod is green… not one order has reached finance."
  - "The call came back green… for a month nobody noticed the three."
  - "One API key. Created four years ago. Never expires."
  - "The twelfth logged in with a password in the web address."
  
  All of them land within 5 s, with no title read-out. Ep04 is the weakest topic, but the 20→34 opener and the change-notice test carry it.
- **Would a Maximo integration lead keep watching?** Yes, for video01, ep03 and ep05: concrete requests, headers, failure cases and tests that a lead can't get from IBM's slide-led videos. Ep02 and ep04 have long list passages, at 4 and 4.5 respectively (ep02 Part 3 is about 460 words with only steps changing; ep04 Part 2 is the fields list). The new photo and slide scenes break these up visually.
- **Confidentiality:**
  - I grepped for every client, end-client and programme name in the owner's history. There were no hits, only false positives such as "hops" and "rolls".
  - Every case is tagged synthetic.
  - No sector + timeline + system combination points to a past engagement.
- **House style:**
  - No bare "MAS" or "7.6" in titles.
  - "Go-Live" casing is correct.
  - No episode numbers.
  - Bruno Portaluri is credited where MxLoader appears.
  - "Flavio" appears only in bylines and end cards.
  - DB2 and ORACLE are not used in this series.

## Changes made (all in /home/claude/rewrite/integration/)

**Content and accuracy**
1. ep00 scenecues/narration: "the same Friday night" → "Saturday night". The story's own timeline is Saturday 21:12.
2. video01 scenecues/narration/article: status-filter advice corrected. The record stores the site's value, which may be a synonym, so filter on every synonym that maps to the status. The old text said "filter on internal values", which would miss rows. The code comment and the cue title were updated to match.
3. video01: "Kafka with one partition key per record" → "Kafka keyed by record, so each record's messages stay in order". Article wording made precise in the same way.
4. ep02: "retries with a growing pause" / "back-off" → "a pause between attempts". Exponential back-off is not documented for Manage endpoints.
5. ep05 narration: "/maxrest doesn't take API keys" now attributed to community reports. It is unconfirmed by IBM; the article already said so.
6. ep00 and ep04 articles: the inventory SQL used a non-existent endpoint property `QUEUENAME`. Replaced with `DESTJNDINAME`, the JMS destination property.
7. ep03 article: `certPassthroughRoute` is now flagged as community-sourced and not found in IBM's public docs, with an instruction to confirm. The IBM Manage 9.1 what's-new page is cited for the expiry and certificate option.
8. ep00, ep04 and ep05 articles: added The Maximo Guys 9.2 watch-list as a second source for the user-API removals.
9. narration.md regenerated from scenecues.md with the existing `_tools/mknarr.py`. A word-level diff confirms that only the edits above changed the spoken text.

**Scene cues: visual-families addendum (drawn / photo / v1-style slide)**

10. Every scene now carries `family=drawn|photo|slide`.
11. Every photo carries `query=` (stock search) and `fallback=` (drawn illustration).
12. A legend was added under "How to read this file" in each cue file.
13. New `V1 slide` scenes (layout `v1_boxes`, boxes entering one by one, a moving highlight, slide/scale motion) and new real-photo scenes (Ken Burns, no faces or logos) were inserted at sentence boundaries. The spoken text was not changed. Where a cue would otherwise have lost its words, the cue was moved instead (ep02 S28, S30, S36b, S36e; ep03 S15b; ep00 S10).
14. The presenter name-card at 0:05 became a real photo carrying the AI lower third in every episode. The PiP and recap presenter scenes were kept.
15. In video01, two surplus kinetic scenes (S15, S38b) became photo scenes with the same on-screen text. Six kinetic scenes remain.

Result by episode (long-video addendum minimum: 8 photo and 6 slide scenes; no family more than twice in a row):

| Episode | Photo / B-roll | v1-style slides | Drawn | Max same-family run | Pre-gate (`_tools/cuecheck.py`) |
|---|---|---|---|---|---|
| ep00 (trailer) | 9 | 4 | 21 | 2 | PASS (--short) |
| video01 | 15 | 6 | 33 | 2 | PASS |
| ep02 | 13 | 6 | 31 | 2 | PASS |
| ep03 | 12 | 6 | 29 | 2 | PASS |
| ep04 | 14 | 6 | 30 | 2 | PASS |
| ep05 | 10 | 6 | 26 | 2 | PASS |

The edit lists are reproducible: `_tools/alternate.py` plus `_tools/ops/*.py`.

**Version-1 text kept** (`_tools/v1kept.py`): 0% of old paragraphs in every episode except one title match. Sentence near-copies: 0–6%.

## Still needing Flavio (or the engine owner)
1. **Engine: there is no `slide` scene class yet.** `renderer/v3/director.classify` sends unknown kinds to Kinetic. The 34 `V1 slide` scenes will therefore render as kinetic text until someone adds a v1-boxes class (animated boxes, a moving highlight, slide/scale) to renderer/v3/scenes.py. That class would also serve the other series under the addendum.
2. **Runtime sits at the bottom edge.** The long videos run 12:01–12:15 at 150 wpm. If the chosen voice reads faster, as Azure neural voices often do at about 160 wpm, the videos will come in under 12:00. Either set the speaking rate to about 150 wpm, or approve adding about 100 words to ep04 and ep02.
3. **Two claims rest on community sources only:**
   - the 9.2 user-API removals (two community sources);
   - `certPassthroughRoute` (one community source).
   
   Both are hedged. An IBM Support or IBM Docs confirmation would let us drop the hedge.
4. **Before narration:**
   - The presenter voice for Mark must be confirmed (his choice, from options).
   - The challenger voice and card are still placeholders.
   - The real `tools/gate_v3.py` can only run after narration.
5. **Not done here:**
   - No rendering, no narration, no uploads.
   - Stock photos have not been fetched. The queries are in the cues.
