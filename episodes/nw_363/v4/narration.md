# The Pump Moved, the Position Stayed: An Asset Hierarchy That Keeps Its History: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; MRI = "M R I"; ISO = "I S O"; SQL = "sequel"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1463. Estimated runtime at 150 wpm: 9:45 plus a 20 s end card.

## Part 1 (112 words, about 0.7 min)

### Hook

**NARRATION:** A heating pump leaks at the seal. A year later, it leaks again. The next year, again. So the team buys a new pump. Nine months later, the new pump leaks at the same seal.

The register says the new pump has had one leak. It looks almost healthy.

**MEI:** I'm Mei, an AI-generated presenter.

The story is invented, but the question is real. Is it the pump, or is it the place?

You'll see how to keep two histories, one for the place and one for the machine. You'll build a small tree that people can keep up to date. And you'll learn to find the branches that broke without a sound.

## Part 2 (282 words, about 1.9 min)

### Two questions, two records

**MEI:** Let's go back to that pump. If the register only knows machines, there are three leaks on the old pump, and one on the new pump. Nothing connects them.

If the register also knows the position, you see four leaks in one place, with two different pumps. So the place needs a closer look. Maybe it's the pipework, the alignment or the water.

A position is a place in a system that needs a function. "Circulation pump one" is a position. It stays when the machine changes. It tells you what fails here again and again, and what the system costs.

A machine is a physical object with a serial number. It moves, it's repaired, and one day it's scrapped. It tells you how old it is, whether it's under warranty, and where it has been.

### Dates join them

**MEI:** You connect the two with a third small record, the installation. It says: this machine stood in this position, from this date to that date.

Each job stores the position. Then the dates tell you which machine stood there on that day. If your system lets you store both on the job, store both. It's easier to read later, and one can check the other.

In our example, the old pump had three jobs, and they cost fourteen hundred pounds. The new one had one job, for two hundred and fifty. So the position has four jobs, and a cost of sixteen hundred and fifty pounds.

One small rule needs a decision. On the day of the swap, whose job is it? In our query, the swap job counts for the old machine. Write your rule down, or two reports will share the same job differently.

## Part 3 (225 words, about 1.5 min)

### Only one kind of record?

**CHALLENGER:** Our system has locations and assets. It doesn't have a table for positions. Is that the end of the idea?

**MEI:** No. You have three choices.

You can use a location as the position. That's good for plant where machines are swapped. But the list of locations grows, so hide the positions from people who report faults. They're looking for a room, not for a pump seal.

You can make a parent asset the position, and the machine its child. That works when your system lets assets have children. Then you must agree where the job is recorded.

Or you can link the new machine to the old one. It's the least work, and it's fine for simple assets with few swaps. The price is that you follow the history from link to link.

Maximo has separate records for locations and assets. Whichever system you use, check your own release. What history does it keep when an asset moves? What happens to open jobs, schedules and old jobs? Test it with one asset before you choose.

And you don't need positions everywhere. They're useful where machines are swapped, where two or more machines share a duty, or where the same place fails again and again. A door or a sink can stay a single record. Nobody has ever moved a sink to give it a rest.

## Part 4 (201 words, about 1.3 min)

### A tree with reasons

**MEI:** Now put the positions in a tree. A tree has two uses. People browse it to find something, and reports add up costs and hours along it. A level that does neither is only work.

Our example, one heating system, has three levels. The heating system is at the top, for the total cost and the shutdown plan. Below it are the circulation pumps, a group with a shared duty. And below that is pump position one, where the jobs are recorded.

The machine isn't a level of the tree. It's installed in the position.

For a building, start with two or three levels inside a system. Before you add another one, ask for one report or one decision that needs it. If your team studies failures in great detail, there's an international standard to look at first, and the article names it.

### One parent only

**CHALLENGER:** Our pump serves the heating and the hot water. Shouldn't it have two parents?

**MEI:** Give it one. Choose the main system, and record the second one as a note or a link. With two parents, the cost of that pump would be counted twice.

It's a good rule for the tree. For families, please make your own arrangements.

## Part 5 (312 words, about 2.1 min)

### Branches that fall off

**MEI:** Trees break quietly. Somebody deletes a parent, and its children point to nothing. Or an import makes A the parent of B, and B the parent of A.

The records still exist. But no report that starts at the top will ever include them.

The article has one query that finds both problems. It walks down from every top record, and then it lists what it couldn't reach. In our test, it found three. Two chilled water positions were each other's parent. And one ventilation position had a parent that didn't exist.

It won't find a parent that's only marked as retired, because that record still exists. So check the status of the parents separately.

Run this check before any report that adds up costs. A report that starts inside a closed loop can go round in circles. A report that starts at the top simply leaves the broken branch out. And nobody notices.

Once the tree is repaired, the total for a system is the sum of everything below it. In our test, the heating system comes to two thousand three hundred and eighty pounds. Sixteen hundred and fifty is pump position one. The rest is the second pump position, and the boiler.

### Two machines in one place

**MEI:** A second check looks for two machines in the same position at the same time. Our test found one case. A repaired pump was installed in September, and nobody closed the record of the pump before it.

Leave the store out of this check. The store holds many machines by design.

And it doesn't find one machine that's open in two positions, for example in the store and in the plant room. That needs its own comparison.

The queries ran in two small databases with invented data. They haven't been run on Maximo or MRI Evolution, and Oracle and SQL SERVER need small changes. The article explains them.

## Part 6 (185 words, about 1.2 min)

### The day of the swap

**MEI:** The register goes wrong on the day of the swap. The engineer has two machines, one job and little time. So make a short routine.

Put the steps on the job form, so nobody has to remember them.

Read both serial numbers, and take a photo of each data plate. Close the old installation with today's date. That's the step people forget. Then open the new one, with the same date.

Say where the old machine goes: repair, store or scrap. After that, the office can check the maintenance plan and the parts list for the new model, and look at the open jobs of the position.

Some tasks belong to the place, and some to the machine. A monthly look at pump one belongs to the position, because it's due whatever stands there. A service after a number of running hours belongs to the machine, because the hours travel with it.

And a machine in the store is still an asset. Give the store its own position. Then "Where is it?" always has an answer, and nobody buys a repaired machine a second time.

## Part 7 (146 words, about 1.0 min)

### Start in one plant room

**MEI:** Tomorrow, choose one plant room. Ask the engineers which machines were swapped there in the last two years. Write down the places, not only the machines.

Create positions for those places only. Fill in the installation dates from old jobs. Some dates will be guesses, so mark them as guesses.

Then look for one position with repeated faults, and show it to the team. When engineers see that the register found a real cause, they have a reason to record the next swap.

### Close

**MEI:** Remember our new pump, with its one leak? Maybe it isn't a bad pump. Maybe it moved into a difficult home.

The queries, the swap steps and a checklist are in the article on the SCAITECHS website.

**NARRATION:** Thank you for watching. The pumps, the costs and the test data were invented. Try the checks and the asset move on your own release first.
