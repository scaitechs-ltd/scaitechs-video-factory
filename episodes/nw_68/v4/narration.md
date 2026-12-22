# The MRI Evolution Practitioner Guide: The Whole Map in Ten Minutes: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL SERVER read as words ("sequel server"); MRI = "M R I"; FSI = "F S I"; ICO = "I C O"; CSV = "C S V"; VAT = "V A T"; HR = "H R"; NHS = "N H S". Read at about 150 words a minute.

Spoken words: 1487. Estimated runtime at 150 wpm: 9:55 plus a 20 s end card.

## Part 1 (122 words, about 0.8 min)

### Hook

**NARRATION:** You join a project on Monday. In the first meeting, half the room says MRI Evolution. The other half says Concept Evolution. You write down two systems.

There's only one. The product has an old name and a new name. And if you then search for a complete public map of its tables, you may search for a long time. In December 2026, we didn't find one.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll get the whole map: what the system is made of, how its data fits together, how to load it, connect it and report on it. Then we'll test whether a migration really fits into a weekend.

## Part 2 (210 words, about 1.4 min)

### What it is

**MARK:** MRI Evolution is a facilities management system. A company called FSI created it as Concept Evolution. MRI Software acquired FSI in August 2021. Hence the two names.

Think of it in four layers.

At the top, people: helpdesk, planners, engineers and clients.

Then the ways in. Office users have a browser. Engineers have an app called MRI Evo Go. Clients can have a portal called Reach.

Then the rules: settings, service levels and workflows, which are automatic steps. Much of the behaviour comes from settings, not from code. That's a gift, and it needs a lock on it.

At the bottom, the data and its connections. One name to know there is Agora. It carries messages between MRI Evolution and other MRI systems.

### Whom to believe

**MARK:** You'll hear many confident statements about this product. Sort them by source.

The user guide tells you about screens and settings. MRI's service definition of January 2026 covers modules, security and the import method. MRI, in writing, tells you what's true for your release. And your own test is the final proof.

If somebody sends you a list of tables from the internet, be polite, and check it. It may belong to another release. The product has its own data dictionary, called the Table Register. Export yours.

## Part 3 (129 words, about 0.9 min)

### The data as one sentence

**MARK:** Don't begin with the tables, though. Begin with one sentence.

A task happens at a location, in a building, often on an asset, for a contract, and it's done by a person or a supplier.

That's most of the system. Almost every screen and every report tells part of that story.

It also shows you the order. A location sits in a building. Then ask where the car park goes, and enjoy the discussion. Car parks, roofs and outdoor lights all need a decision.

The task is the centre, for repairs and for planned work.

And one technical point. The system creates its own internal keys. You can't know them before a load, and they differ between test and production. So put your old system's reference on every record.

## Part 4 (242 words, about 1.6 min)

### Loading

**MARK:** That sentence tells you how to load, too. Parents before children.

The documented main route is this. You extract and clean the data. You fill MRI's import templates. MRI uploads and validates them.

Start with the reference lists, then suppliers and contracts. Then the places. Then the assets, and the schedules that maintain them. Open tasks and orders come last, because they point to everything else.

After each step, stop and count. Records in the source, less those you excluded on purpose, should equal those that loaded plus those that were rejected. Anything left over is unexplained. Unexplained must be zero.

**CHALLENGER:** Zero? With thousands of records? Surely a few missing ones are normal.

**MARK:** A few rejected ones are normal. Each has a reason and an owner. A few that nobody can explain are a different matter. You don't know what they are, so you can't know that they don't matter.

### Connecting

**MARK:** Next, the other systems. There are four routes. Files, for bulk and daily data. Web services, for single records. Agora, for other MRI systems. And workflows, for an action when something happens.

For each interface, write one line. Who owns the fact, how often it moves, and what happens when it stops.

Finance normally owns payments. HR owns people and leavers. MRI Evolution owns the task.

And ask for encrypted web service calls only. The public listing says that the basic type can also run without encryption, with a plain text sign-in.

