# From First Meeting to Feasibility: Scoping an EAM or CAFM Change in Four Weeks: narration

Presenter: Mark (AI-generated presenter; the AI-disclosure line follows the hook). Read at about 150 words a minute.
Spoken words: 1815. Estimated runtime with chapter wipes, holds and the 20-second end card: 12:38.
Generated from scenecues.md (single source of truth: the narration there is word for word the same). Speaker labels: MARK = on camera or picture-in-picture; NARRATION = Mark's voice-over; CHALLENGER = viewer-question voice (placeholder name).
Written house style (DB2, ORACLE, SQL SERVER) is spoken through the engine's SSML substitutions.

## Part 1 (383 words, about 2.6 min)

### 0. Hook

**NARRATION:** Week one. Someone senior says the data is mostly clean. By Friday of week two, a single read-only query shows that thirty-one percent of the assets have no location. Both statements were made in good faith. Only one of them was evidence. The first four weeks decide the next forty.

### 0B. Roadmap

**MARK:** I'm Mark, an AI-generated presenter. This is about the weeks before anyone commits money to a change of system, an upgrade, a replacement, or a new contract that comes with an inherited system. Here's the plan: the first conversation, the ground rules before any data moves, discovery workshops, data sampling, a feasibility score on five dimensions, and a decision meeting that ends with options, not a single answer.

### 1. Why four weeks matter

**NARRATION:** Every programme finds its problems eventually. The only question is when. A data problem found in week two costs a conversation. Found in design, it costs a redesign. Found in testing, a slipped date. Found after Go-Live, it costs trust, and that's the expensive one. So the first four weeks have one job: find the problems while they're cheap. That means turning every confident statement into something you can test. "The data's mostly clean." "Integrations are simple." "Users will love it." Each is a hypothesis, and each gets a test with a date and an owner. Put them on a claims board: one sticky note per claim, and next to it the test that will prove or disprove it by the end of week three. By week four, every note has a result.

### 2. The first conversation

**NARRATION:** The first conversation decides whether you learn anything. Weak questions get brochure answers. "When do you need it live?" gets a date. "What happens if Go-Live moves by three months?" gets the truth about where the date comes from. Programmes can squeeze six months of work into three for a deadline that turns out to be a budget meeting nobody had moved. Trace every date to its source: a contract end, a support end, a regulatory date, or a preference. Only the first three are deadlines. Leave the first meeting with five things: the decision this change supports, who makes it, the real deadline and its source, what success looks like in numbers, and the three things people are most afraid of. Fears are useful. They tell you where to look first.

## Part 2 (377 words, about 2.5 min)

### 3. Ground rules

**NARRATION:** Before a single row leaves anybody's system, settle three things. One: a confidentiality agreement that covers the data you'll see. Two: personal data. Asset registers and work orders contain names, phone numbers and sometimes health and safety details. Under UK data protection law, establish and record who is the controller and who is the processor, take only the fields you need, and pseudonymise people in samples. A technician ID is as useful as a name for profiling. Three: access. Read-only, named, time-limited, on a copy if possible. Never a shared administrator login. And make the data request specific: which tables, which columns, which date range, by when, by which secure route. A vague request gets either nothing or everything, and everything is a data protection problem.

### 4. Discovery workshops

**NARRATION:** Run discovery through four lenses: process, data, technology and people. Process: how work really flows, not how the manual says. Data: what's recorded, by whom, and how well. Technology: integrations, customisations, hosting, support. People: skills, workload, and who will carry the change. The best workshop takes one real job and walks it end to end on a wall of sticky notes. A reactive repair: who raised it, who triaged it, who attended, what got recorded, what got invoiced. Where the sticky notes and the system disagree, you've found a requirement, or a workaround that someone will defend. Photograph the wall before anyone tidies it: that photo is the most honest process document you'll ever get.

**CHALLENGER:** Workshops cost people's time. Can't we just read the process documents?

**MARK:** Read them first, by all means. Then put them next to the wall. In most workshops, expect several differences on a single job, and each one is either a requirement you'd have missed, or a workaround that will surprise you at Go-Live. Two hours of a supervisor's time is cheap insurance.

**NARRATION:** Then draw the stakeholder map: who decides, who pays, who does the work, who gets blamed if it fails, and who can quietly stop it. The last group is the one people forget: the finance team whose month end depends on an interface, the union representative, the one engineer who knows how the old system really works. Put them in a workshop early, and they become your strongest testers instead of your loudest critics.

## Part 3 (322 words, about 2.1 min)

### 5. Data sampling

