# Tips for Checking a Maximo to Evolution Migration Really Loaded Everything: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1535. Estimated runtime at 150 wpm: 10:14 plus a 20 s end card.

## Part 1 (133 words, about 0.9 min)

### Hook

**NARRATION:** Two hundred rooms were expected. Two hundred rooms arrived. Somebody has already put a bottle in the fridge.

Then the phone rings. It's the manager of Building A. "I've got a hundred rooms here," she says. "Your new system thinks I've got fifty."

And in Building B, some of the rooms are there twice.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The buildings, the rooms and the bottle are invented. We're moving from Maximo 7.6 to MRI Evolution today, and MRI Software isn't affiliated with SCAITECHS.

The total was perfect. And both buildings were wrong. So how do you prove that everything really arrived? And how do you prove it to people who don't read SQL, and have no wish to start?

## Part 2 (274 words, about 1.8 min)

### One table goes in, three come out

**MARK:** This migration has a special difficulty. The data changes its shape on the way.

In Maximo, every place sits in one table of locations. In Evolution, that one table becomes three things. Sites, buildings and locations. Job plans become instruction sets. The preventive maintenance records become schedules.

So you can't simply count both sides and compare. You'd be counting eggs on the left, and omelettes on the right.

The article gives you the names of the tables, as far as MRI's public guide shows them. That guide doesn't include a full data dictionary. And the pairing between the two systems is our own guidance, not a published MRI method. So confirm the names on your own system.

### Write down what should arrive

**MARK:** Before you count anything, decide what you expect. Write a scope list, before the first rehearsal.

For each kind of record, it says what's in. Active buildings, for example, and open work. It says what you left out, and why. It says when the clock stopped, and what happens to late changes. And the migration team and the business both sign it.

Treat it like a contract. Give it version numbers. And let the script that extracts the data, and the script that checks it, read the same version.

**CHALLENGER:** We have it in two places, but they're identical.

**MARK:** They're identical today. Imagine a rehearsal where hundreds of assets are missing, and the load reports no errors. Everybody searches for the bug. And there isn't one. The extract had left out the decommissioned assets, quite correctly. The check was using an older copy of the list, without that rule. Two copies, one difference, and a very long day.

## Part 3 (348 words, about 2.3 min)

### Count where it hurts

**MARK:** Now you can count. But count at the level where people live.

Don't compare all the places with all the places. Compare the buildings, for each site. Compare the rooms, for each building. The assets, for each building and each type. And the open work, for each status, after you've translated the status.

Let's do that for our two buildings. Building A expected a hundred rooms, and got fifty. Building B expected a hundred, and got a hundred and fifty, because some of them were loaded twice. Fifty missing, fifty too many. Together, two hundred. Perfect.

A total is a very polite number. It doesn't like to upset anybody. If you ask by parent, you see both faults at once.

### Which ones?

**MARK:** So a count tells you how many. The next question is, which ones?

You take the full list of Maximo keys that are in scope. The site with the location. The site with the asset number. And you look for each of them in Evolution.

There are four possible results, and only one of them is good.

You find exactly one. Lovely. You find none. Then it's missing, unless you left it out on purpose, or it was rejected for a reason that you know. You find more than one. Perhaps somebody ran the load twice, or two sites used the same code, and the site got lost on the way. Or you find a record in Evolution with no old key at all. Often, somebody made that one by hand, during a rehearsal, and forgot about it.

**CHALLENGER:** How do we find the old key in the new system?

**MARK:** Only if you put it there. Evolution creates its own internal identifiers. So carry the old Maximo key into a reference field, during the load. Agree the field for each kind of record at design time. If you don't have it, you can't do this check at all. And adding it later is painful.

And when you report the result, give people the list of keys. An owner can work through a list. Nobody has ever repaired a percentage.

## Part 4 (336 words, about 2.2 min)

### It arrived. Is it all right?

**MARK:** So every record is there, once. But is it the same record? Did the content survive?

You can't check everything with the same effort. So sort the fields first.

Some fields drive work, or money. The parent building. The status. The next due date. The type of the asset. Check those on every single record.

Then there are the descriptions, the notes and the other text. For those, compare how many are filled, and how long they are. Then read a random sample.

And finally, choose a few buildings, and follow them all the way down. The rooms, the assets, the schedules, the open tasks. And let the owners do it, in both systems, with their own eyes.

There's a trap here. If you translated a status on the way, translate the Maximo value first, and then compare. If you don't, every record looks wrong, and you'll have a truly terrible morning about nothing.

If purchasing or stock is part of the move, add the totals that finance already knows. The value of the open orders. The quantity in each store. Confirm which fields hold those values in your version.

### Records that point to nothing

**MARK:** Now my least favourite kind of problem. The record that's there, but points nowhere.

A missing record is honest. Somebody looks for it, and it isn't there. But an asset without a building looks fine in a list. It only fails when somebody tries to use it.

So follow the links. Every building has a site. Every room has a building. Every schedule points to an instruction set that exists, and to something that needs the work. Every building that needs a contract has one.

And look the other way too. A building with no rooms at all isn't always wrong. But somebody should have expected it.

**CHALLENGER:** We checked all that before the load, in the staging tables.

**MARK:** Good. Now check it again, in Evolution itself. Before the load, you were proving what you were going to send. Now you need to prove what's really there.

## Part 5 (296 words, about 2.0 min)

### Four boxes for every difference

**MARK:** You'll find differences. That's normal. The question is what you do with them.

Put each one into one of four boxes.

The first box is for exclusions. The scope list said to leave it out, so there's nothing to do. The second is for rejections. The record failed, for a reason that you wrote down. A missing building, for example. The owner repairs the source, or signs that it stays behind. The third is for variances. A long description was cut to fit, and the business can live with that. It needs a decision, with a name and a date.

And the fourth box is for everything else. Those are defects. You repair the script or the mapping, and you prove it in the next run.

That fourth box should get smaller with every rehearsal. Before the cut-over it's empty, or somebody has clearly accepted what's left. If the same things jump from one box to another, then your boxes need clearer rules.

### Something they can sign

**MARK:** All of this has to be a script, that runs in the same way every time. If somebody runs the checks by hand, one person improves one query, somebody else uses the old one, and you can't compare anything any more.

Give each run a number, keep every result, and never overwrite one.

Then put the results into a pack that a person can read without knowing SQL. The scope list. The counts. The keys. The samples. The exceptions, and the decisions.

**CHALLENGER:** Can one person sign for all of it?

**MARK:** No. The migration lead signs that the scripts ran as designed, and that the counts balance. And each data owner signs for their own data, because only they can accept that something was left behind. Agree on those names before the first rehearsal.

## Part 6 (148 words, about 1.0 min)

### Ask for it by building

**MARK:** This week, do one small thing. Take the last count that somebody showed you. The one with the nice total at the bottom. And ask for the same number again, split by building.

If it still balances, you'll sleep better. And if it doesn't, you've found it before a manager phones you.

### Close

**MARK:** The article is on the SCAITECHS website, with the table of counts, the four results and the contents of the pack.

And our two buildings? They ran it again. Building A has a hundred rooms. Building B has a hundred rooms. The total is two hundred. It's exactly the same total as before, but now it's true.

They did open the bottle. By then, it was properly cold.

**NARRATION:** Thanks for watching. The buildings and the numbers were invented. Confirm the names and fields on your own Evolution, and agree your limits with your own data owners.
