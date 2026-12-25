# Know a File Before You Load It: A Small Python Profile: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CSV = "C S V"; AHU = "A H U". Read at about 150 words a minute.

Spoken words: 1442. Estimated runtime at 150 wpm: 9:37 plus a 20 s end card.

## Part 1 (98 words, about 0.7 min)

### Hook

**NARRATION:** A new asset list arrives, and everybody wants to load it today. Someone opens it, looks at the first forty rows, and says, "It looks fine."

The file has more than a thousand rows. And the problems are often in the rows that nobody scrolled to.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, and the sources are in the article. The file in this film is invented.

You'll learn how a small Python script describes every column of a file in a few seconds, and how to turn its numbers into good questions for the sender.

## Part 2 (259 words, about 1.7 min)

### Turn the view around

**MEI:** When we open a file, we read rows. A profile does the opposite. It ignores single rows, and gives a few facts about each column.

How many values are blank? How many are different? How long are they? And what pattern do they follow? One line for each column, and that's all you read.

So a file with thousands of rows becomes one short page. You're no longer hunting for a strange value by eye. You count every row, and let the strange ones step forward.

### Every value has a shape

**MEI:** The most useful idea in the script is the shape. Replace every letter with a capital A, and every digit with a nine. Leave everything else as it is.

Take an air handling unit. Its code has three letters, a dash and four digits. So its shape is three A's, a dash, and four nines.

Now take a second code. It looks the same on the screen. But somebody typed the letter O in place of the first zero. The shape shows it at once, because there's an A where a nine should be.

Your eyes would forgive that mistake. The shape doesn't.

Dates have shapes too. If the year comes first in one row, and last in another, you'll see two different patterns.

A clean code column has one or two shapes. A column of free text has hundreds, and that's normal. People don't write notes in a pattern. Some of us barely write them in sentences. So the shape is a tool for codes, dates and numbers, and not for stories.

## Part 3 (289 words, about 1.9 min)

### Run it, and read the first line

**MEI:** The script is in the article. It uses only modules that come with Python, so there's nothing else to install. It reads the file, and never changes it.

It's also strict. If the quotes in the file are broken, it stops. Without that, one missing quote could join many rows into one value, and the count would be wrong without any message.

If it stops with a decoding error, the file uses a different encoding from the one the script expects. Ask the sender which one. Don't guess.

Our file has one thousand two hundred and two rows. The script reads one thousand two hundred, and names the last two. One has five columns, and one has eight, and neither fits the header. They're left out of the figures, but they're named, so nobody can forget them quietly.

### Columns that talk

**MEI:** Now read the columns, one line at a time.

The asset code has twelve hundred rows, but only eleven hundred and ninety-eight different codes. So two rows repeat a code. And one code has a letter where a digit belongs.

The status has three different values, and people expected one. The file has "Active", then the same word in capitals, and then "Active" with a space at the end. You can't see that last one. The computer can, and it's very serious about it.

The installation date has two formats in one column. So two sources were probably joined.

The script shows the rarest shape in each column, and that's where I look first. In the date column, the rarest shape is a date with slashes. In the code column, it's the one with the extra letter.

Each of those lines is a question. None of them is a verdict yet.

## Part 4 (279 words, about 1.9 min)

### When filled isn't filled

**MEI:** The serial number is more interesting. The profile says that two hundred and seventy-three cells are blank. That sounds like the gap.

But look at the most common value in the column. It's the text N, slash, A. It appears eighty-eight times.

Those cells look filled, and they tell you nothing. So add them. Two hundred and seventy-three and eighty-eight make three hundred and sixty-one. Out of twelve hundred rows, that's about thirty per cent.

**CHALLENGER:** So the count of blank cells was wrong?

**MEI:** No, it was right. It just answered a smaller question. That's why the script also shows the most common value in every column. When one value dominates, it may be a default, or a placeholder. Ask what it means.

So in our file, eight hundred and thirty-nine rows have a real serial number. If you had reported only the blank cells, you'd have promised eighty-eight more.

### The sentence that stops

**MEI:** Now the notes. The longest one has fifty characters. That's not strange. But a hundred and six notes have exactly fifty.

When many values share the same greatest length, and it's a round number, an earlier system may have cut the text. The most common note in our file ends with the words "ask the". Ask the who? The rest of the sentence is lost, and no load will report an error.

You can't repair cut text from the file. Ask for a new export from the source system. And if a note about access or a hazard was cut, tell the person who's responsible for safety on that site.

A round number is only a hint, though. Codes with a fixed length also share one length, and that's correct.

## Part 5 (176 words, about 1.2 min)

### The first hour

**MEI:** So you have a page of facts. What do you do with it? Move quickly, because the best moment is within an hour of the delivery. The sender still remembers how the file was made.

First, keep the original file unchanged. Run the profile, and mark the lines that surprise you.

Then send your questions. Five at most. If you send twenty, you'll get an answer to the easiest one.

Write each question with a number and an example. "Eighty-eight serial numbers say N, slash, A. Does that mean not readable, or not checked?" Somebody can answer that. "Your serial numbers are poor" only starts an argument.

Look at that example again. It names the column, it gives the number, and it offers two possible answers. The sender can reply in one line.

Then save the profile beside the file. When the next delivery comes, put the two results side by side. Suppose a column was two per cent blank last month, and it's forty per cent blank now. That tells you that the export changed.

## Part 6 (180 words, about 1.2 min)

### What a profile can't know

**CHALLENGER:** If every line of the profile looks clean, can we load the file?

**MEI:** Not on that evidence alone. A profile finds things that look strange. It can't say whether a value is true.

Imagine a boiler with a perfect code, a valid date, and the wrong building. It passes every line. For that, you need a person who knows the site, or a second source.

There's a limit of size as well. The script keeps the whole file in memory. That's fine for the usual register or job list. For many millions of rows, load the file into a database, and profile it there.

When you know which problems matter for you, turn them into rules that run on every load. The profile finds the question. The rule makes sure that you don't have to find it twice.

And be careful with the result. It can contain real values, for example the most common name in a column. Treat it with the same care as the file itself, and don't send it to people who may not see the data.

## Part 7 (161 words, about 1.1 min)

### Tomorrow morning

**MEI:** Tomorrow morning, take the last file that somebody sent you. Make a copy, and run the script on it.

Then look at only two things. The most common value in each column, and the number of values at the greatest length. Those two show gaps and cuts that a quick look can miss.

If the same sender delivers a file every month, start your collection of profiles today. From the second one on, you can compare.

Choose one surprise, and write one question about it. With a number, and with an example.

### Close

**MEI:** Asking before the load takes an email. Asking after the load can take a project.

The article on the SCAITECHS website has the script, the full example, and a table that leads from each sign to the right question.

**NARRATION:** Thanks for watching. The asset file and its problems were invented, and the script ran on Python three point one three. Test it on a copy of your own file.
