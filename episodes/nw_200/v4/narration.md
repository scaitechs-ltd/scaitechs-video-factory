# Preventive Maintenance in Maximo: Pick the Right Clock, Then Read the Forecast: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"); SQL = "sequel"; PM = "P M"; CSV = "C S V"; IBM = "I B M". Read at about 150 words a minute.

Spoken words: 1453. Estimated runtime at 150 wpm: 9:41 plus a 20 s end card.

## Part 1 (89 words, about 0.6 min)

### Hook

**NARRATION:** An inspection is planned every thirty days. The team does every single one, always six days late. At the end of the year, two inspections have disappeared. No error, no red light, no missing record.

Nobody skipped a visit. The clock did it.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn which clock drives your maintenance plans, how meters and seasons change it, and how the forecast shows you an overloaded month before the work even exists.

## Part 2 (294 words, about 2.0 min)

### One checkbox, two clocks

**MEI:** In Maximo, a PM is a preventive maintenance record. It says which job to create, for which asset or location, and how often. When the date comes, a scheduled task can create the work order.

This holds for Maximo seven point six point one, and for Manage in Maximo Application Suite nine.

Open the Frequency tab, and you'll find a checkbox with a name as long as a train. "Use Last Work Order's Start Date to Calculate Next Due Date?"

Checked means fixed. The next date counts from the last target start. If the work is late, the calendar doesn't move.

Not checked means floating. The next date counts from the day the last job was completed. If the work is late, every later date moves too.

So let's go back to our inspection, which is invented. Thirty days, plus six days late, makes thirty-six days between visits. Divide three hundred and sixty days by thirty-six. Ten visits, not twelve.

**CHALLENGER:** So floating is simply the wrong choice?

**MEI:** No. It depends on what matters. For an inspection with a set date, a seasonal check, or work agreed with a supplier, the calendar matters. Choose fixed.

For a filter, the condition after the job matters. If you changed it two weeks late, you don't need another new one two weeks from now. Choose floating.

Each clock has a price. With fixed, open work orders can pile up. With floating, every delay stays in the calendar.

And floating has one more trap. It waits for a completion date. If somebody cancels the work order, there is no completion.

What happens next is something to confirm in your version. In a test system, cancel one work order of a floating PM, and look at the next due date.

## Part 3 (211 words, about 1.4 min)

### When the meter arrives first

**MEI:** A PM can also count use: hours, kilometres, cycles. And it can have both limits, time and meter. IBM Support explains the rule. The work order comes at the first of the two.

Take an invented pump. Ninety days, or five hundred running hours.

At four hours a day, five hundred hours would take a hundred and twenty-five days. So the ninety-day limit protects the pump.

At ten hours a day, the meter wins, after fifty days.

At sixteen hours a day, it wins after about thirty-one.

Why keep the time limit? Because oil and seals can age even when nothing turns. The equipment manual, or a competent engineer, sets the real numbers.

Two warnings. A meter is only as good as its readings. If nobody enters them, the meter stands still, and the job never becomes due. A very quiet way to save money, until it isn't.

The second is a field called Generate Work Order Ahead By. In July 2025, an IBM Champion reported that in versions nine point zero and nine point one it shortens the interval itself. In that example, work planned for every ten days came every nine.

So test that field before you use it, and ask IBM whether your patch level has a correction.

## Part 4 (170 words, about 1.1 min)

### Seasons and sequences

**MEI:** Two standard functions let one PM do the work of several.

The first is seasonal dates. A chiller PM can run from April to October only. You can even build "the first Monday of each month". Make Monday the only active day, and add twelve ranges, from day one to day seven of each month. A public holiday on that Monday won't stop the work order, though. So somebody still has to look at the calendar.

The second is the job plan sequence. A PM every three months can use a short job plan three times, and the big annual one every fourth time.

Here's the part that surprises people. When two sequence numbers fit, IBM says Maximo takes the highest one that divides exactly into the counter. So the annual plan replaces the quarterly plan at that visit. It isn't added to it.

If the quarterly tasks must happen on that day too, write them into the annual job plan. The View Sequence action shows which plan comes next.

## Part 5 (378 words, about 2.5 min)

### The month that didn't fit

**MEI:** Now the forecast. It's a list of the next dates for each PM, before any work order exists.

Here's an invented team. It can give two hundred and forty hours a month to preventive work. The year needs two thousand and thirty hours, and the team has two thousand eight hundred and eighty. Everybody relaxes.

Then somebody adds up the forecast by month.

In April, four groups of work fall together. The monthly round, a hundred and twenty hours. The quarterly checks, ninety. The six-monthly service, eighty. The annual overhaul, seventy.

Three hundred and sixty hours. That's a hundred and twenty more than the team has. October is too full as well, by fifty.

The yearly total was true, and it was useless. Nobody works in a yearly total.

So the team makes two moves. The annual overhaul goes to March. The six-monthly service goes to May and November.

Now no month is above two hundred and forty. No job was removed, and nobody was hired.

But look at the side effect. The first six-monthly service comes one month later, so that interval is seven months, once. Somebody has to approve that.

**CHALLENGER:** Can the planner just move any date that's in the way?

**MEI:** Not every date is yours to move. For statutory inspections and safety work, the person responsible for compliance decides, in writing. That includes moving a date earlier, because it changes every date after it.

### The forecast is not only a report

**MEI:** There's a trap here, too. A forecast looks like a harmless list. It isn't.

IBM Support explains that a forecast date takes priority over both the time and the meter frequency. The work order is created on that date.

And an IBM problem report for seven point six point one says that changes loaded with the application's CSV import are ignored when the PM has a forecast. Ask IBM whether your patch level has the correction.

So after you change a frequency, look at the forecast. If it still shows the old dates, generate it again.

And read the far end of it with care. For a floating PM, the forecast has to assume that work finishes on time. For a meter PM, it can only be as good as the average daily use. Test one before you trust its dates.

## Part 6 (156 words, about 1.0 min)

### When nothing arrives

**MEI:** Sometimes a PM creates nothing at all. It's tempting to blame the server. Look at the record first.

Is the PM active, and its job plan too? Is the asset still in service? Is today inside the seasonal dates? Has the meter really reached its limit? And if it's floating, is it still waiting for its last job?

Only then look at the scheduled task. Is it active, and did it run recently?

### Find the PMs that drift

**MEI:** You don't have to hunt for drifting PMs by hand. The article has a read-only query for DB2. It compares the planned interval with the real one, and lists each active PM whose real gap is more than ten per cent longer.

Run it on a reporting copy. Some lines will be innocent. Seasonal PMs appear, because their long winter gap is intended, and so do PMs whose frequency was changed.

For each of the others, ask one question. Would fixed be better?

## Part 7 (155 words, about 1.0 min)

### Tomorrow morning

**MEI:** Tomorrow morning, take thirty minutes.

Generate the forecast for the next three months. Add the hours by month and by craft, and compare them with the hours you really have.

Move flexible work out of any month that's too full.

Then list the active PMs with no future date, and find out why. Those are the silent ones.

Do it every month. It's half an hour, and it's much cheaper than April.

### Close

**MEI:** If you keep one thing, keep this. A maintenance plan can be active, correct on the screen, and still lose two visits a year. So don't ask only whether the PM is active. Ask which clock it's listening to.

The article on the SCAITECHS website has the query, the full checklist, and a free workbook where you can try your own months.

**NARRATION:** Thanks for watching. The teams and figures were invented. Test each setting on your own release before you rely on it.
