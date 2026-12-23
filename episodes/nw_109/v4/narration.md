# Switch Off Maximo 7.6 Without Losing Its History: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1623. Estimated runtime at 150 wpm: 10:49 plus a 20 s end card.

## Part 1 (128 words, about 0.9 min)

### Hook

**NARRATION:** In a cold little room, there's a server with a yellow note on it. The note says, "Do not switch off. Ask Peter."

The new system has been running for months. Nobody has changed a single record on the old one. The light is still blinking.

And Peter has retired.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. Peter, the note and the cold little room are invented.

But I think you know that server. After the move to Maximo Application Suite 9.2, many organisations keep Maximo 7.6 running, "just in case". So today, let's find out what "just in case" costs, where the history can go, and how to reach the switch without being afraid of it.

## Part 2 (135 words, about 0.9 min)

### The price of just in case

**MARK:** What do you pay for a system that nobody updates?

You pay a premium for support. You pay for the servers, and they're always on. You pay for the database licence. And you pay for security patches, on an old system that still holds all your data.

And you pay every month. It's like renting a garage for a car that you sold.

**CHALLENGER:** But we need the history. The auditors ask for it.

**MARK:** They do. But look at what they ask for. They ask for the history. They've never asked for the server.

That's the whole idea. You move the history to a place where normal reporting tools can read it. You prove that it's complete. And then you switch the old system off. The grand name for it is application retirement. Peter would approve.

## Part 3 (307 words, about 2.0 min)

### Four kinds of attic

**MARK:** So where do you put it? There are four options, and the right one depends on why you're keeping it.

The first is to archive in place. Old records move to separate tables, while Maximo carries on. People usually do this before an upgrade, to make the database smaller. But if you want to see the old records on the screen, somebody has to build copies of the applications.

The second is a copy of the whole database that nobody can change. It's a fast way out, and the auditors see exactly the same data. But the licence and the patches stay. You've moved the garage, and you're still paying the rent.

The third is a lakehouse. You keep the tables as files, in cheap storage, and you only pay for computing when somebody asks a question. At a large scale, that has the lowest cost. But the columns have technical names, so somebody must build friendly views. And you have to control who sees what.

And the fourth is a retirement product. You buy it. It has the retention rules, a viewer, and something called legal hold. That means that a record can't be deleted while a case is open. It suits strict legal retention. It also has a licence cost, and your data lives in its format.

### Start with the reason

**CHALLENGER:** Which one should we take?

**MARK:** Finish this sentence. "We're keeping the history, because..."

If you say "because we need to get out quickly", look at the copy. If you say "because there are twenty years of it, and we want to analyse it", look at the lakehouse. If you say "because the law is very strict with us", look at the product. And then ask the people who know that law.

If you can't finish the sentence, you're not ready to choose. And that's useful to know, too.

## Part 4 (253 words, about 1.7 min)

### From boxes to shelves

**MARK:** Let's say that you choose the lakehouse. How do you build it?

You go in stages. And they have pretty names. Bronze, silver and gold.

But first, you freeze the old database, and you take out the complete tables. Take the descriptions as well. Maximo keeps tables that explain its own tables, and lists that explain its codes. If you leave those behind, somebody in ten years will look at a column called "status", and wonder what the letters mean.

Bronze is the box, exactly as it came out of the van. You don't change anything. And you put a seal on it, called a checksum. If a file ever changes, you'll see it.

Silver is where you unpack. The dates become real dates. The local words for a status get one common meaning. The long descriptions go back to their records. The attachments get an index. And you keep the original Maximo keys, always.

And gold is the shelf that people actually visit. One view for the history of work. One for assets. One for purchase orders, and one for invoices. With names that a human being would use.

### The rules of the house

**MARK:** And in all of those stages, the same rules apply. How long do we keep each kind of record? Who may read it? Who has looked at it? And is it encrypted?

