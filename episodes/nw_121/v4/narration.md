# Turning Maximo Job Plans into Evolution Instruction Sets: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1603. Estimated runtime at 150 wpm: 10:41 plus a 20 s end card.

## Part 1 (153 words, about 1.0 min)

### Hook

**NARRATION:** There are two sheets of paper on the desk. Two plans for servicing a boiler. They have the same title, the same twelve steps, and the same tired font.

A script compared them last night. It said that they were almost identical, and it made one out of the two.

And it's true. They're almost identical. One of them has thirteen steps.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The boiler plans are invented. And MRI Software isn't affiliated with SCAITECHS.

If you're moving planned maintenance from IBM Maximo to MRI Evolution, there are two ways to fail. You lose a visit. Or you do the same visit twice. Today we'll avoid both. We'll clean up the plans, we'll decide where the content comes from, and we'll calculate dates that you can trust. And we'll find out what the thirteenth step was.

## Part 2 (191 words, about 1.3 min)

### The recipe and the calendar

**MARK:** In Maximo, two records work together. The job plan says what to do. It's a recipe. The steps, the people, the materials, the tools, the safety notes. And the PM, the preventive maintenance record, says when. It's the calendar. This asset, every three months, from this date.

In Evolution, the recipe is called an instruction set, and it has steps. Then there are schedules, and a planner. The public documents don't show every field on that side. So confirm the details on your own system.

Now, which of the two matters more? People look at the job plans, because they're long and interesting. But the promise to the customer is in the calendar. A recipe without a date rarely matters on the first day. But a lost date is a visit that never happens. And nobody complains about it, because nobody knows that they should have come.

### A bundle, not a page

**MARK:** So take them out of Maximo in pieces. The heading, the steps, the labour, the materials, the tools, the safety links. Then check that each piece still knows which plan it belongs to. A safety note that has lost its plan isn't very safe.

## Part 3 (287 words, about 1.9 min)

### Two hundred ways to change a filter

**MARK:** Old systems collect copies. Somebody needed the same plan at another site, so they copied it, and they changed two words. Then somebody copied the copy.

If you bring them all, you'll look after all of them, for years. And your compliance report will have eleven names for one job.

So before you map anything, reduce. Take only the current revision of each plan, and send the older ones to the archive, with their history. Clean the text, so that a capital letter or an extra space doesn't look like a difference. Then make a kind of fingerprint, from the steps, the labour and the frequency. And group the ones that match, or nearly match.

A computer is very good at that part. Then it has to stop.

### The computer suggests

**CHALLENGER:** Ninety-eight per cent the same. Isn't that good enough?

**MARK:** Which two per cent?

If it's a comma, yes. If it's a step that the law asks for, they aren't duplicates. They're two different jobs that look alike. And only somebody who knows the equipment can tell you that.

So the computer suggests the groups. A technical owner compares the steps, chooses the master, and signs it. And you keep a list that says which old plan went into which new set. Then the history still makes sense, and nobody has to ask where plan number four hundred and six went.

Plans with no calendar, and no use in a period that you've agreed, can go straight to the archive.

And read the long texts once, in the master. After years of copying, they contain strange formatting, and the phone number of a supplier who left long ago. Decide early whether the new system keeps formatting, or only the words.

## Part 4 (233 words, about 1.6 min)

### Write it, or borrow it?

**MARK:** While you're cleaning, ask a bigger question. Should you be writing this content at all?

A lot of the maintenance in buildings is driven by law, by insurers or by industry guidance. In the UK, the most widely used reference is SFG20. It's a published standard for maintaining building services. And MRI's release notes describe a connection to it.

So there are three ways. You bring your own plans. You keep your local knowledge, and the words that your customer likes. But it's your job to keep the legal parts up to date.

Or you use a library. You get standard words and frequencies, and the reports are easier. But you need a licence. And somebody has to match every asset to the right schedule, with care.

Or you do both. The library for the statutory work, and your own sets for the special things. Many migrations end there.

