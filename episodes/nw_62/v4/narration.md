# Loading MRI Evolution Through Workflows: An Alternative to Bulk Import: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); API = "A P I"; PPM = "P P M". Read at about 150 words a minute.

Spoken words: 1353. Estimated runtime at 150 wpm: 9:01 plus a 20 s end card.

## Part 1: Hook (80 words, about 0.5 min)

### Hook

**NARRATION:** The most dangerous record in a data load isn't the one that failed. It's the one where nobody knows.

**MARK:** I'm Mark, an AI-generated presenter. This is general information, not advice, and the sources are in the article.

Today: loading MRI Evolution one record at a time, through a workflow, instead of one big import. When that's the better door, how to build it so nothing loads twice, and what you must confirm with MRI before you build anything at all.

## Part 2: Three doors (193 words, about 1.3 min)

### The big door

**MARK:** MRI describes its migration route in public. You extract the data, clean it, and put it into import templates. MRI uploads and validates it. For the first load of a whole estate, that's a sensible door. Use it.

But some data doesn't arrive as one big load. A surveyor confirms forty assets a day for six months. Another system creates a job every few minutes. Three hundred rooms turn up after go-live, looking apologetic.

### The small doors

**MARK:** For those, some teams consider a second door. The records wait in a queue, outside Evolution. A workflow takes one, creates it, writes back the result, and takes the next.

Each record gets its own answer, and a late record doesn't hold up the others. The price is speed.

There's a third door, web services, for a system that sends the records itself. MRI lists four types in its public sector listing of 2026. The same listing says there's no A P I sandbox, which means no ready-made place to practise. If your source system can call a web service, ask about that door first. The queue and the rules in this film work the same way for it.

## Part 3: What is public, and what isn't (158 words, about 1.1 min)

### Facts and hopes

**MARK:** Let's be strict about the difference between a fact and a hope.

Here's what MRI says in public. The workflow engine is sold as Workflow Pro. It integrates with other hardware and software. And clients can add or edit workflows without programming.

As of December 2026, we did not find two things described in the open user guide. Can a workflow read a table, a file or a web service that you own? And which types of record can it create, with the same checks as the screen?

So this is a design pattern. It isn't MRI documentation. Get those two answers in writing, for your licence and your release.

**CHALLENGER:** If the workflow can't do it, why not write straight into the Evolution tables?

**MARK:** Because you'd bypass the product's own checks, and you could put your support at risk. If the answer from MRI is no, use the import templates or a supported web service. Never the tables.

## Part 4: The queue (308 words, about 2.1 min)

### One table, six states

**MARK:** Here's the pattern. In the middle sits a small companion database that you own. Evolution never depends on it for normal work. If the queue has a bad night, the load is late, and nothing else happens.

It holds one row for each record, and every row has a state. New: it arrived. Ready: it passed your checks. Claimed: the workflow is working on it.

Then come three possible endings. Loaded, with its Evolution reference. Rejected, because the data is wrong. And Check.

Check means that nobody knows whether the record was created. Most designs forget that one. It's the one that saves you.

### Where the duplicate is born

**MARK:** Watch closely. The workflow claims a row. It creates the asset in Evolution. And then the connection drops, before it can write "Loaded".

The asset exists. The queue doesn't know. The row still says Claimed, and it looks unfinished.

Now a helpful night job sets it back to Ready. The workflow runs again, and creates the same asset a second time. No error, no alarm, two pumps.

### Three rules that close the gap

**MARK:** Three rules close that gap.

Carry the source key. Every record in Evolution keeps the key it had in the source system, in a reference field that you choose with your administrator.

Look before you create. The workflow searches for that key first. If it finds the record, it returns the existing reference, and creates nothing.

And never retry a claimed row blindly. After a time limit, it goes to Check, not to Ready. A person looks, and closes the row with the truth.

The article has the script for the queue, for sequel server. It creates a schema and changes rows, so it belongs in your own companion test database, never in the Evolution database. We checked it by reading and with a syntax parser, not on a live server. Test it before you use it.

## Part 5: Do the sum (242 words, about 1.6 min)

### Twelve thousand assets

**MARK:** One at a time is slow. Is it too slow? Don't guess. Measure.

Here's an invented example. A team has twelve thousand assets. It loads two hundred in the test system, and that takes five minutes. One and a half seconds each.

So twelve thousand take five hours. Three per cent are rejected, corrected and loaded again. That's three hundred and sixty records, and nine more minutes. Five hours and nine minutes. For one night, that works.

Now try four hundred thousand history records at the same speed. Almost seven days without a break. Close the small door, and use the templates, or leave the history in an archive.

And forty survey assets a day? One minute. That's what this door is for.

Your own speed will change with the time of day, the type of record, and the other workflows that wake up. So test in the same hours as the real load.

### Does every row have an ending?

**MARK:** At the end of the run, ask one question. Does every row have an ending?

In our example, twelve thousand received. Eleven thousand, six hundred and thirty-four loaded. Three hundred and sixty rejected. Six to check. None unfinished. It adds up.

The six are the interesting ones. A person searches for each source key in Evolution.

Then look from the other side. Take a report from Evolution, count the records with your source key, and compare. The queue says what you think happened. The report says what did.

## Part 6: Side effects and mistakes (199 words, about 1.3 min)

### Who else wakes up?

**MARK:** A new record can wake up other workflows. This is the biggest practical difference from a planned migration weekend.

Do new records send emails to real people? Does a new task start a service clock? Does a new PPM create visits at once? Do new tasks appear on the engineers' phones at midnight?

And can a status change create a purchase order? That one isn't theory. MRI's release notes for six point two, from June 2024, describe a preference that does exactly this, when a task changes to a chosen status.

Turn a side effect off for the loading user, or the loading contract. Not for everyone. If your release can't do that, load outside working hours, with test recipients in place.

**CHALLENGER:** When a row fails, can't we just retry everything until it works?

### Four kinds of failure

**MARK:** Only one kind of failure deserves an automatic retry. A busy system, with a time-out before the create step. Retry that, three times at most.

Wrong data goes back to its owner. A missing parent waits. If the room isn't there yet, the asset can't move in. Buildings before floors, floors before rooms, rooms before assets.

And an unknown result goes to a person. Always.

## Part 7: Tomorrow morning (173 words, about 1.2 min)

### When to choose this door

**MARK:** Choose the workflow door when four things are true. The volume is small or steady. MRI has confirmed in writing that the engine can create this record type. The source key has a field in Evolution. And someone looks at the rejected rows every working day. If one is false, use the templates or a supported web service.

### What to do, and close

**MARK:** Tomorrow morning, write to MRI with three questions. Is Workflow Pro in our licence and our release? Can it read a source that we own? Which record types can it create, with the same checks as the screen?

While you wait, choose the field for the source key. You'll want it whichever door you use.

And give the workflow an owner and an end date. When the survey finishes, switch it off. A loading workflow that nobody remembers is a surprise with a schedule.

The script and the full pattern are in the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. The figures were invented, so measure your own, and look before you create.
