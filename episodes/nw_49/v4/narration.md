# Attachments: Moving DOCLINKS Into an Archive: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DOCLINKS = "doc links"; DOCINFO = "doc info"; OWNERID = "owner I D"; SQL SERVER = "sequel server". Read at about 150 words a minute.

Spoken words: 1328. Estimated runtime at 150 wpm: 8:51 plus a 20 s end card.

## Part 1 (89 words, about 0.6 min)

### Hook

**NARRATION:** You can back up a Maximo database perfectly, restore it perfectly, and not find a single certificate in it.

The attachments were never inside. The database only knows where they used to live.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll see how to move certificates, photos and drawings into an archive, so that each one can still be found from its pump or its work order. And what to do, honestly, about the ones that are missing.

## Part 2 (201 words, about 1.3 min)

### An attachment is three things

**ADA:** It's tempting to copy the tables first and the folder of files last. Then somebody opens a folder with forty thousand files, and can't say which one belongs to which pump.

So let's look at what an attachment really is. It's three things.

The first is a row in a table called DOCLINKS. One row for each use of a document. It says: this work order uses that document.

The second is a row in DOCINFO. One row for each document. It holds the title, the type, and the stored path, which is the address of the file.

The third is the file itself, in a folder on a server, outside the database.

The weak point is that stored path. It's the address as Maximo knew it, perhaps years ago. Files move house. The database doesn't always get the postcard.

### The number that isn't the number

**ADA:** Here's a trap. DOCLINKS has a column called OWNERID. It looks like the work order number. It isn't.

It's an internal number that your users don't search with. Export only that table, and the numbers they do know lead nowhere.

So add the site and the business number to every link while the old tables are still there. Afterwards, it's archaeology.

## Part 3 (207 words, about 1.4 min)

### Four counts, all correct

**ADA:** Now a simple question. How many attachments do we have?

There are four correct answers. Let me show you with an invented estate, and invented figures.

It has forty thousand links. That's how often documents are used.

Behind them are twenty-six thousand documents, because one manual can be linked to hundreds of assets.

A thousand of those are web addresses. So twenty-five thousand should be real files.

And among the files, only twenty-two thousand different contents. People had uploaded the same manual again and again.

Forty, twenty-six, twenty-five, twenty-two. If the project team counts links and the storage team counts files, they'll never agree, and both will be right. So decide which count you mean, and write it on the report.

Now the part that matters most. Of the twenty-five thousand files, twenty-four thousand three hundred were found. Five hundred were missing. Two hundred were there, but empty.

**CHALLENGER:** Five hundred missing files? Shouldn't we fix that before anyone sees the report?

**ADA:** Look for them, yes. Search the old backups. But don't hide them.

An index line that says "missing at the freeze" is honest evidence. A silent gap looks like a mistake in your archive, and in three years nobody will be able to prove it wasn't.

## Part 4 (241 words, about 1.6 min)

### What the user saw on the screen

**ADA:** This next point is easy to miss, and it has nothing to do with files.

When a planner opened the attachments of a work order, the list often showed more than that work order's own documents. It could also show the documents of its asset, its location or its job plan.

Maximo builds that list with a rule, called a relationship. And somebody may have changed the rule for your system.

So picture an auditor, an invented one, who opens an old inspection in the archive. No certificate. In Maximo, the same work order had always shown one.

Nothing was lost. The certificate was attached to the asset, and the archive looked only at the work order.

The cure is cheap. Export the relationship rules with the data. Then show two lists: documents of this work order, and documents of its asset. Label the second one clearly.

### Translating old addresses

**ADA:** Back to those stored paths. A folder may have moved from a local disk to a shared drive, and both forms can be in the table.

So list how the paths begin, and count each beginning.

Then write a small map. On the left, what the database says. On the right, where that folder really is today. One line for each.

And watch the capital letters. The path in the database may ignore them. A Linux folder does not. If a crowd of files is missing on Linux, compare the capitals before you panic.

## Part 5 (289 words, about 1.9 min)

### Naming the files

**ADA:** In the archive, what do you call each file? You have two choices.

Keep the old folders and names. That's easy to compare with the source. But two files can have the same name, and the same manual is stored many times.

Or name each file by its checksum. A checksum is a code calculated from the content. Change one byte, and the code changes. Every name is unique, and the same content is stored once.

But a folder of codes means nothing to a human being. Without the index, it's useless. So choose it when people will search, not browse.

**CHALLENGER:** If one stored file serves many records, what happens when one of those records has to be deleted?

**ADA:** You've found the trap. You delete that record's link. The file itself goes only when the last link that needs it has reached the end of its retention period. Otherwise, one tidy deletion removes the manual from two hundred other assets.

### Two passes

**ADA:** The article comes with a script that does the copy, and the order of work is worth more than the script.

The first pass copies nothing. It only reports. It tells you which paths it can't translate, which files are missing and which are empty.

You correct the map, and run the report again, until no path is unknown.

Only then comes the second pass. It copies each file, reads the copy again, and compares the checksum.

It never changes, moves or deletes a source file. Give its account read-only rights all the same. Trust is good. Permissions are better.

Then somebody who owns the records signs the list of missing files. That signature is easy to skip, and you'll be glad of it on the day somebody asks.

## Part 6 (135 words, about 0.9 min)

### The mistakes

**ADA:** Three mistakes to avoid.

The first is starting late. Run the report weeks before the freeze, the moment after which nobody changes a record. Find a missing share early, and there's still time to look for an old backup.

The second is treating every exception the same way. A gap in the map needs one more line. An empty file gets recorded as empty. A web address needs somebody to check that it still opens.

And a file that no record uses? Don't delete it because it looks lonely. Ask the owner first.

The third is sharing the folder with everybody. Photos and forms can contain personal data. Serve the files through a viewer, with access by role. Scan old files for malware before you share them, and open old office files with macros off.

## Part 7 (166 words, about 1.1 min)

### Tomorrow morning

**ADA:** Tomorrow morning, do two small things.

Run the first query from the article. It only reads. It counts your links and your documents, for each kind of record, on DB2, Oracle or SQL SERVER.

Don't add up the documents column, by the way. A document used by a work order and by an asset is counted in both rows.

Then pick ten attachments and try to open the real files. Not in Maximo. In the folder, using the stored path.

If all ten open, you have a good start. If three don't, you've just found your project's biggest risk before lunch.

### Close

**ADA:** If you keep one thing, keep this. An archive of attachments isn't a folder of files. It's a list that can prove where every file belongs, and admit which ones are gone.

The article on the SCAITECHS website has the queries, the script and every source.

**NARRATION:** Thanks for watching. Try everything on a copy first, and keep the original files until the owner has signed.
