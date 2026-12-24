# Job Plans in Maximo That Technicians Really Use: Let the Booked Hours Correct the Plan: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"); SQL = "sequel"; PM = "P M"; IBM = "I B M". Read at about 150 words a minute.

Spoken words: 1429. Estimated runtime at 150 wpm: 9:32 plus a 20 s end card.

## Part 1 (89 words, about 0.6 min)

### Hook

**NARRATION:** Fifty-eight tasks on one job plan. All fifty-eight ticked as complete, in the last five minutes of the shift.

That's an invented case. But if you've worked in maintenance, you may have just thought of somebody.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll get a way to write job plans that technicians really read, two questions to ask your closed jobs, and a safe way to publish a better version without disturbing work that's already out there.

## Part 2 (314 words, about 2.1 min)

### Why people stop reading

**ADA:** A job plan is a recipe for a job. The steps, the people, the hours, the parts and the tools. When you apply it to a work order in Maximo, the work order gets its own copy.

This covers standard Maximo seven point six point one, and Manage in Maximo Application Suite nine.

Now, the plan says three hours, and the job takes four and a half. The plan doesn't mention a belt, so the technician walks back to the store.

After a few jobs like that, the plan is noise on a screen. And here's the sad part. The planner never hears about it, and keeps scheduling with the wrong numbers.

The cure is a loop. What technicians book on closed jobs has to come back and change the plan.

### The size of a task

**ADA:** Let's start with the writing.

A plan with one task, "service the unit as in the manual", helps nobody. A plan with sixty tasks gets ticked from top to bottom at the end of the shift. The useful size is in between.

So make something a task when at least one of four things is true. Another craft takes over. A reading is recorded. A risk must be controlled. Or somebody must be able to prove it later.

Everything else is detail inside a task.

Then a few habits. Number the tasks ten, twenty, thirty, so there's room to insert one later.

If a task says "check the pressure", add a meter to it. A meter is a field that keeps a reading with its date and time. The value becomes data, not a note.

And give the hours for each craft, not one figure for everybody.

**CHALLENGER:** And the safety steps? They make the plan very long.

**ADA:** Those are not a matter of style. A competent person writes and approves isolation and safety steps. Never shorten them to make a plan look tidy.

## Part 3 (178 words, about 1.2 min)

### Ask the closed jobs

**ADA:** So which of your plans are wrong? You don't need a workshop to find out. The closed work orders already know.

The article has two read-only queries for DB2. Run them on a reporting copy.

The first compares planned hours with booked hours, for each job plan, over the last twelve months. It uses the median, the middle value. One terrible job, the day everything went wrong, doesn't move the median the way it moves an average.

It puts the most expensive plans at the top. Many jobs, big difference.

The second finds parts that are often fetched but never planned. If a part is used on one job in four, it belongs in the plan, or in a kit. If it's used once a year, it doesn't.

**CHALLENGER:** What if booked and planned hours match perfectly?

**ADA:** Then be suspicious. If everybody books exactly the planned hours, the difference is always zero. That doesn't prove that the plan is right. It proves that people copy the number.

So check the booking habit first. Real work is never that tidy.

## Part 4 (275 words, about 1.8 min)

### The fans above the ceiling

**ADA:** Here's one plan from start to finish. The team and all the figures are invented.

They service belt-driven fans, two hundred times a year, with one job plan. The plan says three hours. The median booked time is four and a half. In this example, the average is the same.

So the plan holds six hundred hours a year. The work takes nine hundred. That's three hundred hours that nobody planned.

Then there's the belt. In sixty of the two hundred jobs, the technician goes back for one. That's a second trip of one and a half hours. Sixty trips, ninety hours.

But those ninety hours are booked on a general travel code. So the job never shows them. They're real, and they're invisible.

Three hundred and ninety hours missing from the schedule. And of course, people blamed the technicians.

What solved it was a short talk with two of them. The plan assumed that the fan was easy to reach. Most of the fans sit above a ceiling.

The person who wrote the plan had pictured a fan on the floor. With a chair next to it, probably.

So the new revision has three changes. Four and a half hours. A belt in the materials. And a task to check the access the day before.

Now be honest about the result. If the belt is ready every time, the ninety hours of second trips disappear.

The three hundred hours do not. They were always real. The difference is that the schedule can now see them.

A better plan doesn't always make the work shorter. Sometimes it just stops the plan from lying about it.

## Part 5 (208 words, about 1.4 min)

### Publish it, don't edit in secret

**ADA:** You have a better plan. How do you release it?

IBM introduced revision control for job plans in version seven point five, as an option for each organisation. When it's on, you can't simply change a plan that's in use. You create a new revision. The old one keeps working until you activate the new one.

Between those two moments, there's one step you shouldn't skip. Let a technician review it on site, with a real job in front of them. Not in a meeting room.

Then activate it. The new revision becomes active, and the old one is marked as revised.

What does that change reach? IBM's material for seven point five explains it.

A PM, a preventive maintenance record, names the job plan and not a revision. So new work uses the active one.

A new work order takes the active revision, and stores its number.

An existing work order does not change.

Please stay on that last one for a second. If your correction is about safety, it doesn't reach the work orders that already exist. You have to list them, and correct each one by hand, or create it again.

That source is an older release, so test this behaviour in your own version.

## Part 6 (184 words, about 1.2 min)

### Two mistakes

**ADA:** The first mistake is copying a plan for every small difference. An indoor pump, an outdoor pump, one different seal, and suddenly there are two plans to maintain.

Job plan conditions, also from version seven point five, copy a task, a part or a tool only when a rule is true. Ask your administrator whether the option is switched on.

But know the trap. If a conditional task isn't copied, a task that waits for it loses its predecessor, and can start too early. IBM Support advises you to define an alternative predecessor.

The second mistake is the one from the beginning. Fifty-eight tasks.

In that invented case, each audit added two or three. They were written for the auditor, and nobody tested them with the people who do the job.

The cure was a conversation. Two technicians, the planner, and the people who own safety and audit. They agreed on fourteen tasks. Each one has a reading, a risk, a proof or a change of craft.

The rest became text inside a task, or an attached drawing. Nothing was thrown away in secret.

## Part 7 (181 words, about 1.2 min)

### Tomorrow morning

**ADA:** Don't review all your job plans. Review ten a month, in one hour.

Tomorrow morning, run the two queries, and take the first ten plans.

For each plan, ask two technicians the same thing. What's wrong, and what's missing?

Set the hours near the median, not near the best day. Add the parts that one job in four, or more, really uses. Never remove a safety step on your own. And write the reason in the revision description, because in two years you won't remember.

Then do the smallest step, and the most important one. Tell the technicians what changed because of them.

People book honest hours when they see that the plan listens.

Six months later, run the queries again, and compare.

### Close

**ADA:** If you keep one thing, keep this. A job plan isn't finished when somebody approves it. It's finished for now, until the next closed job disagrees.

The article on the SCAITECHS website has both queries, the revision steps and the monthly checklist.

**NARRATION:** Thanks for watching. The cases were invented. Test revisions and conditions on your own release first.
