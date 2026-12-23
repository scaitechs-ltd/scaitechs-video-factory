# From Java 8 to Java 25: Get Custom Code Ready for Maximo Manage 9.2: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1496. Estimated runtime at 150 wpm: 9:58 plus a 20 s end card.

## Part 1 (128 words, about 0.9 min)

### Hook

**NARRATION:** The script checks one field. It's been tested on every screen, and it passed every time. Then the new system goes live, and by lunchtime it's failing.

The check was fine. But after the check, the script also wrote a line into a log file, in a folder on the old server. And that folder doesn't exist any more.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. That team is invented. The problem isn't unusual.

When you move from Maximo 7.6 to Maximo Manage 9.2, most of your configuration arrives with the database. Your custom code doesn't. So today we'll follow the code. What has to be rebuilt, how it's packed, and what IBM says you must test.

## Part 2 (232 words, about 1.5 min)

### A very long jump

**MARK:** Maximo 7.6 runs on Java 8. Manage 9.2 runs on Java 25, and only on Java 25.

In between, IBM went step by step. For a while, there was Java 11, with a special mode that still accepted code from Java 8. It was a comfortable cushion. That cushion ended with the releases of February 2025. Then came Java 17. And now Java 25.

A customer who already runs the suite could cross those steps one at a time. If you come from 7.6, you cross all of them at once, and there's no cushion.

So IBM's instructions for both jumps apply to you together. Recompile your custom classes. Upgrade the libraries that don't work with the new version. Move your add-ons to compatible versions. And test again. Customisations, reports, scripts and web services.

### Two ways to fail

**CHALLENGER:** If it starts, it works. Surely?

**MARK:** I wish. Some classes fail when the system starts, and that's the kind way. You see it at once.

Others start perfectly. They fail only when one particular path in the code runs. Perhaps the path for a cancelled order, or for the last day of the year.

So opening every screen isn't a test. You have to test the paths through the code.

And before all of that, there's a cheaper question. Do you still need this class? The easiest code to recompile is the code that you retired last month.

## Part 3 (203 words, about 1.4 min)

### The new suitcase

**MARK:** On 7.6, you copied your classes into a folder, built the big application files, and deployed them to WebSphere.

Now they go into a customisation archive. The folders inside look like the old ones, so your developers will feel at home. But the archive has to sit in a place that the OpenShift cluster can reach. Manage pulls it in, and builds it into its own images.

IBM describes the order. Clone the production database. Build the archive. Try it in development and test. Deploy Manage with both, and activate. And correct every error before you get anywhere near production.

### The habit to lose

**MARK:** There's one old habit that you have to lose.

On the old server, when something was wrong, somebody logged in and fixed the file. Quickly, quietly, and with good intentions.

In the new world, never patch a running pod. A pod is a copy that the platform can throw away and create again, and your fix goes with it. Correct the source, rebuild the archive, and deploy again.

And keep one archive for each release of Manage. A new version of Manage or of Java means a new build and a new round of tests, even if you didn't change a single line.

## Part 4 (228 words, about 1.5 min)

### What's yours, and what isn't

**MARK:** So who does what?

IBM brings Java 25, the web server underneath, and the product itself. IBM also delivers its add-ons and industry solutions, but installing the right version is your job.

And two things are entirely yours. Your own classes, scripts and reports. And the extra libraries that you brought with you. IBM notes that another supplier's changes can only move if you can extract them completely into the archive.

You need the source code. Files that were compiled for Java 8 aren't enough. If some source is missing, recover it before you plan this work.

### Three kinds of bad news

**MARK:** When you recompile, the bad news comes in three kinds.

First, parts of Java have gone. If your code used something internal, or an old security or XML library, it won't compile until you change it.

Second, the product has changed. Your class was built on top of one of IBM's classes, and that one has moved on since 7.6.

Third, your libraries are too old. IBM names one of them, called ant dot jar. But check every library that you bring, and every one that your code quietly expects to find.

Prepare the workshop first. Developers need a Java 25 kit, the Manage 9.2 libraries, and one script that builds the archive in a single step. And everybody uses the same one. "It compiled on my laptop" isn't a release.

## Part 5 (198 words, about 1.3 min)

### Scripts arrive, with luggage

**MARK:** Automation scripts are easier, because they live in the database. The upgrade brings them across. But they wake up on a new Java, and some of them call Java directly.

Scripts in Jython usually move as they are. Test again the ones that import Java classes, call product functions, use files or call an outside service.

JavaScript needs a closer look. An old engine, Rhino, was replaced by another one, called Nashorn. And then Nashorn was removed from Java, in version 15.

**CHALLENGER:** So which engine runs our JavaScript on Java 25?

**MARK:** That's exactly the question to send to IBM. We couldn't confirm it from public material. So don't assume that your JavaScript runs unchanged. Test each script on Manage 9.2.

### The side effects

**MARK:** And remember the script from the beginning. The check was perfect. The side effect broke it.

So for each script, don't only write down what it decides. Write down what it touches. Files, emails and web services. The mail settings, the folders and the network routes all change, and that's where most of the surprises are.

And if nobody can explain what a script does, don't guess. Send it back to the people who are making the inventory.

## Part 6 (282 words, about 1.9 min)

### Don't bring the old file

**MARK:** Next, the files behind the screens. There's one called web dot xml, which tells the web application how to behave. Somebody may have changed it years ago. A filter, a servlet, a session timeout.

It's tempting to copy it across. Please don't. The new system needs its own version.

IBM's guide shows the way round. Install Manage clean, on an empty database. Copy the file that it generates. Apply your changes to that one. Put it into the archive, at the same path. Then rebuild and deploy.

Do the same for custom web pages. Start from the page that comes with Manage, and add your change. And read the old ones carefully, because people hid business rules in there.

### What IBM says you must test

**MARK:** Now the test plan. For the move to Java 25, IBM gives two lists.

The first one is mandatory. Your customisations, with the Jython scripts and the automation functions. Your BIRT reports. And your SOAP web services.

The second one is recommended. Message queues, Kafka, the formats for printing and attachments, incoming messages, and file storage in the cloud.

And because you come from 7.6, we'd add a third list. Scheduled tasks and escalations that use a custom class. Workflows with custom actions. And the web files that we've just talked about.

A word about reports. BIRT moves to a newer version, 4.21. Reports with their logic in SQL usually change little. Reports with scripts or custom Java inside need more work. Ask IBM which version of the report designer to use for Manage 9.2, because its published guide refers to an earlier one. Test every format that people really use, and don't forget the report that arrives by email on Monday morning.

## Part 7 (225 words, about 1.5 min)

### Proof that you can find again

**MARK:** Write down each test so that somebody can find it next year. Which build of the archive, which version of Manage, which steps, and what happened. When the archive is rebuilt, the affected tests run again.

And test with recent data. A copy that's a year old hides the faults that only today's data will show you.

### Begin with one class

**MARK:** So where do you begin? Not with all of it.

Choose one custom class that you know you'll keep. A typical one, not the easiest. Find its source. Compile it for Java 25, with the Manage 9.2 libraries. Pack it, deploy it to a test system, and run its tests.

One class, all the way through. You'll find out whether you have the source, the tools and the access. And you'll know how long it really takes, before anybody asks you for a date.

### Close

**MARK:** The article is on the SCAITECHS website, with the list of Java levels, the three groups of tests, and the links to IBM's pages.

As for our little script, the team fixed it in ten minutes. Finding out why took them a day. Next time, they'll ask a script what it touches, and not only what it checks.

**NARRATION:** Thanks for watching. The team and its script were invented. Check IBM's current documentation for your release, and test on a copy before you change production.
