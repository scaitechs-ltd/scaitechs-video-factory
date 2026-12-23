# Maximo Customisation Inventory: Design of a Read-Only Tool for the 9.2 Upgrade: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1495. Estimated runtime at 150 wpm: 9:58 plus a 20 s end card.

## Part 1 (167 words, about 1.1 min)

### Hook

**NARRATION:** The sheet is empty. No custom triggers in the database. Not one.

The project manager is delighted. He takes a picture of it. The database administrator looks at it a little longer, and then she asks which login was used to run the query.

It was a login that can read tables, and nothing else. So it couldn't see a single trigger. It didn't say so. It just gave an empty list.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. Those two people are invented, and so are the other cases in this film.

Before you move from Maximo 7.6 to Maximo Application Suite 9.2, you need a list of everything that was customised. Today I'll show you the design of a tool that makes that list. And I'll be clear from the start. It's a design. There's nothing to download yet. But you can use its rules this week, with the tools that you already have.

## Part 2 (221 words, about 1.5 min)

### One copy, some questions, one workbook

**MARK:** The idea is simple. You restore a copy of your database. You run a set of small queries that only read. They write plain files. And an Excel workbook turns the files into one catalogue, with a status and a risk score for each item.

Then the tool stops, and people decide. It doesn't convert anything, and it doesn't repair anything. It suggests.

**CHALLENGER:** Why not run it on production? It only reads.

**MARK:** Because some of those queries read very large texts, and your users would like to work today. Use the copy.

"Only reads" is a strict promise here. No inserts, no updates, no temporary tables. Nothing leaves your organisation, and the tool doesn't call home.

### Why plain queries?

**MARK:** You might expect an application, with a nice web page. It was considered, and rejected for the first version.

Think about what's in that list. Business logic. Addresses of other systems. Sometimes a password that somebody left in the wrong field. A security team would be right to say no to uploading that.

But a plain query, a database administrator can read. The article's estimate is about an hour for the review. That's the strongest argument there is.

IBM has its own detection tool as well, for classes and product files. Use both. This design adds the scripts, workflows, screens, integrations, reports and database objects.

## Part 3 (265 words, about 1.8 min)

### Six drawers

**MARK:** Where do you look? The design has 23 categories, but you can think of six drawers.

The first is Java. Custom classes behind objects, fields, services and scheduled tasks. The second is rules. Scripts, conditions, escalations and workflows. The third is screens and security. The fourth is the data model, with the tables and fields that you added. The fifth is integrations and reports.

And the sixth is the one that nobody opens. The database itself. Triggers, views, procedures and indexes, created underneath Maximo.

IBM asks you to disable custom triggers, procedures, views and synonyms before the upgrade, and apply them again afterwards. So finding them isn't extra work. It's a required step.

Here's an invented case. In a test upgrade, a stores report stopped working. The team had checked every application, and found nothing. The report was using a view that somebody had created directly in the database. No Maximo screen showed it, because Maximo didn't know that it existed.

### Test the names first

**MARK:** The article has the tables for each drawer. Some names are confirmed in public documents. Others come from common practice, and they're marked "to confirm". Take that mark seriously, because names can differ between fix packs and add-ons.

So the design starts with a small query that asks a modest question. Do the tables and columns that I need exist here? If one is missing, it writes that in a log, and the queries that depend on it are skipped, and reported.

Skipped and reported. Not skipped and forgotten. An empty sheet should mean that there's nothing. It should never mean that something failed.

## Part 4 (231 words, about 1.5 min)

### Custom, or just unusual?

**MARK:** Now the harder question.

**CHALLENGER:** How do you know that an item is custom? Doesn't it say so?

**MARK:** Sometimes there's a flag. But the design uses three levels of proof.

The first is the name. Classes from the product normally sit in two families. One starts with p s d i, and the other with com dot IBM. IBM also publishes the prefixes of its industry solutions, and you add the names of your own suppliers. It's quick, and it needs nothing extra.

But it has a blind spot. Imagine an escalation that came with the product. Years ago, somebody changed its condition. The name is still perfectly innocent.

So the second level is a comparison. You install a clean Maximo, with the same fix pack and the same add-ons. You run the same queries there. And you compare the fingerprints of each row. Now the escalation comes back with a different word next to it. Changed.

The third level looks at the files on the server, because the database can't show you those.

### Keep the clean copy to yourself

**CHALLENGER:** Can't somebody just publish that clean list for everybody?

**MARK:** It would save a lot of time. But it contains IBM's product information, and sharing it may breach the licence terms. So each organisation builds its own, from its own licensed installation. Whether a list with only the names could be shared is still a question for a lawyer.

## Part 5 (255 words, about 1.7 min)

### A number with its reasons

**MARK:** So now you have a list. Probably a long one. Where do you begin?

Each item gets a score from zero to one hundred. A custom Java class adds forty points, because it has to be compiled again for Java 25, or converted. A database object that Maximo doesn't know adds twenty-five. An integration adds twenty. A report adds ten. If many other things depend on the item, that's ten more. And if nobody uses it, you take fifteen away.

Let's try one. A custom Java class. Forty. It sits behind an integration. Sixty. And a lot depends on it. Seventy.

Those points are proposals, and you can change them. What matters is that the reasons are written next to the number. If somebody shows you a seventy, and can't tell you why, it's not a score. It's a horoscope.

### Four questions, in order

**MARK:** Then the workbook suggests an action. It asks four questions, always in the same order, and it stops at the first yes.

Is it inactive, or unused? Retire it. Does the standard product do this now? Replace it. Is it Java that a script could cover? Convert it. None of these? Keep it.

But the decision column arrives empty. That's on purpose. A person fills it in, with a name and a reason.

And when you refresh the list next month, those decisions must survive. So each item has a fixed key, which is the same in every run. If the key changes, the decision loses its item, and you'll have the same meeting again.

## Part 6 (200 words, about 1.3 min)

### What could go wrong

**MARK:** Some traps are worth knowing, whoever builds your list.

The first is secrets. Connection settings and system properties can hold passwords, keys and tokens. Hide every value whose name suggests one, before it reaches the file. And check the files before you share them, even with the person at the next desk.

The second is links. If the catalogue says that a script belongs to an object, that's solid. But if it found a name inside a piece of text, it's only a clue. Somebody has to check it.

The third is the one from our first scene. On ORACLE and SQL SERVER, the catalogue shows only what your login may see. So ask your database administrator for the right to read definitions. Then compare your numbers with theirs.

**CHALLENGER:** And when will this tool be ready?

**MARK:** I can't give you a date. There's a gate before the first line of code, with checks on contracts, licences and a test system. With that gate included, the plan speaks of about eight to twelve weeks of part-time work, up to the first public version. It would begin with SQL SERVER. ORACLE and DB2 would follow. That's a plan, and not a promise.

## Part 7 (156 words, about 1.0 min)

### Two numbers

**MARK:** You don't have to wait for it.

This week, on a restored copy, count the triggers in your database. Then ask your database administrator to do the same count, with their own login.

If you both get the same number, good. You can trust your list, and carry on with the views.

If you get different numbers, you've learned something much more valuable than a list of triggers.

### Close

**MARK:** The article is on the SCAITECHS website, with the tables, the rules, the scores and the open questions.

And the empty sheet? They ran it again, with the right login. There were eleven triggers. The project manager has deleted his picture.

**NARRATION:** Thanks for watching. The people and the numbers in the scene were invented. This is a specification and not a finished product. IBM and Maximo are trade marks of IBM, and SCAITECHS isn't affiliated with IBM. Test every name on a copy before you rely on it.
