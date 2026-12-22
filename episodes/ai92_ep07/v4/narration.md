# 6,500 PMs and Nobody Knows Why 2,000 Exist: PM Rationalisation on the Way to Maximo Application Suite 9.2: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server") by the TTS lexicon. Read at about 150 words a minute. Text is identical to the spoken lines in scenecues.md (generated from it).

Spoken words: 1856. Estimated runtime at 150 wpm: 12:22 plus a 20 s end card.

## Part 1 (101 words, about 0.7 min)

### Hook

**NARRATION:** Six and a half thousand active PMs. Ask the estates team why two thousand of them exist, and the honest answer is: they always have.

**ADA:** I'm Ada, an AI-generated presenter.

Last time we built one strategy for one pump. Today we take a whole estate through the upgrade, without missing a single statutory date.

### What you'll get

**ADA:** Here's the plan. How PM programmes pile up, and how to measure yours.

The compliance line you draw first. Keep, replace or retire, PM by PM.

Why you migrate first and change later. The job plan standard.

A same-day switch-over runbook. And three surprises from the pilot.

## Part 2 (221 words, about 1.5 min)

### How PMs pile up

**ADA:** Meet Demo Estates: eighteen sites, thirty thousand assets,

six and a half thousand active PMs and about nineteen hundred job plans, all on Maximo seven point six, with a fixed date for the move to nine point two.

PM programmes don't get designed. They pile up. A job plan written for one site is copied to the next.

A PM is added after a failure, and never reviewed.

Plant is replaced, and its PM carries on against the new unit.

And nobody ever retires anything, because retiring feels riskier than doing too much. Ten years of that, and the programme describes the estate's history far better than its plant.

The profile turns the feeling into numbers. Forty-one distinct job plans for air handling units alone, a sure sign of copies made site by site.

Thirteen percent of active PMs that generated no work at all in two years.

And planned hours running at one point six times the hours technicians actually book.

**ADA:** Those hours are real people's time, and they're the easiest number to get wrong.

That last number comes from one read-only query: job plan labour hours, multiplied by how often each PM fires in a year, summed by class.

The trick is turning every interval, weeks, months, years, into fires per year first. The article has the full query.

## Part 3 (196 words, about 1.3 min)

### Draw the compliance line first

**ADA:** Before a single PM is classified, draw the line. Which PMs are statutory or mandatory under your compliance framework?

Here's the awkward truth. Base Maximo has no standard statutory flag. Every organisation uses its own rule: a work type, a specification attribute, a naming convention.

Demo Estates uses a work type. It tests that rule on a random sample of two hundred PMs with the compliance lead, and finds twenty-seven with the wrong work type.

Those twenty-seven are corrected through the PM application, with a reason, before anyone goes further.

A rule that's thirteen percent wrong on a sample would have been thirteen percent wrong across the estate.

Then one simple rule. A statutory PM is kept,

or swapped only for a PM that meets exactly the same requirement,

and only once the compliance lead has signed that swap off in writing.

It is never retired in this programme.

If a statutory PM looks wasteful, it goes on a separate list for the compliance lead, with evidence, and that conversation happens outside the upgrade timetable.

Deciding which requirements apply, and how often, belongs to your compliance lead. No strategy library can make that call for you.

## Part 4 (401 words, about 2.7 min)

### Keep, replace or retire

**ADA:** Every PM in the pilot classes gets one of three decisions, and a reason. A monthly air handling inspection: replace, because the strategy's condition checks cover it.

The quarterly filter change: replace it too, and let the strategy and the pressure-drop readings set the interval.

The fire damper drop test stays exactly as it is. That's a compliance duty, and strategies don't touch it.

And the weekly belt check on a unit whose fan is now direct drive? Retire it. There is no belt left to check.

Across the three pilot classes, three thousand one hundred and twenty PMs went through the workshops, at about forty PMs an hour once the team found its rhythm.

Thirty-five percent keep.

Half replace, and because one strategy-driven PM often covers several old ones, those fifteen hundred and sixty become about six hundred and ninety.

Fifteen percent retire.

The end state: about seventeen hundred and eighty PMs, covering more failure modes than before.

**CHALLENGER:** Who actually makes the keep, replace or retire call? Planners or engineers?

**ADA:** The reliability engineer is responsible. The planner and site engineer are consulted. And the compliance lead is accountable for anything statutory.

Write that down before the first workshop, so nobody argues about it in the third.

### Asset or location, class by class

**ADA:** The three pilot classes don't behave alike. Air handling units sit in fixed plant-room positions and are replaced like for like.

Hot-water calorifiers too. Both get location strategies.

But the heating pumps come from a spares pool and move between plant rooms, so their strategies stay on the assets.

One estate, both answers. Decide per class, never once for the whole organisation.

### Migrate first, change later

**ADA:** Three options. Move everything unchanged and review later: lowest risk on the day, but the waste comes with you, and decisions get harder after Go-Live.

Review every PM against strategies before the upgrade: there's never enough time.

