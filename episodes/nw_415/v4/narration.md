# When a Name Arrives Broken: Character Encoding in Data Files: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; UTF = "U T F"; ASCII = "askey"; BOM is not spoken; SQL SERVER = "sequel server"; ORACLE as the word "Oracle"; DB2 = "D B two"; ETL = "E T L"; Café = "caffay". Read at about 150 words a minute.

Spoken words: 1459. Estimated runtime at 150 wpm: 9:44 plus a 20 s end card.

## Part 1 (98 words, about 0.7 min)

### Hook

**NARRATION:** There's a building in your system called Café Building. In the export, it was fine. In the new database, the last letter of "Café" has turned into two strange signs. The prices have grown an extra character in front of the pound.

And the log says, "Load successful."

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice. The article lists the sources.

You'll learn what happened to that letter, and how to test a file in one minute. You'll also learn when damaged text can still be repaired, and when the letter is gone for good.

## Part 2 (196 words, about 1.3 min)

### Right bytes, wrong table

**ADA:** A file doesn't hold letters. It holds bytes, and those are only numbers. An encoding is the table that says which numbers stand for which letter.

Now suppose the sender writes with one table, and you read with another. The numbers arrive perfectly. The letters don't. Strange, isn't it? Nothing broke on the way, and usually, no error appears.

Two tables cause most of the trouble in files from British and Western European systems.

The first is UTF eight. It can write every character of the Unicode standard. Plain English letters need one byte. The others need two, three or four.

The second is Windows twelve fifty-two, which many programs call ANSI. It always uses one byte, and it knows only about two hundred and fifty characters. A Polish letter, such as the L with a stroke, isn't in it at all. So a building in Poland may have a name that this table simply can't write.

Here's why the problem hides so well. Both tables write A to Z, and the digits, in the same way. So you test with plain English text, and everything looks perfect. Then the first accent arrives, usually after go-live.

## Part 3 (215 words, about 1.4 min)

### Read the damage like a symptom

**ADA:** The good news is that the damage tells you which mistake was made. Think like a good doctor, and look at the symptom before you choose the medicine.

Sign one. A single letter has become a pair, often beginning with a capital A that wears a little wave or a hat. That's UTF eight, read as Windows twelve fifty-two. Usually, it can be repaired.

Sign two. You see a small black diamond with a question mark. Now it's the other way round, and the bad bytes were replaced. The letter is gone.

Sign three. A plain question mark stands where the letter was. Somebody wrote the text to a table that doesn't have that letter. It's gone too.

Sign four. One letter has become a whole little crowd. The first mistake was made twice. Often, that can be repaired in two steps.

So two of these signs give you hope, and two don't. That's worth knowing before you promise anybody anything.

**CHALLENGER:** Can't I just open the file, fix the letters, and save it?

**ADA:** Please don't save it yet. While you're only looking at a wrong reading, the original bytes are safe. The moment a tool saves a question mark, the original letter is lost. So keep the file as it arrived, and never overwrite it.

## Part 4 (293 words, about 2.0 min)

### The column that's there, and isn't

**ADA:** There's one more character to know, and you can't see it. Some UTF eight files begin with three extra bytes, called the byte order mark. Excel uses that mark to recognise the file. Other tools don't expect it.

Then you get a strange error. "Column asset ID not found." And you're looking straight at the column. The first name really starts with an invisible sign.

Don't rename the column by hand, because the next file will fail again. Decide with the sender whether the file has the mark, and write it down. If people open it in Excel with a double click, the mark helps them. If only a program reads it, leave the mark out. Neither choice is wrong. The mistake is not choosing.

### One minute, one test

**ADA:** Now, how do you test a file? UTF eight has strict rules about which bytes may follow each other. Real Windows text with accents almost always breaks those rules. So let a program read the file strictly as UTF eight, and see whether it complains.

The article has a short Python script for that. It reads the whole file into memory, so use it on files that fit there. There are four results to know.

If the file isn't UTF eight, ask the sender which encoding it is. Windows twelve fifty-two is your first guess.

If it's only plain English characters, the test proves nothing. Ask for a row with an accent and a pound sign.

If it's valid, read the list of special characters that the script prints. A healthy British file has a few, such as pound signs and degree signs.

And if that list is full of strange pairs, the text was damaged before the export. Reading the file in another way won't help you.

## Part 5 (329 words, about 2.2 min)

### Every step has its own opinion

**ADA:** A file can pass through an export, a transfer, a load tool, a database and a report. Each step has its own setting. And each one can guess.

Excel offers two kinds of CSV when you save. The older one normally uses a table of your computer, so check it with one accented letter. In Python, always name the encoding when you open a file. In SQL SERVER, look at the option for the bulk load, and also at the type of the target column. A normal text column may hold only the characters of its own table. If you don't control the text, use the Unicode type. These options depend on your version, and on Linux the bulk load option is limited, so check the documentation.

That's a lot of places. So send one test row through all of them. The word "test", then Café, a pound sign, a degree sign, a curly apostrophe, and that Polish L. If the row arrives unchanged in the target table, the whole chain works. If only the Polish letter is lost, one step still uses Windows twelve fifty-two.

The curly apostrophe isn't there for decoration. Word processors insert it, so it's in more descriptions than you think.

### Letters are not bytes

**ADA:** The second trap is length. "Café Building" has thirteen characters. In UTF eight, it needs fourteen bytes. Forty-five pounds, written with the sign, has three characters and needs four bytes.

**CHALLENGER:** One extra byte? Who cares about one byte?

**ADA:** A full column does. Many databases can count the length in bytes. In SQL SERVER, the number in a varchar column means bytes. In ORACLE and DB2, don't assume either answer. Look it up for your column, and test it with one accented value.

A description that fits exactly in the old system may be too long for the new one. Or it may be cut. So measure the longest value of each text column in bytes, not in letters, before you create the target table.

## Part 6 (170 words, about 1.1 min)

### Repair, but carefully

**ADA:** Now to our café. Its damage was the first kind, so no byte was lost. You can turn the wrong letters back into their bytes, and read those bytes correctly. The article has a small function for it.

In our test, the damaged Café came back, and correct words stayed as they were. But the function has limits. If one value mixes damaged and correct text, it stays unchanged, and a person has to look. A few capital letters with accents may already be lost. Text that was damaged twice needs two passes, but never run the function in a loop on everything.

So make the repair a controlled correction. Write the old and the new value side by side in a list. Let a person read it. Load the corrected values through the normal route of the application, and not directly into its tables.

Then find the setting that caused the damage, and correct it once. If you repair only the text, you'll have the same work next month.

## Part 7 (158 words, about 1.1 min)

### Tomorrow morning

**ADA:** Tomorrow morning, choose one file that you receive regularly, and run the one-minute test on a copy.

If the answer is "plain English only", don't celebrate. Politely ask the sender for that one test row, and follow it all the way into the target table.

Then write two lines into the agreement for the file. The name of the encoding, and whether it has a byte order mark. "UTF eight" is a name. "Unicode" and "ANSI" aren't clear enough.

### Close

**ADA:** Many of these letters were never broken. They were only read with the wrong table. If you keep the original file, you can read it again, and this time with the right one.

The test script, the repair function and the table of symptoms are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The names and values were invented. The settings of your tools depend on the version, so test the whole chain on your own release.
