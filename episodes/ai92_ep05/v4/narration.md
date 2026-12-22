# Getting Maximo 7.6.1.x Pump Data Ready for Condition Insight: Eight Queries and a Scorecard: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server") by the TTS lexicon. Read at about 150 words a minute. Text is identical to the spoken lines in scenecues.md (generated from it).

Spoken words: 1853. Estimated runtime at 150 wpm: 12:21 plus a 20 s end card.

## Part 1 (110 words, about 0.7 min)

### Hook

**NARRATION:** The profiling script said this utility had no vibration data at all.

It had forty-one thousand readings. They were in a different table, and the script never looked there.

**ADA:** I'm Ada, an AI-generated presenter.

Today is hands-on.

Eight read-only queries you can run on Maximo seven point six, before the upgrade, to find out whether Condition Insight would have anything worth reading about your pumps.

### What you'll get

**ADA:** Six stops. What Condition Insight reads.

The two places meter readings hide.

One scope for every query.

How to find silent gaps in a feed.

Failure codes and the hierarchy.

Then a scorecard, a pilot site, and a clean-up that goes through process, not scripts.

## Part 2 (361 words, about 2.4 min)

### What it reads, and where that lives

**ADA:** Meet Demo Water: forty thousand assets on Maximo seven point six, an upgrade within eighteen months, and a wish to use Condition Insight on its pumps.

First, an honest status. IBM's AI Service documentation lists the Condition Insight template as a feature-channel capability: preview on non-production for customer-managed estates. And it processes English only.

None of that changes today's work. Clean data pays back in reports and health scores whatever happens.

**CHALLENGER:** Half our East region writes its work logs in Spanish. Is that a problem?

**ADA:** For the free text, yes. For codes, no.

Failure codes, meter readings and inspection values are language-neutral, so every structured field you fix works for every site.

That's one more reason to push checks out of free text and into values.

**ADA:** With the language question settled, back to the data itself.

IBM says Condition Insight reads work orders, meters, time-series data, alerts, failure mode studies, inspections and strategies. Map each one to a table you already have.

Work history lives in the work order table, and the problem, cause and remedy codes hang off each record in the failure report table.

Run-hour meters are continuous meters, read into meter reading.

But gauge meters, like vibration and motor current, store their readings somewhere else entirely: the measurement table.

And failure mode studies usually aren't in Maximo at all. They're in spreadsheets, waiting for Reliability Strategies after the upgrade.

### Two meter paths

**ADA:** This is the mistake behind the opening. Most profiling scripts count meter reading, see nothing for vibration, and declare a site data-poor.

Vibration lives in measurement. Profile both paths before you call anyone's data missing.

One more behaviour. A meter on an asset follows the asset when it moves. For tracking that unit's own wear, that's exactly what you want.

But if your question is about the duty position in a station, you need location meters, or a written rule for reading history across a swap.

**CHALLENGER:** Isn't coping with messy data the whole point of AI?

**ADA:** It reads what you give it.

Give it stale readings and uncoded failures, and it still writes a fluent paragraph, built on less evidence. That's worse than a blank, because people believe it.

## Part 3 (228 words, about 1.5 min)

### One scope, five counts

**ADA:** Demo Water starts with five questions, not data. Which duty pumps are vibrating more each month? What keeps breaking the pump that failed three times this year?

What about rising motor current? Which stations have both pumps in poor condition? And which pumps nobody is measuring at all?

Then it fixes the scope once. Every operating asset in the pump class, or any child class, found through the class ancestor table.

All the later queries start from that one list, so every percentage shares the same denominator. And every query runs read-only, on a replica, outside the morning peak.

Four counts on meters. Coverage: what share of pumps has any condition meter at all.

Staleness: last reading older than ninety days.

Density: how many readings each meter gets in a year. Four dots on a chart don't make a trend.

And units. Vibration recorded in two different units is a problem no model should have to guess.

One trap on DB2. Subtracting two timestamps doesn't give you days. It gives a packed duration, years, months, days and time in one number.

So "now minus last reading, greater than ninety" treats a reading from two minutes ago as older than ninety, and every meter looks stale.

Keep the arithmetic on one side: last reading earlier than now, minus ninety days. The article has the ORACLE and SQL SERVER forms.

## Part 4 (160 words, about 1.1 min)

### Gaps in the feed

**ADA:** A meter can look fine on staleness and still have holes. Here's a station whose readings stopped for nine weeks after a gateway was replaced, then resumed.

The last reading is recent, so staleness says green. But any trend across those nine weeks is fiction.

**ADA:** So how do you find holes like that across thousands of meters?

Query six finds them. For each meter, compare every reading's date with the one before it, using a window function,

and list gaps longer than thirty days. Then sort by station, because gaps usually cluster where one gateway serves a whole site.

It works the same on DB2, ORACLE and SQL SERVER, apart from the date difference.

And watch the opposite problem. Some pumps show four thousand readings a year. It looks perfect,

until you notice two separate interfaces writing to the same meter, one sending increments and the other sending the running total. Agree one source per meter, and retire the other.

## Part 5 (322 words, about 2.1 min)

