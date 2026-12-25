# Which Report Is the Official One? Owners, Badges and Retirement in Power BI: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; KPI = "K P I"; DAX = "dax". Read at about 150 words a minute.

Spoken words: 1451. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (94 words, about 0.6 min)

### Hook

**NARRATION:** Seventy-four reports. Eleven of them have KPI in the name. Four are called "final". And two show the backlog, with two different numbers.

The person who built one of those two left last year.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, and the sources are in the article. The maintenance department in this story is invented.

You'll learn how to give every Power BI report an owner, how to show readers which one is official, and how to remove the others. Carefully, because somebody may open that forgotten report once a year.

## Part 2 (248 words, about 1.7 min)

### Nobody did anything wrong

**MARK:** How do you get to seventy-four? Easily. Making a report takes little effort, and nothing ever asks you to remove the old one.

After a few years, people use whichever report they found first. So a meeting starts with two printouts, and ends without a decision.

You don't need a policy yet. You need a list. One small table, with one row for each report.

### The question comes first

**MARK:** The most useful column in that table is the question. Write one sentence. For example, "Did we meet the contract this month?"

If two reports answer the same question, you've found a duplicate. If nobody can write the question at all, you've found a report to retire.

Next, give each report two owners. The business owner decides what the figures mean. The technical owner repairs the thing.

They prevent two different failures. Without the first, nobody can say which number is right. Without the second, nobody sees that the refresh has stopped.

Then add how often people need it, its status, and a date for the next review. That date is at most twelve months away.

One detail matters here. A report with no review date counts as overdue. We did that on purpose, because an empty date would otherwise hide for ever.

The article has two formulas that count the overdue reviews and the reports without an owner. We couldn't run them in Power BI. We checked the rules in Python, on eight invented rows, so test them in your own model.

## Part 3 (307 words, about 2.0 min)

### Two badges

**MARK:** Now the readers. They'll never see your list. They see names, and "final" is a name that anybody can type.

Power BI has a feature for this, called endorsement. It puts a badge on an item, and the badge appears in lists and in search results.

There are two that matter for reports. The first is Promoted. The makers say it's ready to share. Anyone with write permission can set it, and nobody has to approve it. That's fine for team reports.

The second is Certified. A reviewer confirms that the item meets your standard. Only people chosen by the administrator can set it, and the administrator has to switch the feature on first. Keep that one for official figures.

Reports, apps and semantic models can carry these badges. A semantic model is the data and the measures behind a report. Dashboards can't, according to Microsoft's documentation.

### A badge that can be lost

**CHALLENGER:** Why not certify all the good reports, and be done with it?

**MARK:** Because a badge on everything tells you nothing. It has to be rare. And it has to be possible to lose it.

So write a short standard. Both owners and the question are in the register. The figures were compared with the source system, and that comparison has a date. The measures come from a shared model, not from a private copy.

If each reader may see only some rows, that security was tested with a real reader. The page shows the date and time of its data. And the review isn't overdue.

When a report stops meeting one of those points, take the badge away the same day. A certified report with old data is worse than one with no badge. People have stopped checking it.

And let somebody else certify. The builder shouldn't approve their own work. In a small team, swap reviews with another department.

## Part 4 (219 words, about 1.5 min)

### When the author leaves

**MARK:** Reports often fail quietly when a person leaves. Microsoft documents three details that are good to know before the farewell cake.

First, a semantic model has one owner. That's a single user account, and only the owner can set the refresh schedule and the credentials.

Second, when that account is disabled, the refresh stops. Another person with the right role has to take the model over. Taking over removes the stored credentials, so somebody must enter them again.

Third, an unused model goes to sleep. If nobody visits a report or dashboard built on it for two months, Power BI pauses the scheduled refresh. So a report that's opened once a quarter can show old data.

The cure is one line in your leaver process. List this person's reports and models, and transfer them before the last day. Not after.

Send the refresh failure notice to a shared address as well, not only to one person. That address must belong to your own organisation's Microsoft Entra tenant.

And look at the contact. Every report has one, and by default it's the person who created it. Change it to a person or a group that will still exist next year.

If you publish through an app, that contact doesn't appear there. Set the support link in the app's own settings.

## Part 5 (255 words, about 1.7 min)

### Thirty days is a short memory

**MARK:** Now for the enjoyable part, the clean-up. And this is where people get hurt.

You open the usage figures, and a report has no views. Delete it?

Not yet. The usage report covers the last thirty days. The activity log, which an administrator can read, keeps twenty-eight. Neither can tell you about a year. If you want a year, you have to export and store that data yourself, starting now.

**CHALLENGER:** But if nobody has opened it for a month, who would miss it?

**MARK:** The person who prepares the yearly insurance visit. Or the budget round, or the winter plan. Those reports can have no views for eleven months, and then they're suddenly very popular.

So ask the business owner before you touch anything.

### Hide, wait, then delete

**MARK:** Next, check what depends on the report. It may look unused while its semantic model feeds three others. The lineage view in the workspace shows those connections.

Take this seriously, because deleting a model also deletes the reports built on it. The dashboard tiles that use its data go too.

Then hide the report. Remove it from the app, or remove the readers' access, and wait for one full reporting cycle. For a monthly report, that's a month. For a yearly one, it's a year. Yes, a whole year. Hiding is patient work.

Save a copy, and open that copy once to prove it works. Give the archive few readers, or people will start using it again.

If nobody has asked by then, delete it, and write a line in the log.

## Part 6 (172 words, about 1.1 min)

### Where the seventy-four went

**MARK:** So what happened in our invented department?

Thirty reports were retired. Fourteen were merged into another report. Twenty-one stayed as team reports, with the Promoted badge.

And nine became official, with the Certified badge. Those nine answer the questions of the contract.

Thirty, fourteen, twenty-one and nine. That's seventy-four, so nothing fell behind a cupboard.

### Keep it short

**MARK:** A clean list grows wild again within a year if the way in stays open. Three light rules are enough.

A new official report starts with a question. If a certified report already answers it, add a page there.

Experiments get their own workspace. No badge, and an end date.

And once a quarter, the owners meet for thirty minutes. They look at overdue reviews, reports without an owner, and candidates to retire.

If you want one sentence for the wall, take this one. One question, one official answer, one name to call.

Then put the official nine in one app, in the order of the questions people ask. Most readers never need to see a workspace.

## Part 7 (156 words, about 1.0 min)

### Tomorrow morning

**MARK:** Tomorrow morning, don't delete anything. Open a blank sheet, and list the reports your team used this month. Beside each one, write the question it answers.

Keep it to your own team at first. The whole department can wait.

Then look for two things: a question that appears twice, and a line where you can't write one.

Ask who owns those reports. If the answer is a name that left last year, you know where to begin.

### Close

**MARK:** Calling a file "final" is a wish. An owner, a question, a badge and a review date make it official.

The article on the SCAITECHS website has the register, the formulas, the standard for the badge, and the six steps to retire a report.

**NARRATION:** Thanks for watching. The department and its figures were invented. The product behaviour was checked in Microsoft's documentation in December 2026, and some usage features are marked as preview. Test them in your own tenant.
