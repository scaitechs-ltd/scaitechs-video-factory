# Ask the Database First: Reading an Inherited Maximo Through MAXOBJECT, MAXATTRIBUTE, MAXRELATIONSHIP, QUERY and ACTION: narration

Presenter: Mark (AI-generated presenter; the AI-disclosure line follows the hook). Read at about 150 words a minute.
Spoken words: 1808. Estimated runtime with chapter wipes, holds and the 20-second end card: 12:35.
Generated from scenecues.md (single source of truth: the narration there is word for word the same). Speaker labels: MARK = on camera or picture-in-picture; NARRATION = Mark's voice-over; CHALLENGER = viewer-question voice (placeholder name).
Written house style (DB2, ORACLE, SQL SERVER) is spoken through the engine's SSML substitutions.

## Part 1 (428 words, about 2.9 min)

### 0. Hook

**NARRATION:** You've just inherited a Maximo. Ten years old, three support teams, documentation last updated before anyone can remember. Before you fix anything, before you plan anything, ask the database what it is. Its first answer, in under a second: two hundred and eleven fields that IBM never shipped. Nobody had mentioned them.

### 0B. Roadmap

**MARK:** I'm Mark, an AI-generated presenter. Maximo describes itself in its own tables. Five of them answer five questions: what exists, what each object holds, how objects connect, what people actually search for, and what the system does on its own. Then we'll put the answers into a gathering workbook and a ten-day plan.

### 1. Ground rules

**NARRATION:** Five ground rules. A read-only account, never an administrator login. A copy of production if you can get one, because some of these queries scan big tables. Save every query with the date you ran it, so the numbers can be reproduced. Put every result in one workbook. And keep personal data out. Counts and structures, not names. Why metadata first? Because the data tells you what happened, but the metadata tells you what the system was built to do. It also tells you what people tried to make it do, years after it was built, and that's usually where the surprises are. Read the blueprint before you count the bricks. All the column names here are from Maximo 7.6.1, and most are unchanged in Maximo Application Suite 9.2, but check them in Database Configuration on your own release.

### 2. What exists?

**NARRATION:** Question one: what exists? MAXOBJECT has one row per business object. Persistent objects are tables. Some are views. Non-persistent objects live only in memory, behind dialogs. And one flag tells you which ones a person created rather than IBM: the user-defined flag. In a synthetic inherited estate: thirty-seven user-defined objects. Nine of them are empty. One custom table holds over four million rows, and nobody in the handover meeting knew what it was for. Don't count rows with a count star on fourteen hundred tables. Read the database catalogue instead: DB2, ORACLE and SQL SERVER all keep row estimates from their statistics. They're only as fresh as the last statistics run, so note the date beside each number. Join them to MAXOBJECT on the entity name, and every table is labelled standard or custom, with its size, in one result. Then compare the configuration twin. MAXOBJECTCFG holds what Database Configuration is editing. If any row is flagged as changed, someone started a change and never applied it. Record who and why before anything else, because an upgrade or a migration will trip over it.

## Part 2 (420 words, about 2.8 min)

### 3. What does each thing hold?

**NARRATION:** Remember the two hundred and eleven? Here's where they live. Question two: what does each object hold? MAXATTRIBUTE has a row for every attribute, with its type, length, required flag, domain, default and class. Filter on user-defined, and group by object. That's where the two hundred and eleven came from: forty-eight extra fields on assets, forty-one on work orders. Now the interesting part. For each custom field, count how many rows actually hold a value. In our synthetic estate, sixty-four are well used, ninety-seven are almost empty, and fifty have never been filled at all. That's a requirements conversation you can have with evidence on the table. The metadata also hints at data quality. A required field with a default means users never really chose the value. A coded field with no domain is free text pretending to be a code. A short length on a description means truncated history. Each signal gives you a profiling query to run on the data itself. While you're here, gather the domains too: the value lists, the synonym lists that map site-specific status names to Maximo's internal values, and the table domains that filter one field by another. Synonyms matter most. Two sites can call the same internal status by different names, and every report and integration has to know which is which.

### 4. How is it connected?

**NARRATION:** Question three: how is it connected? MAXRELATIONSHIP holds every named relationship: a parent object, a child object, and a where clause. Screens, reports, conditions and scripts all reach related records through these. Gather them all, then classify each one: standard, standard but modified, or custom. Custom relationships often carry business rules in their where clauses, rules that exist nowhere else. A naming convention helps you spot them, but don't rely on it: compare the list with a clean installation of the same release, and anything that differs is yours. Here's how to read one. The words with a colon in front, like colon siteid, are bind variables: Maximo fills them from the parent record. So this clause means: open work orders on the same site, for the same location, not cancelled. And if the clause uses a database-specific function, like NVL or SYSDATE, flag it now. If a database move is ever on the cards, it'll break.

