---
title: a2_nt15 scene-cue script v4.0 (Visual Standard v3 engine format)
episode_key: a2_nt15
clearance: public
author: Flavio Negri
presenter: Mark (AI-generated presenter)
next: "Ask the Database First: Reading an Inherited Maximo Through MAXOBJECT, MAXATTRIBUTE, MAXRELATIONSHIP, QUERY and ACTION"
identity: "hero diagram = FEASIBILITY RADAR (five axes drawn and scored live, three option shapes overlaid); opening = a sticky note reading 'data is mostly clean' that gets tested; accent warm coral #E4572E on navy"
---

# From First Meeting to Feasibility: Scoping an EAM or CAFM Change in Four Weeks

**Series:** Contract Mobilisation and Data Gathering. **Presenter:** Mark, AI-generated, labelled on screen. **Challenger:** placeholder "Challenger".
**Look:** navy #0B1726, coral #E4572E for risk, green #2E9E5B for evidence, slate #8A99AD neutral. Scenario figures carry "Synthetic example".
**Own identity:** the five-axis feasibility radar. It is drawn empty in chapter 0B, scored in chapter 6, and overlaid with three option shapes in chapter 7. The "claims board" of sticky notes (each claim turned into a test) appears in chapters 0 and 2.
**Visual families (addendum 22 Dec 01:40):** every scene cue carries `family=drawn|photo|slide`. Never more than two scenes in a row from one family (chapter wipes, title and end card excluded); at least 8 photo and 6 slide scenes. Photo scenes carry a stock search query (`kw=` or `photo_kw=`, Pexels or Pixabay only (owner decision 22 Dec), no identifiable faces, no third-party logos) and a drawn fallback; slide scenes are version-1-style multi-box slides, animated (boxes enter one by one, highlight moves, boxes slide or scale).
**Scope note:** this episode covers the weeks BEFORE a decision or contract award. The first 90 days after award are a separate episode; this one never repeats its gates.

---

## 0. Hook

