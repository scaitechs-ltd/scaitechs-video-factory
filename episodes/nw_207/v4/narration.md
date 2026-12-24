# Meters and Condition Monitoring in Maximo: From a Reading to the Right Work Order: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"); SQL = "sequel"; PM = "P M"; IBM = "I B M"; ISO = "I S O". Read at about 150 words a minute.

Spoken words: 1431. Estimated runtime at 150 wpm: 9:32 plus a 20 s end card.

## Part 1 (96 words, about 0.6 min)

### Hook

**NARRATION:** A technician records a bearing temperature of eighty-three degrees Celsius. Maximo saves it perfectly, with the date and the name. Three weeks later, the bearing fails.

Everybody asks why the system said nothing. The answer is a little embarrassing. Nobody had told it what eighty-three means.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn how a reading becomes one useful work order, how to choose a limit with your own history, and how to stop one old reading from creating the same job twice.

## Part 2 (307 words, about 2.0 min)

### Five links

**ADA:** That bearing is an invented example, but the gap is real. A meter only stores values. It's a notebook. Condition Monitoring is the part that compares them with a limit, and can start work.

Between the reading and the technician, there's a chain with five links.

The meter stores the value. The measurement point holds the limits. The PM, or preventive maintenance record, says what to do, or a job plan does. A scheduled task runs the check. And the work order reaches a person.

If one link is missing, the reading is only stored. No error. Just a very well documented failure.

### Three kinds of meter

**ADA:** Choose the type first, because it decides what you can do.

A continuous meter goes up. Running hours, starts, kilometres. It answers, how much has it worked? Use it for preventive maintenance by use. Not for limits.

A gauge moves both ways. Temperature, pressure, vibration. It answers, how does it feel today?

And a characteristic holds a word from a list. The oil is clear, cloudy, or dark. A bad word can start a job too.

### The measurement point

**ADA:** A measurement point joins one meter to one asset or location. For a gauge, it can hold four numbers. A warning and an action limit on the upper side, and the same on the lower side.

A public Maximo reference describes the warning as information only. It starts nothing. Confirm that in your version, and then decide who actually looks at the warnings. If the answer is "everybody", it's nobody.

The action limit can create a work order. It needs a PM or a job plan behind it, and a priority. Otherwise the work order arrives, and can't tell the technician what to do.

And the two sides can have different jobs. Pressure too high may need a valve check. Pressure too low may need a leak search.

## Part 3 (243 words, about 1.6 min)

### Which limit?

**ADA:** So where do you put the limit? Too low, and it creates noise until nobody reads the alerts. Too high, and it speaks when it's too late.

Your own history can show you the difference. Here's an invented estate. Forty pumps, one bearing temperature a week. That's two thousand and eighty readings a year.

The engineer tests two limits on last year's data, and compares them with the defects that technicians really found.

With a limit of seventy-five degrees, a hundred and four work orders, and nineteen real defects.

With a limit of eighty, twenty-one work orders, and seventeen real defects.

At two hours for each visit, that's two hundred and eight hours a year, or forty-two.

**CHALLENGER:** Eighty, then. Easy.

**ADA:** Almost. Eighty saves eighty-three visits. But it misses two defects. And the whole question is, which two?

If one of them can stop a site, or hurt somebody, the lower limit may be right for that pump. You're allowed to have different limits for different pumps.

And a competent person sets them, with the manufacturer's data, the standards for the machine and the history. My numbers are invented. They're not a guide for any equipment.

If you measure vibration, there's a new edition to know. ISO two zero eight one six, part one, published in October 2026. It takes the place of the 2016 edition, and gives general guidelines for judging machine vibration. It helps the engineer. It doesn't replace the maker's limits.

## Part 4 (188 words, about 1.3 min)

### The button and the task

**ADA:** You set the limit. You press the Generate Work Order action. A work order appears. Everybody smiles, and the project closes.

But in daily life, nobody presses the button. A cron task does it, which is a job the server starts on a schedule.

IBM Support lists three main reasons for a limit that's passed with no work order. The scheduled task is missing, or its schedule is wrong. That's the most common one. Or the PM behind the limit isn't active. Or the measurement point isn't completely filled in.

And the task doesn't run while the system is in Admin Mode.

Here's a detail to remember. The button and the task don't read the same thing. The button looks at the last reading only. The task looks at several. So if a temperature peaks and then comes back to normal, the button can miss the peak.

That comes from a request in the IBM Ideas portal, asking IBM to make both work the same way. In March 2026, IBM answered that it won't consider the change now.

So test with the task, not only with the button.

## Part 5 (303 words, about 2.0 min)

### One hot reading, two jobs

**ADA:** Now the trap that surprises most teams. One invented pump, with an action limit of eighty degrees.

First of June, sixty-two degrees. Normal.

Eighth of June, seventy-one. A warning.

Fifteenth of June, eighty-three. A work order is created. Wonderful, the chain works.

Sixteenth of June. The technician greases the bearing, and closes the work order. Good job, everybody.

Seventeenth of June. A second work order. Same pump, same bearing, same eighty-three degrees.

What happened? Nobody entered a new reading. The task ran, found the old eighty-three, and did exactly what it was told.

The IBM Ideas portal describes this. A system property prevents duplicates while the first work order is open. Once it's closed, the old reading counts again. In March 2026, IBM answered that it isn't planning a change.

The way round it is beautifully simple. Take a new reading after the repair, and enter it before you complete the work order. It stops the repeat if the value is back inside the limit.

And it's good engineering. Sixty-five degrees after greasing closes the story. Eighty-two says that grease wasn't the answer.

**CHALLENGER:** So I just type a lower number, and the second job goes away?

**ADA:** Never. Enter only what was measured. If the new reading is still beyond the limit, keep the job open, and ask a competent person whether the machine can run. The duplicate work order is annoying. An invented temperature is dangerous.

What does the annoyance cost? Say a wasted visit costs a hundred and twenty pounds, and you have twenty-five a year. Three thousand pounds. An invented figure, but the real price is worse. Those visits teach technicians to ignore Condition Monitoring.

IBM also lists older problem reports about duplicate work orders, for version seven point six point one. Ask IBM Support which fix level contains the corrections.

## Part 6 (120 words, about 0.8 min)

### Find the silent points

**ADA:** How many of your points are silent today? The article has three read-only queries. Test them on a copy, and check the column names first.

One finds action limits with nothing behind them. No PM, no job plan.

One asks whether the scheduled task is there, and active.

And one finds gauges whose latest reading is beyond the limit, with no work order since. Run that one after the task, or it will also list readings the task hasn't seen yet. It uses a table that we could not confirm on a public IBM page, and the article says so. Check it in your system.

And remember the quietest case of all. A meter with no recent readings never complains.

## Part 7 (174 words, about 1.2 min)

### Tomorrow morning

**ADA:** Tomorrow morning, start with one failure you know. One that gives a sign before it happens.

Choose the one reading that shows that sign. Test two limits on last year's readings.

Write a short job plan for the action limit, and make "new reading taken" its last task. That one line saves you from the seventeenth of June.

Check that the scheduled task runs.

Then try it on a few assets, for three months. Count the work orders, and count the real defects. If fewer than half of the visits find something, look at the limit again before you add more points. That half is a starting point for the discussion, not a standard.

### Close

**ADA:** If you keep one thing, keep this. A reading is not a warning until somebody decides what it means, and who should come.

The article on the SCAITECHS website has the queries, the full setup, and links to IBM's checklist and its answers.

**NARRATION:** Thanks for watching. Every temperature here was invented. Use the maker's limits, and a competent person's judgement.
