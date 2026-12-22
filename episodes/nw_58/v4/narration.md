# From TRIRIGA to Maximo Real Estate and Facilities: Dates, Choices and Effort: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: TRIRIGA = "Try Reega" (voice only; confirm by ear); SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1388. Estimated runtime at 150 wpm: 9:15 plus a 20 s end card.

## Part 1 (90 words, about 0.6 min)

### Hook

**NARRATION:** If you run TRIRIGA, you've probably circled September 2027 in the calendar.

But if you're on application version eleven point five, that's the wrong date. Support for your version ended a year earlier, on the thirtieth of September 2026.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll get the dates that matter, three honest choices, and a way to estimate the work from what you've really built. We'll also find sixty-two days that you may not need to spend.

## Part 2 (337 words, about 2.2 min)

### A new home

**MARK:** TRIRIGA is IBM's system for property: leases, space, projects, facilities work and energy.

Its successor is called Maximo Real Estate and Facilities. From version nine point one, it's an application inside Maximo Application Suite.

For someone who manages leases, much of the subject stays the same. For the team that runs the system, the ground moves.

Your own licence becomes AppPoints, the units IBM uses to license the suite. Your own sign-in becomes the suite's sign-in. And your servers become containers on Red Hat OpenShift, the platform that runs the suite.

If you already have TRIRIGA Application Suite, version eleven, part of that move may be behind you. But the end dates cover that product too.

### The dates

**MARK:** IBM announced the end of support on the first of October 2025. The last day for new orders was the twenty-eighth of January 2026. That has passed.

On the thirtieth of September 2026, support ended for application eleven point four and eleven point five, and for platform four point five.

On the thirtieth of September 2027, base support ends for application eleven point six and platform five point zero.

Notice that the application and the platform each have a version. Write down both. It takes a minute, and it may change your whole plan.

**CHALLENGER:** Can't we just pay for more time?

**MARK:** Some of it, yes, and the names matter.

Sustained Support can follow base support for up to five years. But regular fixes end with base support, so read IBM's terms for what's left.

Extended Support is an optional, paid extra. It covers only the first twelve months, and only for customers who also have Sustained Support.

And then there's dual support. You trade your old licence for a suite licence, which IBM calls a trade-up. Then you can run both products until the thirtieth of April 2029, up to the entitlements you bought.

IBM says that this needs no extra purchase beyond the suite subscription. But there's a condition. Once your technical move is complete, you must stop using TRIRIGA.

## Part 3 (152 words, about 1.0 min)

### Plan backwards

**MARK:** Now do the sum that most plans avoid. Start at the end.

Take an invented project. Fourteen months of work, and three months of margin. Seventeen months.

To finish by the end of September 2027, it had to start by the thirtieth of April 2026. You'd need a time machine, and IBM doesn't license one.

If it starts on the first of January 2027, the work ends in February 2028. That's five months after base support ends, before you touch the margin.

With dual support, the same project could start as late as the thirtieth of November 2027. "Could" is doing a lot of work in that sentence.

So this project needs cover for at least five months. Ask IBM to price both routes: a trade-up, or Sustained Support with Extended Support.

And don't go live at the end of the financial year. Lease figures and budgets need a quiet system then.

## Part 4 (212 words, about 1.4 min)

### Move, replace or wait

**MARK:** You have three real choices.

You can move to the suite. That fits if you use TRIRIGA widely, or if you already run Maximo. IBM documents an upgrade route. The price is OpenShift, AppPoints and some rework.

You can replace it with another product. That fits if you use only a small part. You choose freely, but you map the data again and rebuild the interfaces.

Or you can wait, with a plan, because another project must finish first. Waiting buys time. It doesn't buy a future.

**CHALLENGER:** How do we choose without a six-month study?

**MARK:** Ask which parts people really use. Many organisations bought a wide product and use two or three modules. A team that tracks a hundred leases has different choices from one that runs space, projects and maintenance together.

If you do move, check your starting point. For nine point one, IBM's compatibility page lists applications eleven point five and eleven point six as sources. Anything older needs an upgrade first.

We found no such list for nine point two, as of December 2026. So confirm it with IBM.

And if you already run Maximo for maintenance, decide which system will own locations, assets and work orders. Two applications in one suite don't merge their data out of politeness.

## Part 5 (319 words, about 2.1 min)

### Count what you built

**MARK:** Now the effort. The standard product moves with IBM's tools. Your own changes need people.

So count five things. Your workflows, your forms, your reports, your integrations and your data.

Then give each item one of three words. Retire it, if nobody uses it. Retest it, if it should work as it is. Rework it, if it must change.

### An invented estate

**MARK:** Here's a worked example. The estate is invented, and the hours are assumptions, so use your own.

It has a hundred and twenty custom workflows. The team looks honestly, and forty can go. Sixty need a test, at two hours each. Twenty need rework, at twelve hours each. That's three hundred and sixty hours.

Do the same for the reports, the integrations and the forms. The subtotal is nine hundred and thirty-three hours.

Add forty per cent for end-to-end tests and the cutover. Then add twenty per cent for the unexpected, which always finds your address.

The result is about two hundred and nine working days.

Now suppose nobody dares to retire anything. Everything that could have gone gets a test. The answer becomes two hundred and seventy-one days.

There are our sixty-two days. That's the price of being polite about old reports.

The figures leave out the platform, training and licences. But the clean-up needs no contract at all. It can start now.

**CHALLENGER:** Those hours look very neat. Do you believe them?

**MARK:** Not for your system. Take five real workflows, move them to a test system, and time the work. Your own average beats any number in an article. Including ours.

### The report that nobody owned

**MARK:** Here's how it goes wrong, in another invented case. A team moved eighty reports, and gave each one a quick look.

At the first month-end, finance used eleven of them. One was wrong.

The other sixty-nine had taken the time that those eleven deserved. So ask who owns each report before you move it. No owner, no ticket.

## Part 6 (178 words, about 1.2 min)

### Four special tests

**MARK:** Four areas need their own test.

Leases first. Take a sample with different terms, currencies and changes. Compare every payment and every balance, before and after. Finance signs the result, not the project team.

Then users. The sources we found don't fully agree on how users arrive in nine point two. Confirm it for your release.

Then documents. Count the files, and open some after the move. A drawing that's listed but won't open isn't a drawing.

And interfaces. Finance, HR and energy systems often depend on names and addresses that change with a new platform. List them early.

### Points and platform

**MARK:** On licences, one detail is easy to miss. In the nine point one licensing document, a Self-Service user takes no points. But people who only reserve rooms and desks fall under something called a Reserve. It takes twenty AppPoints for fewer than ten thousand people, and more above that. Confirm the figures for nine point two.

And if your team has never run OpenShift, put training or a managed service in the plan. That may be the larger change.

## Part 7 (100 words, about 0.7 min)

### Tomorrow morning

**MARK:** So, tomorrow morning, start with two version numbers: your application and your platform. Find both on IBM's lifecycle page, and write the date where everyone can see it.

Then export the list of your own workflows, forms and reports. Put a name beside each report, or mark it to retire.

And ask IBM for two prices, one with a trade-up and one without.

The article on the Sky Tecks website has a workbook that calculates the effort, and the latest start from each support date.

**NARRATION:** Thanks for watching. You can't move the date. You can decide how much you carry.
