# The Last Day of IBM Control Desk: Your Options and the Move to Maximo IT: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"); CAFM = "CAF-M"; IT = "I T". Dates are worded to hold before and after 31 December 2026: keep them so. Read at about 150 words a minute.

Spoken words: 1427. Estimated runtime at 150 wpm: 9:31 plus a 20 s end card.

## Part 1 (104 words, about 0.7 min)

### Hook

**NARRATION:** IBM set two final dates for Control Desk, and they sit one day apart.

The thirtieth of December 2026 is the last day you may run it side by side with its successor. The thirty-first is the last day of any support at all. If your plan relied on the overlap, it was never an extension.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

In the next few minutes you'll get three ways forward, one question that points to the right one, and an honest look at what the move to Maximo IT involves.

## Part 2 (324 words, about 2.2 min)

### What really ends

**ADA:** IBM Control Desk is a service desk built on the same foundation as Maximo seven point six. Teams use it for incidents, changes, service requests and IT assets.

Its support closed in stages, on dates IBM published.

IBM stopped selling it in April 2024. Standard support ran to the end of September 2025.

Then came Extended Support, optional, for one year only. That finished at the end of September 2026.

Sustained Support is the last stage, and its final day is the thirty-first of December 2026.

From the first of January 2027, IBM lists no support options, no fixes, no security updates and no compliance updates.

**CHALLENGER:** So does it simply stop working the next morning?

**ADA:** No. Nothing switches itself off. The system you open on New Year's Day 2027 is the one you closed the day before, and that's what makes it easy to ignore.

The risk grows quietly instead.

A new weakness gets no fix. An auditor can write up an unsupported system as a finding. The next browser, database or Java update can break something. And the people who know the product move on.

Remember what lives in a service desk. Names, devices, the history of every failure, and passwords that somebody should never have typed into a ticket. Often it's open to every employee.

### Two dates people mix up

**ADA:** Now the overlap. Dual support is for customers who traded their Control Desk licence for a Maximo IT licence. IBM's terms let them run both up to the thirtieth of December 2026, and no longer.

The cover is thin. Only version seven point six point one point five, only fixes that already exist, and no security fixes.

And once the technical migration is complete, you must stop using Control Desk, even if you finish before that date.

One more trap. Maximo Asset Management, the maintenance product, has a longer lifecycle. If you run both, check each one separately. They look like twins. They don't share a calendar.

## Part 3 (178 words, about 1.2 min)

### Three ways forward

**ADA:** IBM points customers to Maximo IT, which is part of Maximo Application Suite. It's one option. It isn't the only one.

The first way is that move. You keep the data and the workflows, and IBM documents the path. In return you need OpenShift, the Red Hat platform the suite runs on, and AppPoints, the units IBM uses to license it.

The second way is another service desk. You're free to choose. But you migrate or archive the data yourself, and you rebuild any links to Maximo assets.

The third way is to keep Control Desk for a short time. That's a bridge, not a home. No IBM support, so it needs isolation, monitoring and an end date in writing.

So how do you choose? Ask one question. How closely are your tickets tied to assets?

If an incident on a pump, a lift or a control panel becomes a work order, that shared data has real value, and Maximo IT keeps it.

If your desk only resets passwords and orders laptops, a separate product may be simpler.

## Part 4 (221 words, about 1.5 min)

### Two invented teams

**ADA:** Let's try that question on two teams. Both are invented, and so are all their figures.

Team A has six thousand tickets a year. Three thousand three hundred name an asset. That's fifty-five per cent.

Fifteen hundred became work orders. One ticket in four.

Team B is busier: nine thousand tickets. But only two hundred and seventy name an asset, three per cent, and ninety became work orders. One in a hundred.

Same product, same end date, two different jobs.

Team A looks at Maximo IT first, because it would lose a link it uses every day.

Team B compares other service desks first. Otherwise it would pay for a platform mainly to reset passwords.

**CHALLENGER:** Is there a percentage where the answer flips?

**ADA:** No, and please don't put one on a slide. These figures aren't a limit or a rule. Cost, skills and dates still count. The number only tells you which conversation to have first.

You can get your own number with one read-only query. It's in the article, written for DB2, with the changes for Oracle and SQL SERVER. Run it on a test copy first.

Two things it won't show you. Changes are stored with the work orders, not with the tickets. And links that somebody made later, by hand, sit in a separate table of related records.

## Part 5 (291 words, about 1.9 min)

### What the move involves

**ADA:** Suppose you're closer to Team A. What does the move look like?

It isn't an upgrade in place. You build the new platform first, then bring the database to it.

Bring Control Desk to seven point six point one point five. Install the suite on OpenShift. Deploy Maximo Manage, the core application, and add Maximo IT to it.

Then comes the job to plan real time for: rebuilding the integrations. And after that, testing with the people who really use it.

Check the versions on the day you plan. The suite and OpenShift versions on IBM's upgrade page are older than Maximo Application Suite nine point two. Confirm the supported combination with IBM.

### What stays behind

**ADA:** A lot travels with you: the data, the screens, the workflows, the scheduled tasks, and your customisations, packed in an archive.

Four things don't.

Integration definitions stay behind. You configure them again. Monitoring tools, email and the staff directory all feed a service desk, so list them early. Calls coming in over the web need an API key, a kind of pass for software, on the new platform.

The database brand can't change on the way. You can't use this upgrade to go from Oracle to DB2. If you want both, plan two projects.

Archived data needs a separate tool.

And the old Service Portal is replaced by one called Self Serve. That's the piece your employees actually see. Nobody in the business will notice your new servers. Everybody will notice the new button. So plan the communication, and a short pilot.

Last, the licence. Maximo IT needs a licence key and AppPoints. Count the people who work in the tool separately from those who only raise a request, and ask IBM how your own entitlement is counted.

## Part 6 (152 words, about 1.0 min)

### The mistakes

**ADA:** The classic mistake is the temporary system with no end.

It starts innocently. Three months, just until the new desk is ready. Nobody owns the exception, nobody writes a date, and two years later it's still there when a browser update breaks the approval screen.

**CHALLENGER:** But what if we really do need it for a few more months?

**ADA:** Then treat it as a controlled exception, not as normal business.

A named owner in the business accepts the risk in writing. The system can't be reached from the internet. Only the people who need it can get in.

Backups are taken, and somebody has tested a restore. Somebody also watches the logs for unusual sign-ins.

And there's an end date, with a budget. A date without a budget is a wish.

The second mistake is to start with an installation, or with a product demonstration. Without your own facts, every demonstration looks convincing.

## Part 7 (157 words, about 1.0 min)

### Tomorrow morning

**ADA:** So tomorrow morning, open a blank page and write a short decision paper. Five questions.

How many incidents, changes and requests in the last twelve months?

How many refer to an asset, or become a work order?

Which systems send data in, and which take it out?

Which records must you keep, and for how long?

And last, the route: Maximo IT, another product, or a short bridge?

Answer the first four and the fifth gets much easier.

Then use IBM's page of upgrade questions as the agenda for your first call. You'll have a better meeting than most.

### Close

**ADA:** If you keep one thing, keep this. The software won't tell you when its support ends. It'll just keep opening tickets. So somebody has to own the date.

The article on the SCAITECHS website has the query, the bridge checklist and every IBM source.

**NARRATION:** Thanks for watching. Check the dates and the versions with IBM before you decide.
