# IBM Maximo 7.6 to Maximo Application Suite 9.2: Where to Start: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1579. Estimated runtime at 150 wpm: 10:32 plus a 20 s end card.

## Part 1 (130 words, about 0.9 min)

### Hook

**NARRATION:** Two weeks before go-live. The steering board is meeting. The slides are green, the biscuits are good, and everybody's nearly finished.

Then the finance director puts down her cup. "One question. How much did we leave behind?"

Nobody answers. Somebody looks at the ceiling. Somebody opens a laptop, slowly, and hopes that it'll take a long time to start.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The board, the director and the biscuits are invented.

If you're moving from Maximo 7.6 to Maximo Application Suite 9.2, somebody will ask you that question. In this film, I'll give you the dates, the five decisions, and one simple rule. So that when she puts down her cup, you'll have the answer.

## Part 2 (142 words, about 0.9 min)

### Three questions, always the same

**MARK:** The questions at the end of a migration are not a surprise. They're always the same.

How much data moved, how much did we leave behind on purpose, and why?

How many errors did we find before the load, and how many during it? And how did we solve each one?

And does the new system agree with the old one? Record by record, and value by value?

Most teams collect the answers in the last two weeks. They're tired, they're in a hurry, and half of the evidence is in somebody's email.

**CHALLENGER:** We haven't chosen a server yet. Isn't it early to talk about proof?

**MARK:** It's the best moment. If you know on the first day what you'll be asked on the last day, then every rehearsal gives you a piece of the answer. If you don't, you'll be doing archaeology.

## Part 3 (247 words, about 1.6 min)

### Two dates on the wall

**MARK:** So let's talk about time. Base support for Maximo 7.6.1 ended on the thirtieth of September 2025. After that, IBM offered one year of Extended Support. That year is over, too. So that's no longer an option.

**CHALLENGER:** So what's left?

**MARK:** Two dates.

The first is the thirtieth of April 2027. If you've traded up to a suite licence, you may still run Maximo 7.6.1 beside the new suite. That's called dual support. And it ends on that day. If you traded up, that's your real deadline.

The second is the thirtieth of September 2030. That's the end of Sustained Support. You pay a premium for it. It buys you time.

And that's all that it buys. So put it in the budget with its real name. It's the cost of delay.

### Check the step before you jump

**MARK:** On the other side, version 9.2 has been available since the twenty-fifth of June 2026. Plan on the current release, and check IBM's documentation.

And look down at your own feet, too. Where do you start from? IBM publishes a matrix that says which levels can be upgraded. You need a supported level of Maximo 7.6.1.

There's an older level, 7.6.0.10, which is also documented for versions 8 and 9.0. If you're on that one, don't assume anything about 9.2. Ask IBM.

Dates and terms like these change quickly. So confirm every one of them in IBM's current documentation, and in your own contract, before you act. Not in a film. Not even in this one.

## Part 4 (218 words, about 1.5 min)

### The same furniture, a new house

**MARK:** What are you moving to? People say, "It's just a new version." It isn't.

Imagine that you move house, and you take all your furniture. The table is the same table. The chairs are the same chairs. But the house has different doors, different keys, a different electricity contract, and none of your plugs fit.

The furniture is the data model. The tables of Maximo Manage are still recognisably the ones that you know.

The house is everything else. WebSphere becomes Red Hat OpenShift. User licences become AppPoints, which is a different way of counting what you use. Signing in moves out of Maximo and into the suite. And the older BIRT reports move to a newer engine.

And the plugs are your custom code. Version 9.1 moved to Java 17, and 9.2 runs on Java 25. Your old classes were written for Java 8. So you review them, rebuild them, and test them again. All of them.

Your integrations, your reports and your file paths also have to point to new places.

### The easy part

**CHALLENGER:** So moving the data is the hard part?

**MARK:** Often, it's the easiest. That surprises people.

The hard part is to prove it. To prove that nothing was lost, nothing was changed, and nothing was broken on the way. And that takes us to the decisions.

## Part 5 (287 words, about 1.9 min)

