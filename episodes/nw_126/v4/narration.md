# Decommissioning Maximo Without Losing Access to Its Data: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1639. Estimated runtime at 150 wpm: 10:56 plus a 20 s end card.

## Part 1 (132 words, about 0.9 min)

### Hook

**NARRATION:** An auditor is looking at an old work order. There's a date, there's an asset, and there's a status. Four letters.

She turns the screen around, and asks what they mean.

Six people look at the four letters. Nobody knows. The system that knew was switched off in the spring. And the man who invented that status has a boat now, and doesn't answer.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The auditor, the letters and the boat are invented. We'll mention MRI Evolution, and MRI Software isn't affiliated with SCAITECHS.

They'd kept every row of data. What they'd lost was the meaning. So today, we're going to switch off an old Maximo properly. The cost stops, and the answers stay.

## Part 2 (171 words, about 1.1 min)

### The most expensive empty room

**MARK:** You've moved to the new system. The two of them ran side by side for a while. And now Maximo has no users. But the servers are still on. Somebody is still patching them. The support contract still sends its invoice.

It's like paying rent on a flat, because there's a box of photographs in it.

And there's a date to think about. For Maximo Asset Management 7.6.1, IBM ended regular base support on the thirtieth of September, 2025. After that, there was one year of paid Extended Support, and that has ended too. Eligible customers can still pay for Sustained Support, until the thirtieth of September, 2030.

So every extra month costs money, and it's outside the normal support window.

**CHALLENGER:** Then let's delete it, and be done with it.

**MARK:** Not so fast. Switching off isn't deleting. Engineers, auditors, finance and lawyers will still have questions. And some of those records must be kept for a set time. You want to lose the application. You don't want to lose the photographs.

## Part 3 (271 words, about 1.8 min)

### Where the meaning lives

**MARK:** Here's the thing that caught our invented team. A lot of what your data means isn't in the data.

Maximo knows that this field takes its values from a list. It knows that a status on the screen has another, internal value behind it. It knows how a work order joins to an asset. And the screen puts every field in its place. Switch off the application, and all of that goes quiet.

So you need a dictionary. And there's good news. You don't have to write it. Maximo describes itself, in its own tables. The objects, the fields, the relationships, the lists of values and the synonyms are all in there. You let it write its own dictionary, before you say goodbye.

The article names the tables, and gives you the export in six steps. You list the tables that you're keeping. You describe their columns, and the joins that people will need. And you export every list of values that's in use.

Then you count the rows in each file, and calculate a checksum. That's a short code which shows whether a file has changed. And you compare the counts with the source.

Keep the dictionary next to the files, in something simple that will still open in years.

### Talk to the people, too

**MARK:** But some things aren't in any table. Why did somebody reuse that field in the second year? What was that extra status really for?

There's usually a person who knows. Interview them now, before they move on. Bring biscuits.

**CHALLENGER:** Can't they just send us an email about it?

**MARK:** They can. But write it in the dictionary, or it's lost again.

## Part 4 (300 words, about 2.0 min)

### Three ways to keep it

**MARK:** So where does the data live, after the application has gone? You've got three choices.

The first is a read-only database. You keep the same database, and you take away the right to change anything. SQL SERVER, ORACLE and DB2 each have their own way of doing it. The queries and the reports carry on as before. But you still have a server to run, patch and back up, and a database licence.

The second is a snapshot. You take a final backup, and you put it away. If somebody asks, you restore it, you answer, and you take the server down again. It costs little while it sleeps. But every question takes longer. It needs a skilled person, and a database engine that can still read it, years from now.

The third is open files. You export each table to a plain format, such as CSV, or Parquet, which is an open-source format that many tools can read. There's no database engine to license. But it takes effort to build, and to check.

**CHALLENGER:** So which one do most people choose?

**MARK:** Many choose two. A read-only database at first, while there are lots of questions. Then open files, when the phone stops ringing.

### Two questions for IBM

**MARK:** Before you choose, there are two licence questions. Please ask IBM, because I can't answer them for you, and this isn't legal advice.

