# Keep, Convert, Replace or Retire: Fewer Customisations for Maximo Manage 9.2: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1604. Estimated runtime at 150 wpm: 10:42 plus a 20 s end card.

## Part 1 (141 words, about 0.9 min)

### Hook

**NARRATION:** Think about the last time you moved house.

There was a box. You packed it, you carried it down the stairs, you paid somebody to drive it across town, and you carried it up again. Then you opened it, and found a cable for a phone that you don't own any more.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The examples are invented.

When you move from Maximo 7.6 to Maximo Application Suite 9.2, your custom code goes into boxes too. And every box that stays in Java has to be rebuilt for Java 25, tested, and then carried again at every future release.

So before you pack, there are four questions. You'll have them in the next two minutes. The rest of the film is about answering them honestly.

## Part 2 (280 words, about 1.9 min)

### Four doors

**MARK:** I'm assuming that you already have a list of everything that was customised. If you don't, there's another article on our website about how to build it.

Now take the first item, and ask.

Is it still needed? If it isn't, retire it. Switch it off in a rehearsal first, and then remove it.

If it is needed, does Maximo Manage do this by itself now? Later releases have closed many gaps. If it does, test the standard function with the people who use yours today, and then replace yours.

If it doesn't, can the logic live in an automation script? Then convert it.

And only if the answer to all three is no, keep it in Java.

The order matters. You stop at the first question that settles it, because each step down costs more than the one before. More to build, more to test, and more to look after.

### The order that people really use

**CHALLENGER:** Honestly? We start at the bottom. It works today, so we keep it.

**MARK:** That's the most expensive sentence in the project. And I understand it. Nobody has ever been blamed for keeping something.

So change who has to explain. Don't ask, "Why should we remove this?" Ask, "Who needs it, and what would they do without it?"

If the business really isn't sure, don't argue. Run a trial, with an end date. Switch it off in a rehearsal, or show people the standard screen. Then decide on what you saw.

And write down three things. The decision, the reason, and the name of the person who agreed. In four months, during a bad rehearsal, somebody will open the same debate again. One written line saves you the whole afternoon.

## Part 3 (330 words, about 2.2 min)

### From Java to a script

**MARK:** Let's look at the third door, because it's the popular one.

An automation script lives in the database. You don't have to build a package to change it, and it's easier to read. A launch point tells Maximo when to run it.

And most Java classes have a natural new home. Logic on a business object, when it starts, validates or saves, becomes an object launch point. Logic on a single field becomes an attribute launch point. Actions for workflows and escalations have their own type, and so do conditions. Many scheduled tasks can become a script as well.

The ones that resist are the classes behind the screens, and the services. They rarely have a clean script version. Either they stay in Java, or you meet the need in another way, with configuration, a conditional screen rule or an integration.

### Don't translate, rewrite

**MARK:** Here's the mistake. People open the Java class on the left, and the script on the right, and they translate it, line by line. They end up with Java wearing a script costume.

You aren't moving lines. You're moving a behaviour. So start from what the code does, not from how it does it.

That's why the tests come first. Before you touch anything, write tests on 7.6 that record what the old code really does, strange cases included. Then run the same tests on the script. When they pass, you can remove the class. Not before.

Keep each script small. Give it the same name as its line in your catalogue. And if a script has to import many Java classes to do its job, listen to it. It's telling you that it wants to stay in Java.

### Small batches

**MARK:** And don't convert everything and then show it to people. Take one object, for example work orders. Convert its rules together. The same users can test them, and sign them off, in one sitting. They see progress, and you find your mistakes while there are only a few of them.

## Part 4 (186 words, about 1.2 min)

### Two questions for IBM

**MARK:** Now, a warning, before you convert two hundred classes.

A script needs an engine to run it. When you leave Java, you stop depending on your own code, and you start depending on the engines that Manage provides.

One of the old JavaScript engines, called Nashorn, was removed from Java itself, in version 15. And Manage nine point two runs on Java 25.

