# Two Moves, Not One: Maximo 7.6.1.x on ORACLE to DB2, Then Maximo Application Suite 9.2: narration

Presenter: Mark (AI-generated presenter; the AI-disclosure line follows the hook). Read at about 150 words a minute.
Spoken words: 1872. Estimated runtime with chapter wipes, holds and the 20-second end card: 12:59.
Generated from scenecues.md (single source of truth: the narration there is word for word the same). Speaker labels: MARK = on camera or picture-in-picture; NARRATION = Mark's voice-over; CHALLENGER = viewer-question voice (placeholder name).
Written house style (DB2, ORACLE, SQL SERVER) is spoken through the engine's SSML substitutions.

## Part 1 (314 words, about 2.1 min)

### 0. Hook

**NARRATION:** Monday morning. On Friday, just over eighteen thousand four hundred open work orders. Today, thirty-five fewer. Over the weekend you changed the database and upgraded Maximo. So which of the two moves lost them? You can't tell. That's the whole argument of this video.

### 0B. Roadmap

**MARK:** I'm Mark, an AI-generated presenter. In the next thirteen minutes you'll get a route you can defend in front of a steering board: why the database move and the upgrade must be two separate projects, the support clock you're racing, seven gates with the evidence each one needs, the three queries to run this week, how to prove step one before you start step two, what changes when you upgrade on DB2, and a worked timeline you can steal. Stay for that timeline: for many teams watching this, it no longer fits the calendar, and you'll see exactly why.

### 1. Why two moves

**NARRATION:** Every engineer knows the rule from school chemistry: change one variable at a time, or you learn nothing from the result. Migrations are experiments with a deadline. If the database engine and the application release both change on the same weekend, every defect on Monday has two possible parents, and your test team has to prove the innocence of both. Step one moves the same Maximo release from ORACLE to DB2. Nothing else changes: same fix pack, same customisations, same reports. You prove it in production, through at least one month end. Step two upgrades that proven DB2 system to Maximo Application Suite 9.2, on the same database engine. And this isn't just good manners. IBM's upgrade path keeps the database family fixed. You can't take an ORACLE 7.6 database and come out of the upgrade on DB2. The engine change is a migration of its own, before or after the upgrade. Before is almost always better, because then step two is a plain upgrade that the vendor documents and supports.

## Part 2 (480 words, about 3.2 min)

### 2. The support clock

**NARRATION:** Now the clock. IBM announced the end of support for Maximo 7.6.1 in April twenty twenty-two. Base support ended on the thirtieth of September twenty twenty-five. Maximo Application Suite 9.2 has been available since June twenty twenty-six. And the dual-support arrangement, which lets suite licence holders keep running 7.6.1 while they migrate, ends on the thirtieth of April twenty twenty-seven. Here's the trap. Teams assume they can buy more support and relax. But the one paid year of extended support ran out in September twenty twenty-six. What can remain is sustained support: help with known problems and existing fixes, but no new ones. And when IBM announced the end of support, the conditions for extended and sustained support included being on 7.6.1.3 or later, current on subscription, and with an upgrade roadmap in preparation. A system on 7.6.1.2 doesn't meet the first condition. So the fix pack becomes your first real decision. More on that at the first gate. If you're still on 7.6.1.2 today, you're running without vendor fixes for the application or its middleware. That's a security conversation as much as a functional one, and it belongs in the business case, written down, with a date. And if your suite licence came through a trade-up, read its terms for the migration deadline: that date belongs on the first slide of the plan, not the last.

### 3. Seven gates

**NARRATION:** A gate is a meeting with a recorded decision, based on evidence that exists before the meeting starts. Seven of them carry this route. Gate one: apply 7.6.1.3 on ORACLE before anything else? My default is yes, unless IBM confirms in writing that you don't need it for support or for the upgrade. It costs a few weeks and removes a question that would otherwise hang over every later gate. Gate two: is DB2 really the target? Maximo Manage still supports ORACLE and SQL SERVER. If your ORACLE estate is cheap and your PL/SQL around Maximo is large, staying put may be the better answer. Discovery comes before this gate, never after.

**CHALLENGER:** Hang on. If ORACLE is supported in the suite, why move at all?

**MARK:** Three reasons, and you should test each one with numbers. Licence cost, when ORACLE is a separate contract. The operating model, because the suite can run DB2 for you inside the cluster. And one support stack instead of two. If none of those is strong for you, don't move.

**NARRATION:** Gate three approves the design and sizing, for both the DB2 target of step one and the cluster of step two, so nobody buys hardware twice. Gate four is the step one rehearsal. Gate five, the one people try to skip, says step one has survived a month end in production. Gate six is the step two rehearsal. And gate seven retires ORACLE, but only after the archive and the reports that still read it are dealt with.

## Part 3 (421 words, about 2.8 min)

### 4. Step one on DB2

