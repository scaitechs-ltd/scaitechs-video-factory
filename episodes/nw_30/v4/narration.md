# Streaming Maximo Application Suite 9.2 Events With Kafka: Topics, Keys and Safe Consumers: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1518. Estimated runtime at 150 wpm: 10:07 plus a 20 s end card.

## Part 1 (106 words, about 0.7 min)

### Hook

**NARRATION:** Let me save some of you ten minutes. If only one system needs your Maximo events, you don't need Kafka.

A normal queue is simpler, and your team already knows it.

**MARK:** Still here? Then you have several systems waiting. One day, one of them may miss most of your open jobs, with no error anywhere. I'll show you why.

I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn how to design an event, how to keep events in order, how to size the thing, and how to write a reader that survives seeing everything twice.

## Part 2 (319 words, about 2.1 min)

### A stream isn't a queue

**MARK:** A queue delivers a message to one receiver. Once it's handled, it's gone.

A stream keeps events in order for a set time, and many systems read them, each at its own speed. Think of a newspaper archive, compared with a letter.

Apache Kafka is the best-known tool for this. It stores events in topics, and it splits each topic into partitions. Think of lanes on a motorway.

In Maximo Application Suite, Kafka can do two different jobs, and mixing them up causes grief.

The first is internal. Maximo Manage can use Kafka to hold the queues of its own integration framework. The Maximo team owns that.

The second is a company event stream. A job is completed, and reporting, a contractor portal and finance all hear about it. That one is today's subject.

**CHALLENGER:** If Manage already writes to Kafka, can't the others just read those topics?

**MARK:** Please don't. IBM describes them as point-to-point queues, with compressed content. They're Manage's private post. Give the company stream its own topics.

### Where an event is born

**MARK:** You have three ways to produce an event.

Manage can publish straight to Kafka. It's the shortest route. But IBM's page lists four settings for it: topic, servers, user name and password. It shows no setting for the message key. Remember that, because the key is about to matter a great deal.

Or Manage can send the event to a small service of your own, a bridge. The bridge adds the key and the format, then writes to Kafka. It's one more part to run, and you're in control.

Or a tool can read the database log. It sees every change, deletions included. But it sends you table rows, not business events, and a Maximo upgrade can change the tables.

As a rule of thumb, start with a filtered channel from Manage, and a small bridge. If order doesn't matter, or one partition is enough, the direct route can do.

## Part 3 (154 words, about 1.0 min)

### Write it like a contract

**MARK:** An event says what happened, to what, and when. Agree the format before anyone writes code. There's an open specification called Cloud Events that gives you common names for the fields.

Four fields will save you later.

An ID, so that a reader can spot a second copy.

A subject, which is the site and the work order number together.

A row stamp, the value Maximo changes on every write, so that a reader can tell which of two events is newer. Check that your integration really sends it. If it doesn't, use the change date with a revision number.

And a version for the format, so that a reader knows what to expect.

Keep the event small. Send the new status, not the whole work order. A reader who needs more can ask the REST API. It also keeps names and phone numbers out of a store that half the company can read.

## Part 4 (167 words, about 1.1 min)

### The key decides the order

**MARK:** Now, that key.

Kafka keeps order inside one partition only. Not across the whole topic. Events with the same key go to the same partition.

So use the site and the work order number as the key. All the events of one job travel in one lane, in order, and different jobs still move in parallel.

There are two easy ways to spoil it.

Use only the work order number, and you mix jobs from different sites, because numbers can repeat.

Use only the site, and one large site fills a single lane. You've built a motorway, and everybody is behind the same lorry.

Choose the number of partitions with some room, too. If you add more later, keys can move to other partitions, and the order can break while that happens.

And be fair to Kafka. It keeps the order in which events were published. If they were sent in the wrong order, the key can't help. That's why the event also carries the row stamp.

## Part 5 (121 words, about 0.8 min)

### How big is it, really?

**MARK:** People expect big numbers here. Let's do the sum, with an invented organisation.

Three thousand one hundred status events a day, two kilobytes each. We keep them for seven days, in three copies. That's about a hundred and thirty megabytes. A few holiday videos.

The peak comes after the morning meeting. Six hundred events in ten minutes. One each second.

Now a reader stops for eight hours, and one thousand four hundred events are waiting. It can process ten more each second than arrive. It's up to date again after a hundred and forty seconds.

Three partitions are plenty.

So the reason to run Kafka for Maximo is rarely volume. It's having several independent readers, and being able to read again.

## Part 6 (282 words, about 1.9 min)

### Reading everything twice

**MARK:** And read again it will. Kafka normally delivers each event at least once. After a crash, some come back.

So a good reader gives the same result when it sees an event twice. For each event, it does five things.

Check that the fields are there. If not, set the event aside.

Seen this ID before? Skip it.

Older than what we already hold? Skip it.

Save the change, the ID and the position together, in one transaction. All of it, or none of it.

And only then tell Kafka that you're done.

The article comes with a small simulator, in plain Python with no cluster, and invented events. Seven arrive. One is a copy. One is a status that turns up after a newer one. One has missing fields. Four are applied.

Then the program reads the whole topic again. Nothing is applied. The result is the same. When your own reader can do that, you can sleep.

### The reader with no past

**MARK:** Here's the mistake I'd bet on. In another invented case, a contractor portal joins the stream in March. It shows four hundred open jobs. Maximo has two thousand nine hundred.

**CHALLENGER:** So Kafka lost two and a half thousand jobs?

**MARK:** Kafka lost nothing. The topic holds seven days, and those jobs hadn't changed in that week. No change, no event.

So every new reader first loads a full list through the REST API. Then it follows the stream, from a point before that list was made. The row stamp sorts out the overlap.

And once a day, compare the number of open jobs, by site, in Maximo and in each reader. A stream that lost one event looks perfectly healthy on every technical screen.

## Part 7 (188 words, about 1.3 min)

### Ask IBM first

**MARK:** Before you commit, there are questions only IBM can settle.

The first is the version. In December 2026, the public pages don't give one clear answer.

IBM's Manage documentation speaks of providers compatible with the Kafka two point eight client libraries. The Kafka project says those clients are only partially compatible with version four. And IBM's own public automation installs a version three by default.

Our reading is that version three is the careful choice, and version four needs a clear yes from IBM. The compatibility report for your exact release decides.

Then test a bad day. What happens to a save in Manage when Kafka can't be reached, and where does the event wait? Find out in a test system, not from a technician.

And ask about disaster recovery. Microsoft's reference architecture, updated in August 2026, says that data in the default Kafka inside the cluster is likely lost in a disaster. Decide whether you can live with that.

If you're on Azure, Microsoft also says that Event Hubs isn't supported as the suite's own Kafka. You can still use it behind a bridge that you own.

## Part 8 (181 words, about 1.2 min)

### Tomorrow morning

**MARK:** Tomorrow morning, take a sheet of paper. Write down every system that would read your Maximo events. If the list has one name on it, close the laptop and use a queue.

If it has three, write one event by hand. One status change, with its ID, its subject, its row stamp and its version. Show it to the owners of those three systems, and ask what's missing.

Then run the simulator, and break it on purpose.

And ask IBM the two open questions. How does suite nine point two fill the message key, and which Kafka version does your release support?

### Close

**MARK:** Give the stream its own topics. Make the record the key. And build every reader as if it will see everything twice, because one day it will.

The simulator, the event format and the commands are with the article on the Sky Tecks website. We haven't run those commands on a cluster, so start with a test one.

**NARRATION:** Thanks for watching. The examples were invented, and the version facts will age, so check the date before you quote me.
