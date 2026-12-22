---
title: AI92 pump data readiness for Condition Insight, scene cues v4.0 (Visual Standard v3, engine v3)
clearance: public
source: rewrite 22 Dec 2026 (narration written fresh; narration.md is generated from this file)
presenter: Ada (AI-generated presenter, CAFM/EAM)
author: Flavio Negri
identity: "motif=water ripples and pipe schematics; title_sequence=SQL console boot; chapter_card=pipe-flow wipe; diagram_style=table map (ERD-lite); progress=water level; accent=#0A7BBF water blue; hero=site-by-dimension readiness heatmap built from live query results"
---

# Getting Maximo 7.6.1.x Pump Data Ready for Condition Insight: Eight Queries and a Scorecard

**Series:** Maximo Application Suite 9.2 and AI. **Presenter:** Ada (AI-generated, labelled on screen). **Challenger:** generic viewer-question voice `[CHALLENGER]`.
**Scenario:** Demo Water is synthetic; all figures invented. SQL panels labelled "Illustrative, confirm for your schema". Simulated result grids labelled "Simulated results". No episode numbers on screen.
**Accent:** water blue #0A7BBF; stale amber #E0A100; missing red #C62828; good green #2E7D32.

**Visual families (addendum 22 Dec 01:40):** every scene carries `family=drawn|photo|slide`. drawn = new v3 drawn scenes; photo = real photo or B-roll with slow Ken Burns (stock query in `kw`, drawn `fallback` if no licence-safe asset); slide = version-1-style multi-box slides, now animated (boxes enter one by one, highlight moves, boxes slide or scale). Never more than two scenes in a row from one family; presenter and PiP moments sit over real photos.

---

## 0. Hook