**NARRATION:** Step one looks like a data copy. It isn't. The data copy is the easy part. The first trap happens before a single row moves. DB2 has an ORACLE compatibility setting. Some of its parts, like how DATE and VARCHAR2 behave, only take effect if the setting is in place when the database is created. Set it afterwards and those parts silently don't apply. The second trap is the real one: ORACLE SQL stored as data inside Maximo. Saved queries, relationship where clauses, conditions, escalations, automation scripts, report data sets. Each can contain NVL, SYSDATE, DECODE, outer-join pluses. The first of three queries to run this week counts them, table by table. The second counts the PL/SQL packages, triggers and views your DBA built around Maximo, which no Maximo tool will move for you. Each one gets an owner and a verdict: rewrite for DB2, replace with an automation script or a report, or retire. The third gives you the database size, which drives the rehearsal window. One more classic. After the load, every sequence must start above the highest key already in its table. Miss one and the first new work order on Monday fails with a duplicate key. And watch empty strings. ORACLE stores an empty string as NULL. Depending on how your DB2 database was created, it may not. A filter that found blanks on Friday can find nothing on Monday. Test the twenty filters your planners use most, on both systems, with the counts side by side. As for the rows themselves: whether you use the IBM migration toolkit, an ETL tool or your own scripts, the pattern is the same. Freeze, export, convert types, load in dependency order, then rebuild indexes and statistics, so the optimiser isn't guessing on Monday.

### 5. The cutover weekend

**NARRATION:** The step one cutover is a weekend with a clock on the wall. In our synthetic estate: users out and integrations queued at six on Friday evening. Export from eight. Load finished by six on Saturday morning. Sequences, statistics and checks by ten. Smoke tests by two in the afternoon. A go or no-go decision at six on Saturday evening. Sunday is your spare day, not your plan. The go decision needs five things on one page: row counts match, business totals match, the twenty most used saved queries run, queued integration messages are replayed, and rollback is still possible. Rollback in step one is simple, because ORACLE is untouched: point the application back and release the queue. Keep that door open until Monday evening.

## Part 4 (368 words, about 2.5 min)

### 6. Proving step one

**NARRATION:** How do you prove step one? Not with row counts alone. Row counts tell you that nothing vanished. Business totals tell you that nothing changed: open work orders by site and status, inventory value, open purchase order value. Then run every saved query and compare its result count on both systems, because a query that throws an error on DB2 is a user's Monday ruined. Reports get the same treatment: run them on both systems with the same parameters and compare totals, not layouts. The business totals query is boring on purpose: open work orders grouped by site and status, run on ORACLE and on DB2, exported, and compared cell by cell in a spreadsheet. Plain SQL, no engine-specific functions, so the comparison tests the data and not the dialect. Then live with it in production. Many defects only appear at month end: financial interfaces, long-horizon preventive maintenance, archive jobs, bigger batches. If you start step two before step one has survived one, you risk finding a database defect in the middle of an upgrade, which is exactly what the two-step route exists to prevent.

### 7. Step two on DB2

**NARRATION:** Step two is now a plain upgrade on a database you trust. It still changes four big things. The runtime moves to containers on OpenShift. Java moves too: from the April twenty twenty-six feature release, Manage runs on Java 25 only, so every custom Java class must be rebuilt and retested. Identity moves to the suite, with users managed there rather than only in Maximo. And the encryption keys. When Manage first activates against your database, it can generate new keys and re-encrypt stored secrets. Store those keys the same day. Lose them and every encrypted value, like endpoint passwords, has to be re-entered.

**CHALLENGER:** Can't we save time and rehearse step two on a copy taken before step one?

**MARK:** No. Rehearse on a fresh copy of the DB2 production database, after gate five. Anything else rehearses a system that no longer exists.

**NARRATION:** Before each step two rehearsal: run the Integrity Checker until it's clean, rebuild your customisation archive from source for Java 25, and stop the old 7.6 servers before activation, because once the schema is upgraded the database can't serve 7.6 again.

## Part 5 (289 words, about 1.9 min)

### 8. A worked timeline

**NARRATION:** Here's a synthetic estate to make it concrete. One production instance, about four hundred users, fourteen integrations, ninety-six reports, a six hundred gigabyte database, thirty-seven PL/SQL objects around Maximo. Discovery takes eight weeks. The fix pack, six. Building and rehearsing step one, ten. Then six weeks of stabilising in production through a month end. Step two takes twelve, and hypercare four. That's about forty-six weeks. Forty-six weeks, two Go-Live weekends, and on each Monday morning only one thing could have changed. Put a name against every gate: a sponsor who signs, an architect who presents the evidence, a DBA who owns the queries, and a business owner who signs the totals. Where two people could claim the final word on a Go-Live, decide in writing which one it is. Now hold that next to the calendar. From the date this video was written, in late December twenty twenty-six, to the end of dual support is about four months. If you haven't started, this plan doesn't fit, and that's exactly the conversation to have with IBM and your board now, not in March.

### 9. Close

**MARK:** So: two moves, never one weekend. Settle the fix pack and the support position first. Decide on DB2 with evidence, not habit. Hunt the ORACLE SQL stored as data. Prove step one with business totals and a month end. Then upgrade, and store your keys. And put the dates in front of your board this month: the end of dual support doesn't move because a project started late. Next time, the mirror image: a Maximo on SQL SERVER moving to ORACLE first. One empty string, and half your reports change their answers. The full article, with the three queries, is on our website.

**NARRATION:** Thanks for watching.
