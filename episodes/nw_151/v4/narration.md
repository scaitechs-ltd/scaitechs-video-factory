# Support and Change in Jira and Azure DevOps: From Ticket to Release: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1642. Estimated runtime at 150 wpm: 10:57 plus a 20 s end card.

## Part 1 (149 words, about 1.0 min)

### Hook

**NARRATION:** It's twenty to nine. The support inbox has two new emails.

The first one says "URGENT", in capital letters, with three exclamation marks. A label on a screen has a spelling mistake.

The second one says "Small question". It starts very politely. "Sorry to bother you. Is it normal that nobody can create a work order this morning?"

Guess which one was opened first.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The inbox and its emails are invented. I'll mention MRI Evolution today, so please note that MRI Software isn't affiliated with SCAITECHS.

An inbox is a fine place for letters. It's a terrible place for a process. So today we'll give every fault and every wish one clear path, from the first message to the live system. It works in Jira, and it works in Azure DevOps.

## Part 2 (251 words, about 1.7 min)

### One road

**MARK:** After a go-live, people think that the work is finished. In fact, it's just changed its clothes.

Users report faults. They ask for access. They want one more report. And the business has ideas for improvements, usually on a Friday.

If all of that lands in one inbox, two things happen. The urgent things wait behind the small ones. And changes reach production while nobody's quite sure what was tested.

So every ticket walks the same road. Somebody reports it. Somebody sorts it. Somebody investigates. It's fixed, and a colleague reviews the fix. It's tested. The business accepts it. It's released. And then it's closed.

And on that road, there are two places where the business decides, not the technical team. At the sorting, and at the acceptance.

**CHALLENGER:** Is that a Jira process or an Azure DevOps process?

**MARK:** It's either. Use the tool that you already have. A clear road that people really follow is worth more than a perfect tool that they walk around.

### One front door

**MARK:** The road needs a front door, and only one. It can be a portal, a shared mailbox that turns emails into tickets, or the service desk.

Jira Service Management has a portal, and timers for the service levels. Azure Boards usually gets its tickets from a form, or from the service desk tool that's already there.

What doesn't count as a door? The corridor. "I saw Tom by the coffee machine, and I told him." Tom is a nice man, but he has no search function.

## Part 3 (307 words, about 2.0 min)

### Four kinds of trouble

**MARK:** Behind the door, you sort. There are four kinds of ticket, and each one has its own path.

An incident. Something that worked has stopped working.

A service request. Something normal, like a new user, or a forgotten password.

A problem. That's the cause behind an incident that keeps coming back.

And a change. Something new, like a feature, a report or an integration.

Why does it matter? Because you treat them differently. You don't hold a meeting about a password. And you don't fix the same fault nine times without asking why.

The tools have their own names for these. The article shows how they fit. Add your own types only where the standard ones really don't.

### Who decides what's urgent?

**MARK:** Now back to our two emails. This is the job called triage. It's a short first look, within an agreed time.

You confirm the type. You check that there's enough detail to act. You link it to other tickets about the same thing, because if nobody can create a work order, there'll be more than one email. And you set the priority.

**CHALLENGER:** The user has already set the priority. It says "urgent".

**MARK:** It does. And I believe that it feels urgent. But the priority shouldn't come from the person who reports it.

It comes from two questions. How much is affected? And how quickly does it hurt?

A spelling mistake on one screen. That's one label, and it can wait. No new work orders anywhere. That's everybody, and it hurts now. The word in the subject line doesn't change that.

And help people to give you what you need. Put it in the form. Which application, which record, what did you do, what did you expect, what happened, and a picture. Support teams lose a great deal of time asking for those things one by one, over three days.

## Part 4 (324 words, about 2.2 min)

### Write down the why

**MARK:** So the ticket's sorted, and somebody investigates. Not in production, and with recent data where you can.

And they write on the ticket as they go. What was the cause? Which options were there? Which one did we choose?

It feels like paperwork. But the next time something similar happens, somebody will search, and find it, and say "thank you" to a person who's perhaps not even there any more. And that's how a knowledge base starts. Not with a project. With a habit.

