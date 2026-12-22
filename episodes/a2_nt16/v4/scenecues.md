---
title: a2_nt16 scene-cue script v4.0 (Visual Standard v3 engine format)
episode_key: a2_nt16
clearance: public
author: Flavio Negri
presenter: Mark (AI-generated presenter)
next: "The Mobilisation Toolkit: One Asset's Journey Through Eleven Excel and Word Templates"
identity: "hero diagram = THE DATABASE INTERVIEW (five question cards asked to a database cylinder; each answer arrives as a live result grid); opening = an inherited Maximo as a locked house with a ring of keys; accent SQL-console green #2E9E5B on charcoal #1B1F24"
---

# Ask the Database First: Reading an Inherited Maximo Through MAXOBJECT, MAXATTRIBUTE, MAXRELATIONSHIP, QUERY and ACTION

**Series:** Contract Mobilisation and Data Gathering. **Presenter:** Mark, AI-generated, labelled on screen. **Challenger:** placeholder "Challenger".
**Look:** charcoal #1B1F24 console panels, console green #2E9E5B for results, Maximo blue #1F5FBF headings, amber #E0A100 for findings. Every SQL panel is a live-looking console (typed, executed, grid fills) and carries "Illustrative, confirm for your release". Scenario figures carry "Synthetic example".
**Own identity:** the database interview. Five question cards ("What exists?", "What does each thing hold?", "How is it connected?", "What do people look for?", "What does it do on its own?") are asked one per chapter; the answer is always a result grid, never a bullet list.
**Visual families (addendum 22 Dec 01:40):** every scene cue carries `family=drawn|photo|slide`. Never more than two scenes in a row from one family (chapter wipes, title and end card excluded); at least 8 photo and 6 slide scenes. Photo scenes carry a stock search query (`kw=` or `photo_kw=`, Pexels or Pixabay only (owner decision 22 Dec), no identifiable faces, no third-party logos) and a drawn fallback; slide scenes are version-1-style multi-box slides, animated (boxes enter one by one, highlight moves, boxes slide or scale).

---

## 0. Hook

