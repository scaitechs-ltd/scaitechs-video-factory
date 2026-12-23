# MIF, REST API or MxLoader: Choosing the Right Maximo Data Exchange Route: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1570. Estimated runtime at 150 wpm: 10:28 plus a 20 s end card.

## Part 1 (128 words, about 0.9 min)

### Hook

**NARRATION:** Every evening, just before she goes home, Joan opens a spreadsheet and presses a button.

She's done it for two years. It takes four minutes. The meter readings go into Maximo, and everybody is happy.

On Friday, Joan goes on holiday. Two weeks, in the mountains, without a phone.

By Wednesday, people are asking what's wrong with Maximo.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. Joan is invented. I do hope that she's enjoying the mountains.

There's nothing wrong with Maximo, and nothing wrong with the spreadsheet. It was simply doing somebody else's job. There are three good ways to move data in and out of Maximo. Today, you'll learn to choose between them with four questions.

## Part 2 (203 words, about 1.4 min)

### Three routes, one door

**MARK:** The first route is the integration framework. People call it MIF. It exchanges messages between systems, with nobody watching.

The second is the REST API. Another system asks, Maximo answers, and the caller knows at once whether it worked.

And the third is MxLoader. It's a free Excel workbook, by Bruno Portaluri, and it reads and writes Maximo data. It's a tool for people, and not for systems.

**CHALLENGER:** Which one is the safest for our data?

**MARK:** That's a good question, with a surprising answer. All three go through the business objects of Maximo. So the validation, the security and the business rules apply on every route. It's the same door.

So you're not choosing whether the data is correct. You're choosing how the exchange runs. And who gets up when it doesn't.

### Two classic mistakes

**MARK:** Trouble starts when one route does another one's work. Joan's evening button is one example. A person, pretending to be an interface.

The other is a program that reads a whole table every hour, through REST, to see whether anything changed. Usually nothing did. It's like phoning your mother every hour to ask whether she's phoned you.

Nobody had set up a publish channel, which would simply have sent the news.

## Part 3 (236 words, about 1.6 min)

### The one that works at night

**MARK:** Let's take them one by one. The framework was designed to run without a person. Everything good about it comes from that, and everything annoying too.

Data comes in through an enterprise service. It can wait in a queue, and there are two kinds. One keeps the messages strictly in order. The other is faster.

If a message fails, it isn't thrown away. It waits in Message Reprocessing, until somebody corrects it and sends it again.

Data goes out through a publish channel. Something happens in Maximo, and the channel sends a message to each system that needs it. If the other side is down, the message waits, and the framework tries again.

So a slow partner doesn't slow Maximo down. And if the partner disappears for a night, nothing is lost.

### And the price

**MARK:** What does it cost you? There are more parts to set up and look after. Queues, scheduled tasks, endpoints. To test it, you need the whole chain. And when a message goes through a queue, the sender doesn't get a business answer straight away.

And the errors appear on a screen. Somebody has to look at that screen. The framework is patient, but it's also very quiet.

There's a database route as well, called interface tables, for partners that can't handle messages. IBM notes that they always work through the queues. Use them, or flat files, only when the partner has no other way.

## Part 4 (260 words, about 1.7 min)

### The one that answers

**MARK:** Now REST. Somebody is waiting. A portal, a mobile tool, a script. It needs to know, now, whether the record was created.

With REST, the result comes back in the same call. Or the error does. A caller can ask for exactly the fields and the records it wants, page by page. IBM also describes bulk requests, which carry several records in one call.

It's well-known technology, and developers like it.

**CHALLENGER:** So why don't we use it for everything?

**MARK:** Because the comfort has a condition. The caller owns the problems. If the call fails, the caller must try again. If the order matters, the caller must keep the order. And if a request was never sent, there's no screen in Maximo that will show it to you. Maximo can't miss something that it never heard about.

And large extracts put a load on the application servers. So don't pull the whole estate through it every hour.

What if Maximo has to tell another system something? Then a publish channel still does the sending. HTTP is only the road that it uses.

