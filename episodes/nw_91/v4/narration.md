# Maximo 7.6 to Maximo Application Suite 9.2: Choosing the Upgrade Path: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1643. Estimated runtime at 150 wpm: 10:57 plus a 20 s end card.

## Part 1 (131 words, about 0.9 min)

### Hook

**NARRATION:** A project team is drawing its upgrade on a whiteboard. There are five boxes. Maximo 7.6. Then version eight. Then nine. Then nine point one. And at the far end, nine point two.

Four arrows. Four rehearsals. Four weekends that somebody has to give up.

Then a quiet voice at the back asks who said that all those boxes are needed.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The teams in this film are invented. IBM's dates and rules are not, but they can change, so check them for your own release.

By the end, you'll know where you can start, whether you can go straight to the last box, and which date on the calendar should set your pace.

## Part 2 (299 words, about 2.0 min)

### Where are you standing?

**MARK:** Every route starts with a boring question. Which Maximo do you have today? Not roughly. Exactly.

IBM's migration guide sets a minimum. You need Maximo 7.6.0.10, or 7.6.1.2 or later. If you're below that, you have a small upgrade to do before the big one.

You'll find your level in the System Information window, and in the update history of the product database. That takes five minutes.

The next part takes longer. Every add-on and every industry solution has its own supported starting version. And one that's behind can hold up everything else. It's like a group at the airport. Nine people have their passports. The tenth one decides when you fly.

So read IBM's separate matrix for the add-ons, for your exact target release, before you plan anything else. On nine point two, Maximo Manage runs on Java 25, so the add-ons must move to their Java 25 versions too.

One warning. The starting levels that I've just given you come from a guide that was written for version eight. Ask IBM whether 7.6.0.10 is still a supported start for version nine.

### Why one level is better than the others

**MARK:** If you can choose, make 7.6.1.3 your starting point.

**CHALLENGER:** We're on 7.6.1.2. IBM's guide accepts it. Why would I upgrade twice?

**MARK:** For two reasons. This programme takes months, and the old system has to stay supportable while it runs. IBM's paid support after the normal end date asks for 7.6.1.3 or later.

And the gap is smaller. Fewer fixes and fewer database changes have to run in one go, so your first rehearsal brings fewer surprises.

Do it as a separate, earlier release, with its own test. If something breaks, it breaks on a system that people already know.

Then bring every environment to that same level. A rehearsal on a different level proves very little.

## Part 3 (272 words, about 1.8 min)

### It isn't an upgrade of the old house

**MARK:** Now, the word "upgrade" is a little misleading. You don't take the old installation and make it newer.

You leave WebSphere behind. You leave the big application files, and the folder that they were built from. You build the suite on Red Hat OpenShift, you deploy Maximo Manage, and you connect it to a copy of your 7.6 database.

Then you start it for the first time. That first start is called activation, and it upgrades the copy.

Notice the word "copy". Your production system isn't touched. That's the best thing about this whole design. You can rehearse as often as you need. And if the real run fails a check, the old system is still standing there.

### What comes with you, and what doesn't

**MARK:** So what travels inside the database? Quite a lot. Your workflows, your escalations, your screen changes, and the rules that show or hide a field. You keep the same business tables and the same keys.

Your custom Java doesn't travel that way. It goes separately, in a package called the customisation archive, and it has to be rebuilt for Java 25. That's often where the real work is.

And there are two rules that shape the plan.

First, keep the same type of database. IBM doesn't support a change of database during the upgrade. If you want to move from ORACLE to DB2, that's its own project, before or after.

Second, switch off your custom database objects first. That means triggers, and the related things in IBM's guide, such as stored procedures, views and synonyms. You put them back after activation. So you need the full list, and the scripts to create them again.

## Part 4 (275 words, about 1.8 min)

### Straight to the last box

**MARK:** Back to the whiteboard, and its five boxes.

Many teams believe that they must pass through version eight, then nine, then nine point one. We looked for that rule in IBM's documents, and we didn't find it.

What we did find is a list of requirements for each release. It's easy to read that list and think it's about you. But it's written for customers who already run the suite, and who are moving from one suite release to the next.

