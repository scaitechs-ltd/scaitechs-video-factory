# ETL or ELT: Decide in One Page: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; ETL = "E T L"; ELT = "E L T"; SSIS = "S S I S"; dbt = "D B T"; AWS = "A W S"; IBM = "I B M"; GDPR = "G D P R". Read at about 150 words a minute.

Spoken words: 1471. Estimated runtime at 150 wpm: 9:48 plus a 20 s end card.

## Part 1 (91 words, about 0.6 min)

### Hook

**NARRATION:** Nobody in the meeting can say why the new warehouse needs the home addresses of the staff. The team wanted one method for everything, because the warehouse is fast. The first question stopped them.

**MEI:** I'm Mei, an AI-generated presenter.

That team is invented, but its choice is a real one. Should you change the data before it reaches the target, or after?

You'll get six questions, the hidden costs of both methods, and a third way that combines them. At the end, you'll have a decision that fits on one page.

## Part 2 (124 words, about 0.8 min)

### Two methods, one difference

**MEI:** Both methods extract data, load it and transform it. Only the place of the transformation differs.

With ETL, a separate engine changes the data first. The target receives finished rows. With ELT, the raw data goes into the target first. Then the target does the work, usually with SQL.

When does ELT fit? When the target is a data warehouse or a lakehouse with power to spare, and raw data may be stored there.

ETL fits when the target is small, or busy, or belongs to a supplier. It also fits when some values must never arrive there.

And if both are true? Then use the mixed form. Remove or mask the sensitive fields on the way, and do the rest in the target.

## Part 3 (246 words, about 1.6 min)

### Six questions, in this order

**MEI:** Take one data flow, not the whole company. Ask six questions, and write down why you gave each answer.

One. May the raw data enter the target? Two. Does the target have spare power? Three. How much data moves? Four. Which proof do you need? Five. Which skills does the team have? And six. What does a month cost?

The article has a table that shows where each answer points.

**CHALLENGER:** So I count the points, and the higher number wins?

**MEI:** No, because the points aren't equal. The first question can decide alone. If a field isn't allowed in the target, no speed and no price makes pure ELT acceptable.

### Ask before you copy

**MEI:** So stay with that first question for a moment. ELT makes a second copy of the source tables, often with columns that nobody asked for. Names, phone numbers and free text come along.

In the UK, Article Five of the UK GDPR sets the principles. Personal data should be limited to what the purpose needs. And it shouldn't be kept in identifiable form for longer than necessary. A raw layer that keeps everything for ever fits badly with both. So ask your data protection lead before the first load.

The article has a query for SQL SERVER that helps you prepare that talk. It only reads, and it lists columns whose names suggest personal data. We didn't run it. It can't see what's inside a column called "remarks", and it shows only what your login may see.

## Part 4 (145 words, about 1.0 min)

### Power and proof

**MEI:** The second question is about power. Microsoft's architecture guide puts a condition on ELT: the target must be strong enough for the work. A cloud warehouse can grow. But the database behind a live application normally shouldn't carry this load, because users feel every heavy query.

The question about proof is a strange one, because the vendors don't agree. Microsoft lists audits before loading as a reason for ETL. Google says that the raw data you keep helps with audits. So that's a reason for ELT.

Both can be right, because the word "audit" has two meanings.

One is, "Nothing wrong may get in." Then check before the target. That's ETL.

The other is, "Show me what the source said that day." Then keep the raw rows. That's ELT, or ETL with an archive of the extract files.

Ask your auditor which sentence is theirs.

## Part 5 (253 words, about 1.7 min)

### What turns into money

**MEI:** Now, the money. AWS describes ELT as the usual choice for modern analytics, with lower set-up costs and fewer systems to maintain. That may be true for you. But a cloud vendor also sells the computing time that ELT uses. Only your own measurement shows it.

With ETL, you pay for the engine. That's a server, a licence or a meter.

