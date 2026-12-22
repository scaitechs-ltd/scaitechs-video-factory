---
title: a2_nt01 scene-cue script v4.0 (Visual Standard v3 engine format)
episode_key: a2_nt01
clearance: public
author: Flavio Negri
presenter: Mark (AI-generated presenter)
standard: SCAITECHS Video Visual Standard v3 (engine origin/visual-v3-engine, parser tools/mas92_v3_from_scenecues.py)
next: "Two Moves Again: Maximo 7.6.1.x From SQL SERVER to ORACLE, Then Maximo Application Suite 9.2"
identity: "hero diagram = departure-style GATE BOARD; opening = Monday-morning number mismatch; accent IBM blue #1F5FBF with ORACLE red #C62828 tokens"
---

# Two Moves, Not One: Maximo 7.6.1.x on ORACLE to DB2, Then Maximo Application Suite 9.2

**Series:** IBM Maximo and Maximo Application Suite. **Area:** Solution Architecture, Migration and Modernisation. **Presenter:** Mark, AI-generated, labelled on screen. **Challenger:** placeholder "Challenger" (voice to be confirmed).
**Look:** deep navy #0B1726, IBM blue #1F5FBF, ORACLE tokens #C62828, DB2 tokens blue, slate #8A99AD for neutral. Inter / JetBrains Mono. Every organisation and number in scenarios is synthetic and carries the tag "Synthetic example". Code panels carry "Illustrative, confirm for your release".
**Own identity:** the gate board (airport departure-board style, seven rows that flip from AMBER to GO) is this episode's hero diagram and returns in chapters 3, 5 and the close. No sibling uses it.
**Visual families (addendum 22 Dec 01:40):** every scene cue carries `family=drawn|photo|slide`. Never more than two scenes in a row from one family (chapter wipes, title and end card excluded); at least 8 photo and 6 slide scenes. Photo scenes carry a stock search query (`kw=` or `photo_kw=`, Pexels or Pixabay only (owner decision 22 Dec), no identifiable faces, no third-party logos) and a drawn fallback; slide scenes are version-1-style multi-box slides, animated (boxes enter one by one, highlight moves, boxes slide or scale).

## How to read this file
Same conventions as the MAS92 Ep00 v3.1 cue file: cues in double square brackets are stripped before TTS; a scene cue opens a scene; `[[+ ...]]` is a build step on the first word after it; payloads are in the YAML block at the end.

---

## 0. Hook

