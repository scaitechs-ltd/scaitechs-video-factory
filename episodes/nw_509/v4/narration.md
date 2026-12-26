# Maximo Application Suite 9.1 to 9.2: What to Clean, Test and Automate First: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; IBM = "I B M"; BIRT = "birt"; SOAP = "soap"; JMS = "J M S"; XSLT = "X S L T". Read at about 150 words a minute.

Spoken words: 1542. Estimated runtime at 150 wpm: 10:17 plus a 20 s end card.

## Part 1 (104 words, about 0.7 min)

### Hook

**NARRATION:** The window is twelve hours, and the first rehearsal took thirteen and a half. That upgrade doesn't fit, and there isn't even time to go back.

**ADA:** I'm Ada, an AI-generated presenter.

Those figures are invented, but the question is a real one. How do you make the step from nine point one to nine point two of Maximo Application Suite short?

The database update takes the time it takes. Almost everything else can move out of the night. You'll learn what to clean, what to test and what to automate while nine point one is still live. We read the sources in December 2026.

## Part 2 (277 words, about 1.8 min)

### Before you change anything

**ADA:** First, the way back. Plan it as a restore, before you plan any change.

IBM says that undoing an upgrade depends on versions and applications, and that database changes make it harder. And its backup tool leaves out Manage data unless you select it. That means the application, its DB2 database and its attachments.

It doesn't cover Monitor, IoT, Predict, or databases outside the cluster. Those need their own backup, from the same moment.

### Two changes, not one

**ADA:** Now there are two changes to plan. An update brings a newer catalog, the dated list of IBM software for the cluster. An upgrade moves the suite from nine point one to nine point two.

IBM's catalog of the seventeenth of December 2026 holds both releases. So you can update the cluster, stay on nine point one, let people work for some weeks, and upgrade later. The update changes the whole cluster, so it needs its own test and its own window.

But know this before you update. IBM doesn't support a return to an older catalog. The update can also raise the major version of MongoDB and DB2 inside the cluster, after your approval. And the step to DB2 twelve has no undo, only a restore. So back up the databases and the suite first.

**CHALLENGER:** Isn't it easier to do both in one night?

**ADA:** For a small system with a long window, it can be. You have one window, and one message to users. But more changes in one night make it harder to find a cause.

Two separate changes give you a shorter upgrade night, and a clear cause for each problem. The price is two test rounds and two approvals.

## Part 3 (282 words, about 1.9 min)

### Clean while nine point one is live

**ADA:** Next, clean up. Every item you remove is one test less. But three warnings come first.

Never empty a queue only to make a number look good. A message can be a purchase order, or a finished job. Export the list, let the owner of the interface decide, and keep the export.

Don't switch off a cron task that you can't explain. Maximo needs some of them, for example to move interface messages or to start escalations.

And don't delete a script straight away. Switch it off first, and delete it one month later. For a cron task of your own, switch it off, and wait one full cycle.

With that in mind, make four lists. Messages in error. Automation scripts. Your own cron tasks and escalations. And custom Java classes, because a setting or a script may do that job now.

Change an escalation in its own application, not in the list of cron tasks.

The article has three queries: for messages, for scripts and for cron tasks. They only read, but we didn't run them, so try them on a copy first. The query for messages doesn't show the ones that still wait in a JMS queue or a Kafka topic. Look at those in their own screens.

### Look for drift

**ADA:** Then look for drift. That's a difference between the Maximo dictionary and the real database.

IBM describes one case for DB2. The database update stops, because a text of six hundred and twenty-nine characters doesn't fit a column of five hundred and twelve. It may appear in the catalog update, before the upgrade itself. If your system already passed that step, you may never see it. Check it in the first rehearsal.

## Part 4 (133 words, about 0.9 min)

### Rebuild the code early

**ADA:** Now the custom code. Maximo Manage nine point two is based only on Java twenty-five. There's no compatibility mode.

So compile your Java again, and replace the jar files that conflict. Move industry solutions and add-ons to their Java twenty-five versions. And then test.