So there are two questions to send to IBM. Which JavaScript engine does Manage nine point two provide, and which syntax does it accept? And which version of the Jython engine comes with it, and has anything changed in what a script may import?

**CHALLENGER:** Our scripts have worked for years. Why would they stop?

**MARK:** Perhaps they won't. But IBM lists scripts among the things that you must test on Java 25. So use one simple rule. A script is converted when it has passed its tests on Manage nine point two. Passing on 7.6 doesn't count.

And write the engine and the language next to each script in the catalogue. If the advice changes, you'll know in one minute which scripts are affected.

## Part 5 (227 words, about 1.5 min)

### What's left goes in one box

**MARK:** Whatever stays in Java goes into one package. It's called the customisation archive, and Manage adds it to its own build.

Inside, you have your business classes, compiled for Java 25. Your screen classes and web pages. Your database scripts. And any library from another supplier, checked for Java 25 as well.

Two details that are easy to miss. If somebody changed the web configuration file, you don't copy the old file across. You apply the change again, to the version that Manage generates. And according to IBM's guide, another supplier's changes can only come along if you can extract them completely.

I'd add one thing that IBM doesn't ask for. A packing list. Each file, and the line in the catalogue that explains it. Then nobody has to open the box and wonder about the cable.

And build it with a script, from source control, every time. Never by hand. Give it a version number, and put that number on your test results.

### The size of the box

**MARK:** How do you know if you've done well? Look at the size of the archive.

Every class in there has to be recompiled, tested and supported at every release from now on. So the archive is a very honest measure. It shows the cost that you're passing on to the future. A new colleague should be able to understand it in an afternoon.

## Part 6 (280 words, about 1.9 min)

### How long will it take?

**MARK:** Then somebody asks for an estimate.

Don't borrow the hours from another project. Their code isn't your code. Start with sizes, like shirts. Extra small, up to extra large. And the size includes the testing, not only the building.

If there's no source code, go up one size. If there's no owner, go up one size. And look twice at anything that touches integrations, sign-in, attachments or the screens. Those work differently on Manage, so you'll need design work as well, and more testing.

Then take a few typical items, and do them completely. Convert them, test them, get them signed. Now you've measured something, and you can turn sizes into days.

Estimate again after each rehearsal. And keep some time aside, where everybody can see it, for the items that turn up late. There are always items that turn up late.

### Don't fill the garage again

**MARK:** You've moved house. It's tidy. How long does that last?

It lasts until the first urgent fix on a Friday evening. Somebody changes something directly in production, and means to write it down on Monday.

So the rules have to be light enough to survive a Friday. No change without a line in the catalogue. Everything in one repository, the Java, the scripts and the database scripts. Somebody else looks at it. And it's built and tested automatically.

**CHALLENGER:** And for urgent fixes, we skip that?

**MARK:** No. Urgent fixes are exactly the ones that nobody remembers later. Do it quickly, but do it.

Then let the system check you. Run your discovery queries on production, on a schedule, and compare the result with the catalogue. If something's running and it isn't on the list, ask who brought it in.

## Part 7 (160 words, about 1.1 min)

### Ten items

**MARK:** Here's something you can do this week, and it doesn't need a project.

Take ten customisations from your list. Any ten. Put two people in a room, one who knows the code, and one who knows the work. Ask the four questions, in order, and stop at the first answer.

Then count. How many could you retire? How many does the standard product do already?

Whatever number you get, that's work that you don't have to pay for. And there will never be a cheaper moment to stop paying for it.

### Close

**MARK:** The article is on the SCAITECHS website, with the four questions, the table that shows where each class can go, and the rules for afterwards.

As for that cable, you know what to do. Check that nobody needs it. Then don't carry it up the stairs.

**NARRATION:** Thanks for watching. The examples were invented. Script engines and supported versions can change, so confirm them with IBM before a large conversion.
