# Exception Dashboards Instead of Email Attachments: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1642. Estimated runtime at 150 wpm: 10:57 plus a 20 s end card.

## Part 1 (148 words, about 1.0 min)

### Hook

**NARRATION:** Thursday, four in the afternoon. An email goes out to forty people. "Please find attached the weekly data quality pack."

At five past four, the first answer comes back. "I corrected mine on Tuesday."

At ten past four, the second one. "Which tab am I?"

And at a quarter past four, somebody presses "reply to all", to ask everybody to please stop pressing "reply to all".

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The email, the forty people and all the numbers in my examples are invented.

Today, we'll replace that attachment with one link. Each owner opens it, and sees only the records that they have to fix. I'll use Power BI, because many companies already have it with Microsoft 365. But the design works just as well in Tableau, in Qlik, or in something similar.

## Part 2 (216 words, about 1.4 min)

### Old before it's opened

**MEI:** On many migrations, the quality of the data travels by email. Somebody runs the checks. They paste the results into a workbook, and send it to a long list. The owners look for their part, and ask questions. And the answers come in next week's meeting.

So what's wrong with that? The pack is a photograph. It was true when somebody took it. By the time that you open it, you don't know how old it is.

It can't tell you whether things are getting better, because it has no memory. Everybody gets everything. And somebody loses hours every week to build it.

A dashboard turns that around. The checks run, and they write every failure into a table. We call a failure an exception. It's a record that breaks a rule. The dashboard reads that table, so you see the latest run. There's nothing to paste.

**CHALLENGER:** So the dashboard replaces the meeting?

**MEI:** It replaces the part where forty people watch somebody scroll. It doesn't replace the decisions. A dashboard shows you what's wrong. It can't tell you what to do about it. For that, you still need a list of issues, and people who decide.

And it's only as good as the checks behind it. So build and test the rules and the dashboard together.

## Part 3 (267 words, about 1.8 min)

### A star with five points

**MEI:** Now, what's underneath? Keep it small.

Think of a star. In the middle, there's one table with the results. One row for each record that failed, in each run. It has the key of the record, and the value that was found. And it has a status. New, still there, resolved, or accepted.

Around it, there are five small tables. The rule that was broken. The object, an asset for example. The owner. The run. And a simple calendar. That's all.

Then add one little summary table, with only the counts. It makes the trend page fast. And later, you can put the old details in the archive, and your history is still there.

If your list of issues lives in a tool like Jira, bring that in too. Then a blocker appears right next to the decision that will solve it.

### The number that's too big

**MEI:** Here's a mistake that looks very convincing on a screen.

The table keeps every run. So if one asset has failed in ten runs, it has ten rows. Count the rows, and you'll announce ten problems. There's one.

So filter each page to one run. On the trend page, split by run. The article has the two formulas, and this warning is right below them.

And work out the status and the severity once, in the table. Don't do it again in each report. Then every screen, every export and every link gives the same answer.

When should it refresh? After each run. Not at six in the morning because six sounds professional. When the rules finish, most pipelines can start the refresh by themselves.

## Part 4 (255 words, about 1.7 min)

### Four pages, four questions

**MEI:** Now the pages. You need four. And each page answers one question.

Where do we stand? That's the overview. How many blockers are open, what's new, what's resolved, and what we've accepted.

Are we getting better? That's the trend, run by run.

Which rules hurt the most? That's a simple ranking, with the worst one at the top.

And the page that people really come for. What exactly do I fix? Here's my record, and here are all the things that are wrong with it, together. So I open it once, I repair it once, and I'm finished with it.

The trick is to connect them. You see a tall bar, you click on it with the right button, and you land on the details behind it. In Power BI, that's called drill-through. It turns a pretty picture into a job that somebody can do.

**CHALLENGER:** My owners will want it in a spreadsheet anyway.

**MEI:** Then let them export their list, and work on the train. But be clear about what it is. It's a copy, and the next run replaces it. Nobody sends it back to you with yellow cells.

