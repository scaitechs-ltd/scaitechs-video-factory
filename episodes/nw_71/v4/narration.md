# Task Standards and Audit Trails: When "Complete" Isn't Evidence: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CAFM = "CAF-M"; SFG20 = "S F G twenty". Read at about 150 words a minute.

Spoken words: 1488. Estimated runtime at 150 wpm: 9:55 plus a 20 s end card.

## Part 1 (98 words, about 0.7 min)

### Hook

**NARRATION:** Maximo can record who changed a date on a job, and when. But that audit starts on the day you switch it on. Whatever changed before that day isn't rebuilt.

So the best time to think about evidence is before somebody asks for it.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not legal advice, and the sources are in the article.

You'll learn what turns a closed job into evidence, how one month can be ninety-five percent and seventy-five percent at the same time, and how to ask for better records without driving your engineers mad.

## Part 2 (369 words, about 2.5 min)

### Three layers

**MEI:** Imagine that somebody asks you for proof of one inspection. An auditor, perhaps, or an insurer.

You open the job. It says "complete".

It doesn't say what was measured. It doesn't say whether the item passed. And it doesn't say whether the date was typed that day, or three weeks later, with a cup of tea.

Three layers turn that job into evidence.

At the bottom, the task standard. That's what should be done.

In the middle, the job record. What was done, and what was found.

And on top, the audit trail. That's the list of changes to the record, with the person and the time.

Take one away and the others get weaker. A perfect result means little if anybody can change it in silence.

### Five facts

**MEI:** Let's start at the bottom. Each planned task needs five facts.

Which standard, and which version. How critical it is. How often, and with how much tolerance. What skill it needs. And what result to bring back.

Take a fire door check, as an example. Your own standard, version three. Statutory. Every three months, with seven days of tolerance. A fire door inspector. And the result: pass or fail, and the gap in millimetres.

The fact that gets lost most often is the version.

A visit in 2024 followed the 2024 text. If you overwrite that text today, the old job seems to follow rules that didn't exist yet. Time travel is a wonderful thing, but not in a maintenance record.

In Maximo, use job plan revisions. In any system, copy the version to the job.

### Colours

**MEI:** For how critical it is, you don't have to invent a scale. The UK government's Facilities Management Standard, number zero zero two, published on gov dot UK on the sixteenth of March 2022, uses four colours, based on SFG20, the task library for building maintenance.

Red is statutory or legal. Pink is mandatory, business critical. Amber is optimal: function critical, and industry best practice. And green is discretionary.

That standard is mandatory for central government organisations with property. Everyone else can borrow the idea.

But a colour doesn't decide what the law requires. A competent person confirms the legal duties, for each asset, building and use.

## Part 3 (207 words, about 1.4 min)

### One month, two answers

**MEI:** Now let's count. This month is invented.

Twelve hundred statutory visits are due. Eleven hundred and forty are completed. That's ninety-five percent, and it goes straight into the presentation, in green.

Look one step further. One thousand and eighty were completed on time. Ninety percent. Still respectable.

One more step. How many were on time, with complete evidence? Nine hundred. Seventy-five percent.

It's the same month, and the same engineers.

The gap between on time and full evidence is a hundred and eighty visits. And here's the painful part. That isn't a maintenance problem. The work was done. Somebody closed the job without the result, the reading or the certificate.

You paid for the visit, and you can't show it.

### The failures

**MEI:** Stay in that month. Sixty inspections failed.

Forty-two had a linked repair. Thirty-five of those repairs were finished, so seven were still open.

And the other eighteen? They existed only as a note in the text. "Door sticks." "Told the site." No report could count them, because a report can't read a sigh.

The team started with those eighteen notes. Then it took the seven open repairs. And then it changed one rule. A failed result now asks for a follow-up job, before the inspection can close.

## Part 4 (299 words, about 2.0 min)

### Ask for more where the risk is higher

