# Work History, Statuses and the Cut-Over Line: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1550. Estimated runtime at 150 wpm: 10:20 plus a 20 s end card.

## Part 1 (151 words, about 1.0 min)

### Hook

**NARRATION:** Two engineers meet at the same door. They have the same toolbox, and the same job. They've come to service the same boiler, at nine o'clock, on the same morning.

They're very polite about it. One of them has a job number that starts with an old letter. The other has a new one.

Both numbers are correct. That's the problem.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The engineers and their boiler are invented. And MRI Software isn't affiliated with SCAITECHS.

When you move from IBM Maximo to MRI Evolution, the assets sit still while you carry them. The work doesn't. People are opening jobs and closing jobs while you're trying to move them. So today, we'll decide what comes across, what each status becomes, and where exactly the line is between the old system and the new one.

## Part 2 (196 words, about 1.3 min)

### Four people, four wishes

**MARK:** Ask four people what you should bring, and you'll get four answers.

The engineer wants the open jobs, and wants them right. The contract manager wants the service levels, without a gap. The compliance team wants proof of last year's inspections. And finance wants the costs to agree with a report that it has already sent to somebody important.

They're all right. So you don't look for one answer. You make a few decisions, one after another.

### Not everything is a job

**MARK:** The first decision is a filter. In Maximo, the work order table holds more than work orders. There are tasks in there, and activities, changes and releases. So choose what you mean. And use the internal value to do it, not the word on the screen.

Then look at the children. A big job may have small jobs underneath. Do they become separate tasks in Evolution? Or do they become notes in the big one? Both are fine. But decide.

And put one thing on every task that you move. The old number, with its site. Engineers, suppliers and auditors will quote the old number for months. If you leave it behind, you'll spend those months as a translator.

## Part 3 (261 words, about 1.7 min)

### How much of the past?

**MARK:** Now, history. No other decision changes the size of this project so much. There are four options, and many people combine two of them.

You bring only the open jobs. It's light, and it's easy to check. The past stays in the old system, read-only, or in an archive.

You bring a recent period as well. People can see what happened lately. But the business has to agree how long "lately" is.

You bring a summary. For each asset, when it was last serviced, and what the last inspection said. You keep the story, without every page.

Or Evolution starts clean, and the whole past is in an archive, with reports.

**CHALLENGER:** Just bring everything. Storage is cheap.

**MARK:** Storage is. Checking isn't. Every job that you bring has to be mapped, loaded and explained. And most of them will never be opened again.

But be careful with one group. If a regulator or an insurer expects to see the inspection evidence in the facilities system itself, those jobs may need a longer period. Ask your compliance people. Don't decide it by the size of the file.

### Which date?

**MARK:** And if you use a period, choose the right date. Not the day when the job was reported. The day when it was finished, or when it got its final status. A long job that was reported years ago may have been closed last month. If you cut by the first date, you throw away something that's still warm.

Then count what you left out. If somebody asks, you can explain every job that didn't travel.

## Part 4 (274 words, about 1.8 min)

### The word on the badge

**MARK:** Next, the statuses. And here's a small trap with a long tail.

In Maximo, there's an internal value for each status. "Approved". "In progress". "Closed". But every organisation can add its own words on top. One site says "On hold". Another one says "Parked". Those are only badges. Underneath, there's the internal value.

So start from the value, and then cover every badge that's in use. Count them first. You'll usually find one that nobody expected. It was made for one site, or for a workflow that somebody switched off years ago. And there'll be jobs sitting in it, like passengers at a station that closed.

Then make a table. One row for each status. What does it become in Evolution? Does the task need a person or a contractor when it's loaded? Is the clock running? And is there a special rule?

And somebody in the business signs that table. A status table without an owner goes wrong quietly.

### No twin

**CHALLENGER:** Some of ours have no equivalent. "Waiting for materials", for example.

**MARK:** Then it could become an active task, with a note that says why it's waiting. The job doesn't lose its reason. It just wears it in a different place.

Cancelled jobs should bring their reason, too. Evolution has had reasons for cancelling and rejecting since release 5.5.

And check the priorities. In Maximo, a priority is a number, and you decided what it means. In Evolution, the priority usually sets the target times, through the contract. So don't match a two with a two. Match them so that the customer gets the same response time. And try it on a few real jobs.

## Part 5 (289 words, about 1.9 min)

### The clock is running

**MARK:** And now the part where people start to look at the contract. The clock.

An open job has a promise on it. "We'll be there in four hours." You move the job at hour three. What does the new clock say?

You have three choices. You can load the date when it was reported, and let Evolution calculate the targets again. That's clean. But the result may differ from the old one.

You can carry the old targets with you. Then nobody sees a change. But if somebody changes the job later, those targets don't follow Evolution's rules.

Or, if the engineer has already responded, you write that result down in Maximo first. And you bring only the second promise, the time to finish. But you have to do that before the move.

**CHALLENGER:** Which one is right?

**MARK:** The one that the owner of the contract agrees to. In writing, please. Those numbers often decide a payment. So take some jobs that are new, some that are halfway, and some that are nearly late. And compare both systems before anybody signs.

### What travels with the job

**MARK:** A job has luggage. Hours, costs, long texts and photos.

For open work, bring the approved hours and costs. For closed work, a summary for each job is usually enough. And check the totals against Maximo, so that finance sees the same number before and after.

For long texts, look at the lengths early. The fields in Evolution have limits, and a text that's cut in the middle can say the opposite of what somebody wrote. "Do not switch on" is a good example.

And for files, check that they really exist on the disk. A link to a missing certificate looks very professional, until somebody clicks on it.

## Part 6 (211 words, about 1.4 min)

### Draw the line

**MARK:** So, back to the door, and our two engineers.

How did it happen? Maximo makes planned jobs by itself. It's a scheduled process. The team took the last extract, and then they switched that process off. In between, Maximo did its duty, and made a few more jobs. And Evolution had already planned the same visits.

The order was wrong by one step. First, stop making planned jobs. Then take the last extract.

So the full line looks like this. Close whatever you can in Maximo. Stop the planned jobs. Take the extract. Load the open work. From a fixed time, all new calls go only into Evolution, and there's an agreed plan for the urgent ones. And at the end, you bring the few records that changed in between. That's called the delta.

**CHALLENGER:** Could we keep both systems running for a while?

**MARK:** You can. It lowers the risk for each group of users. But it's more work to check. And there's one rule that you can't bend. Every open job has exactly one home. Not two. Tell everybody the rule, and check it every day.

And rehearse all of it at least once, with a real clock, and with the delta. Then you'll know how long the freeze really takes.

## Part 7 (168 words, about 1.1 min)

### Count the badges

**MARK:** Here's something small for this week.

Count your open work orders by site and by status, with the internal value and the word that people see. It's one query, and it only reads.

Then look for the strangest word on the list. Find somebody who knows what it means. If nobody does, you've found the first row of your status table, and the first job for its owner.

### Close

**MARK:** The article is on the SCAITECHS website, with the history options, the status table and the six steps of the line.

And our two engineers? One of them serviced the boiler. The other one held the torch. And since then, there's a short check every morning. It looks for any job that's alive in both systems. Most days, it finds nothing. That's a very good way to start a day.

**NARRATION:** Thanks for watching. The engineers and the visit were invented. Agree the clock with your contract owner, and the evidence with your compliance team, before you move a single job.
