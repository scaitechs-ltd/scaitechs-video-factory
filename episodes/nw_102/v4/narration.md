# Getting Data Out of Maximo: Publish Channels, REST Queries and Extracts: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1648. Estimated runtime at 150 wpm: 10:59 plus a 20 s end card.

## Part 1 (139 words, about 0.9 min)

### Hook

**NARRATION:** A buyer is writing a purchase order. She types two lines, and saves it. She changes the quantity, and saves it. She goes for a coffee, comes back, corrects a typing mistake, and saves it.

By lunchtime, she's saved it eleven times. It isn't even approved yet.

And in the finance department, a computer has received eleven purchase orders.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The buyer, her coffee and her eleven orders are invented.

Nothing is broken here. Maximo did exactly what it was told. Every save sent a message.

So today, we'll talk about getting data out of Maximo. When Maximo should speak first, when it should wait to be asked, and how you avoid lost messages, duplicates, and a slow Monday morning for everybody.

## Part 2 (351 words, about 2.3 min)

### Who starts the conversation?

**MARK:** There are only two models. Push and pull.

Push means that Maximo decides. Something happens, and Maximo sends a message. The part that does this is called a publish channel. It doesn't expect a reply. It's like putting a letter in the post.

Pull means that the other system decides. It asks a question when it's ready, and it takes the answer. That's usually the REST interface. It's like going to the library.

Then there are two quieter routes. You can produce files in batches, or keep a separate copy of the database for reports. That isn't live data, and it doesn't need to be.

And a person can pull some records into Excel with MxLoader, a free community tool. That's fine for a check or a snapshot. It isn't for a feed that runs every night.

**CHALLENGER:** What if we need an answer from the other system while the user waits?

**MARK:** Then that's the exception. It's called an invocation channel. It calls out, and it waits. Today, we're mostly posting letters, and visiting libraries.

### Eleven letters

**MARK:** Let's fix the buyer's problem.

When you switch on a publish channel, it listens to one main kind of record. Every save can produce a message. So the main design question isn't what you send. It's what you don't send.

There are three places to filter, and the first is the cheapest.

It's the event filter. A small script asks one question. Is this event worth sending at all? For our buyer, the answer is no, no, no, eleven times. And then the order is approved, and the answer is yes. One order, one message.

The second place is the processing rules. They're configuration. They can skip a message, stop it, or change a value. But by that point, Maximo has already built the message. You've written the letter, put it in an envelope, and then thrown it away.

The third place is a piece of code that changes the shape of the message, for the system that will read it.

So put the big decision first. Publish the approved order, not every save of a draft.

## Part 3 (328 words, about 2.2 min)

### When nobody opens the door

**MARK:** So the message leaves. But the other system is down for maintenance. What now?

The message waits in a queue, and Maximo tries again. If it keeps failing, it goes to a screen called Message Reprocessing, and the integration administrator gets a notification. So the message is still there. That's the good news.

Now the part that people forget. Imagine that the other system receives the message, and saves it. But its answer gets lost on the way back. Maximo doesn't know. So it sends the message again.

**CHALLENGER:** So the other system gets everything twice?

**MARK:** Not everything. But sometimes, yes. And it has to be ready for it.

The receiver should look at two things. The business key, like the order number. And the change date. If the message is older than what it already has, it ignores it.

This is good practice for queues in general. It isn't a promise in the product's documentation. So write it down as a requirement for the team on the other side, and don't just hope.

### Save, then say thank you

**MARK:** There's one more rule for the receiver, and the order of the words matters. Save, then confirm.

If you save first, and something breaks, the worst thing that can happen is a duplicate. If you confirm first, and then fail to save, the message is gone. Maximo thinks that you have it. You think that it never came.

### One line, or many?

**MARK:** You also choose how the queue behaves. A sequential queue sends one message at a time, in order. If one fails, the others can be stuck behind it.

A continuous queue sends them in parallel. It's faster, and the others carry on. But the order isn't guaranteed, so the receiver has to compare the change dates. Official support for that arrived with Maximo Manage 8.7.

