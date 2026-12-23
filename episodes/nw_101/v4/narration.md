# Getting Data Into Maximo: MIF, REST and MxLoader for Loads and Feeds: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1650. Estimated runtime at 150 wpm: 11:00 plus a 20 s end card.

## Part 1 (134 words, about 0.9 min)

### Hook

**NARRATION:** A technician is standing in front of a pump. One pump. He looks at his tablet, and the tablet says that there are two.

Same description. Same room. Two different numbers. One has all the maintenance history. The other one has today's job.

Nobody typed it twice. A partner's computer sent a message, the network hiccupped, no answer came back, and so it politely sent the message again.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The technician and his twin pumps are invented.

Today is about getting data into Maximo. Once, for a big load, or every day, for a feed. We'll choose the route, we'll decide what happens when a message fails, and we'll make sure that one pump stays one pump.

## Part 2 (234 words, about 1.6 min)

### Who's knocking?

**MARK:** There are three families of route into Maximo. The same goes for Maximo Manage, in Maximo Application Suite.

And all of them should end in the same place. The business objects. That's the part of Maximo that knows the rules. What's mandatory, which status may follow which, and who's allowed to do what.

So the route isn't a question of taste. Ask three things. Who sends the data? How often? And what should happen when a record fails?

If a partner system sends messages, you probably want an enterprise service. That's the inbound door of the Maximo Integration Framework. The message can come from a file, from an interface table, from a queue, or from a call that waits for the answer. Often it goes into a queue, and the sender gets on with its day.

If an application calls in and wants an answer at once, use the REST interface. It can create, update or delete one record, or send many in one request.

And if a person needs to load something from a spreadsheet, there's MxLoader. It's a community tool that works from Excel.

### Read the small print

**MARK:** One word about MxLoader. According to its official page, you can download it and use it free of charge. But others may only copy it and pass it on for non-commercial purposes. And the support is a community forum, not an official channel. So check the licence first.

## Part 3 (207 words, about 1.4 min)

### Three filters on the way in

**MARK:** Let's follow a message that doesn't wait. It arrives, it's checked, it goes into the queue, and the sender hangs up. A little later, Maximo picks it up. And now it passes three places where you can shape it or check it. Use them in this order.

First, processing rules. You configure them. You don't write code. They can change a value, or skip a message. For example, leave out everything for a site that's closed.

Second, automation scripts. Use them when the translation is too complicated for a rule. Maybe one record has to become two.

And third, the business objects. The same checks that a person meets on the screen.

And Maximo can keep the translation of codes as data, for each partner. So when a partner invents a new code, you add a row. You don't need a new release.

### The rule that's in the way

**CHALLENGER:** What if a rule blocks a good record? Can't we write that one straight into the table?

**MARK:** No. Not even that one.

You'd skip the validation. The calculated fields and the hierarchies would get out of step. And it's very hard to undo. If a rule blocks a valid record, then correct the data, or correct the configuration. But don't walk around the rule.

## Part 4 (257 words, about 1.7 min)

### The till and the supermarket

**MARK:** Sooner or later, a message fails. And what happens next depends on the queue.

There are two kinds. The sequential queue is a small shop with one till. Everybody stands in order. If the first customer can't find his wallet, everybody waits. One failure stops the feed.

The continuous queue is a supermarket with several tills. One customer has a problem, and the others carry on. It's faster. But nobody promises who gets out first.

**CHALLENGER:** So which one do we take?

**MARK:** If a status change must follow the record that it changes, use the small shop. If the messages have nothing to do with each other, use the supermarket.

When a message fails, Maximo tries again, several times, depending on how you've configured it. Then it asks for help. It sends a notification to an address in the settings. And a person opens a screen called Message Reprocessing. There, you can look at the message, correct it, send it again, or delete it.

### Whose mailbox is it?

**MARK:** Here's my favourite question for any interface. Who reads that notification? And how quickly do they have to act?

Agree on that before go-live. Because a blocked sequential queue stops a whole feed.

