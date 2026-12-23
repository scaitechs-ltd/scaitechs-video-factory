# Maximo Integration That Lasts: Publish Channels, Enterprise Services and REST: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1630. Estimated runtime at 150 wpm: 10:52 plus a 20 s end card.

## Part 1 (140 words, about 0.9 min)

### Hook

**NARRATION:** A supplier phones on a Friday afternoon. He's very polite. He'd like to know when he'll be paid.

The order was approved in Maximo eleven days ago. Finance has never heard of it.

And the message between them? It isn't lost at all. It's sitting on a screen, with a clear error beside it. It's been waiting there for eleven days, for somebody to look.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The supplier is invented, and so are his eleven days.

Nothing was broken in that story. The software did its job. The design forgot a person. So let's look at the few parts that every Maximo interface is built from, when to use each one, and how to build something that still works after the next upgrade.

## Part 2 (235 words, about 1.6 min)

### Six parts, six jobs

**MARK:** The Maximo Integration Framework has a long name, and people call it MIF. It looks big. It's really a small box of parts.

Think of a post room. The object structure is the form. It says what's in the message, the main record, its children, and which fields. It's the contract between Maximo and the other system.

A publish channel is the tray for outgoing post. It sends something when an event happens, for example when a purchase order is approved.

An enterprise service is the tray for incoming post. It takes the message, and applies it to Maximo.

An invocation channel is the telephone. Maximo calls somebody, and waits on the line for the answer.

**CHALLENGER:** Why so many? Couldn't one part do everything?

**MARK:** Because a letter and a phone call aren't the same thing. We'll come to that.

The external system and its endpoint are the address, and the way to get there. And the REST API is the counter at the front. Somebody walks up, asks a question, and gets an answer.

### Nobody jumps the queue

**MARK:** All of these pass through the business objects of Maximo. So the validation and the security apply to an interface, exactly as they do to a person at a screen.

That's a gift. And it's why you never write incoming data straight into the database. It looks faster. But you're climbing in through the window, and nobody checks what you're carrying.

## Part 3 (266 words, about 1.8 min)

### Going out

**MARK:** Let's follow our purchase order on its way out. Somebody approves it. The publish channel hears the event, and puts a message on the outbound queue. From there, it goes to every external system that uses that channel.

Three small choices decide whether this gets old gracefully.

The first one is to filter early. Finance usually wants the approved order. It doesn't want to hear about every time somebody saved a draft and went for a sandwich. So filter at the source, and publish only the events that somebody needs.

The second is to translate in one place. The other system has its own field names and its own codes. Put that mapping in one map, or one script, at one point. Then, when the partner changes something, you change one mapping. You don't go hunting in five places.

And the third is not to share. Every partner gets its own object structure.

**CHALLENGER:** Maximo already comes with one for work orders. Why not use that for everybody?

**MARK:** Because one day, one partner asks for one more field. You add it. And now it appears in everybody's messages, including the partner whose system stops when it sees something new.

### When it can't be delivered

**MARK:** Messages fail in two ways. Sometimes, the other side isn't available. Then the message waits in the queue, and Maximo tries again. And sometimes, there's something wrong with the data. Then it goes to error handling, and a person has to act.

Both cases should raise an alert that reaches the support team. Not only a row in a table. Our supplier had a row in a table.

## Part 4 (330 words, about 2.2 min)

### Coming in

**MARK:** Now the other direction. Incoming messages wait in a queue, and there are two kinds.

The sequential queue is like one person at one desk. One message at a time, in the order they arrived. If one fails, everything stops behind it until somebody repairs it. You use it when the order matters. A status change can't arrive before the record that it belongs to.

The continuous queue is like a row of open desks. Several messages at once, and if one fails, it goes to the side while the others carry on. You use it for higher volumes, when each message stands alone.

**CHALLENGER:** So the continuous one is better. It doesn't stop.

**MARK:** It's faster. But it doesn't keep the order. So ask one question. If message two arrives before message one, does anything break? If it does, you want the single desk.

### The screen that nobody opens