If you're coming from Maximo 7.6, the documented order is different. You install the target release, new. Then you activate it against your 7.6 database.

There are also posts on the IBM community forum from people who went from 7.6.1.2 directly to nine point one in this way.

**CHALLENGER:** So I can rub out the three boxes in the middle?

**MARK:** Use a pencil line for now. We found no IBM page that says, in so many words, that Maximo 7.6 to Manage nine point two is a supported pair. So ask IBM. Give them your exact starting level and your list of add-ons, and get the answer in writing, before you commit the plan.

### The one good reason to stop on the way

**MARK:** There's one honest argument for a stop. It's Java.

The direct route takes your custom code from Java 8 to Java 25 in a single step. If you stop first at a release that uses Java 17, you split that jump in two.

But you also double the rehearsals, the testing and the weekends. For most systems, it's cheaper to clean up the custom code before you leave. Every class that you retire is one that you never have to convert.

## Part 5 (276 words, about 1.8 min)

### The date that matters

**MARK:** Now the calendar. And here I'd like you to write one date down.

IBM's normal support for Maximo 7.6.1 ended on the thirtieth of September 2025. After that, there was one year of extended support. That's over too.

What's left is called sustained support. It costs extra, and it runs until the thirtieth of September 2030. But look at what you get. Existing fixes, and help with problems that are already known. No new fixes for defects. No new security fixes. And you need 7.6.1.3 or later, a current contract, and a plan to upgrade.

So here's the date to write down. The thirtieth of April 2027. That's when dual support ends. Until then, if you've traded up your licence, you can run the old Maximo and the new suite together, within what you're entitled to. It's what makes running both in parallel affordable.

### Count backwards

**MARK:** Take that date, and walk backwards from it.

You need a cutover window. Before that, user testing. Before that, several full rehearsals. And before those, a platform that somebody has built.

If you do that sum honestly, you should be building by early 2027. If you can't be, don't wait until April to say so. Talk about sustained support, and what it costs, now.

And the pace changes after go-live. IBM brings out a major release every June, updates about every month, and small fixes in between. So decide how often you'll update, and give that job a name.

One practical tip. Control the updates with a dated catalog. Test one date, then promote the same one to production. And leave operator approval on automatic, because IBM strongly discourages the manual setting.

## Part 6 (234 words, about 1.6 min)

### Six green lights

**MARK:** Before every activation, and I mean every single one, you check the same six things. In rehearsal, and on the real weekend.

One. The starting level is confirmed, for Maximo and for each add-on.

Two. The Integrity Checker is clean. You run it on the copy, in report mode, and you repair until there are no errors left.

Three. There are no database changes still waiting to be applied.

Four. Your custom database objects are saved as scripts, switched off, and ready to go back.

Five is the one that hurts. The encryption keys. You set them yourself, on purpose, when you install. People in the community have described a first start that created new keys, and encrypted the stored passwords again. That's painful to undo.

And six. You've restored a full backup, at least once. Not taken one. Restored one. Then going back is a step that you know, and you know how long it takes.

### When is the path proven?

**MARK:** After each rehearsal, you make the same comparison between the old copy and the upgraded one. Rows for each object and site. Open work, by status. And the main money totals.

**CHALLENGER:** And how many times do I have to do this?

**MARK:** Until it's dull. When the checks and the comparison pass twice in a row, with similar times, your path is proven. Then you use those measured times to book the weekend. Not a guess. A measurement.

## Part 7 (156 words, about 1.0 min)

### One email this week

**MARK:** So what do you do with all this?

This week, find your exact level, and the version of every add-on. Put them on one page.

Then send IBM two questions. Is this level a supported start for Manage nine point two? And is the direct route supported, with these add-ons?

While you wait for the answer, you can already start on the part that nobody can do for you. Find your custom code, and decide what deserves to come along.

### Close

**MARK:** The full article is on the SCAITECHS website, with the table of starting levels, the six checks, and the links to IBM's pages.

And the next time somebody draws five boxes on a whiteboard, ask who said that they're all needed. It might be the cheapest question in the whole project.

**NARRATION:** Thanks for watching. The teams in this film were invented. Support dates and supported levels can change, so confirm them with IBM before you decide.
