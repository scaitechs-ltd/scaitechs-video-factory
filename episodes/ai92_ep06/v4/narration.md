# 119 Failure Modes for One Pump: Reliability Strategies in Maximo Application Suite 9.2, End to End: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server") by the TTS lexicon. Read at about 150 words a minute. Text is identical to the spoken lines in scenecues.md (generated from it).

Spoken words: 1828. Estimated runtime at 150 wpm: 12:11 plus a 20 s end card.

## Part 1 (105 words, about 0.7 min)

### Hook

**NARRATION:** IBM's reliability library gives one water pump a hundred and nineteen failure modes.

The finished strategy kept four. Choosing those four is the whole job.

**ADA:** I'm Ada, an AI-generated presenter.

Today we take one pump through Reliability Strategies in Maximo Application Suite nine point two, from the library to draft PMs, including the button IBM's documentation says isn't there yet.

### What you'll get

**ADA:** Six parts. The library and its vocabulary. What nine point two added.

A worked cut from a hundred and nineteen failure modes to four. The duty and standby trap.

Asset or location. And the traps a practitioner found when they ran it end to end.

## Part 2 (392 words, about 2.6 min)

### The library and its words

**ADA:** Reliability Strategies starts from an IBM library of asset types, each with failure modes, mitigation activities and boundaries, across operating contexts.

In the lab we'll follow, the failure-mode picker showed more than ten thousand rows, and the pump configuration alone carried a hundred and nineteen failure modes and ten mitigation activities.

Thirty seconds of vocabulary saves hours of confusion. A failure mode is a component, a mechanism and an influence. Bearing, wear, lack of lubrication.

An action is a task with a frequency, by time or by meter.

A mitigation activity groups the actions you'd schedule together.

And the mitigation activity is where job plans and PMs come from.

One architecture point before you start. The library is read-only content from an IBM cloud service. Even if Maximo runs on your own servers, it needs to reach that service.

Raise the firewall request early. On a locked-down network it can take longer than the whole pilot.

### What nine point two added, and one honest caveat

**ADA:** Reliability Strategies nine point two was released on the twenty-fifth of June. First, you can apply strategies to locations, and track implementation against them.

Second, you can create, manage and link job plans, PMs and master PMs directly from mitigation activities.

And an implementation dashboard shows coverage and gaps.

That dashboard is the first thing your reliability lead will open every Monday,

so decide now what coverage means for you: every critical location with a complete strategy, or every class with at least one.

There's AI here too. The AI Service's F M E A template suggests boundaries and failure lists, and IBM's documentation now points that template to gpt-oss one-twenty-b.

Treat the suggestions like a junior engineer's first draft: useful, fast, and checked before anyone relies on them.

**CHALLENGER:** So I can generate PMs from a strategy on nine point two today?

**ADA:** Here's the honest caveat. According to the practitioner's write-up, IBM's documentation places job plan and PM generation from a mitigation activity in Manage nine point three, on a completed strategy.

We couldn't confirm that page ourselves, so treat it as reported.

The practitioner lab did it on nine point two, in a draft strategy, and it worked.

Even the final status name differs: the documentation says active, the lab screens say complete.

So test it in your own build, on a copy of real data, before you plan a whole programme around one button.

## Part 3 (522 words, about 3.5 min)

### Profile one class first

**ADA:** Before you open the library, profile the class you'll pilot, with read-only queries on a replica. Four counts are enough.

Active PMs on the class, and whether each sits on an asset, a location or a route.

How many distinct job plans the class uses. More than five for one plant type usually means copies made site by site.

PMs that generated no work at all in two years.

And the share of closed corrective work with failure codes, because that's the evidence you'll score occurrence against.

Store the results with the date. They're your baseline, and in a year they're the only proof the strategy changed anything.

### From 119 to 4

**ADA:** Now the cut. Each failure mode gets three scores from one to ten: severity, occurrence and detectability.

Multiply them, and you get a risk priority number between one and a thousand.

**ADA:** In the workshop, that means three people agreeing three numbers, one failure mode at a time.

The lab used three bands. Low, from one to ninety-nine. Medium, a hundred to a hundred and ninety-nine.

And high, from two hundred up.

Most library modes simply don't apply to your duty, your environment or your design. Those go first, with a reason.

The lab kept four: oil degradation, bearings, the mechanical seal, and the impeller.

Then each mitigation activity brings the number down. The final number is the risk you expect once the activity is in place. Oil, from three hundred and thirty-six to eighty-four.

Bearings, a hundred and sixty-eight to eighty-four.

The seal, a hundred and sixty-two to fifty-four. The impeller, seventy-five to forty-five.

Two warnings from the lab. Maximo multiplies the scores, but it doesn't check them. The final number is your forecast, not something Maximo derived from the actions.

And look at every severity of nine or ten on its own, whatever its RPN. A rare catastrophic failure can hide in the low band.

The result: four failure modes, and four mitigation activities.

Monthly condition monitoring, a two-yearly oil change, an annual performance test, and a seal modification. And draft PMs, created from a master PM.