If your database came with Maximo, does its licence still cover you, once Maximo is retired? IBM supplied DB2 for Maximo with a restricted licence. So check the edition.

And IBM's published licensing information says that technical ways of reaching Maximo data, outside its own screens, require a Maximo entitlement. Does that apply to a read-only copy, when no application is running? It depends on your agreement. Ask, and keep the answer in writing.

## Part 5 (198 words, about 1.3 min)

### A small window

**MARK:** Few people will ever open a Parquet file for fun. So give them a small viewer. A few reports, or a simple web page with a search box.

Don't rebuild Maximo. Copy only the few screens that people really know. The history of an asset. The details of a work order. The purchase order, with its receipts and invoices. And the tree of locations, because people often need that first, to understand anything else.

The viewer runs no Maximo code. But put it into your licence question to IBM all the same.

### The pictures and the papers

**MARK:** And then there are the attachments. The certificates, the photographs, the scanned forms. They don't live in the database. Maximo keeps only the path to each file. And those paths often point to servers that won't exist after the switch-off.

So copy the files to managed storage. Then build an index. Which record owns this file, what's its title, where was it, and where is it now?

And check it in both directions. Every line in the index has a file. And every file has a line. Then let people open them only through the viewer, with access by role, and a log of every visit.

## Part 6 (412 words, about 2.7 min)

### Three duties that stay

**MARK:** When the application has gone, three duties remain.

The first is audit. Log who looked at what, and when. And sometimes, read the log.

The second is a legal hold. If a record may matter for a claim, a dispute or an investigation, nobody deletes it until the hold is released. It needs an owner, a scope and a review date. And it covers only those records, not the whole archive.

And the third is retention. The storage limitation principle in UK GDPR says that you can't keep personal data longer than you need it. The ICO, the UK regulator, expects a documented period for each category, and a review at the end. Then the data is erased, or made anonymous.

**CHALLENGER:** Can't we just keep all of it, in case?

**MARK:** "Just in case" isn't a reason. What applies to your own records is for your data protection lead, and your lawyers. But you can make their work easier. If your files are divided by category and by year, then deleting means removing some files. In a database, you remove the rows, and then wait for the old backups to expire. And at the very end, the last backups go too, in a way that nobody can read them again. And you keep a record of what was destroyed.

### Six gates before the switch

**MARK:** So, are you ready to turn it off? There are six gates. Each one has evidence, and a person who signs.

You need final backups of the database and the attachments, taken after the application has stopped, in two separate places. You need the meaning written down. You need the attachments checked. And you need the retention periods and the legal holds agreed, and a final signature, but only after real people have tested every way in.

And two gates catch people out.

One is the restore. A backup that was verified isn't a backup that was tested. On SQL SERVER, the verify command checks that the backup is complete and readable. It doesn't check the structure of the data inside. So restore it for real, and run your queries on it.

The other is encryption. Maximo encrypts some fields, and IBM states that one of its two types can't be decrypted. Those are mostly passwords and keys, and you shouldn't keep them anyway. But make sure that nothing useful is hiding in there.

Then four people sign. The business owner, the data protection lead, IT security, and the person who manages the licences.

## Part 7 (155 words, about 1.0 min)

### One screen, one question

**MARK:** This week, try something small. Open the list of work order statuses in your Maximo. For each one, ask what it means, and who invented it.

If somebody can answer, write it down. If nobody can, you've found it while Maximo is still running. That's the cheap moment.

And put the switch-off into the migration plan now, and not after it.

### Close

**MARK:** The article is on the SCAITECHS website, with the tables, the export steps and the six gates.

And our auditor? The team went back to the final backup, restored it, and found the missing list of values. The four letters meant "waiting for access". That was all. Somebody hadn't had the key.

It took two days to find out. In a dictionary, it's one line.

**NARRATION:** Thanks for watching. The auditor and her four letters were invented. Confirm your licences with IBM, and your retention periods with your own advisers, before you switch anything off.
