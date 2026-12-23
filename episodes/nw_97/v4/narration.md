# Reconciling a Maximo Data Migration: Counts, Keys and Sign-Off: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1450. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (129 words, about 0.9 min)

### Hook

**NARRATION:** It's two in the morning, on the night of the cutover. Fifty thousand rows left the old system. Forty-eight thousand, two hundred arrived.

Three people are looking at the same number. One says that the rest were out of scope. One says that they were rejected. And one says nothing, because he thinks it's his fault.

They may all be right. That's the problem. Nobody can tell.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The night and its numbers are invented.

By the end of this film, you'll be able to answer that question in one minute, at any hour. You'll need four layers of proof. And you'll need to build them long before two in the morning.

## Part 2 (226 words, about 1.5 min)

### Where did every row go?

**MARK:** Most teams compare two numbers. What left, and what arrived. When they differ, the argument begins.

So don't use two numbers. Use four.

How many rows were extracted? How many were excluded, because we agreed not to move them? Old closed work orders, for example. How many were rejected? Those should have come, but something was wrong with them. And how many are really in the new system?

Then you do a subtraction. Extracted, minus excluded, minus rejected, minus loaded. And the answer must be zero. For every kind of record, and for every site.

Let's try it on our bad night. Fifty thousand extracted. One thousand, five hundred excluded by the scope rules. Two hundred and seventy rejected, each with a reason. Forty-eight thousand, two hundred loaded.

What's left? Thirty.

So the argument about one thousand, eight hundred rows was never about one thousand, eight hundred rows. It's about thirty. Now you can go and find them.

### Don't ask the loader

**CHALLENGER:** The loading tool says that everything was processed. Isn't that the number?

**MARK:** It's a number. But "processed" means that the tool dealt with the message. It doesn't prove that the record is there, with the right status, on the right site.

So count in the new system. In the tables, or through its programming interface if somebody else hosts it. Keep the tool's number as a second opinion.

## Part 3 (304 words, about 2.0 min)

### The word on the screen

**MARK:** There's a small trap in the counting, and it catches good people.

In Maximo, each site can use its own word for a status. One site says "waiting", another says "on hold", and underneath, they're the same internal value. If you filter on the word that people see, you miss some of them. Filter on the internal value.

And the work order table holds more than work orders. There are tasks in there, and history, and changes. So decide exactly what you're counting. The article has the query.

Then run it on the source at the moment of the extract, and keep the answer. If the numbers differ later, you'll know whether the source moved, or whether you lost something.

### The right number of wrong links

**MARK:** So the counts agree. Can we go home?

Not yet. Imagine a library after a move. Every book has arrived. Ten thousand books. But the cards in the catalogue point to the wrong shelves.

That's the second layer. Keys. Every record must find its parent. Every asset, its location. Every line, its order. A record that can't find its parent is called an orphan, and you look for orphans twice. Once before the load, and once after.

Keep the old key in a field in the new system, so anybody can trace a record back in one step. And don't trust the technical number that the database generates for itself. It won't survive the move. Use the site, with the asset number or the work order number. But keep the technical number in your staging copy, because long descriptions and attachments are linked through it.

Check for duplicates, too. Two sites can both have a pump number one hundred. That's fine, until the new system forgets the site. And some databases think that a capital A and a small a are the same letter.

## Part 4 (255 words, about 1.7 min)

### Did the content survive?

**MARK:** Third layer. The right records arrived, and they're linked. But did the content survive the journey?

There are two ways to look, and you want both.

The first is a fingerprint. You take the important fields of a record, join them into one line, and calculate a hash. The same on both sides. If one letter changed, the fingerprints differ, and you know exactly which record to open.

But both sides have to build that line in exactly the same way. The same date format, the same decimals, the same character encoding, and the same rule for an empty field. If they don't, every single record looks wrong, and you'll have a very exciting morning about nothing.

The second way is a summary of each column. How many values, the sum, the first date, the last date, and the total length of the text. It's cheap, and it finds a different kind of mistake. If every date moved by one hour, you see it at once. If every description was cut at one hundred characters, you see that too.

The fingerprint tells you which record. The summary tells you which column.

### Long descriptions

**MARK:** Long descriptions need their own rule, because Maximo stores them with formatting. Decide early whether you keep the formatting, or only the words. Then compare after the same conversion on both sides.

**CHALLENGER:** And if we can't read everything back?

**MARK:** Then check a sample, and say so in the report. A check with an honest limit is fine. A check that hides its limit isn't.

## Part 5 (178 words, about 1.2 min)

### The first morning

**MARK:** The last layer isn't technical at all. It's Monday morning.

What will people look at first? Open work, by status and by site. The next dates for preventive maintenance. The stock, in pieces and in money. The value of the open orders, for each supplier. And the hours on the work that's still open.

The business owner already knows these totals from the old system. So put them side by side.

One warning about maintenance dates. Stop the generation of new work before the final extract, and prove that it stopped. If it doesn't, the old system keeps making work orders while you're counting.

### Follow one place

**MARK:** Then do something that no total can do. Ask the owner to choose a location. Any location. And follow it through both systems. The place. The assets in it. Their maintenance plans, with the next dates. And the open work.

Do that for a few places, and let the owner choose them, not you.

An auditor believes a total. A person who has worked there for twenty years believes the pump in the basement.

## Part 6 (197 words, about 1.3 min)

### One pack, two signatures

**MARK:** Put it all together, and you have a pack. The counts, with every difference explained. The exceptions, each with an owner and an action. The fingerprints and the summaries. And the business totals.

Two kinds of people sign it. The person who leads the migration signs for the machinery. The counts and the fingerprints. And the data owner signs for the content.

**CHALLENGER:** Why can't the migration lead sign everything? It would be quicker.

**MARK:** Because only the owner can say whether it's all right to leave a record behind. You can see that a row was rejected. You can't see that it's the only fire pump on the site.

### Agree the limits while it's quiet

**MARK:** And decide beforehand what stops you. An unexplained difference stops you. A link to nothing stops you. Something small can be accepted, with a name and a note.

You agree on that before the first rehearsal. At two in the morning, on the big night, everybody's limits become surprisingly generous.

Then make the same pack in every rehearsal. The first one will be ugly. That's what it's for. By the last one, it should be boring. The final meeting becomes a review of something that everybody has already seen.

## Part 7 (161 words, about 1.1 min)

### Start with one table

**MARK:** You can start tomorrow, even if your load isn't ready.

Take one kind of record. Assets, for example. Write down four boxes. Extracted, excluded, rejected, loaded. Then ask who can explain the second box, and who can explain the third.

If the answer is "we'd have to look", you've found your next task. And you've found it on a normal working day, with coffee.

### Close

**MARK:** The article is on the SCAITECHS website, with the four layers, the query and the contents of the pack.

And our three people at two in the morning? They found the thirty rows in the end. They were duplicates, with a space at the end of the key. It took six hours. With the four boxes, it would have been a small line in a report from three weeks before.

**NARRATION:** Thanks for watching. The night, the people and the numbers were invented. Agree your own limits with your own data owners before you decide to go live.