Or the middle path: carry everything across unchanged, make the keep, replace or retire decisions now, and roll the replacements out in waves once you're past Go-Live.

The decisions come before the move. The changes come after it. Nothing stops on the first Monday.

The decisions live in a programme register, not in a new custom field. PM and site, decision and reason, owner, wave, compliance sign-off, and the date it was done.

A custom field would need to migrate, survive upgrades and be cleaned up afterwards. A register dies happily when the programme ends.

## Part 5 (130 words, about 0.9 min)

### Standard before you generate

**ADA:** Generating job plans quickly only helps if they all look the same. That's why the team signs off a job plan standard before a single job plan is generated.

One naming convention. One task structure, from permit and isolation through to reinstatement.

Crafts and durations taken from real timesheets, not from old job plans.

Clinical access windows by area, because a ventilation shutdown in an operating theatre isn't scheduled like one in an office.

And every reading task names its meter, so the readings feed condition analysis later, instead of disappearing into a work log.

The standard is signed by the estates lead and the compliance lead before the first job plan is generated.

Changing it afterwards means regenerating everything already built, so it's worth an extra week up front.

## Part 6 (230 words, about 1.5 min)

### The same-day switch-over

**ADA:** The first wave is air handling units at two sites, and its runbook fits on one page.

Two weeks before, every new PM gets a first due date that lines up with the next due date of the PM it replaces.

A week before, the compliance lead confirms the wave in writing,

PM by PM for anything statutory, so nobody discovers on the day that a fire damper test was in the wrong list.

On the day itself, the old PMs go inactive and the new ones go active, in the same session.

Then run a duplicate check before anyone goes home.

**ADA:** The check takes a minute, and it's the last thing done before the wave is called complete.

The check looks for any location or asset in the wave with more than one active PM on the same frequency. The answer must be zero.

A week later, someone checks the first generated work orders on site.

After ninety days comes the first quarterly review: coverage, the trend in corrective work, and booked hours against planned.

**CHALLENGER:** Wouldn't a week of overlap be safer?

**ADA:** It feels safer. In practice it gives you duplicate work orders on the same plant, technicians choosing one at random, and a compliance report that can't say which one counts.

A gap is worse still. So: one day, one session, and the duplicate check before anyone leaves.

## Part 7 (577 words, about 3.8 min)

### Waves two and three

**ADA:** After wave one, the constraint isn't software. Demo Estates has two engineering days a month for this programme, so the waves are sized to fit, not to impress.

Wave two takes air handling units to the remaining sites, using the same strategy and standard.

Wave three adds calorifiers and pumps.

After that, the next classes are chosen by risk, not by how easy they look.

And no wave starts until the previous one has passed its ninety-day review. That single rule stops a programme outrunning its evidence.

The number to watch at every review is hours booked against hours planned. At the start it was one point six to one.

If a wave pushes it below one, the new job plans are too optimistic, and the standard needs correcting before the next wave copies the mistake.

### Three surprises from the pilot

**ADA:** Three things surprised the team. First, at a leased building, Demo Estates still held PMs for rooftop plant its landlord maintains.

Check who is responsible for each piece of plant before any strategy goes near it.

Second, generated job plans assumed a two-hour ventilation shutdown that clinical teams simply couldn't give. Access constraints belong in the standard, not in a planner's head.

Third, the first job plans generated in test didn't include the permit and isolation steps.

A mitigation activity understands how the equipment fails. It knows nothing about how your site keeps people safe.

So every generated job plan gets a human review against the standard before activation, every time, and the reviewer's name goes in the register.

And the results, invented for teaching: air handling job plans drop from forty-one to eight.

Active PMs on the pilot classes, from three thousand one hundred and twenty to about seventeen hundred and eighty.

Strategies now cover eighty-four percent of pilot locations, and not one statutory PM was missed.

### What the assistant sees afterwards

**ADA:** There's one more payoff, and it links back to where this series started. Ask the Maximo Assistant what's due at a site next week.

Before the programme, the honest answer included three overlapping PMs for one air handler, and belt checks on fans with no belt.

After wave one, the same question returns a short list that a technician recognises as real work.

The assistant didn't get smarter. The records got truer.

That's the quiet argument for doing this work during the upgrade.

Every AI feature we've covered, from the assistant to Condition Insight to Reliability Strategies, reads the same PM programme. Fix it once, and every one of them improves.

### Recap, and where to go next

**ADA:** Five rules to take back. Draw the compliance line first, and test the rule on a sample before you trust it.

Make the decisions before the move, and the changes after it. Agree the standard before you generate anything.

Keep decisions in a register, not a custom field. And switch over on the same day, in one session.

That closes this series.

The thread through all of it is the same: the AI is only as good as the records underneath,

and the upgrade is the best chance you'll get to put them right.

And if the platform move itself is still ahead of you, our companion series on moving to Maximo Application Suite nine point two starts with a four-minute map of the whole route.

The full guide for this video, with the queries and the runbook, is on the Sky Tecks website.

**NARRATION:** Thanks for watching. Check every step against IBM's documentation for your release, and with your own compliance lead.