[[T01 hook_burst | id=S01 | text="'The data's mostly clean.'" | broll="Full-bleed: a yellow sticky note on a glass wall reading 'mostly clean', office blurred behind" | kw="sticky note glass wall; post-it office" | src="Pexels or Pixabay" | motion="push-in; the note flutters; a red counter appears beside it: 31% of assets without a location" | beats=0.8;1.8;2.8;3.6 | sfx=whoosh | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** Week one. Someone senior says the data is mostly clean. By Friday of week two, a single read-only query shows that thirty-one percent of the assets have no location. Both statements were made in good faith. Only one of them was evidence.
[[TS title_slide | id=S02 | text="From First Meeting to Feasibility" | subtitle="Scoping an EAM or CAFM change in four weeks" | motion="title slides in; the sticky note is pinned under a magnifier"]]
The first four weeks decide the next forty.

---

## 0B. Roadmap

[[T02 presenter | id=S03 | slot=[MARK ON SCREEN] | layout=split, Mark left, empty five-axis radar right | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="Claims become tests" | motion="push-in; AI label" | beats=1.0;2.5 | family=drawn]]
**MARK:** I'm Mark, an AI-generated presenter. This is about the weeks before anyone commits money to a change of system, an upgrade, a replacement, or a new contract that comes with an inherited system. Here's the plan:
[[T14 timeline | id=S04 | text="Four weeks, six stages" | steps="Week 1: first conversation; Week 1: ground rules; Week 2: discovery workshops; Weeks 2-3: data sampling; Week 4: feasibility score; Week 4: decision" | motion="line draws across four week columns; six milestones pop" | beats=0.6;1.2;1.8;2.4;3.0;3.6 | family=drawn]]
the first conversation, the ground rules before any data moves, discovery workshops, data sampling, a feasibility score on five dimensions, and a decision meeting that ends with options, not a single answer.

---

## 1. Why four weeks matter

[[CW chapter_wipe | id=S05 | chapter=1 | text="Why four weeks matter" | hold=0.6 | sfx=whoosh]]
[[T09 chart | id=S06 | text="Cost of finding a problem (illustrative)" | motion="rising bars: in feasibility 1x; in design 5x; in testing 20x; after Go-Live 50x; caption 'illustrative ratios'" | illustrative=true | beats=1.0;2.0;3.0;4.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Every programme finds its problems eventually. The only question is when. A data problem found in week two costs a conversation. Found in design, it costs a redesign. Found in testing, a slipped date. Found after Go-Live, it costs trust, and that's the expensive one.
[[KT kinetic | id=S07 | text="Find problems while they're cheap." | motion="price tag shrinks; words punch" | sfx=tick | family=photo | photo_kw="sticky notes glass wall office" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
So the first four weeks have one job: find the problems while they're cheap.
[[PH photo | id=S08 | text="Evidence over enthusiasm" | photo="Full-bleed: surveyor's level on a tripod in an empty field at sunrise" | kw="surveyor tripod field sunrise; land survey instrument" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.9;9.9;14.8;19.7;24.7 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
That means turning every confident statement into something you can test. "The data's mostly clean." "Integrations are simple." "Users will love it." Each is a hypothesis, and each gets a test with a date and an owner. Put them on a claims board: one sticky note per claim, and next to it the test that will prove or disprove it by the end of week three. By week four, every note has a result.

---

## 2. The first conversation

[[CW chapter_wipe | id=S09 | chapter=2 | text="The first conversation" | hold=0.6 | sfx=whoosh]]
[[T07 comparison | id=S10 | text="Weak question, strong question" | cols="Weak; Strong" | rows="What system do you use? / What decision does this change need to support?; When do you need it live? / What happens if Go-Live moves by three months?; Is your data good? / Who fixed the last data problem, and how?" | motion="split screen; weak questions fade; strong ones slide in" | beats=1.5;3.0;4.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** The first conversation decides whether you learn anything. Weak questions get brochure answers. "When do you need it live?" gets a date. "What happens if Go-Live moves by three months?" gets the truth about where the date comes from.
[[T11 pitfall | id=S11 | text="Pitfall: the deadline that wasn't" | fix="Fix: trace every date to its source" | motion="a calendar date glows red; a thread traces it back to 'budget year end, movable'; flips to fix" | beats=4.8;9.6;14.4 | family=drawn]]
Programmes can squeeze six months of work into three for a deadline that turns out to be a budget meeting nobody had moved. Trace every date to its source: a contract end, a support end, a regulatory date, or a preference. Only the first three are deadlines.
[[T13 checklist | id=S12 | text="Leave the first meeting with" | items="The decision this change supports; Who makes it; The real deadline and its source; What success looks like, in numbers; The three biggest fears" | motion="items tick as spoken" | sfx=tick | beats=1.5;3.0;4.5;6.0;7.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Leave the first meeting with five things: the decision this change supports, who makes it, the real deadline and its source, what success looks like in numbers, and the three things people are most afraid of. 
[[KT kinetic | id=S12b | text="Fears show where to look." | motion="a torch beam sweeps across a dark map" | sfx=tick | family=drawn]]
Fears are useful. They tell you where to look first.

---

## 3. Ground rules

[[CW chapter_wipe | id=S13 | chapter=3 | text="Ground rules before data moves" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S14 | text="Before the first extract" | motion="a data pipe draws from 'source system' to 'analysis'; three gates drop across it as named: agreement, personal data, access" | beats=1.0;2.0;3.0;4.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Before a single row leaves anybody's system, settle three things.
[[+ step=2 | text="Confidentiality agreement signed"]]
One: a confidentiality agreement that covers the data you'll see.
[[+ step=3 | text="Personal data: minimise, pseudonymise"]]
Two: personal data. Asset registers and work orders contain names, phone numbers and sometimes health and safety details. Under UK data protection law, establish and record who is the controller and who is the processor, take only the fields you need, and pseudonymise people in samples. A technician ID is as useful as a name for profiling.
[[+ step=4 | text="Read-only access, named, time-limited"]]
Three: access. Read-only, named, time-limited, on a copy if possible. 
[[KT kinetic | id=S14b | text="Never a shared admin login." | motion="a shared key icon snaps in two" | sfx=tick | family=drawn]]
Never a shared administrator login.
[[T07 comparison | id=S15 | text="Vague request, specific request" | cols="Vague; Specific" | rows="'Send us your data' / Asset, location and work order tables, listed columns; 'Whatever you have' / Last 24 months of work orders, closed and open; 'ASAP' / By Wednesday, via the agreed secure transfer" | motion="split screen; the vague column crumples; the specific column stamps 'approved'" | beats=1.5;3.0;4.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
And make the data request specific: which tables, which columns, which date range, by when, by which secure route. A vague request gets either nothing or everything, and everything is a data protection problem.

---

## 4. Discovery workshops

[[CW chapter_wipe | id=S16 | chapter=4 | text="Discovery workshops" | hold=0.6 | sfx=whoosh]]
[[T06 matrix | id=S17 | text="Four lenses" | cols="Process; Data; Technology; People" | rows="What we ask; What we look at; Who must be in the room" | motion="grid builds column by column; each lens gets an icon" | beats=1.0;2.5;4.0;5.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Run discovery through four lenses: process, data, technology and people. Process: how work really flows, not how the manual says. Data: what's recorded, by whom, and how well. Technology: integrations, customisations, hosting, support. People: skills, workload, and who will carry the change.
[[PH photo | id=S18 | text="Walk one job end to end" | photo="Full-bleed: wall covered in sticky notes forming a process line, hands placing a note, no faces" | kw="sticky notes process wall; workshop post-its" | src="Pexels or Pixabay" | motion="Ken Burns pan right" | beats=4.3;8.6;12.9;17.1;21.4;25.7 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
The best workshop takes one real job and walks it end to end on a wall of sticky notes. A reactive repair: who raised it, who triaged it, who attended, what got recorded, what got invoiced. Where the sticky notes and the system disagree, you've found a requirement, or a workaround that someone will defend. Photograph the wall before anyone tidies it: that photo is the most honest process document you'll ever get.
[[T15 challenger | id=S19 | who=Challenger | text="Workshops take people off the tools. Can't we just read the documentation?" | motion="question card slides in; music dips" | family=drawn]]
**CHALLENGER:** Workshops cost people's time. Can't we just read the process documents?
[[T03 pip | id=S20 | pip=Mark | main="a process manual on the left; the sticky-note wall on the right; seven sticky notes glow where the two differ" | text="Documents describe intent. Walls show reality." | motion="Mark picture-in-picture; differences glow" | beats=4.2;8.3;12.5;16.6 | family=drawn]]
**MARK:** Read them first, by all means. Then put them next to the wall. In most workshops, expect several differences on a single job, and each one is either a requirement you'd have missed, or a workaround that will surprise you at Go-Live. Two hours of a supervisor's time is cheap insurance.
[[PH photo | id=S20b | text="Who must be in the room" | photo="Full-bleed: round meeting table from above with notebooks and coffee cups, hands only" | kw="meeting table above notebooks; workshop table hands" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.9;9.9;14.8;19.7;24.7 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** Then draw the stakeholder map: who decides, who pays, who does the work, who gets blamed if it fails, and who can quietly stop it. The last group is the one people forget: the finance team whose month end depends on an interface, the union representative, the one engineer who knows how the old system really works. Put them in a workshop early, and they become your strongest testers instead of your loudest critics.

---

## 5. Data sampling

[[CW chapter_wipe | id=S21 | chapter=5 | text="Data sampling" | hold=0.6 | sfx=whoosh]]
[[T08 metric | id=S22 | text="Industry context: State of FM 2026" | motion="counters: monthly register updates 22% falling to 13%; 38% don't update or don't know; source line 'SFG20, reported April 2026'" | sfx=tick | beats=4.6;9.3;13.9;18.6 | family=drawn]]
**NARRATION:** Now the data. For context: SFG20's State of Facilities Management survey for twenty twenty-six, reported in April, found that only thirteen percent of respondents now update their asset register every month, down from twenty-two percent a year earlier. Nearly four in ten don't update it, or don't know how often. So expect problems. The question is how big.
[[T12 code | id=S23 | text="Four profile checks" | lang=sql | motion="query types; four result tiles fill: completeness, duplicates, orphans, validity" | label="Illustrative, confirm for your release" | beats=4.7;9.4;14.1;18.8;23.5;28.2;32.9 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Four checks tell you most of it. Completeness: how many assets lack a location, a classification, a criticality? Duplicates: how many share a description and location on the same site? Orphans: work orders on decommissioned assets, assets in locations that no longer exist. Validity: dates in the future, meter readings that go backwards. If you can't get database access in week two, ask for flat exports of the asset, location and work order tables and run the same checks in a spreadsheet or a local database. Slower, but the numbers are just as real.
[[T09 chart | id=S24 | text="Profile results (synthetic)" | motion="horizontal bars: assets without location 31%; without classification 44%; possible duplicates 6%; work orders on decommissioned assets 2,140; statutory assets without last inspection 18%" | illustrative=true | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
In a synthetic estate of forty thousand assets: thirty-one percent without a location, forty-four percent without a classification, about six percent possible duplicates, and eighteen percent of statutory assets with no recorded last inspection. That last number changes the conversation, because it's a compliance question, not a data question.
[[KT kinetic | id=S25 | text="Sample in the field too." | motion="a database icon and a boot print merge" | sfx=tick | family=drawn]]
And sample in the field, not just in the database.
[[PH photo | id=S26 | text="Twenty assets, one walk" | photo="Full-bleed: technician's hand with a tablet next to a plant room valve, no faces, no logos" | kw="technician tablet plant room; maintenance inspection hand" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=3.7;7.4;11.0;14.7 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Pick twenty records at random and go and find them. Is the asset there? Is it what the record says? Twenty is small, but if five are wrong, you know the register needs a survey, and you know it in week three instead of month nine.
[[T07 comparison | id=S26b | text="Write findings like this" | cols="Part; Example" | rows="Check / assets without a location; Number / 31%; Date / measured on day ten; Meaning / PPM can't be routed by building until a survey" | motion="four boxes enter one by one and join into one sentence strip; adjectives like 'mostly' and 'fairly' fall off the strip" | beats=4.3;8.7;13.0;17.3;21.7 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Then write every finding the same way: the check, the number, the date, and what it means for the decision. Thirty-one percent of assets have no location, measured on day ten, so planned maintenance can't be routed by building until a survey fixes it. One sentence like that beats a page of adjectives, and it survives being forwarded to people who weren't in the room.

---

## 6. The feasibility score

[[CW chapter_wipe | id=S27 | chapter=6 | text="The feasibility score" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S28 | text="Five dimensions" | motion="the radar from the roadmap returns; five axes draw and label as named; each axis gets a weight chip" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
**NARRATION:** Now turn the evidence into a score, on five dimensions. Technical: can the target do what's needed, and can the integrations be built?
[[+ step=2 | text="Data: can it be made fit in time?"]]
Data: can it be made fit for purpose in the time available?
[[+ step=3 | text="Commercial: does the money work?"]]
Commercial: does the money work, including the parts nobody quoted, like data cleansing and surveys?
[[+ step=4 | text="People: who carries the change?"]]
People: is there capacity and skill to carry the change while running the service?
[[+ step=5 | text="Time: does the real deadline fit?"]]
And time: does the real deadline, the one you traced to its source, fit the work?
[[T06 matrix | id=S29 | text="Scoring matrix (synthetic)" | cols="Weight; Score 1-5; Weighted" | rows="Technical 20%; Data 25%; Commercial 20%; People 20%; Time 15%" | motion="grid fills; weighted total counts up to 2.95 of 5; data row glows coral" | beats=4.8;9.6;14.4;19.2;24;28.8;33.6 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Score each from one to five, with the evidence written next to the score. Weight them for this organisation. In our synthetic case, data scores two, people three, the rest three or four, and the weighted total comes to two point nine five out of five. That's not a no. It's a "yes, if". Two rules keep scoring honest. Score with the evidence on the table, never from memory. And have two people score separately, then discuss every axis where they differ by more than one point. Those conversations are where the real risks come out.
[[KT kinetic | id=S30 | text="Not a no. A 'yes, if'." | motion="a NO stamp morphs into 'YES, IF'" | sfx=tick | family=drawn]]
And the "if" is the most valuable sentence in the report.

---

## 7. Options, not an answer

[[CW chapter_wipe | id=S31 | chapter=7 | text="Options, not an answer" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S32 | text="Three options on one radar" | motion="three translucent shapes overlay the radar: stabilise and clean first; upgrade in place; replace; each shape grows on its own axes" | beats=1.0;2.5;4.0 | family=drawn]]
**NARRATION:** A good feasibility report never offers one answer. It offers at least three options, scored on the same radar.
[[+ step=2 | text="Upgrade in place"]]
Option one: stabilise and clean the data first, then decide. Option two: upgrade in place.
[[+ step=3 | text="Replace"]]
Option three: replace the system. Each shape is strong on different axes. The decision makers choose, with the trade-offs visible.
[[PH photo | id=S32b | text="Three roads, one map" | photo="Full-bleed: road junction seen from above with three roads branching through farmland" | kw="road junction aerial; three roads fork" | src="Pexels or Pixabay" | motion="slow aerial drift" | beats=4.4;8.8;13.2 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Doing nothing should appear too, honestly scored. Sometimes the best option is to stabilise the current system for a year, fix the data, and decide again with better evidence. A feasibility report that never recommends waiting isn't a feasibility report; it's a sales document.
[[T07 comparison | id=S33 | text="Weak and strong conclusions" | cols="Weak; Strong" | rows="'Feasible with some risks' / 'Feasible if 18% statutory gaps are surveyed by month 3'; 'Data needs work' / '6 weeks, 2 people, about £40k to reach 95% location completeness'" | motion="split screen; the weak column greys; strong lines type in" | beats=1.5;3.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
And make every conclusion specific. "Feasible with some risks" helps nobody. "Feasible if the statutory gaps are surveyed by month three, costing about six weeks and two people" is a decision someone can take.
[[T11 pitfall | id=S34 | text="Red flags that change the plan" | fix="No sponsor; deadline with no source; no data owner; key person leaving; unquoted cleansing; 'just like today'" | motion="six red flags drop one by one; card flips to the list" | beats=4.1;8.2;12.3 | family=drawn]]
Some findings should change the plan outright: no named sponsor, a deadline with no source, nobody who owns the data, a key person leaving mid-programme, cleansing nobody has budgeted, and a requirement that the new system must work "just like today".

---

## 8. The decision meeting

[[CW chapter_wipe | id=S35 | chapter=8 | text="The decision meeting" | hold=0.6 | sfx=whoosh]]
[[T13 checklist | id=S36 | text="What must be true to start" | items="Option chosen and recorded; Sponsor and budget named; Data owner named; RAID log handed over; Discovery evidence filed for the delivery team" | motion="items tick; a handover baton passes from left to right" | sfx=tick | beats=4.6;9.2;13.9;18.5;23.1;27.7;32.4;37 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Week four ends in a decision meeting. One hour, the radar on the screen, three options, and a recorded choice. Before delivery starts, five things must be true: the option is chosen and recorded, the sponsor and budget are named, a data owner is named, the risks, assumptions, issues and dependencies log is handed over, and every query, profile and workshop output is filed where the delivery team can find it. The log matters more than it sounds. Every assumption in it, like "the outgoing provider will hand over the data in a usable format", is a risk until someone confirms it in writing.
[[T15 challenger | id=S37 | who=Challenger | text="What if they choose the option you scored lowest?" | motion="question card slides in from the left" | family=drawn]]
**CHALLENGER:** And if they choose the option you scored lowest?
[[T03 pip | id=S38 | pip=Mark | main="the radar with the chosen option highlighted; a 'conditions' box lists three mitigations under it" | text="Their call. Your conditions." | motion="Mark picture-in-picture; mitigations tick" | beats=4;8;12 | family=drawn]]
**MARK:** That's their right. Scores inform a decision, they don't make it. Record the choice, record the conditions that make it workable, and make sure the risks on the weak axes have owners and dates. Then help them succeed with it.

---

## 9. A worked example

[[CW chapter_wipe | id=S39 | chapter=9 | text="A worked example" | hold=0.6 | sfx=whoosh]]
[[T14 timeline | id=S40 | text="Synthetic example: a regional port operator" | steps="Week 1: deadline traced to a budget meeting; Week 2: 9 workarounds found, 31% of assets unlocated; Week 3: field sample finds 4 of 20 wrong; Week 4: 'yes, if' with 3 options" | motion="timeline draws; each week card flips to reveal its finding" | beats=1.0;2.5;4.0;5.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** A synthetic port operator wanted a new maintenance system in six months. In week one, the deadline traced back to a budget meeting that could move. In week two, the job walk found nine workarounds, including a spreadsheet that really ran the planned maintenance. By that Friday, the profile had found thirty-one percent of assets without a location. In week three, the field sample found four of twenty wrong.
[[T08 metric | id=S41 | text="The decision (synthetic)" | motion="counters: plan 6 months to 10 months; cleansing budget added £60k; field survey 12 weeks; risk owners named 14" | sfx=tick | beats=4;8;12;16 | family=drawn]]
In week four, the board chose to replace the system, but over ten months, with twelve weeks of field survey first and a cleansing budget nobody had quoted. Fourteen risks had owners before delivery started. Four weeks well spent saved them, by their own estimate, at least one failed Go-Live.
[[KT kinetic | id=S41b | text="Four weeks. One saved Go-Live." | motion="calendar with four weeks circled; a check mark lands" | sfx=tick | family=photo | photo_kw="surveyor tripod field" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
And that hidden spreadsheet was loaded first.

---

## 10. Close

[[CW chapter_wipe | id=S42 | chapter=10 | text="Close" | hold=0.6 | sfx=whoosh]]
[[T03 pip | id=S43 | pip=Mark | main="the claims board returns: each sticky note is now stamped with a test result; the radar sits beside it" | text="Recap: claims become tests" | motion="Mark picture-in-picture; notes get stamped" | beats=1.0;2.0;3.0;4.0 | family=drawn]]
**MARK:** So. Turn every claim into a test. Trace every date to its source. Settle confidentiality, personal data and access before any data moves. Walk one real job end to end. Profile the data and sample it in the field. Score five dimensions with evidence. Offer options, not an answer, and make every conclusion specific.
[[T02 presenter | id=S44 | slot=[MARK ON SCREEN] | layout=full frame, Mark at desk | text="Next: ask the database first" | motion="push-in; next card slides in" | beats=1.0;2.5 | family=drawn]]
Next time, if the system you're inheriting is Maximo: five metadata tables that tell you what it really is, before you change anything. The profiling queries and the scoring matrix are in the article on our website.
[[EC end_card | id=S45 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="Ask the Database First: Reading an Inherited Maximo Through MAXOBJECT, MAXATTRIBUTE, MAXRELATIONSHIP, QUERY and ACTION" | disclaimer="General information only, not legal or data protection advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in; music rises"]]
**NARRATION:** Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S06:
    groups: ["Feasibility", "Design", "Testing", "After Go-Live"]
    series:
      - {name: "Relative cost (illustrative)", values: [1, 5, 20, 50]}
  S22:
    counters:
      - {label: "Registers updated monthly", value: "13%"}
      - {label: "No asset register", value: "nearly 1 in 10"}
      - {label: "Register partly in spreadsheets", value: "50%"}
    source: "SFG20 State of FM 2026, reported by Electrical Times, 21 Apr 2026"
  S23:
    code: |
      -- completeness
      SELECT COUNT(*) total,
             SUM(CASE WHEN location IS NULL THEN 1 ELSE 0 END) no_location,
             SUM(CASE WHEN classstructureid IS NULL THEN 1 ELSE 0 END) no_class
        FROM asset WHERE status NOT IN ('DECOMMISSIONED');
      -- orphans: open work on decommissioned assets
      SELECT COUNT(*) FROM workorder w JOIN asset a
          ON a.assetnum = w.assetnum AND a.siteid = w.siteid
       WHERE a.status = 'DECOMMISSIONED' AND w.historyflag = 0;
  S24:
    bars: [["Assets without location", "31%"], ["Without classification", "44%"], ["Possible duplicates", "6%"], ["Open WOs on decommissioned assets", 2140], ["Statutory assets without last inspection", "18%"]]
  S29:
    columns: ["Weight", "Score (1-5)", "Weighted"]
    rows:
      - ["Technical", "20%", 4, 0.80]
      - ["Data", "25%", 2, 0.50]
      - ["Commercial", "20%", 3, 0.60]
      - ["People", "20%", 3, 0.60]
      - ["Time", "15%", 3, 0.45]
    total: 2.95
  S41:
    counters:
      - {label: "Plan (months)", value: "6 -> 10"}
      - {label: "Cleansing budget added", value: "£60k"}
      - {label: "Field survey (weeks)", value: 12}
      - {label: "Risks with owners", value: 14}
```