[[T01 hook_burst | id=S01 | layout=hook_console | text="Vibration data: 0 rows" | broll="Drawn plate: dark SQL console; a query runs and returns '0 rows'; behind it, a pump station at dusk" | motion="cursor blinks; '0 rows' prints; then a second query types and 41,000 rows scroll past" | beats=0.6;1.8;3.2;4.4 | sfx=whoosh | family=drawn]]
**NARRATION:** The profiling script said this utility had no vibration data at all.
[[+ step=2 | motion="second query; rows scroll; counter 41,000"]]
It had forty-one thousand readings. They were in a different table, and the script never looked there.
[[PH photo | id=S02 | pip=Ada | layout=photo_pip_intro | lower_third="Ada, AI-generated presenter, SCAITECHS Academy" | text="AI-generated presenter" | photo="Pumping station exterior at dusk" | kw="pumping station dusk" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 105%; Ada name card and AI label slide in over the photo" | family=photo | fallback="Drawn illustration in episode style: AI-generated presenter"]]
**ADA:** I'm Ada, an AI-generated presenter.
[[TS title_slide | id=S03 | layout=title_console | text="Eight queries and a scorecard" | series="Maximo Application Suite 9.2 and AI" | subtitle="Pump data, ready for Condition Insight" | motion="title types into a console, then the console frame dissolves" | beats=0.5;1.5;2.5 | family=drawn]]
Today is hands-on.
[[+ step=2 | motion="subtitle types"]]
Eight read-only queries you can run on Maximo seven point six, before the upgrade, to find out whether Condition Insight would have anything worth reading about your pumps.

---

## 1. What you'll get

[[CW chapter_wipe | id=S04 | chapter=1 | part=1 | text="What you'll get" | hold=0.6 | sfx=whoosh | motion="pipe-flow wipe"]]
[[T13 checklist | id=S05 | layout=roadmap_boxes | text="Six valves" | items="What it reads; Two meter paths; One scope; Gaps in the feed; Codes and hierarchy; Score and fix" | motion="version-1-style boxes slide in one by one; a highlight frame moves box to box as each is named; boxes scale up slightly when lit" | beats=0.8;1.8;2.8;3.8;4.8;5.8 | family=slide]]
**ADA:** Six stops. What Condition Insight reads.
[[+ step=2 | motion="valve 2"]]
The two places meter readings hide.
[[+ step=3 | motion="valve 3"]]
One scope for every query.
[[+ step=4 | motion="valve 4"]]
How to find silent gaps in a feed.
[[+ step=5 | motion="valve 5"]]
Failure codes and the hierarchy.
[[+ step=6 | motion="valve 6"]]
Then a scorecard, a pilot site, and a clean-up that goes through process, not scripts.

---

## 2. What it reads, and where that lives

[[CW chapter_wipe | id=S06 | chapter=2 | part=2 | text="What it reads, and where that lives" | hold=0.6 | sfx=whoosh]]
[[PH broll | id=S07 | layout=photo_full | text="Demo Water" | broll="Pumping station interior, row of blue pumps, slow dolly, no signage" | kw="pumping station interior pumps; water pumps row industrial" | src="Pexels or Pixabay video" | motion="slow dolly" | lower_third="Synthetic example" | family=photo | fallback="Drawn illustration in episode style: Demo Water"]]
**ADA:** Meet Demo Water: forty thousand assets on Maximo seven point six, an upgrade within eighteen months, and a wish to use Condition Insight on its pumps.
[[T11 pitfall | id=S08 | layout=pitfall_flip | text="Status first: feature-channel preview" | fix="Prepare data now; switch on when documented for your release" | motion="amber 'preview' badge shakes; flips to a calendar with no date" | family=slide]]
First, an honest status. IBM's AI Service documentation lists the Condition Insight template as a feature-channel capability: preview on non-production for customer-managed estates. And it processes English only.
[[+ step=2 | motion="'English only' chip"]]
None of that changes today's work. Clean data pays back in reports and health scores whatever happens.
[[T15 challenger | id=S08b | who=[CHALLENGER] | text="Our East region logs in Spanish. Problem?" | motion="card from the right" | family=drawn]]
**[CHALLENGER]:** Half our East region writes its work logs in Spanish. Is that a problem?
[[KT kinetic | id=S08c | layout=kt_plate | text="Codes travel. Text doesn't." | motion="code chips pass a border line; text blocks stop at it" | family=drawn]]
**ADA:** For the free text, yes. For codes, no.
[[+ step=2 | motion="code chips cross the border"]]
Failure codes, meter readings and inspection values are language-neutral, so every structured field you fix works for every site.
[[+ step=3 | motion="text block converts into value chips"]]
That's one more reason to push checks out of free text and into values.
[[PH photo | id=P12 | layout=photo_band | text="Back to the tables" | photo="Pump station control panel with indicator lamps, no labels legible" | kw="pump control panel lamps" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 107%, slow drift" | family=photo | fallback="Drawn illustration in episode style: Back to the tables"]]
**ADA:** With the language question settled, back to the data itself.
[[T04 architecture | id=S09 | layout=arch_tablemap | text="Inputs to Maximo 7.6 tables" | steps="Work history: WORKORDER, FAILUREREPORT; Run hours: ASSETMETER, METERREADING; Vibration, current: MEASUREMENT; Hierarchy: LOCANCESTOR, CLASSANCESTOR; Strategies: (spreadsheets today)" | motion="left column of IBM inputs; right column of table chips; connector lines draw one by one" | beats=0.8;2.0;3.2;4.4;5.6 | family=drawn]]
IBM says Condition Insight reads work orders, meters, time-series data, alerts, failure mode studies, inspections and strategies. Map each one to a table you already have.
[[+ step=2 | motion="WORKORDER and FAILUREREPORT connect"]]
Work history lives in the work order table, and the problem, cause and remedy codes hang off each record in the failure report table.
[[+ step=3 | motion="METERREADING connects"]]
Run-hour meters are continuous meters, read into meter reading.
[[+ step=4 | motion="MEASUREMENT connects, glows amber"]]
But gauge meters, like vibration and motor current, store their readings somewhere else entirely: the measurement table.
[[+ step=5 | motion="strategies chip: dashed, 'spreadsheets'"]]
And failure mode studies usually aren't in Maximo at all. They're in spreadsheets, waiting for Reliability Strategies after the upgrade.

---

## 3. Two meter paths

[[CW chapter_wipe | id=S10 | chapter=3 | part=2 | text="Two meter paths" | hold=0.6 | sfx=whoosh]]
[[T07 comparison | id=S11 | layout=compare_split | text="Where readings land" | cols="Continuous meter; Gauge or characteristic meter" | rows="Run hours, counts / Vibration, current, temperature; METERREADING / MEASUREMENT; Counted by most scripts / Missed by most scripts" | motion="two pipes split from one meter icon; third row flashes red on the right" | beats=1.0;2.5;4.0 | family=slide]]
**ADA:** This is the mistake behind the opening. Most profiling scripts count meter reading, see nothing for vibration, and declare a site data-poor.
[[+ step=2 | motion="right pipe fills"]]
Vibration lives in measurement. Profile both paths before you call anyone's data missing.
[[PH photo | id=S12 | layout=photo_split | text="Duty or standby, the pump moves" | photo="Two identical pumps side by side on a plinth, one with a tag, no brand" | kw="two pumps side by side industrial; duty standby pumps" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; slow pan from one pump to the other" | family=photo | fallback="Drawn illustration in episode style: Duty or standby, the pump moves"]]
One more behaviour. A meter on an asset follows the asset when it moves. For tracking that unit's own wear, that's exactly what you want.
[[+ step=2 | motion="tag moves from one pump to the other"]]
But if your question is about the duty position in a station, you need location meters, or a written rule for reading history across a swap.
[[T15 challenger | id=S13 | who=[CHALLENGER] | text="Doesn't the AI cope with messy data?" | motion="card slides in" | family=drawn]]
**[CHALLENGER]:** Isn't coping with messy data the whole point of AI?
[[PH photo | id=S14 | pip=Ada | layout=photo_pip | text="It reads what you give it" | photo="Pump station pipework painted blue, slow pan" | kw="pump station pipework blue" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; Ada PiP lower right; overlay builds: a funnel: full readings in, explanation out; then the same funnel with half the readings missing, explanation still fluent" | beats=1.0;2.5;3.5 | family=photo | fallback="Drawn illustration in episode style: It reads what you give it"]]
**ADA:** It reads what you give it.
[[+ step=2 | motion="second funnel drains"]]
Give it stale readings and uncoded failures, and it still writes a fluent paragraph, built on less evidence. That's worse than a blank, because people believe it.

---

## 4. One scope, five counts

[[CW chapter_wipe | id=S15 | chapter=4 | part=3 | text="One scope, five counts" | hold=0.6 | sfx=whoosh]]
[[KT kinetic | id=S16 | layout=kt_center | text="Questions first. Then data." | motion="question marks turn into table icons" | family=drawn]]
**ADA:** Demo Water starts with five questions, not data. Which duty pumps are vibrating more each month? What keeps breaking the pump that failed three times this year?
[[+ step=2 | motion="three more question marks"]]
What about rising motor current? Which stations have both pumps in poor condition? And which pumps nobody is measuring at all?
[[T12 code | id=S17 | layout=code_editor | lang=sql | text="Query one: the scope, fixed once" | label="Illustrative, confirm for your schema" | motion="query types; CLASSANCESTOR line highlights blue; result: 3,912 operating pumps" | beats=1.0;2.5;4.0 | family=drawn]]
Then it fixes the scope once. Every operating asset in the pump class, or any child class, found through the class ancestor table.
[[+ step=2 | motion="result count pops"]]
All the later queries start from that one list, so every percentage shares the same denominator. And every query runs read-only, on a replica, outside the morning peak.
[[T13 checklist | id=S18 | layout=check_cards | text="Four meter counts" | items="Coverage: pumps with any condition meter; Staleness: last reading over 90 days; Density: readings per meter per year; Units: one unit per quantity" | motion="cards deal; each fills with a simulated percentage" | sfx=tick | family=slide]]
Four counts on meters. Coverage: what share of pumps has any condition meter at all.
[[+ step=2 | motion="card 2"]]
Staleness: last reading older than ninety days.
[[+ step=3 | motion="card 3"]]
Density: how many readings each meter gets in a year. Four dots on a chart don't make a trend.
[[+ step=4 | motion="card 4"]]
And units. Vibration recorded in two different units is a problem no model should have to guess.
[[T12 code_diff | id=S19 | layout=code_swap | lang=sql | text="The DB2 date trap" | label="Illustrative" | motion="left: CURRENT TIMESTAMP - lastreadingdate > 90 strikes red; right: lastreadingdate < CURRENT TIMESTAMP - 90 DAYS types green" | beats=1.0;2.5;4.0 | family=drawn]]
One trap on DB2. Subtracting two timestamps doesn't give you days. It gives a packed duration, years, months, days and time in one number.
[[+ step=2 | motion="left result: 'every meter stale'"]]
So "now minus last reading, greater than ninety" treats a reading from two minutes ago as older than ninety, and every meter looks stale.
[[+ step=3 | motion="right side green"]]
Keep the arithmetic on one side: last reading earlier than now, minus ninety days. The article has the ORACLE and SQL SERVER forms.

---

## 5. Gaps in the feed

[[CW chapter_wipe | id=S20 | chapter=5 | part=4 | text="Gaps in the feed" | hold=0.6 | sfx=whoosh]]
[[T09 chart | id=S21 | layout=chart_timeline | text="Readings per week, one station" | motion="bar chart of weekly readings draws; a nine-week hole appears; a 'gateway replaced' marker drops at its start" | illustrative=true | beats=1.0;2.5;4.0 | family=drawn]]
**ADA:** A meter can look fine on staleness and still have holes. Here's a station whose readings stopped for nine weeks after a gateway was replaced, then resumed.
[[+ step=2 | motion="hole highlighted red"]]
The last reading is recent, so staleness says green. But any trend across those nine weeks is fiction.
[[PH photo | id=P13 | layout=photo_band | text="Hunting the holes" | photo="Industrial gateway box with blinking status lights on a wall" | kw="industrial iot gateway lights" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 107%, slow drift" | family=photo | fallback="Drawn illustration in episode style: Hunting the holes"]]
**ADA:** So how do you find holes like that across thousands of meters?
[[T12 code | id=S22 | layout=code_editor | lang=sql | text="Query six: find the holes" | label="Illustrative, confirm for your schema" | motion="LAG window function highlights; result grid lists meters with gaps over 30 days" | beats=1.0;2.5;4.0 | family=drawn]]
Query six finds them. For each meter, compare every reading's date with the one before it, using a window function,
[[+ step=2 | motion="gap rows highlight"]]
and list gaps longer than thirty days. Then sort by station, because gaps usually cluster where one gateway serves a whole site.
[[+ step=3 | motion="result grid: 214 meters with gaps"]]
It works the same on DB2, ORACLE and SQL SERVER, apart from the date difference.
[[KT kinetic | id=S23 | layout=kt_plate | text="Dense isn't good." | motion="words punch; double-counter icon" | family=drawn]]
And watch the opposite problem. Some pumps show four thousand readings a year. It looks perfect,
[[PH photo | id=S24 | layout=photo_frame | text="Two interfaces, one meter" | photo="Two network cables plugged into adjacent ports on a small industrial gateway box" | kw="industrial gateway cables; iot gateway ports" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 108%" | family=photo | fallback="Drawn illustration in episode style: Two interfaces, one meter"]]
until you notice two separate interfaces writing to the same meter, one sending increments and the other sending the running total. Agree one source per meter, and retire the other.

---

## 6. Failure codes and the hierarchy

[[CW chapter_wipe | id=S25 | chapter=6 | part=5 | text="Failure codes and the hierarchy" | hold=0.6 | sfx=whoosh]]
[[T09 chart | id=S26 | layout=chart_duo | text="Closed corrective work on pumps, three years" | motion="stacked bars per site: class only, plus problem, plus cause, plus remedy; a 'catch-all' slice flashes grey" | illustrative=true | beats=1.0;2.5;4.0 | family=drawn]]
**ADA:** Now the repair history. Take three years of completed breakdown work on pumps. What share has a failure class, a problem, a cause and a remedy, all four?
[[+ step=2 | motion="catch-all slice: 'OTHER', 'UNKNOWN'"]]
Then check how many of those use a problem code like other or unknown. Those look complete and tell you nothing.
[[+ step=3 | motion="real-coded share shrinks"]]
At Demo Water, about one in six fully coded records used a catch-all. Take those out and the real figure drops.
[[T04 architecture | id=S27 | layout=arch_tree | text="Pumps with no station above them" | steps="Region; Network; Station; Pump" | motion="location tree builds top-down; eighty-seven pump leaves float loose with no station parent and turn red" | beats=1.0;2.0;3.0;4.0 | family=drawn]]
Then the hierarchy. The location ancestor table lets you list every pump that has no station at any level above it. 
[[+ step=2 | motion="top-level location blinks"]]
On most estates these are pumps created in a hurry during a project, parked at a top-level location, and never moved.
[[+ step=3 | motion="loose leaves turn red: 87"]]
The ancestor tables hold every parent of every location, so this needs no recursive SQL, and it runs the same on all three databases.
[[+ step=4 | motion="loose leaves snap under stations"]]
At Demo Water, eighty-seven pumps had no station above them. Condition Insight can't compare duty and standby if it can't tell they share a station.

---

## 6B. The two inputs you'll have to build

[[CW chapter_wipe | id=S27b | chapter=6B | part=5 | text="The two inputs you'll have to build" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S27c | layout=photo_full | text="Inspections in free text" | photo="Clipboard with a handwritten pump inspection sheet resting on a pump casing" | kw="inspection clipboard pump; handwritten checklist industrial" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%" | family=photo | fallback="Drawn illustration in episode style: Inspections in free text"]]
**ADA:** Two inputs on IBM's list usually don't exist in a usable form on seven point six. Inspections, and failure mode studies.
[[T04 architecture | id=S27d | layout=arch_pipeline | text="Free text to structured results" | steps="Read 200 work logs; Find the ten most common checks; Define each as a question with a range; Build inspection forms in the new system" | motion="pipeline of four stages; a messy text blob enters, tidy question cards exit" | beats=1.0;2.2;3.4;4.6 | family=drawn]]
For inspections, read two hundred pump work logs and find the checks people actually write about.
[[+ step=2 | motion="stage 2: top ten list"]]
At Demo Water, ten checks covered most of the text: seal leaks, bearing noise, vibration felt by hand, gland temperature, and so on.
[[+ step=3 | motion="stage 3: 'Seal leak: none, drip, stream'"]]
Turn each into a question with a fixed answer, like none, drip or stream.
[[+ step=4 | motion="stage 4: form icon"]]
Then rebuild them as inspection forms in the new system, so every result is a value a model can compare, not a sentence it has to guess at.
[[KT kinetic | id=S27e | layout=kt_center | text="A value, not a sentence." | motion="sentence collapses into a single value chip" | family=drawn]]
A value, not a sentence. That's the whole change.
[[T06 matrix | id=S27f | layout=matrix_fmea | text="Spreadsheet study to strategy" | cols="Spreadsheet column; Reliability Strategies field" | rows="Component / Failure mode component; Mechanism / Mechanism; Cause / Influence; Task and interval / Action and frequency" | motion="rows map left to right with arrows" | beats=1.0;2.0;3.0 | family=slide]]
For failure mode studies, list every spreadsheet that exists, who owns it, and map its columns to the strategy fields you'll use after the upgrade.
[[+ step=2 | motion="arrows complete"]]
Don't load anything yet. Just know what you have, so the strategy work after Go-Live starts from your engineers' knowledge, not from a blank page.

## 7. Score, then choose

[[CW chapter_wipe | id=S28 | chapter=7 | part=6 | text="Score, then choose" | hold=0.6 | sfx=whoosh]]
[[T10 risk_heatmap | id=S29 | layout=heatmap_grid | text="Readiness by site" | motion="3 x 6 grid fills cell by cell from query results; North two greens and four ambers, South mostly red, East amber" | beats=1.0;2.0;3.0;4.0 | family=drawn]]
**ADA:** Numbers help only if they lead to a decision.
[[+ step=1 | motion="grid outline draws"]]
So the team builds a readiness grid, and fixes the weights and the pass marks before a single result is on the table.
[[+ step=2 | motion="weights row: 25, 25, 15, 15, 10, 10"]]
Current continuous meters and full failure reporting carry a quarter each. Gauge readings and hierarchy fifteen percent each. Units and structured inspections ten each.
[[+ step=3 | motion="North row: two greens, four ambers"]]
Demo North lands on amber overall, with two green cells: eighty-one percent of pumps with a current meter, and steady gauge readings. But only forty-nine percent of its repairs are fully coded.
[[+ step=4 | motion="South row: four reds"]]
Demo South shows red in four of the six columns,
[[+ step=5 | motion="South values pop: 38%, 21%"]]
with thirty-eight percent and twenty-one percent. Demo East sits in between. One average across the utility would have hidden all three stories.
[[T15 challenger | id=S30 | who=[CHALLENGER] | text="Is that scorecard an IBM model?" | motion="card from the right" | family=drawn]]
**[CHALLENGER]:** Is that scorecard something IBM provides?
[[PH photo | id=S31 | pip=Ada | layout=photo_pip | text="Our method. Agree weights first." | photo="Reservoir at dawn with a small control building" | kw="reservoir dawn control building" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; Ada PiP lower right; overlay builds: Our method. Agree weights first." | family=photo | fallback="Drawn illustration in episode style: Our method. Agree weights first."]]
**ADA:** No, it's a method we use, and you can change the weights. The rule that matters is fixing them first, so nobody can redraw the goalposts after the scores appear.
[[T08 metric | id=S32 | layout=metric_cards | text="Criticality limits the work" | motion="counter drops: 40,000 assets; 3,912 pumps; 860 critical pumps at the pilot site" | beats=0.8;2.0;3.2 | sfx=tick | family=drawn]]
After that, nobody argues. Demo North hosts the pilot, and Demo South joins in wave two, once its meters are read properly.
[[+ step=2 | motion="860 glows"]]

[[+ step=3 | motion="ranking bars sort by criticality"]]
And the team doesn't clean every pump. It ranks by criticality and cleans the top two levels: eight hundred and sixty pumps. 
[[+ step=4 | motion="'project' vs 'career' captions"]]
Eight hundred and sixty is a project. Forty thousand assets is a career.

---

## 8. Fix through process

[[CW chapter_wipe | id=S33 | chapter=8 | part=7 | text="Fix through process" | hold=0.6 | sfx=whoosh]]
[[KT kinetic | id=S34 | layout=kt_block | text="No direct database updates." | motion="SQL UPDATE icon crossed out red" | family=drawn]]
**ADA:** The clean-up is deliberately ordinary, and it goes through Maximo's own applications.
[[+ step=2 | motion="red cross pulses"]]
Never direct database updates. They bypass business rules, leave no audit trail, and don't change the habits that made the bad records.
[[T13 checklist | id=S35 | layout=check_ring | text="Six fixes" | items="Retire duplicate meters; Minimum reading frequency by criticality; One unit per quantity; A shorter pump failure hierarchy; Top ten free-text checks become inspection forms; Pumps moved to the right station" | motion="ring fills as items tick" | sfx=tick | family=slide]]
Retire duplicate meters. Agree a minimum reading frequency by criticality. One unit per quantity.
[[+ step=2 | motion="items 4-6 tick"]]
A shorter pump failure hierarchy, with a ten-minute refresher for the supervisors who close work.
[[+ step=3 | motion="free-text icon becomes a form icon"]]
The ten most common free-text checks rebuilt as structured inspection forms for the new system. And pumps moved to the right station.
[[PH photo | id=S36 | layout=photo_band | text="Accept, adjust, reject" | photo="Engineer's hand writing on a tablet beside a pump, screen blurred" | kw="engineer writing tablet pump; maintenance tablet signature" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | family=photo | fallback="Drawn illustration in episode style: Accept, adjust, reject"]]
Once the upgrade is live, the pilot team repeats its five questions weekly,
[[+ step=2 | motion="response log rows"]]
and records what the engineer did with each recommendation: accepted it, changed it, or turned it down, and why.
[[+ step=3 | motion="three response chips stack into a weekly bar"]]
Measure acceptance, not usage. A rejected recommendation with a reason, like "meter stale", points straight back at the data work you still owe.
[[T09 chart | id=S37 | layout=chart_stack | text="Illustrative outcome, critical pumps at Demo North" | motion="paired bars: current run-hour meter 81% to 96%; fully coded 49% to 83%; pumps with a station above them 97% to 100%" | illustrative=true | beats=1.0;2.0;3.0 | family=drawn]]
In our illustrative result, the share of critical pumps with an up-to-date run-hour reading climbs from eighty-one to ninety-six percent.
[[+ step=2 | motion="bar 2"]]
Fully coded corrective work rises from forty-nine to eighty-three percent.
[[+ step=3 | motion="bar 3"]]
And every pilot pump finally has a station above it.

---

## 8B. Run it in a week

[[CW chapter_wipe | id=S37b | chapter=8B | part=7 | text="Run it in a week" | hold=0.6 | sfx=whoosh]]
[[KT kinetic | id=S37c | layout=kt_stack | text="Five days. Read only." | motion="five day tiles flip" | family=drawn]]
**ADA:** All of this fits in a week, and none of it touches production.
[[PH photo | id=P14 | layout=photo_band | text="A week on a replica" | photo="Calendar and coffee on an analyst's desk, monitor glow, morning" | kw="desk calendar coffee monitor morning" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 107%, slow drift" | family=photo | fallback="Drawn illustration in episode style: A week on a replica"]]
**ADA:** Here's how the week runs.
[[T05 migration_path | id=S37d | layout=lanes | text="The profiling week" | steps="Monday: scope and five questions; Tuesday: both meter paths; Wednesday: gaps and units; Thursday: codes and hierarchy; Friday: scorecard and pilot choice" | motion="five-day lane draws; each day drops a result card" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
Monday, agree the five questions and fix the scope, and send the scope query to everyone who will read the results, so nobody argues later about which pumps were counted.
[[+ step=2 | motion="Tuesday card"]]
Tuesday, profile both meter paths.
[[+ step=3 | motion="Wednesday card"]]
Wednesday, gaps, density and units.
[[+ step=4 | motion="Thursday card"]]
Thursday, failure codes and the hierarchy.
[[+ step=5 | motion="Friday card: heatmap thumbnail"]]
Friday, the scorecard, and a pilot site everyone has agreed to before lunch.
[[PH photo | id=S37e | layout=photo_split | text="One replica, one analyst" | photo="Single analyst at a laptop with a database diagram on a second screen, evening office, face not visible" | kw="analyst laptop database diagram; data analyst evening office" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | family=photo | fallback="Drawn illustration in episode style: One replica, one analyst"]]
One analyst and a reporting replica are enough.
[[+ step=2 | motion="calendar invite icon pops"]]
The expensive part isn't the queries. It's the meeting where a site manager sees a red row for the first time.
[[+ step=3 | motion="red row with the query beside it"]]
So book that meeting early, and bring the query, not just the colour. 
[[+ step=4 | motion="list of named pumps scrolls"]]
A manager can argue with a colour. It's much harder to argue with a list of eighty-seven named pumps.

## 9. Recap and next

[[CW chapter_wipe | id=S38 | chapter=9 | part=7 | text="Recap" | hold=0.6 | sfx=whoosh]]
[[T13 checklist | id=S39 | layout=recap_cards | text="Five habits" | items="Profile both meter paths; One scope for every query; Look for holes, not just staleness; Agree weights before results; Fix through process" | motion="cards flow in like water filling a tank" | sfx=tick | family=slide]]
**ADA:** Five habits to keep. Check both meter tables before you label any site as having no data. One scope for every query.
[[+ step=2 | motion="cards 3-4"]]
Look for holes in the feed, not just stale last readings. Agree weights before you see results.
[[+ step=3 | motion="card 5"]]
And fix through process, never through scripts against the database.
[[+ step=4 | motion="moving van icon carries data blocks as they are"]]
The upgrade will carry your data across exactly as it is, so the best time to fix it is before the move.
[[T03 pip | id=S40 | pip=Ada | layout=pip_left | main="teaser tile: a pump icon exploding into 119 small failure-mode tiles; four tiles stay lit" | text="Next: 119 failure modes. Which four matter?" | motion="tiles scatter; four remain" | beats=1.0;2.0;3.0 | family=drawn]]
Next, those spreadsheet failure mode studies finally get a home.
[[+ step=2 | motion="four tiles pulse"]]
 Reliability Strategies in nine point two: one pump with a hundred and nineteen failure modes, and how to decide which four matter.
[[+ step=3 | motion="website card"]]
All eight queries, with the date forms for every database, are in the guide on the Sky Tecks website.

[[EC end_card | id=S41 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com" | pointers="Next: Reliability Strategies in Maximo Application Suite 9.2; Guide on scaitechs.com" | disclaimer="General information only. Demo Water and all figures are synthetic. SQL is illustrative: confirm for your schema and run read-only on a replica. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | motion="end card staggers in" | family=drawn]]
**NARRATION:** Thanks for watching. Always validate with IBM's documentation for your release, and test every query on a copy first.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S17:
    code: |
      -- Query 1: operating pumps in the PUMP class or any child class
      SELECT a.siteid, COUNT(*) AS pumps
      FROM   asset a
      WHERE  a.status = 'OPERATING'
      AND    a.classstructureid IN (
               SELECT ca.classstructureid FROM classancestor ca
               WHERE  ca.ancestorclassid = 'PUMP')
      GROUP BY a.siteid;
  S19:
    wrong: "WHERE CURRENT TIMESTAMP - m.lastreadingdate > 90   -- DB2: packed duration, not days"
    right: "WHERE m.lastreadingdate < CURRENT TIMESTAMP - 90 DAYS"
  S21:
    series: [{name: "readings per week", values: [168, 170, 166, 171, 0, 0, 0, 0, 0, 0, 0, 0, 0, 169, 172]}]
    marker: {index: 4, label: "gateway replaced"}
    illustrative: true
  S22:
    code: |
      -- Query 6: gauge gaps over 30 days (DB2; scope filter not shown)
      SELECT assetnum, metername, prev_date, measuredate
      FROM (
        SELECT assetnum, metername, measuredate,
               LAG(measuredate) OVER (PARTITION BY assetnum, siteid, metername
                                      ORDER BY measuredate) AS prev_date
        FROM   measurement
        WHERE  measuredate >= CURRENT TIMESTAMP - 2 YEARS
      ) x
      WHERE prev_date IS NOT NULL
      AND   DAYS(measuredate) - DAYS(prev_date) > 30;
  S29:
    rows: ["Demo North", "Demo East", "Demo South"]
    cols: ["Current continuous meters (25)", "Full failure reporting (25)", "Gauge readings (15)", "Hierarchy (15)", "Units (10)", "Structured inspections (10)"]
    cells:
      - [green, amber, green, amber, amber, amber]
      - [amber, amber, amber, green, red, red]
      - [red, red, red, amber, red, amber]
    illustrative: true
  S32:
    counters: [{label: "assets", value: 40000}, {label: "operating pumps", value: 3912}, {label: "critical pumps, pilot site", value: 860}]
  S37:
    pairs: [{label: "Current run-hour meter %", before: 81, after: 96}, {label: "Fully coded CM %", before: 49, after: 83}, {label: "Pumps with a station above %", before: 97, after: 100}]
    illustrative: true
```
