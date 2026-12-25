# One Score for a Whole Contract: Weights, Gates and Empty Months: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; KPI = "K P I"; OECD = "O E C D"; SQL = "sequel"; MRI = "M R I". Read at about 150 words a minute.

Spoken words: 1456. Estimated runtime at 150 wpm: 9:42 plus a 20 s end card.

## Part 1 (99 words, about 0.7 min)

### Hook

**NARRATION:** One contract, one month, one set of results. Calculate the score one way, and it's ninety-nine point nine. Calculate it another way, and it's seventy.

Now for the annoying part. Both sums are correct.

**MARK:** I'm Mark, an AI-generated presenter.

A scorecard turns several measures into one number. Managers like that, because one number fits on one slide. But the number depends on a choice that few contracts explain.

I'll show you how the method changes the score, how a good average can hide a serious miss, and what to do when a measure is empty. The contract is invented.

## Part 2 (228 words, about 1.5 min)

### The same month, four times

**MARK:** There are five measures. Urgent jobs, routine jobs, planned tasks and reports all reach their targets. Statutory tasks don't. The target is a hundred per cent, and forty-six of fifty were on time. Four were late.

Now let's score it.

Take the average of the results, with the weights. That gives ninety-five point eight. Very nice, but it ignores the targets completely.

Divide each result by its target instead. Now it's ninety-nine point nine. Almost perfect, with four late statutory tasks.

Do the same, but let no measure count for more than a hundred per cent. Ninety-seven point six.

Or give points only when a target is met. Statutory tasks are worth thirty points, and they're gone. Seventy.

A board that sees ninety-nine point nine moves to the next subject. A board that sees seventy asks what went wrong.

### Where the miss went

**MARK:** The second method is the dangerous one. Routine jobs reached ninety-six per cent, and the target was only ninety. So they earned more than their weight. Those extra points filled the hole left by the late statutory tasks.

Easy work paid for a miss. If you divide by the target, limit each measure to a hundred per cent.

But every method hides something. Even with that limit, you can't see how serious a small miss is. And points for each target hide whether a miss was near or far.

## Part 3 (260 words, about 1.7 min)

### A method you can check with a pencil

**MARK:** For the rest of the film, we use the last method. The target is met, and you get the points. It isn't, and you get nothing. It's strict and simple, and everybody can check it with a pencil.

Its weakness is the edge. With a target of ninety-five, ninety-four point nine earns nothing. Ninety-five earns everything. If there are few jobs in a month, that depends on luck.

Some teams add a middle step, for example half the points for a near miss. That works, if the step is written down.

Whatever you choose, agree it before the first month. Afterwards, each side will prefer the method that suits it. People are like that, and so are contracts.

### The gate

**CHALLENGER:** Seventy is still a number. Can't a provider simply earn it back somewhere else?

**MARK:** That's why you need a gate. Some misses should never be averaged away. A gate is a measure that limits the overall rating, whatever the others say.

Here, statutory tasks are a gate. One gate is missed, so the rating is red. With seventy points, it's red. With ninety-nine point nine, it would still be red. And the report names the items.

Keep the gates few: one or two. If everything is a gate, the points mean nothing. Good candidates are safety tasks, and evidence that the law or a standard asks for.

But a gate reports a problem. It doesn't solve it. A late safety task needs a decision on the day it becomes late, not at the monthly meeting. A competent person decides what to do.

## Part 4 (240 words, about 1.6 min)

### The month when nothing broke

**MARK:** Next month, something nice happens. Nobody logs an urgent job. Not one. And now you have an argument, because urgent jobs are worth twenty-five points.

Statutory tasks, planned tasks and reports met their targets. Routine jobs missed. So the provider has fifty-five points, before you decide about the empty measure.

Give full marks, and the score is eighty. The provider earns points for work that didn't exist, and the routine miss is hidden.

