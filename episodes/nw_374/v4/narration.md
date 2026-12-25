# Missed Visits: Recover a Planned Maintenance Backlog Without Hiding It: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; CAFM = "CAF M". Read at about 150 words a minute.

Spoken words: 1463. Estimated runtime at 150 wpm: 9:45 plus a 20 s end card.

## Part 1 (98 words, about 0.7 min)

### Hook

**NARRATION:** It's the first of December. A maintenance team has three hundred and twelve overdue visits. Somebody sorts the list by date, takes a deep breath, and starts at the top.

Please don't.

**MARK:** I'm Mark, an AI-generated presenter.

That's the wrong order. And part of that list shouldn't be done at all.

I'll show you how to sort a backlog, how to work out when it really ends, and how to keep records that you won't have to apologise for later. The team and its figures are invented. An authorised and competent person decides what's safe for your equipment.

## Part 2 (261 words, about 1.7 min)

### How it got there

**MARK:** Here's what happened. The team lost two of its six people for three months. Repairs still got done, because people complain when they aren't. Planned visits don't complain. They just slip, quietly.

The total is three hundred and seventy-eight hours of work. Now let's make it smaller, honestly.

Take a fan with a monthly check. September, October and November are all open. Nobody can do the September check in December. One visit tells you the state of the fan today. Three visits tell you the same thing, three times.

So keep the latest open visit for each asset and task. The older ones are covered by it. They stay in the record, as missed.

### Three lanes

**MARK:** That gives us three lanes.

Lane one is work with a maximum interval. That's a limit between two visits, and it comes from a law, a written scheme, an insurer or a manufacturer. In our team, that's forty-five visits. They go first.

Lane two is the rest of the real work, in order of risk. A hundred and forty-seven visits.

Lane three is the visits that a later one covers. A hundred and twenty of them, worth sixty hours.

The article has a query that does this first sort. It proposes, and a person decides. An older visit isn't covered if its content was different, or if each visit must take its own sample or reading.

And the query sees only open visits. If October is open but November was done, October still shows up. So look for a later completed visit before you plan it again.

## Part 3 (298 words, about 2.0 min)

### The lane that can't wait

**MARK:** Lane one needs a phone call today. If work is under a legal limit, ask the competent person what to do about the missed interval. Ask whether the equipment may stay in use until the visit. Don't wait for a beautiful plan.

Here's an example from Great Britain. A passenger lift in an office carries people at work. It needs a thorough examination every six months, unless an examination scheme says otherwise. Most pressure systems need examinations too, at the intervals in a written scheme.

A maintenance visit doesn't replace either of them. So never mark an examination as covered by a service.

### Shrink it a bit more

**MARK:** For ordinary checks, there are other honest savings. Is the yearly service due in two weeks, and does it contain the monthly checks? Bring it forward, and do both. That one isn't for lane one.

Has the asset been removed? Check before you drive there. A long backlog often has ghosts in it.

And perhaps somebody did the work, and the task just stayed open. Ask for the report, then close it with the real date.

### An order for lane two

**MARK:** Lane two has no limit to guide you, so ask what happens if the thing fails. Harm, a stop, or only a nuisance?

Then ask whether anyone would notice. A broken heater brings a call within an hour. A standby pump that won't start brings nothing at all, until the day you need it. The visit is the only way to find out, so it matters more.

Look at the last finding as well, because a weak asset can't wait. And ask how late the visit is, compared with its normal interval. A weekly check that's twenty-one days late has missed three full intervals. A yearly service that's twenty-one days late has used about six per cent of one.

## Part 4 (239 words, about 1.6 min)

### When does it end?

**MARK:** Now the sum that most plans leave out.

Lanes one and two hold a hundred and ninety-two visits, and three hundred and eighteen hours. But late visits also find faults. This team expects a two-hour repair on one visit in ten. That adds about thirty-eight hours. So the real task is three hundred and fifty-six.

The team works a hundred and fifty hours a week. Three hundred and fifty-six divided by a hundred and fifty is a bit over two weeks. Sorted!

**CHALLENGER:** That sounds too good. Who does the new work?

**MARK:** Exactly. New planned visits take eighty hours a week. Repairs take fifty. That leaves twenty. And only the spare hours reduce a backlog.

Three hundred and fifty-six divided by twenty is about eighteen weeks. Without help, this team is behind until April.

That's the number to show a manager. "We're a bit behind" gets a nod. "We're behind until April" gets a decision.

With a contractor who adds twenty-five hours a week, it takes about eight weeks. If the team also pauses ten hours a week of low-risk work, it takes about six and a half.

If you do pause work, write down which tasks, who agreed, and the date when they start again. Otherwise you've just built the next backlog.

And check the spare hours first. If new work takes everything, the backlog never ends. No plan can repair that. You need more hours, or fewer visits.

## Part 5 (285 words, about 1.9 min)

### The tempting afternoon

**MARK:** Under pressure, someone will suggest closing the hundred and twenty older visits as completed. By the end of the afternoon, the numbers look clean.

They're also false. And a false record is worse than a gap that you can explain.

So close each one with the truth. If it was done late, write the real date and the finding, and count it as late. If a later visit covers it, write the number of that visit, and count it as missed.

If nobody could get in, write who was asked, and when. That's missed as well. And if the asset is gone, write the removal date. It leaves the count only if it was removed before the visit was due.

Most systems let an administrator add these reasons. If yours doesn't, agree on a fixed first word in the notes, so that you can search for it.

### The gap behind the green report

**MARK:** After the recovery, every task is closed, and the report says a hundred per cent. Lovely. But it doesn't show how long an asset had no visit.

So measure the gap. The article has a second query for it. It compares each visit with the one before, and it counts the time since the last visit too.

In a small test, one asset had a limit of thirty-one days. Its visits were on the tenth of August and the twentieth of November. That's a hundred and two days.

Its last task is closed, so a status report shows nothing. But those hundred and two days are still a fact. It's better if you find them before an auditor does.

One blind spot. An asset with no completed visit at all isn't in that list. Look for those separately.

## Part 6 (152 words, about 1.0 min)

### Don't build the next wave

**MARK:** The team has one more trap waiting. Sixty yearly services were due on the first of November. The team does all sixty in January.

If each schedule counts from the completion date, all sixty come back next January, on top of the normal January work. You haven't removed the peak. You've booked it again.

So check the next due date of every recovered visit. Then look at the hours for each month of next year. Where a month is too full, move visits earlier. An earlier visit never makes the gap before it too long. But check the date rule for the visit after it.

**CHALLENGER:** And why did nobody say anything in week two?

**MARK:** That's the question for the review. A simple rule helps. When the overdue hours pass one week of the team's spare time, the planner tells the manager. Here, that's twenty hours. The problem would've been visible in September.

## Part 7 (130 words, about 0.9 min)

### One sum for tomorrow

**MARK:** Tomorrow, do one sum. Take the hours your team has in a week. Subtract the new planned visits, and the repairs. What's left is your spare time.

Then divide your overdue hours by it. If the answer frightens you, good. Now you can take it to somebody who can help.

And if any overdue visit has a legal limit, tell the competent person before you do the sum.

### Close

**MARK:** A backlog isn't a crime. Hiding it is what hurts.

Both queries, the closing reasons and a checklist are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The team and the figures were invented. The queries ran on a small test database, not on a maintenance product, so adapt them and test them on a copy from your own release.
