# Role-Based Home Pages and Saved Queries in Maximo: Fast, Useful, Tidy: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1455. Estimated runtime at 150 wpm: 9:42 plus a 20 s end card.

## Part 1 (102 words, about 0.7 min)
### Hook

**NARRATION:** For two months, a supervisor opened Maximo every morning and saw no late work. Not one job. A very good feeling.

There were forty late jobs.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

The story is invented, and we'll come back to that supervisor. First, the page itself. It's the first thing people see in Maximo each day. It's often slow, and half of it shows things that nobody uses. So let's design a page around one role, repair the lists behind it, and stop the old ones from growing back.

## Part 2 (265 words, about 1.8 min)
### What's behind the box

**MARK:** In the classic interface, this page is called the Start Center. It's made of boxes, called portlets. The one that people love is the result set: a short, live list, such as "my open work orders".

Behind each of those lists there's a saved query. That's a filter that somebody once stored in an application. Possibly in a hurry. Possibly in twenty fourteen.

If the query is slow, the page is slow. If the query is wrong, a whole team begins the day with the wrong list.

That's why a redesign rarely helps on its own. New colours, same wait. Repair the queries first, and then the page.

All of this is for Maximo seven point six, and for Manage in Maximo Application Suite nine. Version nine also has an Operational Dashboard. We're staying with the home page today.

### Three questions, one role

**MARK:** A good page answers three questions in about ten seconds. What do I do now? What's late? And what's waiting for me?

A technician needs today's work, the work already started, and the parts that have arrived. A supervisor needs the emergencies that nobody has been given, the approvals, and the late jobs. A planner needs approved work with no date, work that's waiting for parts, and next week's preventive jobs.

And here's a test for every list. When a row appears, what do you do? If the answer is "nothing", it doesn't belong on the first page.

One warning. Pages come through security groups, so somebody in several groups can receive several pages. Agree one main page for each role, before you build a second.

## Part 3 (225 words, about 1.5 min)
### Eighteen thousand queries

**MARK:** Let's do some arithmetic. The figures are invented.

You have three hundred users. The page has six lists. Each person opens it ten times a day. That's eighteen thousand queries a day, before anyone has done any work.

Five of those lists are quick, a fifth of a second each. The sixth looks for a word anywhere in the description, and takes four seconds. If they run one after another, everybody waits five seconds. Ten times a day.

The team makes two changes. Three lists that people check once a day move to a second tab. And the slow one gets a better filter, so now it takes a fifth of a second too.

The first tab opens in six tenths of a second. And the database gets nine thousand nine hundred queries, instead of eighteen thousand. That's forty-five per cent less.

But look at where the time was. One list had four of the five seconds. If the team had only moved the quick ones, people would still be waiting, and somebody would have a very nice project report about it. So repair the slowest list first.

There's an assumption in there. I've said that a tab runs its lists only when somebody opens it. Test that on your own release. Watch the log, or count the queries, while one user opens the page.

## Part 4 (236 words, about 1.6 min)
### Five bad habits

**MARK:** What makes a saved query slow, or wrong? Five habits.

The first is searching for text anywhere in a field. The index may not help. Filter by a code or a classification.

The second is forgetting to say "open work only". Then the query cheerfully reads years of history.

The third is no site, so you get more rows than you need.

The fourth is a fixed date. It's correct for one month, and quietly wrong for the rest of its life. Use a date that moves.

And the fifth is a person's name.

That was our supervisor. The query still held the name of the supervisor before. Nothing failed. There was no error. The list was simply empty. And an empty list looks like good news, so nobody calls the help desk about it.

The repair is to use whoever is signed in. But there's a trap in the repair, too. The supervisor field holds a person. The sign-in gives you a user name. Those are often the same. When they aren't, you get another peaceful, empty list. The article shows how to translate one into the other.

**CHALLENGER:** So if we fix the name, the late list is finally complete?

**MARK:** Nearly. A job with no target date can never be late, because a date filter doesn't see it. Keep a second list, for open work without a target date. Otherwise the worst records hide themselves.

## Part 5 (163 words, about 1.1 min)
### Find them all at once

**MARK:** You don't need to open every query by hand. They're stored in the database, so you can review them together.

There's a free script with the article. It only reads data. It finds public queries whose owner is no longer an active user. It finds the ones that search for text anywhere. It counts them for each application. It shows work order queries that forgot the open-work filter, and queries with a fixed year inside.

Confirm the table names on your release first, and use a copy.

A name on that report is a reason to look. It isn't a verdict. In a small table, even a clumsy search can be fast.

**CHALLENGER:** If the owner left three years ago, can I delete the query?

**MARK:** Not today. A home page may still use it. Or a scheduled report, or an integration that nobody wrote down. Ask first. Move it to an owner who still works there. And delete it only after a quiet period.

## Part 6 (163 words, about 1.1 min)
### Open work order, new, two

**MARK:** Private queries are fine. Let people have them. The public ones cause the trouble. After some years, a user opens the list and finds "Open work orders". "Open work orders two". "Open work orders new". And "John test".

Nobody knows which one is right. Not even John.

So give a public query a life with a beginning and an end. A role asks for it, and says what happens with each row. One person writes it and tests the speed on full data, not on the twenty records in the training system. It's saved under a name that starts with the role. The description says what a row means, and which team answers for it. And once a year, somebody spends an hour looking at all of them, and keeps, changes or retires each one.

Two rules hold it together. Only a few people may make a query public. And a new version replaces the old one. It doesn't move in next door.

## Part 7 (170 words, about 1.1 min)
### Change it without a fight

**MARK:** Now, be careful. People protect their home page. Even the boxes they've never opened. So take nothing away on the first day.

Sit with two people from one role, for the first ten minutes of their morning. Say very little. Write down what they open.

Then build a draft with three to five lists, on repaired queries. Keep the old page beside it for two weeks. And ask one question: what did you look for, and not find? Add that, and only that. Then retire the old page, with its unused queries.

Before you start, test one technical detail with one user. If somebody has personalised their page, what happens to it when you change the template? Find that out before you do it to three hundred people.

And after an upgrade, open each main page as a real user of that role. If you're also moving to another database, watch the saved queries. Some may contain a function that only the old database understood, and those must be rewritten.

## Part 8 (131 words, about 0.9 min)
### Tomorrow morning

**MARK:** Tomorrow morning, open the home page of your largest role, and time it. Use a stopwatch if you like. Nobody will mind.

Find the slowest list. Read its query. You'll probably recognise one of the five habits. Repair that one.

Then ask one person: when a row appears here, what do you do? If they look at you in silence, that's the next list to go.

And if any list has been beautifully empty for two months, do one manual search. Just to be sure it's good news.

### Close

**MARK:** The review script, the examples and IBM's own advice on speed are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The stories and figures were invented, and the sources were checked in December 2026. Test every query on your own release.