**MARK:** Failed messages land in an application called Message Reprocessing. There, somebody can correct them, and send them again. Another one, Message Tracking, can record what was received and what was processed.

They're good screens. But they don't phone you. So before you go live, agree who looks at them, and how often. And write down the name.

An error queue that nobody reads is the same as no error handling at all.

### What if it comes twice?

**MARK:** There's another trap with incoming messages. Imagine that a partner sends you a record. The answer is slow. The partner gets nervous, and sends it again.

Do you now have one record, or two?

You want one. So match on a business key, such as the partner's own reference, in a field that you agreed. And use the operation called Sync. If the record isn't there, it adds it. If it is there, it updates it.

But check which key it's using. Normally, that's the primary key, unless the object structure has an alternate key. If the message carries that key, sending it again updates the same record. If it doesn't, you can get twins.

## Part 5 (258 words, about 1.7 min)

### When somebody is waiting

**MARK:** Queues are patient. But sometimes, there's a person looking at a little spinning circle.

That's where REST comes in. A portal checks the details of an asset. A phone creates a service request. A report reads a short list. They ask, and they need the answer now.

So keep the answer small. You can ask for only the fields you need, only the records you need, and one page at a time. The article shows a complete example of such a request.

And give every system that calls you four things. Its own object structure. Pages, for the long lists. An integration user, with only the rights that the job needs. And an API key that belongs to that user.

**CHALLENGER:** The developer already has a login. Can't they use that?

**MARK:** Please don't. Never a personal login. One day, that developer changes a password, and your portal goes dark. With a key and its own user, you can replace the key, or take it away, and nobody else notices. In Maximo Manage, keys are the normal way for systems to call the API.

### Be careful with the telephone

**MARK:** And the invocation channel, the one that calls out and waits? Keep it rare.

While Maximo waits for the other system, the user is waiting too. So a slow partner makes Maximo slow. And guess who gets the complaint.

Use it only when you need the answer before you can continue, such as a check that must pass before a record is saved. And set a timeout, with a message that a human being can understand.

## Part 6 (253 words, about 1.7 min)

### Who owns what?

**MARK:** Interfaces with a finance system test all of this at once. And the hardest question isn't technical. Which system owns each record, and each status?

It varies. But one split is common. Maximo owns the work, and the receipt of the goods. Finance owns the financial records. So the approved requisitions and the receipts go out. The order numbers and the invoice status come back. Each flow has one direction.

If both sides can change the same thing, they will. And then two systems will politely disagree, forever.

Keep the mappings for cost codes and suppliers as data, too. Then a new code is a new row, and not a new release.

### Get ready for the next move

**MARK:** Upgrades break interfaces in very predictable ways. Custom Java classes, compiled for the old release. Files written to a local disk. Queue settings that live in the application server. And partners that log in with a user name and a password.

If you move to Maximo Application Suite, all four of those change. Manage runs in containers there, and the queues and endpoints are configured differently.

So keep a catalogue. One line for each interface. Where it goes, how, which structure, which queue, which login, who owns it. And one test that you can repeat.

Then, after a fix pack, or a partner change, or an upgrade, you find the lines that are affected. You run the same tests. You correct what fails. And you write down the result, and the date.

It isn't glamorous. But nobody has to remember anything.

## Part 7 (148 words, about 1.0 min)

### Open the screen

**MARK:** So here's your small job for this week. Open Message Reprocessing. Look at the oldest message in there, and at its date.

Then ask who was supposed to see it.

If there's a name, and the list is short, well done. If everybody looks at somebody else, you've just found your first improvement. It doesn't need a project, or a budget. It needs a name, and an alert.

### Close

**MARK:** The article is on the SCAITECHS website, with the six parts, the example request and the list for your catalogue.

And our supplier? Somebody opened the screen. One code was wrong. They corrected it, sent the message again, and finance had the order that afternoon.

He was very polite about it. He did mention the eleven days.

**NARRATION:** Thanks for watching. The supplier and his order were invented. Check IBM's current documentation for your own version before you change an interface.
