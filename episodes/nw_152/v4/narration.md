# A Readiness Checklist Before You Promote Maximo Application Suite to Production: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1633. Estimated runtime at 150 wpm: 10:53 plus a 20 s end card.

## Part 1 (158 words, about 1.1 min)

### Hook

**NARRATION:** Monday, nine o'clock. Twenty testers walk into a room. They have badges, they have biscuits, and they have a plan for five days.

They open Maximo. It isn't there.

On Sunday evening, somebody started to load the full copy of production. During the night, the disk was full. The load stopped. And nobody noticed, because nobody was asked to.

Twenty people look at the biscuits.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The testers, the biscuits and the full disk are invented, and I'll tell you when a number is only an illustration.

The software was fine. It had passed every test in the environment before. The new environment just didn't have room for it.

So today, we'll put a gate in front of every environment. Five gates, a few checks behind each one, and all of it short enough that people don't climb over the fence.

## Part 2 (236 words, about 1.6 min)

### Five gates, five questions

**MARK:** When you move from Maximo 7.6 to version 9, the delays often appear at the handover. It worked here. It doesn't work there. And often, "there" is the reason.

So before anything moves, the new environment has to prove that it's ready.

In the example, there are six environments, so there are five gates between them. Yours may have more, or fewer. And each gate asks one question.

From development to test: can we repeat the build?

From test to integration: are the integrations ready?

From integration to user acceptance: does all the data fit?

From acceptance to pre-production: is it fast enough?

And from pre-production to production: can we operate it, and can we bring it back if it falls over?

There are only three answers. Go. Go, with named actions and dates. Or stop.

**CHALLENGER:** We failed one small check. Can't we fix it in the next environment? It's bigger.

**MARK:** That's the most expensive sentence in the project. If you go on, and hope, a problem of two days becomes a problem of two weeks. Fix it, and run the gate again, in the same place.

### Two owners

**MARK:** And every gate has two owners. One is from the Maximo team, and knows what's moving. The other is from the platform team, and knows the machines.

You need both. The first one says, "This new integration will need more power." The second one says, "We haven't got any."

## Part 3 (294 words, about 2.0 min)

### Is there room?

**MARK:** The first check is the quickest one, and it prevents most of the surprises.

Maximo Application Suite runs on OpenShift. There, everything runs in small units called pods. Each pod asks for some processor and some memory. And OpenShift decides where to put it by looking at what it asks for, not at the most that it may use.

It's like a restaurant. The waiter doesn't look at how much you'll eat. He looks at how many chairs you've reserved.

So add up the reservations, and compare them with what the cluster can give. The article uses a target of seventy per cent. That leaves room for restarts, for updates, and for the day when you lose a machine.

Please note that seventy per cent is a rule of thumb. It isn't an IBM figure.

Here's an illustration, with invented numbers. Test is at fifty-five per cent. Integration is at sixty-two. Pre-production is at sixty-six. And acceptance is at eighty-four.

Now guess where the twenty testers are going to sit.

### A few more numbers

**MARK:** There's a second number, and this one does come from IBM. The limits, which are the most that the pods may use, should stay below three hundred per cent of the capacity.

Then look at how many pods run on each machine. The OpenShift default is a maximum of two hundred and fifty. Stay well below it.

Check that the quotas fit the new work. And check that nothing is already waiting, or restarting, before you begin.

You can read all of that in minutes. And compare it with your plan as well. If you planned five of those server pods, and there are seven, don't be ashamed. Update the plan, and write down why. That record will help you to size production later.

## Part 4 (269 words, about 1.8 min)

### The Sunday night problem

**MARK:** Now, the full disk. Storage gives you no warning. And the most dangerous moment is a data refresh, when a full copy of production arrives in a place that was built for less.

So decide first which data goes where.

For development and test, a subset is enough. It's smaller, and it's faster to refresh. But it doesn't prove that everything fits.

For acceptance and pre-production, and often for integration, you need a full, masked copy. It proves the size and the speed. And it needs room for all the attachments, for the backups, and for growth.

