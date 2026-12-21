---
peer_review: PeerReview_AI92_Ep05_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.1 supersedes v2.0; changes listed in the peer-review file; scene plan v3.2 supersedes AI92_Ep05_SceneCues_v3.1.md
clearance: public
title: AI92_Ep05 scene-cue script v3.2 (Visual Standard v3)
source: AI92_Ep05_Script_v2.1.md (Drive folder PeerReview_Ada_AI92_EVO_v1), narration identical word for word (validated)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
---

# Scenario: Getting Maximo 7.6.1.2 Pump Data Ready for Condition Insight

**Episode:** AI92_Ep05. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080.

## How to read this file

- Spoken text is unchanged from the source. Labels: `NARRATION` = presenter voice-over; `ADA` lines keep the label `ADA`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph or sentence may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step on the next word (for R01 sources, steps fire on the SCREEN anchor phrases). `brief` keeps the source's ON SCREEN / SCREEN content (its labels are the on-screen text); "Derived from narration" marks scenes added because the source had no visual there. `est` = estimated time at 145 words a minute plus reading holds.
- **v3.1:** scenes with `upgraded_v3.1=yes` replace the v3.0 placeholder scenes that were marked "Derived from narration". Their fields (nodes, edges, columns, rows, payload, code, milestones, items) are the on-screen content. Figures in them are either spoken in the script or labelled synthetic or illustrative on screen; names in payloads are fictional.
- Numbers on counters and charts are only figures spoken in the script or its synthetic scenarios, labelled "illustrative" on screen. No new figures are invented.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card.

---

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="The question nobody could answer" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | broll="Full-bleed B-roll: industrial pump and pipework, slow pan" | kw="industrial water pump; pump station pipes" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:04.1 (4 s)"]]