Then comes the fix. In Maximo, it could be a setting, a small automation script, a report or some Java code. In MRI Evolution, it could be a setting, a workflow or some SQL.

### Never twice by hand

**MARK:** And here's the most tempting mistake in the whole business.

You make the change in the test system, by hand. It works. So you open production, and you make the same change again, by hand.

The same change. Nearly.

Do that for a year, and the two systems are like twins who grew up in different countries. They still look alike, but they no longer agree on anything.

So put the change in version control, or in a package, and apply it in the same way everywhere.

### The number that travels

**MARK:** And give it a passport. Every ticket has a number. That number travels with the change. It's in the name of the branch, in the commit message, and in the pull request.

Then two questions become easy. You look at the ticket, and you see what changed. Or you look at a strange line of code, and you see why it's there.

Both tools can do this. In Azure DevOps, a policy can even refuse a merge that has no ticket. In Jira, it works once you've connected it to the place where the code lives.

And before the merge, a colleague looks at it. Every time. If the change isn't code, they compare the package with the specification.

## Part 5 (182 words, about 1.2 min)

### Four rooms, always in the same order

**MARK:** Now the change starts to move. Development, where it's built. Test, where the technical people try to break it. User acceptance, where the business checks it. And production.

Always in that order. Each room has an owner, and a condition for leaving. If the condition isn't met, the change goes back.

And production gets exactly what was tested. Not "that, plus one small thing that I noticed this morning".

**CHALLENGER:** The user told me on the phone that it's fine. Can we release?

**MARK:** Ask them to write it on the ticket. Not in an email, and not in the lift. In six months, nobody will remember the phone call. The ticket will.

In Maximo, the configuration usually travels in packages made with a tool called Migration Manager, and database scripts carry the rest. In Maximo Application Suite, custom Java goes into an archive, and then the Manage workspace is updated. MRI Evolution has its own packaging.

And where you automate, you can still keep a person in the loop. In Azure Pipelines, an approval holds the release until the right person says yes.

## Part 6 (266 words, about 1.8 min)

### The bus, not the taxi

**MARK:** So when do you release? Not every time that somebody finishes something.

Think of a bus. It leaves at a known time, and the changes that are ready get on. The others take the next one.

Every bus has four things. Release notes, written from the tickets. A checklist for the deployment. A plan for going back, if it goes wrong. And a short window that you've agreed with the business.

**CHALLENGER:** And if the building's on fire?

**MARK:** Then you don't wait for the bus. There are three classes of change.

The standard ones are small and well known, like a new value in a list. They're approved in advance. The normal ones, and that's most of them, need an approval, and they wait for the next release. And the emergencies can go straight to production.

But an emergency always leaves two things behind. A review afterwards. And a new ticket for the real cause. Because at three in the morning, you put a bucket under the leak. That's right, at three in the morning. But the bucket isn't the repair.

### Listen to the closed ones

**MARK:** At the end, close the ticket. But only when the person who reported it says that it works. Or after an agreed time, if they don't answer.

And then look at all the closed tickets together. Which ones come back? Which area has the most incidents? That's your list for the next improvements.

It's also a very good handover. If somebody new takes over, the history's already there.

That's how a support team begins to have less work. Not by answering faster. By being asked less.

## Part 7 (163 words, about 1.1 min)

### This week

**MARK:** Here's one small thing to do this week.

Take the last ten things that somebody fixed in your live system. For each one, try to find the ticket, the person who tested it, and the person who accepted it.

Count how many have all three. Don't blame anybody. Just write the number down. That number tells you whether you have a process, or an inbox.

### Close

**MARK:** The article is on the SCAITECHS website, with the full road, the four kinds of ticket and the three classes of change.

And our two emails? The polite one was solved by half past nine, because now somebody sorts them first. And the spelling mistake went out with the next release, tested, accepted, and spelled correctly. The user replied with only one exclamation mark.

**NARRATION:** Thanks for watching. The inbox, the emails and Tom were invented. Check the documentation for your version of each tool, and agree the approvals with the people who are responsible for your live system.
