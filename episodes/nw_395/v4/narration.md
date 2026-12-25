# The File That Changed Overnight: Data Contracts for Monthly Supplier Files: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CSV = "C S V"; OK is read as "okay". Read at about 150 words a minute.

Spoken words: 1442. Estimated runtime at 150 wpm: 9:37 plus a 20 s end card.

## Part 1 (92 words, about 0.6 min)

### Hook

**NARRATION:** A contractor adds one helpful column to its monthly file. That night, the load runs without an error. A month later, two thousand dates are empty.

Nobody was careless, exactly. The contractor thought it was an improvement. And your program did what it was told.

**MARK:** I'm Mark, an AI-generated presenter. The contractor and the files are invented.

You'll learn how to agree on a file in one page, how to check it before you load it, and how to put the bad rows aside, so the good ones still arrive on time.

## Part 2 (296 words, about 2.0 min)

### A rule that never existed

**MARK:** Many maintenance systems live on files from other companies. Inspection results, job updates, price lists, meter readings. The first file is tested with care. Then it runs every month, and everybody forgets it.

One day, the sender changes its own system. The date has a new format. A new column appears in the middle. The word "pass" becomes "OK". Your load fails. Or worse, it succeeds.

The sender broke no rule, because there was no rule. A data contract is that rule. It says what the file looks like, what the values mean, and what happens before anything changes.

### One page

**MARK:** For one file, a page is enough. Write it with the sender, not for the sender.

Say what the file is for. Name the columns, and which ones are required. List the allowed values. Say which column is the key, so it appears only once in each file. Agree the delivery day, and ask for the number of rows. And put one name on each side, with a deputy.

**CHALLENGER:** We already have that. It says "CSV file, monthly".

**MARK:** That's a start, but CSV alone isn't a format. Many programs write it in their own way. There's a public document that describes a common form, but not everybody follows it. So write down the separator, the text encoding, and how quotes work.

Then add three lines that people often forget. If a second file arrives, does it add to the first one, or replace it? Whose time zone do the dates use? And how much notice do you get before a change? Those three cause most of the arguments later.

If you exchange data with many partners, look at the Open Data Contract Standard. For three files a month, a page and a small script do the job.

## Part 3 (212 words, about 1.4 min)

### Three levels of trouble

**MARK:** Not every problem deserves the same reaction. So decide before the first file arrives.

Level one: the file is wrong. A column is missing, or rows have been lost. Load nothing, and tell the sender.

Level two: a row is wrong. The asset code is empty, or the result isn't on the list. Put that row aside, and load the rest.

Level three: the pattern is strange. Every row is valid, but there are three times more failures than usual. The file waits for a person, because no program can say if the month was really that bad.

### Quarantine

**MARK:** The place for bad rows is called quarantine. It's a table with the original row, the reason, the file name and the date.

A row can leave in only two ways. Somebody corrects it, or somebody decides to drop it. An old row in quarantine is an open question, so give the table an owner. Without one, it's just a quiet place to forget things, and the sender never hears that anything was wrong.

**CHALLENGER:** So loading the good rows is always the best choice?

**MARK:** No. Think of a price list, or a set of journal lines. Half a file can be worse than no file. For those, write "all or nothing" in the contract.

## Part 4 (301 words, about 2.0 min)

### Five rows

**MARK:** The article has a small checker, written in Python. It holds the contract as data. It checks the shape of the file first, and then each row. It loads nothing itself. We tested it on eleven invented files.

Let's give it a file with five rows.

The first row is fine. In the second, the date is written with slashes. In the third, the asset code is empty, and the result says "OK", which isn't on the list. In the fourth, the job number is repeated. The fifth has no hours, but the hours are optional. So that one is fine too.

Two rows are ready to load. Three go into quarantine.

Look at the third row again. The script reports both problems, not only the first one. So the sender can repair the row once, and not twice.

It also counts the rows, and compares the total with the number that the sender promised. That matters, because a file that was cut in the middle can be perfectly valid in every row that's left.

### Never guess a date

**MARK:** Now that date with the slashes. Three, eleven, 2026. Is it the third of November, or the eleventh of March? Both are valid, so no program can tell. Don't guess. Send the row back.

And know the limits of the script. It checks only the form of a date. The thirty-first of February would pass. So add a real date check before you use it for live data.

When a key is repeated, it keeps the first row. If you can't tell which one is right, set both aside.

One more trap. Some programs write a hidden mark at the start of a file. Then the first column name doesn't match, although it looks perfect on your screen. The article shows the setting that solves it.

## Part 5 (227 words, about 1.5 min)

### The change that breaks no rule

**MARK:** Some changes pass every check. The columns are right. The values are on the list. And the meaning is different.

Here's an invented example. One of the allowed results is "no access". From July to October, four or five per cent of the rows have it. In November, it's nineteen.

Every row was valid. But the sender had started to use "no access" for jobs that were cancelled.

You can see this only over time. So keep a few numbers for each file. How many rows? What share has each result? How many empty values are there in each column? How many assets don't you know? Compare them with the last six files. If one number jumps, pick up the phone.

### The helpful new column

**MARK:** Back to our two thousand dates. The contractor had added the asset name, directly after the asset code. The load read the columns by position. It never looked at the header. So the asset names landed in the date field.

"Main Boiler" isn't a date. The program turned each invalid date into an empty one, and it didn't tell anybody.

Two things went wrong there. The program trusted the order of the columns. And it hid the problem, instead of reporting it.

Now the load compares the header with the contract first. And an invalid value goes to quarantine. It's never replaced by an empty one.

## Part 6 (180 words, about 1.2 min)

### Make change easy

**MARK:** A contract that forbids change will be broken. A contract that makes change simple will be kept.

So agree on a few steps. The sender announces the change, with a new version number, and sends a test file. You run that file through the checker. Both sides agree the date. And the old version ends on that day.

The notice could be thirty days. That's our example, so choose what works for both of you.

Not every change is the same size. A new optional column at the end is small. A removed column, a new date format, or a new meaning is big. Give the big ones a new main number.

And if somebody forgets to announce a new column? The checker refuses the file, because the columns don't match. The surprise stops at the door.

Keep the contract beside the code, with the same version control. The checker reads it, so the document and the program can't tell two stories. Whether a legal contract should point to it is a question for the people who manage that agreement.

## Part 7 (134 words, about 0.9 min)

### Your worst file

**MARK:** Tomorrow, list the files that you receive from other companies. Choose the one that fails most often. You probably know its name already.

Call the person who sends it. Not to complain. Say, "Let's write down what this file looks like, on one page." Ask them too. Perhaps your own changes sometimes surprise them.

Then check three things before the next load. The header, the rows, and the promised count.

### Close

**MARK:** The one-page example, the script and its test results are in the article on the SCAITECHS website.

Files will change. That's fine. You only want to hear about it before the file does.

**NARRATION:** Thanks for watching. The contractor, the files and the figures were invented. Test the script on your own files, and add the missing checks, before you use it for live data.
