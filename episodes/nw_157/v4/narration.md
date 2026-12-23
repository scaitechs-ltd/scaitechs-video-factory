# Agile and Scrum for EAM and CAFM Teams, With Azure DevOps or Jira: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1655. Estimated runtime at 150 wpm: 11:02 plus a 20 s end card.

## Part 1 (140 words, about 0.9 min)

### Hook

**NARRATION:** "Where's my report?" asks the man at the door.

Three people look up. The first checks her inbox. The second opens a spreadsheet, and then an older one. The third looks at the ceiling, because that's where he keeps his list.

Between them, they find the request three times. It has three different dates. And two of them say that it's finished.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The man, his report and all the team figures in this film are invented.

If you look after an asset or a facilities system, you probably know that office. Today we'll turn those three lists into one. We'll choose a way of working that fits. And we'll move it to Azure DevOps or Jira without losing anybody on the way.

## Part 2 (134 words, about 0.9 min)

### The tool can wait

**ADA:** Most teams begin with the tool. They buy it, they open it, and they pour the spreadsheet in. Now the confusion has a nicer font.

So first, agree three things. How does work come in? Who decides the order? And when is something finished?

You want one list, with one way in. It's called a backlog, and it's nothing mysterious. It's an ordered list of work that isn't finished. The important word is "ordered". Somebody must be able to say why the first item comes before the second.

**CHALLENGER:** Everything on our list is urgent.

**ADA:** Then nothing is. You've only got a list of loud people.

One person sets the order. They listen to everybody, and then they decide. And "finished" gets a written definition, so that nobody has to say, "I think it's done."

## Part 3 (341 words, about 2.3 min)

### Three kinds of work, three rhythms

**ADA:** Now, the method. An asset or facilities team is unusual, because it has three kinds of work at the same time. Daily support. Small improvements. And projects with a fixed date. One method rarely fits all three.

For improvements, such as reports, screens and mobile forms, Scrum can work well. You work in short cycles, called Sprints, of one month or less. Each one has a goal. At the end, you show people something real.

The Scrum Guide, in its 2020 edition, is a short document. It names a Product Owner, a Scrum Master and Developers. Those are responsibilities. Nobody needs a new job title, or a new business card.

But Scrum has one enemy, and it rings all day. The support phone.

### The Sprint that support ate

**ADA:** Picture an invented team of five. They plan ten items for each Sprint, and they finish four. Every time. They feel terrible.

They aren't slow. The same five people were also answering every support call, and that ate more than half of their time. The plan simply never mentioned it.

So they moved support to a Kanban board. One person is on duty each week, and the other four plan a smaller Sprint, with a little reserve for real emergencies.

Kanban is a board with columns, from new to done. And it has one uncomfortable rule. There's a limit on the work in progress. When that column is full, you finish something before you start something else.

**CHALLENGER:** But then people will be waiting, with nothing to do.

**ADA:** For a moment, yes. And in that moment, everybody can see what's blocked. That's what the limit is for. They can help to unblock it.

### The date that doesn't move

**ADA:** And the third kind is a migration. There's a data freeze, a trial load, a sign-off and a cutover. You can't shuffle those like cards. So you keep them as fixed gates, with dates and evidence. Between the gates, you work in short cycles.

If time runs short, cut the optional scope. Don't cut the trial load, and don't cut the check that the numbers match.

## Part 4 (211 words, about 1.4 min)

### Tidy up before you move house

**ADA:** Now for the spreadsheet. Please don't import it as it is.

Our invented one has two hundred and forty rows. Ninety are already closed, so they go to an archive. A hundred and fifty left. Eighteen are duplicates, so you merge them. A hundred and thirty-two. And twelve are things that nobody wants any more. A hundred and twenty.

Half of the list wasn't work. It was history.

And look at what's left. If the team finishes ten items a week, that's twelve weeks, even if nobody asks for anything new. So the person at the bottom of the list deserves an honest answer today. Yes, later, or no.

### Give every row a name tag

**ADA:** Then give each row a permanent reference. A simple code that never changes. It's the thread between the old list and the new tool. Without it, one accident creates everything twice.

And agree how the words will change. Old lists often have fifteen statuses. "Open". "Logged". "With Sam". You need about five. New, ready, in progress, waiting and done. And "waiting" always has a reason and a date. Sam needs a holiday.

