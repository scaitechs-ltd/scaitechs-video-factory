# Three Application Scenarios for DataStage: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Asks the questions: Ada. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DataStage = "data stage"; watsonx.data integration = "Watson X data integration"; Databand = "data band"; IBM = "I B M"; AI = "A I". Read at about 150 words a minute.

Spoken words: 1464. Estimated runtime at 150 wpm: 9:46 plus a 20 s end card.

## Part 1 (129 words, about 0.9 min)

### Hook

**NARRATION:** Eighty-five per cent less time spent on watching and repairing data loads. You can read that figure on a real product page.

But eighty-five per cent of what? And which product did it?

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, and the sources are in the article.

You'll see three situations where DataStage could be used. A large bank, a central data office, and a maintenance team. For each one, we'll ask what's proven, what isn't, and what you can copy.

The first two were published by IBM, which sells the product. We read parts of those pages, and no independent check of them. The third is our own invention, with all its numbers.

Names, versions and prices change, so check the official page before you decide.

## Part 2 (237 words, about 1.6 min)

### A large bank

**MEI:** Let's begin with the bank. Its services depend on many separate systems, and the systems need each other's data.

IBM's story says that DataStage carries the data from one to another. Today, IBM sells the product as watsonx.data integration, formerly DataStage.

That's the pattern. Many sources on one side, one layer in the middle, and prepared data on the other side.

**CHALLENGER:** If a large bank uses it, isn't that proof enough for us?

**MEI:** It proves less than you'd think. The part we read gives no run times, no costs, and no number of jobs. It doesn't say that DataStage was faster than another tool. And it doesn't say that it answers at the moment when a customer asks. So don't take it as proof of real-time use.

A famous name tells you who bought a tool. It doesn't tell you if your problem is the same.

### Forty-five or ten

**MEI:** But you can copy the idea, at any size. And the reason is simple arithmetic.

Imagine ten systems, and each one exchanges data directly with all the others. That can mean forty-five connections. Now put one layer in the middle. You need ten.

With one layer, the rules for customer, date and currency can be the same in every load. And there's one place to see which load ran, and which one didn't.

Notice something, though. That's an argument for any integration tool. It isn't an argument only for this one.

## Part 3 (274 words, about 1.8 min)

### The eighty-five per cent

**MEI:** The second story is about a central data office that wants to spend less time on watching and repairing loads. It's IBM's own office. So here, the publisher and the user are the same company.

IBM reports eighty-five per cent less time for monitoring and troubleshooting. That's the figure from the beginning.

What don't we know? The part we read doesn't say that DataStage caused the result. The product name covers more than DataStage. Another IBM page about the same office seems to point to a different product, called Databand, which watches data pipelines. We saw only its title. So we can't say which product the figure belongs to.

We also saw no starting value, no method and no period.

**CHALLENGER:** So is the number false?

**MEI:** We can't say that either. It's IBM's own figure, and we couldn't check it. Treat it as a reason to measure your own time, not as a promise.

### A percentage needs a base

**MEI:** Here's why the starting value matters. Say your team spends forty hours a month on repairs. Eighty-five per cent less would save thirty-four hours. That's most of a working week.

Now say it spends two hours a month. The same percentage saves less than two hours. No platform pays for itself with that.

So measure first. You don't need a new product for it. For four weeks, write down each problem with a load. When did it fail, and when did somebody notice? How long did it take to find the cause, and how long to repair it? And what was the cause, in five words?

After four weeks, you'll know your silent hours, and you'll see what keeps coming back.

## Part 4 (254 words, about 1.7 min)

### Maintenance data every night

**MEI:** The third scenario is invented, but it may feel familiar.

A maintenance team keeps its assets in one system, its work orders in a second, and its meter readings in a third. Every morning, the planners ask one question. Which equipment is due for service, based on real running hours?

Until now, somebody has copied three files into a spreadsheet.

The new night has an order. Assets load first, because the other records refer to them. Then the work orders, and then the meter readings. After that comes a check, and only then the report.

If the check passes, the report opens. If too many rows are refused, yesterday's numbers stay, with a note. People accept yesterday's numbers, if they know about it.

### One night in numbers

**MEI:** Let's follow one night. The job reads two hundred and sixty thousand rows. It refuses one thousand, two hundred and fifty-two of them. That's about half a per cent.

Every row is either loaded or refused, so the sum closes. The agreed limit is one per cent for each feed, and all three are below it. So the report opens.

**CHALLENGER:** Half a per cent. That's fine, isn't it?

**MEI:** For the limit, yes. For the machines, not always.

Most of the refused rows are meter readings. And without its reading, a machine can seem not yet due for service. The report looks calm, and the machine is waiting.

So the report must list each asset with a refused or missing reading. A good percentage can still hide the one row that matters.

## Part 5 (217 words, about 1.4 min)

### Why the readings were refused

**MEI:** Twelve hundred readings were refused that night. So the team counted the reasons.

Nine hundred had an unknown meter. Two hundred had an empty date. And a hundred were lower than the reading before.

Three in four had the same cause. That's good news, because one repair helps most of them.

New meters arrive with the asset file. On that night, the readings started before the assets were ready. So the meters weren't there yet. Nothing was wrong with the readings. They only came too early.

Now the readings start only when the asset load has ended well. The next night, three hundred were refused, not twelve hundred.

### The hundred lower readings

**MEI:** And the hundred readings that went down? They need a person, not a rule. Perhaps somebody replaced the meter. Perhaps it was set to zero. Or perhaps it's a mistake.

AI can help here, but only up to a point. It can group the reasons, and it could notice that all nine hundred belong to new meters. But it can't decide what a lower reading means. And it shouldn't change a maintenance date by itself, because a wrong date can delay a service that's needed. A competent person decides that.

And before you give a log to an AI service, remove the names, the server names and the passwords.

## Part 6 (201 words, about 1.3 min)

### Is it the right tool?

**CHALLENGER:** So should this maintenance team buy DataStage?

**MEI:** For three feeds? That's hard to defend. Two hundred and sixty thousand rows a night is a small load. The tools of the database, or a small integration service, can do the same work.

If the team already has DataStage, and somebody who knows it, that's different. Then it's a sensible use.

The answer also changes when the number of feeds grows, when several teams share the same rules, or when auditors ask where a number came from.

So here's the general picture. DataStage fits when many systems feed many others, every night, and somebody must be able to explain each number. It's too much for a few files that you load once. And if you need answers within seconds, test that first. Nothing we read proves it.

### What it costs

**MEI:** The cost isn't only the licence. There's the platform under it, the test systems, and the people who look after it. When you count the working hours, the number of feeds matters more than the number of rows. Prices change, so ask for a written offer.

And make sure that two people can look after the loads. One of them will be on holiday some day.

## Part 7 (152 words, about 1.0 min)

### Tomorrow morning

**MEI:** Tomorrow morning, write down one question from the business. "Which equipment is due?" is a good one. "Bring all our data together" isn't.

Then start your four-week list of load problems. A sheet of paper is enough.

Before the first night of any new load, agree the refusal limit, and name an owner for each feed. At three in the morning, nobody wants to discuss one per cent or two.

And if you'd like to try the tool, use invented data. IBM's documentation has a tutorial about an invented bank.

The article on the SCAITECHS website has the full numbers and a checklist.

### Close

**MEI:** Read a success story for the pattern. Then read it again, for what it doesn't say.

**NARRATION:** Thanks for watching. The maintenance team and its numbers were invented, and the other two stories were published by IBM. Check the official pages, and test with your own data, before you decide.
