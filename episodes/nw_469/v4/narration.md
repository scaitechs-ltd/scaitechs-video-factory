# Six People, One Planner: Share an Excel Workbook Without Losing Work: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; P zero zero one is read letter by letter. Read at about 150 words a minute.

Spoken words: 1463. Estimated runtime at 150 wpm: 9:45 plus a 20 s end card.

## Part 1 (101 words, about 0.7 min)

### Hook

**NARRATION:** On Monday morning, the visit planner has sixty rows. On Wednesday, it still has sixty rows. So nobody worries.

But two visits have been deleted. One new visit was added, and one was entered twice. Sixty, minus two, plus one, plus one. Sixty again. The count was right, and the plan was wrong.

**ADA:** I'm Ada, an AI-generated presenter.

The planner is invented, and six people share it. Nobody did anything wrong on purpose. In this film, you'll learn how to prevent most of these faults with a few simple rules, and how four formulas can show you the rest, every morning.

## Part 2 (287 words, about 1.9 min)

### One link

**ADA:** Let's start with the place. Several people can work in one Excel file at the same time. Microsoft calls this co-authoring. The file has to be in OneDrive or SharePoint. With AutoSave on, everybody sees the changes of the others after a short moment.

If you send the file by e-mail, you get something else. Every person has a copy. Somebody merges the changes by hand. And nobody knows which copy is the current one, not even the person who sent it.

So send the link, never the file.

If the planner is locked when you open it, there's one possible reason to check. Another person may be using an old version of Excel, or a program that doesn't support working together.

### Few editors, many readers

**ADA:** Next, decide who may change the planner. The six people who plan can edit. One of them is the coordinator, and owns the file. Everybody else gets a link that only allows reading.

This one setting prevents more accidents than any formula.

### Every row needs a name

**ADA:** Now the rows. A row number isn't a name. If somebody sorts the sheet, row seventeen is suddenly a different visit.

So the first column holds a key. P zero zero one, P zero zero two, and so on. A key never changes, and it's never used again for another visit.

Every column needs an owner too. The coordinator writes the key, the site, the job number and the date. The team leader chooses the technician and the status. Anybody can write a note, starting with their initials.

And there's one rule that saves a lot of searching. Cancel a visit, but don't delete it. A cancelled visit keeps its row. A row that has disappeared can't tell you what happened to it.

## Part 3 (259 words, about 1.7 min)

### The list that doesn't catch everything

**ADA:** For the status, offer a drop-down list. Planned, confirmed, done, or cancelled. That's what Data Validation in Excel is for.

It stops a person from typing "done, question mark". That happened in our planner, because the list had no better word.

But please know its limit. Data validation checks what a person types. Values that arrive by copy and paste can get past it. They can even remove the rule from the cell. So the list helps, and you still need the checks that we'll build in a few minutes.

### "Where are my visits?"

**ADA:** Here's another situation you may know. One person filters the planner to see a single technician. Somebody else opens it, sees seven visits, and thinks that the rest are lost. In the worst case, they type them all in again.

Sheet views solve this problem. A sheet view is your own private arrangement. You filter and sort, and the others keep their picture. You'll find it on the View tab. Create one for each regular need, for example "North, this week".

**CHALLENGER:** Is that safe to rely on?

**ADA:** Try it with two people first. In Microsoft's own forum, users report that filters in the desktop program sometimes still reached their colleagues. Excel in the browser behaved better. Those answers come from forum moderators, not from the product documentation. So test your own version.

Four small habits help as well. Filter only in your own view. Leave the order of the shared sheet alone. Add new rows at the bottom. And keep notes in the note column, not beside a date.

## Part 4 (270 words, about 1.8 min)

### What protection can do

**ADA:** Many people ask about protecting the sheet. It's useful, if you know what it's for.

If you're worried that somebody changes a formula by accident, protect the sheet. If you're worried that somebody deletes a sheet, protect the structure of the workbook.

But if you're worried that the wrong people can read it, sheet protection doesn't help. It's not a lock for secret data. The rights on the file are what matters there.

There's also a price. A table on a protected sheet doesn't grow when people add rows. So keep the planner itself open, and protect only the sheets with formulas and lists.

And some things shouldn't be in this file at all. No private phone numbers, no door codes, no health details. Everybody who can read the file can read every sheet, and that includes the hidden ones.

### Look at the history first

**ADA:** Now, somebody asks, "Who moved this visit?" The first place to look is Show Changes, on the Review tab. It lists who changed a cell, when, and what the change was.

It has limits. It works for a file in OneDrive or SharePoint, and not for a copy on a laptop. It doesn't show everything, so don't expect filters there, or hidden cells. And it doesn't go back forever. Microsoft's page named three hundred and sixty-five days when we read it, on the twenty-fourth of December 2026.

The second tool is Version History. It keeps earlier versions of the whole file. But if you restore one, you also lose the good changes made since then. So open the old version beside the new one, and copy only what you need.

## Part 5 (249 words, about 1.7 min)

### Take a picture on Monday

**ADA:** Neither of those tools gives a short answer to a simple question. What's different since Monday?

A snapshot does. Every Monday, copy the values of the planner to a second sheet. During the week, six people edit the plan. Each morning, four formulas compare the plan with the snapshot.

The first formula counts the rows whose key appears more than once. In our planner, the answer is two. It counts rows, so one key that's used twice gives two.

The second counts the rows with a status that isn't in your list. Also two.

The third counts the visits that were there on Monday and are gone today. Two again.

And the fourth counts the visits whose date has changed. Three.

Two, two, two and three. And remember, the number of rows was perfect all week.

To find the missing visits, add one more column to the snapshot. It writes "Missing" beside each visit that has gone. Filter for that word, and you have their names.

### Real dates only

**ADA:** Be careful with the fourth formula. It compares dates as numbers. An empty date, or a date that's stored as text, can count as a change when nothing has changed. So the date column needs real dates, and it's never empty.

You should also know how we tested this. We calculated the formulas in LibreOffice, with invented data, and they gave these results. We didn't run them in Microsoft Excel. So try them on a small copy, where you already know the answer.

## Part 6 (162 words, about 1.1 min)

### When a check isn't zero

**ADA:** Who looks at the four numbers? The coordinator, every morning. It takes a few minutes.

If a number isn't zero, the coordinator asks the person, corrects the row, and thinks about the cause. It's a question, not an accusation. Three moved dates may be three good decisions.

But if the same fault comes back three times, a rule or a list is missing. Our "done, question mark" is a good example. Perhaps the list needs a better word, and the person who typed it was trying to help.

**CHALLENGER:** If this works so well, why not run everything in the planner?

**ADA:** Because it's good for one team, one list, and a few weeks of work. The maintenance system stays the place for the job itself. Its history, its cost and its evidence belong there. If people type the same status in both places, one of them will be wrong.

And if your shared file holds decisions, and not visits, use a proper list.

## Part 7 (135 words, about 0.9 min)

### Ten minutes together

**ADA:** Tomorrow, sit down with the people who share your planner. Ten minutes is enough.

Agree who owns it, and who stands in. Agree who writes in which column. Agree that a visit is cancelled, and never deleted. Decide when the snapshot is taken, for example on Monday at nine. And say whom to call when something looks wrong.

Write the answers on the first sheet, where everybody sees them.

### Close

**ADA:** Sixty rows can hide a lot. A key, an owner and a snapshot bring it back into view.

You can copy the four formulas from the article on the SCAITECHS website. The column rules and the checklist are there too.

**NARRATION:** Thanks for watching. The planner and its faults were invented. Menus and limits differ between versions of Excel, so test every step on your own release.