### Keep it quiet

**MEI:** And keep the design calm. One colour for each severity, and the same colour on every page. Write the numbers on the chart. And when the numbers are small, show the count, and not the percentage. "Fifty per cent worse" sounds terrible. "Three instead of two" sounds like a Tuesday.

If people need a training course to read it, they'll go back to the meeting.

## Part 5 (327 words, about 2.2 min)

### Only your own rows

**MEI:** Now, who's allowed to see what? These records can hold commercial details, so it matters.

Power BI can filter the rows by the person who signs in. It's called row-level security. An owner opens the link, and sees her own exceptions. The migration lead and the programme office see everything. And that second group should be a short list.

But there's a trap here, and it's a serious one. Power BI applies this filter only to people who have permission to view. If somebody's an admin, a member or a contributor in the workspace, they see every row. All of them.

So you do it all correctly. You write the filter, you test it, and then you kindly make an owner a member of the workspace, so that she can change a chart. And now she sees everybody's rows. Give the owners the app, or the Viewer role. Never an editing role.

**CHALLENGER:** What if two people share one area?

**MEI:** Good question, because the simple filter matches one sign-in for each owner. For shared areas, you need one more small table, that says which person belongs to which area. And test every role before you share. Power BI has a "view as" button for that. Test again every time you change the model.

### The safest column

**MEI:** Three more habits. Share the app, and not an export, because the filter doesn't follow a file out of the door. Neither does it follow a screenshot. Leave out any sensitive column that nobody needs. The safest data is the data that you never published.

And remember that the table of owners holds names and sign-in identities. That's personal data. So protect it, and at the end of each phase, look at who's still in each role.

You can send a weekly reminder by email, with a link and a small picture. But not the records. And try it with two owners first, to make sure that each of them gets only their own view.

## Part 6 (234 words, about 1.6 min)

### A line that doesn't move

**MEI:** The people who pay for the project will look at one chart first. It's the burn-down. The open exceptions, falling with each run, towards a target.

What's the target? For the final rehearsal, the article suggests this. Blockers, zero. Major ones, zero, or a workaround that's written down. Minor ones can stay, if somebody has accepted each of them.

Now, what if the line is flat? Three weeks, and it hasn't moved.

**CHALLENGER:** Then nobody's doing anything.

**MEI:** Perhaps. Or perhaps they're working very hard. Imagine that they fixed two hundred records, and then a new rule found two hundred more. The line is flat, and everybody's tired. So always show what's new and what's resolved, side by side. Then you know which story is true, before you're rude to somebody.

And agree the target with the owners when you first publish it. If it has to change, write down that decision. A target that quietly moves every week isn't a target. It's a decoration.

### The meeting gets short

**MEI:** Then the weekly meeting changes. You need three views. The blockers that have no decision, with the oldest first. The areas where the line is too high. And the failures that are new since last time.

If there's no decision for you on the list, you don't have to come. The minutes are the decisions, and they're already in the list. The article says that this is usually the largest saving.

## Part 7 (195 words, about 1.3 min)

### Turn off the old pack

**MEI:** One last thing, and it takes a little courage. You have to stop the old pack.

Run both of them for a short time. Ask the owners what they miss. Repair that. And then stop the pack, on a date that everybody knows. If it keeps arriving, people will keep reading it. We're all like that.

### One question for this week

**MEI:** This week, find the last pack that you sent or received. Choose one owner on the list. Then count how many of its rows are really theirs.

That's how much of the pack that person needed. The rest was homework for forty people.

### Close

**MEI:** The article is on the SCAITECHS website, with the star, the formulas, the security rule and a list for your first release.

And our Thursday? At four o'clock, forty people got an email. This one had a link in it. One of them clicked, saw six records, and fixed them before she went home.

Nobody pressed "reply to all". A few of them said that they missed it.

**NARRATION:** Thanks for watching. The people and the numbers were invented. Test your security roles with your own data, and check the current Microsoft documentation, before you share anything.
