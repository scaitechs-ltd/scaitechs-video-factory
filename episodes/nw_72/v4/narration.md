# Asset Register Data Quality: Why Ninety-One Percent Can Be Bad News: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CAFM = "CAF-M"; SFG20 = "S F G twenty". Read at about 150 words a minute.

Spoken words: 1370. Estimated runtime at 150 wpm: 9:08 plus a 20 s end card.

## Part 1 (84 words, about 0.6 min)

### Hook

**NARRATION:** An asset register can score ninety-one percent, and still be weakest exactly where it matters most. The number isn't wrong. It's just an average, and averages are very good at keeping secrets.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll get six questions to ask any register, a way to score it twice, and one worked example that shows what to repair first. And, just as useful, what to leave alone for now.

## Part 2 (269 words, about 1.8 min)

### The average that hides the doors

**MARK:** Picture a manager who asks how good the asset register is. "Ninety-one percent," says the team. Everybody relaxes. Somebody opens the biscuits.

In the same register, the fire doors, the dampers and the alarms score eighty-one.

Both numbers are correct. Safety-critical items are a small part of most registers, so their problems disappear in the total.

That's why one percentage isn't enough. You need to know where the points are lost, and you need a separate score for the things that keep people safe.

### Six questions

**MARK:** So let's split quality into six questions.

Completeness. Are the mandatory fields filled? Accuracy. Does the record match what's really on site? Uniqueness. Is each item recorded once?

Consistency. Do the codes follow the standard? Timeliness. Was the record checked when it should have been? And hierarchy. Is the location valid, and still in use?

Five of those come from the UK Government Data Quality Framework, published on the third of December 2020. Its sixth dimension is validity, which means values in the right format and range. Here, that check sits inside consistency. Hierarchy is an addition, because an asset without a place is hard to maintain.

Why six? Because each one fails for a different reason, and a different person can repair it.

Empty fields? The form accepts them. Duplicates? Somebody merged two lists. A wrong location? The building changed, and the tree didn't.

**CHALLENGER:** Can't the database just calculate all six?

**MARK:** Five of them. Accuracy, never.

A database can tell you that a serial number is filled in. Only a person standing in the plant room can tell you that it's the right one.

## Part 3 (216 words, about 1.4 min)

### Score it twice

**MARK:** Here's the worked example. The register is invented. It has two thousand assets, and four hundred of them are safety-critical.

For each question, count the records you tested and the records that failed. The score is the share that passed.

Then give each question a weight, because they don't all matter equally. In this example, completeness and accuracy carry twenty-five percent each. Uniqueness and hierarchy, fifteen each. Consistency and timeliness, ten each. That's a hundred.

Those weights are only an example. No law or standard sets them. Agree them once with the people who use the register, and then leave them alone. If the weights move, your trend means nothing.

Now do the sum twice. The whole register gets ninety-one point one. The safety-critical assets get eighty-one point one.

### Where the points go

**MARK:** So where did the safety-critical assets lose almost nineteen points?

Accuracy costs them six and a quarter. Completeness, five and a half. Timeliness, three point eight. Those three explain most of the loss.

And duplicates? Less than half a point.

That's the moment when the scorecard earns its keep. Removing duplicates is satisfying work. You can see the list getting shorter. In this register, it would win you less than half a point.

Without the split, somebody would have given it three months and a project name.

## Part 4 (116 words, about 0.8 min)

### Mind the margin

**MARK:** One caution, before you present this to anybody.

Accuracy comes from a sample. You can't visit every asset, so you visit some of them. In our example, that's four hundred assets, and eighty of those are safety-critical.

With eighty assets and a result of seventy-five percent, the margin is about nine and a half points, up or down, at ninety-five percent confidence. With four hundred assets and eighty-eight percent, it's about three points.

**CHALLENGER:** So if accuracy goes up two points next month, that's not progress?

**MARK:** It may be only chance. Publish the margin next to the number.

You'll lose one round of applause, and you'll keep your credibility when the number drops two points in March.

## Part 5 (312 words, about 2.1 min)

### The order of repair

**MARK:** Now you know what's wrong. Before anybody runs out of the door with a clipboard, let's talk about order. Some repairs undo others.

Agree the data standard first. Then repair the location tree. Do that before any site visit, or you'll visit every site twice.

Then resolve the duplicates, with a rule. Fill the mandatory fields for the safety-critical classes. After that, verify on site.

And last, close the door. Add rules at data entry, so the same errors can't walk back in.

### What it wins

**MARK:** Back to the invented register. Eighty-eight safety-critical records are incomplete. The team fills seventy-six of them.

A hundred and fifty-two are late for their check. The team checks a hundred and twenty.

Completeness rises to ninety-seven percent, and timeliness to ninety-two. The safety-critical score goes from eighty-one point one to about eighty-eight point nine.

That's one focused effort on four hundred assets, and not a clean-up of two thousand.

Notice what hasn't moved. Accuracy. So now you know where the next money goes: on boots, in plant rooms.

### Two records, one boiler

**MARK:** Duplicates still need care when you reach them. Say you've got two records for one boiler. One has the history. The other has the correct serial number. Naturally.

Write the rule before you open the list. For example, the record with the most work history stays. The values last verified on site win. And the other record is retired, never deleted, with its number stored on the survivor.

Now a small invented accident. A team retires twenty duplicates in one afternoon. Very efficient. Next month, engineers receive visits for some of them.

The planned maintenance still pointed at the retired numbers. The ghosts had appointments.

So before you retire anything, check what's attached to it. Schedules, open jobs, meters, routes, documents and parts. And before any bulk change, take an export, try it in a test system, and compare the counts.

## Part 6 (176 words, about 1.2 min)

### Keep the score

**MARK:** A register that's cleaned once will drift. New equipment arrives, old equipment leaves, and the register isn't told.

Four habits hold the score. One score every month, instead of one big clean-up every year. A question about replacement when the job closes, instead of an email that gets lost. A controlled list instead of free text. And one named owner for each class of asset.

If everyone's responsible, you know how that ends.

**CHALLENGER:** Why not make engineers fill in everything, right there on the screen?

**MARK:** Because if a screen asks for twelve values, an engineer standing in the rain will invent some. I would too, and I don't even get wet.

Ask only for what the class needs. And each month, count the values that look like placeholders. "N slash A" is a remarkably popular serial number.

### The mistakes

**MARK:** So, the mistakes. One percentage for everything. Changing the weights when the result is disappointing. Visiting sites before the location tree is right. Deleting a duplicate instead of retiring it. And celebrating two points that may be only luck.

## Part 7 (197 words, about 1.3 min)

### Tomorrow morning

**MARK:** Tomorrow morning, ask for one list. The safety-critical classes of asset, confirmed by a competent person. Without that list, there's no second score.

Then count one thing for those assets only. How many have no class, or no location? If you use Maximo, the article has a query for it that only reads. In MRI Evolution, use an export of the register and the same logic.

Put that number next to the one for the whole register. If the two are far apart, you've got something worth showing your manager.

In two weeks, you can have the full scorecard. Take the two questions that lose the most points, and give each one an owner and a date. Then fix the day of the month for the next score.

### Close

**MARK:** A good score doesn't make a register good. It tells you where to walk next. And if it sends you to a cold plant room with a torch, it's probably working.

The scorecard in Excel, with this example inside, is in the article on the SCAITECHS website, together with the query and the sources.

**NARRATION:** Thanks for watching. Agree your own weights, and test any bulk change outside production first.
