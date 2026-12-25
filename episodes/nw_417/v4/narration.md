# Why the Row Counts Disagree: Commas, Quotes and Line Breaks in CSV Files: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CSV = "C S V"; JSON = "Jason"; UTF = "U T F"; SQL SERVER = "sequel server"; ETL = "E T L". Read at about 150 words a minute.

Spoken words: 1449. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (95 words, about 0.6 min)

### Hook

**NARRATION:** The sender says six jobs. You open the file, count the lines, take away the header, and get seven. So you start looking for the seventh job.

You won't find it. It doesn't exist. Somebody pressed Enter in the middle of a note.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice. You'll find the sources in the article.

You'll learn why a line isn't a record, and how one small quote mark can swallow whole jobs without an error. You'll also learn how to stop such a file before anybody loads it.

## Part 2 (209 words, about 1.4 min)

### A very simple format, until people type

**MEI:** A CSV file is plain text. Commas separate the fields, and line breaks separate the records. It's a lovely, simple idea.

Then real life arrives. A help desk operator types, "Door four, handle loose." With a comma. Another one describes a heater, presses Enter, and writes, "No heat on floor two." Now the text itself contains the same signs that the format uses.

The usual answer is the double quote. If a field contains a comma, a line break or a quote, it goes between double quotes. And if there's a quote inside that field, you write it twice. That's the whole convention, and there's a public description of it.

### Eight lines, six records

**MEI:** Our example is invented, and it follows every rule. It has eight lines, one header, and six jobs. The note about the heater fills two lines.

So eight lines minus one header makes seven, and seven is wrong. The file is fine. The counting isn't. And you can lose a good hour looking for a job that nobody ever reported.

That's why I'd like you to use one word carefully, in every control total. Record. Ask the sender how the number was produced. A count from the database is good. A count of lines in a text editor isn't.

## Part 3 (256 words, about 1.7 min)

### Four small errors

**MEI:** The dangerous files are the ones where a rule is broken only once. So we took the example, and broke it in four ways. Then we read each version with Python's normal CSV reader, which is quite tolerant.

First, we removed the quotes around the comma. That row now has five fields instead of four, and the values move to the right. You see it, if you count the fields.

Second, we removed the quotes around the line break. One job became two short rows. Again, you see it if you count.

Third, a valve. The note says, "Replace three-quarter inch valve", with an inch mark. That mark is a double quote, and we didn't write it twice. No error. But the mark moved to the end of the text. Nobody will notice, until a person orders a part from that description.

### The quote that ate two jobs

**MEI:** The fourth one is my favourite, in a slightly terrible way. We removed one closing quote, near the end of the file.

The reader did exactly what it was told. It looked for the closing quote, and took everything on the way. So the note about the valve now contained two complete jobs. A lamp that was out, a blocked gutter, and their numbers and sites as well.

The file still had eight lines. The reader returned four records instead of six. And it raised no error. There were only two signs. The count was lower, and one record had three fields instead of four. If nobody looks at those two numbers, nobody knows.

## Part 4 (256 words, about 1.7 min)

### Strict, please

**MEI:** So what helps? Two things, and they're both small.

The first is strict mode. Many readers are tolerant by design, because they want to help you. That's kind, and here it's not what you need. In strict mode, a wrong quote stops the reading. If your tool has such a switch, use it.

The second is counting fields. Every record must have as many fields as the header.

The article has a short Python script that does both. For the good file, it reports eight lines and six records. For the file with the missing quote, it stops, and tells you that the problem starts on line six. That's where the valve job begins, so you start your repair in the right place.

It also ends with a signal that a scheduled job can understand. So a bad file can stop the load at night, without a person watching. It reports an empty file too, and a blank line at the end. And if your file isn't in UTF eight, tell the script the real encoding.

**CHALLENGER:** If the script finds no problem, can I load the file?

**MEI:** Not yet. The structure can be perfect, and the content can still be wrong. Swap the site and the description in one row. The row still has four fields, so the script is happy.

You need four checks together. The structure. The number of records, compared with the sender's number. The header, with the agreed names in the agreed order. And the content, so codes, dates and mandatory fields.

## Part 5 (273 words, about 1.8 min)

### Repair the export, not the file

**MEI:** Now you've found a bad file. It's very tempting to open it, add the missing quote, and go home. That solves today. Tomorrow, the same export makes the same error in another row, and you're the repair department.

So stop the load, and keep the file unchanged. Find the line where the bad record starts, and look at the raw text.

Use a plain text editor for that, and not a spreadsheet. The spreadsheet has already interpreted the quotes. It may hide the very thing you're looking for.

Then ask the sender to correct the export, and check the new file again.

What's usually wrong with the export? It's home-made. A report, or a script, joins the values with commas. It works on Monday, on Tuesday, and right up to the first inch mark.

There's one rule for the person who looks after it. Use a CSV writer from a library, and never join the text by hand. Most languages and ETL tools have one.

### Between ten and sixty jobs

**MEI:** Here's how it looks in real work. The team is invented. In some weeks, their load lost between ten and sixty jobs. There was no error in the log.

The export put quotes around the notes, but it didn't double the quotes inside them. So some notes with inch marks swallowed the records after them.

They changed two things. The export now uses a proper CSV writer. And the load compares its record count with the count from the source, and stops if they differ.

The first change repairs the cause. The second one tells them, the next morning, if a new cause turns up. I'd want both.

## Part 6 (203 words, about 1.4 min)

### Would another format help?

**CHALLENGER:** Why not use a tab between the fields, and forget about commas?

**MEI:** It helps a little. People rarely type a tab or a vertical bar. But a line break still needs quotes, and text that somebody pasted can contain tabs.

There's also a format called JSON lines, with one object on each line. There, the line breaks are escaped. But it's harder to open in a spreadsheet. So a comma with correct quotes is still a good choice, as long as a proper writer creates the file.

Some teams replace each line break with a space. For a report, that's fine. For a job history, it's a loss, because the lines of a note may separate the visits. If you do it, write it down as a decision, and tell the people who'll read the data.

And look at the settings of the tool that receives the file. In Azure Data Factory, the default escape character is a backslash, and not a doubled quote. So check that one first. SQL SERVER has a CSV format option for its bulk load, from the 2017 version onwards. Whatever your tool is, test it with the small example from the article before you trust the settings.

## Part 7 (157 words, about 1.0 min)

### Tomorrow morning

**MEI:** Tomorrow morning, take one CSV file that you load regularly, and ask for one number. How many records did the source system have?

Then ask how that number was made. If somebody counted lines, you've found your first improvement. Ask for a count from the database instead.

And make one test file with a comma, a line break and an inch mark in the notes. Send it through your load, in a test system, and count what comes out.

### Close

**MEI:** A load that ends without an error is a nice start. It isn't proof. The proof begins with a number from the source that's the same as yours.

The example file, the checking script and the checklist are in the article on the SCAITECHS website.

**NARRATION:** Thank you for watching. The examples were invented, and the script was tested on small files, not on a live maintenance system. Other tools can behave differently, so test on your own release.