[[T01 hook_burst | id=S01 | text="Ask the database what it is." | broll="Full-bleed: a ring of old keys on a wooden table beside a closed laptop, low light" | kw="ring of keys table; old keys laptop" | src="Pexels or Pixabay" | motion="push-in; the laptop opens; a console types one line; a counter lands: 211 custom fields" | beats=0.8;1.8;2.8;3.6 | sfx=whoosh | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** You've just inherited a Maximo. Ten years old, three support teams, documentation last updated before anyone can remember. Before you fix anything, before you plan anything, ask the database what it is. Its first answer, in under a second: two hundred and eleven fields that IBM never shipped.
[[TS title_slide | id=S02 | text="Ask the Database First" | subtitle="Reading an inherited Maximo through five metadata tables" | motion="title slides in on a console background; cursor blinks"]]
Nobody had mentioned them.

---

## 0B. Roadmap

[[T02 presenter | id=S03 | slot=[MARK ON SCREEN] | layout=split, Mark left, five question cards right | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="Five questions, five tables" | motion="push-in; AI label" | beats=1.0;2.5 | family=drawn]]
**MARK:** I'm Mark, an AI-generated presenter. Maximo describes itself in its own tables. Five of them answer five questions:
[[T14 timeline | id=S04 | text="The interview" | steps="Ground rules; What exists?; What does each thing hold?; How is it connected?; What do people look for?; What does it do on its own?; The workbook" | motion="line draws; seven milestones pop as question cards" | beats=0.6;1.2;1.8;2.4;3.0;3.6 | family=drawn]]
what exists, what each object holds, how objects connect, what people actually search for, and what the system does on its own. Then we'll put the answers into a gathering workbook and a ten-day plan.

---

## 1. Ground rules

[[CW chapter_wipe | id=S05 | chapter=1 | text="Ground rules" | hold=0.6 | sfx=whoosh]]
[[T13 checklist | id=S06 | text="Before the first query" | items="Read-only account; A copy, if you can get one; Every query saved with its date; Results go in one workbook; Personal data stays out" | motion="items tick; a padlock 'read-only' badge locks on" | sfx=tick | beats=1.5;3.0;4.5;6.0;7.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Five ground rules. A read-only account, never an administrator login. A copy of production if you can get one, because some of these queries scan big tables. Save every query with the date you ran it, so the numbers can be reproduced. Put every result in one workbook. And keep personal data out.
[[KT kinetic | id=S07 | text="Counts and structures. Not names." | motion="a name blurs into an ID" | sfx=tick | family=photo | photo_kw="ring of keys on table" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Counts and structures, not names.
[[PH photo | id=S08 | text="Metadata describes the system" | photo="Full-bleed: an architect's blueprint rolled out on a table, weighted with a mug, close-up" | kw="blueprint table close up; architectural plans" | src="Pexels or Pixabay" | motion="Ken Burns pan right" | beats=4.6;9.3;13.9;18.5;23.1;27.8 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Why metadata first? Because the data tells you what happened, but the metadata tells you what the system was built to do. It also tells you what people tried to make it do, years after it was built, and that's usually where the surprises are. Read the blueprint before you count the bricks. All the column names here are from Maximo 7.6.1, and most are unchanged in Maximo Application Suite 9.2, but check them in Database Configuration on your own release.

---

## 2. What exists?

[[CW chapter_wipe | id=S09 | chapter=2 | text="Question 1: what exists?" | hold=0.6 | sfx=whoosh]]
[[T12 code | id=S10 | text="MAXOBJECT: the object inventory" | lang=sql | motion="console types the query; grid fills: persistent 1,402; views 88; non-persistent 611; user-defined 37" | label="Illustrative, confirm for your release" | beats=1.5;3.0;4.5 | family=drawn]]
**NARRATION:** Question one: what exists? MAXOBJECT has one row per business object. Persistent objects are tables. Some are views. Non-persistent objects live only in memory, behind dialogs. And one flag tells you which ones a person created rather than IBM: the user-defined flag.
[[T08 metric | id=S11 | text="Inherited estate (synthetic)" | motion="counters tick: user-defined objects 37; of which empty 9; largest custom table 4.1 million rows" | sfx=tick | beats=1.0;2.5;4.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
In a synthetic inherited estate: thirty-seven user-defined objects. Nine of them are empty. One custom table holds over four million rows, and nobody in the handover meeting knew what it was for.
[[T11 pitfall | id=S12 | text="Pitfall: COUNT(*) on every table" | fix="Fix: read row counts from the database catalogue" | motion="a progress bar crawls across 1,400 tables; flips to a catalogue view returning in a second" | beats=4.4;8.8;13.2;17.6;22 | family=drawn]]
Don't count rows with a count star on fourteen hundred tables. Read the database catalogue instead: DB2, ORACLE and SQL SERVER all keep row estimates from their statistics. They're only as fresh as the last statistics run, so note the date beside each number. Join them to MAXOBJECT on the entity name, and every table is labelled standard or custom, with its size, in one result.
[[T12 code | id=S13 | text="Pending changes nobody applied" | lang=sql | motion="console types; three rows return from MAXOBJECTCFG with changed flags; they glow amber" | label="Illustrative, confirm for your release" | beats=4.4;8.8;13.2 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Then compare the configuration twin. MAXOBJECTCFG holds what Database Configuration is editing. If any row is flagged as changed, someone started a change and never applied it. Record who and why before anything else, because an upgrade or a migration will trip over it.

---

## 3. What does each thing hold?

[[CW chapter_wipe | id=S14 | chapter=3 | text="Question 2: what does each thing hold?" | hold=0.6 | sfx=whoosh]]
[[KT kinetic | id=S14b | text="Two hundred and eleven. Where?" | motion="the 211 counter from the opening drops in and splits into object tiles" | sfx=tick | family=drawn]]
**NARRATION:** Remember the two hundred and eleven? Here's where they live.
[[T12 code | id=S15 | text="MAXATTRIBUTE: custom fields on standard objects" | lang=sql | motion="console types; grid fills by object: ASSET 48, WORKORDER 41, LOCATIONS 22, PO 19; the opening counter 211 reappears" | label="Illustrative, confirm for your release" | beats=1.5;3.0;4.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Question two: what does each object hold? MAXATTRIBUTE has a row for every attribute, with its type, length, required flag, domain, default and class. Filter on user-defined, and group by object. That's where the two hundred and eleven came from: forty-eight extra fields on assets, forty-one on work orders.
[[T09 chart | id=S16 | text="Custom fields: filled or not? (synthetic)" | motion="bars per custom field group: filled more than 50% of rows 64; filled under 5% 97; never filled 50" | illustrative=true | beats=1.5;3.0;4.5 | family=drawn]]
Now the interesting part. For each custom field, count how many rows actually hold a value. In our synthetic estate, sixty-four are well used, ninety-seven are almost empty, and fifty have never been filled at all. That's a requirements conversation you can have with evidence on the table.
[[KT kinetic | id=S17 | text="Metadata hints at data quality." | motion="a required flag and an empty column collide" | sfx=tick | family=drawn]]
The metadata also hints at data quality.
[[T07 comparison | id=S18 | text="Signals in the metadata" | cols="Signal; What it usually means" | rows="Required with a default / users never really chose the value; Length too short / descriptions cut off; No domain on a coded field / free text pretending to be a code; Same field in three custom objects / a design that grew" | motion="split screen; each signal slides in with its meaning" | beats=4.7;9.4;14.1;18.8;23.6;28.3;33;37.7 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
A required field with a default means users never really chose the value. A coded field with no domain is free text pretending to be a code. A short length on a description means truncated history. Each signal gives you a profiling query to run on the data itself. While you're here, gather the domains too: the value lists, the synonym lists that map site-specific status names to Maximo's internal values, and the table domains that filter one field by another. Synonyms matter most. Two sites can call the same internal status by different names, and every report and integration has to know which is which.

---

## 4. How is it connected?

[[CW chapter_wipe | id=S19 | chapter=4 | text="Question 3: how is it connected?" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S20 | text="MAXRELATIONSHIP: the wiring" | motion="object nodes draw; relationship lines connect them as named; one custom line glows amber; a where-clause label slides onto it" | beats=5.1;10.2;15.3;20.3;25.4;30.5 | family=drawn]]
**NARRATION:** Question three: how is it connected? MAXRELATIONSHIP holds every named relationship: a parent object, a child object, and a where clause. Screens, reports, conditions and scripts all reach related records through these.
[[+ step=2 | text="Custom relationships: where clauses with business rules"]]
Gather them all, then classify each one: standard, standard but modified, or custom. Custom relationships often carry business rules in their where clauses, rules that exist nowhere else. A naming convention helps you spot them, but don't rely on it: compare the list with a clean installation of the same release, and anything that differs is yours.
[[T12 code | id=S21 | text="Reading a where clause" | lang=sql | motion="a relationship clause types in; colons glow; each bind variable links to a parent field; an ORACLE-only function glows red" | label="Illustrative, confirm for your release" | beats=4.5;9.1;13.6;18.1;22.7 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Here's how to read one. The words with a colon in front, like colon siteid, are bind variables: Maximo fills them from the parent record. So this clause means: open work orders on the same site, for the same location, not cancelled. And if the clause uses a database-specific function, like NVL or SYSDATE, flag it now. If a database move is ever on the cards, it'll break.
[[T15 challenger | id=S22 | who=Challenger | text="Couldn't I just read the screens instead of the SQL?" | motion="question card slides in; music dips" | family=drawn]]
**CHALLENGER:** Couldn't I just look at the screens instead of reading SQL?
[[T03 pip | id=S23 | pip=Mark | main="a screen showing a related-records tab with 12 rows; behind it, the relationship where clause that filters out 40 others" | text="The screen shows the result. The clause shows the rule." | motion="Mark picture-in-picture; hidden rows fade in" | beats=1.0;2.5 | family=photo | photo_kw="blueprint on table close up" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**MARK:** The screen shows you the result. The where clause shows you the rule, including the records it quietly leaves out. When users say "the system doesn't show those", this is usually why.

---

## 5. What do people look for?

[[CW chapter_wipe | id=S24 | chapter=5 | text="Question 4: what do people look for?" | hold=0.6 | sfx=whoosh]]
[[T12 code | id=S25 | text="QUERY: saved searches and their owners" | lang=sql | motion="console types; grid of saved queries by application with owner status; rows owned by inactive users turn grey" | label="Illustrative, confirm for your release" | beats=1.5;3.0;4.5 | family=drawn]]
**NARRATION:** Question four: what do people actually look for? The QUERY table holds every saved query: the application, the name, the owner, whether it's public, and the SQL clause itself. It's the closest thing you'll get to a record of what users care about.
[[T09 chart | id=S26 | text="Saved queries (synthetic)" | motion="stacked bar: 1,840 saved queries = public 212 + private active owners 1,093 + owners inactive 535" | illustrative=true | beats=4.7;9.5;14.2;18.9;23.7 | family=drawn]]
Join it to the users table and check each owner's status. In our synthetic estate, eighteen hundred saved queries, and over five hundred belong to people who've left. Those are candidates to archive, but read the public ones first. Sort the public queries by application and read their clauses one by one. It takes an afternoon, and it's the fastest education in how this organisation really works that you'll find anywhere.
[[PH photo | id=S27 | text="Queries are requirements in disguise" | photo="Full-bleed: library card catalogue drawers, one drawer pulled out, warm light" | kw="library card catalogue; index card drawers" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.2;8.5;12.7;17 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Because public queries are requirements in disguise. "Priority one jobs on statutory assets older than seven days" is a business rule somebody needed badly enough to save. If you migrate or redesign, every one of those needs a home: a query, a report, a dashboard, or a decision that it's no longer needed.
[[KT kinetic | id=S27b | text="Default queries shape every screen." | motion="a list screen opens already filtered" | sfx=tick | family=drawn]]
Check the default queries too.
[[PH photo | id=S27c | text="What users see first" | photo="Full-bleed: a person's hands on a laptop showing a blurred list, coffee beside it, no faces" | kw="hands laptop list blurred; office laptop coffee" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.4;8.8;13.2 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
A default query decides what a user sees the moment an application opens. If a team's default hides closed work orders older than a year, their sense of "normal" is shaped by that filter, and so are the complaints you'll hear after any change.

---

## 6. What does it do on its own?

[[CW chapter_wipe | id=S28 | chapter=6 | text="Question 5: what does it do on its own?" | hold=0.6 | sfx=whoosh]]
[[T06 matrix | id=S29 | text="ACTION: the system's verbs" | cols="Action type; Count; Used by" | rows="Set value; Change status; Application action; Custom class; Group of actions" | motion="grid builds; 'Used by' cells link to escalation and workflow icons; unused actions grey out" | beats=1.0;2.0;3.0;4.0;5.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Question five: what does the system do on its own? The ACTION table holds the verbs: set a value, change a status, run an application action, call a custom class, or run a group of other actions. Escalations and workflows call them.
[[KT kinetic | id=S30 | text="Silent changes need an owner." | motion="a status flips by itself; a name tag pins to it" | sfx=tick | family=drawn]]
Each one is a change nobody types.
[[T05 migration_path | id=S31 | text="Who calls the action?" | from="Escalation or workflow" | to="Record change" | steps="Escalation reference point or workflow node; Action or action group; Set value or change status; Record updated, no user typed it" | motion="a chain draws link by link; the last link stamps 'automatic'" | beats=4.4;8.9;13.3;17.8;22.2;26.7;31.1;35.6 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Trace each action back to what calls it: an escalation reference point, a workflow node, or a group. Then forward to what it changes. During a mobilisation, these are the things that surprise a new team: statuses that change overnight, values that rewrite themselves, emails nobody admits to sending. Any action that nothing calls can be listed for retirement. Any action that calls a custom class goes on the customisation register. And look at the communication templates the same way: which escalation or workflow sends each one, to whom, and whether anyone has replied to one in the last year.

---

## 7. Master data at a glance

[[CW chapter_wipe | id=S32 | chapter=7 | text="Master data at a glance" | hold=0.6 | sfx=whoosh]]
[[T09 chart | id=S33 | text="Master data profile (synthetic)" | motion="bars per master object with active vs inactive split: sites 6; locations 18,400; assets 52,300; items 9,800; persons 1,240; job plans 2,150; PMs 6,480" | illustrative=true | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
**NARRATION:** With the five questions answered, take one wide snapshot of the master data: organisations and sites, locations, assets, items, people, crafts, classifications, job plans and preventive maintenance. For each: how many, how many active, and when the newest record was created.
[[T11 pitfall | id=S34 | text="Pitfall: 6,480 PMs, 2,150 job plans" | fix="Fix: count PMs whose job plan or asset is inactive" | motion="a PM counter and a job plan counter; red links appear between active PMs and inactive job plans; flips to fix" | beats=4.6;9.2;13.8 | family=drawn]]
The ratios are as revealing as the counts. Six and a half thousand preventive maintenance records against two thousand job plans might be fine. But if four hundred active PMs point at inactive assets or retired job plans, someone is generating work that nobody can do.
[[PH photo | id=S34b | text="Check the hierarchy" | photo="Full-bleed: family-tree style branching roots of a tree exposed on a riverbank" | kw="tree roots exposed; branching roots" | src="Pexels or Pixabay" | motion="Ken Burns pan down" | beats=3.7;7.4;11.0;14.7 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Check the location hierarchy the same way. Count locations with no parent in any hierarchy, and hierarchies with only one level. Orphaned locations usually mean assets that nobody can find from the top of a site, and reports that silently leave them out of every total.
[[T07 comparison | id=S34c | text="Two more quick checks" | cols="Check; What it tells you" | rows="Open work on decommissioned assets / the status model isn't trusted on the floor; Newest row in each custom table / finished import or abandoned module" | motion="two rows enter one by one; the highlight moves to the row being spoken; a question-mark tag 'handover meeting' stamps on the second" | beats=4.2;8.5;12.7;16.9;21.1;25.4 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Two more quick checks. Compare open work orders with the status of their assets: work raised on decommissioned assets means the status model isn't trusted on the floor. And look at the newest record in every custom table. A table whose newest row is three years old is either finished, like a one-off import, or abandoned, like a module somebody stopped using. Either way, it's a question for the handover meeting, not an assumption.

---

## 8. The workbook and the plan

[[CW chapter_wipe | id=S35 | chapter=8 | text="The workbook and the plan" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S36 | text="The gathering workbook" | motion="workbook tabs slide in one by one: cover; objects; attributes; relationships; queries; actions; master data; findings; each tab fills from a console" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
**NARRATION:** Everything goes into one gathering workbook: a cover tab with the system, release, date and who ran what; one tab per question; a master data tab; and a findings tab where every surprise becomes a numbered line with an owner.
[[T14 timeline | id=S37 | text="Ten days" | steps="Days 1-2: access and ground rules; Days 3-4: objects and attributes; Day 5: relationships; Day 6: queries; Day 7: actions; Day 8: master data; Days 9-10: findings and review" | motion="timeline draws; each day block fills" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
And it fits in ten working days. Two to get access and agree the rules. Two on objects and attributes. A day each for relationships, queries, actions and master data. And two days to write the findings and walk them through with the system owner.
[[T15 challenger | id=S38 | who=Challenger | text="We don't have SQL access. Now what?" | motion="question card slides in from the left" | family=drawn]]
**CHALLENGER:** And if we don't get database access at all?
[[T03 pip | id=S39 | pip=Mark | main="three alternative doors: Database Configuration application; REST API export; a spreadsheet loader in query mode" | text="Three slower doors" | motion="Mark picture-in-picture; doors open one by one" | beats=4;8;12;16 | family=drawn]]
**MARK:** Then use the slower doors. Database Configuration shows objects and attributes on screen. The REST API can export most of these tables, given a user with the right object structure. And a spreadsheet loader in query mode can pull them too. It takes longer, but the questions are the same.

---

## 9. A worked example

[[CW chapter_wipe | id=S40 | chapter=9 | text="A worked example" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S41 | text="Synthetic example: an inherited estate" | photo="Full-bleed: an empty office on a moving day, boxes and a single monitor, morning light" | kw="office moving boxes; empty office monitor" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%; tag Synthetic example" | beats=3.8 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** A synthetic example. A new team takes over the support of an organisation's Maximo, with two weeks of handover.
[[T08 metric | id=S42 | text="Ten days of questions (synthetic)" | motion="counters: custom fields 211, never filled 50; pending config changes 3; saved queries owned by leavers 535; actions with custom classes 8; active PMs on inactive assets 412" | sfx=tick | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
The workbook found two hundred and eleven custom fields, fifty never used; three configuration changes left pending; five hundred and thirty-five queries owned by people who'd left; eight actions calling custom classes nobody had documented; and four hundred and twelve active PMs on inactive assets.
[[KT kinetic | id=S43 | text="Day eleven: evidence, not guesses." | motion="workbook closes; a plan document stamps 'evidence-based'" | sfx=tick | family=drawn]]
On day eleven they had a plan built on evidence.
[[T06 matrix | id=S43b | text="What they did with the findings" | cols="Finding; Action; Result" | rows="50 empty custom fields; 3 pending changes; 535 leavers' queries; 8 custom actions; 412 PMs on inactive assets" | motion="grid builds row by row; each action cell ticks green" | beats=4.3;8.6;12.9;17.1;21.4;25.7 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
The empty fields were hidden, then retired after a quarter with no complaints. The pending changes were applied in a test system first, which showed one would have dropped a column still used by a report. The leavers' queries were archived. The eight custom actions went on the customisation register with owners. And the four hundred and twelve PMs were suspended, which removed about a thousand unworkable work orders a year from the planners' lists.

---

## 10. Close

[[CW chapter_wipe | id=S44 | chapter=10 | text="Close" | hold=0.6 | sfx=whoosh]]
[[T03 pip | id=S45 | pip=Mark | main="the five question cards return, each now holding a small result grid; the workbook sits beneath" | text="Recap: five questions, one workbook" | motion="Mark picture-in-picture; cards flip to answers" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
**MARK:** So. Read-only, on a copy, every query dated. Ask what exists, and label custom tables with real sizes. Find the custom fields, then count whether anyone fills them. Read the where clauses, because they hold rules. Treat public queries as requirements. Trace every action to what calls it. Profile the master data, and put it all in one workbook in ten days.
[[T02 presenter | id=S46 | slot=[MARK ON SCREEN] | layout=full frame, Mark at desk | text="Next: the mobilisation toolkit" | motion="push-in; next card slides in" | beats=1.0;2.5 | family=drawn]]
Next time: the templates that turn all this evidence into a mobilisation, following one asset through eleven of them. Every query from today is in the article on our website.
[[EC end_card | id=S47 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="The Mobilisation Toolkit: One Asset's Journey Through Eleven Excel and Word Templates" | disclaimer="General information only. SQL is illustrative and read-only; confirm for your release. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in; music rises"]]
**NARRATION:** Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S10:
    code: |
      SELECT persistent, userdefined, isview, COUNT(*) AS objects
        FROM maxobject
       GROUP BY persistent, userdefined, isview
       ORDER BY persistent DESC, userdefined DESC;
  S11:
    counters:
      - {label: "User-defined objects", value: 37}
      - {label: "Empty user-defined tables", value: 9}
      - {label: "Largest custom table (rows)", value: "4.1 million"}
  S13:
    code: |
      SELECT objectname, changed
        FROM maxobjectcfg
       WHERE changed <> 'N'
       ORDER BY objectname;
  S15:
    code: |
      SELECT objectname, COUNT(*) AS custom_fields
        FROM maxattribute
       WHERE userdefined = 1 AND persistent = 1
         AND objectname IN (SELECT objectname FROM maxobject WHERE userdefined = 0)
       GROUP BY objectname
       ORDER BY custom_fields DESC;
  S16:
    groups: ["Custom fields"]
    series:
      - {name: "Filled in over 50% of rows", values: [64]}
      - {name: "Filled in under 5%", values: [97]}
      - {name: "Never filled", values: [50]}
  S21:
    code: |
      -- relationship OPENWOSAMELOC on LOCATIONS -> WORKORDER
      siteid = :siteid
      and location = :location
      and historyflag = 0
      and status not in (select value from synonymdomain
                          where domainid = 'WOSTATUS' and maxvalue = 'CAN')
  S25:
    code: |
      SELECT q.app, q.clausename, q.ispublic, q.owner, u.status AS owner_status
        FROM query q
        LEFT JOIN maxuser u ON u.userid = q.owner
       ORDER BY q.ispublic DESC, q.app, q.clausename;
  S26:
    stack: [["Public", 212], ["Private, owner active", 1093], ["Owner inactive", 535]]
  S29:
    columns: ["Action type", "Count", "Used by"]
    rows:
      - ["Set value", 41, "escalations, workflow"]
      - ["Change status", 23, "escalations, workflow"]
      - ["Application action", 12, "workflow"]
      - ["Custom class", 8, "escalations"]
      - ["Group of actions", 6, "escalations"]
  S33:
    bars: [["Sites", 6], ["Locations", 18400], ["Assets", 52300], ["Items", 9800], ["Persons", 1240], ["Job plans", 2150], ["PMs", 6480]]
  S42:
    counters:
      - {label: "Custom fields / never filled", value: "211 / 50"}
      - {label: "Pending configuration changes", value: 3}
      - {label: "Queries owned by leavers", value: 535}
      - {label: "Actions calling custom classes", value: 8}
      - {label: "Active PMs on inactive assets", value: 412}
  S43b:
    columns: ["Finding", "Action", "Result"]
    rows:
      - ["50 empty custom fields", "Hidden, retired after a quarter", "No complaints"]
      - ["3 pending changes", "Applied in test first", "One would have dropped a used column"]
      - ["535 leavers' queries", "Archived", "Cleaner lists"]
      - ["8 custom actions", "Added to the register", "Owners named"]
      - ["412 PMs on inactive assets", "Suspended", "About 1,000 unworkable WOs a year avoided"]
```
