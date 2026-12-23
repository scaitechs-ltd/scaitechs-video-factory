# One Register, Not Fifty Files: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1634. Estimated runtime at 150 wpm: 10:54 plus a 20 s end card.

## Part 1 (151 words, about 1.0 min)

### Hook

**NARRATION:** "Quick question," says the voice on the phone. "What did we decide about the assets without a location?"

It really is a quick question. So five people start looking.

One opens the issue sheet. One opens the change log. One goes through her notes from March. One searches his email. And one says, with great confidence, "We decided that. I was there."

"And what did we decide?"

"Ah. I'd have to look."

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The five people are invented, and so are the numbers in my examples.

Today, we'll build the place where that answer should have been. One list, for the whole migration. We call it a register. And by the end, you'll know what goes into it, how it moves, and how to bring your old files into it without making a mess.

## Part 2 (187 words, about 1.2 min)

### One list for everything

**MEI:** What's a register? It's a list where every line is one thing. One problem, one change, or one decision. And every line has an owner, a state and an ending.

So the issue sheet for assets goes in, and the one for locations, too. The log of change requests goes in. The list of missing fields goes in, and now each of them has somebody's name on it. And the decisions come out of the meeting notes, and get a field of their own, with a name and a date.

**CHALLENGER:** We have a shared workbook. Everybody can edit it at the same time. Isn't that the same?

**MEI:** It solves one problem. Two people don't overwrite each other any more. But ask it a few questions. What was the state of this line last Tuesday? Who has to act now? Has anybody told them? And who said yes?

A workbook is very friendly, but it can't answer that. A register can, because that's what it's made for.

And the spreadsheets don't have to leave the building. They can stay as evidence, or as a copy that somebody reviews.

## Part 3 (393 words, about 2.6 min)

### The tool that people can open

**MEI:** Which tool? This is the moment when some teams disappear for two months, and come back with a comparison of eleven products. Please don't.

The article compares three. Microsoft Lists is often already in your licence, and it looks like a grid, so business people feel at home. But its workflow rules are light, and a very large list needs some care. Jira has strong workflow rules, but your business colleagues need accounts, and a short introduction. And Azure DevOps fits well if your rules already live in Azure Repos.

All three can do the job. So choose the one that your data owners can open today. If they can't get in, you've built a very elegant room without a door. And then a tidy spreadsheet was better.

### Fields that answer questions

**MEI:** Now, which fields? Don't start with fields. Start with the questions that people ask you every week.

What's stopping us from going live? Who has to decide? What has changed since the last load? What's ready to check?

Every field has to help with one of those. A number and a title. What it's about. How serious it is, and which load needs it. Who decides, and who does the work. Those are two different people, so they're two different fields. What was decided, when, and where's the proof. And which file it came from.

Then a few habits. Use lists that people choose from, because otherwise you'll have "Asset", "Assets", and "asset, see comment". Use the same names for things as in your mapping and in your checks. Then a dashboard can join them, and nobody has to translate.

And don't ask for everything on the first day. A new line needs a title, and what it's about. That's all. If it takes ten minutes to report a problem, people won't report it. They'll tell you about it in the kitchen.

### One problem, one line

**CHALLENGER:** We have three thousand assets with no location. That's three thousand lines?

**MEI:** That's one line. One problem, with a link to the list of three thousand. Because there's one decision to take, and not three thousand of them.

And agree on what the words mean. In the article's example, a blocker stops the go-live. A major issue needs a workaround that's written down. And a minor one can be accepted, with a decision. If you skip this, everything becomes a blocker by Friday.

## Part 4 (296 words, about 2.0 min)

### Six steps from new to closed

**MEI:** Now the line has to move. If you have fifteen states, people skip them. If you have two, you can't see where anything's stuck. For most migrations, six are enough. Let's follow our assets.

New. Somebody has seen the problem. Anybody can do that.

Triaged. Somebody has looked at it, said how serious it is, and given it an owner. And they've found that two other people had reported the same thing, so now it's one line.

