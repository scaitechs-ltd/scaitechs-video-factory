# Restructuring Maximo Workflows by Contract Scope During Upgrades: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1600. Estimated runtime at 150 wpm: 10:40 plus a 20 s end card.

## Part 1 (125 words, about 0.8 min)

### Hook

**NARRATION:** The email from the director is one line long. "From the first of the month, everything above five thousand pounds needs a second approval."

One small rule. Somebody opens Maximo to change it.

There are fourteen approval workflows. They all look the same. By lunchtime, thirteen of them have the new rule.

Nobody knows about the fourteenth. Well, not yet.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The director, the limit and the fourteen workflows are invented.

Today, we'll turn a pile like that into one common process, with the contract rules held as data. And we'll do it at the cheapest moment there is. During an upgrade that you have to do anyway.

## Part 2 (212 words, about 1.4 min)

### How one becomes fourteen

**ADA:** A workflow moves a record from one step to the next. A decision, an approval, an action.

Now think of a service organisation with many contracts on one system. Each new contract has its own approval limits, its own response rules, and its own customer who wants to sign.

The contract starts on Monday. So what do you do? You copy the last workflow, and you change one box. It's quick, and it works. I'm not laughing at anybody. On that day, it was the sensible thing to do.

But do it for a few years, and nobody remembers which one was the original.

There are four signs. You have processes that differ by one single box. You have contract codes written inside the conditions. You have tasks that go to a person who left. And when one policy changes, you have to change it in several places. That was our director's email.

**CHALLENGER:** It's ugly, but it runs. Why touch it now?

**ADA:** Because an upgrade from Maximo 7.1 to 7.5 or 7.6 needs a full regression test anyway. Every process gets tested again. The testing is the expensive part, and it's already in the plan. So if you're ever going to tidy up, this is the week when it costs the least.

## Part 3 (226 words, about 1.5 min)

### Ask the database, not the binder

**ADA:** First, find out what's really running. Not what the documentation says. What's running.

The article has two short queries. The first one lists the active processes, with the revision, and the kind of record that each one works on. The second one counts how many records are inside each process right now. Check the column names in your own version first. And you'll need that number later, so write it down.

Then look at who gets the work. If a role always leads to one named person, that's a warning. If a group has no active members at all, that's a bigger one. Somewhere, approvals are arriving on a desk where nobody sits.

### Three questions for every process

**ADA:** Now take each process, and ask three things.

Which contracts does it serve? Where are the differences? In a condition, in an assignment, in an action, or in a message? And then the question that needs a human being. Is this difference a real business rule, or is it an accident of copying?

You'll be surprised how often it's an accident. Somebody needed a quick answer one afternoon, and it became the policy.

Put it all in a simple table. Processes on one side, contracts on the other. You don't need anything smarter than that. When people see the same thing eleven times in one row, you won't have to explain the problem.

## Part 4 (248 words, about 1.7 min)

### One road, a few side streets

**ADA:** Now let's look at what a job really does. It's logged. It's approved. It's assigned, completed, checked and closed. In most service contracts, that's the same life, whoever the customer is.

What changes is smaller. How much needs an approval, and from whom. How fast you must respond. Whether the customer signs. Who gets a message.

So build one main road. One process for each kind of record and each purpose. And take the differences out of the drawing, and put them into data.

The contract code comes out of the condition, and becomes a field on the record. The named approver becomes a role, and the role finds its people in a group. And the five thousand pounds goes into a table that the business can maintain.

Now read the director's email again. It's one change, in one table. And nobody had to open a workflow.

**CHALLENGER:** But one of our customers really is different. They approve everything twice.

**ADA:** Then that's a side street. In Maximo, it's a subprocess. The main road calls it, only for that contract, and then the job comes back to the main road. Use it when the route is really different. If only a number is different, it belongs in the table.

And give things a name that explains itself. The kind of record, the purpose, and for a side street, the contract. In the description, say who uses it, and where its rules are kept. Your successor will think kindly of you.

## Part 5 (214 words, about 1.4 min)

### The code behind the boxes

**ADA:** Behind some of those boxes, there's custom code. Often it's an old Java class, and the person who wrote it is now very good at golf.

From Maximo 7.5, an automation script can run as a workflow action. A script is stored as data, so you can migrate it together with the process.

So take each class that a workflow calls, and make one decision. Replace it with a script, if the logic can move. Keep it, if it really has to stay in Java, and write down why. Or retire it, because nobody needs it. And if you retire it, remove the call as well.

One class, one decision, one line in your customisation register.

### Waiting is not a workflow

**ADA:** Then look for the loops. Teams often build a reminder as a little circle in the workflow. Wait, check, wait again.

Maximo already has a tool for that. It's called an escalation. It's a check that runs on a schedule, and does something when a condition is true. Together with a message template, it's usually much clearer, and the workflow doesn't have to sit there with a stopwatch.

And send the messages to roles, not to fixed email addresses. People change jobs. If the address lives in the data, one template serves every contract on the same route.

## Part 6 (389 words, about 2.6 min)

### The passengers who are already on the bus

**ADA:** Now comes the part that people forget. On the night of the change, some records are already inside a workflow. Half approved. Waiting for somebody.

In Maximo, only one revision of a process is active at a time. A record that has already started stays on the revision where it started. New records use the new one. That's thoughtful of Maximo, and it protects the work that's running.

**CHALLENGER:** Then we don't need a plan.

**ADA:** You do. That works when you improve a process. But you're doing more than that. You're giving it a new name, or splitting one into several. So the people on the old bus need to know where it stops.

Count them first, with that second query. And agree a target. For example, no open approvals older than a certain age. It's a very good reason to ring a few managers.

Then decide, for each process. Do the old records finish the journey on the old design? Or do you stop them, and start them again on the new one?

At go-live, close the old processes to new records. The ones inside can still finish. When the last one gets off, you retire the bus.

And move the new processes from one environment to the next with Migration Manager. That way, production receives exactly what you tested, and not something that somebody typed again at midnight.

### Test the contract

**ADA:** The usual habit is to test each process. Don't stop there. Test each contract.

**CHALLENGER:** Every contract? That's a lot of tests.

**ADA:** It's the same regression pack, sorted in a better order. And you can use it again after every change.

Take one contract, with its own roles and its own limits. Run the common road, and every side street that it uses. Then run the same story on the old system, and compare. Who got the task? Which messages went out? What was the last status?

If they're the same, it passes. If they're different, there are only two possibilities. It's an improvement that somebody agreed. Or it's a defect. "Well, it's new" isn't on the list.

Then rehearse the big night, on a copy of production. Switch the new ones on, close the old ones, and see whether the records in the middle end up where your plan says they will. Only then do you touch the live system.

## Part 7 (186 words, about 1.2 min)

### The next contract

**ADA:** So what have you gained? The next contract arrives. It needs a new contract value. It needs its roles. It needs its limits and its targets. And it needs a new side street only if its route is really different.

That's configuration. You test it, and you go home.

### Start with one count

**ADA:** This week, do one thing. Run the first query, and count your active processes. Then ask how many different ways of working you really have.

Your business may have fourteen workflows and two ways of approving something. If so, you know what to do with the next upgrade.

### Close

**ADA:** The article is on the SCAITECHS website, with both queries, the before and after, and the cutover plan.

And the fourteenth workflow? It belonged to one small contract that everybody had forgotten. A large order went through it with a single approval. The director noticed. She sent another email. It was even shorter than the first one.

**NARRATION:** Thanks for watching. The director, the limit and the workflows were invented. Check the documentation for your own version of Maximo, and rehearse on a copy before you change a live process.
