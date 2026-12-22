---
title: MAS92 ORACLE to DB2, scene cues v4 (rewrite 22 Dec 2026)
clearance: public
families: "addendum 22 Dec: every scene tagged family=drawn|photo|slide; photo scenes carry query and fallback"
engine: renderer/v3 (cues_v3_plan.py -> director.py -> gate_v3.py)
series_position: "after Pre-Migration Discovery"
next_title: "Moving BIRT and Cognos Reports to DB2"
---

# Moving IBM Maximo 7.6.1.x from ORACLE to DB2

**Series:** Moving to Maximo Application Suite 9.2. **Presenter:** Mark (AI-generated presenter, labelled on screen). **Challenger:** placeholder voice "Challenger" (no name, no face).
**Format:** long, 16:9 1920x1080, target 13:30 including the 20 s end card.
**Own look:** opening = a workload report whose rows fade out one by one while a green "Load complete" banner stays on screen. Hero diagram = an iceberg: tables above the water, SQL stored as data below. Signature device = split-screen consoles, ORACLE left (red frame), DB2 right (blue frame), running the same statement. Motif: dual console frames. No episode numbers on screen.
**Palette:** ORACLE #C62828, DB2 Maximo blue #1F5FBF, amber #E0A100, green #2E7D32, navy #0B1726, off-white #F5F7FA. Fonts Inter / JetBrains Mono.
**Asset policy:** Pexels, Pixabay or Unsplash only; no logos, no recognisable people, no real sites; log in assets/manifest.csv. Organisations synthetic, tagged "Synthetic example". SQL panels tagged "Illustrative: test on your release".

---

## 0. Hook

### Part 1: Hook and roadmap
[[T01 hook_burst | id=O01 | family=photo | text="Load complete. 140 people missing." | broll="Slow push on a laptop screen showing an abstract table with rows, out of focus, dark office" | kw="laptop screen table dark office; spreadsheet screen blur" | src="Pexels video" | motion="green 'Load complete: 0 errors' banner; below it a workload report's rows fade out one by one; counter 900 drops to 760" | beats=0.5;1.5;2.5;3.5 | sfx=whoosh | query="laptop screen table dark office" | fallback="drawn illustration: Load complete. 140 people missing. (engine plate, same caption)"]]
**MARK:** The data load finished with zero errors. The next morning, the workload report was missing a hundred and forty engineers.
[[T02 presenter | id=O02 | family=drawn | slot=[MARK ON SCREEN] | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="The copy succeeds. Everything around it is at risk." | motion="name card slides in; AI label top right; dual console frames glow behind" | beats=0.5;4.8;9.2]]
I'm Mark, an AI-generated presenter. Moving Maximo from ORACLE to DB2 is rarely defeated by the data copy. It is defeated by everything around it.
[[TS title_slide | id=O03 | family=slide | text="Moving IBM Maximo 7.6.1.x from ORACLE to DB2" | series="Moving to Maximo Application Suite 9.2" | subtitle="Same release first. Find the SQL. Prove the answers." | motion="title splits: ORACLE half slides out red, DB2 half slides in blue" | beats=0.6;1.6]]
Here is how to move Maximo 7.6.1 from ORACLE to DB2 without those mornings.
[[T14 timeline | id=O04 | family=slide | text="What you will get" | steps="Same release, identical software; The rehearsed runbook; Empty strings and NULL; Dates that lie; Joins, trees, row limits; Locks and statistics; Sequences, properties, search; The go-live checklist" | motion="roadmap line draws; eight milestones pop as named" | beats=0.8;2.9;4.9;7.0;9.0;11.1;13.1;15.2]]
We cover the order of the move, a runbook rehearsed three times, the five SQL traps that never raise an error, locks and statistics, the three settings that catch experienced teams, and the checklist we would want signed before go-live.

---

## 1. Same release, identical software