**NARRATION:** Maximo Application Suite nine point two and A I.
[[TS title_slide | id=S02 | text="Scenario: Getting Maximo 7.6.1.2 Pump Data Ready for Condition Insight" | brief="House-style title slide. Series banner: 'Maximo Application Suite 9.2 and AI'. Title: 'Scenario: Getting Maximo 7.6.1.2 Pump Data Ready for Condition Insight'. Board in the London room shows the SCAITECHS logo and the topic title. Label: 'Illustrative scenario. Synthetic data.'" | beats=1.2;2.4 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:04.1-0:07.4 (3 s)"]]
Today: getting Maximo seven point six point one
[[KT kinetic | id=S03 | text="The question nobody could answer" | beats=1.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:07.4-0:10.7 (3 s)"]]
point two pump data ready for Condition Insight.

---

## 1. The question nobody could answer

[[CW chapter_wipe | id=S04 | text="Chapter 1 - The question nobody could answer" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:10.7-0:11.3 (1 s)"]]

[[T02 presenter | id=S05 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing close to her desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | keywords="Today's story is invented for teaching...; Forty thousand assets on Maximo seven..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:11.3-0:35.3 (24 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
Today's story is invented for teaching:
[[+ step=3]]
a fictional water utility we call Demo Water.
[[+ step=4]]
Forty thousand assets on Maximo seven point six point
[[+ step=5]]
one point two, an upgrade to Maximo Application Suite
[[+ step=6]]
nine point two within eighteen months,
[[+ step=7]]
and a clear wish to use Condition Insight on
[[+ step=8]]
its pumps soon after go-live.

[[PH photo | id=S06 | text="DEMO Water (fictional). 40,000 assets. Upgrade in 18 months. Target: pumps." | brief="Scenario card: 'DEMO Water (fictional). 40,000 assets. Upgrade in 18 months. Target: pumps.' Then a speech bubble." | items="DEMO Water (fictional). 40,000 assets. Upgrade in 18 months. Target: pumps." | tag="Synthetic example" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:35.3-0:57.2 (22 s)"]]

**NARRATION:** The asset management lead asks one simple question.
[[+ step=2]]
If we switched Condition Insight on tomorrow, would it tell us anything useful about our pumps?
[[+ step=3]]
Nobody can answer with confidence.
Meters are read differently at each site.
Failure codes are patchy.
[[+ step=4]]
Inspections are free text.
And the hierarchy was built site by site.

[[T15 challenger | id=S07 | text="Isn't that exactly what the AI is for? Doesn't it cope with..." | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:57.2-1:03.4 (6 s)"]]

**[FRENCH CHALLENGER]:** Isn't that exactly what the AI is for?
Doesn't it cope with messy data?

[[T02 presenter | id=S08 | text="It reads what you give it." | slot=[ADA ON SCREEN] | layout=full frame | keywords="If the readings are stale and...; The good news is that most..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="1:03.4-1:22.0 (19 s)"]]

**ADA:** It reads what you give it.
If the readings are stale and the failures are uncoded,
[[+ step=2]]
it has less to read, and its advice gets weaker.
[[+ step=3]]
The good news is that most of this can be fixed on the old system, before the upgrade.

---

## 2. What IBM says Condition Insight reads

[[CW chapter_wipe | id=S09 | text="Chapter 2 - What IBM says Condition Insight reads" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:22.0-1:22.6 (1 s)"]]

[[T13 checklist | id=S10 | text="Announcement, 5 December 2025" | brief="Two IBM source cards with dates: 'Announcement, 5 December 2025' and 'Maximo Application Suite 9.2 announcement, 25 June 2026'. Input icons appear one by one: work orders, meter readings, time series, inspections, FMEA, reliability strategies, alerts." | items="Announcement, 5 December 2025; Maximo Application Suite 9.2 announcement, 25 June 2026" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="1:22.6-1:48.3 (26 s)"]]

**NARRATION:** Let's stick to what IBM has published.
[[+ step=2 | text="Maximo Application Suite 9.2 announcement, 25 June 2026"]]
IBM introduced Maximo Condition Insight in December twenty twenty-five, as an agentic A I capability within Maximo Asset Performance Management,
[[+ step=3]]
powered by watsonx.
It evaluates work orders, meter readings, time-series data, metrics, alerts and F M E A data.
[[+ step=4]]
In the nine point two announcement, IBM adds inspections and reliability strategies to that list.

[[T09 chart | id=S11 | text="Plain-language condition summary" | brief="Output panel: 'Plain-language condition summary', 'Emerging trends', 'Recommended actions mapped to failure modes'." | items="Plain-language condition summary; Emerging trends; Recommended actions mapped to failure modes" | illustrative=true | motion="bars grow from baseline / line draws left to right; highlight moves to the key mark; takeaway title types in" | est="1:48.3-1:58.2 (10 s)"]]

**NARRATION:** What comes out is a plain-language explanation of condition, the trends behind it,
[[+ step=2 | text="Emerging trends"]]
and a recommended action, mapped from condition to failure modes.
[[PH photo | id=X01 | text="What IBM says Condition Insight reads" | photo="Full-bleed: industrial pump and pipework, slow pan" | kw="industrial water pump; pump station pipes" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:58.2-2:04.8 (7 s)"]]
IBM also says the A I will soon be able to create or update work orders.
[[T09 chart | id=X02 | brief="previous visual returns and continues building" | motion="bars grow from baseline / line draws left to right; highlight moves to the key mark; takeaway title types in" | est="2:04.8-2:08.1 (3 s)"]]
Treat that as direction, not as a date.

[[T05 migration_path | id=S12 | text="To confirm for your release" | brief="Amber label: 'To confirm for your release' next to three items: licence entitlement, AI Service template mapping, inspection data path." | items="To confirm for your release" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="2:08.1-2:23.0 (15 s)"]]

**NARRATION:** Three things we couldn't confirm from public material: how it's licensed in your agreement,
[[+ step=2]]
which A I Service components it uses, and exactly how it reads inspection results.
[[+ step=3]]
Ask I B M for your release.

[[T15 challenger | id=S13 | text="So the inputs are just the things we already record?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:23.0-2:27.6 (5 s)"]]

**[SPANISH CHALLENGER]:** So the inputs are just the things we already record?

[[T02 presenter | id=S14 | text="Exactly." | slot=[ADA ON SCREEN] | layout=full frame | keywords="And that's the point.; The inputs are the records your..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="2:27.6-2:35.4 (8 s)"]]

**ADA:** Exactly.
And that's the point.
The inputs are the records your planners and engineers already create every day.

---

## 3. Where that data lives in Maximo 7.6.1.2

[[CW chapter_wipe | id=S15 | text="Chapter 3 - Where that data lives in Maximo 7.6.1.2" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:35.4-2:36.0 (1 s)"]]

[[T07 comparison | id=S16 | text="Work history → WORKORDER, FAILUREREPORT" | brief="Mapping table animates row by row: 'Work history → WORKORDER, FAILUREREPORT', 'Continuous meters → ASSETMETER, METERREADING', 'Gauge readings → MEASUREPOINT, MEASUREMENT', 'Hierarchy → LOCANCESTOR, CLASSANCESTOR', 'FMEA → usually spreadsheets'." | items="Work history → WORKORDER, FAILUREREPORT; Continuous meters → ASSETMETER, METERREADING; Gauge readings → MEASUREPOINT, MEASUREMENT; Hierarchy → LOCANCESTOR, CLASSANCESTOR; FMEA → usually spreadsheets" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="2:36.0-3:01.5 (25 s)"]]

**NARRATION:** Now map each input to the tables you already have.
[[+ step=2 | text="Continuous meters → ASSETMETER, METERREADING"]]
Work history sits in the work order table, with problem, cause and remedy in the failure report table.
[[+ step=3 | text="Gauge readings → MEASUREPOINT, MEASUREMENT"]]
Run-hour meters are continuous meters, read into the meter reading table.
[[+ step=4 | text="Hierarchy → LOCANCESTOR, CLASSANCESTOR"]]
Vibration and motor current are usually gauge meters, and those readings live somewhere else entirely: the measurement table.

[[T04 architecture | id=S17 | text="Gauge readings are NOT in METERREADING." | brief="Highlight: 'Gauge readings are NOT in METERREADING.'" | items="Gauge readings are NOT in METERREADING." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="3:01.5-3:11.0 (10 s)"]]

**NARRATION:** That detail matters.
[[+ step=2]]
Many profiling scripts count only meter readings, and conclude that a site with years of vibration data has none.

[[T05 migration_path | id=S18 | text="Animated pump moving from position A to..." | brief="Animated pump moving from position A to position B; the meter icon travels with the pump." | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="3:11.0-3:18.0 (7 s)"]]

**NARRATION:** One more behaviour.
A continuous meter on a rotating pump follows the pump when it moves.
[[PH photo | id=X03 | text="Where that data lives in Maximo 7.6.1.2" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:18.0-3:20.9 (3 s)"]]
That's right for the pump's own wear.
[[T05 migration_path | id=X04 | brief="previous visual returns and continues building" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="3:20.9-3:30.4 (10 s)"]]
But if your question is about the duty position, you'll need location meters,
[[+ step=4]]
or a clear rule for reading history across a swap.

[[T15 challenger | id=S19 | text="And FMEA data? We don't hold that in Maximo..." | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="3:30.4-3:36.6 (6 s)"]]

**[FRENCH CHALLENGER]:** And F M E A data?
We don't hold that in Maximo at all.

[[T03 pip | id=S20 | text="Most organisations don't." | main="answer keywords build beside the presenter" | keywords="It sits in spreadsheets.; Plan now how it will map...; That's the next video in this series." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="3:36.6-3:47.8 (11 s)"]]

**NARRATION:** Most organisations don't.
It sits in spreadsheets.
Plan now how it will map into Reliability Strategies after the upgrade.
[[+ step=2]]
That's the next video in this series.

---

## 4. Profiling meters without touching production

[[CW chapter_wipe | id=S21 | text="Chapter 4 - Profiling meters without touching production" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:47.8-3:48.4 (1 s)"]]

[[T04 architecture | id=S22 | text="Five target questions on a clipboard: worsening..." | brief="Five target questions on a clipboard: worsening vibration; repeat failures on one pump; rising motor current; duty and standby both poor; pumps with no condition data." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="3:48.4-4:13.6 (25 s)"]]

**NARRATION:** Demo Water starts with questions, not data.
Five of them.
Which duty pumps show worsening vibration?
[[+ step=2]]
Why has one pump failed three times this year?
What should we do about rising motor current?
[[+ step=3]]
Which stations have both pumps in a pair in poor condition?
[[+ step=4]]
And which pumps have no condition data at all?
Each question names the data it needs.

[[T12 code | id=S23 | text="One scope, used by every query." | brief="Code panel: scope query using CLASSANCESTOR. Caption: 'One scope, used by every query.'" | items="One scope, used by every query." | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="4:13.6-4:23.5 (10 s)"]]

**NARRATION:** Then it fixes the scope once.
[[+ step=2]]
All operating pumps in the pump class, or any child class, found through the class ancestor table.
[[PH photo | id=X05 | text="Profiling meters without touching production" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:23.5-4:28.1 (5 s)"]]
Every query reads that same scope, so the percentages add up.

[[T03 pip | id=S24 | text="Code panel: meter staleness query. Then a..." | brief="Code panel: meter staleness query. Then a three-column table: DB2 `CURRENT TIMESTAMP - 90 DAYS`; ORACLE `SYSDATE - 90`; SQL SERVER `DATEADD(day, -90, GETDATE())`." | illustrative=true | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="4:28.1-4:49.6 (22 s)"]]

**NARRATION:** The queries are read-only, run on a replica, outside the morning peak.
Meter coverage.
Staleness over ninety days.
[[+ step=2]]
Readings per meter per year, because four readings a year is not a trend.
[[+ step=3]]
And units of measure: vibration in two different units is a problem no A I should have to guess.

[[T11 pitfall | id=S25 | text="DB2: never subtract timestamps and compare with a number of days." | brief="Red-bordered warning: 'DB2: never subtract timestamps and compare with a number of days.'" | items="DB2: never subtract timestamps and compare with a number of days." | motion="warning icon shakes once; card flips from red-tinted Pitfall to area-colour Fix" | est="4:49.6-4:54.9 (5 s)"]]

**NARRATION:** On D B two, keep the date arithmetic on the right-hand side:
[[T14 timeline | id=X16 | text="Stale meters: the ninety-day cut-off" | brief="Upgraded v3.1 (built from the script facts): time axis with a cut-off marker at now minus ninety days; meters' last readings drop on as dots; a small code strip shows the right and wrong DB2 predicate" | milestones="Now minus 90 days: cut-off marker; Now: marker on the right; Meter dots left of the cut-off: stale, flagged red; Meter dots right of the cut-off: current, area colour" | code="-- DB2, read-only replica (synthetic)\n-- right: arithmetic on the right-hand side\nWHERE am.lastreadingdate < CURRENT TIMESTAMP - 90 DAYS\n-- wrong: CURRENT TIMESTAMP - am.lastreadingdate > 90  (packed duration, not days)" | highlight="on 'Subtracting two timestamps' the wrong line strikes red and the stale-dot count collapses to almost nothing" | illustrative="Synthetic meters; query is an example" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="4:54.9-5:04.9 (10 s)"]]
last reading earlier than now minus ninety days.
[[+ step=3]]
Subtracting two timestamps gives a packed duration, not days, and the test quietly returns almost nothing.

---

## 5. Failure codes and the hierarchy

[[CW chapter_wipe | id=S26 | text="Chapter 5 - Failure codes and the hierarchy" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:04.9-5:05.5 (1 s)"]]

[[T12 code | id=S27 | text="Code panel: corrective work query with four..." | brief="Code panel: corrective work query with four counters: failure class, problem, cause, remedy." | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="5:05.5-5:26.2 (21 s)"]]

**NARRATION:** Next, failure reporting.
Over three years of closed corrective work on pumps, how many carry a failure class,
[[+ step=2]]
a problem, a cause and a remedy?
Count all four.
[[+ step=3]]
Then count how often the problem code is a catch-all, like other or unknown.
[[+ step=4]]
Those look complete, and tell you nothing.

[[T04 architecture | id=S28 | text="Animated location tree: works, station, wet well..." | brief="Animated location tree: works, station, wet well, pump positions. One pump sits under the wrong branch and flashes." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="5:26.2-5:40.2 (14 s)"]]

**NARRATION:** Then the hierarchy.
Using the loc ancestor table, find pumps with no station anywhere above them.
[[+ step=2]]
Ancestor tables hold every parent of every location, so this works the same on D B two,
[[PH photo | id=X06 | text="Failure codes and the hierarchy" | photo="Full-bleed: server room aisle with blue status lights" | kw="server room aisle; data centre racks" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:40.2-5:44.3 (4 s)"]]
Oracle and sequel server, with no recursive S Q L.

[[T15 challenger | id=S29 | text="What did the numbers actually show?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:44.3-5:47.2 (3 s)"]]

**[SPANISH CHALLENGER]:** What did the numbers actually show?

[[T07 comparison | id=S30 | text="Synthetic figures." | brief="Results table, three columns: DEMO-NORTH, DEMO-SOUTH, DEMO-EAST. Rows highlight as named. Caption: 'Synthetic figures.'" | items="Synthetic figures." | pip=Ada | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="5:47.2-6:04.2 (17 s)"]]

**NARRATION:** Three very different sites.
At Demo North, seventy-eight percent of pumps have a meter,
[[+ step=2]]
and fifty-two percent of corrective work has class and problem codes.
[[+ step=3]]
At Demo South, forty-one percent and twenty-three percent, with nearly half the run-hour meters stale.
[[KT kinetic | id=X15 | text="Failure codes and the hierarchy" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="6:04.2-6:09.6 (5 s)"]]
Demo East sits in between.
One average would have hidden all of that.

---

## 6. Scoring readiness and choosing the pilot

[[CW chapter_wipe | id=S31 | text="Chapter 6 - Scoring readiness and choosing the pilot" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:09.6-6:10.2 (1 s)"]]

[[T02 presenter | id=S32 | text="Numbers only help if they lead..." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada seated at the meeting table; board with logo and topic title in focus behind her." | keywords="So the team turns them into..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="6:10.2-6:22.1 (12 s)"]]

**ADA:** Numbers only help if they lead to a decision.
[[+ step=2]]
So the team turns them into a readiness score, with weights and thresholds agreed before anyone sees the results.

[[T06 matrix | id=S33 | text="Scorecard: six measures with weights 25, 20..." | brief="Scorecard: six measures with weights 25, 20, 25, 10, 10, 10 percent; columns Green, Amber, Red. DEMO-NORTH row fills Amber; DEMO-SOUTH row fills Red." | motion="grid builds row by row; ticks, crosses and warning icons pop per cell with stagger; key column highlights" | est="6:22.1-6:43.7 (22 s)"]]

**NARRATION:** Current continuous meters and full failure reporting carry the most weight, a quarter each.
[[+ step=2]]
Gauge readings, units, hierarchy and structured inspections make up the rest.
Demo North comes out amber, with two greens.
[[+ step=3]]
Demo South is red on four of six.
The decision makes itself: Demo North is the pilot site.
[[PH photo | id=X07 | text="Scoring readiness and choosing the pilot" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:43.7-6:48.6 (5 s)"]]
Demo South waits for wave two, after its meter regime is fixed.

[[T04 architecture | id=S34 | text="3,510 pumps" | brief="Funnel: '3,510 pumps' narrows to 'about 900 critical pumps (criticality 4 and 5)'." | items="3,510 pumps; about 900 critical pumps (criticality 4 and 5)" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="6:48.6-7:03.1 (14 s)"]]

**NARRATION:** And the team doesn't fix every pump.
[[+ step=2 | text="about 900 critical pumps (criticality 4 and 5)"]]
It ranks them by criticality, and cleans only the top two levels: about nine hundred pumps.
[[+ step=3]]
Nine hundred is a project.
Forty thousand assets is a career.

[[T15 challenger | id=S35 | text="Is that scorecard an IBM model?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="7:03.1-7:06.0 (3 s)"]]

**[FRENCH CHALLENGER]:** Is that scorecard an IBM model?

[[T02 presenter | id=S36 | text="No." | slot=[ADA ON SCREEN] | layout=full frame | keywords="It's our method, and the weights...; What matters is agreeing them before..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="7:06.0-7:10.5 (5 s)"]]

**ADA:** No.
It's our method, and the weights are a suggestion.
[[KT kinetic | id=X14 | text="Scoring readiness and choosing the pilot" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:10.5-7:14.6 (4 s)"]]
What matters is agreeing them before the results come in.

---

## 7. Fixing through process, then the pilot

[[CW chapter_wipe | id=S37 | text="Chapter 7 - Fixing through process, then the pilot" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:14.6-7:15.2 (1 s)"]]

[[T07 comparison | id=S38 | text="Clean-up table: issue, fix, owner, evidence. Rows..." | brief="Clean-up table: issue, fix, owner, evidence. Rows: duplicate meters; irregular readings; unit mixture; weak failure reporting; free-text inspections; hierarchy errors." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="7:15.2-7:39.6 (24 s)"]]

**NARRATION:** The clean-up is deliberately ordinary.
Retire duplicate meters and standardise names.
Agree minimum reading frequencies by criticality.
[[+ step=2]]
One unit per quantity.
A simpler pump failure hierarchy, and a short refresher for the supervisors who close work.
[[+ step=3]]
The ten most common free-text checks turned into structured inspection forms for the new system.
[[+ step=4]]
And pumps moved to the right station.

[[T12 code | id=S39 | text="Two icons: a SQL script with a..." | brief="Two icons: a SQL script with a red cross; a Maximo application screen with a green tick and an audit trail." | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="7:39.6-7:45.0 (5 s)"]]

**NARRATION:** Every fix goes through normal, audited Maximo applications.
Never direct database updates.
[[PH photo | id=X08 | text="Fixing through process, then the pilot" | photo="Full-bleed: railway tracks at dusk, no logos" | kw="railway tracks at dusk; bus depot" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:45.0-7:53.3 (8 s)"]]
They bypass business rules, leave no audit trail, and they don't change the habits that create the next bad record.

[[T04 architecture | id=S40 | text="Pilot log template: date, pump, recommendation, response..." | brief="Pilot log template: date, pump, recommendation, response (accept, adjust, reject), reason." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:53.3-8:09.8 (17 s)"]]

**NARRATION:** After the upgrade, the pilot switches on Condition Insight for critical pumps at Demo North only.
[[+ step=2]]
The team asks its five questions every week, and logs each recommendation with the engineer's response:
[[+ step=3]]
accept, adjust or reject, with a reason.

[[T08 metric | id=S41 | text="Illustrative only" | brief="Outcome table, labelled 'Illustrative only': current run-hour meters 61% → 92%; full failure reporting 37% → 74%." | items="Illustrative only" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="8:09.8-8:17.3 (7 s)"]]

**NARRATION:** In our illustrative outcome, critical pumps with a current run-hour meter rise from sixty-one to ninety-two percent,
[[KT kinetic | id=X13 | text="And full failure reporting doubles" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:17.3-8:19.3 (2 s)"]]
and full failure reporting doubles.

---

## 8. Three more ways pump data goes wrong

[[CW chapter_wipe | id=S42 | text="Chapter 8 - Three more ways pump data goes wrong" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:19.3-8:19.9 (1 s)"]]

[[PH photo | id=S43 | text="Fictional" | brief="Three scenario cards, each labelled 'Fictional'. Card one: 'DEMO Drainage: 4,000 readings a year'." | items="Fictional; DEMO Drainage: 4,000 readings a year" | tag="Synthetic example" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:19.9-8:40.2 (20 s)"]]

**NARRATION:** Three more invented cases.
First, a drainage operator with four thousand readings a year on some pumps.
[[+ step=2 | text="DEMO Drainage: 4,000 readings a year"]]
It looks perfect, until you see two interfaces posting the same meter,
[[+ step=3]]
one as a delta and one as a total.
High density isn't good data.
Agree one source per meter.

[[T04 architecture | id=S44 | text="DEMO Heat: 'no condition data'" | brief="Card two: 'DEMO Heat: 'no condition data''." | items="DEMO Heat: 'no condition data'" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="8:40.2-8:52.2 (12 s)"]]

**NARRATION:** Second, a heat network convinced it had no condition data, because a script found nothing in meter readings.
[[+ step=2]]
Its vibration history was in the measurement table all along.

[[T05 migration_path | id=S45 | text="DEMO Fields: the pump that moved" | brief="Card three: 'DEMO Fields: the pump that moved'." | items="DEMO Fields: the pump that moved" | pip=Ada | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="8:52.2-8:57.1 (5 s)"]]

**NARRATION:** Third, an irrigation board that swaps pumps between boreholes every season.
[[KT kinetic | id=X11 | text="Three more ways pump data goes" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:57.1-9:02.1 (5 s)"]]
Run hours follow the pump, but every question is about the borehole.
[[T05 migration_path | id=X12 | brief="previous visual returns and continues building" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="9:02.1-9:08.3 (6 s)"]]
Decide whether each question is about the unit or the position, before you design anything.

[[T15 challenger | id=S46 | text="If I only had time for one check?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:08.3-9:12.0 (4 s)"]]

**[SPANISH CHALLENGER]:** If I only had time for one check?

[[T02 presenter | id=S47 | text="Profile both meter paths before you..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="It's the cheapest mistake to avoid." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="9:12.0-9:19.0 (7 s)"]]

**ADA:** Profile both meter paths before you call a site data-poor.
It's the cheapest mistake to avoid.

---

## 9. Close and end card

[[CW chapter_wipe | id=S48 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:19.0-9:19.6 (1 s)"]]

[[T13 checklist | id=S49 | text="Start from questions" | brief="Summary slide with five takeaways: 'Start from questions', 'Profile before you promise', 'Let criticality limit the work', 'Fix through process', 'Measure acceptance'." | items="Start from questions; Profile before you promise; Let criticality limit the work; Fix through process; Measure acceptance" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:19.6-9:28.2 (9 s)"]]

**NARRATION:** Five lessons.
Start from questions, not data.
Profile before you promise.
Let criticality limit the work.
[[KT kinetic | id=X09 | text="Fix through process, not scripts" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:28.2-9:30.2 (2 s)"]]
Fix through process, not scripts.
[[T13 checklist | id=X10 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:30.2-9:37.7 (7 s)"]]
And measure acceptance, not just usage: a rejected recommendation tells you exactly where the data still needs work.

[[T12 code | id=S50 | text="Full article with eight profiling queries, DB2, ORACLE and SQL SERVER date..." | brief="Article pointer: 'Full article with eight profiling queries, DB2, ORACLE and SQL SERVER date forms, scorecard and checklist: scaitechs.com, Insights.'" | items="Full article with eight profiling queries, DB2, ORACLE and SQL SERVER date forms, scorecard and checklist: scaitechs.com, Insights." | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="9:37.7-9:58.3 (21 s)"]]

**NARRATION:** The full article has every query from this video, the date forms for D B two,
[[+ step=2]]
Oracle and sequel server, the scorecard and a checklist.
It's on the Sky Tecks website, in Insights.
[[+ step=3]]
Next in the series: Reliability Strategies in nine point two, with location strategies and job plans.

[[EC end_card | id=S51 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', info@scaitechs.com, pointer to the next video 'Reliability Strategies 9.2: Location Strategies and Job Plans'. Disclaimer: 'Indicative information only. The scenario and all figures are synthetic. Validate with IBM documentation for your release and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="9:58.3-10:12.4 (14 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are A I generated.
[[+ step=2]]
The scenario is fictional; always validate with I B M's documentation for your release, and with your own testing.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 40/40 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:12.4 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.5 s (at 9:19.6) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:04.1 3.3 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 11 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 10 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 4 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 4 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 1 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 4 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 6 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 14 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T04 15.0% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 11 (average 13) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 37 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 10:12.0 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 67. Template share of runtime: T04 15.0%, T02 12.1%, PH 12.0%, T07 10.9%, T12 9.4%, T05 7.0%, T13 6.8%, T03 5.1%, T15 4.3%, KT 3.6%, T06 3.5%, EC 2.3%, T09 2.2%, T14 1.6%, T08 1.2%, CW 0.9%, T11 0.9%, T01 0.7%, TS 0.6%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 1 of 1 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.
