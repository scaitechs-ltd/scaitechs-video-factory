# ETL or ELT for Daily Integration: Choose by Freshness, Direction and Failure: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; ETL = "E T L"; ELT = "E L T"; API = "A P I". Read at about 150 words a minute.

Spoken words: 1465. Estimated runtime at 150 wpm: 9:46 plus a 20 s end card.

## Part 1 (82 words, about 0.5 min)

### Hook

**NARRATION:** A load stops on Friday. Somebody repairs it on Tuesday, and it runs again. But some of the changes from those days may be gone. And the load may not tell you.

**MEI:** I'm Mei, an AI-generated presenter.

You'll learn how to choose the right pattern for data that moves every day, how to capture changes without losing any, and how to send data back without going round in circles.

We read the vendor pages on the twenty-fifth and twenty-sixth of December 2026.

## Part 2 (149 words, about 1.0 min)

### Look at where the data lands

**MEI:** Two short names first. ETL means extract, transform, load. A separate engine changes the data on the way. ELT means extract, load, transform. The raw data lands first, and the target database changes it.

For daily work, the target decides more than the tool.

If the data goes into a warehouse, start with ELT. The target has the power, and you can calculate again from the raw data. But personal data also lands raw.

If it goes into a working application, start with ETL. Only checked records arrive. But the rejected ones need an owner.

And if a person or a process is waiting for the answer, neither fits. Send one message, or make one API call. It carries one record, immediately, and the answer is clear: accepted, or not. It's wrong for large volumes.

Most organisations need all three. The mistake is to choose one pattern for everything.

## Part 3 (185 words, about 1.2 min)

### How old may the data be?

**MEI:** People often ask for real time. That's a wish, not a requirement. So ask a better question. What decision becomes wrong if the data is one hour old? If nobody can answer, one hour is fresh enough.

Small batches, every fifteen to sixty minutes, are often the best value. They keep the simple habits of the night load, and most users can't see the difference from a live feed.

But check the smallest interval of your tool before you promise one. For one kind of trigger in Azure Data Factory, the guide says five minutes. The reference pages of its programming interface say fifteen. So that's to confirm, in your own factory.

### One line for each flow

**MEI:** Then write one line for each flow, not for each system. Where does the data land? How fresh must it be? How many records at once? Is there personal data? How often do the rules change? And who sees an error?

The article has a table that turns those answers into a proposal. But one strong reason can overrule it. If raw personal data may not enter the target, plain ELT is out.

## Part 4 (340 words, about 2.3 min)

### Capture the changes

**MEI:** Daily flows move changes, not whole tables. There are three common ways to find them.

The first is a column with the date of the last change. It's simple, and it works in any database. But it doesn't see deletes. And it misses rows that were committed late, unless you add a safety margin.

The other two are features of SQL SERVER. Change tracking is light. It sees a delete, but it only tells you the key. And it gives you the newest values, not the history. Change data capture keeps the full history of the changes. It needs more storage, and more care.

ORACLE, DB2 and PostgreSQL have their own methods.

### The clock that nobody watches

**MEI:** Now, back to that Friday. SQL SERVER doesn't keep changes for ever. By default, change data capture keeps them for three days, and change tracking for two. You can change both periods.

**CHALLENGER:** But if the changes are gone, the load will fail, and we'll see it.

**MEI:** Not always. It can return an incomplete list, and look fine. So the first step of each run must ask one question. Is my last position still valid?

The article has a query for change tracking that asks exactly that. If the position is too old, it says stop, a full reload is needed. If not, it lists the changes. It only reads, but we didn't run it, so test it first.

And a full reload has its own trap. It must also remove the records that no longer exist in the source. The deletes from the gap aren't in any list.

So a safe run has five steps. Check the last position. Read the changes up to a fixed point. Write by key, so that a repeat does no harm. Compare the counts. And save the new position only at the end.

Set that retention period longer than your longest holiday. More days need more storage, so agree the number with your database administrator. And send an alert when the last good run is older than half of the retention period.

## Part 5 (89 words, about 0.6 min)

### Every message may come twice

**MEI:** Queues and capture tools normally promise "at least once". That means a message can arrive twice. So don't try to stop duplicates on the way. Make them harmless at the end.

Send the state, not the step. "The status is now closed" can arrive twice. "Add two hours" can't.

Give each message a stable number, such as the job number with its revision. Store that number together with the data, in the same transaction. And refuse older versions. If revision five is stored, revision four must not overwrite it.

## Part 6 (175 words, about 1.2 min)

### Send data back through the front door

**MEI:** Sometimes the warehouse sends a result back to a working system. For example, a risk score for each asset. Microsoft calls this reverse ETL. The risks are higher here, because people act on the result.

So don't write directly into the tables of the application. Use its supported API or import. Send only the values that changed. Give each field one owner. And mark where a change came from.

**CHALLENGER:** Why does the origin matter, if the value is correct?

**MEI:** Because of the echo. Let me show you with an invented example.

A team sends job statuses to a warehouse every fifteen minutes, and gets a priority score back. After a week, every job shows a change in every run.

The score was written to all jobs, even when it was the same. Each write counted as a change. So the next run sent the job out again.

Now the return flow writes only different scores, through the API, with its own user name. And the outgoing flow ignores a change that contains only the score.

## Part 7 (166 words, about 1.1 min)

### Plan the failure first

**MEI:** Before you plan the schedule, plan the failure.

One bad record is easy with ETL. It goes to a reject table. With ELT, it lands raw, and a test flags it. With messages, it goes to a dead-letter queue. That's a place for messages that failed several times, so that they don't block the others. It needs an owner, and a daily look. Without them, it's only a quiet place to lose orders.

Keep the extract files for a while too. The change list in the source may already be gone when you need it.

And watch for new columns. Change data capture in SQL SERVER ignores a new column until somebody creates a new capture instance for the table. No error tells you.

**CHALLENGER:** We sent an order, and got no answer. So we simply send it again?

**MEI:** Not before you ask. A lost answer doesn't mean a lost request. Ask the receiver what it holds, and only then decide. The same goes for a payment.

## Part 8 (174 words, about 1.2 min)

### What the tools charge for

**MEI:** A word about cost, as we read it in December 2026.

Change data capture in SQL SERVER needs the Standard or the Enterprise edition, and it costs storage, and some load on the source.

Mirroring in Microsoft Fabric copies data for you. On a paid capacity, Microsoft says that the computing for the copy is free. Storage is free up to a limit. But the capacity must be running, and queries are charged.

Azure Data Factory rounds the running time of each activity up to a full minute. That's why a lot of tiny loads, every few minutes, can cost more than one larger load.

And Debezium is open source. You pay for the platform, and for the people who run it.

AI can draft a field mapping, propose test records, or group a hundred rejected messages by cause. But it can't know which system owns a field, or whether an order was already placed. Don't let it resend messages by itself. And don't paste real records with personal data into a public tool.

## Part 9 (105 words, about 0.7 min)

### What to do tomorrow

**MEI:** What can you do tomorrow? Choose your most painful flow, and write its line. Then, on a test system, stop it for three days, and start it again. That tells you more than any demonstration.

### Close

**MEI:** So look at where the data lands, and at what happens when it doesn't.

The article on the SCAITECHS website has the decision table, the query, the table of failures, and a checklist for the first flow.

**NARRATION:** Thanks for watching. The team and its scores were invented. This is general information. Prices and limits can change, so check them for your own version, and test every flow outside production first.
