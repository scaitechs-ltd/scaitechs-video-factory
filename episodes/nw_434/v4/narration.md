# Move Meter Readings Without Inventing or Losing Running Hours: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; IBM = "I B M"; MXMETERDATA = "M X meter data". Read at about 150 words a minute.

Spoken words: 1489. Estimated runtime at 150 wpm: 9:56 plus a 20 s end card.

## Part 1 (96 words, about 0.6 min)

### Hook

**NARRATION:** In February, a pump shows ninety-nine thousand eight hundred and seventy running hours. In March, it shows a hundred and forty.

Either the pump has discovered time travel, or its counter has five digits.

**MARK:** I'm Mark, an AI-generated presenter.

It's the counter, sadly. But copy those two numbers into a new system without explaining them, and the next service may come far too early. Or it may never come.

So you'll learn how to rebuild the true hours from old readings, how much history to move, and how to protect the one number that matters most.

## Part 2 (246 words, about 1.6 min)

### A reading isn't usage

**MARK:** Let's get two words straight. A reading is what the display shows. Usage is what the machine did between two readings.

Maintenance needs the usage. Old systems often hold only the readings, and a migration copies them, with all their jumps.

I'm talking about continuous meters here, the ones that count up. Running hours, kilometres, cycles. Temperature and pressure go up and down by nature. They need a range check, not this method.

### Four reasons the number drops

**MARK:** So why would a counter go down? There are four usual reasons.

One is a rollover. The counter passed its last number, and started again at zero. Another is a replacement. Somebody fitted a new meter, with its own first value.

Those two are real events, and the usage is still known. The other two are mistakes. A typing error, where a digit is wrong or missing. Or the wrong machine, where the reading belongs to the pump next door. Only a person can repair those.

To tell them apart, you need two facts for each meter. The rollover value, which is the point where it returns to zero. And the dates when it was replaced. If the old system doesn't know, ask the people who read the meters.

Watch one small thing. A five-digit counter rolls over at a hundred thousand, not at ninety-nine thousand nine hundred and ninety-nine. If someone enters the smaller number, a system that simply adds this value loses one hour at every rollover. Test how yours calculates.

## Part 3 (268 words, about 1.8 min)

### Two readings on change day

**MARK:** A replaced meter is easy to handle, as long as the data shows that it's another meter. So give every physical meter its own number.

On the day of the change, write down two readings. The closing reading of the old meter, and the opening reading of the new one, which often isn't zero.

Skip the first, and you lose the usage since the last visit. Skip the second, and the new meter begins with a guess.

### Let a query do the sorting

**MARK:** The article has a query that rebuilds the usage. The idea fits in a few sentences.

It compares each reading with the one before it, on the same meter. If the number went up, fine. If it went down, the query adds the rollover value. When the result is small and believable, the query calls it a rollover. Compare each one with your list of meter changes, because a new meter can look the same. Any other drop goes to a person.

What's believable? In our example, no more than a thousand hours between two readings. Set your own limit for each kind of meter.

Now the pump from the beginning, which is invented. From ninety-nine thousand eight hundred and seventy up to a hundred thousand is a hundred and thirty hours. Then a hundred and forty more after zero. That makes two hundred and seventy hours. No time travel. Just an ordinary month.

Later, the pump gets a second meter, and the query carries on. We tested it on eight invented readings, and it added up to two thousand five hundred and fifteen hours.

A lovely number. And it's wrong.

## Part 4 (298 words, about 2.0 min)

### One bad reading, twice the trouble

**MARK:** Look at the second meter. It started at twenty-five, and ended at one thousand three hundred and ten. So it ran one thousand two hundred and eighty-five hours.

But the query found four hundred and forty-five, plus eight hundred and eighty. That's one thousand three hundred and twenty-five. Forty hours that nobody ran.