[[T01 hook_burst | id=S01 | text="Monday. Two numbers. One question." | broll="Full-bleed: office desk at dawn, monitor glow, coffee cup, no readable screens" | kw="office dawn monitor; early morning desk" | src="Pexels" | motion="push-in; two big counters slam in, 18,412 and 18,377, the second flashes red; a question mark drops between them" | beats=0.8;1.8;2.8;3.6 | sfx=whoosh | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** Monday morning. On Friday, just over eighteen thousand four hundred open work orders. Today, thirty-five fewer. Over the weekend you changed the database and upgraded Maximo. So which of the two moves lost them?
[[TS title_slide | id=S02 | text="Two Moves, Not One" | subtitle="Maximo 7.6.1.x on ORACLE to DB2, then Maximo Application Suite 9.2" | motion="title slides in; a single arrow splits into two arrows with a gap between them"]]
You can't tell. That's the whole argument of this video.

---

## 0B. Roadmap

[[T02 presenter | id=S03 | slot=[MARK ON SCREEN] | layout=split, Mark left, gate board teaser right | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="One change at a time" | motion="gentle push-in; AI label top right" | beats=4;8;12 | family=drawn]]
**MARK:** I'm Mark, an AI-generated presenter. In the next thirteen minutes you'll get a route you can defend in front of a steering board: why the database move and the upgrade must be two separate projects, the support clock you're racing,
[[T14 timeline | id=S04 | text="What you'll get" | steps="Why two moves; The support clock; Seven gates; Step one on DB2; Proving it; Step two; A worked timeline" | motion="line draws left to right; seven milestones pop as named" | beats=0.6;1.2;1.8;2.4;3.0;3.6 | family=drawn]]
seven gates with the evidence each one needs, the three queries to run this week, how to prove step one before you start step two, what changes when you upgrade on DB2, and a worked timeline you can steal. Stay for that timeline: for many teams watching this, it no longer fits the calendar, and you'll see exactly why.

---

## 1. Why two moves

[[CW chapter_wipe | id=S05 | chapter=1 | text="Why two moves" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S06 | text="One variable at a time" | photo="Full-bleed: laboratory bench with two test tubes, one labelled, shallow focus" | kw="laboratory test tubes; science experiment bench" | src="Pexels" | motion="Ken Burns 100 to 106%" | beats=4.8;9.6;14.4;19.2 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** Every engineer knows the rule from school chemistry: change one variable at a time, or you learn nothing from the result. Migrations are experiments with a deadline. If the database engine and the application release both change on the same weekend, every defect on Monday has two possible parents, and your test team has to prove the innocence of both.
[[T05 migration_path | id=S07 | text="Two moves, two proofs" | from="Maximo 7.6.1.x on ORACLE" | to="Maximo Application Suite 9.2 on DB2" | steps="Maximo 7.6.1.x on ORACLE; Maximo 7.6.1.x on DB2; Maximo Application Suite 9.2 on DB2" | motion="route draws; a proof stamp lands on the middle stage; a crossed-out diagonal shortcut fades in and is struck through" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
Step one moves the same Maximo release from ORACLE to DB2. Nothing else changes: same fix pack, same customisations, same reports.
[[+ step=2 | text="Prove it"]]
You prove it in production, through at least one month end.
[[+ step=3 | text="Then upgrade"]]
Step two upgrades that proven DB2 system to Maximo Application Suite 9.2, on the same database engine.
[[KT kinetic | id=S08 | text="Not a preference. A rule." | motion="words punch in; red rule line underlines 'rule'" | sfx=tick | beats=2.8 | family=drawn]]
And this isn't just good manners. IBM's upgrade path keeps the database family fixed.
[[T07 comparison | id=S09 | text="One weekend or two steps?" | cols="Both moves in one weekend; Two steps" | rows="Root cause of a mismatch: guess / known; Rollback: both moves / one move; Test scope: everything twice / one change each" | motion="split screen; left column greys out row by row; right column gets green ticks" | beats=1.5;3.0;4.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
You can't take an ORACLE 7.6 database and come out of the upgrade on DB2. The engine change is a migration of its own, before or after the upgrade. Before is almost always better, because then step two is a plain upgrade that the vendor documents and supports.

---

## 2. The support clock

[[CW chapter_wipe | id=S10 | chapter=2 | text="The support clock" | hold=0.6 | sfx=whoosh]]
[[T14 timeline | id=S11 | text="The dates that set your pace" | steps="Apr 2022: end of support announced; 30 Sep 2025: base support ends; Jun 2026: Maximo Application Suite 9.2 available; 30 Apr 2027: dual support ends" | motion="horizontal strip from 2022 to 2027; playhead slides to 'today, Dec 2026'; the last milestone pulses amber" | beats=1.0;2.5;4.0;5.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Now the clock. IBM announced the end of support for Maximo 7.6.1 in April twenty twenty-two. Base support ended on the thirtieth of September twenty twenty-five. Maximo Application Suite 9.2 has been available since June twenty twenty-six. And the dual-support arrangement, which lets suite licence holders keep running 7.6.1 while they migrate, ends on the thirtieth of April twenty twenty-seven.
[[T11 pitfall | id=S12 | text="Pitfall: 'we'll just buy extended support'" | fix="Fix: check eligibility. IBM's terms named 7.6.1.3 or later" | motion="card shakes; flips to blue fix card with a fix pack chip '7.6.1.3'" | beats=4.1;8.2;12.2;16.3 | family=drawn]]
Here's the trap. Teams assume they can buy more support and relax. But the one paid year of extended support ran out in September twenty twenty-six. What can remain is sustained support: help with known problems and existing fixes, but no new ones. And when IBM announced the end of support, the conditions for extended and sustained support included being on 7.6.1.3 or later, current on subscription, and with an upgrade roadmap in preparation. A system on 7.6.1.2 doesn't meet the first condition.
[[KT kinetic | id=S13 | text="Fix pack: a real decision." | motion="words stack; fix pack chip spins once" | sfx=tick | beats=3.2 | family=drawn]]
So the fix pack becomes your first real decision. More on that at the first gate.
[[PH photo | id=S13b | text="A 7.6.1.2 site, today" | photo="Full-bleed: hourglass on a desk beside a laptop, shallow focus" | kw="hourglass desk laptop; sand timer office" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; sand runs" | beats=4.5;9.1;13.6;18.1;22.7 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
If you're still on 7.6.1.2 today, you're running without vendor fixes for the application or its middleware. That's a security conversation as much as a functional one, and it belongs in the business case, written down, with a date. And if your suite licence came through a trade-up, read its terms for the migration deadline: that date belongs on the first slide of the plan, not the last.

---

## 3. Seven gates

[[CW chapter_wipe | id=S14 | chapter=3 | text="Seven gates" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S15 | text="The gate board" | motion="departure-board rows flip in one by one: G1 to G7, each AMBER; row text as listed in payload; flap sound per row" | beats=0.8;1.6;2.4;3.2;4.0;4.8;5.6 | family=drawn]]
**NARRATION:** A gate is a meeting with a recorded decision, based on evidence that exists before the meeting starts. Seven of them carry this route.
[[+ step=2 | text="G1 Fix pack first?"]]
Gate one: apply 7.6.1.3 on ORACLE before anything else? My default is yes, unless IBM confirms in writing that you don't need it for support or for the upgrade. It costs a few weeks and removes a question that would otherwise hang over every later gate.
[[+ step=3 | text="G2 Is DB2 really the target?"]]
Gate two: is DB2 really the target? Maximo Manage still supports ORACLE and SQL SERVER. If your ORACLE estate is cheap and your PL/SQL around Maximo is large, staying put may be the better answer. Discovery comes before this gate, never after.
[[T15 challenger | id=S16 | who=Challenger | text="If ORACLE is supported, why move at all?" | motion="question card slides in; words appear with the voice; music dips" | beats=2.6 | family=drawn]]
**CHALLENGER:** Hang on. If ORACLE is supported in the suite, why move at all?
[[T03 pip | id=S17 | pip=Mark | main="three reason chips drop: licence cost, operating model, one vendor stack" | text="Three reasons, all yours to verify" | motion="Mark picture-in-picture lower right; chips drop and stack" | beats=1.0;2.0;3.0 | family=photo | photo_kw="server racks blue light data centre" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**MARK:** Three reasons, and you should test each one with numbers. Licence cost, when ORACLE is a separate contract. The operating model, because the suite can run DB2 for you inside the cluster. And one support stack instead of two. If none of those is strong for you, don't move.
[[T13 checklist | id=S18 | text="Gates three to seven" | items="G3 Design and sizing approved; G4 Step one rehearsal passed; G5 Step one stable through a month end; G6 Step two rehearsal passed; G7 ORACLE decommissioned" | motion="rows tick as spoken; progress ring fills to seven of seven" | sfx=tick | beats=4.5;8.9;13.4;17.8;22.3;26.7 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Gate three approves the design and sizing, for both the DB2 target of step one and the cluster of step two, so nobody buys hardware twice. Gate four is the step one rehearsal. Gate five, the one people try to skip, says step one has survived a month end in production. Gate six is the step two rehearsal. And gate seven retires ORACLE, but only after the archive and the reports that still read it are dealt with.

---

## 4. Step one on DB2

[[CW chapter_wipe | id=S19 | chapter=4 | text="Step one on DB2" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S20 | text="Same release. New engine." | photo="Full-bleed: server room aisle with blue status lights, slow dolly, no logos" | kw="server room aisle blue; data centre corridor" | src="Pexels or Pixabay" | motion="slow dolly; caption lower left" | beats=3.2 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** Step one looks like a data copy. It isn't. The data copy is the easy part.
[[T12 code | id=S21 | text="Set before CREATE DATABASE" | lang=shell | motion="terminal types the three lines; the comment line flashes amber 'only at create time'" | label="Illustrative, confirm for your release" | beats=4.8;9.6;14.4 | family=drawn]]
The first trap happens before a single row moves. DB2 has an ORACLE compatibility setting. Some of its parts, like how DATE and VARCHAR2 behave, only take effect if the setting is in place when the database is created. Set it afterwards and those parts silently don't apply.
[[KT kinetic | id=S22 | text="ORACLE SQL hides in your data." | motion="words punch in; a table cell peels back to reveal SQL" | sfx=tick | beats=2.8 | family=photo | photo_kw="engineer checking server rack cables hands" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
The second trap is the real one: ORACLE SQL stored as data inside Maximo.
[[T12 code | id=S23 | text="Query 1: where does ORACLE SQL hide?" | lang=sql | motion="editor types the query; result grid fills: QUERY 412, MAXRELATIONSHIP 96, CONDITION 38, AUTOSCRIPT 27; NVL and SYSDATE tokens glow red" | label="Illustrative, confirm for your release" | beats=1.5;3.0;4.5 | family=drawn]]
Saved queries, relationship where clauses, conditions, escalations, automation scripts, report data sets. Each can contain NVL, SYSDATE, DECODE, outer-join pluses. The first of three queries to run this week counts them, table by table.
[[T08 metric | id=S24 | text="Query 2 and 3" | motion="two counters tick up: 'PL/SQL objects around Maximo: 37'; 'database size: 600 GB'; tag Synthetic example" | sfx=tick | beats=4.4;8.8;13.2;17.6 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
The second counts the PL/SQL packages, triggers and views your DBA built around Maximo, which no Maximo tool will move for you. Each one gets an owner and a verdict: rewrite for DB2, replace with an automation script or a report, or retire. The third gives you the database size, which drives the rehearsal window.
[[T11 pitfall | id=S25 | text="Pitfall: sequences behind the data" | fix="Fix: reset every sequence above the column maximum after the load" | motion="card shakes; a duplicate-key error flashes; flips to fix" | beats=4.4;8.8 | family=drawn]]
One more classic. After the load, every sequence must start above the highest key already in its table. Miss one and the first new work order on Monday fails with a duplicate key.
[[KT kinetic | id=S25b | text="Empty is not always NULL." | motion="an empty quote pair morphs into the word NULL; words punch" | sfx=tick | family=drawn]]
And watch empty strings. ORACLE stores an empty string as NULL.
[[T07 comparison | id=S25b2 | text="The same filter, two engines" | cols="ORACLE; DB2 (depends on creation settings)" | rows="'' stored as: NULL / NULL or empty; WHERE x IS NULL finds: blanks too / maybe not" | motion="split screen; result counts differ 1,204 vs 0 then reconcile" | beats=1.5;3.0;4.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Depending on how your DB2 database was created, it may not. A filter that found blanks on Friday can find nothing on Monday. Test the twenty filters your planners use most, on both systems, with the counts side by side.
[[T05 migration_path | id=S25c | text="Moving the rows" | from="ORACLE export" | to="DB2 load" | steps="Freeze and export; Convert types; Load in dependency order; Rebuild indexes and statistics" | motion="lanes draw; a progress token travels; each step lights as named" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
As for the rows themselves: whether you use the IBM migration toolkit, an ETL tool or your own scripts, the pattern is the same. Freeze, export, convert types, load in dependency order, then rebuild indexes and statistics, so the optimiser isn't guessing on Monday.

---

## 5. The cutover weekend

[[CW chapter_wipe | id=S25d | chapter=5 | text="The cutover weekend" | hold=0.6 | sfx=whoosh]]
[[T14 timeline | id=S25e | text="Step one cutover, hour by hour (synthetic)" | steps="Fri 18:00 freeze; Fri 20:00 export; Sat 06:00 load done; Sat 10:00 sequences and checks; Sat 14:00 smoke tests; Sat 18:00 go or no-go; Sun spare day" | motion="clock-face timeline; playhead runs; go/no-go diamond pulses amber" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** The step one cutover is a weekend with a clock on the wall. In our synthetic estate: users out and integrations queued at six on Friday evening. Export from eight. Load finished by six on Saturday morning. Sequences, statistics and checks by ten. Smoke tests by two in the afternoon. A go or no-go decision at six on Saturday evening.
[[KT kinetic | id=S25f | text="Sunday is your spare." | motion="calendar Sunday glows; words stack" | sfx=tick | family=drawn]]
Sunday is your spare day, not your plan.
[[T13 checklist | id=S25g | text="Go or no-go needs" | items="Row counts match; Business totals match; Top 20 saved queries run; Integrations drained and replayed; Rollback still possible" | motion="items tick as spoken; ring fills" | sfx=tick | beats=1.5;3.5;5.5;7.5;9.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
The go decision needs five things on one page: row counts match, business totals match, the twenty most used saved queries run, queued integration messages are replayed, and rollback is still possible. Rollback in step one is simple, because ORACLE is untouched: point the application back and release the queue. Keep that door open until Monday evening.

---

## 6. Proving step one

[[CW chapter_wipe | id=S26 | chapter=6 | text="Proving step one" | hold=0.6 | sfx=whoosh]]
[[T06 matrix | id=S27 | text="Reconciliation grid" | cols="Row counts; Business totals; Saved queries run; Reports match" | rows="Work orders; Assets; Purchase orders; Inventory" | motion="grid builds all red; cells turn green column by column; one cell stays amber 'PO totals differ by 2'" | beats=4.3;8.7;13;17.3;21.7 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** How do you prove step one? Not with row counts alone. Row counts tell you that nothing vanished. Business totals tell you that nothing changed: open work orders by site and status, inventory value, open purchase order value. Then run every saved query and compare its result count on both systems, because a query that throws an error on DB2 is a user's Monday ruined.
[[T09 chart | id=S28 | text="Old vs new, report by report" | motion="paired bars per report total, ORACLE outline red, DB2 blue; matching pairs get green ticks; one pair mismatches then corrects" | illustrative=true | beats=1.5;3.0;4.5 | family=drawn]]
Reports get the same treatment: run them on both systems with the same parameters and compare totals, not layouts.
[[T12 code | id=S28b | text="Business totals, same SQL on both engines" | lang=sql | motion="query types; two result panes fill side by side; totals match and glow green" | label="Illustrative, confirm for your release" | beats=1.5;3.0;4.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
The business totals query is boring on purpose: open work orders grouped by site and status, run on ORACLE and on DB2, exported, and compared cell by cell in a spreadsheet. Plain SQL, no engine-specific functions, so the comparison tests the data and not the dialect.
[[KT kinetic | id=S29 | text="Survive a month end." | motion="calendar page flips to the last day; words stamp" | sfx=tick | family=drawn]]
Then live with it in production.
[[PH photo | id=S29b | text="Month end finds what rehearsals miss" | photo="Full-bleed: wall calendar with the last day circled, office background blurred" | kw="calendar month end circled; wall calendar office" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.9;9.8;14.7 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Many defects only appear at month end: financial interfaces, long-horizon preventive maintenance, archive jobs, bigger batches. If you start step two before step one has survived one, you risk finding a database defect in the middle of an upgrade, which is exactly what the two-step route exists to prevent.

---

## 7. Step two on DB2

[[CW chapter_wipe | id=S30 | chapter=7 | text="Step two on DB2" | hold=0.6 | sfx=whoosh]]
[[KT kinetic | id=S31 | text="A plain upgrade. Four big changes." | motion="container icons stack as the words punch in" | sfx=tick | family=drawn]]
**NARRATION:** Step two is now a plain upgrade on a database you trust.
[[T04 architecture | id=S32 | text="What step two changes" | motion="old block 'application server' morphs into a container ring; four labels snap on as named: runtime, Java, identity, keys" | beats=1.0;2.0;3.0;4.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
It still changes four big things.
The runtime moves to containers on OpenShift.
[[+ step=2 | text="Java 25 from the April 2026 release"]]
Java moves too: from the April twenty twenty-six feature release, Manage runs on Java 25 only, so every custom Java class must be rebuilt and retested.
[[+ step=3 | text="Users and groups: suite-level"]]
Identity moves to the suite, with users managed there rather than only in Maximo.
[[+ step=4 | text="Store the encryption keys"]]
And the encryption keys. When Manage first activates against your database, it can generate new keys and re-encrypt stored secrets. Store those keys the same day. Lose them and every encrypted value, like endpoint passwords, has to be re-entered.
[[T15 challenger | id=S33 | who=Challenger | text="Couldn't we rehearse step two on a copy taken before step one?" | motion="question card slides in from the left; music dips" | beats=3 | family=drawn]]
**CHALLENGER:** Can't we save time and rehearse step two on a copy taken before step one?
[[T03 pip | id=S34 | pip=Mark | main="a copy icon labelled ORACLE is crossed out; a fresh DB2 production copy slides in with a date stamp" | text="Rehearse on what you'll upgrade" | motion="Mark picture-in-picture; copy icons swap" | beats=1.0;2.5 | family=drawn]]
**MARK:** No. Rehearse on a fresh copy of the DB2 production database, after gate five. Anything else rehearses a system that no longer exists.
[[T13 checklist | id=S34b | text="Before the step two rehearsal" | items="Integrity Checker clean; Customisation archive rebuilt for Java 25; 7.6 servers stopped before activation; Keys stored" | motion="items tick; amber warning on 'servers stopped'" | sfx=tick | beats=1.5;3.5;5.5;7.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Before each step two rehearsal: run the Integrity Checker until it's clean, rebuild your customisation archive from source for Java 25, and stop the old 7.6 servers before activation, because once the schema is upgraded the database can't serve 7.6 again.

---

## 8. A worked timeline

[[CW chapter_wipe | id=S35 | chapter=8 | text="A worked timeline" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S36 | text="Synthetic example: a regional estate" | photo="Full-bleed: planner's wall with sticky notes and a printed calendar, hands only" | kw="project planning wall sticky notes; calendar planning" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%; tag Synthetic example" | beats=3.9;7.7 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** Here's a synthetic estate to make it concrete. One production instance, about four hundred users, fourteen integrations, ninety-six reports, a six hundred gigabyte database, thirty-seven PL/SQL objects around Maximo.
[[T09 chart | id=S37 | text="Weeks per phase (synthetic)" | motion="stacked horizontal Gantt: Discovery 8, Fix pack 6, Step one build 10, Stabilise 6, Step two build 12, Hypercare 4; gate diamonds drop on the boundaries" | illustrative=true | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
Discovery takes eight weeks. The fix pack, six. Building and rehearsing step one, ten. Then six weeks of stabilising in production through a month end. Step two takes twelve, and hypercare four. That's about forty-six weeks.
[[KT kinetic | id=S38 | text="46 weeks. 2 Go-Live weekends." | motion="counter rolls to 46; two weekend chips light" | sfx=tick | beats=3.2 | family=drawn]]
Forty-six weeks, two Go-Live weekends, and on each Monday morning only one thing could have changed.
[[T06 matrix | id=S38b | text="A name against every gate" | cols="Sponsor; Architect; DBA; Business owner; Test lead" | rows="G1 Fix pack; G2 Target; G5 Month end; G7 Retire ORACLE" | motion="grid builds; one 'A' (accountable) chip drops per row; a duplicate 'A' is struck out" | beats=1.0;2.5;4.0;5.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Put a name against every gate: a sponsor who signs, an architect who presents the evidence, a DBA who owns the queries, and a business owner who signs the totals. Where two people could claim the final word on a Go-Live, decide in writing which one it is.
[[T08 metric | id=S39 | text="Count the days left" | motion="countdown counter from today to 30 Apr 2027 ticks: about 130 days; bar of 46 weeks overshoots the line in red" | beats=4.3;8.6;12.9 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Now hold that next to the calendar. From the date this video was written, in late December twenty twenty-six, to the end of dual support is about four months. If you haven't started, this plan doesn't fit, and that's exactly the conversation to have with IBM and your board now, not in March.

---

## 9. Close

[[CW chapter_wipe | id=S40 | chapter=9 | text="Close" | hold=0.6 | sfx=whoosh]]
[[T03 pip | id=S41 | pip=Mark | main="gate board returns; all seven rows flip from AMBER to GO in sequence" | text="Recap: two moves, seven gates, one month end" | motion="Mark picture-in-picture; rows flip on each spoken point" | beats=4.5;9.1;13.6;18.1;22.7 | family=drawn]]
**MARK:** So: two moves, never one weekend. Settle the fix pack and the support position first. Decide on DB2 with evidence, not habit. Hunt the ORACLE SQL stored as data. Prove step one with business totals and a month end. Then upgrade, and store your keys. And put the dates in front of your board this month: the end of dual support doesn't move because a project started late.
[[T02 presenter | id=S42 | slot=[MARK ON SCREEN] | layout=full frame, Mark at desk | text="Next: SQL SERVER to ORACLE, then 9.2" | motion="push-in; next-episode card slides in" | beats=1.0;2.5 | family=drawn]]
Next time, the mirror image: a Maximo on SQL SERVER moving to ORACLE first. One empty string, and half your reports change their answers. The full article, with the three queries, is on our website.
[[EC end_card | id=S43 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="Two Moves Again: Maximo 7.6.1.x From SQL SERVER to ORACLE, Then Maximo Application Suite 9.2" | disclaimer="General information only. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. Confirm support terms with IBM." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in; music rises"]]
**NARRATION:** Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S07:
    stages: ["Maximo 7.6.1.x on ORACLE", "Maximo 7.6.1.x on DB2", "Maximo Application Suite 9.2 on DB2"]
  S09:
    columns: ["Both moves in one weekend", "Two steps"]
    rows:
      - ["Root cause of a mismatch", "guess", "known"]
      - ["Rollback", "both moves", "one move"]
      - ["Test scope", "everything at once", "one change each"]
  S11:
    milestones: ["12 Apr 2022 EOS announced", "30 Sep 2025 base support ends", "25 Jun 2026 9.2 available", "30 Apr 2027 dual support ends"]
  S15:
    rows:
      - {gate: "G1", label: "Fix pack 7.6.1.3 first?", status: "AMBER"}
      - {gate: "G2", label: "Is DB2 the target?", status: "AMBER"}
      - {gate: "G3", label: "Design and sizing", status: "AMBER"}
      - {gate: "G4", label: "Step one rehearsal", status: "AMBER"}
      - {gate: "G5", label: "Stable through month end", status: "AMBER"}
      - {gate: "G6", label: "Step two rehearsal", status: "AMBER"}
      - {gate: "G7", label: "ORACLE retired", status: "AMBER"}
  S21:
    code: |
      # as the DB2 instance owner, BEFORE creating the Maximo database
      db2set DB2_COMPATIBILITY_VECTOR=ORA
      db2stop && db2start
      # some parts (DATE, NUMBER, VARCHAR2) apply only to databases created afterwards
  S23:
    code: |
      SELECT 'QUERY' src, COUNT(*) n FROM query
       WHERE UPPER(clause) LIKE '%NVL(%' OR UPPER(clause) LIKE '%SYSDATE%'
          OR UPPER(clause) LIKE '%DECODE(%' OR clause LIKE '%(+)%'
      UNION ALL
      SELECT 'MAXRELATIONSHIP', COUNT(*) FROM maxrelationship
       WHERE UPPER(whereclause) LIKE '%NVL(%' OR UPPER(whereclause) LIKE '%SYSDATE%'
      UNION ALL
      SELECT 'CONDITION', COUNT(*) FROM condition
       WHERE UPPER(expression) LIKE '%NVL(%' OR UPPER(expression) LIKE '%SYSDATE%';
  S24:
    counters:
      - {label: "PL/SQL objects around Maximo (synthetic)", value: 37, colour: red}
      - {label: "Database size, GB (synthetic)", value: 600, colour: blue}
  S27:
    columns: ["Row counts", "Business totals", "Saved queries run", "Reports match"]
    rows:
      - ["Work orders", "green", "green", "green", "green"]
      - ["Assets", "green", "green", "green", "green"]
      - ["Purchase orders", "green", "amber", "green", "green"]
      - ["Inventory", "green", "green", "green", "green"]
  S28:
    groups: ["Open WOs by site", "Inventory value", "Open PO value"]
    series:
      - {name: "ORACLE", values: [18412, 2.41, 1.18]}
      - {name: "DB2", values: [18412, 2.41, 1.18]}
    note: "synthetic; values in millions for the last two groups"
  S37:
    phases: [["Discovery", 8], ["Fix pack 7.6.1.3", 6], ["Step one build and rehearse", 10], ["Stabilise through month end", 6], ["Step two build and rehearse", 12], ["Hypercare", 4]]
    total_weeks: 46
  S39:
    counters:
      - {label: "Days from 22 Dec 2026 to 30 Apr 2027", value: 129, colour: amber}
```

## Self-check
See review.md for the checker output (tools: _tools/check.py, which uses the engine's own cue parser).
