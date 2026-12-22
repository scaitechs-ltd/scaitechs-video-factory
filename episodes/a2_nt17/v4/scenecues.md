---
title: a2_nt17 scene-cue script v4.0 (Visual Standard v3 engine format)
episode_key: a2_nt17
clearance: public
author: Flavio Negri
presenter: Mark (AI-generated presenter)
next: "4,000 Assets by Friday: Loading Maximo Data With MxLoader, the Free Tool by Bruno Portaluri"
identity: "hero diagram = ONE ASSET'S JOURNEY (a single chiller row travels as a glowing token through eleven template tiles laid out like a board game); opening = a chiller tag photographed on a plant room wall; accent spreadsheet green #1E7B45 with Word blue #2B5797 tokens"
---

# The Mobilisation Toolkit: One Asset's Journey Through Eleven Excel and Word Templates

**Series:** Contract Mobilisation and Data Gathering. **Presenter:** Mark, AI-generated, labelled on screen. **Challenger:** placeholder "Challenger".
**Look:** navy #0B1726, spreadsheet green #1E7B45 for Excel templates, document blue #2B5797 for Word templates, amber #E0A100 for data-quality flags. No product logos. Scenario figures carry "Synthetic example".
**Own identity:** the board-game journey. One chiller, "CH-02", travels square by square through eleven templates; each square lights as it lands. The board returns in chapters 3, 5 and the close.
**Visual families (addendum 22 Dec 01:40):** every scene cue carries `family=drawn|photo|slide`. Never more than two scenes in a row from one family (chapter wipes, title and end card excluded); at least 8 photo and 6 slide scenes. Photo scenes carry a stock search query (`kw=` or `photo_kw=`, Pexels or Pixabay only (owner decision 22 Dec), no identifiable faces, no third-party logos) and a drawn fallback; slide scenes are version-1-style multi-box slides, animated (boxes enter one by one, highlight moves, boxes slide or scale).
**Scope note:** this episode is about the templates and how they connect. The 90-day mobilisation process and its gates are covered in a separate episode and are not repeated here.
**MRI non-affiliation line:** spoken in section 0B and on the end card.

---

## 0. Hook

