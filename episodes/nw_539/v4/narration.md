# Proving the Load: Reconciliation, Late Data and Deletes in Databricks: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel". Read at about 150 words a minute.

Spoken words: 1428. Estimated runtime at 150 wpm: 9:30 plus a 20 s end card.

## Part 1 (93 words, about 0.6 min)

### Hook

**NARRATION:** For three weeks, the pipeline is green every morning. After twenty-one nights, one thousand and fifty jobs are missing.

**MEI:** I'm Mei, an AI-generated presenter.

That story is invented, and you'll hear what happened. But a green pipeline proves only that the job ended. It doesn't prove that the data is complete.

You'll learn how to account for every row, what to do with bad rows and late rows, and how to stop a mass delete before it happens.

The facts about Databricks come from Microsoft Learn, read on the twenty-sixth of December 2026.

## Part 2 (151 words, about 1.0 min)

### The same moment

**MEI:** Start with the clock. People close work orders while your job runs. If the copy was loaded at two in the morning, and you count the source at eight, a difference means nothing.

So fix a cut-off time. Take the control totals in the source at that same moment. Then load the rows up to the cut-off, compare, save the results, and only then publish.

The best way is to take the totals and the rows from the same frozen copy. If you receive files, ask the supplier for a small control file, made in the same export. One row for each site and status, with the number of jobs, the hours and the cost.

**CHALLENGER:** And if the supplier can't give us that?

**MEI:** Then compare closed periods, such as jobs reported up to last month, and agree a small tolerance. But that proof is weaker, because old jobs can still change.

## Part 3 (161 words, about 1.1 min)

### Five checks, five blind spots

**MEI:** Which check should you use? Choose it by what it misses.

Counts find lost loads and double loads. But if one row is lost, and another one is double, the count is still right.

Sums find changed hours or costs. They miss errors that cancel each other out.

A list of keys tells you exactly which rows are missing. It says nothing about wrong content.

A hash is a kind of fingerprint of the whole row. It finds each changed row, but both sides need the same rules for text.

And a traced sample means that a person follows a few records from end to end. It finds errors of meaning, but it doesn't see all the other rows.

So use counts and sums with every load. Compare the full list of keys every week. And use the hash and the sample for the first load. After that, repeat the hash when you have a doubt, and the sample each quarter.

## Part 4 (149 words, about 1.0 min)

### Every row has one ending

**MEI:** Now balance the run. Every row that arrived must have one ending. It was applied. Or it was replaced by a newer version. Or it went to quarantine.

Here's one invented night. Twelve thousand four hundred rows arrived. Eleven thousand eight hundred and seventy were applied. Four hundred and eighty were older versions of the same job. And fifty went to quarantine. Add them up, and you get twelve thousand four hundred again. Nothing is missing.

The article has a query that makes this balance, and a second one that compares the copy with the control file, site by site. Both only read, but we didn't run them, so test them first.

**CHALLENGER:** If the balance is right, why do we still need the control file?

**MEI:** Because the balance can only count what arrived. It can't see a row that never came. For that, you have to ask the source.

## Part 5 (219 words, about 1.4 min)

### Quarantine, not the bin

**MEI:** What about rows that fail a test? Databricks pipelines have rules for this, called expectations. You decide what happens to a row that fails.

With "warn", the row is loaded and counted. With "drop", it's counted, but not kept. With "fail", the update of that table stops. And there's a fourth way, which you build yourself: quarantine. The row goes to its own table, with the reason, the run, and an owner. After the repair, you load it again.

For jobs, costs and assets, choose quarantine.

Be careful with two details. Warn is the default. So a rule without an instruction lets the bad row in. And in the same pipeline, a check table that fails doesn't stop the tables after it. So put the checks in one pipeline, and the next step in another. Start the second only after the first succeeds.

### Three weeks of green

**MEI:** Now our invented story. A new site opens. Its code isn't in the reference list, and a rule drops its fifty jobs, each night. The dropped rows were counted, in a log that nobody read. And nobody compared a figure with the source.

Now those rows go to quarantine, and the owner gets an alert when one waits for more than two days. Control totals by site would have shown the gap on the first morning.

## Part 6 (148 words, about 1.0 min)

### Three kinds of late

**MEI:** Some rows aren't bad. They're only late. There are three kinds.

The first is a row that was committed late. It has an early time stamp, but it appeared after your run. The next run starts above that stamp, and never sees it. So each run should read a short overlap again.

The second is a child that comes before its parent. The job arrives tonight, and its new asset arrives tomorrow. Load the job with the asset "unknown", and look for the parent again in each run. Send it to quarantine only after an agreed time, for example three days.

The third is a correction to a closed month. Somebody changes the hours of a March job in May. Does the March report change? Decide that with the owner. Often it's enough to save the figures that you issued in their own table, and never change them.

## Part 7 (197 words, about 1.3 min)

### Prove a delete

**MEI:** Now the most dangerous part: deletes. A row that's missing from the source has four possible stories. It was deleted. It was moved to an archive. It left your filter. Or the extract was cut short. Only the first is a delete.

With full daily copies, one method in Databricks treats each absent key as deleted. If half a file arrives, half of your records end.

So check the list before the load may use it. Compare the number of keys with a count from the source. Then count what would be deleted, site by site. The article has a query for that. It deletes nothing. Stop when the number is far above a normal week, or when one site loses everything.

And when a delete is real, mark the row as deleted, with the date, and keep it. Personal data that must be erased needs a separate process, because a marked row still holds it.

**CHALLENGER:** And if the copy looks wrong, can't we just run a full refresh?

**MEI:** Think first, because it can erase your proof. A full refresh clears the target, and reads the source again. A table with history then loses its old versions.

## Part 8 (196 words, about 1.3 min)

### Four pages to sign

**MEI:** At the end, somebody must be able to sign. So hand over four pages, not forty.

The balance, with the ending of every row. The comparison, source against copy. The open list, with owners and ages. And the decisions: which limits and exclusions you agreed, and with whom.

For the first load, the data owner signs all four, plus the traced sample. After that, the pack is built automatically. The owner signs once a month, or when a limit is broken.

And save the results in a table of your own. By default, Databricks keeps the list of table operations for thirty days, and you can query old versions for only seven. Its documentation says that this isn't a long-term backup.

### What tools can't prove

**MEI:** Databricks can also warn you about late or unusually small tables. That's a good alarm. But it compares with the past, not with the source. If a site was never loaded, the table looks normal every day.

AI can write the check queries, and group the reasons in quarantine. But it can't decide that a difference is acceptable. Never let it delete rows, widen a limit, or change a rule to make a check pass.

## Part 9 (114 words, about 0.8 min)

### What to do tomorrow

**MEI:** What can you do tomorrow? Take one table, and last night's run. How many rows arrived, and where did each one end? Then ask the source for its count by site, at the same cut-off. If the two don't agree, you know which site to look at first.

### Close

**MEI:** So don't trust the green light. Trust the balance, and the source.

The article on the SCAITECHS website has the queries, the table of checks, the four pages, and a checklist for your load.

**NARRATION:** Thanks for watching. The new site, the jobs and the figures were invented. This is general information. Test every query and every rule outside production first, on your own data and version.