### Failure codes and the hierarchy

**ADA:** Now the repair history. Take three years of completed breakdown work on pumps. What share has a failure class, a problem, a cause and a remedy, all four?

Then check how many of those use a problem code like other or unknown. Those look complete and tell you nothing.

At Demo Water, about one in six fully coded records used a catch-all. Take those out and the real figure drops.

Then the hierarchy. The location ancestor table lets you list every pump that has no station at any level above it.

On most estates these are pumps created in a hurry during a project, parked at a top-level location, and never moved.

The ancestor tables hold every parent of every location, so this needs no recursive SQL, and it runs the same on all three databases.

At Demo Water, eighty-seven pumps had no station above them. Condition Insight can't compare duty and standby if it can't tell they share a station.

### The two inputs you'll have to build

**ADA:** Two inputs on IBM's list usually don't exist in a usable form on seven point six. Inspections, and failure mode studies.

For inspections, read two hundred pump work logs and find the checks people actually write about.

At Demo Water, ten checks covered most of the text: seal leaks, bearing noise, vibration felt by hand, gland temperature, and so on.

Turn each into a question with a fixed answer, like none, drip or stream.

Then rebuild them as inspection forms in the new system, so every result is a value a model can compare, not a sentence it has to guess at.

A value, not a sentence. That's the whole change.

For failure mode studies, list every spreadsheet that exists, who owns it, and map its columns to the strategy fields you'll use after the upgrade.

Don't load anything yet. Just know what you have, so the strategy work after Go-Live starts from your engineers' knowledge, not from a blank page.

## Part 6 (213 words, about 1.4 min)

### Score, then choose

**ADA:** Numbers help only if they lead to a decision.

So the team builds a readiness grid, and fixes the weights and the pass marks before a single result is on the table.

Current continuous meters and full failure reporting carry a quarter each. Gauge readings and hierarchy fifteen percent each. Units and structured inspections ten each.

Demo North lands on amber overall, with two green cells: eighty-one percent of pumps with a current meter, and steady gauge readings. But only forty-nine percent of its repairs are fully coded.

Demo South shows red in four of the six columns,

with thirty-eight percent and twenty-one percent. Demo East sits in between. One average across the utility would have hidden all three stories.

**CHALLENGER:** Is that scorecard something IBM provides?

**ADA:** No, it's a method we use, and you can change the weights. The rule that matters is fixing them first, so nobody can redraw the goalposts after the scores appear.

After that, nobody argues. Demo North hosts the pilot, and Demo South joins in wave two, once its meters are read properly.

And the team doesn't clean every pump. It ranks by criticality and cleans the top two levels: eight hundred and sixty pumps.

Eight hundred and sixty is a project. Forty thousand assets is a career.

## Part 7 (459 words, about 3.1 min)

### Fix through process

**ADA:** The clean-up is deliberately ordinary, and it goes through Maximo's own applications.

Never direct database updates. They bypass business rules, leave no audit trail, and don't change the habits that made the bad records.

Retire duplicate meters. Agree a minimum reading frequency by criticality. One unit per quantity.

A shorter pump failure hierarchy, with a ten-minute refresher for the supervisors who close work.

The ten most common free-text checks rebuilt as structured inspection forms for the new system. And pumps moved to the right station.

Once the upgrade is live, the pilot team repeats its five questions weekly,

and records what the engineer did with each recommendation: accepted it, changed it, or turned it down, and why.

Measure acceptance, not usage. A rejected recommendation with a reason, like "meter stale", points straight back at the data work you still owe.

In our illustrative result, the share of critical pumps with an up-to-date run-hour reading climbs from eighty-one to ninety-six percent.

Fully coded corrective work rises from forty-nine to eighty-three percent.

And every pilot pump finally has a station above it.

### Run it in a week

**ADA:** All of this fits in a week, and none of it touches production.

**ADA:** Here's how the week runs.

Monday, agree the five questions and fix the scope, and send the scope query to everyone who will read the results, so nobody argues later about which pumps were counted.

Tuesday, profile both meter paths.

Wednesday, gaps, density and units.

Thursday, failure codes and the hierarchy.

Friday, the scorecard, and a pilot site everyone has agreed to before lunch.

One analyst and a reporting replica are enough.

The expensive part isn't the queries. It's the meeting where a site manager sees a red row for the first time.

So book that meeting early, and bring the query, not just the colour.

A manager can argue with a colour. It's much harder to argue with a list of eighty-seven named pumps.

### Recap and next

**ADA:** Five habits to keep. Check both meter tables before you label any site as having no data. One scope for every query.

Look for holes in the feed, not just stale last readings. Agree weights before you see results.

And fix through process, never through scripts against the database.

The upgrade will carry your data across exactly as it is, so the best time to fix it is before the move.

Next, those spreadsheet failure mode studies finally get a home.

Reliability Strategies in nine point two: one pump with a hundred and nineteen failure modes, and how to decide which four matter.

All eight queries, with the date forms for every database, are in the guide on the Sky Tecks website.

**NARRATION:** Thanks for watching. Always validate with IBM's documentation for your release, and test every query on a copy first.
