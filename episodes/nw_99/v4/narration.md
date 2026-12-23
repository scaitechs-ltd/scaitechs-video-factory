# Configure Before You Customise: Keeping Maximo Upgrade-Safe: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1362. Estimated runtime at 150 wpm: 9:05 plus a 20 s end card.

## Part 1 (131 words, about 0.9 min)

### Hook

**NARRATION:** "Can we have a new field?"

It's such a small question. It takes ten seconds to ask. And somewhere, in five years, a team that nobody has met yet will spend two days finding out what that field is, who uses it, and why there's a piece of Java behind it.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The examples are invented.

You can change Maximo in many ways. Most of them solve today's problem. The difference is what happens on the day of the next upgrade. So here's one rule, and the rest of the film is about how to live with it. Use the lowest step that does the job. And if you go higher, write down why.

## Part 2 (166 words, about 1.1 min)

### A ladder

**MARK:** Imagine a ladder.

At the bottom, you don't build anything. You ask whether you need it. On the first step, there's configuration. Fields, lists, screens and security. On the second, there's process. Workflows and reminders. On the third, automation scripts. And at the top, there's Java.

You can solve a lot from the top. But the higher you stand, the more it costs you, every time that somebody moves the ladder.

And why is the bottom cheaper? Because configuration is only data. Maximo's own tools know where it is, and they carry it along. Java is different. Somebody has to find it, compile it again, and test everything. A trigger in the database is worse. Maximo doesn't even know that it's there.

### It isn't a way of saying no

**CHALLENGER:** So the ladder is a polite way to refuse people.

**MARK:** It's the opposite. Most requests can be met, and low on the ladder they're met faster, because there's nothing to compile. The ladder only shows you the price today, and not in five years.

## Part 3 (310 words, about 2.1 min)

### The step that costs nothing

**MARK:** So somebody asks for a new field. Before you create it, look around.

Is there an option for the organisation or the site that already does this? A system property? A list of values that you could extend? A classification, with its own details? Or a standard application that nobody has opened since the training?

And then the brave question. Could we change the way that we work, and not the system?

Sometimes that's the right answer. It costs nothing to maintain, and nothing to upgrade. And the field that you never created is the only one that will never cause a problem.

### The first step

**MARK:** If you do need something, start with the tools that need no code.

You can add fields and objects in Database Configuration. Use the same prefix for all of them. Then they're easy to find, and they won't clash with a name that IBM adds later. Some of these changes need admin mode, so plan them into a release, and don't make them on demand.

You can use domains. Those are lists and rules for the allowed values, and they replace a surprising amount of old validation code.

You can change the screens in Application Designer. But remember that a screen that you've changed a lot won't pick up IBM's new fields by itself. After an upgrade, compare it with the new one.

And with security and conditions, you can make a field read-only, required or hidden. No code at all.

### The beautiful clone

**MARK:** One warning about screens. Maximo lets you clone an application, and it feels wonderful. You have your own copy, and the original is safe.

But your copy is now an orphan. When IBM improves the original, your clone gets nothing. Somebody has to compare them and update it by hand, after every upgrade. So clone only when the difference is big, and it's going to stay.

## Part 4 (245 words, about 1.6 min)

### When it's about people or time

**MARK:** The second step is for rules that belong to a process.

If a person has to decide something, that's a workflow. It moves the record from one person to the next, and it remembers who did what.

If time decides, that's an escalation. A reminder two days before the target date. A status that changes after a week.

**CHALLENGER:** And if the same condition is needed in five places?

**MARK:** Then write it once, store it with a name, and use it five times. In the workflow, on the screen and in the security. When the rule changes, you change it once. If you copied the SQL five times, you'll change four of them.

### The third step

**MARK:** Now you've tried all that, and the rule still doesn't fit. Then write a script.

A script runs at a moment that you choose. When a record is saved. When a field changes. When an action happens. It goes through Maximo's own business rules, so the validation and the security still work.

There's one thing that a script must never do. It must never go behind Maximo's back and update a table directly with SQL. It works. It's quick. And it walks straight past every rule that protects your data.

Give each script one job, and a name that says what the job is. Then somebody can understand it without phoning you.

And scripts aren't free either. Before an upgrade, review them against the new release. The engine that runs them can change.

## Part 5 (163 words, about 1.1 min)

### The top of the ladder

**MARK:** And sometimes, you really need Java. A complicated behaviour, or a scheduled job with heavy work to do. That's allowed. But make it a decision, and not a habit.

Write down why the lower steps weren't enough. Keep the source. And know what you're signing. At each upgrade, you compile it for the new version, you test it, and you deliver it in a customisation archive. Maximo Manage nine point two runs on Java 25, so all of your custom code has to be reviewed, rebuilt and tested before that move.

### Next to the ladder

**MARK:** And there are two things that aren't on the ladder at all. Database triggers. And changing the product's tables outside Database Configuration. Don't do either.

**CHALLENGER:** Our trigger has worked for eight years.

**MARK:** I believe you. It works until the table changes. But Maximo's tools can't see it, so they can't move it, and they can't warn you. It's often the first thing to break, and the last thing that anybody thinks of.

## Part 6 (164 words, about 1.1 min)

### One line

**MARK:** All of this only helps if you write it down. And I mean one line, not a document.

What was asked for. Which step you chose. What it touches. If you went higher, why. And what it'll mean at the next upgrade.

One line for each change. It takes two minutes. And on the first day of your upgrade, when everybody asks, "What did we change?", you open a list. The team next door opens an investigation.

### The same parcel

**MARK:** And there's one more habit. Every change travels in a numbered package. From development, to test, to the users, to production. The same package each time. So what goes live is exactly what you tested.

You know how it goes wrong. It's Friday, somebody phones, and it's only one label on one screen. So you change it directly in production. It takes a minute.

But now production is different from test. And nobody knows. Do that ten times, and your rehearsal is a rehearsal for another system.

## Part 7 (183 words, about 1.2 min)

### The next request

**MARK:** So here's what you can do with the very next request that arrives.

Don't open a tool. Draw the ladder on a piece of paper, and put your finger at the bottom. Does the product already do it? No? Go up one. Can a list do it, or a screen, or a condition? No? Go up one.

Stop at the first yes. And write the line.

If you want to know where you are today, count what's at the top. How many Java classes do you have, and how many have a written reason? That's the bill that's waiting for you.

### Close

**MARK:** The article is on the SCAITECHS website, with the ladder, the tools for each step, and the list for your register.

As for that new field, it turned out that there was a classification that did the job already. It had been there since the first day. Somebody only had to ask the question at the bottom of the ladder.

**NARRATION:** Thanks for watching. The examples were invented. Try every change on a test system first, and check IBM's documentation for your release.
