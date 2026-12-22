# MRI Evolution Explained for Maximo Practitioners: Same Work, Different Words: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); PPM = "P P M"; SFG20 = "S F G twenty"; CAFM = "CAF M". Read at about 150 words a minute.

Spoken words: 1366. Estimated runtime at 150 wpm: 9:06 plus a 20 s end card.

## Part 1: Hook (90 words, about 0.6 min)

### Hook

**NARRATION:** Forty smoke detectors. Same building, same engineer, same year of testing. One system reports ninety-seven and a half per cent compliance. The other reports seventy-five.

Nobody lied, and neither system is broken.

**MEI:** I'm Mei, an AI-generated presenter. This is general information, not advice, and the sources are in the article.

If you know Maximo and you've just been handed MRI Evolution, this is for you. You'll get the words, one job followed from start to finish, the habits to leave at the door, and the reason that compliance figure moves.

## Part 2: The centre moves (256 words, about 1.7 min)

### What stays, what changes

**MEI:** First, the good news. A pump still fails. Someone still calls. An engineer still has to prove what was done. You already know most of the work.

What changes is the centre of gravity. Maximo is an enterprise asset management system, so the asset sits in the middle. MRI Evolution is a CAFM system. That stands for computer-aided facilities management, and there the building sits in the middle, with the service somebody promised in it.

You can hear the difference on a Monday morning. The Maximo planner asks: what's due on this asset? The Evolution helpdesk asks: which jobs will miss their target?

You may also hear an older name. The product was Concept Evolution, from a UK company called F S I. MRI Software announced that it was buying F S I in August 2021, and announced the new name in June 2022. So when a colleague says "Concept", they usually mean an earlier generation of the same family.

### The short dictionary

**MEI:** Now the words. A Maximo work order is closest to a task. A service request is closest to a request, but one request can hold several tasks.

A PM becomes a PPM, which means planned preventive maintenance. A job plan becomes an instruction set, with the steps, the time, the skills and the documents.

And your location tree becomes site, building, floor and location. Those levels are fixed. You can't grow another branch because it feels tidy.

I said closest, not equal. Administrators can also rename fields, so your own screens may use other words again.

## Part 3: One leak, start to finish (290 words, about 1.9 min)

### The leak

**MEI:** Let's follow one job. This one is invented. At ten in the morning, water drips through a ceiling. The target is to attend within four hours.

In Evolution, the caller's report becomes a request. The helpdesk creates a task, and the task shows its target: two in the afternoon. At twenty past ten it goes to a plumber. At a quarter to one, the plumber taps "on site" in the mobile app. By half past one the job is complete, with a photo.

Attended after two hours and forty-five minutes. An hour and a quarter to spare.

Now imagine that nobody taps "on site". Same plumber, same dry ceiling, and no proof at all.

### Three details that differ

**MEI:** In Maximo you'd recognise every step. Three details are different.

One: the clock is in front of you. The operator sees the target from the first second. Many Maximo teams only meet the service level later, in a report.

Two: the contract matters more. The same leak in two buildings can have two targets, if your set-up gives those buildings different contracts and service rules. A simple set-up can work from the task priority alone.

Three: the request follows its tasks. MRI's user guide describes this from release six point four point one point zero, in February 2025. The request moves to In Progress when its first task starts, and to Complete when its last task is complete.

**CHALLENGER:** So can I just match the status names and move on?

**MEI:** Please don't match them by sound. Ask what each status does to the clock. Is this task still unauthorised? Has someone recorded arrival? Is it complete and signed off? Has it moved to history, where nobody changes it? Those questions work in both systems. The labels don't.

## Part 4: Five habits to unlearn (206 words, about 1.4 min)

### The database and the tree

**MEI:** Habit one: opening the database for a quick look. MRI's service definition, from January 2026, describes a hosted service on sequel server. Some organisations receive a reporting copy or an extract, and some don't. So don't promise anyone a query until you know which one you have.

Habit two: adding a level to the tree. A climate zone isn't a place, and neither is an inspection route. In Evolution, that becomes an attribute, an asset group or a set of actions.

### Scripts, counts and documentation

**MEI:** Habit three: writing a script first. Look for a setting first. Task templates, task preferences and the service level matrix cover many jobs that needed an escalation or a script in Maximo. If you build a workflow that copies a setting, congratulations, you now own it. You'll test it after every upgrade.

Habit four: counting work orders. Here you count tasks, and the actions inside them. We'll come to why in a moment.

And habit five: searching open documentation. IBM publishes its tables and interfaces in detail. MRI publishes a user guide, release notes and service definitions. When we looked, in December 2026, we found no public manual for the workflow designer. So keep a list of questions, ask in writing, and file the answers.

## Part 5: Why the compliance figure moves (234 words, about 1.6 min)

### Forty detectors

**MEI:** Back to those smoke detectors, another invented example. One building, forty detectors, tested every quarter. That's four visits a year, and a hundred and sixty detector tests.

In the third quarter, the engineer couldn't reach four of them.

Count the detectors, and a hundred and fifty-six of a hundred and sixty were tested. Ninety-seven and a half per cent.

Count the visits, and one of the four is still open, because in this example a visit isn't finished until every detector has been tested. Three out of four. Seventy-five per cent.

Both numbers are honest. They count different things.

### Where the difference comes from

**MEI:** In Maximo, a route can create one child work order for each asset. In Evolution, one task can carry one PPM action for each asset. So forty records become one, and one incomplete visit suddenly weighs a great deal.

**CHALLENGER:** Which one should the board see?

**MEI:** Either, as long as you agree it before the first report. Write down whether compliance counts visits, assets or both. Then take one old month and restate it in the new way. Otherwise someone will compare a visit with a detector, and you'll spend an afternoon explaining a disaster that never happened.

Check the date rules too. A calendar PPM keeps its rhythm. A shiftable PPM moves its next date to follow the real completion. MRI's guide shows an early visit as its example, so test a late one yourself.

## Part 6: Mistakes and a ten-day plan (165 words, about 1.1 min)

### The backlog that doubled

**MEI:** Here's the classic first-month mistake, in an invented team. A former Maximo analyst reports a backlog of one thousand, one hundred and eighty jobs. The helpdesk manager counts five hundred and ninety.

The analyst had counted every open request, and then every open task as well. Each request had exactly one task, so every job was counted twice. The cure was one line at the top of the report: we count tasks.

### Ten working days

**MEI:** You don't need a long course. You need the right order, on a test system, with invented jobs.

Give two days to places, contracts and words. Two days to requests, tasks and the clock. Two to planned maintenance and instruction sets. Two to roles, settings and notifications. And the last two to reports, with one full month-end.

Then test yourself. Log a call, and explain where its target came from. Find which assets a visit missed. And rebuild one figure from the monthly report by hand. If you can do that, you're useful.

## Part 7: Tomorrow morning (125 words, about 0.8 min)

### What to do, and close

**MEI:** Tomorrow morning, do three small things. Ask who holds the reporting copy of your database, if there is one. Ask what unit your compliance figure counts. And start your list of written questions for MRI.

Don't throw away what you know. You can recognise a clean asset register. You know why a status history matters, and how an interface fails at night. A facilities team often needs exactly that person.

The article is on the Sky Tecks website, with a longer Maximo to Evolution dictionary you can download. It has a column for the words your own system uses.

**NARRATION:** Thanks for watching. Sky Tecks is independent and not affiliated with MRI Software or IBM, so confirm the details with your vendor, for your own release.