Look inside the descriptions too. Old lists can hold names, phone numbers, and even passwords. Remove what the new tool doesn't need. And if you find a password, change it.

## Part 5 (339 words, about 2.3 min)

### Load it twice, on purpose

**ADA:** There are three ways to load the list. If you've got up to about twenty items, type them. If you've got one simple load, use the import that both products offer. And if you want to repeat the load, and prove that nothing is missing, use a small script.

There's one in the article. It checks the file first, and it stops if something is wrong. Then it does a dry run, which means that it shows you what it would create, and sends nothing. When you tell it to load, it creates only what's missing. And then it reads everything back, and checks that each reference is there once.

So you can run it a second time, and it should create nothing. That's a very good feeling.

**CHALLENGER:** Lovely. So we'll run it on the real project this afternoon.

**ADA:** Not yet. That script was tested with a sample file and a simulated service. It hasn't been run against a live Azure DevOps or Jira site. So try it on an empty trial project first, and check the vendor's documentation. It doesn't bring over attachments, comments, people or links. And if a Jira load stops halfway, wait a few minutes before you repeat it.

### A home for the "why"

**ADA:** The list says what will change. It doesn't say how things work. For that, you need a wiki. Four kinds of page are enough to begin with. A map of the systems. Runbooks, with the steps for a task. A log of decisions. And release notes.

Don't move the whole shared drive. Move a document when somebody needs it. The rest can enjoy its retirement.

### Reminders, but no judges

**ADA:** Both products can also send reminders. If an item has waited for ten days, ask its owner for a new date. If a fault is marked as done, ask the person who reported it. The two products don't offer the same rules, above all for waiting time, so check your release. Start with a few rules. Too many, and people stop reading them. And leave the priority to a human being.

## Part 6 (343 words, about 2.3 min)

### Ninety days, one closing date

**ADA:** How long does this take? The article's example plan is ninety days.

By day thirty, one person orders the list, and a trial load has passed its check. By day sixty, one team works only from the board. By day ninety, a second team has joined, and you've already thrown away the first fields that nobody needed.

But the most important date is another one. The day when the old spreadsheet becomes read-only.

**CHALLENGER:** Can't we keep both for a while? Just to be safe?

**ADA:** Two live lists are worse than one bad list. If a request still comes by email after that day, put it on the board, and answer with the link. Kindly. Every time.

### Don't measure the people

**ADA:** Then measure the flow. How many days pass from a request to its delivery? Say it as a range. "Eight of the last ten small changes took between six and fifteen days." That's useful. An average hides the poor soul who waited for half a year.

And never use story points to compare two teams. If a number becomes a target, people will improve the number.

### The invoice that nobody sends

**ADA:** And the cost? Take an invented team of fifteen users, over five years. The licences cost nine thousand pounds. The move costs twelve thousand, five hundred.

And two days of administration a month cost sixty thousand.

That's about three quarters of the total. One day less each month saves thirty thousand pounds. So a simple workflow isn't only pleasant. It's the biggest discount that you'll ever get.

The real price lists change, so the article shows what we found on 22 December 2026, and what still needs confirming.

If you run the Data Center versions of Jira or Confluence, there's a date for your calendar. For the affected products, Atlassian has set the end of life on 28 March 2029. The licences expire, and the system becomes read-only. Check whether yours is on the list, and look at your extensions early.

And if your company already uses one of the two products well, that's a strong reason to stay with it.

## Part 7 (147 words, about 1.0 min)

### This week

**ADA:** So, one thing for this week. Don't install anything. Just name the one person who orders the work. Say it out loud, in front of everybody, including the loud ones.

If you've got another ten minutes, give every open request a number that never changes.

### Close

**ADA:** The article is on the SCAITECHS website, with the script, the mapping tables and the ninety-day plan.

And the man at the door? He comes back in spring. "Where's my report?" Nobody looks at the ceiling. Somebody turns a screen around, and there it is. Fourth from the top, with a name and a reason. He isn't happy that it's fourth. But for the first time, he knows.

**NARRATION:** Thanks for watching. The team and its figures were invented. Check the products, the limits and the prices on the vendors' own pages before you decide, and test every load in an empty project.