With Kafka, old messages stay on the topic for a while, until the retention period ends. That helps you after a problem. It also makes that protection against duplicates even more important.

## Part 4 (138 words, about 0.9 min)

### Pack a small suitcase

**MARK:** What goes into the message? Less than you think.

A message is a contract with the people who read it. Every field that you add, somebody has to build, send, protect and maintain.

So give each receiver its own structure. If two systems share one, and you add a field for the first, it turns up at the second, uninvited.

Send only the fields that they use. Always include the business key and the change date. Send the tasks with their work order only if somebody needs them. And do the translation of codes in one place.

**CHALLENGER:** We only want to rename one field. Surely that's harmless?

**MARK:** Adding a field is usually safe, if the receiver is tolerant. Renaming one breaks the contract. So make a new structure, and give the other side some time to move across.

## Part 5 (293 words, about 2.0 min)

### Only what's new, please

**MARK:** Now the library. The other system wants to know what has changed since last time. It shouldn't read every book again.

So it keeps a bookmark. That's the latest change date that it has received. Next time, it asks only for the records that changed since then. It sorts them by date, and reads them page by page. The article has the full request, ready to adapt.

It sounds perfect. It has three holes.

First, a record can be saved in the same second as your bookmark, or committed a moment late. And you'd miss it. So start slightly before the bookmark. You'll see a few records twice, and you drop the repeats by key and date.

Second, the next bookmark has to come from the data, never from the clock of the system that asks. Two computers rarely agree about what time it is.

And third, the sneaky one. A deleted record never appears. It isn't there to be found. So send deletions through a channel. Or use a status, and don't delete. Or compare the two lists of keys from time to time.

### A back room for the heavy work

**MARK:** Some questions are simply heavy. A big analysis. A reconciliation over many years. Don't run those on the system where people are trying to save a work order.

Use a copy that can only be read. It could be a replica, or a restore on a schedule. But remember that it holds the same data as production. So it needs the same access control.

And for a large batch, a publish channel can also export on demand. You choose the records with a condition, and it splits them into messages of a set size. If it stops on a failure, you fix it, and resume from that channel.

## Part 6 (277 words, about 1.8 min)

### Nobody asks for free

**MARK:** Every question from outside is a query on your production database. And every message that you publish adds work to somebody's save. So this is about capacity, too.

Filter tightly. Take only a few fields. Run the big ones when it's quiet. Ask your database administrator whether there's an index on the change date. And in Maximo Application Suite, you can put users, integration and reports on separate servers.

And be reasonable about how often you ask. If something changes three times a day, don't ask about it every two minutes. That's a child in the back of a car. "Are we there yet?" Just publish it.

Then the keys. Each receiver gets its own user, which can only read, and its own key. The key goes in the header of the request. When the receiver retires, so does the key. And protect the address that you publish to, as well.

### A run that didn't happen

**MARK:** And watch both directions. If Maximo pushes, set an alert for a queue that's growing. If the other system pulls, it should record every run. The bookmark, how many records, how long it took.

And it should shout when a run is missed. An error makes a noise. A job that never started is completely silent.

### Three questions

**CHALLENGER:** So which is better, push or pull?

**MARK:** Ask three questions. How fast do they need to know? How much changes? And what can the other side actually do?

Approvals, receipts and status changes are usually a push. Reports and catching up after an outage are usually a pull. And many good designs use both. A feed runs all day, and now and then, a pull checks whether anything was missed.

## Part 7 (122 words, about 0.8 min)

### Count the letters

**MARK:** Here's something small for this week. Choose one publish channel that's already running. Count how many messages it sent yesterday. Then ask the people who receive them how many they really used.

If they're far apart, you've found your first event filter.

### Close

**MARK:** The article is on the SCAITECHS website, with the request, the comparison of the queues and a checklist before you go live. Releases can differ, so check the documentation for yours.

And our buyer still saves her order eleven times. But now finance hears about it once, when it's approved.

**NARRATION:** Thanks for watching. The buyer and her purchase order were invented. Test every route outside production, and agree the duplicate rules in writing with the team that receives your data.
