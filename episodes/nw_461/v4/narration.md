# What Changed Since Last Month? Compare Two Extracts With Python: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; "csv" = "C S V". Read at about 150 words a minute.

Spoken words: 1444. Estimated runtime at 150 wpm: 9:38 plus a 20 s end card.

## Part 1 (92 words, about 0.6 min)

### Hook

**NARRATION:** November's asset list has one thousand records. December's has one thousand and twelve. So twelve new assets arrived, and that's the whole story?

No. Twenty arrived, and eight disappeared. And six hundred and twenty-five others changed.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, and the sources are in the article. The files in this example are invented.

You'll learn how to compare two exports with a small Python script. And you'll learn how to read the result, because the biggest number on the page is often the least interesting one.

## Part 2 (236 words, about 1.6 min)

### Never compare by position

**MARK:** Two exports from the same system rarely come out in the same order. Put them side by side in a spreadsheet, and one new row at the top moves everything below it. Now every line looks different, and you need a lie-down.

The cure is a key. A key is a value that names one record and stays the same over time, such as the asset code. The script looks for the same key in both files, and then compares the two records field by field.

Every key ends in one of four groups. It's only in the new file, so it was added. It's only in the old file, so it was removed. It's in both, and something differs, so it changed. Or it's in both, and everything is equal.

This isn't a migration check. There, you compare two different systems, with a mapping between them. Here, both files come from one system, with the same layout.

### What the script needs

**MARK:** The script is in the article. It needs only Python, with nothing else to install, and it doesn't change your input files.

You give it four things. The old file, the new file, the name of the key column, and a name for the result.

If a column differs on every run, such as the export date, put its name in the list of columns to ignore. Spaces before and after a value don't count as a change.

## Part 3 (287 words, about 1.9 min)

### A script that says no

**MARK:** Before it compares anything, the script checks the key. And it refuses to continue in three cases. The key is blank, the key appears twice, or a row has the wrong number of columns.

**CHALLENGER:** Isn't that rather strict? One double code, and I get nothing at all?

**MARK:** Yes, and you should thank it. Imagine that one asset code appears twice in the new file. Which of the two belongs to the old record? The script can't know.

It could take the last one and say nothing. Then the report would look complete, and be wrong. I'd rather have an annoying script than a charming one that lies.

So go back to the system, ask which record is right, and start again. All of this happens before a single field is compared.

If no single column is unique, build a key from two. For example, the site and the asset code. Join them with a character that appears in neither, and check again.

### First, does it add up?

**MARK:** Now the result. The first line of the output is a small sum, and it's the first thing you should read.

A thousand old records, plus twenty added, minus eight removed, makes one thousand and twelve. That's exactly the new count. So every record has a place.

The second line says that six hundred and twenty-five records changed. But six hundred and fifty-four single values changed. That isn't an error. One asset can change its site and its status in the same month.

The script also names any column that exists in only one of the files. In our example, the new export has gained one, the end of the warranty. Tell your readers, because the script compares only the columns that both files share.

## Part 4 (257 words, about 1.7 min)

### Six hundred and twelve

**MARK:** Next, the script counts the changes by column. And here it gets dramatic.

The description changed five times. The site, fourteen. The status, twenty-three. And the replacement cost changed six hundred and twelve times.

Six hundred and twelve new prices, in one month? Somebody must have worked very hard. Or nobody did anything.

Open the change list, and look at one line. The old file says four thousand five hundred, point zero zero. The new file says four thousand five hundred. The same money, written in a different way. The export changed its format.

The script compares text, so it reports the difference. That's useful once, because you've learned that the export changed. After that, it's noise. And it hides the other forty-two changes, which are the ones that matter.

Here's a rule of thumb. When one column changes in more than half of the records, suspect the export before you suspect the people.

### Remove the noise, carefully

**MARK:** The article has a small function that turns an amount into a number before the comparison. With that, the two costs are equal, and the noise is gone. What's left is short enough to read: a few sites, a few descriptions, and the twenty-three changes of status that somebody should really look at.

**CHALLENGER:** Then let's use it on every column, and never see this problem again.

**MARK:** Please don't. Use it only on columns that you know hold amounts. As numbers, zero zero one two and twelve are equal. As asset codes, they're two different things. You'd be hiding real changes, and very efficiently.

## Part 5 (249 words, about 1.7 min)

### Who deleted eight assets?

**MARK:** Now for the word that starts arguments. "Removed".

In our example, a manager sees eight removed assets, and asks who deleted them. It's a reasonable question. The answer was nobody.

The eight assets had been set to "Disposed". And the export leaves out that status. The records were still in the system, only invisible in the file.

That's the danger of a short word. "Removed" sounds like a decision, or a crime. In this list, it's neither.

It means one thing only. The key isn't in the new file. There are three possible reasons.

A filter may hide the record. Perhaps the export shows only active assets, and this one changed its status. Look the code up in the system.

Or the code was changed. Then you'll see one removed asset and one added asset. Compare their serial numbers. If they're the same, they may be the same machine.

Or it really was deleted. Then the system has no such record, and you can ask who removed it, and why. But ask that question third, not first.

### Save the filter

**MARK:** The best protection is simple. Save the filter and the date of every extract, right beside the file. If the filter changed between the two runs, make the old extract again, or say so in the report.

The team in our example went one step further. They now export every status, and filter in the report. A disposal appears as a changed status, not as a missing record. No drama, no detective.

## Part 6 (197 words, about 1.3 min)

### What the list can't tell you

**MARK:** The change list has one line for each change, with the old and the new value. It's easy to filter by column.

But it compares two moments, like two photographs. It doesn't show who made a change, or when, or how often. If a value went from A to B, and back to A, it doesn't appear at all. If you need that, use the audit history in the system, where it's switched on.

Before you share the list, check three changes by hand in the system. And give each owner only their own columns or sites. Nobody reads six hundred lines to find their three.

And say in the message which filter you used, and which columns are new or missing. It saves you the first five questions.

### Do it every month

**MARK:** Then run it on the same day each month, and keep the counts in a small table. After a few months, you'll know what's normal. Perhaps twenty new assets is a normal month for you, and perhaps it isn't. The table will tell you. So if three hundred locations change in a quiet month, you can ask about it now, and not at the end of the year.

## Part 7 (126 words, about 0.8 min)

### Tomorrow morning

**MARK:** Tomorrow morning, find last month's asset export. If nobody saved one, save today's, with the date and the filter beside it. You've just made next month possible. Next month will be grateful.

If you do have two, check the key first. Is it always filled, and is it unique? Then run the comparison, and see whether the first line adds up.

### Close

**MARK:** Check the sum, doubt the biggest number, and be gentle with the word "removed".

The article on the SCAITECHS website has the script, the function for amounts, and a checklist to use before you share the list.

**NARRATION:** Thanks for watching. The assets and figures were invented, and the script ran on Python three point one three. Try it on copies of your own files first.