### Whose key is it?

**MARK:** A word about keys. An API key belongs to a Maximo user, and it can do what that user can do.

So create one user for each system that calls you, and give it only the security groups that it needs. If one caller misbehaves, you take away one key, and everybody else carries on.

And send the key in the header of the request. It's possible to put it in the web address, but IBM recommends the header.

## Part 5 (285 words, about 1.9 min)

### The one with a person

**MARK:** And so we come to Joan's spreadsheet. I don't want you to think badly of MxLoader. In the right hands, it's wonderful.

You export some records. You correct them in Excel. You load them back. A few minutes, and there's a result beside every row.

It's a good fit for reference lists and configuration. It's good for a one-off correction, of a moderate size. And it's a lovely way to explore an object structure, before you build a real interface on it.

But look at what it depends on. One person's desktop. One login. One Excel session. There's no schedule and no alert. If it stops halfway, there's no queue to recover from. And copies of the workbook drift apart, from one user to the next. So keep it under version control.

**CHALLENGER:** It's free, though. So we can use it anywhere?

**MARK:** Read the conditions first. The official page says that it can be freely downloaded and used. But the author permits copying, distribution and transmission only for non-commercial purposes. So check the licence before you do paid work with it. It's provided as it is. And the questions go to a community forum, not to IBM.

### Who holds the phone?

**MARK:** Before you compare speed, compare support.

The framework needs people with integration skills. But it gives a support team something to own, with central queues and tracking. REST needs developers on the calling side, and you'll look for the evidence there, and in the server logs. MxLoader needs somebody who understands the work, and some discipline about who runs what.

The article has a table with seven criteria. Give each one a weight for your own interface, before you add anything up. It describes typical use, not hard limits.

## Part 6 (215 words, about 1.4 min)

### What changes in the new house

**MARK:** If you're moving from Maximo 7.6 to Maximo Application Suite 9, does the choice change?

Rarely. The right route for each job usually stays the same. But the way you configure it, secure it and test it almost always changes.

The old message bus from WebSphere goes away. Manage uses its own JMS server, or Kafka. And Kafka has a habit that surprises people. When a message has been processed, it isn't deleted. It stays, until its retention time runs out.

IBM's migration guide lists the old way of signing in, called maxauth, with a user name and a password, as not supported on Manage. API keys are the normal way for systems.

Files can't sit on a server's own disk any more. They need storage that the new platform can reach. And calls now leave from the cluster. So your partners have to update their allow lists and their certificates. Tell them early. They have queues too, and theirs are made of people.

MxLoader reaches the suite through the REST API, so it needs a way of signing in that your setup allows. Test that before you rely on it.

**CHALLENGER:** Is that list final?

**MARK:** No. IBM updates it over time. So check it with IBM, against the exact Manage release that you're moving to.

## Part 7 (243 words, about 1.6 min)

### Four questions, in this order

**MARK:** So here are the four questions. Ask them in this order, and stop at the first yes.

Does a person do this, now and then, with a moderate amount of data? Then use MxLoader, or the import that's already in the application.

Does the caller need a confirmed answer, before it can continue? REST.

Must Maximo tell somebody when something happens? A publish channel.

And is it bulk data, or data on a schedule, coming in? An enterprise service, with the right queue.

If you still can't decide, don't have another meeting. Run a short technical test of each candidate.

### Close

**MARK:** This week, do one small thing. Ask your team, "Which of our data loads would stop if one person went on holiday?" Then write down the name of the load. Not the name of the person. They've been doing you a favour.

The article is on the SCAITECHS website, with the comparison, the changes for the new suite and the sources.

And Joan? She came back on Monday, very relaxed. The meter readings now arrive through an enterprise service, at night, with an alert that goes to the support team. She still opens the spreadsheet sometimes, when a list needs correcting. That's what it's for.

She goes home four minutes earlier.

**NARRATION:** Thanks for watching. Joan and her readings were invented. MxLoader and IBM have their own terms, so check them, and test each route on your own system before you rely on it.
