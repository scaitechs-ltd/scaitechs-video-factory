# Classifications and Attributes in Maximo: Describe Assets Once, Find Them Always: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"); SQL = "sequel"; PM = "P M"; IBM = "I B M"; ISO = "I S O"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1409. Estimated runtime at 150 wpm: 9:24 plus a 20 s end card.

## Part 1 (95 words, about 0.6 min)

### Hook

**NARRATION:** A supplier calls. One motor model is being recalled, and you have one hour to say how many you own. You search Maximo, and find ninety-six. It feels like an answer.

You really have a hundred and eighteen. And the search has no way of telling you.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn how to describe an asset once, with a class and a few facts, so that the next recall is a search, and not a week of site visits.

## Part 2 (279 words, about 1.9 min)

### What the search missed

**MEI:** That story is invented, and we'll keep it for the whole video. An estate with twelve hundred electric motors.

Why did the search fail? Because one person wrote "M T R, one three two, P M P, H S E, two". And the next person wrote "Pump house motor". Both were clear to the person who typed them. No single search finds both.

So look at those ninety-six results again. Only seventy-one were the right model. The other twenty-five were just a nuisance.

But a hundred and eighteen were really on site. So the search missed forty-seven. Those are the danger, because nobody knows that they're missing.

It looked complete, and it found sixty per cent.

### Class and attributes

**MEI:** Maximo has an answer for this, and it's been there for years. Classifications.

A classification says what kind of thing the asset is. A motor. Its attributes hold the facts that matter for that kind. Power, frame size, voltage. Each fact has its own field, its own unit, and often a list of allowed values.

Behind the screen there are three layers. A library of terms and facts. A structure, which arranges the terms in a hierarchy, and says which facts belong to which class. And then the asset itself, with one row for each value.

What I describe here is Maximo seven point six point one. Manage in Maximo Application Suite nine has the same application, but check the details in your release.

One warning before you type your first code. IBM's documentation says a classification identifier can't be changed later. So choose something short and neutral. Keep department names out of it. Departments change their names more often than motors do.

## Part 3 (281 words, about 1.9 min)

### Three questions

**MEI:** Now the place where most of these projects fail. And they fail with good intentions.

Every engineer adds just two more fields. A few meetings later, the technician faces thirty empty boxes, and fills in none.

So give every proposed attribute three questions.

Who asks? Name the decision or the search that needs this fact.

Who knows? The nameplate, the supplier's file, a drawing.

Who updates it? A role, for the day the asset changes.

If one answer is missing, leave the attribute out.

For our motors, a first list of twelve became five. Power: which spare fits? Frame size: will it fit the base? Voltage: can we swap it? Mounting, foot or flange: will it bolt on? And the model: is it in the recall?

Colour, paint type and catalogue page were dropped. No decision used them. The serial number went too, because the asset record already has a field for it.

**CHALLENGER:** Why not make all five mandatory, and be done with it?

**MEI:** Because people will enter anything, just to save the record. And a wrong value is worse than an empty one. You can count an empty field. You can't count a lie.

Make an attribute mandatory only when the person who saves the record can see the answer.

### Lists and spelling

**MEI:** And prefer a list to free text. Otherwise "foot" and "foot mounted" become two different answers, for the same motor.

The model can't be a list, because you don't know every model in advance. So agree one spelling rule first. For example, exactly as on the nameplate, in capitals. If one person writes a hyphen, and the next one doesn't, the old problem is back. In a more expensive field.

## Part 4 (212 words, about 1.4 min)

### Parents, children and one tick

**MEI:** Classes can have children. "Motor" holds what every motor has. The AC motor class adds only what's special, such as the number of poles.

It saves a lot of work, but it doesn't happen by itself. IBM Support explains that an attribute reaches the child classes only if "Apply Down Hierarchy" is ticked on that attribute. With several levels, the levels in between need the tick too. And nothing travels upwards.

Two or three levels are usually enough. If people need a map to find "motor", the tree is too deep.

### Let Maximo write

**MEI:** There's a nice reward for all this. Maximo can write the asset description from the attributes. Motor, AC, five point five kilowatts, frame one three two. The same order and the same words, every time. Three settings must agree first, and the article names them.

Test it on a copy first. Generated text can replace descriptions that people know and search for. So export the current ones before you start.

And be careful with a class that's already in use. Changing it can touch many records. IBM lists a problem report for seven point six point one, about adding an attribute to a class with more than three thousand locations. So test large classes in a copy, and measure the time.

## Part 5 (157 words, about 1.0 min)

### Fill the gaps without a project

**MEI:** So we have five good attributes, and twelve hundred motors with nothing in them. This is where people ask for a budget. Wait a moment.

For seven hundred and eighty motors, the facts were already there, hidden in descriptions and supplier files. That's sixty-five per cent. A small team moved them into the attributes, and an engineer checked a sample.

That leaves four hundred and twenty.

Reading a nameplate takes about four minutes, when a technician is already standing at the motor. Four hundred and twenty times four is twenty-eight hours.

Spread that over the planned visits of six months. It's just over one hour a week, for every motor that was left.

No special project. Just one more question on a visit that was going to happen anyway.

But only where it's safe. A competent person decides whether a cover can be opened, or whether a machine must be isolated. No attribute is worth a finger.

## Part 6 (237 words, about 1.6 min)

### The number beside the number

**MEI:** The article has three read-only queries. One gives the fill rate for each attribute. One answers the recall. And one finds attributes with more than one unit across your classes, so kilowatts don't meet horsepower in the same field. Run them on a test copy first.

And now, please be careful with your success.

**CHALLENGER:** My search gives me a hundred and ten motors. Can I send that to the supplier?

**MEI:** Not alone. A recall list is only as good as its fill rate. If ninety per cent of your motors have a model, the search says nothing about the other ten per cent.

So always report two numbers together. "We found a hundred and ten. For this many motors, we don't know the model yet, and we're going to look."

And count the assets with no class at all separately. The query can't see them, so the fill rate looks better than it is.

That's the difference between the first search and this one. The first was wrong, and looked complete. This one knows what it doesn't know.

What about standards? ISO fourteen two two four, the 2016 edition, gives a tested way to divide equipment. It was written for oil, gas and petrochemicals. Uniclass has codes for buildings and their systems in the UK. Use them as a source of ideas, not as a list to copy. Every attribute still has to pass your three questions.

## Part 7 (148 words, about 1.0 min)

### Tomorrow morning

**MEI:** Tomorrow morning, choose one class. Not the whole register. One class, with one real question that somebody has already asked you.

Write down about five attributes. Next to each, who asks, who knows, and who updates it.

Give each attribute one unit, the same in all classes.

Find one owner, who approves new classes and new values.

Then move the values you already have, and collect the rest on planned visits. And every month, report the fill rate. It'll grow slowly, and that's fine.

### Close

**MEI:** If you keep one thing, keep this. A good description isn't the one with the most facts. It's the one that answers when somebody calls.

The article on the SCAITECHS website has the queries, and a free workbook that puts your own attributes through the three questions.

**NARRATION:** Thanks for watching. The motors were invented. Test generated descriptions and class changes on a copy first.
