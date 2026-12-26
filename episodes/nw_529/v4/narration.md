# Moving MRI Evolution Workflow Steps Outside: Web Services, Queues and AI: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Asks the questions: Mei. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; MRI = "M R I"; AI = "A I"; API = "A P I"; G-Cloud = "gee cloud"; queue = "cue". Read at about 150 words a minute.

Spoken words: 1512. Estimated runtime at 150 wpm: 10:05 plus a 20 s end card.

## Part 1 (106 words, about 0.7 min)

### Hook

**NARRATION:** A message leaves your system, and the answer comes back an hour later. In that hour, somebody has changed the job. Should the old answer still be written?

If nobody has decided that, the system will decide it for you.

**ADA:** I'm Ada, an AI-generated presenter.

We're going to move one workflow step out of MRI Evolution, without losing messages, and without doing the same work twice.

This is general information, and we're independent of MRI Software. Every example and every figure here is invented.

You'll hear what to ask your supplier, how a queue protects the helpdesk, and how to test when there's no test interface.

## Part 2 (234 words, about 1.6 min)

### Move the work, keep the record

**ADA:** The idea fits in one sentence. Move the work, and keep the record.

A small message goes out. An outside service prepares a result. A suggestion comes back. The record, the status and the decision stay in MRI Evolution.

### Ask before you draw

**ADA:** Before you draw anything, find out who runs the servers. If the supplier hosts the system, the supplier decides what may connect. If the servers are yours, your network team decides, but still within the contract. A design that works in one place may be impossible in the other.

**CHALLENGER:** The product has web services. Can't we just start and see what works?

**ADA:** I wouldn't. The public G-Cloud listing does describe an API and four types of web services. But it also says there's no test environment for that API. We read it in December twenty twenty-six, so check the official page for today's answer.

And one point isn't confirmed at all. We don't know if a workflow step can call an outside service, or how long it may wait. So ask that first.

Then ask which operations can read and update a task. Ask how a service signs in. Ask which data may leave, and who must approve it. And ask who helps you when the outside step fails. Is it their support, or yours?

Get the answers in writing. It's one message today, and it can save you a design that nobody may use.

## Part 3 (200 words, about 1.3 min)

### Three ways to connect

**ADA:** There are three common ways to connect.

In the first, a person carries the result. An email or an export goes out, and somebody types the answer in. It's slow, and people make typing errors. But it needs no write access at all.

In the second, a service reads and writes through a supported web service. It's fast, and it suits a steady volume. You depend on the operations that the supplier documents.

In the third, messages wait in a queue, in a separate database that you own. When one side stops, nothing is lost. But you have one more database to run.

You can combine them. A queue often sits in front of a web service.

Start with the person, if you can. That sounds old-fashioned, I know. But it proves the value before anybody opens a connection. If the suggestion is useless on paper, a web service won't improve it.

### The line you don't cross

**ADA:** There's one line that you don't cross. Never write to the product's own tables. Not from the queue, and not "only for the pilot".

The product's checks wouldn't run, and your support could be at risk. If no supported route can write the result, a person enters it.

## Part 4 (292 words, about 1.9 min)

### Why a queue

**ADA:** So why do we want a queue? Because the outside service will be slow one day, and the helpdesk shouldn't feel it.

The queue holds messages while the service is busy. It also puts failed messages in a separate place, so one bad message doesn't block the good ones. Some systems call that place a dead-letter queue.

Keep each message small. It has its own number, and that number never changes, even when the message is sent again. It says which job it's about, and which version of the job the service saw.

Leave out names, phone numbers and free text. The service can fetch what it needs, with its own rights.

### Four kinds of trouble

**ADA:** Now, plan for trouble. The service is down? Try again a few times, and then raise an alert. The answer is nonsense? Check its format and its limits with fixed code.

Those two are the obvious ones. The next two are easy to forget, and cheap to prevent.

The same message arrives twice. Without protection, you get two notes on one job. So remember every message number, and ignore the second copy.

And the answer arrives late. That's the question from the beginning. Compare the version that the service saw with the version of the job now. If they differ, don't write. Give it to a person.

The article has a short script that shows both cases. We ran it on a small invented database, not on MRI Evolution. The first answer was written. The second copy was ignored. And the late answer went to a person.

**CHALLENGER:** And if the connection drops in the middle of writing?

**ADA:** Then nobody knows whether it arrived. So look first, and send again later. If you send first, you may do the work twice.

## Part 5 (229 words, about 1.5 min)

### A narrow job for AI

**ADA:** Where does AI fit? Where people read free text today. A quote, a completion note, an email.

Give it a narrow job. It may read a quote and list the figures. It may suggest a category from your own list. It may point to the words that it used. And it must be able to say, "I'm not sure."

It may not approve or reject. It may not change a status or a priority. It may not write to a supplier. And it never decides about safety.

**CHALLENGER:** Can't we simply write that in the prompt?

**ADA:** Write it there too, but don't rely on it. Use access rights. If the service account can't change a status, a strange answer can't change it either. And if the product can't limit the account that far, don't give the service write access. A person enters the result.

Remember that a supplier's document is untrusted input. It may contain text that tries to give orders to the AI.

And let ordinary code do everything that has one right answer. Adding the lines, comparing a rate, checking a date. Use AI only for the reading.

Before the first real document goes out, ask the AI provider three things, in writing. Where is the text processed? How long is it kept? Is it used to train a model? Show the answers to your data protection lead.

## Part 6 (287 words, about 1.9 min)

### Test without a test interface

**ADA:** If your contract includes a test system, use it. If it doesn't, you can still remove most of the risk.

Build a stand-in first. That's a small program that answers like the real web service. Then use old documents, with the personal details removed. After that, break things on purpose. Send a message twice. Hold one back. Damage one. This stage finds the design errors.

Next, read beside the live process, and write nothing. And finally, begin with one site, where a person enters each result.

But a stand-in has a weakness. It only knows what you told it.

In an invented case, a team tested for two weeks without one error. In the first live hour, fourteen answers were refused. The stand-in accepted notes of any length. The real field had a limit, and nobody had asked about it.

So don't use the live system as your test system. A test job can send a real message to an engineer, or raise an order. If live is the only place, agree each test in writing with the supplier and the service manager, with a way to undo it.

### Count every message

**ADA:** When you switch over, go slowly, and never let the old step and the new step write at the same time.

At the end of each day, every message needs an ending. On our invented day, a hundred and twenty messages went out. A person confirmed a hundred and eleven, and corrected five. Three went to a person because the job had changed.

That makes a hundred and nineteen. One is still waiting, and that's the one to look at.

If your sum doesn't match, something was lost, or counted twice. Find it before the next day starts.

## Part 7 (164 words, about 1.1 min)

### Tomorrow morning

**ADA:** Tomorrow morning, don't open a design tool. Write one message to your supplier. Ask whether a workflow step can call an outside service, how long it may wait, and where you can test.

While you wait for the answer, take ten old documents and remove the names. Let a person try the new step on paper. You'll soon see if the suggestion is worth having.

And plan the off switch for the first day. Use it once in a test, so that people know they can work without the service.

The article on the SCAITECHS website has the example message, the script, and a checklist. We didn't confirm the limits and costs of the tools that it names, so check the official pages before you choose.

### Close

**ADA:** Let the work travel. Keep the record, and the decision, at home.

**NARRATION:** Thanks for watching. The messages, cases and figures were invented. This is general information, so agree every connection and every live test with your supplier first.