### Decide in big pieces

**CHALLENGER:** So we go through the plans, one by one, and choose?

**MARK:** Please don't. You'd still be there at Easter. Decide by kind of asset. "All the fire safety work follows the library." That's one sentence, and one meeting.

Then the hard part is the matching. If your assets have clean types, it's much easier. If they don't, do that first. And keep the matches in a table, with the reason. You'll want to repeat it in every rehearsal, and somebody will ask you why.

## Part 5 (258 words, about 1.7 min)

### Four odd ones

**MARK:** Now the calendars. In the new system, a schedule needs an instruction set, a place and a contract. So settle the contracts and the places first.

Most calendars are simple. But four kinds need a decision.

The first is a route. One visit, many assets. You can make a schedule for each asset, and then each one has its own clear history. Or you make one for the building, and you list the assets in the steps.

The second is a calendar on a location, and not on an asset. Use the real building or location. Don't invent an asset called "Miscellaneous". You'll never get rid of it.

The third is a sequence. A small check every month, and the big service once a year. Check what happens in the month when both are due. The big one should replace the small one. Otherwise, somebody checks the oil at nine, and changes it at ten.

And the fourth is a calendar that's switched off. Leave it in the archive, unless the business really plans to start it again.

### Don't pack old hazards

**MARK:** And some things shouldn't be moved at all. They should be rebuilt.

Safety notes, above all. Don't carry an old list of hazards into a new system because it was there. Check it against today's risk assessments, and against the permit features of the new system. A competent person decides that. Not the migration team, and certainly not me.

And if a visit is every six weeks because it's always been every six weeks, ask the library, or the manufacturer.

## Part 6 (278 words, about 1.9 min)

### The date that you shouldn't copy

**CHALLENGER:** The next date is already in Maximo. Can't we just copy it?

**MARK:** You could. But it belongs to Maximo's way of counting. Some calendars count from the planned date. Others count from the day when the work was really finished. And some of them sleep in the winter.

So don't copy the answer. Take the last completed visit, and the way that this calendar counts, and calculate the next one in the new system.

First, check that every frequency exists over there. Evolution added daily frequencies for planned maintenance in a 6.3 release. So it depends on your version. If it can't hold a season, you could make a separate schedule for the active months. And if a visit depends on a meter, and the new system can't do that in the same way, you agree on a fixed period, or you keep the meter in another tool, or somebody plans it by hand for a while.

### Load it asleep

**MARK:** Then the order. And the order is everything.

Stop Maximo from making new planned jobs, at a moment that you've agreed with operations. Take out the last completed visits. Calculate the next dates. And load the schedules asleep. Inactive. They're in the new system, but they don't do anything yet.

Now compare. How many visits were planned for each month in the old system? And how many in the new one?

If they agree, wake them up. If they don't, let them sleep, and find out why. It's much easier to talk to a schedule that hasn't started yet.

**CHALLENGER:** And if it's only a few visits?

**MARK:** Then it won't take long to find them. And you'd like to know which few.

## Part 7 (203 words, about 1.4 min)

### Read two of them

**MARK:** So here's something for this week. You need a pencil.

Find two job plans that look like twins. Every system has some. Print them, and give them to a person who really does that work. Ask for one thing. "Show me the difference."

If they say that there isn't one, you may have found a real duplicate, and your technical owner can confirm it. If they go quiet, and put a finger on one line, you've just understood why the computer mustn't decide.

### Close

**MARK:** The article is on the SCAITECHS website, with the six steps, the three routes for the content, and the safe order for the dates.

And the thirteenth step? It was a safety check, and in our story, it was one that the law asks for. The person who found it has serviced boilers for a long time. It took her about eight seconds. Now the script makes its suggestions, she signs them, and they get on very well.

**NARRATION:** Thanks for watching. The plans and the people were invented. What the law asks for depends on your country and your equipment, so let a competent person decide on every statutory step, and confirm the details on your own version of Evolution.