Here's what happened. On the first of June, someone wrote down four hundred and thirty. The reading before it was four hundred and seventy. So the number dropped by forty, and the query left that step empty, for a person to decide. But then it counted the whole climb back up.

That gives you a simple test for every meter. Take the last reading, minus the first. Add one rollover value for each rollover. The answer must equal the sum of the steps. If it doesn't, a step is still open. Either a reading is wrong, or the query missed a meter change or a rollover.

Find out which it is, settle it with the owner, and run the query again. In our example, the true total is two thousand four hundred and seventy-five.

The calendar agrees. From the first of June to the sixth of July is thirty-five days, or eight hundred and forty hours. The query had found eight hundred and eighty. No machine works that hard.

**CHALLENGER:** Why not just let the script correct the bad reading?

**MARK:** Because then nobody knows it happened. Keep the original value, the corrected value, the reason, and the name of the person who decided. And if the meter is behind a safety inspection or a warranty, a competent person decides. Not a script.

One limit, too. This test won't find a last reading that's too high. So also compare the usage with the hours in the period.

## Part 5 (208 words, about 1.4 min)

### How much history should travel?

**MARK:** You've got three choices. Move only the opening position, meaning the last reading and the total usage of each meter. That's fast, but there's no trend on day one.

Or move everything. You get the full trend, and every old error comes along for the ride. Those must be repaired first.

The usual choice sits in between. Recent readings, for example the last two or three years. Averages still work, and so do most reports.

Why do averages matter? Because many systems forecast the next service from the average usage. With no history, that average is empty or wrong in the first weeks. Ask how your new system calculates it, and how many readings it needs.

And load through the supported route, not directly into the tables. Then the system calculates its own totals, and you can compare them with yours.

For Maximo, IBM Support describes an object structure for this, called MXMETERDATA. In its example, each new reading must be later than the last one. So load the oldest first. And confirm on your release how a load treats rollovers and replaced meters, with one test asset for each case.

Gauge meters and characteristic meters are handled differently, so don't assume that the same route covers them.

## Part 6 (252 words, about 1.7 min)

### The number that matters most

**MARK:** Now, the most important number in the whole load isn't a reading. It's the usage at the last service.

Say our pump needs a service every thousand hours. Its total today is two thousand four hundred and seventy-five. The last service was at one thousand nine hundred. So five hundred and seventy-five hours have passed, and four hundred and twenty-five are left.

Lose that one thousand nine hundred, and the new system may count from zero, and ask for a service at once. Or it takes today's total as the last service. Then the service comes five hundred and seventy-five hours late. That one is quiet, so it worries me more.

**CHALLENGER:** Surely somebody would notice?

**MARK:** In one invented case, they did. On the first Monday, the new system asked for a service on two hundred pumps. The current readings were loaded, but the last service readings were empty. The system believed that no pump had ever been serviced.

### Keep the new readings clean

**MARK:** Once you're live, a few rules keep the mess from coming back. Warn people when a reading is lower than the last one. Ask for two readings at every meter change. Send doubtful readings to a named person, every week.

And use the strongest rule of all. A day has twenty-four hours. If two readings are twenty-eight days apart, more than six hundred and seventy-two running hours are impossible.

If readings arrive from another system, put the same rules in that interface. A bulk call can report success, and still reject some of them.

## Part 7 (121 words, about 0.8 min)

### Tomorrow morning

**MARK:** So tomorrow morning, pick one meter with a drop in its history. Take the last reading minus the first, add any rollovers, and compare that with the sum of the steps. If they agree, lovely. If not, you've found your first conversation.

And before go-live, print the next due dates from both systems, side by side. Sort by the biggest difference. Ten minutes with a planner will show you what ten queries can't.

### Close

**MARK:** The query, the example readings and a checklist for new readings are on the SCAITECHS website.

**NARRATION:** Thanks for watching. The pumps, readings and hours were invented. Try the method on your own release, with your own difficult meters, before you load anything that a service date depends on.