## Part 5 (120 words, about 0.8 min)

### Reporting

**MARK:** For reports, begin with what's already there. The built-in grids and dashboards answer many daily questions.

Build a Power BI model when you need to combine sources, compare months, or show one number to several clients.

Then agree three things before anybody chooses a colour. The route: how may you read the data? Get that in writing, and don't plan on direct access to a hosted database until MRI confirms it. The definition: what does "completed on time" mean, with pauses and cancelled work? And the grain: is one row a task, a visit, or a change of status?

When two reports disagree, it's often because nobody wrote the definition down. Both are right. That's what makes it so annoying.

## Part 6 (299 words, about 2.0 min)

### Does it fit the weekend?

**MARK:** Now the question that every migration plan prefers to avoid. Does it fit?

Here's an example, and all of it is invented. Sixty buildings, about eight thousand assets and ten thousand schedules.

The team measured each stage in rehearsal. The assets take four hours. The final read back and reconciliation takes three. With everything else, the total is seven hundred and eighty minutes. Thirteen hours.

The window opens on Saturday at eight in the morning. The decision is on Sunday at two in the afternoon. That's thirty hours.

Thirty less thirteen leaves seventeen. So if the first load fails completely, a second load of thirteen hours still fits. It's not a pleasant Sunday, but it's a possible one.

Now change one number. The assets take ten hours instead of four. The total becomes nineteen, and eleven are left.

The load still fits. A second one doesn't. The plan looks almost the same, and the safety net has gone.

**CHALLENGER:** So what do you do? Work faster?

**MARK:** You start earlier, or you move less. And you find out in rehearsal, at full volume, while both are still possible. Hoping for a faster server isn't a plan.

### Forty small records

**MARK:** The same example has a second lesson. The asset count is neat. Eight thousand six hundred in the source. Five hundred and seventy excluded. Seven thousand nine hundred and ninety loaded. Forty rejected. It adds up perfectly.

So the invented team goes live. Three weeks later, it learns what the forty were. Fire dampers. Their schedules had been rejected too, so nobody was visiting them.

The list existed. Nobody had asked what was on it.

Forty in eight thousand sounds small. So review rejected records by risk, not by number. A competent person looks at the safety assets first, before the decision to go live.

## Part 7 (198 words, about 1.3 min)

### Living with it

**MARK:** After go-live, the quiet problems are the ones to look for.

The user guide says that when a scheduled task template fails, the message goes to the message box inside Evolution. Not to your email. So somebody has to open that box, every day.

If a changed setting seems to do nothing, think of the cache. The web server keeps a copy of core rules and labels, and it must be cleared when they change. Ask who can do that before you change the setting a second time. And a third.

Then read the release notes. New releases can bring new automatic behaviour. From release six point two, for example, a task can create a purchase order when its status changes, unless it already has one. If your old workflow does the same job, it may now happen twice.

**CHALLENGER:** And version seven? Should we wait for that?

**MARK:** MRI described it in an article in March 2026, with a new interface and new links to energy and sensor data. Whether you should wait is a question for MRI and your own plan. But clean data, named owners and a list of your workflows will help you in either version.

## Part 8 (167 words, about 1.1 min)

### Tomorrow morning

**MARK:** So, tomorrow morning. Write down the exact release of your test system and of production. They may not match, and it's better to know.

Export the Table Register.

Then choose one real asset. Follow it from its building to its last task. In one hour, that asset will teach you more than a week of diagrams. Including mine.

The article has a workbook with twenty-six questions for MRI, a load plan with times, and a list for your interfaces. Send the questions early. The answers take longer than the asking.

And book the first rehearsal. A date in the calendar makes everybody honest.

### Close

**MARK:** You don't need to know every table by Friday. You need one good sentence about the data, a count that explains every record, and somebody who opens the message box.

The full guide is on the SCAITECHS website, with links to a deeper article for each part.

**NARRATION:** Thanks for watching. Check each product fact against your own release and your own agreement with MRI.