With ELT on a pay-for-use warehouse, each transformation uses paid computing time. So does each test, and each full rebuild. You also store raw and finished data, so give the raw part an end date.

And think about people. Rules in an old tool that only one person understands are expensive, whatever the licence says.

### Ten seconds of work

**MEI:** Small, frequent jobs deserve a calculation. Snowflake bills a running warehouse by the second. But each start costs at least sixty seconds. That's the rule in its documentation, as our article gives it on the twenty-sixth of December 2026.

Here are invented figures. A job works for ten seconds, every five minutes, and the warehouse stops after each run. That's two hundred and eighty-eight starts a day.

The work takes less than one hour. The bill shows almost five.

Now run it once an hour, with the same work in one run of two minutes. The bill falls to less than one hour.

**CHALLENGER:** Then ELT is the expensive method?

**MEI:** No. The rhythm of the runs can matter more than the method. And in practice, a short idle time before each stop adds even more to the bill.

## Part 6 (222 words, about 1.5 min)

### One tool can often do both

**MEI:** Do you need a new product to change the method? Not always. A tool's name doesn't decide. What decides is the step you use inside it, because that step sets where the work runs.

Take SSIS. Its Data Flow task works in its own engine, so that's like ETL. Its Execute SQL task works in the database, and that's like ELT. Azure Data Factory can do both as well. The article has a table with five tools.

Two limits matter here. The first is dbt. It doesn't extract or load, so something else must bring the raw data.

The second is IBM DataStage. It can push parts of a flow down into the database. An IBM community post from June 2024 describes this for Cloud Pak for Data. Full pushdown needs the source and the target in one database instance, and only supported stages. Otherwise, part or all of the flow runs in DataStage's own engine. Which databases your version supports is still to confirm with IBM.

And here's a trap. A rule can change its result when it moves. With the full cache of its Lookup step, SSIS treats small and capital letters as different. SQL SERVER may treat them as equal, depending on its setting for comparing text. So before you switch a flow, count the matches in both places.

## Part 7 (167 words, about 1.1 min)

### Two answers in one company

**MEI:** Back to our invented team. It has two flows. One brings maintenance jobs, and the other brings staff records with home addresses.

The jobs go in raw, and SQL transforms them in the warehouse. The staff records lose the address, and get a masked number on the way. That's two answers in one company, without any conflict.

Three habits keep such a decision healthy. Decide for each flow. Leave columns out at the source, because a field you never extract needs no mask and no deletion. And keep each rule in one place. In the mixed form, do only privacy and technical format before the load. All business rules come after it.

**CHALLENGER:** And once the number is masked, the data is anonymous?

**MEI:** Not always. Whoever holds the key, or a matching list, may still find the person. So keep access rules on masked data too.

And remember that the engine that masks a value has seen it first. Check its log files, error files and temporary files.

## Part 8 (82 words, about 0.5 min)

### Where AI helps

**MEI:** AI can help with the drafts. It can list the rules hidden in an old job, turn a mapping into SQL, or suggest test cases. Give it the structure and invented rows, not real records.

But it can't say whether your company may store a field, or what your auditor meant. It also makes errors that look fine. Microsoft itself says that results from its Copilot for Fabric dataflows can be inaccurate. So a person reads every rule, and the counts decide.

## Part 9 (141 words, about 0.9 min)

### What to do tomorrow

**MEI:** What can you do tomorrow? Take one data flow, and one page. Show the list of fields to your data protection lead. Ask the auditor which of the two sentences is theirs. Then measure the target during a real load, and let a trial week give you the cost, not a brochure.

Give the raw data an owner and an end date. And write down when you'll look at the decision again.

### Close

**MEI:** So don't ask which method is better. Ask what this one flow needs.

The article on the SCAITECHS website has the table for the six questions, the query, the comparison of the tools, and the checklist for your page.

**NARRATION:** Thanks for watching. The team and the figures in the billing example were invented. This is general information, not legal advice. Test every query and every change outside production first.