### Your own studies, and the duplicate trap

**ADA:** Many teams already have failure mode studies, usually in spreadsheets owned by two engineers. Reliability Strategies lets you build custom strategies from them.

The natural move is to duplicate the closest library strategy and adjust it. Here's the catch the lab found.

Duplicating a library strategy copies all hundred and nineteen failure modes with it. You then delete a hundred and fifteen of them, one by one, with a reason each.

That's still the right move when there's no exact match, like a reversible tunnel fan the library doesn't know.

Just plan the time for the cut, and keep the reasons. An auditor will ask why a mode was removed, and "it was the default" isn't an answer.

Who does the cut matters more than the tool.

Put a reliability engineer, an experienced technician for that plant, and the person who owns the budget in one room for half a day per class.

The technician knows which failures actually happen. The engineer scores them. The budget owner hears the trade-offs first-hand, so nobody re-opens them later.

## Part 4 (189 words, about 1.3 min)

### Duty and standby

**ADA:** Here's the trap that will cost you money. The lab's station has duty pumps running about twenty hours a day, and a standby running about two.

One master PM gives every pump the same interval.

Monthly is right for the duty pumps.

For the standby, it's roughly ten times too often by running hours. Across a dozen standby pumps, monthly visits add up to about a hundred and forty a year. The library's interval would need fewer than a dozen.

The library itself suggests one to two years for that standby duty.

So give standby units their own PM, or their own strategy,

and keep the duty and standby roles visible in the location hierarchy so the next engineer can see why.

Multiply that across a few hundred stations and it's a real number of wasted visits.

**ADA:** Some teams reach for a smarter trigger instead.

**CHALLENGER:** Wouldn't a meter-based PM on run hours solve that automatically?

**ADA:** It would, if the run-hour meter is read reliably.

On many estates it isn't, and a meter-based PM on a silent meter never fires at all. Check the meter before you trust the trigger.

## Part 5 (172 words, about 1.1 min)

### Asset or location?

**ADA:** Nine point two lets you put a strategy on a location, so now you have to choose. On the left, an air handling position in a plant room.

On the right, a circuit breaker that travels through a repair shop between sites.

The air handler's risk is the function at that position. Units come and go. That's a location strategy.

The breaker's risk travels with the unit. That's an asset strategy.

Here's our rule of thumb. Put the strategy where the work order would be raised if the equipment failed tomorrow.

Five questions settle most classes. What carries the risk? How are units replaced? Where do you read history? Where are PMs planned today? And who owns the decision?

If the answer changes from site to site, fix the hierarchy before you build the strategy, not after.

A location strategy on a messy hierarchy just spreads the mess faster.

Check that each air handler sits under its plant room, and each plant room under its building, before the first strategy is applied.

## Part 6 (293 words, about 2.0 min)

### Traps from the lab

**ADA:** The lab found traps worth a table. Library failure modes arrive with the influence named "Copy of Normal wear". Rename them at once, or every report says copy of.

Without RPN categories set up, there are no colours, so set your bands first.

The apply mitigation activity action stays greyed out until a job plan is linked.

Error B M X A A fifty-six-oh-nine means an item is pending or obsolete at organisation level.

B M X A A fourteen-seventy-seven means the AI Service can't be reached.

And job plans and PMs arrive as drafts, so activation is a decision, not a side effect.

Two subtler ones.

The wear-out pattern showed random for all four modes,

even where the library gave a five-year life for oil. Check it by hand.

And a protection rating of high on the strategy tab doesn't confirm the interval,

that the actions are in place, or that the work was ever done. It's a label, not evidence.

Evidence is a completed work order with a reading in range.

Security comes in four groups: reliability strategies, strategy builder, strategy implementer, and strategy viewer. Builders create; implementers apply but can't edit.

And normal site security still applies. If a central reliability team will build strategies for every site, check now that it can actually see every site.

**CHALLENGER:** Does Maximo at least check our scores against our failure history?

**ADA:** No. That's the engineer's job, and it's why failure codes on closed work matter so much.

If two years of pump repairs say "replaced seal" with no failure code, your occurrence score for seal failure is a guess,

however carefully it was typed.

Review coverage and corrective trends every quarter, and change a strategy whenever history shows a failure it didn't predict.

## Part 7 (155 words, about 1.0 min)

### Recap and next

**ADA:** Four things to take away. Cut the library with reasons, and look at high severities on their own.

Separate duty from standby, or you'll pay for visits nobody needs.

Put each strategy where the work order would be raised.

And test PM generation in your own build, because the documentation and real behaviour don't yet agree.

One pump, end to end, in a test environment, before any programme plan mentions dates. If it works, you've lost a day. If it doesn't, you've saved a programme.

Next, we scale this up to a whole estate. Six and a half thousand PMs, and nobody can say why two thousand of them exist.

The keep, replace or retire programme, and a same-day switch-over.

The guide for this video, with the lab numbers and the trap table, is on the Sky Tecks website.

**NARRATION:** Thanks for watching. Always validate with IBM's documentation for your release, and with your own engineers.