**CHALLENGER:** So make every field mandatory. Problem solved?

**MEI:** I understand the temptation. Please don't.

If a small repair asks for twelve fields, people type a full stop, or a zero, and move on. The data looks complete. It's just complete nonsense.

So ask for more where the risk is higher.

For a statutory inspection: always the asset number, and always pass or fail. A document, if the rules for that asset ask for one. And if it fails, always a linked repair.

For a routine service: the asset, and that it's done. No document.

For a small repair: where it was, and the asset number, if there is one.

The people who close the jobs should be in the room when you agree this. They know which fields will be filled with full stops.

### Block with care

**MEI:** Can the system refuse to close a job without a result? Often, yes.

In Maximo, begin with the standard tools, such as required fields that depend on a condition, or a mandatory inspection form. If that isn't enough, a small script can check the rule. The article has an outline. It's a sketch of the logic, and it hasn't been run in your version.

MRI Evolution has mandatory steps and fields of its own. What can block a closure depends on the release and the mobile app, so confirm it with MRI.

Remember what you're building, though. It's a rule that stops people from saving.

Test it on the web, on mobile, and on every interface that changes a status. A mobile upload can fail in the background, where nobody is looking. Test a job that jumps straight to closed, too, because the outline doesn't catch it. And agree who can grant an exception, before the first one is needed at five o'clock on a Friday.

## Part 5 (295 words, about 2.0 min)

### What deserves a trace

**MEI:** Now the top layer, the audit trail.

**CHALLENGER:** Storage is cheap. Why not audit everything?

**MEI:** Because nobody reads everything. Audit the fields where a change alters the meaning.

Dates: a late job can become on time. Results: a fail can become a pass. The asset and the location: evidence can move to another item. And frequency, where visits quietly vanish from the plan.

In Maximo, this is called electronic audit, and it's a standard function. You choose the object, and you choose each field.

When a user saves a change, Maximo writes a row to an audit table. The row holds the user, the time, the type of change, and a copy of the audited values.

It has limits you should know. It starts on the day you enable it. It watches changes made through the application, so don't count on a row after somebody updates the database directly.

And it's silent. Users see no message. So tell them that it exists. It's only fair.

The history of status changes is kept separately, and you have that already.

Switching the audit on is a change to the database configuration. Plan it like one, with a backup and a test.

### A question, not an accusation

**MEI:** With the audit running, one query finds jobs that changed after they were completed. It's in the article.

Read the result kindly. A row is a question, not an accusation. The normal step from complete to closed can appear there too.

Look for a finish date that moved, and ask why. Sometimes the answer is a typing mistake. Sometimes it's more interesting.

For MRI Evolution, ask your administrator or the vendor three questions. Which changes to a job are recorded? For how long? And can a report read them? Write down the answers, with the release number.

## Part 6 (220 words, about 1.5 min)

### The mistakes

**MEI:** The mistakes are all well meant. Reporting completion, and nothing else. Overwriting an old standard with a new one. Making every field mandatory. Leaving failures in a free-text note.

And forgetting the audit tables in an upgrade, because no screen shows them. The trail you kept for years can vanish in one weekend, and nobody will notice until the day it's needed.

### Tomorrow morning

**MEI:** So, tomorrow morning, do one small thing. Open ten statutory jobs that were closed last month. Not the report. The jobs.

For each one, ask: can I see the asset, the result, and what happened if it failed?

Count how many pass. That's your first evidence score, and you can put it beside your completion score.

During the month, choose ten statutory tasks and write their five facts. List every failed inspection with no repair. And enable the audit in a test system first.

Then give three people one report each. One owns the evidence, one owns the failures without a repair, and one owns the late changes.

### Close

**MEI:** Your engineers did the work. They climbed the ladder, and they opened the panel. A good record makes sure that it counts.

The evidence matrix, the queries and the sources are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. Test every rule and every query outside production first.