[[T01 hook_burst | id=S01 | text="One chiller. Eleven templates." | broll="Full-bleed: industrial chiller units on a plant room floor, pipes and valves, no logos" | kw="industrial chiller plant room; HVAC chiller pipes" | src="Pexels or Pixabay" | motion="push-in; an asset tag 'CH-02' zooms out of the photo and becomes a glowing token on a board of eleven squares" | beats=0.8;1.8;2.8;3.6 | sfx=whoosh | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** A chiller on a plant room wall. On day one of a new maintenance contract, it's a line in someone else's spreadsheet. By Go-Live, it needs a location, a classification, a planned maintenance schedule, a statutory check, a supplier, a technician and a service level. That's seven templates before it's anything more than a name.
[[TS title_slide | id=S02 | text="The Mobilisation Toolkit" | subtitle="One asset's journey through eleven Excel and Word templates" | motion="title slides in over the board"]]
Let's follow it through the eleven templates it touches.

---

## 0B. Roadmap

[[T02 presenter | id=S03 | slot=[MARK ON SCREEN] | layout=split, Mark left, the board right | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="Templates that connect" | motion="push-in; AI label" | beats=1.0;2.5 | family=drawn]]
**MARK:** I'm Mark, an AI-generated presenter. The examples use a CAFM or EAM system such as Maximo or MRI Evolution; we're independent and not affiliated with IBM or MRI Software. Here's the plan:
[[T14 timeline | id=S04 | text="What you'll get" | steps="Six design rules; The data templates; The control templates; The documents; How they connect; Validate early; A worked journey" | motion="line draws; seven milestones pop" | beats=0.6;1.2;1.8;2.4;3.0;3.6 | family=drawn]]
six design rules every template should follow, the data templates, the control templates, the documents, how they connect, how to validate early, and one asset's full journey with the numbers.

---

## 1. Six design rules

[[CW chapter_wipe | id=S05 | chapter=1 | text="Six design rules" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S06 | text="Templates fail for boring reasons" | photo="Full-bleed: messy desk with several printed spreadsheets and sticky notes, no readable text" | kw="messy desk spreadsheets printouts; paperwork desk" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.5;9.1 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** Mobilisation templates fail for boring reasons. Three versions in three inboxes. Free text where a code should be. A column called "notes" that holds the asset's real location. So before any template, six rules.
[[T13 checklist | id=S07 | text="Every template" | items="One version, one owner, one place; A cover tab that explains itself; Codes from lists, not free text; Capture separate from load; Every row traceable; Colour with one meaning" | motion="items tick as spoken; each gets an icon" | sfx=tick | beats=1.5;3.0;4.5;6.0;7.5;9.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
One version, one owner, one place. A cover tab that says what the template is for, who fills it in, and what "done" means. Codes picked from validated lists, never typed. Capture kept separate from the load format, so people fill in what they know, and a transformation turns it into what the system needs. Every row traceable to its source. And colour with one meaning across every template: amber means "needs checking", red means "blocks the load", nothing else.
[[KT kinetic | id=S08 | text="Capture is not load." | motion="two sheets slide apart with an arrow between them" | sfx=tick | family=drawn]]
Rule four matters most: capture is not load.
[[T07 comparison | id=S09 | text="Capture sheet vs load sheet" | cols="Capture (people); Load (system)" | rows="'Plant room 2, roof' / LOC-B1-RF-PR02; 'Chiller, big' / CLASS HVAC-CHL; 'Yearly, plus gas check' / two PM lines" | motion="split screen; each human description transforms into its coded form" | beats=1.5;3.0;4.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
The engineer on site writes "plant room two, on the roof". The system needs a location code. Keep both: the engineer's words in the capture sheet, the code in the load sheet, and a lookup between them that someone owns. When the system changes, or the next mobilisation uses a different one, only the load sheet changes. The capture sheet, and the people who fill it in, stay the same.

---

## 2. The data templates

[[CW chapter_wipe | id=S10 | chapter=2 | text="The data templates" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S11 | text="Six data templates" | motion="six green tiles drop onto the board as named: sites and locations; assets; PPM schedule; statutory register; suppliers; people and resources" | beats=4.6;9.2;13.7;18.3;22.9;27.5;32;36.6 | family=drawn]]
**NARRATION:** Six data templates carry the asset register and everything that hangs off it. Sites and locations, in a hierarchy: site, building, floor, room. Assets, with a classification, a condition, a criticality and the attributes their class needs. The planned maintenance schedule: which task, how often, by which trade. The statutory register: what the law requires, the last inspection, the certificate, the next due date. Suppliers and subcontractors. And people and resources: trades, skills, rates. Each has a cover tab, a capture tab, a load tab and a checks tab, in the same order, so anyone who has used one can use them all.
[[T11 pitfall | id=S12 | text="Pitfall: the asset sheet with 90 columns" | fix="Fix: core fields for all; class attributes on their own tab" | motion="a sheet scrolls endlessly right; flips to a short core sheet plus class tabs" | beats=4;8;12;16 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
The classic mistake is one asset sheet with ninety columns, because a chiller, a fire door and a lift all need different details. Keep the core fields for every asset on one sheet, and put the class-specific attributes, like refrigerant type and charge for a chiller, on their own tabs.
[[T08 metric | id=S13 | text="Context: State of FM 2026" | motion="counters: software ~70% accurate vs spreadsheets ~60%; 50% partly in spreadsheets; source line 'SFG20, reported April 2026'" | sfx=tick | beats=4.8;9.6;14.4 | family=drawn]]
Why so much care? SFG20's State of Facilities Management survey for twenty twenty-six, reported in April, found that registers kept in dedicated software averaged about seventy percent accuracy, against about sixty for spreadsheets and paper, and half kept at least part of it in spreadsheets. Your templates are where that gap closes, or doesn't.
[[KT kinetic | id=S13b | text="Templates close the ten-point gap." | motion="a 60% counter climbs to 70% as template tiles stack beneath it" | sfx=tick | family=photo | photo_kw="facilities engineer plant room tablet" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
A mobilisation is the one moment when the whole register gets looked at, asset by asset.

---

## 3. The control templates

[[CW chapter_wipe | id=S14 | chapter=3 | text="The control templates" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S15 | text="Five control templates" | motion="three tiles join the board: mobilisation tracker; RAID log; service level matrix; then the reference data workbook and the data quality dashboard snap on" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
**NARRATION:** Then the templates that control the work. A mobilisation tracker: every activity with an owner, a due date and a status. A RAID log: risks, assumptions, issues, dependencies. A service level and priority matrix: what counts as priority one, how fast you must attend, how fast you must fix. A reference data workbook that holds every code list the other templates pick from. And a data quality dashboard that reads all of them.
[[T12 code | id=S16 | text="Three formulas run the dashboard" | lang=excel | motion="formulas type into cells; counts appear; conditional formatting turns two cells amber" | label="Illustrative, adjust to your workbook" | beats=4.5;9;13.5;18.1;22.6;27.1 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
The dashboard needs no software. Count rows where a required field is blank. Count codes that don't exist in the reference workbook. Count assets whose location isn't in the location sheet. Three formulas per template, and the same three numbers every week. Put the dashboard on the screen at the start of every mobilisation meeting. When the numbers are public, the people who own the gaps tend to close them before the next meeting, without anyone having to chase.
[[T15 challenger | id=S17 | who=Challenger | text="Why not load straight into the system and fix it there?" | motion="question card slides in; music dips" | family=drawn]]
**CHALLENGER:** Why bother with spreadsheets? Load into the system and fix it there.
[[T03 pip | id=S18 | pip=Mark | main="a clean load into a system on the left; on the right, a messy load spawns hundreds of work orders on wrong assets" | text="Bad data in a live system makes work" | motion="Mark picture-in-picture; work orders multiply on the right" | beats=1.0;2.5;4.0 | family=photo | photo_kw="chiller plant room industrial" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**MARK:** Because a live system turns bad data into work. Load a chiller into the wrong location with an active schedule, and it starts generating work orders for the wrong building. Fix it in the template, where a mistake costs a keystroke.

---

## 4. The documents

[[CW chapter_wipe | id=S19 | chapter=4 | text="The documents" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S20 | text="Six Word templates" | motion="six blue tiles join the board as named: strategy; survey and handover pack; data request letter; minutes and actions; Go-Live readiness and sign-off; lessons learned" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=drawn]]
**NARRATION:** Six documents complete the kit. The mobilisation strategy: scope, approach, governance, in a dozen pages. The site survey and handover pack, which the surveyors carry. The data request letter, sent to whoever holds the data today. Meeting minutes with numbered actions. The Go-Live readiness checklist with sign-off. And lessons learned, written for the operations team that takes over.
[[PH photo | id=S21 | text="The letter that saves a month" | photo="Full-bleed: envelope and printed letter on a desk with a pen, unreadable text" | kw="letter envelope desk pen; formal letter paper" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.9;9.7;14.6;19.5;24.3 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
The data request letter is the one that saves a month. Send it with the templates attached, so the outgoing holder knows exactly which fields, which format and which date. A vague request gets a vague export, usually late. Give it a reply date, name the secure transfer route, and say what you'll do if a field doesn't exist: leave the column blank, never delete it, so every sheet keeps the same shape.
[[KT kinetic | id=S22 | text="Accept their format. Transform it." | motion="a foreign-shaped block slides through a converter into a template-shaped block" | sfx=tick | family=drawn]]
And accept the source in whatever format it comes. Transform it yourself.
[[T13 checklist | id=S23 | text="Go-Live readiness: blocking items" | items="Zero red flags on load sheets; Statutory register complete for in-scope assets; PPM schedule reviewed by trade leads; Service levels configured and tested; Users trained and accounts live" | motion="items tick; a sign-off box fills" | sfx=tick | beats=1.5;3.0;4.5;6.0;7.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
The readiness checklist should name blocking items, not just tasks: zero red flags on the load sheets, the statutory register complete for every asset in scope, the planned maintenance schedule reviewed by each trade lead, service levels configured and tested, and users trained with live accounts.

---

## 5. How they connect

[[CW chapter_wipe | id=S24 | chapter=5 | text="How they connect" | hold=0.6 | sfx=whoosh]]
[[T05 migration_path | id=S25 | text="CH-02's journey" | from="Outgoing provider's spreadsheet" | to="Live system" | steps="Data request; Survey pack; Location register; Asset capture; Reference codes; PPM schedule; Statutory register; Supplier; People and resources; Service level; Dashboard green" | motion="the CH-02 token moves square by square; each square lights; a counter of squares passed ticks to 11" | beats=6.1;12.2;18.3;24.4;30.5;36.6;42.7 | family=drawn]]
**NARRATION:** Now follow the chiller. It arrives as a row in the outgoing provider's spreadsheet, in reply to the data request letter. The survey pack sends an engineer to find it: it's there, but in plant room two, not plant room one. The location register gets the corrected location. The asset capture sheet gets the nameplate data and a photo reference. The reference workbook supplies its class.
[[+ step=2 | text="Schedule, statutory, supplier, service level"]]
The planned maintenance schedule gives it a quarterly service and an annual one. The statutory register adds its refrigerant leak checks. The supplier register links the specialist contractor. The service level matrix makes it priority two when it fails.
[[+ step=3 | text="Dashboard green; load"]]
The dashboard turns green for its row. And only then does it appear in a load sheet.
[[T06 matrix | id=S26 | text="Every row traceable" | cols="Template; Row ID; Source; Changed by" | rows="Asset capture; Location register; PPM schedule; Statutory register" | motion="grid builds; the same asset key CH-02 lights in every row; the source column shows 'survey 14 Mar' and 'provider export v3'" | beats=1.0;2.0;3.0;4.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Every template carries the same asset key, and every row records where its data came from. When an auditor asks why the location changed, the answer is a survey sheet, not a memory.

---

## 6. Excel mechanics

[[CW chapter_wipe | id=S26b | chapter=6 | text="Excel mechanics" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S26c | text="Plain Excel, used well" | photo="Full-bleed: laptop on an office desk showing a blurred spreadsheet grid, window light" | kw="laptop spreadsheet office desk; excel laptop blurred" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** None of this needs special software. Plain Excel, used well, does it.
[[T13 checklist | id=S26d | text="Five features that do the work" | items="Tables, not ranges; Drop-down lists from the reference workbook; Lookups that flag unknown codes; Power Query to transform capture into load; Protected structure, open cells" | motion="items tick; each shows a tiny animated cell" | sfx=tick | beats=4.8;9.6;14.4;19.2;24;28.8 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Format every sheet as a table, so formulas and lists grow with the data. Feed every coded column from a drop-down list that reads the reference workbook. Use a lookup next to each code that shows a clear flag when the code doesn't exist. Use Power Query to turn the capture sheet into the load sheet, so the transformation is recorded and repeatable instead of done by hand at midnight. And protect the structure, the headers and formulas, while leaving the input cells open.
[[KT kinetic | id=S26e | text="Repeatable beats heroic." | motion="a midnight copy-paste icon is replaced by a refresh button" | sfx=tick | family=drawn]]
Repeatable beats heroic.
[[T11 pitfall | id=S26f | text="Pitfall: dates and leading zeros" | fix="Fix: text format for codes; ISO dates; check in the rehearsal load" | motion="asset code 00412 loses its zeros; a date flips day and month; flips to fix" | beats=4;8;12;16 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
And two traps that bite every mobilisation. Excel strips leading zeros from codes that look like numbers, so asset 00412 becomes 412. And dates typed in one format can be read in another. Format code columns as text, write dates in year-month-day order, and let the rehearsal load prove it.

---

## 7. Validate early

[[CW chapter_wipe | id=S27 | chapter=7 | text="Validate early" | hold=0.6 | sfx=whoosh]]
[[T09 chart | id=S28 | text="Dashboard, week by week (synthetic)" | motion="lines rise over eight weeks: location completeness 62% to 98%; classification 55% to 96%; statutory evidence 71% to 100% for in-scope assets" | illustrative=true | beats=1.0;2.5;4.0;5.5 | family=drawn]]
**NARRATION:** Run the dashboard from week one, not the week before Go-Live. In our synthetic mobilisation, location completeness climbs from sixty-two to ninety-eight percent over eight weeks, classification from fifty-five to ninety-six, and statutory evidence reaches a hundred percent for in-scope assets.
[[KT kinetic | id=S29 | text="Survey to verify, not discover." | motion="a clipboard ticks existing rows instead of writing new ones" | sfx=tick | family=drawn]]
Survey to verify, not to discover from nothing.
[[PH photo | id=S30 | text="Surveyors carry the register" | photo="Full-bleed: technician's gloved hand scanning a tag on a pump with a tablet, no face" | kw="technician scanning asset tag tablet; maintenance inspection tablet" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=3.9;7.8;11.7 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Send surveyors out with the register you already have, pre-filled, so their job is to confirm, correct or add, room by room. A survey that starts from a blank sheet takes much longer and still misses things.
[[T11 pitfall | id=S31 | text="Pitfall: personal data in the people register" | fix="Fix: collect only what the system needs; restrict and delete the rest" | motion="a column of phone numbers blurs; flips to fix" | beats=3.4;6.8;10.2 | family=drawn]]
One caution. The people and resource register holds personal data: names, contact details, sometimes certificates. Collect only what the system needs, restrict who can open it, and delete the working copies after the load.
[[PH photo | id=S31b | text="Complete is not evidenced" | photo="Full-bleed: an open ring binder of inspection certificates on a desk, a hand turning a page, no faces, no logos" | kw="inspection certificate binder desk; compliance documents folder hands" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; a red amber chip lands on a row without a certificate reference, then turns green" | beats=4.3;8.7;13.0;17.3;21.7 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
And make the dashboard honest about evidence, not just completeness. A statutory row with a next due date but no certificate reference is amber, not green. Get the certificate itself, file it under the asset key, and record its reference. When the first audit after Go-Live asks for the lift inspection record of one named asset, the answer should take one search, not one week.

---

## 8. Load in rehearsal

[[CW chapter_wipe | id=S32 | chapter=8 | text="Load in rehearsal" | hold=0.6 | sfx=whoosh]]
[[T14 timeline | id=S33 | text="Load order" | steps="Reference data; Sites and locations; Suppliers and people; Assets; Statutory register; PPM schedule; Service levels" | motion="timeline draws; each load step lights; a rehearsal stamp lands on the first pass" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Load in dependency order: reference data first, then locations, then suppliers and people, then assets, then the statutory register and the planned maintenance schedule, and finally service levels. Always rehearse into a test system first, then compare record counts with the dashboard.
[[T15 challenger | id=S34 | who=Challenger | text="Do we really need a rehearsal for spreadsheets?" | motion="question card slides in from the left" | family=drawn]]
**CHALLENGER:** A full rehearsal, just for spreadsheets?
[[T03 pip | id=S35 | pip=Mark | main="a rehearsal load report: 4,800 asset rows, 37 rejected, grouped by reason; a fixed second pass shows 0" | text="Rehearsal finds what formulas can't" | motion="Mark picture-in-picture; rejected count falls to zero" | beats=4.7;9.5;14.2;19;23.7;28.5 | family=photo | photo_kw="spreadsheet on laptop office" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**MARK:** Yes. The rehearsal finds what formulas can't: a code that exists in your list but not in the system, a date format the loader reads the American way, a classification attribute the system expects but your tab doesn't have. Thirty-seven rejections in rehearsal is good news. Thirty-seven on the Saturday of Go-Live isn't. Run at least two rehearsals: the first to find the rejections, the second to prove the fixes, with the same people and the same load order you'll use for real.

---

## 9. A worked journey

[[CW chapter_wipe | id=S36 | chapter=9 | text="A worked journey" | hold=0.6 | sfx=whoosh]]
[[T08 metric | id=S37 | text="Synthetic mobilisation: 3 sites" | motion="counters: assets received 4,800; found on survey 4,410; added on survey 390; corrected locations 612; PPM lines 9,300; statutory items 1,140" | sfx=tick | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
**NARRATION:** A synthetic three-site mobilisation. Four thousand eight hundred assets arrive in the outgoing spreadsheet. The survey finds four thousand four hundred and ten, adds three hundred and ninety that nobody had listed, and corrects six hundred and twelve locations. The templates produce nine thousand three hundred planned maintenance lines and eleven hundred and forty statutory items.
[[T09 chart | id=S38 | text="Where the asset register changed (synthetic)" | motion="waterfall: received 4,800; not found minus 390; added plus 390; final 4,800; with 612 relocated shown as a side bar" | illustrative=true | beats=1.0;2.0;3.0;4.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Notice the final number happens to match the starting number. That's the trap: if you'd only compared totals, you'd think the register was right. Seven hundred and eighty assets changed underneath, and six hundred and twelve moved room.
[[KT kinetic | id=S39 | text="Same total. Different register." | motion="two equal counters; one flips to reveal different rows" | sfx=tick | family=drawn]]
Same total, different register.
[[PH photo | id=S39b | text="Handover to operations" | photo="Full-bleed: two people's hands passing a folder across a table, no faces" | kw="handing over folder hands; handover documents table" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.3;8.6;12.9;17.1;21.4;25.7 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
That's why rows are traceable. And at handover, the templates don't disappear. The asset capture sheet and the survey photos become the evidence behind the register. The RAID log's open items go to the operations manager by name. The lessons learned document says, in plain words, which templates worked and which the next team should change. A toolkit that improves with every mobilisation is worth far more than one that's rebuilt from scratch each time.

---

## 10. Close

[[CW chapter_wipe | id=S40 | chapter=10 | text="Close" | hold=0.6 | sfx=whoosh]]
[[T03 pip | id=S41 | pip=Mark | main="the board returns; CH-02 sits on the last square; all eleven squares glow green" | text="Recap: six rules, eleven templates, one key" | motion="Mark picture-in-picture; squares glow in sequence" | beats=1.0;2.0;3.0;4.0 | family=drawn]]
**MARK:** So. Six design rules, with capture kept separate from load. Six data templates, five control templates, six documents, all sharing one asset key, and one chiller that touched eleven of them. A data request letter with the templates attached. A dashboard from week one. Surveys that verify. A rehearsal load before the real one.
[[T02 presenter | id=S42 | slot=[MARK ON SCREEN] | layout=full frame, Mark at desk | text="Next: 4,000 assets by Friday" | motion="push-in; next card slides in" | beats=1.0;2.5 | family=drawn]]
Next time: the load itself. Four thousand assets into Maximo by Friday, with a free tool written by Bruno Portaluri. The template structure is in the article on our website.
[[EC end_card | id=S43 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="4,000 Assets by Friday: Loading Maximo Data With MxLoader, the Free Tool by Bruno Portaluri" | disclaimer="General information only. Examples are synthetic. SCAITECHS LTD is not affiliated with IBM or MRI Software, and accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in; music rises"]]
**NARRATION:** Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S07:
    items: ["One version, one owner, one place", "A cover tab that explains itself", "Codes from lists, not free text", "Capture separate from load", "Every row traceable", "Colour with one meaning"]
  S09:
    columns: ["Capture (people)", "Load (system)"]
    rows:
      - ["Plant room 2, roof", "LOC-B1-RF-PR02"]
      - ["Chiller, big", "HVAC-CHL"]
      - ["Yearly, plus gas check", "2 PM lines"]
  S13:
    counters:
      - {label: "Accuracy, software vs spreadsheets", value: "70% vs 60%"}
      - {label: "Register partly in spreadsheets", value: "50%"}
    source: "SFG20 State of FM 2026, Electrical Times, 21 Apr 2026"
  S16:
    code: |
      Blank required:   =COUNTIFS(Assets[Location],"")
      Unknown codes:    =SUMPRODUCT((Assets[Class]<>"")*ISNA(MATCH(Assets[Class],Ref[ClassCode],0)))
      Orphan locations: =SUMPRODUCT((Assets[Location]<>"")*ISNA(MATCH(Assets[Location],Locations[Code],0)))
  S26:
    columns: ["Template", "Row ID", "Source", "Changed by"]
    rows:
      - ["Asset capture", "CH-02", "provider export v3; survey 14 Mar", "surveyor S07"]
      - ["Location register", "LOC-B1-RF-PR02", "survey 14 Mar", "data lead"]
      - ["PPM schedule", "CH-02-Q / CH-02-A", "trade lead review", "HVAC lead"]
      - ["Statutory register", "CH-02-FGAS", "certificate ref", "compliance lead"]
  S28:
    weeks: [1, 2, 3, 4, 5, 6, 7, 8]
    series:
      - {name: "Location completeness %", values: [62, 70, 78, 85, 90, 94, 97, 98]}
      - {name: "Classification %", values: [55, 63, 72, 80, 87, 91, 94, 96]}
      - {name: "Statutory evidence % (in scope)", values: [71, 76, 83, 88, 93, 97, 99, 100]}
  S37:
    counters:
      - {label: "Assets received", value: 4800}
      - {label: "Found on survey", value: 4410}
      - {label: "Added on survey", value: 390}
      - {label: "Locations corrected", value: 612}
      - {label: "PPM lines", value: 9300}
      - {label: "Statutory items", value: 1140}
```