**NARRATION:** Now the data. For context: SFG20's State of Facilities Management survey for twenty twenty-six, reported in April, found that only thirteen percent of respondents now update their asset register every month, down from twenty-two percent a year earlier. Nearly four in ten don't update it, or don't know how often. So expect problems. The question is how big. Four checks tell you most of it. Completeness: how many assets lack a location, a classification, a criticality? Duplicates: how many share a description and location on the same site? Orphans: work orders on decommissioned assets, assets in locations that no longer exist. Validity: dates in the future, meter readings that go backwards. If you can't get database access in week two, ask for flat exports of the asset, location and work order tables and run the same checks in a spreadsheet or a local database. Slower, but the numbers are just as real. In a synthetic estate of forty thousand assets: thirty-one percent without a location, forty-four percent without a classification, about six percent possible duplicates, and eighteen percent of statutory assets with no recorded last inspection. That last number changes the conversation, because it's a compliance question, not a data question. And sample in the field, not just in the database. Pick twenty records at random and go and find them. Is the asset there? Is it what the record says? Twenty is small, but if five are wrong, you know the register needs a survey, and you know it in week three instead of month nine. Then write every finding the same way: the check, the number, the date, and what it means for the decision. Thirty-one percent of assets have no location, measured on day ten, so planned maintenance can't be routed by building until a survey fixes it. One sentence like that beats a page of adjectives, and it survives being forwarded to people who weren't in the room.

## Part 4 (360 words, about 2.4 min)

### 6. The feasibility score

**NARRATION:** Now turn the evidence into a score, on five dimensions. Technical: can the target do what's needed, and can the integrations be built? Data: can it be made fit for purpose in the time available? Commercial: does the money work, including the parts nobody quoted, like data cleansing and surveys? People: is there capacity and skill to carry the change while running the service? And time: does the real deadline, the one you traced to its source, fit the work? Score each from one to five, with the evidence written next to the score. Weight them for this organisation. In our synthetic case, data scores two, people three, the rest three or four, and the weighted total comes to two point nine five out of five. That's not a no. It's a "yes, if". Two rules keep scoring honest. Score with the evidence on the table, never from memory. And have two people score separately, then discuss every axis where they differ by more than one point. Those conversations are where the real risks come out. And the "if" is the most valuable sentence in the report.

### 7. Options, not an answer

**NARRATION:** A good feasibility report never offers one answer. It offers at least three options, scored on the same radar. Option one: stabilise and clean the data first, then decide. Option two: upgrade in place. Option three: replace the system. Each shape is strong on different axes. The decision makers choose, with the trade-offs visible. Doing nothing should appear too, honestly scored. Sometimes the best option is to stabilise the current system for a year, fix the data, and decide again with better evidence. A feasibility report that never recommends waiting isn't a feasibility report; it's a sales document. And make every conclusion specific. "Feasible with some risks" helps nobody. "Feasible if the statutory gaps are surveyed by month three, costing about six weeks and two people" is a decision someone can take. Some findings should change the plan outright: no named sponsor, a deadline with no source, nobody who owns the data, a key person leaving mid-programme, cleansing nobody has budgeted, and a requirement that the new system must work "just like today".

## Part 5 (373 words, about 2.5 min)

### 8. The decision meeting

**NARRATION:** Week four ends in a decision meeting. One hour, the radar on the screen, three options, and a recorded choice. Before delivery starts, five things must be true: the option is chosen and recorded, the sponsor and budget are named, a data owner is named, the risks, assumptions, issues and dependencies log is handed over, and every query, profile and workshop output is filed where the delivery team can find it. The log matters more than it sounds. Every assumption in it, like "the outgoing provider will hand over the data in a usable format", is a risk until someone confirms it in writing.

**CHALLENGER:** And if they choose the option you scored lowest?

**MARK:** That's their right. Scores inform a decision, they don't make it. Record the choice, record the conditions that make it workable, and make sure the risks on the weak axes have owners and dates. Then help them succeed with it.

### 9. A worked example

**NARRATION:** A synthetic port operator wanted a new maintenance system in six months. In week one, the deadline traced back to a budget meeting that could move. In week two, the job walk found nine workarounds, including a spreadsheet that really ran the planned maintenance. By that Friday, the profile had found thirty-one percent of assets without a location. In week three, the field sample found four of twenty wrong. In week four, the board chose to replace the system, but over ten months, with twelve weeks of field survey first and a cleansing budget nobody had quoted. Fourteen risks had owners before delivery started. Four weeks well spent saved them, by their own estimate, at least one failed Go-Live. And that hidden spreadsheet was loaded first.

### 10. Close

**MARK:** So. Turn every claim into a test. Trace every date to its source. Settle confidentiality, personal data and access before any data moves. Walk one real job end to end. Profile the data and sample it in the field. Score five dimensions with evidence. Offer options, not an answer, and make every conclusion specific. Next time, if the system you're inheriting is Maximo: five metadata tables that tell you what it really is, before you change anything. The profiling queries and the scoring matrix are in the article on our website.

**NARRATION:** Thanks for watching.
