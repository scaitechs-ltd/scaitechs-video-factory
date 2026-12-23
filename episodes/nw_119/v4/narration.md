# Assets, Classifications and Attributes from Maximo to Evolution: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1571. Estimated runtime at 150 wpm: 10:28 plus a 20 s end card.

## Part 1 (156 words, about 1.0 min)

### Hook

**NARRATION:** An engineer stands on a roof, in front of a large grey box. It moves the air for the whole building. He has a new filter under his arm, and a tablet in his hand.

He finds the grey box in the new system. He looks for its filters. There aren't any.

He looks at the box. He looks at the filter under his arm. One of them must be wrong.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The engineer and his roof are invented. And MRI Software isn't affiliated with SCAITECHS.

When you move your assets from IBM Maximo to MRI Evolution, the records are the easy part. The harder part is the decisions. What counts as an asset? What do we call it? And which of its details does anybody still need? Let's go through them, and find out where those filters went.

## Part 2 (296 words, about 2.0 min)

### Where it is, and who it belongs to

**MARK:** In Maximo, an asset has two kinds of position. It has a place. The plant room, on the roof. And it can have a parent. The filter belongs to the air handling unit, and the motor belongs to the lift.

Those two things are independent. Usually the child is in the same place as the parent. But nothing in Maximo forces it to be.

Evolution expects an asset to sit inside a building and a location. So the place comes first. Settle your buildings and locations, and only then load the assets. If you decided to merge two old locations, the assets have to follow.

And the parent? Before you design anything, check how many levels of parent and child your own Evolution supports. It depends on your version and your set-up, so ask your supplier. Don't guess it from a brochure.

### Three futures for a child

**MARK:** Then, for each kind of child asset, you have three choices.

You can keep the link. Engineers like that, because it's the structure that they know. But the new system has to support it.

You can flatten it. The child disappears, and it becomes a detail of the parent. "Filter size", for example. That's fine for a part that nobody maintains or reports by itself.

Or you can promote it. The part becomes an asset of its own, in the same place, and a field remembers who its parent was.

**CHALLENGER:** Can't we choose one rule for everything? It would be so much quicker.

**MARK:** It would. And that's exactly what they did on that roof. One rule. Flatten everything. But the filters had their own maintenance visits. So the visit survived, and the thing to visit didn't.

Decide by the type of part. And ask one question. Does anybody ever come here only for this?

## Part 3 (247 words, about 1.6 min)

### Forty kinds of pump

**MARK:** Next, the names. In Maximo, assets are sorted into classifications, in a kind of tree. And trees grow.

One site says "Pump, centrifugal". Another says "Centrifugal pump". A third one has "Pump, old". Over the years, you collect a lot of names for a few things.

The new system usually needs a shorter list. So build the short list first, together with the people who own the assets. Then connect every old name to a new one.

Often, several old names become one. That's easy, but check that you don't lose a detail on the way. Sometimes, one old name has to become two, because the maintenance is different. Then you need a clear rule that decides who goes where.

And some assets have no classification at all. No rule can help those. Somebody who knows them has to say what they are, before the load. If you're lucky, that's a morning's work. If you aren't, it's a season.

### Two numbers to ask for

**MARK:** Do this early, on all of your data, and look at two numbers. How many assets find their new type by a rule? And how many are left for a person?

The second number is your plan. If it's fifty, you'll do it over lunch. If it's five thousand, you'd like to know that now, and not in the last week.

Keep the list with its reasons, too. You'll need it again for planned maintenance, because the type of an asset often decides which instructions apply to it.

## Part 4 (225 words, about 1.5 min)

### Details that nobody reads

**MARK:** Every classification in Maximo can carry details. Power, voltage, size, colour. Somebody once thought that all of them would be useful.

So before you move them, count. For each detail, how many assets really have a value? How many different values are there? And in which units?

You'll probably find that a few of them do most of the work, and that many were never filled in. Not once. They're like the kitchen drawer with the instructions for a toaster that you no longer own.