### Five decisions, in this order

**MARK:** There are five decisions that shape everything. Take them in this order.

The first is the path. Do you upgrade the whole database, with all its history? Or do you start with a clean one, and bring only the data that you choose?

The second is where it will live. In your own data centre. On a managed service in a public cloud. Or do you let IBM or a partner run it for you?

The third is the database. Maximo Manage supports DB2, ORACLE and SQL SERVER. You can stay with the one that you have, or change.

If you change, treat it as a separate migration. Not as a small extra, while we're at it. It doubles the work of comparing the old system with the new one. "While we're at it" may be the most expensive phrase in IT.

The fourth is your custom code. You can move it. You can turn it into automation scripts. You can replace it with configuration. Or you can let it go.

And the fifth is history. Do you keep everything in the new system? Do you archive some of it before you move? Or do you archive the old system afterwards?

### Write down the why

**MARK:** Write each decision in a log. And write the reason next to it.

You'll remember what you decided. In six months, you won't remember why. And there'll be a new person at the table who thinks that it was a strange idea.

**CHALLENGER:** Can't we decide about the history later? It's only old data.

**MARK:** You can. But it changes how much you move, how long the move takes, and what you have to prove. And it's the subject of her question. How much did we leave behind?

## Part 6 (274 words, about 1.8 min)

### Four buckets

**MARK:** So here's the rule. It's very simple, and it's surprisingly strict. Every record in the old system goes into one bucket. Exactly one.

The first bucket is for what you migrated. It's in the new system.

The second is for what you excluded. You left it out on purpose, and there's a rule that says so.

The third is for what was rejected. It should have come, but it failed. And you know why, because the reason is written down.

And the fourth is for what you archived instead of moving it. It's kept safely, outside the new system.

One detail, because the word "archive" can confuse people. The bucket says what happened to a record in the move. It doesn't count the copies. If you switch the old system off later, the archive has to hold every record from the freeze, even the ones that you migrated. And each one carries its bucket as a label.

Now, take any record. A work order from years ago. Which bucket is it in? If somebody can tell you, good. If nobody can, then the migration isn't finished. It doesn't matter how green the slide is.

### Arithmetic is a wonderful thing

**MARK:** Let's try it with invented numbers. The old system has one hundred thousand work orders. We migrated seventy thousand. We excluded five thousand, by a rule that the business agreed. Two hundred were rejected, each with a reason. And twenty-four thousand, eight hundred were archived instead of moved.

Add them up. One hundred thousand.

So the question at the end isn't a discussion any more. It's an addition. And nobody ever had to look at the ceiling during an addition.

## Part 7 (281 words, about 1.9 min)

### Where do you begin?

**MARK:** The guide behind this film has six detailed parts. You don't have to read them all tonight.

If you pay for it, begin with the costs, and with how you retire the old system. If you manage it, begin with the scope, and with the checks. If you design it, begin with the architecture and the cutover. If you test it, begin with the checks. And if you write the code, begin with the execution, and then the pitfalls.

And everybody should read the pitfalls at some point. Other people's mistakes are the cheapest training that you can get.

### One page this week

**MARK:** This week, take one sheet of paper. At the top, write the date that applies to you. If you traded up to a suite licence, that's probably the thirtieth of April 2027. Check your contract, and don't guess.

Under it, write the five decisions. Path, hosting, database, custom code, history. Next to each one, write a name, and either "decided" or "open".

If all five are open, that's fine. Now you know what your next meeting is about.

### Close

**MARK:** The article is on the SCAITECHS website, with the dates, the decisions, and the links to all six parts.

Let's go back to the board. The finance director puts down her cup. "How much did we leave behind?"

"Twenty-four thousand, eight hundred archived instead of moved. Five thousand excluded, and here's the rule that you approved. Two hundred rejected, and here are the reasons."

She nods. She takes another biscuit. And that's the end of the meeting.

**NARRATION:** Thanks for watching. The board and its numbers were invented. Confirm versions, support dates and licence terms with IBM, and in your own contract, before you decide.
