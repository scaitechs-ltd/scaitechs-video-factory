# Twelve Monthly Exports, One Table: Combine Job Files With Power Query: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CSV = "C S V". Read at about 150 words a minute.

Spoken words: 1450. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (95 words, about 0.6 min)

### Hook

**NARRATION:** Three files. Six hundred and ninety-seven rows. If you count every row marked open, you get two hundred and eighty-one open jobs. The true number is one hundred and nineteen.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, and the sources are in the article. The files and figures are invented.

Nobody made a typing mistake here. The same jobs were simply counted again and again.

You'll learn how to combine monthly job files with Power Query, how to make the refresh stop when something is wrong, and how to count each job once.

## Part 2 (215 words, about 1.4 min)

### Pasting works, until it doesn't

**MEI:** You know this routine. The job export arrives. Somebody opens it, copies the rows, and pastes them under last month's. The report on top looks fine for a while. It may even survive two months without a problem.

Then a month is pasted twice, or a column moves. Nobody can see it, because pasted rows don't say where they came from.

Power Query is the import tool inside Excel. It records each step, so you can run the same steps again with one click. And it can read a whole folder, not only one file.

### Prepare the folder

**MEI:** The query treats every file in the folder in the same way, so the files need the same format and the same structure. Subfolders are included as well.

Keep only the original exports in there. Never your own workbook.

Put the year and the month in the file name, in that order, with the month as a number. That isn't only neat. Later, the query uses the name to find the newest version of a job. Twenty twenty-six, zero two, sorts correctly. "Feb twenty-six" doesn't.

Don't open the files in Excel and save them first. That can change codes and dates.

And name one person who saves the file each month. If everybody does it, then one month, nobody does.

## Part 3 (325 words, about 2.2 min)

### Build it, then make it strict

**MEI:** In Excel for Windows, you get the data from a folder. Then choose Transform Data, not Combine. That way, you can filter the list of files first. Menu names can differ a little between versions.

The Combine Files button writes helper queries for you, and it's a good way to learn. But for a report that runs every month, a short query of your own is easier to read and to check. The article has one that you can adapt.

It lists the files, and keeps only the job files. It reads each one, and finds the columns by name. Then it adds the file name to every row, so each row can say where it came from. At the end, it combines everything into one table, and sets the types.

For your own files, you change three things: the folder, the list of columns that you need, and the types.

### When a column changes

**MEI:** One day, the owner of the system will change the export. There are three usual changes.

An extra column arrives. The query leaves it out, and nothing breaks. The columns change their order. The query finds them by name, and nothing moves. A column that you need gets a new name, or disappears. The refresh stops, with an error.

**CHALLENGER:** Can't we just tell it to continue with an empty column?

**MEI:** You can. There's an option for exactly that, and it's fine for columns that are nice to have. But think about the completion date. If that column is renamed, every job in the file loses its date, and no error appears.

So for columns that your report needs, let it stop. An error at nine in the morning is a gift. It just has terrible wrapping.

And don't edit the received file. Ask why the column changed. Then add a step that turns the new name into the old one, and let that step accept the older files, which still have the old name.

## Part 4 (191 words, about 1.3 min)

### Dates that lie quietly

**MEI:** Next, types. Power Query can guess the type of each column. For these text files, it looks at the first two hundred rows only. Microsoft warns that a wrong guess doesn't always give an error. Sometimes, the values are simply wrong.

So set the types yourself. Job numbers are text, or they lose the zeros at the front. Empty text becomes a true blank, so that an open job has no completion date.

And tell the query that the dates are British. Here's why.

Our files describe five hundred and thirty-five different jobs. Suppose their dates are read as American dates, with the month first.

Three hundred and fifteen fail, because there's no month higher than twelve. You can see those.

Eighteen stay correct, because the day and the month are the same number.

And two hundred and two become a different, valid date. The third of February quietly turns into the second of March. No warning at all. A job could look late, or early, for a reason that has nothing to do with the job.

The failures are the lucky ones. The two hundred and two look perfectly normal.

## Part 5 (235 words, about 1.6 min)

### Count each job once

**MEI:** Back to our hundred and nineteen open jobs. An open job appears in the January file, and again in February, until somebody closes it. So one job can have several rows.

Build a second query. For each job number, find the newest file, and keep only the row from that file. Now you have one table with every row, and one table with the latest state.

In our example, the first holds six hundred and ninety-seven rows, and the second describes five hundred and thirty-five jobs. In that second table, a hundred and nineteen are open.

Keep both. The latest table answers, "How many jobs are open now?" The full table answers, "How many were open at the end of February?"

**CHALLENGER:** Why not sort by month, and remove the duplicates?

**MEI:** You'll read that advice, and it sounds sensible. But Microsoft says that the sort order isn't guaranteed to survive a step like removing duplicates. So the wrong row may stay.

Two limits remain. If one file holds the same job number twice, both rows stay. So count repeated numbers as well.

And think of a job that was open in January, and was then deleted from the source system. No newer row replaces it, so it stays open in your table for ever. A little ghost, with a job number. List the open jobs whose newest file isn't the latest file, and ask about them.

## Part 6 (237 words, about 1.6 min)

### A first sheet that tells the truth

**MEI:** A refresh that ends without an error isn't yet a correct refresh. So let the query report on itself.

A small third query counts the rows from each file, and the rows with a value that couldn't be converted. Put it on the first sheet, next to the count that the sender expects.

In our example, January has a hundred and eighty, February two hundred and twenty-five, and March two hundred and ninety-two. Together, six hundred and ninety-seven. Expected and loaded agree, with no bad values.

Those bad values don't stop the refresh. In the sheet, the cell can simply look empty. Then an unreadable completion date looks like a job that nobody finished. We found no Microsoft page that describes this. So put one wrong date in a test file, and look at the result in your version.

And ask the sender for the number of jobs, not the number of lines. One description can cover several lines.

If a PivotTable uses the result, refresh it by hand at the end. It shows its own last refresh, so it can be one step behind the table.

Then open three jobs in the source system, and compare them with your table.

Know when to stop, too. If people must correct the rows, if there are millions of them, or if the report must run while everybody's asleep, the data belongs in a database with a scheduled load.

## Part 7 (152 words, about 1.0 min)

### Tomorrow morning

**MEI:** Tomorrow morning, take last month's export and the one before it. Copy both into a new folder, with the year and the month in their names.

Then count two things. How many rows are there together? And how many different job numbers? The difference between those two is what your report may be counting twice.

If the difference is zero, open one job that you know was open in both months, and find out why it's missing.

### Close

**MEI:** After that, a new month needs one saved file, one refresh, and a look at the first sheet.

The article on the SCAITECHS website has the three queries and a five-minute monthly routine.

**NARRATION:** Thanks for watching. The job files were invented. We checked the queries for syntax and rebuilt their logic in Python, but we didn't run them in Excel. Try them on a copy of your own files, and compare the counts by hand.
