# Codes, Decimals and Dates That Change When You Open a File: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CSV = "C S V"; ISO = "I S O"; MAR1 = "mar one"; DEC2 = "deck two"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1469. Estimated runtime at 150 wpm: 9:48 plus a 20 s end card.

## Part 1 (93 words, about 0.6 min)

### Hook

**NARRATION:** A colleague opens a parts list, only to check the header. Excel asks, "Do you want to save?" And a helpful finger clicks "yes".

After the next load, fourteen part codes are missing. One of them was MAR1. It's now the first of March.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn which values change without an error, how to recognise a file that somebody has already damaged, and a few writing rules that stop the guessing before your next load.

## Part 2 (274 words, about 1.8 min)

### Text, and opinions about text

**ADA:** That parts list was invented, but the reason is real. A CSV file contains only characters. It doesn't say that this is a code, that is a price, and this one is a date. The program that opens the file decides. Often, it doesn't ask you.

Most guesses are right, and that's the danger. A wrong guess gives you a value that looks normal. It loads without an error, and somebody finds it months later, in a report. By then, nobody remembers the file.

### What Excel does with a double click

**ADA:** Excel is the program most people use for a quick look. When it opens a CSV file with a double click, it converts whatever looks like a number or a date.

It removes the zeros at the front. It keeps only fifteen digits of a number, so the end of a long serial number turns into zeros. And a code with the letter E in the middle can become a very large number.

Looking is harmless. Saving is not. After you save, the changed values are in the file, and nothing there shows that they were ever different.

Saving may do even more. The file can receive the values as the cells show them, so a price could lose its third decimal. The Microsoft pages we read don't settle this point. Save a small file, open it in a plain text editor, and see what your version does.

So never load a file that somebody opened and saved in a spreadsheet, unless that step is part of the agreed process. Keep the original in a folder where people can read, but not write. Give them a copy to look at.

## Part 3 (242 words, about 1.6 min)

### Two safer ways to look

**ADA:** People still need to look at files, of course. There are two safer ways.

The first is to import the file, instead of opening it. In the Data tab, use the import from text or CSV, and set the code columns to the type "text" before you load them.

The second is a setting. Excel for Microsoft 365 and Excel 2024 can switch off these conversions. But that option belongs to one person's Excel, and not to the file. The next colleague may have other settings, and the same helpful finger.

### Is it a number, or only digits?

**ADA:** Here's a simple test for every column. Does it make sense to add two of the values? Two prices, yes. Two telephone numbers, no, whatever the answer is. If it makes no sense, the column is a code.

Site numbers, asset numbers, barcodes and cost centres are codes, even if they contain only digits. Store them as text in every step.

**CHALLENGER:** If the zeros are gone, can't we simply put them back?

**ADA:** Only if the length is fixed, and you know it. Suppose every site code has five characters. Then four one seven becomes zero zero four one seven, and you can check it against the site list.

But if codes can have three to eight characters, four one seven might be three different parts. No program can know. And a long number that lost its last digits can't be repaired at all. In both cases, ask for a new export.

## Part 4 (236 words, about 1.6 min)

### One point, two meanings

**ADA:** Now to numbers. In the United Kingdom, a comma separates the thousands, and a point marks the decimals. In Germany, Italy or Spain, it's usually the other way round.

If a program has the wrong setting, it may reject the value. That's the lucky case, because you notice.

The real risk is a value with exactly three digits after one separator. Imagine a one, a point, and then two five zero. In the UK, that's one and a quarter. On the continent, it's one thousand two hundred and fifty. Both readings are valid, and one is a thousand times larger.

Many tools remove every comma, and convert the rest. Give them a continental twelve and a half, written with a decimal comma, and you get one thousand two hundred and fifty. No error.

The best rule is short. Send numbers with a point for the decimals, and without a separator for the thousands. Then they're clear to a person. But the program that reads them still needs to be told that the point marks the decimals. With continental settings, it can get them wrong.

Ask for a total of each amount column too. If the total is far too high or too low, you've found a separator problem at once. And if a file arrives with semicolons between the fields, look at its numbers first. Countries with a decimal comma often write their files that way.

## Part 5 (295 words, about 2.0 min)

### One date in three

**ADA:** And then, dates. Write three, slash, four, slash 2026. In London, that's the third of April. In New York, it's the fourth of March.

If the day is above twelve, a wrong reading fails, because there's no month thirteen. If it's twelve or lower, the swap works, and the date is wrong.

How often does that happen? We tested every day of 2026. We wrote it with the day first, and read it with the month first.

Two hundred and twenty-one dates gave an error. Twelve were the same both ways, like the fifth of May. And a hundred and thirty-two became a different day, without any error. That's more than one date in three.

**CHALLENGER:** So if only some dates fail, I just correct those?

**ADA:** That's exactly the trap. The dates that failed are the honest ones. The dates that loaded may be the wrong ones. So a file with some errors is a serious warning about the whole column.

### Let the column prove it

**ADA:** You can often prove the order from the column itself. If any first number is above twelve, the day comes first. If any second number is above twelve, the month comes first.

If you find both, stop and ask, because two sources or two computers wrote that column. And if you find neither, there's no proof. A small file from the first days of a month can look like that. Then ask the sender.

Dates have two more small traps. A year with two digits forces another guess, about the century. And a time without a time zone can move by an hour later on. So ask for four digits, and ask which clock the times follow.

After that, fix the format in the load. Never leave it to the regional setting of a computer.

## Part 6 (167 words, about 1.1 min)

### Write it so nobody has to guess

**ADA:** The sender can remove nearly all of these problems. Write codes as text, with all their zeros. Write numbers with a point, and no thousands separator. Write dates with the year first, then the month, then the day. That form comes from an ISO standard, and it even sorts correctly as text. And if a value is empty, leave it empty. Don't send a zero.

Please don't rely on quotes to protect a code. In a CSV file, quotes only mark the edges of a field. They don't say, "This is text."

On your own side, load every column as text first. Convert it in a second step, with a fixed format, and send the rows that fail to a reject list. If you load directly into typed columns, the load either stops at the first problem, or hides it.

And if you find old damage, don't correct single values. Ask when somebody last opened the file. Then go back to the export, and load it again.

## Part 7 (162 words, about 1.1 min)

### Tomorrow morning

**ADA:** Tomorrow morning, open one incoming file in a plain text editor, and not in Excel. Then look for the signs of an earlier visitor.

Do codes have different lengths, where all should be equal? Do long numbers end in several zeros? Are there dates in a column of part codes? Do you see two date formats in one column?

One sign is enough to ask a question, and then for a new export.

Then look at the folder where the files arrive. If people can write there, change that first. Read is enough for looking.

### Close

**ADA:** A file can't defend its values. It needs a clear format from the sender, and a reader that doesn't guess.

The article on the SCAITECHS website has both small functions, the writing rules and the list of warning signs.

**NARRATION:** Thanks for watching. All the values were invented. Excel behaves differently in different versions and settings, so test it with your own file and on your own release.