### Part 2: Same release, and the runbook
[[CW chapter_wipe | id=O05 | family=drawn | text="Same release, identical software" | hold=0.5 | sfx=whoosh | motion="0.6 s split-console wipe"]]
[[T05 migration_path | id=O06 | family=drawn | text="One change at a time" | steps="Maximo 7.6.1 on ORACLE; Maximo 7.6.1 on DB2; Maximo Application Suite 9.2 on DB2" | motion="three isometric blocks; database block morphs red to blue first; then the application block morphs; a 'stabilise' flag plants between them" | beats=1.0;4.6;8.1;11.7;15.2;18.8]]
IBM's upgrade to Maximo Manage keeps your database engine. An ORACLE-based Maximo upgrades to an ORACLE-based Manage. So a move to DB2 is its own project, and when discovery says the database code is manageable, the cleanest order is: move to DB2 on the same release, stabilise, then upgrade.
[[KT kinetic | id=O07 | family=drawn | text="One change. One cause." | motion="two words punch in; a single cause arrow points to a single defect" | sfx=tick | beats=0.8;4.0]]
One change at a time means every defect has one obvious cause.
[[T07 comparison | id=O08 | family=slide | pip=Mark | text="Identical means identical" | cols="ORACLE source; DB2 target" | rows="Base release / same; Fix pack and interim fixes / same; Industry solutions and add-ons / same; Customisation archive / same build" | motion="rows tick green one by one; one row flashes red 'newer fix pack' then corrects; Mark PiP lower right" | beats=1.0;4.4;7.8;11.2;14.6;18.0]]
The precondition everyone underestimates is identical software on both sides: same release, same fix pack, same interim fixes, same add-ons, same customisation archive. A target built from a slightly newer fix pack can carry a different attribute definition, and the load fails on a column nobody touched.
[[T12 code | id=O09 | family=slide | text="Prove it, don't assume it" | lang=sql | motion="query types: compare MAXATTRIBUTE between source and target; differences appear as three amber rows; then zero" | beats=1.0;4.5;8.0;11.5;15.0;18.5;22.0 | label="Illustrative: test on your release"]]
So prove it. Compare installed product versions, then compare MAXOBJECT, MAXATTRIBUTE and MAXRELATIONSHIP row by row. Every difference is explained or fixed before the first load, because a load into mismatched metadata fails late and expensively. Agree collation, case sensitivity and time zone at the same time, because those break a migration without a single error message.
[[T15 challenger | id=O10 | family=drawn | who=[CHALLENGER] | text="Maximo supports both. Why not just copy the tables?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=0.8;5.2]]
**[CHALLENGER]:** Maximo supports both databases. Why not just copy the tables across and switch the connection?
[[PH photo | id=O11 | family=photo | text="The copy succeeds. Tickets arrive later." | photo="Full-bleed: a stack of paper tickets on a spike, shallow focus, warm light" | kw="paper tickets stack; receipts spike desk" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.4;8.0;11.6;15.2 | query="paper tickets stack" | fallback="drawn illustration: The copy succeeds. Tickets arrive later. (engine plate, same caption)"]]
**MARK:** Because the copy succeeds, and the problems arrive weeks later, one ticket at a time. The standard application code does not care which database sits underneath. The SQL people wrote by hand and saved inside Maximo cares a great deal.
[[T04 architecture | id=O11b | family=drawn | text="The iceberg" | motion="iceberg draws: above the waterline 'tables and data' in blue; below it, layers appear one by one in red: relationship where clauses, saved queries, conditions, escalations, KPIs, automation scripts, report data sets" | beats=1.0;4.3;7.6;10.9;14.1;17.4;20.7;24.0]]
Think of an iceberg. Above the water are the tables, which every tool copies perfectly. Below it is SQL stored as data: relationship where clauses, saved queries, conditions, escalations, start centre KPIs, automation scripts and report data sets. It all moves as data, so the move succeeds, and each piece waits until someone uses it. Discovery counted it. This video fixes it.

---

## 2. The rehearsed runbook

[[CW chapter_wipe | id=O12 | family=drawn | text="The rehearsed runbook" | hold=0.5 | sfx=whoosh | motion="0.6 s split-console wipe"]]
[[BR broll | id=O12b | family=photo | text="Move less, move it cleanly" | broll="Movers carrying cardboard boxes through an empty office, faces not visible, motion blur" | kw="office move boxes; moving boxes empty office" | src="Pexels video" | motion="slow push; caption lower left" | beats=0.8;4.5;8.2;11.8;15.5;19.2 | query="office move boxes" | fallback="drawn illustration: Move less, move it cleanly (engine plate, same caption)"]]
How do the rows actually move? With an ETL tool your team already trusts, loading into the schema Maximo created. Archive history you no longer need before you move, because every year you leave behind is a year you do not load, reconcile or wait for on the cutover weekend.
[[T13 checklist | id=O13 | family=slide | text="Runbook, in order" | items="Freeze configuration; Let Maximo create the DB2 schema; Apply identical customisations; Compare metadata; Load the data; Restore DB2 system properties; Fix stored SQL; Statistics and rebind; Reset sequences last; Integrity Checker clean; Reconcile with the business" | motion="items tick on the spoken word; progress ring fills" | sfx=tick | beats=0.8;4.3;7.8;11.3;14.7;18.2;21.7;25.2]]
The runbook has a fixed order. Freeze configuration. Let Maximo create the empty DB2 schema itself, never by translating ORACLE table definitions by hand. Apply identical customisations, compare metadata, load the data. Then the steps people forget: restore the DB2 system properties, fix the stored SQL, refresh statistics, reset sequences as the very last data step, and run the Integrity Checker until it is clean.
[[T09 chart | id=O14 | family=drawn | text="Three rehearsals, three jobs" | motion="three bars: rehearsal one 'defects found' tall red; rehearsal two 'fixes proven' green; rehearsal three 'timing proven' with a stopwatch counting to 31 hours" | beats=1.0;4.5;8.1;11.6;15.1;18.6;22.1;25.7;29.2 | illustrative=true | sfx=tick]]
Then rehearse the whole thing three times. The first rehearsal finds the problems. The second proves the fixes. The third proves the timing, end to end, with the people who will run the cutover. Skip one, and you learn the real timing on the cutover weekend. Set go and no-go points with a named decision maker, and keep the ORACLE source untouched until sign-off, so going back is always a connection change, not a restore.
[[KT kinetic | id=O15 | family=drawn | text="Reconcile answers, not rows." | motion="row-count badges fade; a business total badge stamps on" | sfx=tick | beats=0.8;5.2;9.6]]
And reconcile with business answers, not row counts. Open work orders by site, labour hours this month, stock value by storeroom: totals the business already trusts.

---

## 3. Empty strings and NULL

### Part 3: The SQL traps
[[CW chapter_wipe | id=O16 | family=drawn | text="Empty strings and NULL" | hold=0.5 | sfx=whoosh | motion="0.6 s split-console wipe"]]
[[T12 code | id=O16b | family=slide | text="Can DB2 pretend to be ORACLE?" | lang=shell | motion="registry command types in; a panel of compatibility bits lights up; three bits (NUMBER, VARCHAR2, DATE) get padlocks labelled 'only when the database is created'" | beats=1.0;4.6;8.3;11.9;15.5;19.1;22.8;26.4 | label="Illustrative: test on your release"]]
First, the question everyone asks: can DB2 simply pretend to be ORACLE? There is a registry setting, the DB2 compatibility vector, with an ORACLE profile. But the parts that matter most, ORACLE number, string and date behaviour, only take effect when a database is created. A Maximo database on DB2 is normally created without them, and retrofitting them would change how every table treats dates and empty strings.
[[KT kinetic | id=O16c | family=drawn | text="Portable SQL. Not a flag." | motion="a toggle switch greys out; words punch in" | sfx=tick | beats=0.8;5.6]]
So the reliable answer is SQL you rewrite and test yourself, portable where possible, not a compatibility flag.
[[T12 code_diff | id=O17 | family=slide | text="Same statement, two answers" | lang=sql | motion="split consoles: left ORACLE returns 'JOHN'; right DB2 returns NULL for the same concatenation; the missing last name highlights" | beats=1.0;4.6;8.3;11.9;15.6;19.2 | label="Illustrative: test on your release"]]
Trap one. On ORACLE an empty string is NULL, and when you concatenate text with the double pipe, a NULL simply disappears. A first name joined to a missing last name still gives you the first name. On DB2, anything concatenated with NULL becomes NULL. The whole label is gone.
[[BR broll | id=O18 | family=photo | text="Synthetic example: a port operator" | broll="Container port cranes at dusk from above, slow drone drift, no signage" | kw="container port cranes aerial; port terminal drone" | src="Pexels video" | motion="slow drift; 'Synthetic example' tag top left" | beats=0.8;4.4;8.0;11.6;15.2 | query="container port cranes aerial" | fallback="drawn illustration: Synthetic example: a port operator (engine plate, same caption)"]]
That is our opening story. A synthetic port operator ran its first rehearsal, and the workload report built each engineer's display name by concatenation. Engineers with no middle name or no team code dropped out. No error, just fewer people.
[[T11 pitfall | id=O19 | family=drawn | text="Empty-string comparisons flip" | fix="Fix: COALESCE each part, then TRIM; search for = '' everywhere" | motion="card shows WHERE col = ''; on ORACLE it matches nothing, on DB2 it suddenly matches; card shakes; flips to the fix" | beats=0.8;4.4;8.0;11.6;15.2]]
The fix is simple: wrap each nullable part in COALESCE and trim the result. And search every stored SQL fragment for comparisons with an empty string, two single quotes. On ORACLE those never match anything. On DB2 they suddenly do.

---

## 4. Dates that lie

[[CW chapter_wipe | id=O20 | family=drawn | text="Dates that lie" | hold=0.5 | sfx=whoosh | motion="0.6 s split-console wipe"]]
[[KT kinetic | id=O21 | family=drawn | text="Wrong rows, no error." | motion="calendar icon; words punch in" | sfx=tick | beats=0.8;3.6;6.4]]
Trap two is dates, the most dangerous, because wrong date logic still returns rows. Just the wrong ones.
[[T12 code | id=O22 | family=slide | text="The straightforward translations" | lang=sql | motion="three lines translate in place: SYSDATE to CURRENT TIMESTAMP; TRUNC(SYSDATE) to CURRENT DATE; + 1 to + 1 DAY" | beats=1.0;4.1;7.3;10.4 | label="Illustrative: test on your release"]]
Most translations are mechanical. SYSDATE becomes CURRENT TIMESTAMP. Truncating it to the day becomes CURRENT DATE. Adding a day becomes plus one DAY, written as a labelled duration.
[[T08 metric | id=O23 | family=drawn | text="1 minute = 100. 1 day = 1,000,000." | motion="two counters: a one-minute difference ticks to 100; a one-day difference ticks to 1,000,000; both flash amber" | beats=0.8;4.2;7.7;11.1;14.6;18.0 | sfx=tick]]
One is not. On ORACLE, subtracting two dates gives a number of days. On DB2, subtracting two timestamps gives a packed duration: years, months, days, hours, minutes and seconds squeezed into one number. One minute comes back as one hundred. One day comes back as one million.
[[T11 pitfall | id=O24 | family=drawn | text="Escalation fires on everything" | fix="Fix: reportdate < CURRENT TIMESTAMP - 30 DAYS" | motion="escalation compares the packed number with 30; every work order lights red; card flips to the fix with an index icon" | beats=0.8;4.2;7.6;11.0;14.4;17.8;21.2;24.6;28.0]]
So an escalation for work orders open more than thirty days, translated word for word, compares thirty with those packed numbers. Anything older than about thirty seconds passes. The safe form moves the arithmetic to one side: report date earlier than current timestamp minus thirty days. It is also faster, because it can use the index.
[[PH photo | id=O24p0 | family=photo | text="Data moves. Meaning must too." | photo="Full-bleed real photo: data centre cables blue light close; no identifiable faces, no logos" | kw="data centre cables blue light close" | query="data centre cables blue light close" | fallback="drawn illustration: cable bundle in a rack" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;5.6]]
For a true count of days, subtract DAYS of one date from DAYS of the other.
[[T15 challenger | id=O25 | family=drawn | who=[CHALLENGER] | text="And time zones?" | motion="question card slides in from the left; words appear with the voice; music dips" | beats=0.8;4.8]]
**[CHALLENGER]:** What about time zones, if the old and new servers sit in different places?
[[PH photo | id=O26 | family=photo | text="Test the night the clocks change" | photo="Full-bleed: analogue clock at half past midnight, dark background" | kw="clock midnight dark; analogue clock night" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; minute hand ticks once" | beats=0.8;4.1;7.4;10.6;13.9;17.2 | query="clock midnight dark" | fallback="drawn illustration: Test the night the clocks change (engine plate, same caption)"]]
**MARK:** Agree them before the first rehearsal. If the old server ran on UK time and the new database runs on UTC, records created after go-live sit an hour apart in summer. Test a record created at half past midnight on the night the clocks change.

---

## 5. Joins, trees and row limits

[[CW chapter_wipe | id=O27 | family=drawn | text="Joins, trees and row limits" | hold=0.5 | sfx=whoosh | motion="0.6 s split-console wipe"]]
[[T12 code_diff | id=O28 | family=slide | text="Plus-sign joins become standard joins" | lang=sql | motion="(+) highlights red; the statement rewrites itself into LEFT OUTER JOIN ... ON; the site filter moves into the ON clause with a green tick" | beats=1.0;4.2;7.3;10.5;13.6;16.8 | label="Illustrative: test on your release"]]
Trap three is joins. Older where clauses use the ORACLE plus sign for outer joins. Current DB2 releases accept it, so nothing fails. Rewrite them anyway as LEFT OUTER JOIN, the form every reviewer and every tool understands, and keep any filter on the optional table inside the ON clause. Put it in the WHERE clause, and the outer join quietly becomes an inner one.
[[T04 architecture | id=O29 | family=drawn | text="Trees without CONNECT BY" | motion="location tree draws top-down; CONNECT BY label crosses out; LOCANCESTOR table slides in and every child links straight to building B1 with one join" | beats=1.0;4.6;8.3;11.9;15.6;19.2]]
Hierarchies are trap four. CONNECT BY walks parents and children on ORACLE. On DB2 you could write a recursive query, but Maximo already has a better answer: the ancestor tables. LOCANCESTOR and ASSETANCESTOR hold every parent of every record, so everything under building B1 becomes one join, on any database.
[[T12 code_diff | id=O30 | family=slide | text="Row limits after the sort" | lang=sql | motion="ROWNUM <= 10 before ORDER BY highlights; rewrites to ORDER BY ... FETCH FIRST 10 ROWS ONLY; result list reorders" | beats=1.0;4.6;8.1;11.7;15.2;18.8 | label="Illustrative: test on your release"]]
Trap five is row limits. ROWNUM becomes FETCH FIRST ten ROWS ONLY, placed after the ORDER BY. An old ORACLE query that took ten rows and then sorted them can return different rows after conversion, correctly. When a user says the list changed, check this before raising a defect.
[[T11 pitfall | id=O31 | family=drawn | text="DECODE thinks NULL equals NULL" | fix="Fix: searched CASE with IS NULL; test NULL inputs" | motion="DECODE(status, NULL, 'none') matches; simple CASE WHEN NULL never matches; card flips to the fix" | beats=0.8;4.1;7.4;10.7;14.1;17.4;20.7;24.0]]
And DECODE becomes CASE, with one trap: DECODE treats two NULLs as equal, and a simple CASE does not. Use the searched form, case when status is null, and test the NULL inputs every time.
[[PH photo | id=O31p1 | family=photo | text="Rehearse until it's boring" | photo="Full-bleed real photo: stopwatch on desk close up; no identifiable faces, no logos" | kw="stopwatch on desk close up" | query="stopwatch on desk close up" | fallback="drawn illustration: stopwatch with three laps" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;3.9;6.9;10.0;13.1;16.2;19.2;22.3]]
And do not be reassured when ORACLE functions such as NVL, DECODE, INSTR and TO_CHAR run on DB2. Current DB2 accepts them, but empty strings and date formats still behave the DB2 way. Convert NVL and DECODE to COALESCE and CASE, which run on both. Where DB2 needs its own form, such as LOCATE with its arguments the other way round, or VARCHAR_FORMAT, prepare it separately and test it on the DB2 rehearsal database.

---

## 6. Locks and statistics

### Part 4: Locks, statistics and the last-mile settings
[[CW chapter_wipe | id=O32 | family=drawn | text="Locks and statistics" | hold=0.5 | sfx=whoosh | motion="0.6 s split-console wipe"]]
[[KT kinetic | id=O33 | family=drawn | text="On DB2, locks are real." | motion="padlock icon snaps shut; words punch in" | sfx=tick | beats=0.8;6.0]]
Now the difference users feel first. On ORACLE, readers never block writers. On DB2, locks are real.
[[T09 chart | id=O34 | family=drawn | text="Lock list filling (synthetic)" | motion="gauge fills as row locks accumulate; at 100% the row locks collapse into one table lock; a clock beside it runs from 09:00 to 09:20 with screens greying" | beats=1.0;4.3;7.6;10.9;14.2;17.5;20.8 | illustrative=true | sfx=tick]]
In a synthetic hospital estate, a large month-end report started at nine on the first morning. The lock list filled, row locks escalated to a table lock, and the lock timeout was still minus one, which on DB2 means wait forever. Twenty minutes later, screens froze across three sites. No error. Users simply waited.
[[T13 checklist | id=O35 | family=slide | text="Day-one lock settings" | items="Finite lock timeout; Escalation monitoring from day one; Heavy reports on a read-only standby; IBM's Maximo registry settings, tested" | motion="items tick; the standby item shows a small HADR icon" | sfx=tick | beats=0.8;4.3;7.7;11.2;14.7;18.1;21.6]]
Set a finite lock timeout. Monitor lock escalations from day one. Move heavy reports to a read-only standby, which DB2 HADR can provide, so month-end reporting never competes with the people closing work orders. IBM's Maximo tuning guidance for DB2 also lists registry settings that reduce reader and writer contention; test them on your own workload.
[[T07 comparison | id=O36 | family=slide | text="Freshly loaded = no statistics" | cols="Before RUNSTATS; After RUNSTATS and rebind" | rows="Optimiser guesses / Optimiser knows; Slow screens / Normal screens; 'DB2 is slow' / Performance test can start" | motion="left column greys, right column fills blue row by row" | beats=1.0;4.7;8.4;12.1;15.8;19.5;23.2]]
Statistics come next. A freshly loaded DB2 database has none, the optimiser guesses, screens are slow, and people blame DB2. Run RUNSTATS on every table and index, rebind the packages, and only then start performance testing. Then compare the slowest screens and the heaviest cron tasks against timings you captured on ORACLE, so the conversation is about numbers, not impressions.
[[PH photo | id=O37 | family=photo | text="Leave room on the page" | photo="Full-bleed: a full bookshelf with one gap at the end, soft light" | kw="full bookshelf gap; packed shelf books" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 105%; caption lower left" | beats=0.8;4.8;8.8;12.8 | query="full bookshelf gap" | fallback="drawn illustration: Leave room on the page (engine plate, same caption)"]]
And check row widths. DB2 stores a row inside one page, so wide, heavily customised tables need larger pages, and adding attributes later can fail on a table already near the limit. Leave headroom.

---

## 7. Sequences, properties and search

[[CW chapter_wipe | id=O38 | family=drawn | text="Sequences, properties and search" | hold=0.5 | sfx=whoosh | motion="0.6 s split-console wipe"]]
[[T08 metric | id=O39 | family=drawn | text="Duplicate key at 06:02" | motion="clock counter runs to 06:02; sequence value 120,400 sits below the table maximum 121,050; red collision flash" | beats=0.8;4.5;8.3;12.0;15.7;19.5;23.2 | illustrative=true | sfx=tick]]
Three settings catch experienced teams. First, sequences. MAXSEQUENCE lists every sequence and the column it feeds, and after the load each one must restart above the highest value already used. In a synthetic transport operator, the reset ran before the final delta load.
[[PH photo | id=O39p2 | family=photo | text="The business checks totals" | photo="Full-bleed real photo: calculator and printed ledger; no identifiable faces, no logos" | kw="calculator and printed ledger" | query="calculator and printed ledger" | fallback="drawn illustration: ledger page with totals" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;6.0]]
The first service request on go-live morning failed with a duplicate key at two minutes past six.
[[KT kinetic | id=O40 | family=drawn | text="Reset sequences last." | motion="words punch in; a 'last step' tab pins to the end of the runbook" | sfx=tick | beats=0.8;5.6]]
Reset sequences as the very last data step, with a safety margin, and keep the evidence.
[[T04 architecture | id=O41 | family=drawn | text="Properties travel with the data" | motion="mxe.db property tiles flow from the ORACLE box to the DB2 box and turn red; a 'clean DB2 install' box exports its own tiles, which replace the red ones after the load" | beats=1.0;4.5;8.1;11.6;15.2]]
Second, database properties. Maximo keeps database-specific system properties, the mxe dot db family, in its own tables. Copy the data, and DB2 receives ORACLE settings.
[[PH photo | id=O41p3 | family=photo | text="First morning after go-live" | photo="Full-bleed real photo: office at sunrise empty desks; no identifiable faces, no logos" | kw="office at sunrise empty desks" | query="office at sunrise empty desks" | fallback="drawn illustration: empty office at dawn" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;5.2]]
Export them from a clean DB2 installation before the load, and restore them straight after.
[[T11 pitfall | id=O42 | family=drawn | text="Description search fails at 08:00" | fix="Fix: configure DB2 text search, or switch to wildcard" | motion="search box returns an error; card flips; TEXT attributes listed with a toggle to WILDCARD" | beats=0.8;4.0;7.2;10.4;13.6]]
Third, search. Every attribute with search type TEXT used ORACLE Text. On DB2 it needs text search configured, or a switch to wildcard search for those attributes. Otherwise, the description search fails on the first morning.

---

## 8. The go-live checklist

[[CW chapter_wipe | id=O43 | family=drawn | text="The go-live checklist" | hold=0.5 | sfx=whoosh | motion="0.6 s split-console wipe"]]
[[T06 matrix | id=O44 | family=slide | text="Signed before the switch" | cols="Done; Evidence" | rows="Identical software; Stored SQL classified; NULL and dates rewritten; Lock timeout and monitoring; Statistics and rebind; Sequences after final delta; Properties restored; Integrity Checker clean; Reports compared on totals" | motion="grid builds row by row; each row gets a tick and an evidence chip" | beats=1.0;4.4;7.9;11.3;14.7;18.2;21.6]]
Bring it together into the checklist we would want signed before anyone switches the connection. Identical software. Every stored SQL fragment searched and classified. Concatenation and dates rewritten. Lock timeout and monitoring agreed. Statistics refreshed. Sequences reset after the final delta. Properties restored. Integrity Checker clean. And every custom report compared on totals, not just opened.
[[T15 challenger | id=O45 | family=drawn | who=[CHALLENGER] | text="Only one habit. Which one?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=0.8;4.4]]
**[CHALLENGER]:** If I could keep only one habit from all of this, which one?
[[KT kinetic | id=O46 | family=drawn | text="Same question. Both systems." | motion="two consoles ask the same business question; answers differ; a red difference badge pops" | sfx=tick | beats=0.8;4.1;7.3;10.6;13.9;17.1;20.4]]
**MARK:** Ask the old and the new systems the same business question, and compare the answers. None of today's failures produced an error. Every one was caught that way. And keep the old system available, read-only, for a few weeks after go-live, so that question can still be asked when someone doubts a number.

---

## 9. Close

### Part 5: Close
[[CW chapter_wipe | id=O47 | family=drawn | text="Close" | hold=0.5 | sfx=whoosh | motion="0.6 s split-console wipe"]]
[[BR broll | id=O48 | family=photo | text="Same release. Find the SQL. Prove the answers." | broll="Slow dolly along a quiet server aisle, blue light" | kw="server aisle dolly blue; data centre aisle slow" | src="Pexels video" | motion="dolly; three takeaways type in one by one" | beats=0.8;5.0;9.2 | query="server aisle dolly blue" | fallback="drawn illustration: Same release. Find the SQL. Prove the answers. (engine plate, same caption)"]]
Three takeaways. Move the database on the same release. Find the SQL stored as data before it finds you. Prove business answers, not row counts.
[[T03 pip | id=O49 | family=drawn | pip=Mark | main="recap list builds; the metro line returns with the next station 'Reports to DB2' pulsing; a report icon lifts a mask to reveal SQL" | text="Next: BIRT and Cognos reports to DB2" | motion="Mark PiP lower right; recap builds; next station pulses" | beats=1.0;4.8;8.5;12.3;16.1;19.8;23.6]]
**MARK:** The full guide, with every side-by-side example, is on scaitechs.com. Next, Mei takes the reports: every BIRT and Cognos data set is SQL in disguise, and the ones that run are more dangerous than the ones that fail.
[[EC end_card | id=O50 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="Next: Moving BIRT and Cognos Reports to DB2" | pointers="Playlist: Moving to Maximo Application Suite 9.2; guide on scaitechs.com" | disclaimer="General information only, not professional advice. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; next tile pulses" | beats=1.5;3.0]]
**MARK:** Thanks for watching. Every company here was synthetic, and the presenter is AI-generated, so validate with the vendor's documentation and your own tests.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  O04:
    milestones: ["Same release", "Runbook", "Empty strings and NULL", "Dates", "Joins, trees, row limits", "Locks and statistics", "Sequences, properties, search", "Go-live checklist"]
  O06:
    stages: ["Maximo 7.6.1 on ORACLE", "Maximo 7.6.1 on DB2", "Maximo Application Suite 9.2 on DB2"]
  O09:
    code: |
      -- run on both databases, compare the outputs
      SELECT objectname, attributename, maxtype, length, scale, required
      FROM   maxattribute
      ORDER  BY objectname, attributename;
  O14:
    illustrative: true
    bars:
      - {label: "Rehearsal 1: defects found", value: 37}
      - {label: "Rehearsal 2: fixes proven", value: 37}
      - {label: "Rehearsal 3: end-to-end hours", value: 31}
  O17:
    left:  "SELECT firstname || ' ' || middlename || ' ' || lastname FROM person  -- ORACLE: 'JOHN  SMITH'"
    right: "same statement on DB2 -> NULL when middlename IS NULL"
    fix:   "TRIM(COALESCE(firstname,'') || ' ' || COALESCE(middlename,'') || ' ' || COALESCE(lastname,''))"
  O22:
    code: |
      -- DB2 forms: they do not run on ORACLE
      SYSDATE              ->  CURRENT TIMESTAMP
      TRUNC(SYSDATE)       ->  CURRENT DATE
      reportdate + 1       ->  reportdate + 1 DAY
  O23:
    counters:
      - {label: "1 minute difference (DB2 timestamp duration)", value: 100}
      - {label: "1 day difference (DB2 timestamp duration)", value: 1000000}
  O24:
    wrong: "(CURRENT TIMESTAMP - reportdate) > 30"
    right: "reportdate < CURRENT TIMESTAMP - 30 DAYS"
    days:  "DAYS(CURRENT TIMESTAMP) - DAYS(reportdate)"
  O28:
    before: "WHERE wo.location = l.location(+) AND l.siteid(+) = 'B1'"
    after:  "FROM workorder wo LEFT OUTER JOIN locations l ON l.location = wo.location AND l.siteid = 'B1'"
  O30:
    before: "SELECT * FROM workorder WHERE ROWNUM <= 10 ORDER BY reportdate DESC"
    after:  "SELECT * FROM workorder ORDER BY reportdate DESC FETCH FIRST 10 ROWS ONLY"
  O34:
    illustrative: true
    gauge: {label: "Lock list used", from: 20, to: 100, unit: "%"}
    clock: ["09:00", "09:20"]
  O39:
    counters:
      - {label: "Sequence next value", value: 120400}
      - {label: "Highest value in table", value: 121050}
  O44:
    columns: ["Done", "Evidence"]
    rows: ["Identical software", "Stored SQL classified", "NULL and dates rewritten", "Lock timeout and monitoring", "Statistics and rebind", "Sequences after final delta", "Properties restored", "Integrity Checker clean", "Reports compared on totals"]
```
