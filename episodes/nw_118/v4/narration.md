# Waterfall, Agile or Hybrid: Choose the Delivery Model for a Data Migration: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1521. Estimated runtime at 150 wpm: 10:08 plus a 20 s end card.

## Part 1 (154 words, about 1.0 min)

### Hook

**NARRATION:** On the shelf, there's a blue folder. It holds one hundred and forty pages, and eleven signatures. It says exactly how every field in the old system becomes a field in the new one. Everybody is proud of it.

Then the first real data arrives. And on page three, there's a rule for a code that nobody uses. And there's no rule for the code that everybody uses.

Somebody has to open the folder again. Nobody wants to touch it.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The folder and its signatures are invented, and so are the other examples.

People love to argue about how to run a project. Step by step, or in short rounds? For a data migration, the honest answer is both. But in the right places. And there are six questions that tell you how much of each.

## Part 2 (271 words, about 1.8 min)

### Two jobs in one coat

**MARK:** A migration is really two jobs that share a coat.

The first job is learning. What does this field mean? Why are there three spellings of the same supplier? You don't know that at the beginning. You find it out as you go. So short rounds suit it very well.

The second job is the cutover. That's one event, with a fixed window. There's a list of tasks, with times. There's one decision. Go, or don't go. You can't do a little bit of it, see how it feels, and improve it next week.

One job is like learning to cook. The other is like landing a plane. If you use the same method for both, one of them will suffer. And you don't want to be in the plane.

### The folder

**MARK:** So let's look at the folder method first. Its name is waterfall. You analyse, you write the rules, you build, you test, you rehearse, and you switch. Each step ends with a signature.

It has real strengths. Everybody knows what was agreed. It suits a fixed price, and it suits places with strict rules. And if the new system is stable and well known, it can work very well.

But in a strict plan, the real data arrives late, after the decisions. So the business sees the missing values and the duplicates when the documents are already closed.

**CHALLENGER:** Then the analysis wasn't good enough.

**MARK:** Perhaps. But people can't tell you what they don't know. One trial load, during the writing, would have shown it. It's easier to discuss a rule when you can see what it does to your own suppliers.

## Part 3 (196 words, about 1.3 min)

### In short rounds

**MARK:** The other method is agile. You cut the work into slices. Reference data, then locations, then assets, then maintenance plans. Every few weeks, one slice is mapped, built and loaded, as a trial. And the business looks at it.

That's wonderful for learning. The owner of the assets sees her own assets in the new system, within weeks. She'll find in five minutes what a document hides for five months.

But it's harder to steer. Assets sit in locations. So you can't load the assets before the locations are there, however enthusiastic the team is.

And approval fades. In the spring, the owner says yes. In the summer, another round changes something. Is it still a yes? Nobody asks.

### An hour a month

**MARK:** And there's a quiet condition. Those reviews need people. If the owner of the data can give you only a few hours a month, the review becomes a formality. Somebody shows a screen, somebody nods, and the biggest advantage of the method is gone.

So agile works best inside one kind of data. A small team, with its owner, solving things directly. It's across all of them, and on the big night, that you need something firmer.

## Part 4 (326 words, about 2.2 min)

### Three gates

**MARK:** So put the two together. The article calls it a hybrid. There are three fixed gates. And between the gates, people are free to learn.

The first gate comes at the start. What are we moving? Which system is right when two of them disagree? What do we keep, and for how long? And how will we prove that it all arrived?

Then you build, one kind of data after another, in the order in which they depend on each other. Each round has a trial load and a review. The rules are a living document. They can change, and every version is kept.

The second gate closes that period. Each owner signs for their own data. What we repair in the old system. What we correct on the way. And what we accept as it is.

Then come at least two full rehearsals, with data of production size, and with a clock.

And the third gate is the big one. Go, or no go. You don't decide it by the mood in the room. You look at the last rehearsal. The times, the comparison of the numbers, the open problems, and whether the business is ready.

If it's a go, you follow the list that you rehearsed. The old system is read-only, and you've written down the point where you can still go back.

### A gate isn't a party

**CHALLENGER:** We have gates already. Everybody comes, there are slides, and we go on.

**MARK:** Then you have a ceremony. With slides.

A gate needs two things. The conditions, agreed in writing before the day. And one named person, who decides.

And there are only three possible answers. Yes. Yes, with conditions. Or stop, repeat the work, and come back.

The middle one is dangerous, because it's so comfortable. "Yes, but somebody should look at the duplicates." Who's somebody? By when? A condition without an owner doesn't disappear. It waits for you, and it says good morning on the first day after go-live.

## Part 5 (246 words, about 1.6 min)

### Six questions

**MARK:** So how much learning, and how much order? Ask six questions.

Is the new system stable? If people are still configuring it, your rules will move with it. You'll need rounds, almost certainly.

How well do you know the old data? If you've never really looked, expect surprises, and leave room for them.

How do contracts and approvals work? A fixed price needs documents that stand still. The gates can give you those, without freezing the work in between.

How much time do the owners have? If it's very little, plan fewer reviews, and bigger ones. And protect their time for the signatures.

How long is the window for the switch? If it's one short weekend, you need more rehearsals and more automation. That's true for every method.

And is it one move, or several? If you go region by region, or site by site, you'll repeat the same cycle. Then each one should be better than the last. If the fourth is as painful as the first, somebody isn't writing things down.

### Which way do you lean?

**MARK:** If the answers say "we don't know yet", lean towards more rounds. If they say "we've done this before, and nothing's moving", lean towards more order.

**CHALLENGER:** And if half of them say one thing, and half the other?

**MARK:** Then you're normal. That's why the hybrid fits most migrations. But don't choose it because it sounds modern and reasonable. Choose it because you can say which parts are fixed, and which parts are free.

## Part 6 (168 words, about 1.1 min)

### What the method can't do

**MARK:** There's something that the method won't do for you. It won't make the data right.

A method decides how you run the work. The data is right because of habits, and they're the same in every method.

Look at the source before you write the rules. Keep a table with the old key and the new key. Check every load. The counts, the keys, and the totals that the business knows. Keep the rules and the code under version control. Follow every data problem until it's closed. And test the list of tasks for the big night. Don't write it the week before.

I went through those quickly, but they're the ones that save you. You can survive the wrong method with good habits. I wouldn't try it the other way round.

**CHALLENGER:** So which model is the best one?

**MARK:** The one that the sponsor, the owners and the team all understand, and can follow. A clever model that only one person can explain is a very expensive drawing.

## Part 7 (160 words, about 1.1 min)

### Ask for one name

**MARK:** Here's one small thing for this week.

Look at the next gate in your plan. It may be called a milestone, or a board, or a checkpoint. Then ask two questions. What exactly has to be true on that day? And who, by name, can say no?

If you get two clear answers, you have a gate. If somebody says "Well, we usually all agree", you have a coffee break.

### Close

**MARK:** The article is on the SCAITECHS website, with the comparison, the three gates and the six questions.

And the blue folder? They opened it. They changed page three, and they gave it a version number. Then they loaded some real data, and they changed page three again. It isn't so beautiful now. There's coffee on the cover. But it's finally right.

**NARRATION:** Thanks for watching. The folder and the people were invented. Every programme is different, so choose the mix with your own sponsor, your data owners and your delivery team.
