# Did We Save Energy, or Was It Just a Warm Winter?: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; kWh is written and read as "kilowatt hours". Read at about 150 words a minute.

Spoken words: 1449. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (110 words, about 0.7 min)
### Hook

**NARRATION:** In April, a team corrects the heating controls of a building. At the end of the year, gas use is down by eleven per cent. Everyone is pleased.

Then somebody at the back of the room says, "Wasn't it a warm winter?"

**ADA:** I'm Ada, an AI-generated presenter.

It's a good question, and most of that eleven per cent won't survive it. But something will, and that part is worth defending.

You'll learn how to build a simple baseline with degree days, how to separate the weather from the work, and how to see in which month a saving really started. It's general information, and the sources are in the article.

## Part 2 (236 words, about 1.6 min)
### What would have happened?

**ADA:** Our building is invented. In the first year, it used three hundred and seventy-two thousand, two hundred and fifty kilowatt hours of gas. In the second year, it used forty-two thousand, five hundred and fifty less.

But the second winter was warmer. A building that needs less heat uses less gas, with or without a project.

So the honest question is this. How much would the building have used in the second year, if we had changed nothing?

Nobody can measure that, because that year never happened. You can only estimate it, from the weather and from the building's own past. That estimate is called the baseline.

### A number for the cold

**ADA:** To build it, we need one number for the weather. That number is the heating degree day. It measures how cold it was, and for how long.

First you choose a base temperature. That's the outside temperature at which the building needs no heating. In our example, it's fifteen and a half degrees Celsius.

If the average outside is ten and a half degrees for one day, that day has five degree days. If it's eighteen degrees, the day has none. Add up the days of a month, and you have one number for its weather. A cold January has a high number, and a warm June has a low one.

You don't have to calculate this yourself. Several services publish degree days for a weather station near you.

## Part 3 (286 words, about 1.9 min)
### Three rules for the source

**ADA:** Three rules matter more than which service you choose.

Use the same station and the same base temperature for every year. Use exactly the same days as your meter readings. And choose the base for the building. A warm care setting and a cool warehouse don't start heating at the same temperature.

Two services can also calculate in different ways, so don't mix them. And if you use published figures, check which base temperature they use. It may not be fifteen and a half.

### A line with two numbers

**ADA:** Now draw a chart. Put the degree days on one axis, and the gas on the other, with one point for each month. In many heated buildings, the points lie close to a straight line. And that line has two numbers.

The first is the base load. That's what the building uses each month without any need for heating, for example for hot water. In ours, it's about twelve thousand kilowatt hours.

The second is the slope. It says how strongly the building reacts to cold weather. In ours, it's about a hundred and ten kilowatt hours for each degree day.

So the expected use is the base load, plus the slope times the degree days. In January of the second year, the line expects about forty-five thousand kilowatt hours. The building used forty-five thousand three hundred. Very close.

These numbers are useful even without a project. A high base load in summer means that something runs when it shouldn't. A steep slope points to heat loss, too much ventilation or poor control.

You can calculate both in Excel, with three standard functions, or in SQL. The article shows how, and gives you our twelve months, so that you can repeat it.

## Part 4 (241 words, about 1.6 min)
### Four per cent, not eleven

**ADA:** Now ask the line about the whole second year, with its real weather. Then compare that answer with the meter.

Of the forty-two thousand, five hundred and fifty, the warmer weather explains thirty thousand, three hundred and twenty. The other twelve thousand, two hundred and thirty is the estimated saving.

That's about three point six per cent of the expected use. Most of the fall came from the weather.

**CHALLENGER:** Must we really go back and tell them it's less than four, and not eleven?

**ADA:** Yes. It's a smaller number, but it survives a hard question. The eleven doesn't.

### Watch the running total

**ADA:** There's more in this data than one yearly figure. Take each month of the second year, and subtract the expected use from the real use. Then add those differences, one after another. That running total has a name, CUSUM.

A single month says little, because the points never lie exactly on the line. The running total says much more.

In January, February and March, it stays near zero. The building behaves as it did before.

In April it falls to about minus one thousand two hundred. In May, to about minus two thousand five hundred. And it goes on falling every month, until December.

So the line bends, and it bends in April. That's the month when the team corrected the controls. That is far stronger evidence than two yearly totals. A total tells you that something changed. The bend tells you when.

## Part 5 (255 words, about 1.7 min)
### When the line bends upwards

**ADA:** The same line can warn you. Suppose that it bends upwards in October. Look for a changed time switch, a failed valve, or a control that somebody left on manual. You find it in weeks, and not at the end of the year.

### The floor that moved out

**ADA:** But this is a simple model, and it has limits.

An invented office reported a saving of fifteen per cent, after new heating controls. In the same month, a tenant had left one floor. The baseline still described a full building.

The team corrected the baseline for the empty floor, with a note and a date. The saving became smaller, and the finance team accepted it.

So keep a dated list of everything that changes: floors, tenants, opening hours. Otherwise, your project will be praised for an empty building.

There are other limits. If a month is colder than anything in your baseline, the line is only guessing. If the gas also feeds a kitchen or a laundry, that part doesn't follow the cold.

And don't count estimated readings as evidence. If a reading was itself calculated from the weather, the model only finds its own rule again.

**CHALLENGER:** Excel gives a score for how well the points fit the line. If that's high, are we safe?

**ADA:** Not by itself. A high score doesn't prove that the cause is right. A low one often means that something else drives the use. Our invented data scores almost one, the maximum, and real life is never that tidy. So look at the chart as well.

## Part 6 (182 words, about 1.2 min)
### Is the saving bigger than the noise?

**ADA:** One more check. Compare the saving with the scatter, which is the distance between the points and the line.

In our baseline, single months miss the line by up to about seven hundred kilowatt hours. So a claimed saving of three hundred, in one month, would mean nothing. But twelve thousand, at the end of the year, is much larger than the scatter.

### When money depends on it

**ADA:** Sometimes money depends on the result, for example in a contract that shares the saving. Then this simple model isn't enough. Formal methods for measurement and verification exist. Agree on the method before the work starts, with a specialist.

And use full months. Our base load is a monthly figure. If your periods have different lengths, say twenty-eight days and thirty-five, divide both the gas and the degree days by the number of days first.

Cooling can be treated in a similar way, with cooling degree days. But humidity, sunshine and people make that picture less clear. Water and lighting need other drivers. So don't take a method for heating, and use it on everything that has a meter.

## Part 7 (139 words, about 0.9 min)
### One building tomorrow

**ADA:** So start with one building tomorrow. Find twelve normal months from before the project, with real readings, and note the exact days. Choose one weather station, and one base temperature.

Draw the points before you calculate anything. If one month sits far from the others, find out why.

Then freeze the baseline, write its date on the report, and look at the running total every month. When it bends, ask why.

### Close

**ADA:** A warm winter is lovely. It just shouldn't get the credit for your work, and your work shouldn't get the credit for the winter.

The data, the query and the checklist are in the article on the SCAITECHS website.

**NARRATION:** The buildings and all the figures were invented. Try the calculation with your own meter readings, and test the query on your own release, before you report a saving.
