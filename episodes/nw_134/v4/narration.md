# Building and Organising Evolution Workflows That Stay Fast and Maintainable: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1623. Estimated runtime at 150 wpm: 10:49 plus a 20 s end card.

## Part 1 (132 words, about 0.9 min)

### Hook

**NARRATION:** A supervisor opens a request. The status says one thing. She goes to get a coffee. She comes back, and the status says something else.

She hasn't touched it. Nobody in her team has touched it.

So she does what sensible people do when a screen changes its mind. She stops trusting the screen, and she writes the status on a yellow note.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The supervisor and her coffee are invented. And we're talking about MRI Evolution today, so let me say this clearly. MRI Software isn't affiliated with SCAITECHS.

By the end, you'll know who was changing that status. And you'll know how to keep your own workflows few, fast, and easy to change.

## Part 2 (141 words, about 0.9 min)

### What we know, and what we don't

**ADA:** Many Evolution systems keep their business rules in workflows. Who's told about a new task? What happens when a target is getting close?

It starts well. Then a new contract arrives, and somebody copies a rule. Then another. After some years, the schedules overlap, and nobody's sure which workflow changed a record.

MRI sells the workflow engine as Workflow Pro. The product datasheet says that it automates business processes, and that it can send emails, with rules that decide who gets them. The current G-Cloud service definition still lists it.

But the open user guide has no topic on workflows. It doesn't describe the designer, or its triggers, or its actions.

So I'll tell you which things are public facts, and which are general good practice. And some questions, only MRI can answer for your release. I'll tell you which ones.

## Part 3 (303 words, about 2.0 min)

### The best workflow is the one you don't build

**ADA:** Before you build anything, look at what's already in the box.

A built-in feature is built by MRI, tested by MRI, and carried forward with each upgrade. A workflow that copies it is yours. You test it. You repair it. And after an upgrade, both of them can run, and both of them can update the same record.

So ask your questions in order.

Is it a task that repeats on a calendar? There's a Scheduled Task Template for that. It can repeat every few minutes, or every month. It can skip non-working days and the contract's statutory holidays. It can stop after a number of runs, or on a date.

Is it a note or an event at a certain moment in the life of a task? When it's assigned, for example, or when it's complete? Look at Task Preferences.

Is it a warning, because a response time or a completion time is close? That's the SLA matrix. It can escalate in real time when a threshold is crossed.

**CHALLENGER:** We've already built all of those as workflows. And they work.

**ADA:** Today they do. But the product keeps moving underneath them.

In release 6.2.0.0, a task can create a purchase order when its status changes. In 6.4.1.0, a request takes its status and its SLA fields from its child tasks. Automatically.

So if you're on that release, and you have an old workflow that copies the status of a task up to its request, you now have two hands on the same steering wheel. Retire yours.

### Three questions for MRI

**ADA:** And here are the first questions for MRI, about your own release. Which automatic updates does it include? Exactly which ones follow a change of Work State or Approval State? And when a built-in rule and a workflow both want to run, is there a defined order?

## Part 4 (231 words, about 1.5 min)

### Build it once

**ADA:** Let's say that you've checked, and you really do need a workflow. It touches several entities, or it talks to another system. Good. Now build it so that you'll still like it in three years.

This is general practice, and not MRI documentation, so check what your designer supports.

Don't start from an empty page. Keep one tested example for each common pattern. One that notifies people. One that escalates before a due date. One that creates a follow-on record. Then copy the example.

If the same email text lives in ten workflows, it'll be wrong in at least one of them. So if the engine lets you share a block, share it.

And here's the big one. Don't write the contract code inside the condition. Put the contracts, the buildings and the teams in a table, and let the workflow read the table. Then a new contract is a new row of data. It isn't a new workflow.

### A name that tells you everything

**ADA:** Then, names. You've met workflows called "test two", or "new notify, final". They're usually the ones that are running.

Use a pattern instead. The scope, the trigger, the entity, the purpose and the version. Now the list sorts itself, and you can see at a glance what's global and what belongs to one contract. Put the owner and the change ticket in the description. The article has examples that you can borrow.