Give zero, and it's fifty-five. The provider is punished because nothing broke. Try explaining that one with a straight face.

Or leave it out. Seventy-five points were really tested. Fifty-five of seventy-five is seventy-three point three.

We suggest the third way. But print the tested weight beside the score: seventy-five of a hundred tested. And set a floor. If less than about sixty points were tested, show the measures, and no total.

### Empty is not missing

**CHALLENGER:** And if the report wasn't ready in time, do we leave that out too?

**MARK:** No. "No urgent jobs" is a fact about the month. "The report wasn't ready" is a failure to report.

If missing data simply left the score, late data would become a way to avoid a bad result. So count it as a miss until the data arrives.

In our third month, every measure passes except the reports, because their numbers never arrived. The ten points are lost, and the score is ninety. No discussion, because the rule was written down before.

## Part 5 (235 words, about 1.6 min)

### What a weight says quietly

**MARK:** Now the weights. A weight says how much you care. It also says, quietly, what the provider may stop doing.

Suppose the pass mark is eighty-five. Planned tasks are worth fifteen points. So a provider could stop all planned work, lose exactly fifteen points, and still pass. With eighty-five. Every month.

Reports are worth ten, so they could stop instead. Though not both, because that would leave seventy-five.

I'm not saying that anybody would do it. I'm saying that the contract wouldn't notice.

### Four tests

**MARK:** So test the weights before you sign them.

First, add them up. They must make a hundred. Second, set each measure to zero, one at a time. Does the contract still pass? That's the test that people forget. If a measure can disappear without a failure, raise its weight, raise the pass mark, or make it a gate.

Third, score the last twelve months again with the new weights. And fourth, move five points from one measure to another. If that changes the rating of many months, the score isn't firm enough to carry a decision.

Keep the list short as well. With twenty measures, most weights are so small that nobody changes anything to earn them.

A score like this is also called a composite indicator. The OECD and the European Commission's Joint Research Centre publish a guide to them. It isn't about service contracts, so check which parts help you.

## Part 6 (241 words, about 1.6 min)

### Store the counts

**MARK:** Now the calculation. Don't store the percentage. Store the two numbers behind it, forty-six and fifty.

Why? Because rounding can turn a miss into a pass. Ninety-four point nine six looks like ninety-five, if somebody rounds it first. Whole counts don't have that problem. If your contract says that results are rounded first, change the comparison to match it.

The article has one SQL query that does everything we've discussed. It only reads data. A measure without work is left out. A measure without data is a miss. And it shows the points, the tested weight, the score, and the gates that were missed.

We ran it on two small databases, with invented rows, and not on Maximo, MRI Evolution or another live system. One warning: it can't see a measure whose row is absent. So check first that every month has a row for each measure.

### One page, one sentence

**MARK:** Then show the score with its parts. The rating, the gates, the five results as counts, and the weight tested. And one sentence that a busy reader can repeat. "Red, because four statutory tasks were late. Everything else met its target."

Don't compare two contracts with different measures or weights. A ninety here and an eighty-five there say nothing about which service is better.

And if money depends on the score, keep that sum in a separate step, with its own rules and its own check. Take advice on the wording of the contract.

## Part 7 (153 words, about 1.0 min)

### Tomorrow

**MARK:** Tomorrow, take your last monthly report and a pencil. Score it twice. Once by dividing each result by its target. Once with points only for the targets that were met.

If the two numbers tell the same story, good. If they don't, choose the method now, while nobody has something to lose. That's a much calmer conversation than the one after a red month.

The results are the same in both, so any difference comes from the method.

And ask which one or two measures should never be averaged away.

### Close

**MARK:** A score is a short answer to a long question. So make sure that everybody knows how you shortened it.

The query, the four methods and a checklist are in the article on the SCAITECHS website.

**NARRATION:** Thank you for listening. The contract and its results were invented. Test the query on your own release, with a month that you've already scored by hand.
