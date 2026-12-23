# Maximo for Nuclear Power: How to Assess and Upgrade an Industry Solution: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1541. Estimated runtime at 150 wpm: 10:16 plus a 20 s end card.

## Part 1 (134 words, about 0.9 min)

### Hook

**NARRATION:** A tester opens the new system, picks a schedule, and checks the date of the next test. Day ninety. The old system also says day ninety. The tester writes "passed", and moves on.

Three tests later, the date is twelve days out.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. It's a method for the IT side, and it isn't nuclear safety advice. Decisions about safety, limits, tests and records belong to the licence holder, its competent persons and its regulator.

No real plant is described here, and all the figures are invented. You'll see how a date can move without any data changing, how to prove that yours didn't, and why the people who check should never be the people who built it.

## Part 2 (180 words, about 1.2 min)

### Late is an event

**MARK:** In most plants, a routine check can wait a week. In a nuclear plant, some checks have a fixed limit, and the plant has to act when that limit passes.

The maintenance system calculates those dates. It reminds people, and it keeps the proof that the work was done.

Maximo for Nuclear Power is IBM's industry solution for this. IBM's overview describes six areas that matter here.

Technical specifications: the limits, and what to do when one isn't met. Surveillance: the required tests, and their dates. Duty stations, for shifts, readings and turnover. Lineups, which record the position that equipment has to be in. Clearances, for releasing equipment safely for work. And condition reports, for problems and what was done about them.

### Test the chain

**MARK:** It's tempting to give each area to a different tester, and tick six boxes.

But they lean on each other. A clearance can take equipment out of service. That can start a limit in a technical specification. So the interesting faults may sit between two screens that both work.

Test the chain, from one end to the other.

## Part 3 (222 words, about 1.5 min)

### What we could confirm

**MARK:** In December twenty twenty-six, IBM's public pages show patches for a nine point two version of the solution.

We found no public table with the oldest version that may move directly. Ask IBM in writing. Ask also which functions are still classic screens, which ones exist on mobile devices, and what's supported on a network with no internet access. For some of you, that last question may matter most.

### The question that takes months

**MARK:** Each country has its own regulator and its own rules. The United Kingdom gives a clear public example. The Office for Nuclear Regulation publishes the standard conditions that belong to a nuclear site licence. One of them covers documents and records. One covers operational records. Another covers inspection, maintenance and testing.

For planning, we read them like this. Old records stay complete and readable. Logs and readings are part of the evidence. And schedules and results have to survive the move. That's our reading, and not a statement of the law.

**CHALLENGER:** We're changing a software version. Surely nobody needs to approve that?

**MARK:** I can't tell you, and neither can your supplier. Ask the licence holder's own specialists whether the change needs an assessment or an approval before it starts. That question alone can take months. So it goes first, before the plan, and before the budget has a nice round number in it.

## Part 4 (190 words, about 1.3 min)

### Two ways to count

**MARK:** Back to our tester, and the date that was right.

There are two common ways to calculate the next date. One counts from the day that was planned. The rhythm is fixed, whatever happens. The other counts from the day when the work was completed. So every delay pushes everything that comes after it.

Take an invented test, planned every ninety days. And let's say that it's always done four days late.

The first test is due on day ninety, both ways. No difference at all.

The second is due on day a hundred and eighty if you count from the plan. If you count from completion, a hundred and eighty-four.

The third, two hundred and seventy, or two hundred and seventy-eight.

And the fourth, three hundred and sixty, or three hundred and seventy-two. Twelve days.

So if the new system counts in the other way, the first date can still be perfect. That's the one everybody checks.

**CHALLENGER:** How many should we check, then?

**MARK:** At least four cycles, in both systems, for every schedule that belongs to a required test. By the fourth, a small delay has nowhere to hide.

## Part 5 (267 words, about 1.8 min)

### Thirty-one out of two thousand, four hundred

**MARK:** How would a system start counting in another way? It doesn't need a dramatic reason.

In our invented plant, there are two thousand, four hundred schedules. After the load, there are still two thousand, four hundred. But thirty-one dates are different.

The team looks into it. The load template had a column missing, the one that says how to count. The template didn't complain. So the new system used its default value for those schedules, and the default was the other way.

They added the column, loaded the schedules again, and compared four cycles. And then they did the thing that I like best. They compared every column of the table. Not only the ones that people remembered, because the missing one was a column that nobody had remembered.

### Two queries, in the right order

**MARK:** The article has two queries for this. They only read, and they ran on empty test tables, not on a real system.

Start with the short one. It counts how many schedules use each way of counting. Run it on both systems. If the numbers differ, stop. No date after that can be trusted.

If they agree, compare the schedules line by line anyway, because two errors can cancel each other.

And remember that required tests may also have dates in the solution's own tables. Find those, and add them.

**CHALLENGER:** What about the dates that somebody extended by hand?

**MARK:** Good catch. They're in the longer query. It shows the extended date, and whether the next one moves with it. If the number of dates extended by hand keeps rising, that's worth a conversation. With or without an upgrade.

## Part 6 (300 words, about 2.0 min)

### A record is only as good as its links

**MARK:** Now the proof. One test leaves a chain of records. The requirement says why it exists. The schedule says when. The work order says who did it. The result holds the values and the decision. And if something was wrong, there's a condition report.

Take a sample of completed tests, and follow that chain in the new system. Open the attachments too.

Look at the names. A signature from ten years ago must show the person who signed, even if they've left.

And decide now how long the old system stays readable, who may open it, and who pays. After the cutover, everyone's keen to forget it.

One more thing. A copy of production is as sensitive as production. It has the same classification, and the same rules for access. So don't send it to an outside service. A log file or a screenshot for a support case can hold the same information. Agree who checks them before they leave.

### People who didn't build it

**MARK:** The article has an invented plan of fifty-two weeks. Nine of those weeks are for something that a normal upgrade doesn't have. Independent verification.

People who didn't build the system repeat the comparison, with their own queries.

**CHALLENGER:** That sounds like paying for the same test twice.

**MARK:** If they used the same queries, it would be. The point is that they don't. Whoever forgot a column in the template will probably forget it in the test as well. Somebody else has a chance to notice.

Then the decision. And the cutover, outside a plant outage. During an outage, the system has the most work, and people have the least time to find an error.

If you'd also like to simplify, a safe order is to upgrade first, and simplify later. Change two things at once, and every difference has two suspects.

## Part 7 (248 words, about 1.7 min)

### Signs to look for

**MARK:** Some signs are small, and deserve to be taken seriously.

Somebody does a required test from a private list, because they don't quite believe the screen. Or two reports give you two numbers for overdue tests. Ask which one is right, and see how long the silence lasts.

As for AI, keep it to the preparation. It can compare schedules, or sort old condition reports by subject, where the classification of the data allows it. It doesn't set a due date. It doesn't judge a limit. And it doesn't replace the independent check.

### Tomorrow morning

**MARK:** Tomorrow morning, take one schedule that matters, in the system you have today. Find out how it counts: from the plan, or from completion.

Then ask two colleagues the same question, without telling them the answer. If you get two different replies, you know what to write down first.

After that, work out four dates by hand. Keep them. In the rehearsal, those four dates will be worth more than a hundred green ticks.

And send that question to the licence holder's specialists. It has the longest way to travel.

### Close

**MARK:** The queries, the plan and the checklist are in the article on the SCAITECHS website.

Our tester wasn't careless. They checked the date, and the date was right. They only stopped three dates too early.

**NARRATION:** Thanks for watching. The plant and its figures were invented. Never share details of a real plant to ask for help. For your own site, follow the licence holder's procedures.
