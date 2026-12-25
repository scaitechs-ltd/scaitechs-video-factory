# Know What Every Energy Meter Measures Before You Add Them Up: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; kWh is written and read as "kilowatt hours". Read at about 150 words a minute.

Spoken words: 1489. Estimated runtime at 150 wpm: 9:56 plus a 20 s end card.

## Part 1 (112 words, about 0.7 min)
### Hook

**NARRATION:** An office building has seven electricity meters. In June, somebody adds them all up, and reports two hundred and fifteen thousand, five hundred kilowatt hours.

The main meter says a hundred thousand.

**MARK:** I'm Mark, an AI-generated presenter.

Every one of those readings is correct. The sum is wrong. And no, the building didn't secretly double overnight.

The building is invented, but the mistake is easy to make. You'll learn how to draw your meters as a tree, how to count each unit of energy once, and how to use the part that nobody can explain to find faults and wrong records. This is general information, and the sources are in the article.

## Part 2 (243 words, about 1.6 min)
### Counted three times

**MARK:** Let's follow the chiller. It has its own meter, and in June it used seventeen thousand kilowatt hours.

But the chiller sits behind the plant room meter. So the plant room meter counted that energy as well. And the plant room sits behind the main meter, which counted it again. One chiller, three times in the total. The pumps in the plant room have the same problem.

A main meter measures what enters the site. A sub-meter measures a part of it: a floor, a tenant, a machine. To use them together, you must know which meter sits behind which.

### One parent each

**MARK:** So draw a tree. Give each meter one parent: the next meter upstream, towards the supply. The main meter has no parent.

In our building, the two floors, the plant room and the kitchen all have the main meter as their parent. The chiller and the pumps have the plant room.

Make one tree for each utility. Electricity, gas, water and heat never share a tree, because their units and their routes are different. And if a site has two electricity supplies, it has two meters at the top, and both of them count.

**CHALLENGER:** We have the electrical drawings. Isn't the tree already there?

**MARK:** They're a good start, and I'd certainly ask for them. But a drawing shows what somebody planned. The people who maintain the building often know what was changed later. So take the drawing for a walk, and ask them.

## Part 3 (233 words, about 1.6 min)
### Don't open the panel

**MARK:** One firm limit, before anybody gets curious. Don't open a panel to find out what a meter measures. Tracing a circuit, or switching it off, is electrical work. Plan it with the building, and let a competent person do it. A switch-off can also stop alarms, servers, cooling or medical equipment.

### What to write down

**MARK:** For each meter, keep a few facts. A number of your own that never changes, and the serial number. Where it is, and how a person gets to it. The utility, the unit on the display, and the multiplier, if the display must be multiplied. What it feeds, in plain words. Who reads it, or which system collects it. And its use: a supplier's bill, a charge to a tenant, or only information.

And its parent, with a start date and an end date.

Those dates matter more than you'd think. When an electrician moves a circuit, the tree changes from that day. If you simply overwrite the parent, last year's figures change too, and nobody can explain why.

### Where it is, and what it measures

**MARK:** The meter is also an asset. It has a location, a make, and perhaps a calibration date. So keep it in the asset register, but keep the parent in a separate table.

Why? Because these are two different questions. The asset hierarchy shows where the meter is. The meter tree shows what it measures. A meter in the basement can feed the roof.

## Part 4 (239 words, about 1.6 min)
### The part nobody explains

**MARK:** Now the tree starts to work for you. Under each parent, add up its children, and compare.

In June, the first floor used thirty thousand kilowatt hours. The second floor, twenty-eight thousand. The plant room, twenty-six. The kitchen, eight. Together, that's ninety-two thousand.

The main meter says a hundred thousand. So eight thousand are left, or eight per cent. That's the remainder: energy that no sub-meter explains.

It may be the lift, the stairs and the outdoor lights. A remainder isn't an error. But it needs a name. Without one, nobody will notice when it changes.

