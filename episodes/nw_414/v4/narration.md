# Can You Trust This Workbook? Ten Checks Before You Use Its Number: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; VLOOKUP = "V lookup"; XLOOKUP = "X lookup"; SUM as the word "sum". Read at about 150 words a minute.

Spoken words: 1461. Estimated runtime at 150 wpm: 9:44 plus a 20 s end card.

## Part 1 (100 words, about 0.7 min)

### Hook

**NARRATION:** Twenty-four thousand, three hundred and seventy-six pounds. That's the total on the first sheet, and a manager wants it by noon.

The correct answer is twenty-seven thousand, two hundred and ninety-two. Excel shows no error, no warning, and no shame.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You've inherited a workbook that somebody else built. You'll learn ten checks that take about half an hour. They find totals that stop too early, formulas that somebody typed over, numbers that are really text, and prices that belong to something else.

## Part 2 (205 words, about 1.4 min)

### Correctly calculating the wrong thing

**MEI:** Excel shows an error when it can't calculate. When it calculates the wrong thing correctly, it shows nothing. A total that misses the last thirty rows is a perfectly good formula.

Our workbook is invented. It lists two hundred and forty maintenance jobs, with hours, an hourly rate for each trade, and a cost. The gap between the report and the truth is two thousand nine hundred and sixteen pounds. Let's go and find it, one step at a time.

### Four checks with your eyes

**MEI:** Work on a copy, never on the original. The first four checks need no formulas at all.

One, unhide everything. Sheets, rows and columns. Hidden isn't wrong, but you have to know what's there. Old prices love a hidden sheet.

Two, clear every filter. One kind of total includes the filtered rows, and another kind leaves them out. Both can be right, so find out which one the report uses.

Three, look for links to other workbooks. A link to a file on somebody's own drive is a number that nobody can check.

And four, look at the history, if the file is stored in SharePoint or OneDrive. Who changed it last, and when? A change one hour before the meeting deserves a friendly question.

## Part 3 (272 words, about 1.8 min)

### The thirty rows that stayed outside

**MEI:** Now turn the job list into an Excel table, and do the same with the price list. A table grows when you add rows below it. A formula that points to the table then covers every row, today and next month.

But creating the table doesn't repair the old formula. The report still adds up the old range. So before you replace anything, compare the two totals.

The old total was twenty-four thousand, three hundred and seventy-six. The new one is twenty-seven thousand, two hundred and thirty-five. The difference is two thousand eight hundred and fifty-nine pounds. Thirty jobs sit below the old range, and the formula never heard about them.

### Six checks with formulas

**MEI:** Next, add a sheet called Checks. Six formulas go there, and you can copy them from the article. Only change the names to match your own columns.

They answer six questions. What's the total of all rows? How many costs aren't formulas? How many hours are stored as text? Which job numbers appear twice? Which trades have no price? And does the total agree, if you calculate it in a second way?

In our workbook, the job numbers are fine, and so are the trades. But one cost isn't a formula, four hours are text, and the second calculation is fifty-seven pounds higher.

So we have one more fault to find. It's small, and it's hiding very well.

A short warning for big lists. Two of these checks compare every row with a whole list, so they may be slow. For tens of thousands of rows, count the job numbers with a PivotTable instead, and sort it from high to low.

## Part 4 (253 words, about 1.7 min)

### The formula somebody typed over

**MEI:** One plumbing job took three hours, at thirty-nine pounds an hour. That's a hundred and seventeen pounds. But the cell holds a plain number, sixty. A hundred and seventeen minus sixty is fifty-seven. There's our gap. To find that cell, let Excel select all the constants in the cost column. The small triangles that Excel shows in a corner can help too. But they only compare neighbouring cells, so they're a hint, not proof.

Why sixty? Perhaps somebody agreed a discount. Perhaps somebody tested something, and then the phone rang. The workbook can't tell you.

If the exception is real, give it a column of its own. Call it "agreed cost", and write the reason beside it.

### Hours that only look like numbers

**MEI:** Now the four hours that are text. They look like numbers. And here's what makes them so confusing. They're wrong only in some places.

When Excel multiplies hours by a rate, it turns the text into a number. So the cost of each job is right. But when Excel adds up the hours column, it ignores text. The sheet shows six hundred and sixty-nine hours, and the truth is six hundred and seventy-seven.

So the money is right, the hours are wrong, and the average cost of an hour is wrong as well.

**CHALLENGER:** If the money is right, does it matter?

**MEI:** It matters the day somebody plans a team from those hours. The repair is short. Select the column, use Text to Columns, and then Finish. Then run the check again. The answer should be zero.

## Part 5 (283 words, about 1.9 min)

### The lookup that finds a neighbour

**MEI:** The third classic fault isn't in our total today. But this workbook can produce it tomorrow.

It uses VLOOKUP to find the hourly rate. The last argument decides what happens when a trade isn't in the price list. Without the word "false" at the end, Excel accepts an approximate match.

So ask it for the price of Grounds, a trade that doesn't exist in our list. Excel doesn't say, "I can't find it." It takes the nearest earlier name in a sorted list, and returns thirty-four pounds. That's the price of Fabric.

It looks like a price. It is a price. It's just the price of something else.

With the word "false", you get an error message instead. And here, that error is good news, because it shows a gap that you can fill. So don't hide it behind a zero. A job without a price would then cost nothing, and the total would still look normal.

The newer XLOOKUP searches for an exact match unless you ask for something else. But it doesn't exist in Excel 2016 or Excel 2019.

### What formulas can't prove

**CHALLENGER:** So when all ten checks pass, the number is true?

**MEI:** Not quite. The checks prove that the workbook adds up. They can't find a job that never arrived, or a price that's out of date.

For that, you need something outside the file. Ask the owner of the source system for two numbers, for the same dates. How many jobs, and how many hours?

Then take three jobs. One cheap, one expensive, and one strange. Follow each one back to its original record. Then you've tested three different things. The sums are right, the rows are complete, and the values are true.

## Part 6 (204 words, about 1.4 min)

### Noon

**MEI:** It's noon, and you still have open questions. You can still give a useful answer. Say what you checked, what you corrected, and what you don't know.

It could sound like this. "The jobs cost twenty-seven thousand, two hundred and ninety-two pounds. The old total left out thirty rows, and one cost was typed by hand. Nobody could explain it, so the formula is back. The hourly rates aren't confirmed yet. The price list has no date, and I've asked its owner."

A manager can work with that. It's a number, and it comes with its limits.

But don't correct the original in silence. The person who built it may know why a value is there. Send them your findings, agree the changes, and save the corrected file as a new version.

And leave the Checks sheet inside. The article has one formula that shows a single line on the report. "All checks passed", or "look at the Checks sheet". It doesn't read the total on the report, so let that total come from the Checks sheet too. The formula also counts whether all six results are really there. Without that, an empty sheet would pass every check, because empty cells count as zero.

## Part 7 (144 words, about 1.0 min)

### Tomorrow morning

**MEI:** Tomorrow morning, take the workbook that your team uses most. Make a copy, and do only two things.

Click on the main total, and look at the last row it includes. Then look at the last row of the data. If those two numbers are different, you've already earned your coffee.

After that, count the cost cells that aren't formulas. One is enough to make the total wrong, and nothing on the screen will tell you.

### Close

**MEI:** A workbook without an error message isn't a correct workbook. It's only a quiet one.

All six formulas and the line for the report are in the article on the SCAITECHS website, ready to copy.

**NARRATION:** Thank you for watching. The workbook, jobs and prices were invented. We calculated the formulas in LibreOffice, not in Microsoft Excel, so test them on a copy and on your own version first.
