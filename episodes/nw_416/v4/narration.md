# Is the File Complete? Prove It Before You Load: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SHA = "shah"; ZIP as the word "zip"; CSV = "C S V"; FTP = "F T P"; MD5 = "M D five". Read at about 150 words a minute.

Spoken words: 1484. Estimated runtime at 150 wpm: 9:54 plus a 20 s end card.

## Part 1 (107 words, about 0.7 min)

### Hook

**NARRATION:** At two in the morning, a job picks up a file. The sender is still writing it. The job reads what's there, finds good rows, and ends with a green light.

At breakfast, a tenth of the maintenance jobs is missing.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

Half a file can look exactly like a whole one. So you'll learn how a sender can publish a file only when it's finished. You'll see how one tiny extra file proves that nothing is missing. And you'll learn how to refuse a file that you've already loaded.

## Part 2 (221 words, about 1.5 min)

### Four ways to hurt a file

**MARK:** We took an invented export with ten thousand job records, and damaged it in four ways. Then we ran a structure check on each copy. That check counts the fields in every record.

First, we cut the file at the end of a line. Nine thousand records were left. The structure check found no problem.

Then we cut it in the middle of a value. Seven thousand six hundred and ninety-five records. No problem, it said. The cut had fallen inside the last field, so all the fields were there. The last one was only shorter.

Then we changed a single digit. And finally, we changed the line endings. No problem. No problem.

Before you're angry with the check, it did its job. Every record that arrived had the right number of fields.

The real lesson is this. A check that looks only at the file can't know what should have been in it. The sender has to tell you.

The size of the file finds three of those four cases. For the changed digit, the size is the same, so you need something sharper. We'll get there.

And please notice how quiet all of this is. Four damaged files, and not one error message. If the structure check is your only guard, every one of them goes into the database.

## Part 3 (243 words, about 1.6 min)

### Publish it when it's finished

**MARK:** The first protection is a habit, and it belongs to the sender. Write the file under a temporary name. Give it the real name only at the end. The receiver looks only for real names, so it never sees the unfinished one.

Keep the temporary file in the same place as the final one. A rename inside one folder is normally a single, quick action. A move to another disk or another server is really a copy, and then somebody can meet half a file again.

**CHALLENGER:** Couldn't we just wait until the file stops growing?

**MARK:** Some teams do, and it's better than nothing. But think of a transfer that hangs. Its size doesn't change either. It isn't finished. It's stuck. From the outside, those two look the same.

### A note from the sender

**MARK:** So here's the better signal. The sender writes a second, very small file, called a manifest. And it arrives last. When the manifest is there, the receiver may start.

Four facts are enough. The name says which delivery this is. The size in bytes is a quick test for a cut file. The number of records says whether the export itself was complete. And the checksum says whether every byte arrived unchanged.

If one delivery has several files, put them all in one manifest. Then a missing file is as easy to see as a damaged one. And let the sender write the manifest with a temporary name too, for the same reason as before.

## Part 4 (226 words, about 1.5 min)

### What a checksum proves, and what it doesn't

**MARK:** A checksum sounds like mathematics, and it is. But you don't have to do any of it. The common method, called SHA two fifty-six, turns a file of any size into sixty-four characters. Change one byte, and the result changes completely. So our single wrong digit had nowhere to hide. Same size, same number of records, but a different checksum.

The tools are already on your computer, in Windows and in Linux. One small trap. Windows PowerShell writes the result in capitals, and the Linux command uses small letters. It means the same, but a program sees two different texts. So change both to small letters before you compare.

Now two limits, and they matter.

First, a checksum proves that you have the same file as the sender. It doesn't prove that the file is complete. If the export forgot one site, the checksum of that incomplete file is still correct. That's why the record count has to come from a query on the source, and not from counting the exported file.

Second, a checksum isn't a signature. If a person can change the file, they can also write a new manifest. If you must prove who sent the data, use a protected transfer and a digital signature, and ask your security team. And don't choose the old methods, MD5 or SHA one, for that purpose.

## Part 5 (346 words, about 2.3 min)

### Wait, reject, or skip

**MARK:** Then the receiver decides, and it should decide by rule, not by mood.

If there's no manifest yet, wait. Try again later, and raise an alarm after an agreed time.

If the size or the checksum is different, reject the file. Move it to a separate folder, keep it, and tell the sender the exact reason. "It didn't work" is not an exact reason.

If you've loaded the same content before, skip it. Write that in the log, and do nothing else.

Otherwise, accept. And even then, the load still compares its own record count with the manifest. After that, you compare the totals in the target with the source.

The article has code for these rules. It checks the size first, because that takes almost no time, and only then the checksum. And it reads a large file in small blocks, so the memory doesn't fill up.

### The month that counted twice

**MARK:** Why do we need that "skip"? Here's an invented cost report. One month shows exactly double the normal contractor cost.

Somebody had asked the sender a question about the invoices. So the sender, trying to be helpful, delivered the file again, under a new name. The load checked only the name. New name, new costs.

Now it checks the content. Keep one row for each accepted file, with a unique rule on the checksum. A second copy is refused, even if the program forgets to ask. But mark the row as loaded only when the load has ended correctly, and skip only the marked files. Otherwise, after a failed load, the next attempt is skipped, and the data is missing.

**CHALLENGER:** What if two different days really produce the same file?

**MARK:** Fair point, and it can happen. A quiet day may give you only the header line, and two such files are identical. So if that's possible, put the business date into the unique rule as well.

A corrected file is a different matter. Same date, new checksum. Agree with the sender whether it replaces the first one, or adds to it, and put that word into the manifest.

## Part 6 (172 words, about 1.1 min)

### When the file is large

**MARK:** Large files need a few more manners.

Don't check them in Excel. A worksheet holds one million, forty-eight thousand, five hundred and seventy-six rows. A longer file is cut on the screen. And if somebody saves it, the rest is lost.

Compress before the transfer, and calculate the checksum of the file that you really transfer. But keep the checksum of the CSV file too. If somebody creates the ZIP file again, its checksum can change, although the content is the same.

If you split a file, split it between records, and not between lines. A note can contain a line break. Every part needs the header, its own record count, and a place in the manifest.

And transfer in binary mode. The text mode of old FTP programs can change the line endings. In our test, that removed ten thousand and one bytes, and changed no value at all. The size check rejected the file anyway. Good. That's its job, and now you know that somebody's transfer settings need a look.

## Part 7 (169 words, about 1.1 min)

### Tomorrow morning

**MARK:** Tomorrow morning, think of the one file whose failure costs you a whole morning. You know which one. Start with that one, and leave the others for later.

Call its sender, and agree on two things. A temporary name while the file is being written. And a small manifest that arrives last, with a record count from the source system.

It's a short conversation, and it replaces many long ones. If that works for a month, add the checksum, and the list of files you've already accepted.

And keep each original file unchanged, for a period that you both agree.

### Close

**MARK:** Don't ask a file whether it's complete. It'll always say yes. Ask the sender, and then compare.

The article on the SCAITECHS website has a manifest you can copy, the commands, the receiving code and a checklist.

**NARRATION:** Thanks for watching. The file and the cases were invented. The code was tested on a small file, not on a live maintenance system, so test it on your own release first.