And if you use Kafka as your message system, there's a difference. Maximo Manage can't delete a Kafka message. It stays there until its retention period ends. So on the same screen, you skip it instead.

For large imports from files, there's another way. The errors go into a file. You download it, correct them all together, and import it again.

## Part 5 (299 words, about 2.0 min)

### Nobody moves in before the house

**MARK:** Now the order of the load. It follows who depends on whom.

A location needs its site. An asset needs its location. Preventive maintenance needs its asset and its job plan. And an open work order may need all of them.

So you begin with the organisations, the sites and the lists of values. Then companies, items and locations. Then assets. Then the job plans and the maintenance. And the open work goes last.

You can load it level by level. Or you can send a parent and its children together, in one message.

### Faster, without cheating

**CHALLENGER:** We have one weekend. How do we make it quicker?

**MARK:** Put several records in one message, for a start. It costs far less than one call for each. But find the right size by testing. If the batch is too big, one bad record or one timeout means that you repeat a lot of work.

By default, a bulk request to the REST interface saves each record on its own, and tells you which ones failed. You can also ask for all or nothing. That's good for a small set that must arrive together.

Then use several workers, if the messages are independent. And in Maximo Application Suite, you can give integration its own servers, so a heavy load doesn't slow down the people who are trying to work.

You can also switch off some heavy things, but only where the product supports it, and only for the load. Escalations that would react to half-loaded records. Workflows that start by themselves. Messages to other systems that don't need them.

But write down every switch that you turn off. Because on Monday morning, somebody has to turn them on again. And never switch off validation, and never remove a trigger in the database to save time.

## Part 6 (281 words, about 1.9 min)

### The same message, twice

**MARK:** So, back to the two pumps. Partner systems send things again. A timeout, a restart, a small network problem. And during a migration, you'll repeat batches yourself. The second run should give exactly the same result as the first. The word for that is idempotency.

It comes from three habits.

First, match on a business key. The asset number, with its site. Or the partner's own reference, in a field of its own. Don't match on a number that the computer made up.

Second, don't say "create". Say "add or update". If the record isn't there, Maximo adds it. If it is, Maximo updates it. The article shows the request, with placeholders for you to replace.

And third, keep the sender's message number, or the name of the file. If the same file comes in twice, you recognise it, and you skip it at the door.

**CHALLENGER:** But a second "create" would just fail, wouldn't it?

**MARK:** If you're lucky, yes. If the number is generated automatically, it doesn't fail at all. It quietly makes a second pump. And that's what our technician was looking at.

### A user with a very narrow job

**MARK:** An interface can write to your system. So treat it like a person who can write to your system. Give each one its own user, with only the rights that it needs.

Give it a key instead of a password. Send the key in the header of the request, never in the web address. And when the partner leaves, or the key may have leaked, delete it.

Then watch. Look at Message Reprocessing every day. Set an alert for errors, and for a queue that keeps growing. And keep the files and the answers for each batch.

## Part 7 (238 words, about 1.6 min)

### A house move, or the morning post?

**MARK:** A migration and a daily feed are different animals.

A migration is a house move. You rehearse it, and at the end, you count the boxes. MxLoader has a place there, for reference data and corrections.

A feed is the morning post. It has to run by itself, every day, and survive its own bad days. MxLoader doesn't belong there, because it needs a person and Excel.

For a feed, look at what the partner can do. If they send messages, use queues. If they want an answer at once, use the REST interface. If they can only write to a database, use interface tables.

### One question this week

**MARK:** This week, choose one interface that's already running. Ask two questions.

If the same message arrives twice, what happens? Try it in a test system.

And who gets the notification when it fails? Find the address. Send it a short, friendly email. If nobody answers, you've learned something important.

### Close

**MARK:** The article is on the SCAITECHS website, with the examples, the load order and the controls. Behaviour can differ between releases, so check the documentation for your version.

As for our technician, he now has one pump on his tablet. The partner's computer still sends some messages twice. It just doesn't matter any more.

**NARRATION:** Thanks for watching. The technician and the pumps were invented. Test every route on a system that isn't production, and check the licence of every tool before you use it.
