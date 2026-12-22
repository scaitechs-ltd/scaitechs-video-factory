---
title: a2_nt02 scene-cue script v4.0 (Visual Standard v3 engine format)
episode_key: a2_nt02
clearance: public
author: Flavio Negri
presenter: Mark (AI-generated presenter)
next: "Java or Automation Scripts? Customising Maximo and Maximo Application Suite 9.2"
identity: "hero diagram = TWIN CONSOLES (same SQL, two engines, different row counts); opening = an empty string that becomes NULL; accent ORACLE red #C62828 against SQL SERVER slate #8A99AD"
---

# Two Moves Again: Maximo 7.6.1.x From SQL SERVER to ORACLE, Then Maximo Application Suite 9.2

**Series:** IBM Maximo and Maximo Application Suite. **Presenter:** Mark, AI-generated, labelled on screen. **Challenger:** placeholder "Challenger".
**Look:** navy #0B1726, ORACLE red #C62828, SQL SERVER slate #8A99AD, Maximo blue #1F5FBF for the suite. Code panels carry "Illustrative, confirm for your release". Scenario figures carry "Synthetic example".
**Own identity:** twin SQL consoles side by side, left SQL SERVER, right ORACLE, running the same statement and showing different counts. It opens the episode, returns in chapters 2, 3 and 6, and closes with both counts matching.
**Visual families (addendum 22 Dec 01:40):** every scene cue carries `family=drawn|photo|slide`. Never more than two scenes in a row from one family (chapter wipes, title and end card excluded); at least 8 photo and 6 slide scenes. Photo scenes carry a stock search query (`kw=` or `photo_kw=`, Pexels or Pixabay only (owner decision 22 Dec), no identifiable faces, no third-party logos) and a drawn fallback; slide scenes are version-1-style multi-box slides, animated (boxes enter one by one, highlight moves, boxes slide or scale).

---

## 0. Hook

