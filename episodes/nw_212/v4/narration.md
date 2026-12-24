# Failed Messages in Maximo: Read, Repair and Resend Without Making Duplicates: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks". Read at about 150 words a minute.

Spoken words: 1421. Estimated runtime at 150 wpm: 9:28 plus a 20 s end card.

## Part 1 (90 words, about 0.6 min)

### Hook

**NARRATION:** Monday morning. Forty failed messages, and one very tempting idea. Select all. Resend.

The list gets shorter. Everybody relaxes. And four jobs that were finished last week are open again.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

That Monday is invented, but the temptation isn't. You'll learn to read a failed message in Maximo, and to check what the other side already holds. Then you'll choose one of four decisions, so that nothing is lost, and nothing arrives twice.

## Part 2 (159 words, about 1.1 min)

### Failed doesn't mean not received

**MEI:** A message in the Message Reprocessing application has a problem. That much we know. What the screen doesn't tell you is whether the other system already has the data.

Think of a timeout. Maximo sends an order. It waits. Silence.

Perhaps the order never arrived. Or perhaps it arrived, it was saved, and only the answer got lost on the way home. In Maximo, those two stories look the same.

So the first question isn't: how do I resend this? It's: what does the receiver hold now?

The answer takes you to one of four decisions.

Resend. The cause was temporary, it's gone, and the receiver doesn't have the change.

Repair. The data is wrong, so correct it first.

Set aside. The receiver already has this change, or something newer.

And ask. It isn't clear, so a named owner decides. "I don't know yet" is a perfectly good decision, as long as it has a name next to it.

## Part 3 (265 words, about 1.8 min)

### Two kinds of queue

**MEI:** Next, see which queue you're in. It tells you how urgent your morning is.

A sequential queue sends one message at a time, first in, first out. There's only ever one error. But everything behind it waits. One decision from you, and the whole line moves.

A continuous queue works in parallel. One message fails, the others carry on. Nothing is blocked, so nobody shouts. And the failures collect quietly. The danger here is the order. A message that failed on Friday may be older than a change that succeeded on Saturday.

Remember that Friday message. It's the one that reopens finished jobs.

### Three parts to read

**MEI:** Now open one. IBM's documentation for release seven point six point one point two describes three parts.

The error data says what went wrong. The message content is the original message, and you can edit it. The internal record is the message after Maximo processed it, and you can't.

That last part exists only for inbound messages, and only when Maximo's processing got far enough. If it's there, compare it with the original. The difference is what your own mapping changed. If it's missing on an inbound message, suspect the mapping before you blame the partner. It's more polite, and it's quicker.

Then the status. An older IBM guide describes two. Retry means it can be processed again. Hold means it's waiting for a person. Confirm the labels on your release.

One habit saves hours. Read the first error, not the last one. Forty errors can have a single cause. Group them by interface and by error text, before you open anything.

## Part 4 (140 words, about 0.9 min)

### Look before you touch

**MEI:** Here's the step that prevents duplicates. Always in the same order.

Save a copy of the message. Find the business key, for example the purchase order number, with its revision. Then go and look for that key in the receiving system.

If the receiver holds the same revision, the work is done. If it holds a newer one, a resend would take the record backwards. In both cases, set the message aside.

If it holds nothing, or something older, go on to the cause of the error.

And look for gaps. The receiver has revision one, and you're holding revision three. Then where's revision two? Send them in order.

The best protection is a receiver that ignores a second copy by itself. Until every interface can do that, the check is a person. On Monday morning, that person is you.

## Part 5 (245 words, about 1.6 min)

### Repair the cause

**MEI:** Message Reprocessing lets you edit the message. It feels wonderful. You change one code, press a button, and it goes through.

But the sender still holds the wrong value. The next update brings the same error back. And now the two systems disagree, because Maximo holds a value that nobody sent.

So repair the cause. If a labour code is missing in Maximo, add the code. If the partner sent the wrong one, ask the partner to correct it.

Edit the message only when the source can't be corrected in time. Then record who changed it, what they changed, and why. And keep the original text.

**CHALLENGER:** Can't I just delete the bad ones?

**MEI:** Carefully. An IBM support article, written for Maximo seven point five, warns about a function called Delete Queue Data. Without parameters, it deletes all the messages in the queue. All of them, including the good ones. So copy the messages first, test outside production, and check the steps for your release with IBM Support.

### If you use Kafka

**MEI:** If your messages travel through Apache Kafka, the rules change. You can't delete a message from Manage. You mark it, and Manage skips it. The message itself stays in Kafka until its retention time ends.

And IBM's page for seven point six point one point two adds a warning. On a sequential queue, one failed message stops the cron task, the scheduled job that moves the messages, until somebody corrects it, marks it for deletion, or it expires.

## Part 6 (219 words, about 1.5 min)

### Forty messages

**MEI:** Now let's do that Monday properly. Our invented contractor sends job updates to Maximo, on a continuous queue. The database restarted on Saturday. Forty messages are waiting.

This time, Maximo is the receiver. So the analyst looks up each job in Maximo, and writes down the revision it holds.

Seventeen are safe to resend. Ten met a locked record, and seven a refused connection. Both causes are gone.

Eleven need a repair. Eight of them contain the same missing labour code. One new code, eight messages solved. The other three have a description that's too long.

Nine are set aside. Five are already applied, because the contractor sent them again. Four are older than what Maximo holds. There they are. Those are the four that would have reopened finished jobs, if the status rules allow it.

And three go to the owner of the interface, because the error text explains nothing.

Now the analyst sends one message. Just one. Checks the job, and then sends the other sixteen. The same with the repairs: one first, then ten.

At the end, the count must close. Twenty-eight processed. Nine set aside, with a note. Three open, with a name and a date. Forty.

"Resend all" would have been quicker. It would also have sent nine messages that Maximo no longer needed.

## Part 7 (124 words, about 0.8 min)

### Let a script do the sorting

**CHALLENGER:** That's fine for forty. What about four hundred?

**MEI:** Then let a script sort the list. There's a small Python program with the article, and a sample of forty messages to practise on. It reads one file, writes another, and never connects to Maximo.

Its best rule is the first one. If nobody has checked the receiver, the answer is always: ask. Even when the error looks harmless.

There's also a read-only query that looks for duplicates you may already have: two or more work orders with the same external reference. It assumes that your interface fills those fields, and many use another one. So check first. And a row is only a question. Some partners raise several work orders for one reference on purpose.

## Part 8 (179 words, about 1.2 min)

### Tomorrow morning

**MEI:** Tomorrow morning, choose your most important interface, and write one page.

The business key, and the field that shows which copy is newer. The person who may repair a message, and a deputy. Where to look in the receiving system. How long a message may wait before somebody gets a call. And where the copies are kept, and for how long.

Be careful with those copies. A message can contain names and phone numbers. Give them the same access rules as Maximo, and delete them on schedule.

Then ask your developer one question. Can this interface ignore an older revision? If the answer becomes yes, a tired person on a Monday can do much less harm.

### Close

**MEI:** So the button says resend. Your job is to ask what the other side already knows.

The script, the sample and the sources are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The forty messages were invented, and the sources were checked in December 2026. Some of the IBM pages describe older releases, so test each step on yours, outside production.