Then the owners decide. This one moves. This one stays behind. And this one is calculated, for example when you turn two units into one.

**CHALLENGER:** Why not bring everything, just in case?

**MARK:** Because each one needs a rule, a check and a home in the new system. And after that, your people have to look at forty empty boxes every time they open a pump. An empty box isn't neutral. It teaches people that the boxes don't matter.

### Seventy-five what?

**MARK:** And watch for three traps. The same detail with two different names. Numbers that were typed as text, with the unit inside. So "seventy-five", and "seventy-five kilowatts", and "about seventy-five". And a field that became somebody's notebook.

Write a rule for each one. Don't repair them by hand on the night of the load. At that hour, nobody remembers what they repaired.

## Part 5 (262 words, about 1.7 min)

### Counting, measuring, and a status in disguise

**CHALLENGER:** And the meters? We have ten years of readings.

**MARK:** Most of them won't change a decision on day one. But let's look.

In Maximo, there are three kinds of meter. One keeps counting, like the hours of a machine. One measures a moment, like a pressure. And one chooses a word from a list.

MRI's public material doesn't describe meters in detail. So first, find out how your own Evolution holds them. Then give each meter one of four answers.

If planned work or a contract depends on it, bring the meter, with its last reading. Then the next visit starts from the right point.

If somebody needs the trend, bring a summary. A total for each month, perhaps. The full history stays in an archive.

If it's really a status, make it a simple detail, with the latest value.

And if it's none of those, bring nothing. It's allowed.

But be careful with a counter that was replaced, or that went all the way round and started again at zero. The number on it is correct, and it's still misleading.

### Who pays, and how old is that opinion?

**MARK:** Two more things travel with an asset. Warranty and condition.

A warranty that ended years ago is a souvenir. A live one is money, because it changes who pays for the repair. So bring the live ones.

And a condition grade needs its date. "Good" is an opinion. "Good, in 2017" is a warning. If there's no reliable grade, leave it empty, and don't guess. And agree the new scale with the business first, because the old grades rarely match it.

## Part 6 (204 words, about 1.4 min)

### The same checks, twice

**MARK:** How do you know that it worked? You run the same checks two times. Once before the load, so that people can see what will be rejected. And once after it, to prove what arrived.

Is everything filled in that must be? Does every asset have a type? Does the building exist, and the location? Is there a parent, if there should be one? And is anybody their own grandfather? It can happen. Don't assume that a load will notice a family tree that goes in a circle.

Do the values fit? And are the tags and serial numbers unique, where you expect it?

**CHALLENGER:** What do we do with the ones that fail?

**MARK:** Agree that before the first trial, and not on the last night. An asset without a place or a type stops the load. If one optional detail is missing, you can accept it, but somebody writes down that they did.

And then let an owner choose a few assets. Any assets. And follow each one, from the building down to its type, its details, its warranty and its maintenance.

Keep the old Maximo site and number on every asset, too. Then anybody can find where it came from, in one step.

## Part 7 (181 words, about 1.2 min)

### Go and stand in front of it

**MARK:** So here's one small thing for this week, and you'll need your shoes.

Choose one large machine. Go and stand in front of it, together with the person who maintains it. And ask, "Which parts of this do you come here for?"

Write them down. Then look at what your plan does with those parts. If one of them is about to become a line of text, you've just saved somebody a very confusing morning.

### Close

**MARK:** The article is on the SCAITECHS website, with the three options, the meters, and the six checks.

And the engineer on the roof? In the next rehearsal, the filters came back. Each one is an asset now, and each one remembers its old parent. He changed the filter, and he closed the job on his tablet. And for once, the box, the filter and the system all agreed.

**NARRATION:** Thanks for watching. The engineer, the roof and the numbers were invented. Evolution can be set up in many ways, so confirm the hierarchy, the meters and the fields on your own version before you design the load.