### July looks frightening

**MARK:** The article has a query that calculates the remainder, month by month, for every parent that has a reading. A parent without one gets no line at all, so check for that first. We tested it in SQLite, on invented data. And in July, something happens.

The remainder of the site doubles, from eight thousand to sixteen thousand kilowatt hours. Is it a fault? Is somebody charging a fleet of cars?

Read one column further. It counts the children with no reading, and in July there's one. It's the kitchen. Nobody read the kitchen meter, so its energy fell into the remainder.

The plant room and both floors have their readings. Only the kitchen is silent.

That column stops you from looking for a problem that doesn't exist. Without it, somebody spends a hot July day walking round the building with a torch.

## Part 5 (304 words, about 2.0 min)
### Less than nothing

**MARK:** The plant room in July is more interesting. Its two children, the chiller and the pumps, used more than their parent. The remainder is minus seven hundred kilowatt hours.

Unless power also enters behind that meter, this can't be true. A part can't be bigger than the whole. So a negative remainder is always a clue, and it usually has one of four causes.

The dates are the quickest to check, so start there. If two people read the meters a few days apart, a small negative figure means little.

It may be a wrong multiplier, so the display was scaled wrongly. It may be a wrong parent, because the circuit is fed from another place. Or it may be solar power, which enters behind the parent meter.

**CHALLENGER:** Shouldn't parent and children agree exactly, if everything is right?

**MARK:** They never do. Meters have a tolerance. So agree on a limit for your site, for example a change of a few points from its usual remainder. Ask questions only when you're outside it.

And watch for a remainder that slowly grows. That's worth a visit. Compare each month with the months before it, and don't look only at the latest one. Perhaps someone added equipment that no meter covers. Or perhaps a sub-meter is failing, and counts too little.

### The sun joins in

**MARK:** Solar panels break the simple total. The main meter now shows only what you bought.

Say you import a hundred thousand kilowatt hours. The roof generates twelve thousand, and you export two thousand. So the building used a hundred and ten thousand.

Keep import, export and generation as three separate meters, even when one device shows all three. It's three rows in the table, and it saves a long discussion later. A single net figure hides whether the building used less, or the sun shone more.

## Part 6 (224 words, about 1.5 min)
### The floor that never slept

**MARK:** Here's a case, also invented. Floor two used as much power at night as during the day. So the team planned a campaign about lights and screens. Posters, probably.

But the meter with the label "Floor two" also fed a server room, added years later. The label was old, and nobody had a tree with dates.

The server room got its own meter, and its own line under floor two. After that, the remainder showed what the floor itself used. No poster would have persuaded those servers to go home.

### Rules that keep it clean

**MARK:** So build your tree in this order. List the main meters from the bills. Walk the site, and photograph each meter. Give each one a parent, and ask who knows the wiring. Compare three months. Name each remainder. And after every electrical change, review the tree.

Then add one rule to your reports. Without solar panels, a site total uses only the meters without a parent. Everything else is a breakdown. With solar panels, add the generation, and take away the export. If your team already checks its data with automatic rules, add two more. No negative remainder. And no meter without a parent, or a reason why it has none.

And not every circuit needs a meter. If nobody will act on the figure, a new meter only adds another reading to miss.

## Part 7 (134 words, about 0.9 min)
### Your first branch

**MARK:** Tomorrow, don't try to draw the whole tree. Take one main meter and its bill. Write down the sub-meters that you believe are directly behind it. Add up last month, and look at what's left.

If the remainder is large, first check whether a reading is missing. If it's negative, check the dates. And if you can't say what a meter feeds, find the person who can.

### Close

**MARK:** A meter gives you a number. The tree tells you what that number is a part of. You need both, before you add anything to anything.

The query, the meter list and the four causes are in the article on the SCAITECHS website.

**NARRATION:** The buildings, meters and figures were invented. Test the query with your own readings, and on your own release, before you report a total.
