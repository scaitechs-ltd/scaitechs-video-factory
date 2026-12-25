# Move a Document Folder Without Breaking Its Links: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; Robocopy = "robo copy"; SharePoint read as a word; ID = "I D". Read at about 150 words a minute.

Spoken words: 1488. Estimated runtime at 150 wpm: 9:55 plus a 20 s end card.

## Part 1 (100 words, about 0.7 min)
### Hook

**NARRATION:** The old file server will be switched off. So a colleague copies the document folder over the weekend. Every single file arrives.

On Monday, the helpdesk gets the first call. "The manual doesn't open."

**MARK:** I'm Mark, an AI-generated presenter.

The files are fine. The maintenance system is still holding the old address of each one. Like posting letters to a house after everybody has moved.

You'll learn what to check before a move, how to translate the old addresses, and how to prove that each link still opens a file. It's general information, and the sources are in the article.

## Part 2 (196 words, about 1.3 min)
### Do you have this problem?

**MARK:** First, find out whether you have this problem at all. Some systems keep files in the database, or in their own storage, and no user ever sees a path. Others store a full path, or a web address. Ask your supplier which one is yours, and look at twenty records yourself.

### Count the beginnings

**MARK:** If your system stores addresses, export the links, with the number of the record that owns each one. Then list the different beginnings.

You may expect one. You'll probably find more. There's the official folder. There's a second folder, opened when the first was full. There's a drive letter that worked on some computers. There's a supplier's website. And there's a file on somebody's own laptop.

That last one is already broken for everybody else. The move didn't cause it. So count it before you start, or your project will be blamed for it.

**CHALLENGER:** Why spend time on links that are dead already?

**MARK:** Because on Monday morning, nobody will remember that they were. Say you have sixty thousand links, and nine hundred are dead today. Write that number down, and have it accepted. After the move, you compare with nine hundred, and not with zero.

## Part 3 (298 words, about 2.0 min)
### Names that won't fit

**MARK:** Next, look at the names. A name that's fine in one place can be refused in another. Four things cause most of the trouble.

Long paths, when all the folder names plus the file name are over the limit. Characters that the target refuses, such as a colon or a question mark. A space or a dot at the end of a name. And two files whose names differ only in capital letters.

The limits depend on the target. In Windows, the classic maximum is two hundred and sixty characters. Newer versions can allow more, but both the setting and the program must support it. For SharePoint in Microsoft three sixty-five, Microsoft documents four hundred characters for the path, including the file name.

Those values were valid in December 2026. Read the current pages before you plan, because Microsoft changes them. SharePoint also has its own list of characters that it refuses, and it's in the article.

And here's an easy one to miss. A longer address can break a good file. The old beginning may be very short. A site name, a library name and three folders are not. So always calculate the length with the new beginning.

The article has a small function that checks a list of names for all four problems. We tested it on six invented paths. It reported the five bad ones, and accepted the good one. Set the limit and the characters to those of your own target. It counts the whole address, server name included, so it warns you a little early.

### Copy twice

**MARK:** Now the copy itself. Do it twice. Make the first copy while people still work. Then make the old folder read-only, and make a short second copy. That one only has to bring over what changed in between.

## Part 4 (254 words, about 1.7 min)
### A copy tool with strong habits

**MARK:** On Windows, a tool called Robocopy is part of the system, and does this job well. The commands are in the article. We didn't run them, so try them on a test folder first.

Three facts from Microsoft's documentation will save you a long weekend.

By default, it retries one million times, and waits thirty seconds between attempts. So one locked file can stop the copy for a very long time. That's not patience, that's stubbornness. Set a small number of retries, and a short pause.

It has a mirror option. That makes the target the same as the source, so it also deletes files in the target that the source doesn't have. Leave it out, if anything else lives there. But then, files that people delete or rename between the two copies stay in the new folder. So look for the extra files in the second log.

And its exit code is unusual. Any value below eight means that no copy failed. Eight or more means at least one failure. A scheduler that treats one as an error will report a good copy as a bad one.

Our commands copy the data, the attributes and the dates. They don't copy the permissions, so the files take the rights of the new folder. A private file could be open to everybody. So set the new folder's rights before the first copy.

If you're moving to SharePoint, Microsoft offers its own migration tools. They can scan a file share, and report problems before the move.

## Part 5 (266 words, about 1.8 min)
### Why find and replace is dangerous

**MARK:** Now the links. It's tempting to use a simple find and replace. Old folder out, new folder in, home for lunch.

But remember the second folder, the one opened when the first was full? It's called Docs two, and the first one is called Docs. Replace "Docs" with "Library", and Docs two becomes Library two. That folder doesn't exist.

Two rules prevent this. The longest beginning wins. And a beginning must stop at the edge of a folder.

So make a map: a small file with each old beginning, and its new one. The script in the article reads your links, the map and a list of the files in the new place. It changes nothing. It only reports.

### Four answers

**MARK:** Each link gets one of four answers.

"OK": the file is there, so load the new address.

"Capitals differ": it's the same name, with other capital letters. That's harmless on a normal Windows share, but correct it, to be safe.

"File not found": the address was translated, but the file is missing. Search the old folder and the backups.

And "not in map": no line fits this beginning. Add a line, or accept the link as already broken.

We tried it with seven invented links. Four were OK, and each of the other three answers came up once. So three records needed a second look, and we knew it before anybody called the helpdesk.

If your new address is a web address, a space may be written as a code. Write the file list and the links in the same form, or good links will look broken.

## Part 6 (210 words, about 1.4 min)
### Load, then test as a normal person

**MARK:** Now put the new addresses into the system. Use the import, the interface or the tool that your supplier supports. Don't update the tables directly, unless the supplier confirms in writing that you may.

Before you load, export the old links with their record numbers, and keep that file. It's your way back. Load twenty links, and open all twenty as a normal user. Then load the rest, and compare the number of changed records with the report.

**CHALLENGER:** Is it really necessary to test as a normal user? The administrator can open everything.

**MARK:** That's exactly the problem. In one invented case, every test passed. The next morning, most engineers saw "access denied". The tests had used an administrator account, and the new folder had no rights for the engineers' group.

So their new rule is to test with three people. One office user, one engineer on a phone, and one contractor.

### Quiet, not gone

**MARK:** Keep the old folder read-only for some weeks. If somebody still opens files there, you've found a forgotten link: a report, a spreadsheet, or a shortcut on a desktop.

Then remove the access before you remove the files. If nobody calls for two weeks, you can switch it off, provided that your backup and your retention rules allow it.

## Part 7 (164 words, about 1.1 min)
### Make the next move easier

**MARK:** There will be a next move. So if the system has a setting for the base folder, store the path without the server name. Use a neutral name for the server, never the name of one machine. Give each document its own ID, and let the link use that ID where the system can. Stop links to personal drives on the day they're created. And run the link report every month, not only before a move.

Tomorrow, do one small thing. Export your links, count the different beginnings, and open twenty of them. Write down how many are dead today.

### Close

**MARK:** A move isn't finished when the files arrive. It's finished when somebody in a plant room taps the link, and the manual opens.

The survey, the map and the link script are in the article on the SCAITECHS website.

**NARRATION:** The folders, links and cases were invented. Try the commands and scripts on a test folder, and on your own release, before the real weekend.