IBM's test guide puts three things in the first group: a review of customisations, reports on BIRT four point twenty-one, and SOAP web services. JMS, Kafka, a second report test and XSLT aren't mandatory, but they're recommended.

Keep two builds during this time. A class compiled for Java twenty-five doesn't start on the Java seventeen of nine point one. So an urgent repair still needs the old build.

And a clean build says nothing about your scripts. Only running them does. So run each active script at least once.

## Part 5 (195 words, about 1.3 min)

### Automate the checks that repeat

**ADA:** You'll run the same checks after every rehearsal, on the night, and after later updates. But not all of them are worth automating.

Start with the totals, before and after the upgrade. By hand, that's slow and easy to misread. Then automate one message for each interface. After that, choose five to ten paths through the screens, such as sign-in, and one job from start to end.

Keep the planning board, mobile and layout with people. People see more, and automated checks break often there.

Write down the expected result before the run. If you don't, the script only proves that the screen opened.

**CHALLENGER:** Shouldn't we wait for a nine point two system before we run the tests?

**ADA:** No. Run them on nine point one first. If a check fails on the system that works today, the check is wrong. Repair it now, not during the rehearsal.

AI can help you draft the test cases, or explain an old script. It can't tell you that a script is unused, that a message may be deleted, or that the upgrade is safe. Give it no passwords or personal data, and let a person approve each change.

## Part 6 (303 words, about 2.0 min)

### The latest moment to decide

**ADA:** How long will the night be? We found no IBM page that promises a duration. Only your own rehearsal can tell you.

But before you rehearse, calculate the latest moment to decide. It's the window, minus the time to restore. If you decide later, you no longer have a way back inside the window. And once people work on nine point two, a restore also deletes their new work.

In our invented example, the window is twelve hours. A tested restore, with its checks, takes three. So the decision must fall within the first nine.

### Rehearse with a clock

**ADA:** For the rehearsal, use a recent full copy, on hardware like production. That copy holds real personal data, so mask it, or protect it like production. And cut it off from partners and mail before the start.

Then upgrade, and time each step. Run the automated checks. And restore again, with a clock. People often skip that step, but it proves the way back.

For our invented team, rehearsal one took thirteen and a half hours. Rehearsal three took eight and a half. The checks alone went from four hours to one and a half. The backup stayed at two hours.

**CHALLENGER:** Eight and a half is under nine. So they can book the night?

**ADA:** Not with only half an hour to spare. They should find another hour, or ask for a longer window.

One rehearsal is the minimum, and three are better. The first finds problems. The second proves the repairs. The third proves the time, with the people who'll work on the night.

IBM also has a topic on reducing downtime for Maximo Manage. We couldn't open it on the twenty-sixth of December 2026. So what it offers for nine point two, and for which databases, is still to confirm. Read it before you fix the window.

## Part 7 (108 words, about 0.7 min)

### The first two weeks

**ADA:** After the upgrade, a good first day proves little. Some work runs only once a week, or once a month. So watch three things for two weeks.

Watch silence. An interface that sends nothing looks calm. Compare the number of messages with the same weekday on nine point one.

Watch background work. Check that each cron task on your list ran, and that somebody saw the result.

And watch speed. Keep the times of your ten most used screens from nine point one, so you can compare.

Don't install new features in these two weeks. If you change two things, you can't say which one caused the problem.

## Part 8 (140 words, about 0.9 min)

### What to do tomorrow

**ADA:** What can you do tomorrow? Count your messages in error, and find the owner of each interface. Then list the cron tasks that are switched on, and mark the ones nobody can explain. Mark them, but don't switch them off.

But keep a limit. Clean only what the upgrade touches, or what costs time in the night. The rest goes on a list for later.

### Close

**ADA:** You can't make the database update hurry. But you can give it a night with almost nothing else to do.

The article on the SCAITECHS website has the queries, the table of hours for both rehearsals, and a checklist to use before you book the night.

**NARRATION:** Thanks for watching. The team and its hours were invented. This is general information, so confirm each point for your own release, and test every change outside production first.