An archive is quiet, but it isn't harmless. It still holds people's names, and what things cost. So treat it with the same respect as the system that it came from.

## Part 5 (310 words, about 2.1 min)

### The sum before the switch

**MARK:** Now, the important part. How do you know that everything's in there?

You do a sum. Everything that was in the old system, at the moment of the freeze, has to be in the archive. Every record. And each one has a label, which says what happened to it in the move. This one was migrated to the new system. This one was left out by a rule. This one was rejected, and the reason is written down. And this one was archived first, and then purged, which means deleted on purpose.

So if you gave every record one bucket during the move, that bucket is now its label.

Invented numbers again. There were eighty thousand purchase orders at the freeze. Fifty thousand were migrated. Thirty thousand weren't. How many are in the archive?

**CHALLENGER:** Thirty thousand. The ones that we left behind.

**MARK:** That's what most people say. But the answer is eighty thousand. All of them, with their labels.

Because the archive isn't a box for leftovers. It's the record of what the old system was. If somebody asks about an order from that time, you look in one place.

So the difference has to be zero. For work orders, for purchase orders, for invoices. And for the attached files, too, because those are the first thing that people forget.

Then check the totals in money. And take a sample, and compare the fingerprints of the data.

### Nothing can be put back

**MARK:** Until that sum is signed, don't delete anything, and don't switch anything off.

It sounds obvious. But there's always somebody with a budget and a date. So say it simply. If we delete something that was never proven to be in the archive, we can't rebuild it from the new system. It was never there.

And keep the evidence next to the archive. Not in somebody's mailbox. We've seen what happens with Peter.

## Part 6 (311 words, about 2.1 min)

### The walk to the switch

**MARK:** So the sum is signed, by the people who own the data, and by the people who look after the records. Now you can start walking.

First, the reports. Some people still open an old report, on the last Friday of the month. Find those reports, point them at the archive, and check that the totals are the same.

Then the legal side. Every kind of record has a retention period that somebody has agreed to. And if a record is on hold because of a case, that hold moves with it. How long you must keep something, and what may be deleted, is a question for your records manager and your lawyer. Not for a film.

Then check the attachments. Were they copied? Do the checksums match? And then open some, from the archive, and look.

Then one final backup. Keep it for as long as your retention policy says. Encrypted, with instructions for how to restore it. Write those instructions for somebody who's never seen Maximo 7.6. Because by then, that's who it will be.

### Really off

**MARK:** And then you retire everything around it. The licences. The support contract. The servers. The certificates, and the accounts that programs use to sign in.

Don't skip that last one. An old account, that still works, on a system that nobody watches, is an open window at the back of the house.

And finally, you write a certificate. One page that says that this system was decommissioned, on this date, and here's the proof. File it. One day, somebody will ask what happened to Maximo 7.6, and it'll take one minute to answer.

**CHALLENGER:** Can't we leave it on for one more year, to be safe?

**MARK:** You can. If you know what you're waiting for, write it down, with a date and a name. If you don't know, that isn't safety. It's a yellow note.

## Part 7 (179 words, about 1.2 min)

### Find your Peter

**MARK:** Here's one small thing for this week. Find out who used the old system in the last three months. Not who has access. Who really logged in, and which report they opened.

It might be a long list. But it might be three people, and one report. And if it's three people and one report, you're much closer to the switch than you think.

### Close

**MARK:** The article is on the SCAITECHS website, with the four options, the stages of the archive and the checklist before you switch off.

In our cold little room, somebody finally phoned Peter. He was very kind about it. He said, "Oh, that. I only wrote it because of the year-end report."

The year-end report runs from the archive now. The totals match, and somebody signed for it. The light isn't blinking any more. They kept the yellow note, though. It's in a frame.

**NARRATION:** Thanks for watching. Peter and the numbers were invented. Ask your own records manager and legal adviser how long you must keep your data, before you delete anything or switch anything off.
