# SQL SERVER to ORACLE and Back: A Two-Way Migration Playbook: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1480. Estimated runtime at 150 wpm: 9:52 plus a 20 s end card.

## Part 1 (137 words, about 0.9 min)

### Hook

**NARRATION:** Monday morning, five past eight. The weekend went perfectly. Every table was copied, every count agreed, and somebody brought croissants.

Then the first user creates the first new order. She presses save. And the database refuses, because that number already exists.

She tries again. It refuses again.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The people in this film are invented. The croissants too, sadly.

Databases move between SQL SERVER and ORACLE in both directions. Licences change, companies tidy up, applications go to the cloud. And the method is the same each way. Only the details change.

By the end, you'll know what was wrong on that Monday. You'll also know which differences damage your data without giving you any error at all. Those are worse.

## Part 2 (173 words, about 1.2 min)

### The part that no tool sees

**MARK:** The common mistake is to think of this as a copy. There's a tool, you press the button, and the rows go across.

The tools are useful, and we'll use them. But they look at the database. And a lot of your SQL isn't in the database. It's inside reports. It's in the interfaces, in small scripts, and in the application itself.

So you start with a list. Everything inside. Tables with their sizes, views, procedures, triggers, scheduled jobs. And then everything outside that speaks to it.

Give each item an owner, and one decision. Convert, rewrite or retire.

**CHALLENGER:** That's a lot of paperwork before we've moved a single row.

**MARK:** It is. But retiring what nobody uses is often the cheapest saving in the whole programme. A procedure that you retire doesn't have to be converted, tested or explained to anybody.

And write down the collation, or the character set. It sounds dull. It decides how text is compared and sorted on the other side, and we're about to see why that matters.

## Part 3 (303 words, about 2.0 min)

### Nothing, and nothing

**MARK:** Most types of data have a clean partner on the other side. A few don't. And there are four differences that decide whether your data survives.

The first one is my favourite, because it's about nothing.

In SQL SERVER, an empty text is a value. It's like an envelope with no letter inside. In ORACLE, an empty text is null. There's no envelope.

So if you have a column that must be filled, and it holds empty texts, SQL SERVER is content. ORACLE rejects those rows. And if your code asks "is this text empty?", the question stops working. The article has a small example, with the same expression giving two different answers.

### Big letters, small letters

**CHALLENGER:** So if we get past nothing, we're safe?

**MARK:** Not yet. The second difference is case. SQL SERVER usually ignores the difference between capitals and small letters. ORACLE, by default, doesn't.

So in ORACLE, you can have two codes that are the same except for one capital, and both are unique. Bring them to SQL SERVER, and they collide. And in the other direction, a search that found ten records may now find four.

The third is numbers and dates. An ORACLE number can have no stated precision. There's no direct partner for that, so look at the real values before you choose. And an ORACLE date carries a time inside it. A report that expects a simple day may be in for a surprise.

And the fourth is names. ORACLE stores them in capitals, unless they're in quotes. Older releases also have a limit of thirty characters. So keep the names short and without quotes, and the same SQL can work on both sides.

Write this down column by column. Then generate the new tables from that document. If people type them by hand, you'll have two truths by Wednesday.

## Part 4 (179 words, about 1.2 min)

### It compiles, but does it agree?

**MARK:** Now the code. Both databases have a language for procedures. They look like cousins. They have the same nose. But they behave differently at dinner.

A procedure in SQL SERVER can give back a list of rows, simply by running a query. In ORACLE, it hands over a cursor, or it uses a newer feature in recent releases. Temporary tables, error handling, transactions and scheduled jobs follow different rules, too.

Microsoft has a migration assistant for the way to SQL SERVER. ORACLE has migration features in SQL Developer for the way to ORACLE. Use them for the first draft.

And please hear the word "draft".

**CHALLENGER:** The tool converted ninety per cent of it. That sounds nearly finished.

**MARK:** It tells you that the code was translated. It doesn't tell you that it gives the same answer. So for each routine, take the same inputs, and run them on both sides. If the results are equal, it's done. If they aren't, rewrite it, and test it again.

That's the only measure that counts. Not how much was converted. How much agrees.

## Part 5 (340 words, about 2.3 min)

### Moving the rows

**MARK:** Then you move the data. You can export and load files. You can use a pipeline. You can link the two databases, if the network allows it. And if you have very little time for the switch, there are tools that keep both sides in step, while people carry on working.

Choose the simplest one that fits your window. Nobody gives a prize for the most elegant route.

Whatever you choose, make it a script, and measure it. The order is always the same. Switch off the triggers and the links between tables. Load. Switch them on again, and check the links. Rebuild the indexes, and refresh the statistics.

And then, one last step. Every table that makes its own numbers has a counter. Move each counter past the highest number that you loaded, so that the next number is free.

That's what they forgot on Monday. The rows had arrived, but the counter was still at the beginning. So the new order asked for a number that an old order already had.

### The names with accents

**MARK:** There's another quiet one. Characters.

If the code page is wrong, letters disappear, and nobody tells you. A customer with an accent in her name becomes a customer with a question mark in her name. So choose a character set that can hold everything. The article gives the setting for each side. And test with real samples, with accents and symbols. Not with "Test, Test, 123".

### Prove it three times

**MARK:** A load that finished without errors isn't a migration yet. It's a load.

So prove it at three levels. First, count the rows in every table. Then compare totals. The sum of the amounts, the first date and the last date. And for the tables that matter most, compare record by record.

If you use fingerprints for that, prepare the values first. The two databases calculate them differently. So trim the text, use one date format, and agree one rule for our old friend, nothing.

Then every difference is fixed, or explained in writing. And the owner of the data signs.

## Part 6 (192 words, about 1.3 min)

### The cloud has opinions

**MARK:** If you're going to a managed service in the cloud, check one thing early. You get less work, and you also get less control.

A scheduled job, a query across two databases, or a load from a file may have no direct equivalent. So put the service next to your list, item by item, before the design is fixed. And confirm how the licences will be provided. The article compares five services, from one that behaves like your own server to the most managed.

### The way back

**CHALLENGER:** And if it goes wrong on the Sunday night?

**MARK:** Then you go back. And here's the uncomfortable question. Has anybody tried that?

In most plans, the way back is one line. "Restore the old system." It isn't a plan. It's a hope with a full stop.

But your mapping can work in both directions. Your scripts can, too. So rehearse the full sequence on a copy of production size. Measure every step. And then rehearse the way back, with the same care. Keep the old database, read-only, until the business has signed.

That's what "two-way" really means. It isn't that you'll do it twice. It's that you could.

## Part 7 (156 words, about 1.0 min)

### One column

**MARK:** Here's something for this week. It takes half an hour.

If you're on SQL SERVER, choose one important table, and look for columns that must be filled, and that contain empty texts. If you're on ORACLE, look for two codes that differ only by a capital letter.

If you find one, don't be sad. You've just found a problem on a quiet afternoon that wanted to meet you on a Monday.

### Close

**MARK:** The article is on the SCAITECHS website, with the four differences, the load order and the example.

And the first order on Monday? They set the counter, and it was saved at twenty past eight. The croissants were still warm. And in the next rehearsal, somebody created one new record before anybody was allowed to say the word "finished".

**NARRATION:** Thanks for watching. The Monday and its people were invented. Check the current documentation for your own versions, and test every script on a copy first.
