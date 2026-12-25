# From Meter Units to kWh and Carbon Without Losing the Trail: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; UK = "U K"; GHG = "G H G"; kW and kWh are written out as "kilowatts" and "kilowatt hours". Read at about 150 words a minute.

Spoken words: 1450. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (92 words, about 0.6 min)

### Hook

**NARRATION:** "This building emitted a hundred and forty-six tonnes of carbon." It's on the slide, and everybody nods. Then one person asks, "How do you know?"

And the room goes quiet.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice. The sources are in the article, and they were read on the twenty-fourth of December 2026.

You'll learn how a number on a meter becomes energy, and then carbon. You'll see where that path usually breaks. And you'll learn how to store it, so that next time, you have an answer.

## Part 2 (230 words, about 1.5 min)

### Three small steps

**ADA:** The answer to that question has three steps. A reading, a conversion to energy, and a carbon factor. Each one is a simple multiplication.

So why is it hard? Because the numbers live in different places. One is on a label, one is on a bill, and one is in a public file. If you store only the result, nobody can check it. Not even you.

### A speed and a distance

**ADA:** First, two units that people mix up. Kilowatts are power. That's how fast you use energy at one moment, like a speed. Kilowatt hours are energy, like a distance. A ten kilowatt heater that runs for three hours uses thirty kilowatt hours.

Files with half-hourly data invite a classic mistake. Suppose the file shows twenty-five kilowatt hours for one half hour. Then the average power was fifty kilowatts, because an hour has two halves.

But if the file shows twenty-five kilowatts, the energy was only twelve and a half kilowatt hours. Mix them up, and your result is double the truth, or half of it.

So read the column header, and then don't trust it. Add up a whole month, and compare it with the bill.

### One fortieth of the truth

**ADA:** Next, electricity. A large supply doesn't run directly through the meter. A current transformer passes a small, fixed share of the current instead. If the label says two hundred over five, the real current is forty times larger.

## Part 3 (259 words, about 1.7 min)

### Multiply once, not twice

**ADA:** Some meters are programmed to show the real use. Others aren't, and you have to multiply.

In our invented example, the display moved by three hundred and twelve. Times forty, that's twelve thousand four hundred and eighty kilowatt hours.

Forget the multiplier, and the site seems to use almost nothing. Apply it twice, and it uses forty times too much. Both look strange next to the bill. So compare once, when the meter is set up, and store the multiplier with a date.

One safety rule here. Don't open the panel to read that label. Ask a competent electrical person, the meter operator, or the supplier.

### Gas has a longer path

**ADA:** A gas meter counts volume, but the bill charges energy. For Great Britain, the government's website explains the steps.

You take the volume in cubic metres. You multiply by a correction, because warm gas takes more room. You multiply by the calorific value, which is the energy in one cubic metre. Then you divide by three point six, and you have kilowatt hours.

In our example, twelve hundred cubic metres become thirteen thousand four hundred and sixty-five kilowatt hours.

The three point six never changes. The calorific value does, so take it from your bill for that period. And the correction has a rule. In Great Britain, it's fixed for a meter that's expected to use up to seven hundred and thirty-two thousand kilowatt hours a year. Above that, it's calculated for the site. Some sites even have a device that corrects the volume itself. So the figure on your own bill decides.

## Part 4 (218 words, about 1.5 min)

### The small mistake is the dangerous one

**ADA:** There are three traps with gas.

The first is the unit. Older meters count in hundreds of cubic feet. One of those units is about two point eight three cubic metres. So four hundred units are one thousand one hundred and thirty-two cubic metres, not four hundred. If a small building suddenly uses almost three times more after a meter change, check the unit first.

The second trap is doing the work twice. Some files already contain corrected volume, or even kilowatt hours. Run the same steps on those, and you count the correction twice.

The third is quiet. Fuel has two energy values. The gross value includes the heat in the water vapour of the exhaust. The net value leaves it out. For natural gas, gross is about a tenth higher.

The UK government's method paper for 2026 says that suppliers generally calculate on the gross value. So it tells you to use the gross factor, unless your supplier says its figures are net. For any other source, such as the data sheet of a boiler, check first.

**CHALLENGER:** A tenth? Is that really worth an argument?

**ADA:** It's worth more attention than the big one. Everybody notices a factor of forty. Nobody notices a tenth. It looks perfectly believable, and it can stay in the report for years.

## Part 5 (264 words, about 1.8 min)

### Carbon factors have a birthday

**ADA:** Now the last step, the carbon factor. It says how many kilograms belong to each kilowatt hour.

The UK government publishes a new set every year. A set can also be corrected. One of the 2026 files was published again on the thirty-first of July. So store the date of the file, not only its year. Other countries have their own sources.

The electricity factor moves, because the mix of power stations and imports changes. So your carbon can fall while your building does nothing at all.

And in 2026, it moved for a second reason. The method changed, and the paper reports a significant drop from 2025. Part of that drop is not a change in one year. If your report compares those two years, say so in a note.

### Who earned the thirteen point six tonnes?

**ADA:** Let's try it with invented, round factors. Please don't copy them.

In year one, a building uses five hundred thousand kilowatt hours, and the factor is nought point two. That's a hundred tonnes. In year two, it uses four hundred and eighty thousand, and the factor is nought point one eight. That's eighty-six point four tonnes.

The total fell by thirteen point six tonnes. Time for cake?

Look closer. The building used twenty thousand kilowatt hours less. That explains four tonnes. The other nine point six came from the grid factor.

Report both parts, or people will thank the wrong project. Splitting it in this order is a choice, so keep the same order each year. And show the energy next to the carbon, because the energy is what your team can influence.

## Part 6 (227 words, about 1.5 min)

### The year that changed by itself

**ADA:** Where do these factors live? In one invented report, last year's total was suddenly different from the one that had been published. Nobody had changed a reading.

The spreadsheet had one cell for the electricity factor. Somebody typed the new one, and every old year changed too.

So put factors in a table, with dates and a source. The article has the table, and a query that uses it. If a row has no factor, the query says so. It doesn't drop the row, because then the total would look better than it is.

Two factors for the same day would count that row twice, so check for overlapping dates after each load. And round only in the report.

### Decisions that aren't yours alone

**CHALLENGER:** Can't the person who builds the report just pick the usual method?

**ADA:** Please ask first. The person who owns the carbon report decides which year's file applies, which extra parts belong in the total, and when an old year is restated.

They also decide about electricity. The GHG Protocol describes two methods. One uses the average of the grid. The other uses what you bought in your contract. Where contract data is available, the guidance asks for both results, each with its own label. Never mix them in one line. And if an old year has to change, keep the old figure, the new figure and the reason.

## Part 7 (160 words, about 1.1 min)

### Tomorrow morning

**ADA:** Tomorrow morning, take one carbon figure that you've already published, and walk backwards.

Which factor was used, and from which file? Which conversion? Which reading, and in which unit? Write down the first step where you have to guess. That's the place to start.

Then take one large electricity meter, and compare a month with the bill. If the multiplier is missing, that comparison will tell you. And if you find a wrong one, don't correct the report in silence. Tell its owner first.

### Close

**ADA:** A carbon figure doesn't need to be perfect to be useful. It needs a trail that another person can follow.

The article on the SCAITECHS website shows the gas calculation step by step, and has the factor table, the query, and a checklist.

**NARRATION:** Thanks for watching. The readings, sites and carbon factors were invented, so take yours from the official file. Check for newer versions of the guidance, and test the query on your own release.