[[T01 hook_burst | id=S01 | text="'' = NULL?" | broll="Full-bleed: close-up of a keyboard in a dark room, screen glow on keys" | kw="keyboard dark screen glow; typing night" | src="Pexels" | motion="push-in; two quote marks fly in and collapse into the word NULL; counter 1,204 drops to 0" | beats=0.8;1.6;2.6;3.6 | sfx=whoosh | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** On SQL SERVER, an empty string is a value. On ORACLE, an empty string is nothing at all. It's NULL. Move a Maximo database across and the saved query your planners run every morning returns zero rows.
[[TS title_slide | id=S02 | text="Two Moves Again" | subtitle="Maximo 7.6.1.x from SQL SERVER to ORACLE, then Maximo Application Suite 9.2" | motion="title slides in; two consoles slide apart to frame it"]]
No error. Just zero.

---

## 0B. Roadmap

[[T02 presenter | id=S03 | slot=[MARK ON SCREEN] | layout=split, Mark right, twin consoles left | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="SQL SERVER habits, ORACLE rules" | motion="push-in; AI label" | beats=1.0;2.5 | family=drawn]]
**MARK:** I'm Mark, an AI-generated presenter. This is the move people underestimate, because both are mainstream databases and Maximo supports both. Here's what we'll cover:
[[T14 timeline | id=S04 | text="What you'll get" | steps="Why move at all; Empty strings; Case; Dialect; The plumbing; Rehearse and reconcile; Step two on ORACLE" | motion="line draws; seven milestones pop as named" | beats=0.6;1.2;1.8;2.4;3.0;3.6 | family=drawn]]
whether to move at all, the five SQL SERVER habits that break on ORACLE, the plumbing nobody remembers, how to rehearse and reconcile, and what step two looks like when you upgrade on ORACLE.

---

## 1. Why move at all

[[CW chapter_wipe | id=S05 | chapter=1 | text="Why move at all" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S06 | text="A business choice, not a vendor rule" | photo="Full-bleed: boardroom table with papers and a laptop, empty chairs, morning light" | kw="empty boardroom morning; meeting table papers" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=3.6;7.2 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** First, the honest part. Maximo Manage in Maximo Application Suite 9.2 still supports SQL SERVER. Nobody is forcing you off it. So this is a business choice.
[[T06 matrix | id=S07 | text="Reasons that hold up" | cols="Strong; Weak" | rows="Corporate standard is ORACLE; ORACLE team and licence already in place; SQL SERVER skills leaving; 'ORACLE is faster'" | motion="rows build; first three tick 'Strong'; last row drops into 'Weak' with a thud" | beats=4.4;8.8;13.2;17.6;22;26.4;30.8 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Reasons that hold up: the company standard is ORACLE, an ORACLE team and licence already exist, or the SQL SERVER skills are leaving. A reason that doesn't hold up: "ORACLE is faster". Maybe, for your workload. Prove it with a test, or leave it out of the business case. And count the cost honestly: a second database licence during the overlap, retraining for whoever supports Maximo at night, new backup and monitoring tooling, and every report developer who knows T-SQL by heart. If the sums still work, move.
[[T15 challenger | id=S08 | who=Challenger | text="Why not change database during the upgrade and save a project?" | motion="question card slides in; music dips" | beats=2.6 | family=drawn]]
**CHALLENGER:** Why not change the database during the upgrade, and save a whole project?
[[T03 pip | id=S09 | pip=Mark | main="one tangled arrow labelled 'release + engine' splits into two clean arrows" | text="One change, one cause" | motion="Mark picture-in-picture; arrow untangles" | beats=4.6;9.2;13.8 | family=drawn]]
**MARK:** Because the upgrade keeps the database family fixed, and because you want one cause for every defect. Step one: same Maximo, SQL SERVER to ORACLE, nothing else changes. Step two: upgrade on ORACLE. If a report total moves on Monday, you know which step moved it.

---

## 2. Empty strings

[[CW chapter_wipe | id=S10 | chapter=2 | text="Habit one: empty strings" | hold=0.6 | sfx=whoosh]]
[[T07 comparison | id=S11 | text="Same statement, two engines" | cols="SQL SERVER; ORACLE" | rows="INSERT '' into a column: empty value / NULL; WHERE col = '': finds rows / finds nothing; NOT NULL column with '': fine / load fails" | motion="twin consoles; same statement types in both; results differ row by row" | beats=1.5;3.0;4.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Habit one: empty strings. Over years, interfaces and imports on SQL SERVER write empty strings into Maximo columns. SQL SERVER keeps them as values. ORACLE turns every one of them into NULL.
[[T11 pitfall | id=S12 | text="Pitfall: required columns holding ''" | fix="Fix: find them before the load, fix them at source" | motion="load bar stops at 63% with a red error; card flips to fix" | beats=3.7;7.5 | family=drawn]]
That causes two failures. Loud: a required column holding an empty string can't be loaded, because NULL isn't allowed there. The load stops at three in the morning.
[[KT kinetic | id=S13 | text="Quiet: queries return less." | motion="result count shrinks; words punch" | sfx=tick | family=drawn]]
Quiet: queries that compare a column to empty string return nothing.
[[T07 comparison | id=S13b | text="Concatenation flips too" | cols="SQL SERVER; ORACLE" | rows="'Pump ' + NULL: NULL / 'Pump '; Report label: blank / 'Pump '" | motion="twin consoles; left result blank, right result 'Pump '; a report label changes" | beats=4.9;9.8;14.6;19.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
And here's the twist that surprises even experienced DBAs. With the usual settings on SQL SERVER, joining a string to NULL gives NULL, so the whole label disappears. On ORACLE, joining a string to NULL just ignores the NULL. A report that showed a blank description for years suddenly shows half a description. Nobody files a defect, because it looks plausible.
[[T12 code | id=S14 | text="Find empty strings before you move" | lang=sql | motion="query types on the SQL SERVER console; result grid lists table, column, count; top row glows amber" | label="Illustrative, confirm for your release" | beats=4.2;8.5;12.7;17 | family=drawn]]
So run a profile before the load. For every character column in the Maximo schema, count rows where the value is an empty string. Then decide, column by column: convert to NULL on purpose, put in a real default, or fix the interface that keeps writing blanks. The script is in the article.

---

## 3. Case

[[CW chapter_wipe | id=S15 | chapter=3 | text="Habit two: case" | hold=0.6 | sfx=whoosh]]
[[T07 comparison | id=S16 | text="status = 'appr'" | cols="SQL SERVER (case-insensitive collation); ORACLE (default)" | rows="Rows returned: 3,418 / 0" | motion="twin consoles again; left count 3,418, right count 0 flashes red; the literal turns to APPR and the right count jumps to 3,418" | beats=1.5;3.0;4.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Habit two: case. Most SQL SERVER Maximo databases use a case-insensitive collation. Status equals lower-case "appr" finds every approved work order. On ORACLE, text comparisons are case-sensitive by default. Same clause, zero rows.
[[PH photo | id=S17 | text="Nobody knew they relied on it" | photo="Full-bleed: magnifying glass over printed lines of text, shallow focus" | kw="magnifying glass text; reading closely" | src="Pexels or Pixabay" | motion="Ken Burns pan left" | beats=4.4 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Maximo's own generated searches cope. Hand-written where clauses, report data sets and integration queries often relied on the collation without anybody knowing.
[[KT kinetic | id=S18 | text="Fix the literal. Not the index." | motion="words stack; an index icon stays green" | sfx=tick | family=drawn]]
Fix the literal to the case Maximo stores.
[[T11 pitfall | id=S18b | text="Pitfall: UPPER everywhere" | fix="Fix: correct literals; UPPER only where users type free text" | motion="a big table icon turns red as a full scan bar crawls; flips to fix" | beats=4.8;9.6;14.4;19.2 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Wrapping every column in UPPER works, but it can stop the database using normal indexes on big tables, and your Monday becomes slow instead of wrong. Keep UPPER for free-text searches, like descriptions, and correct the literals everywhere else. Sort order changes too: a case-insensitive list puts "pump" next to "Pump". On ORACLE, capitals sort first unless you ask otherwise.

---

## 4. Dialect

[[CW chapter_wipe | id=S19 | chapter=4 | text="Habits three to five: dialect" | hold=0.6 | sfx=whoosh]]
[[T12 code | id=S20 | text="Before and after" | lang=sql | motion="code swap: SQL SERVER line on top strikes through; ORACLE line slides in below; tokens ISNULL, GETDATE, TOP, + glow slate then turn red as they are replaced" | label="Illustrative, confirm for your release" | beats=1.5;3.0;4.5;6.0 | family=drawn]]
**NARRATION:** Habit three: functions. ISNULL becomes NVL or COALESCE. GETDATE becomes SYSDATE. Plus for joining strings becomes two vertical bars. TOP ten becomes FETCH FIRST ten ROWS ONLY.
[[T11 pitfall | id=S21 | text="Pitfall: DATEDIFF is not 'minus 30'" | fix="Fix: agree the business definition; test around midnight" | motion="a clock crosses midnight; two counts differ by 12; flips to fix" | beats=4.8;9.6;14.4;19.2;24;28.8;33.6;38.4 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Habit four is subtle: dates. DATEDIFF in days counts midnights crossed. SYSDATE minus thirty measures exactly thirty times twenty-four hours. For a report it rarely matters. For a service level in calendar days, it can. Take a real saved query: open work older than thirty days, written with DATEDIFF and GETDATE. The word-for-word translation works but can't use the index on the report date. The better form keeps the column bare and does the arithmetic on the constant side: report date earlier than SYSDATE minus thirty. Nearly the same answer, usually with far fewer reads. Agree the business definition, then test with records reported just before and just after midnight.
[[KT kinetic | id=S22 | text="LEN ignores trailing spaces." | motion="a trailing space blinks at the end of a code; words punch" | sfx=tick | family=drawn]]
Habit five: LEN ignores trailing spaces, and ORACLE's LENGTH counts them.
[[T04 architecture | id=S23 | text="Where SQL hides inside Maximo" | motion="Maximo cube in the centre; eight drawers slide open one by one, each with a count: saved queries, relationships, conditions, escalations, workflow, security restrictions, KPIs, reports" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
So a validation that checked for eight characters can start rejecting codes that passed for years. And where does all this SQL live? Not in code you can grep. It lives as data: saved queries, relationship where clauses, conditions, escalations, workflow conditions, data restrictions, KPIs, Start Center result sets, report data sets and automation scripts. It moves with the data copy and fails only when somebody uses it.
[[T12 code | id=S23a | text="Inventory: SQL SERVER syntax stored as data" | lang=sql | motion="query types; result grid fills table by table; ISNULL and GETDATE tokens glow" | label="Illustrative, confirm for your release" | beats=4;8;12;16 | family=drawn]]
So build the inventory before you build anything else. Search those tables for ISNULL, GETDATE, DATEADD, DATEDIFF, TOP, square brackets and the plus sign between strings. Give every hit an owner, translate it, and run it on the ORACLE rehearsal database with the result count next to the old one.

---

## 5. Moving the data

[[CW chapter_wipe | id=S23b | chapter=5 | text="Moving the data" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S23c | text="The copy is the easy part" | photo="Full-bleed: conveyor belt with boxes in a warehouse, motion blur, no branding" | kw="warehouse conveyor boxes; logistics conveyor" | src="Pexels or Pixabay" | motion="Ken Burns pan right" | beats=4.2 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** The data copy itself is the easy part, but it has three settings to get right before the first row moves.
[[T13 checklist | id=S23d | text="Before the first row moves" | items="Character set: Unicode; Length semantics: characters, not bytes; Number and date types mapped once, in a document" | motion="items tick as spoken" | sfx=tick | beats=4.8;9.6;14.4;19.2;24 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
First, create the ORACLE database with a Unicode character set. Second, use character length semantics, so a forty-character column holds forty characters, even when some of them are accented letters that take two bytes. Get that wrong and a French supplier name or a Welsh place name fails the load. Third, write down how every SQL SERVER type maps to an ORACLE type, once, and use the same mapping in every rehearsal.
[[KT kinetic | id=S23e | text="Attachments live on disk." | motion="a paperclip icon jumps from the database to a file share" | sfx=tick | family=drawn]]
And remember that attachments usually live on a file share, not in the database.
[[T05 migration_path | id=S23f | text="Moving the rows" | from="SQL SERVER" | to="ORACLE" | steps="Freeze; Bulk export; Load in dependency order; Constraints and indexes; Statistics" | motion="lanes draw; a token travels; each step lights as named" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
The document links move with the data, but the files and their paths must move too, or every attachment opens to an error. As for tooling: an ETL product, ORACLE's own migration tools, or bulk export and load scripts all work. What matters is the order: freeze, export, load in dependency order, enable constraints and indexes, then collect statistics.

---

## 6. The plumbing

[[CW chapter_wipe | id=S24 | chapter=6 | text="The plumbing" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S25 | text="The pipes behind the wall" | photo="Full-bleed: industrial pipework with valves, clean plant room, no signage" | kw="industrial pipes valves; plant room pipework" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** Now the plumbing that nobody remembers until the first rehearsal.
[[T05 migration_path | id=S26 | text="Three things you must not copy" | from="SQL SERVER database" | to="ORACLE database" | steps="Data: copy; Database properties: keep ORACLE's; Sequences: rebuild from the data" | motion="three lanes; the data lane flows; the properties lane stops at a red gate; the sequences lane loops back to recompute" | beats=5.8;11.6;17.4;23.2;29;34.8;40.6 | family=drawn]]
One: Maximo stores database-specific settings in its own system properties. They tell it which function to use for nulls and for upper case when it builds SQL. Copy them from SQL SERVER and the ORACLE Maximo builds SQL SERVER syntax, with errors in apparently random places. Capture them from the clean ORACLE install and exclude them from the copy.
[[+ step=2 | text="Sequences: reset above the data"]]
Two: sequences. Every ORACLE sequence must restart above the highest value already in its column, after the final load. Script it from the sequence list Maximo keeps, and keep the output as evidence.
[[+ step=3 | text="Same software both sides"]]
Three: identical software. Same Maximo release, fix pack, interim fixes, add-ons and customisations on both sides, or the load fails on columns nobody touched.
[[T08 metric | id=S27 | text="Rehearsal findings (synthetic)" | motion="three counters tick: empty-string columns 41; case-dependent clauses 63; dialect fixes 118; tag Synthetic example" | sfx=tick | beats=1.0;2.5;4.0 | family=drawn]]
In a synthetic mid-sized estate, the first rehearsal found forty-one columns holding empty strings, sixty-three case-dependent clauses and a hundred and eighteen dialect fixes. Most of them never raised an error in the data copy itself.

---

## 7. Rehearse and reconcile

[[CW chapter_wipe | id=S28 | chapter=7 | text="Rehearse and reconcile" | hold=0.6 | sfx=whoosh]]
[[T13 checklist | id=S29 | text="Three rehearsals" | items="One: find the problems; Two: prove the fixes; Three: prove the timing" | motion="three items tick; a stopwatch on the third" | sfx=tick | beats=1.5;3.0;4.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Plan two rehearsals as a minimum and three as the norm. The first finds problems. The second proves the fixes. The third proves the timing, end to end, with the people who'll do it for real.
[[T09 chart | id=S30 | text="Business answers, both engines" | motion="paired bars per business question: open work by site, stock value, assets by status; SQL SERVER slate, ORACLE red; all pairs match and tick green" | illustrative=true | beats=4.8;9.6;14.4;19.2;24;28.8 | family=drawn]]
Then reconcile business answers, not only row counts: open work by site, stock value by storeroom, assets by status, open purchase order value. Run the same plain SQL on both engines and compare cell by cell. Add one check that only this route needs: after the load, count NULLs in the columns your profile flagged, and confirm the number equals the empty strings you found on SQL SERVER plus the NULLs that were already there. If it doesn't, something converted that you didn't plan.
[[T15 challenger | id=S31 | who=Challenger | text="Row counts match. Isn't that enough?" | motion="question card slides in from the left" | family=drawn]]
**CHALLENGER:** The row counts match. Isn't that enough?
[[T03 pip | id=S32 | pip=Mark | main="twin consoles: same count 3,418 on both, but a status column differs in 12 rows highlighted" | text="Counts prove nothing vanished. Totals prove nothing changed." | motion="Mark picture-in-picture; differing rows pulse" | beats=1.0;2.5 | family=photo | photo_kw="database administrator two monitors hands" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**MARK:** Row counts prove that nothing vanished. They don't prove that nothing changed. A status, a date or a blank can change in every row and the count still matches.
[[T14 timeline | id=S32b | text="Cutover weekend (synthetic)" | steps="Fri 19:00 freeze; Fri 21:00 export; Sat 07:00 load complete; Sat 11:00 sequences and checks; Sat 15:00 reconcile; Sat 19:00 go or no-go" | motion="clock timeline; playhead runs; go diamond pulses" | beats=1.0;2.0;3.0;4.0;5.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** The cutover weekend follows the timings of your third rehearsal, not your hopes: freeze on Friday evening, load complete on Saturday morning, sequences and checks before lunch, reconciliation in the afternoon, a go or no-go at seven. Rollback is simple while SQL SERVER is untouched, so keep it untouched until the business owner signs the totals. And one check belongs in every rehearsal: everything else that talks to the database. Interfaces with their own drivers and connection strings, stored procedures someone wrote for an export, a reporting tool that reads Maximo tables directly. List them from the database's own login records over a full month, not from memory. The connection nobody listed is the one that fails on Monday morning.

---

## 8. Step two on ORACLE

[[CW chapter_wipe | id=S33 | chapter=8 | text="Step two on ORACLE" | hold=0.6 | sfx=whoosh]]
[[KT kinetic | id=S34 | text="Then a plain upgrade." | motion="two consoles merge into one ORACLE console; words punch" | sfx=tick | family=drawn]]
**NARRATION:** After a month end on ORACLE, step two is a plain upgrade.
[[T04 architecture | id=S35 | text="Step two on ORACLE" | motion="ORACLE cylinder stays put; the application layer above it morphs into containers on OpenShift; labels snap: Java 25, suite identity, customisation archive" | beats=1.0;2.0;3.0;4.0 | family=drawn]]
Maximo moves to containers on OpenShift, and Manage connects to your ORACLE database. From the April twenty twenty-six release, Manage runs on Java 25 only, so custom Java is rebuilt and retested. Users and security move under suite administration.
[[PH photo | id=S36 | text="Ask your DBA one question" | photo="Full-bleed: database administrator's desk with two monitors, hands on keyboard, screens unreadable" | kw="developer desk two monitors; IT admin hands" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.9;9.7;14.6;19.5;24.3 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
And ask your DBA one question early: which session-level tweaks did we add to make Maximo fast on ORACLE? Practitioners report that some session settings applied at connection time in 7.6 don't survive into 9.2. Find yours in discovery, not in performance testing. Then plan step two the usual way: Integrity Checker clean, customisation archive rebuilt, rehearsal on a fresh copy of ORACLE production, and encryption keys stored on the day of activation.

---

## 9. A worked example

[[CW chapter_wipe | id=S37 | chapter=9 | text="A worked example" | hold=0.6 | sfx=whoosh]]
[[T09 chart | id=S38 | text="Weeks per phase (synthetic)" | motion="Gantt bars: Discovery 6, Step one build 8, Rehearsals 6, Live and month end 6, Step two 12, Hypercare 4; total 42" | illustrative=true | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
**NARRATION:** A synthetic example. An invented logistics business runs Maximo 7.6.1.3 on SQL SERVER, about three hundred users, nine integrations, sixty reports. Discovery takes six weeks. Building step one, eight. Three rehearsals, six. Live through a month end, six. Step two, twelve. Hypercare, four. Forty-two weeks.
[[KT kinetic | id=S39 | text="Ninety minutes saved one Monday." | motion="stopwatch spins; words stack" | sfx=tick | family=photo | photo_kw="server room cold aisle" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
The best ninety minutes they spent: the empty-string profile.
[[T08 metric | id=S40 | text="What the profile found" | motion="counter: 41 columns; 2 interfaces writing blanks; 0 load failures at cutover" | sfx=tick | beats=4.6;9.2;13.8;18.4;23;27.6;32.2 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
It found forty-one columns and two interfaces writing blanks every night. They fixed the interfaces first, cleaned the data on SQL SERVER, and the cutover load ran without a single constraint error. Their one real defect came from somewhere else: a KPI on a Start Center used plus to join two strings. It showed a number on SQL SERVER and an error on ORACLE. It was found in the second rehearsal, because the test script said: open every Start Center as a real user from each security group, not as the administrator.

---

## 10. Close

[[CW chapter_wipe | id=S41 | chapter=10 | text="Close" | hold=0.6 | sfx=whoosh]]
[[T03 pip | id=S42 | pip=Mark | main="twin consoles return, both showing 3,418; five habit chips tick: empty strings, case, functions, dates, trailing spaces" | text="Recap: five habits, three plumbing checks" | motion="Mark picture-in-picture; chips tick on each spoken item" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
**MARK:** To recap. Decide with reasons that hold up. Profile empty strings before the load. Fix case-dependent literals. Translate the dialect where SQL hides as data. Don't copy the database properties, reset the sequences, keep the software identical. Reconcile business answers. Then upgrade on ORACLE.
[[T02 presenter | id=S43 | slot=[MARK ON SCREEN] | layout=full frame, Mark at desk | text="Next: Java or automation scripts?" | motion="push-in; next card slides in" | beats=4.2;8.4;12.6 | family=drawn]]
Next time: the same business rule written three ways. Forty lines of Java and a rebuild, or six lines of script that are live in a minute. Which one survives Java 25? The full article, with the scripts, is on our website.
[[EC end_card | id=S44 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="Java or Automation Scripts? Customising Maximo and Maximo Application Suite 9.2" | disclaimer="General information only. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in; music rises"]]
**NARRATION:** Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S11:
    columns: ["SQL SERVER", "ORACLE"]
    rows:
      - ["INSERT ''", "empty value", "NULL"]
      - ["WHERE col = ''", "finds rows", "finds nothing"]
      - ["NOT NULL column holding ''", "accepted", "load fails"]
  S14:
    code: |
      -- SQL SERVER, read-only: generate the counts for each character column
      SELECT 'SELECT ''' + TABLE_NAME + ''' t, ''' + COLUMN_NAME + ''' c, COUNT(*) n, SUM(CASE WHEN DATALENGTH('
             + COLUMN_NAME + ') = 0 THEN 1 ELSE 0 END) zero_length FROM '
             + TABLE_SCHEMA + '.' + TABLE_NAME + ' WHERE ' + COLUMN_NAME + ' = '''' UNION ALL'
        FROM INFORMATION_SCHEMA.COLUMNS
       WHERE TABLE_SCHEMA = 'dbo' AND DATA_TYPE IN ('varchar','nvarchar','char','nchar');
  S16:
    columns: ["SQL SERVER (CI collation)", "ORACLE (default)"]
    rows:
      - ["status = 'appr'", "3,418 rows", "0 rows"]
      - ["status = 'APPR'", "3,418 rows", "3,418 rows"]
  S20:
    code: |
      -- SQL SERVER
      SELECT TOP 10 wonum, ISNULL(description,'') + ' / ' + siteid
        FROM workorder WHERE reportdate > GETDATE() - 30;
      -- ORACLE
      SELECT wonum, NVL(description,'') || ' / ' || siteid
        FROM workorder WHERE reportdate > SYSDATE - 30
       FETCH FIRST 10 ROWS ONLY;
  S23:
    drawers: ["Saved queries", "Relationships", "Conditions", "Escalations", "Workflow conditions", "Data restrictions", "KPIs and Start Center result sets", "Report data sets and scripts"]
  S27:
    counters:
      - {label: "Columns holding empty strings", value: 41, colour: red}
      - {label: "Case-dependent clauses", value: 63, colour: amber}
      - {label: "Dialect fixes", value: 118, colour: slate}
  S30:
    groups: ["Open WOs by site", "Stock value", "Assets by status", "Open PO value"]
    series:
      - {name: "SQL SERVER", values: [9214, 1.62, 48210, 0.74]}
      - {name: "ORACLE", values: [9214, 1.62, 48210, 0.74]}
  S38:
    phases: [["Discovery", 6], ["Step one build", 8], ["Three rehearsals", 6], ["Live through a month end", 6], ["Step two", 12], ["Hypercare", 4]]
  S40:
    counters:
      - {label: "Columns with empty strings", value: 41, colour: amber}
      - {label: "Interfaces writing blanks", value: 2, colour: red}
      - {label: "Constraint errors at cutover", value: 0, colour: green}
```