Awaiting decision. The options are clear, and the owner has to act.

Fix in progress. The decision is written down, and somebody's working.

Ready to verify. It's done, and we're waiting for the next load, to see whether it's really done.

And closed. The load has run, and there's proof.

There are two doors on the side. Rejected, for something that isn't a problem, always with a reason. And deferred, for something that we'll do after go-live. But that needs a clear yes from the owner, and a date. "Later" isn't a date.

### The queue that tells the truth

**MEI:** Watch one of those states more than all the others. Awaiting decision.

If work is waiting there, it isn't waiting for technology. It's waiting for people. And if that queue grows, don't call another status meeting. Sit down for a short time, and decide.

**CHALLENGER:** Can't the project team just decide, and move it on?

**MEI:** I understand the temptation. No. Only the owner, or somebody that the owner has named, records a decision. And there are two more rules like that. Nothing closes without evidence. And if a fix fails, the line goes back to "in progress", and not to "new". So its whole story stays in one place.

How strictly the tool can guard that depends on the tool. The article explains it for all three.

## Part 5 (210 words, about 1.4 min)

### Show me mine

**MEI:** When somebody opens the register, what do they see? If it's six hundred lines, they'll close it again.

So build a view for each person. The owner sees the decisions that are waiting for her. The programme sees the blockers. The migration team sees what's ready for the next load. Everybody can see what was decided in the last week. And one person sees the lines that have no owner, or that nobody has touched for a long time.

The same goes for emails. One email when a decision needs you, that's useful. One email for every comment, that's noise. After a week, people make a rule that sends them all to a folder. And in that folder, there's the one that mattered.

### Talk here, decide there

**MEI:** And keep two things apart. The discussion, and the result.

The comments are for talking. "What about the old ones?" "Didn't we try that?" That can be as long as you like.

But the decision is one clear sentence, in its own field. The article has a good example. Assets without a location are loaded to a holding location for their site, and corrected after go-live.

Do you hear it? That's the answer to our phone call. One sentence. Somebody can read it out in ten seconds.

## Part 6 (218 words, about 1.5 min)

### Bring the old files home, once

**MEI:** So what do you do with the fifty files? Treat it like a small migration of its own.

First, find them all. You won't have fifty. You'll have more.

Then, for each object, find out which copy is the right one. If two copies disagree, the owner decides, and not the one who shouts louder. Then make the words the same. Look for the same problem in several files, because it's usually there.

Load the open items, and the recent decisions. The old closed ones, you don't load line by line. You attach them, as evidence. And write on every new line which file it came from, and which row. Somebody will ask.

Try it on a copy first. And count. How many were open in the file, and how many arrived? Then let the owners confirm it.

**CHALLENGER:** And we keep the old files running for a few weeks, just to be safe?

**MEI:** It sounds safe. It's the opposite. If people can still write in the old file, they will. And within weeks, you've got two truths again.

So once an object has moved in, its files are frozen. Read-only, with a note at the top that says where to go. Do one object as a pilot. Then move the rest, in a short period that you've planned.

## Part 7 (179 words, about 1.2 min)

### Start with one question

**MEI:** A register doesn't repair any data. I should be honest about that. But it gives you one answer, and it's the current one.

So this week, do our little experiment. Choose a decision that you know was made. Ask three people to find it. Not to remember it. To find it. With a name and a date.

Then look at the clock. If it takes more than a minute, that decision could be the very first line in your new register.

### Close

**MEI:** The article is on the SCAITECHS website, with the fields, the six states and the eight steps for the import.

And our phone call? Three months later, it rang again. "Quick question. What did we decide about the assets without a location?"

Somebody opened the register, and read out one sentence, one name and one date. There was a silence on the line.

"Oh," said the voice. "That really was quick."

**NARRATION:** Thanks for watching. The people and the numbers were invented. Check what your own licences and tools allow, and agree the rules with your own data owners.