**CHALLENGER:** The installer gave us default sizes. Didn't IBM think about this?

**MARK:** They're starting values. For the attachments, IBM's automation starts with about twenty gigabytes. That's a beginning, not a promise.

And here's something that people forget. When you refresh, the new copy needs space while the old one's still there. Unless you've agreed an outage, and you remove the old one first.

IBM's command line backup makes full copies only. So if the backups stay in the cluster, leave room for at least one.

And making a volume bigger isn't just a click. For Manage, you need a new size and a new deployment, or a new volume and a move of the data. So find it with a checklist. It's cheaper than finding it with a load.

After the load, look again. All the volumes should be below about seventy per cent. The counts, the open work and the stock values should agree with the source. And write down how long it took. You'll need that number on the big weekend.

## Part 5 (209 words, about 1.4 min)

### Right isn't the same as fast

**MARK:** User acceptance tells you whether the system does the right thing. Pre-production tells you whether it does it fast enough. Those are two different questions.

And the second answer counts only if pre-production is built like production. The same layout, the same number of copies, the same amount of data, the same kind of storage.

So take real numbers from Maximo 7.6. How many users in the busiest hour, and what do they do? How many messages come in from other systems? Which reports run? Then make a plan, run it, measure it, tune it, and run it again. Until it meets the target.

And when it does, save it. That's your baseline for production.

For the user pods, IBM suggests between fifty and seventy-five typical users for each one. If the work is heavy, thirty to forty.

And keep the database close. IBM asks for less than ten milliseconds of delay between Manage and its database in production.

**CHALLENGER:** It was fast enough when everything was in the same zone. Does that count?

**MARK:** It counts as a warning. A zone is a separate location in the cloud. If it's fast only when the application and the database sit in the same one, you have a problem in the design.

## Part 6 (298 words, about 2.0 min)

### What each gate looks for

**MARK:** At every gate, you look at six areas. The capacity, the storage, the build, the integrations, the speed and the daily operation. But their weight changes.

At the first gate, it's the build. Can we make the same package again, without errors, in the agreed time? IBM recommends at least three hundred gigabytes of local disk on each worker machine for that.

At the second, it's the partners. Are the addresses, the certificates and the firewall rules there? For each partner system, or for a good stand-in?

At the third, it's the data. That was our Monday.

At the fourth, it's the match with production. Use the same dated catalogue of versions, and promote that same catalogue from test to production. And leave the operator approval on automatic. IBM strongly discourages the manual kind.

And at the last gate, there's the question that nobody enjoys. If we lose one machine, does Manage carry on? Have we really restored a backup, with the database, from the beginning to the end, and looked at the clock?

If the answer is "we should be able to", the gate is closed.

### One hour

**CHALLENGER:** Five gates, six areas. We'll never do anything else.

**MARK:** Then keep each gate to one hour. If it takes an hour, people use it. If it takes three days, they find a way round.

Let a script collect the numbers. That takes a few minutes. Some things need a person, like the approval of the data. So put them in the plan, with a date, before the gate. Not on the day.

And before you order any machines, check the size of each environment with IBM's sizing calculator, and with IBM or a partner. The seventy per cent, and some of the other limits in the article, are rules of thumb.

## Part 7 (169 words, about 1.1 min)

### This week

**MARK:** Here's one small thing to do this week.

Look at the next environment, the one where you're going, not the one where you are. Find two numbers. How much of the capacity is already reserved? And how much space is left on the volumes for the database and the attachments?

Write them down, with the date and your name. That's the first page of your first gate.

### Close

**MARK:** The article is on the SCAITECHS website, with the five gates and the checks behind each one.

And our twenty testers? They came back two weeks later. On the Thursday before, somebody had looked at the disk. It took four minutes. On Monday, they opened Maximo, and it was there. They found eleven real problems. That's what they'd come for. And there were still some biscuits.

**NARRATION:** Thanks for watching. The testers and their Monday were invented, and the targets marked as rules of thumb aren't IBM figures. Confirm the size and the limits with IBM or a partner for your own release.
