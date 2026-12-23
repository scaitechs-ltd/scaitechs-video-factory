# Find the Maximo 7.6 Customisations Nobody Documented: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1563. Estimated runtime at 150 wpm: 10:25 plus a 20 s end card.

## Part 1 (128 words, about 0.9 min)

### Hook

**NARRATION:** Every work order in the building stops saving at ten past nine.

Nobody has changed anything important. Yesterday, the team removed one small script. It had no owner. It had no description. They'd asked everybody, and nobody knew what it was for.

It turns out that another script knew.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. That team is invented, and luckily for them, it was only a rehearsal.

If you're moving Maximo 7.6 to Maximo Application Suite 9.2, you can't plan around custom code that you don't know about. So today we go looking for it. In the files, in the tables, in the database, and finally in the place that people forget. Other people's heads.

## Part 2 (186 words, about 1.2 min)

### The documents are not lying, they're just old

**MARK:** A system that has lived for ten years is full of small decisions. A class that fixed one problem. A script that was written in a hurry, the night before a go-live. A trigger that feeds another system. And the people who did it have moved on.

So where do you start? Most people open the old specifications. I understand why. They look official.

But a document tells you why something was built. It doesn't tell you what's running today. For that, you ask the system itself.

And you ask in a way that you can repeat. Collect everything. Put it into one list. Add an owner, the evidence that it's used, and what it depends on. Review the list with people. Then run the whole thing again before every rehearsal, because somebody will have changed something.

**CHALLENGER:** We froze all changes in October.

**MARK:** Good. Then the second run will be very short. Run it anyway.

Use production, or a fresh copy of it. And on the same day, write down the exact version, the interim fixes and the add-ons. You'll need them in about two minutes.

## Part 3 (252 words, about 1.7 min)

### Two folders, side by side

**MARK:** The first place to look is the server.

IBM has a detection tool for this. Its guide describes a script that reads the installation and writes an Excel workbook, with the extended classes and a percentage of customisation. It's a good first pass for the Java part. But ask IBM for its current name and where to get it. And the guide doesn't say that it finds web pages or database triggers, so don't expect it to.

The second method is simpler to explain. Install a clean Maximo, at exactly the same level as yours. Then put the two folders side by side, and compare every file.

You don't compare by name. You compare by hash. That's a short code calculated from the content, and it changes when the content changes.

You'll get three groups. Files that you added. Extra libraries, often from an integration. And the group that deserves your best person. Product files with the same name, and different content.

Those are the hardest to spot, and the easiest to lose. Somebody edited a file that belongs to IBM. Later, a fix pack may have overwritten half of the edit. So read each one against the original, and write down exactly what changed, and why.

### The morning with four hundred surprises

**MARK:** And here's how people lose a day. They compare, and they find hundreds of differences. Panic.

Then somebody notices that the clean copy is missing one interim fix. One missing fix can produce hundreds of false differences. That's why you wrote down the levels first.

## Part 4 (248 words, about 1.7 min)

### Ask the tables

**MARK:** Now the second place. Maximo keeps notes about itself.

When somebody attaches a custom class to an object, a field, a service or a scheduled task, the name of that class is stored in a table. IBM's own classes live in two families of names. One starts with p s d i, and the other with com dot IBM. So you ask a very simple question. Which names don't belong to the family?

The article has the queries, ready to adapt. Confirm the table names on your own system before you run them. And read the results with your own eyes, because some add-ons use other names, and they're perfectly legitimate guests.

There's a second query for conditions, and for the custom actions behind workflows and escalations.

And the automation scripts are the easy ones, because the database holds them completely. You list each script with its launch points. That's the thing that tells Maximo when to run it. So every line says what runs, where, and when.

### Three things the queries miss

**MARK:** But the queries don't see everything.

They miss the objects and fields that your own people created. You find those with a flag in the configuration tables.

They miss the escalations, the domains, the relationships and the active workflows. List them too.

And they miss changes to the screens. For those, you export the screen definitions, and compare them with the clean copy. Look for custom classes in there as well, because that's the only place where they're written down.

## Part 5 (291 words, about 1.9 min)

### Below Maximo, and above it

**MARK:** The third place is where Maximo itself can't see.

Some customisation lives directly in the database. Triggers, procedures, synonyms and views. Somebody created them with a database tool, and never told the application. Maximo has no idea that they're there.

IBM's migration guide asks you to switch these off before the upgrade, and put them back afterwards. You can't switch off something that you haven't found. So you ask the database for its own catalogue, and compare it with a clean database, at the same level.

Views are interesting. If there's a view that Maximo doesn't know, it usually belongs to a report, an extract or an integration. So behind that view, there's a person who will phone you.

And above Maximo, there are the web pages, and the file that configures them. If somebody hid logic in there, it has to be applied again by hand.

### When the source is gone

**MARK:** Then comes the uncomfortable moment. You find a class on the server, and nobody has the source code.

You can turn a compiled class back into readable code. It's called decompiling. But first, a question that isn't technical. Who owns it?

**CHALLENGER:** It's on our server. So it's ours.

**MARK:** Not necessarily. IBM's classes and other suppliers' add-ons are covered by their licences. Decompile only what belongs to your organisation, or what you have written permission to analyse. If you're not sure, ask the supplier.

If it is yours, treat the result as a clue, and not as the answer. Write down in plain words what it does. Then write tests on Maximo 7.6 that record how it really behaves, including the odd cases. Only then do you write clean source.

The code that you recovered, you'll probably throw away. The tests, you'll keep for years.

## Part 6 (303 words, about 2.0 min)

### A list that writes itself

**MARK:** Now you have hundreds of lines. Where do you put them?

If you type them into a spreadsheet, it'll be wrong within weeks. So let the queries fill in the technical columns. What it is, its name, where it runs. People type only three things. What it's for, who owns it, and what we decided.

And every line has one owner. Not a department. A person who can say whether it's still needed.

You also need the column that our invented team didn't have. What does it depend on, and what depends on it? Their catalogue had no place for that. So they retired a script that another script was calling, and the work orders stopped saving. Now they check that column before they retire anything.

### The question that nobody asks

**MARK:** And that brings us to the last place. People.

The data tells you what runs. It can't tell you whether anybody cares. So collect the evidence first. When did it last run? How many records did it change? Then sit down with the people who do the work.

Don't show them a list of classes. Show them the screen, and what the customisation does there. And then ask: "If this disappeared tomorrow, what would you do?"

One person says, "We'd phone the supplier." Another says, "Nothing. We stopped using that form." Those two answers are worth more than any statistic.

Now you can sort. If it's used, and somebody wants it, keep it and rehearse it first. If it's used, and nobody claims it, find the owner before you decide. It's often an integration.

If it's rare, but somebody confirms it, be careful. Rare can mean once a year. The year end, an audit, an inspection.

And if it's rare and unclaimed, switch it off in a rehearsal first. Then listen. If it stays quiet, retire it.

## Part 7 (155 words, about 1.0 min)

### Start with one hour

**MARK:** You don't have to do all of this on Monday. Take one hour.

Write down the exact levels of production. Then list your automation scripts, with their launch points. It's the easiest query, and it's in the article.

Then count how many of them have a description. And how many have a name next to them that still works in your company.

That number is where your upgrade really starts.

### Close

**MARK:** The article is on the SCAITECHS website, with the queries, the catalogue and the checklist. A second article takes over from here, and helps you decide what to keep and what to let go.

And if you find a small script that nobody knows, with no owner and no description, be polite to it. Ask the other scripts first.

**NARRATION:** Thanks for watching. The team and its script were invented. Test every query on a copy, and check your licences before you analyse anybody else's code.