**CHALLENGER:** Couldn't I just look at the screens instead of reading SQL?

**MARK:** The screen shows you the result. The where clause shows you the rule, including the records it quietly leaves out. When users say "the system doesn't show those", this is usually why.

## Part 3 (365 words, about 2.4 min)

### 5. What do people look for?

**NARRATION:** Question four: what do people actually look for? The QUERY table holds every saved query: the application, the name, the owner, whether it's public, and the SQL clause itself. It's the closest thing you'll get to a record of what users care about. Join it to the users table and check each owner's status. In our synthetic estate, eighteen hundred saved queries, and over five hundred belong to people who've left. Those are candidates to archive, but read the public ones first. Sort the public queries by application and read their clauses one by one. It takes an afternoon, and it's the fastest education in how this organisation really works that you'll find anywhere. Because public queries are requirements in disguise. "Priority one jobs on statutory assets older than seven days" is a business rule somebody needed badly enough to save. If you migrate or redesign, every one of those needs a home: a query, a report, a dashboard, or a decision that it's no longer needed. Check the default queries too. A default query decides what a user sees the moment an application opens. If a team's default hides closed work orders older than a year, their sense of "normal" is shaped by that filter, and so are the complaints you'll hear after any change.

### 6. What does it do on its own?

**NARRATION:** Question five: what does the system do on its own? The ACTION table holds the verbs: set a value, change a status, run an application action, call a custom class, or run a group of other actions. Escalations and workflows call them. Each one is a change nobody types. Trace each action back to what calls it: an escalation reference point, a workflow node, or a group. Then forward to what it changes. During a mobilisation, these are the things that surprise a new team: statuses that change overnight, values that rewrite themselves, emails nobody admits to sending. Any action that nothing calls can be listed for retirement. Any action that calls a custom class goes on the customisation register. And look at the communication templates the same way: which escalation or workflow sends each one, to whom, and whether anyone has replied to one in the last year.

## Part 4 (351 words, about 2.3 min)

### 7. Master data at a glance

**NARRATION:** With the five questions answered, take one wide snapshot of the master data: organisations and sites, locations, assets, items, people, crafts, classifications, job plans and preventive maintenance. For each: how many, how many active, and when the newest record was created. The ratios are as revealing as the counts. Six and a half thousand preventive maintenance records against two thousand job plans might be fine. But if four hundred active PMs point at inactive assets or retired job plans, someone is generating work that nobody can do. Check the location hierarchy the same way. Count locations with no parent in any hierarchy, and hierarchies with only one level. Orphaned locations usually mean assets that nobody can find from the top of a site, and reports that silently leave them out of every total. Two more quick checks. Compare open work orders with the status of their assets: work raised on decommissioned assets means the status model isn't trusted on the floor. And look at the newest record in every custom table. A table whose newest row is three years old is either finished, like a one-off import, or abandoned, like a module somebody stopped using. Either way, it's a question for the handover meeting, not an assumption.

### 8. The workbook and the plan

**NARRATION:** Everything goes into one gathering workbook: a cover tab with the system, release, date and who ran what; one tab per question; a master data tab; and a findings tab where every surprise becomes a numbered line with an owner. And it fits in ten working days. Two to get access and agree the rules. Two on objects and attributes. A day each for relationships, queries, actions and master data. And two days to write the findings and walk them through with the system owner.

**CHALLENGER:** And if we don't get database access at all?

**MARK:** Then use the slower doors. Database Configuration shows objects and attributes on screen. The REST API can export most of these tables, given a user with the right object structure. And a spreadsheet loader in query mode can pull them too. It takes longer, but the questions are the same.

## Part 5 (244 words, about 1.6 min)

### 9. A worked example

**NARRATION:** A synthetic example. A new team takes over the support of an organisation's Maximo, with two weeks of handover. The workbook found two hundred and eleven custom fields, fifty never used; three configuration changes left pending; five hundred and thirty-five queries owned by people who'd left; eight actions calling custom classes nobody had documented; and four hundred and twelve active PMs on inactive assets. On day eleven they had a plan built on evidence. The empty fields were hidden, then retired after a quarter with no complaints. The pending changes were applied in a test system first, which showed one would have dropped a column still used by a report. The leavers' queries were archived. The eight custom actions went on the customisation register with owners. And the four hundred and twelve PMs were suspended, which removed about a thousand unworkable work orders a year from the planners' lists.

### 10. Close

**MARK:** So. Read-only, on a copy, every query dated. Ask what exists, and label custom tables with real sizes. Find the custom fields, then count whether anyone fills them. Read the where clauses, because they hold rules. Treat public queries as requirements. Trace every action to what calls it. Profile the master data, and put it all in one workbook in ten days. Next time: the templates that turn all this evidence into a mobilisation, following one asset through eleven of them. Every query from today is in the article on our website.

**NARRATION:** Thanks for watching.
