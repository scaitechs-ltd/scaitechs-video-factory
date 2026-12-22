# Custom Tables, Views, Triggers and Procedures in the Maximo Database: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1492. Estimated runtime at 150 wpm: 9:57 plus a 20 s end card.

## Part 1 (103 words, about 0.7 min)

### Hook

**NARRATION:** Before you upgrade to Maximo Application Suite, IBM's migration guide asks you to disable your custom triggers, procedures, views and synonyms. Afterwards, you apply them again. The upgrade won't create them for you, and it won't remove them.

Fair enough. But how do you switch off something you don't know you have?

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll see how to find the logic that lives only in the database, how to choose what each piece becomes, and how to get it through the upgrade without a rule quietly disappearing.

## Part 2 (375 words, about 2.5 min)

### The rule no screen can show you

**MARK:** Maximo keeps its business rules in the application. You can open a screen and see them.

But a database accepts code of its own. One year somebody adds a trigger to stamp a date. Another year, a view for a report. It works, so nobody writes it down. Good code is dangerous like that. Bad code at least gets talked about.

There are four kinds to look for, and each one has its own way of hurting you.

A table holds data. If it's outside Maximo, no Maximo process checks it or archives it.

A view is a stored question, usually behind a report. Change a column, and the report breaks.

A trigger is a rule that fires on every write to a table. When it's missing, nothing complains. The rule just stops.

And a procedure is a stored job, often run at night. It can change records without any of Maximo's own checks.

### Registered or unknown

**MARK:** The first question for each object is simple. Does Maximo know about it?

If somebody created it through Database Configuration, it's registered. Maximo holds its description, and manages it when the configuration changes.

If somebody created it straight in the database, it's unknown. No screen shows it, and nobody in Maximo is protecting it.

The article has discovery scripts for DB2, for ORACLE and for SQL SERVER. They compare the database's own catalogue with Maximo's tables, and list what doesn't match. They change nothing. They were tested on empty stand-in tables, not on a real Maximo database, so run them on a restored copy first.

**CHALLENGER:** So everything on that list is ours?

**MARK:** No, and this matters. Maximo has triggers of its own. On some databases they maintain a column called row stamp, which Maximo uses to notice that a record has changed. Those can appear on your list too.

So run the same script on a clean installation at the same level. Whatever appears in both belongs to the product. Take it off the list, and keep your hands off it.

And be suspicious of an empty result. On ORACLE and SQL SERVER, you only see what your login is allowed to see. An empty list may mean a clean database. It may also mean you were looking through a keyhole.

## Part 3 (255 words, about 1.7 min)

### Sixty-four suspects

**MARK:** Let's put numbers on it, with an invented team. Their scripts report sixty-four objects. Twenty-six triggers, eighteen tables, twelve views and eight procedures.

The room goes quiet. Then they compare with a clean system. Twelve of the triggers and eight of the tables turn out to be standard product. That leaves forty-four.

For each one, they write a single line. What it does, in plain words. What calls it. And who'd notice if it disappeared.

That last question is the useful one. To answer it, they look at reports, scheduled tasks and integration jobs. They also search the source text, because the database's list of dependencies misses names that are put together while the code is running.

And they look for signs of life. A date column, a job history, a counter. If a table was last touched nine years ago, that's a clue.

### Four destinations

**MARK:** Then each object gets one of four destinations.

Nineteen have no caller and no owner, so they're retired. The team keeps the source text, exports the data, and tries it in a rehearsal first.

Twelve hold a rule about Maximo records. Those move into Maximo.

Five are tables or views that a Maximo screen really uses. Those get registered, so Maximo manages them.

And eight stay in the database, in a schema of their own. A schema is a separate area with its own owner. Those are mostly for reports, and for staging, where data waits before it's loaded.

Nineteen, twelve, five and eight. Forty-four, and every one has a home.

## Part 4 (227 words, about 1.5 min)

### Replace the purpose

**MARK:** The twelve that move into Maximo need a word of warning. Don't translate the code. Ask what it was for.

A trigger that keeps a history of changes? Maximo has electronic audit records. A trigger that feeds another system? That's a publish channel. A nightly job that changes a status? Look at an escalation, which is Maximo's way of acting on records on a schedule, or a scheduled script.

And a trigger that fills in a field usually becomes a script that runs on save.

Our invented team has one of those. When an asset is decommissioned, a trigger writes the date. It becomes a short automation script. The script checks that the status has really changed, and that the date is still empty. Then it fills it in.

It also looks at Maximo's internal status instead of the word on the screen. So it still works on the site that prefers to call it "scrapped".

**CHALLENGER:** So the script does exactly what the trigger did?

**MARK:** Almost, and the "almost" catches people. A trigger fires on every write, whoever does the writing. A script runs only when Maximo saves the record.

So if some other program writes directly to that table, your rule stops for that program. No error, no message, just dates that aren't there. Move the program to a proper interface first. Then retire the trigger.

## Part 5 (177 words, about 1.2 min)

### Through the upgrade

**MARK:** Now the upgrade itself. Six steps, and you practise them on a copy.

Save the source and the access rights of every custom object. Disable or drop them. Run the upgrade. Apply only the approved ones again. Check that they're valid. Then test the business rule itself.

That last step is the one that proves something. An object can be valid and still be wrong. The upgrade changes table columns, so a view may run perfectly and return a different total. Compare the row counts and the totals of each report view, before and after.

The databases differ here. ORACLE and SQL SERVER let you disable one trigger, and enable it again later. In DB2 for Linux, Unix and Windows, you can't. You drop the trigger, and create it again from your saved source.

So on DB2, the saved source isn't paperwork. It's the only way back. A tool called D B two look writes it to a file for you.

These commands change the database. Keep them on a copy until the full rehearsal has passed.

## Part 6 (202 words, about 1.3 min)

### Three mistakes

**MARK:** Three mistakes I'd like you to skip.

The first is one command that disables every trigger. It's quick, and it can take the product's own triggers with it. When a row stamp trigger is missing, Maximo's Integrity Checker reports an error. Work from your approved list, name by name.

The second is leaving your own objects in Maximo's schema. Give them a separate one. Its owner may look at Maximo's tables, and never change them. Keep each create statement in version control, with a drop script beside it. And name the columns in every view. "Select star" means something new each time a column is added.

The third is asking about the platform too late. If your database will run inside the cluster, or as a managed service, find out early who's allowed to create objects there. That answer can choose the destination for you.

**CHALLENGER:** And how do we stop this list growing back?

**MARK:** With dull rules. Only the database administrator creates objects in the Maximo schema. Everything of yours has a clear prefix. Nothing exists without a file and an owner. And the discovery script runs every quarter, so a new arrival is three months old at most, not nine years.

## Part 7 (153 words, about 1.0 min)

### Tomorrow morning

**MARK:** Tomorrow morning, ask your database administrator for two things: a restored copy, and the right to read definitions.

Run the discovery script on the copy. Then run it on a clean installation, and take out what appears in both.

From what's left, take the triggers first. They're the ones that go missing without a sound. For each, write that one line: what it does, what calls it, and who'd notice.

If you get to the end of the list and nobody would notice any of them, congratulations. That's the cheapest part of your upgrade.

### Close

**MARK:** The three discovery scripts and the example script are in the article on the SCAITECHS website.

The code in your database has been working quietly for years. Give it an hour of your attention before the upgrade does.

**NARRATION:** Thanks for watching. The team and its numbers were invented. Test everything outside production, and check IBM's documentation for your release.