## Part 5 (258 words, about 1.7 min)

### Why is it slow?

**ADA:** Most slow workflows aren't slow because they're clever. They're slow because of when they start, and how much they read.

Imagine that somebody changes the status of eight hundred tasks in one go. I'm inventing the number. If your workflow starts on each record, that's eight hundred runs. And eight hundred emails, to people who were having a nice day.

Do it differently. Each changed record gets a flag. Then one scheduled run collects all the flagged records with one query, and sends one summary. One email. People may even read it.

**CHALLENGER:** But we want people to know at once.

**ADA:** Sometimes you do. Then start on the change of status, and not on every save. Tasks are saved far more often than the event that you're waiting for. And test the cheap things first. Did the status really change? Is this contract in scope? If not, stop there, before you read any other table.

Ask yourself how often it needs to run, too. A template can repeat in minutes, and that's a tempting little box. If once an hour is enough, choose once an hour.

And look after the database. Check the indexes on the fields that you filter. Clear or archive the old logs and the run history, on a schedule, once you've agreed it with the people who support your system.

### Test it with real weight

**ADA:** One warning. A workflow that's instant with a few hundred tasks can behave very differently with years of history. So test with volumes close to production. Otherwise, your users will do that test for you.

## Part 6 (325 words, about 2.2 min)

### Leave a trail

**ADA:** Now, how do you change one of these safely?

Here's another honest gap. MRI doesn't publish how workflow definitions are stored, or whether the designer can export them and import them again. The public listings mention XML export through the workflow module. That most likely means that a workflow can produce an XML message. It doesn't necessarily mean that you can export the workflow itself. So ask MRI. And ask which route between environments they support.

**CHALLENGER:** So we can't control the versions at all?

**ADA:** You can. Keep a register, with one row for each workflow. What it's for, when it runs, what it reads, what it changes, and who owns it. If you can't export the definition, keep a printout or screenshots, with a copy of any SQL inside it. Keep the outputs of the test. And store it all together, with a date.

Then promote it in the same way every time. Don't type it again in the live system.

And if your change seems to do nothing at all, don't panic. The user guide says that core rules and labels are cached on the web server. Your change may simply not be loaded yet.

### The night shift

**ADA:** Scheduled jobs need one more thing. A place in the night.

Without a plan, they all want the same hour, like people in a hotel at breakfast. So spread the heavy ones out. If one job must follow another, write that down, and leave a safe gap between them. Don't trust two jobs that just happen to finish in the right order.

Then look every day. Check the last run, and the logs. And put real people on the list of users to notify.

**CHALLENGER:** We'd get an email if something failed. Wouldn't we?

**ADA:** Careful. For scheduled templates, the failure notices go to the Evolution message box. They don't go to email. So if nobody opens that box, your system has been telling you the truth for months, very quietly.

## Part 7 (233 words, about 1.6 min)

### Two owners, and a way out

**ADA:** Give every workflow two owners. One from the business, who can say whether the rule is still needed. And one technical, who can change it.

Then let things end. Switch a workflow off first. Wait for a quiet period. Then delete it. And when a contract finishes, look at every workflow that belonged to it. Go through the register every quarter. Look at the last run, the owner and the retirement date.

### Start with ten rows

**ADA:** This week, take ten workflows. Just ten. Write down what each one is for, and who owns it.

Then put your list next to the automatic updates in your release, and ask one question. Is the product already doing this for us?

### Close

**ADA:** The article is on the SCAITECHS website, with the table of releases, the naming pattern and the questions for MRI.

And our supervisor? There were two hands on her request. An old workflow was copying the status from the task. And after the upgrade, a built-in rule was doing the same thing. The team found the workflow in the register, switched it off, waited for a quiet period, and deleted it.

She still has the yellow note. It says, "Check the workflows before the next upgrade." That one's worth keeping.

**NARRATION:** Thanks for watching. The supervisor and the numbers were invented. MRI Software isn't affiliated with SCAITECHS, so confirm how your own release behaves with MRI before you change it.
