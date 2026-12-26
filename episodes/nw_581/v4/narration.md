# Pipelines, Checks and Lineage: Trust the Data Before the AI: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; GDPR = "G D P R"; dbt is spelled out. Read at about 150 words a minute.

Spoken words: 1450. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (97 words, about 0.6 min)
### Hook

**NARRATION:** A table has been empty since Friday. A check notices, and sends a warning. The warning lands in a shared mailbox, beside two hundred others.

Then a planner asks the AI assistant about late jobs at one site. "There are none," it says. Politely.

**ADA:** I'm Ada, an AI-generated presenter.

That team is invented, like all the examples in this film.

After ten minutes, you'll know which bad data must stop a load, and which needs only a warning. You'll have five rules to start with. And you'll know how to follow one number back to its source.

## Part 2 (272 words, about 1.8 min)
### A perfect sentence from a bad table

**ADA:** The assistant didn't break in that story. It read an empty table, and reported what it found. Even the check worked. Only the people didn't hear about it.

An AI can write a perfect sentence from a bad table. So three things help before the AI starts to read.

A pipeline moves and prepares the data, in the same way every time. A check tests the data against a rule. And lineage shows where a value came from, and what depends on it.

I'll use Palantir Foundry as the example, but the three ideas aren't special to it. The product facts come from Palantir's own documentation, as we read it in December 2026. Check them in your own system. SCAITECHS is independent, and is not a partner of Palantir. There's a public debate about Palantir and some public projects, and we take no side.

### Five steps for one pump

**ADA:** Let's follow the jobs of one pump, P-101.

Step one, copy the work orders from the maintenance system. Step two, clean the codes and the dates. Step three, check the rules. Step four, join the jobs to the pump. And step five, people and the AI read the result. Step three is the gate, and it stands before the readers.

In Foundry, the main tool for this is called Pipeline Builder. The vendor describes a drawing board with forms.

**CHALLENGER:** Why not clean the data while we copy it? That saves a step.

**ADA:** Until a cleaning rule turns out to be wrong. So our advice, for any tool, is to keep the raw copy as it arrived. Clean it in a later step. Then you can run the steps again.

## Part 3 (257 words, about 1.7 min)
### The gate and the alarm

**ADA:** The documentation describes two kinds of checks.

The first is a data expectation. It's a rule on the data that goes into a step, or comes out of it. It's tested while the job runs. If it fails, it can stop the job, or let it continue with a warning. Your team decides which.

The second is a health check. It watches the status, the age, the size, the content or the structure of the data. The vendor says that most of these need a finished job before they can give a result. Then a message goes out, or an email.

So our advice is to use the data expectation as the gate, and the health check as the alarm. An alarm that rings after everybody has walked in isn't a gate.

### Old data or wrong data?

**CHALLENGER:** So we stop everything that fails. Isn't that the safe choice?

**ADA:** Then one missing phone number stops everything. Ask one question for each rule. What's worse here, old data or wrong data?

If wrong data could send a person to the wrong pump, stop the load. If a phone number is missing, a warning may be enough.

And work on a real pump still needs the site's own safety checks, by a competent person.

### What do readers see?

**CHALLENGER:** When the load stops, what does the planner see the next morning?

**ADA:** The pages that we read don't explain it clearly. Do the screens and the assistants keep yesterday's data? Do they show its date?

So test it. Break one load on purpose before you go live. Then sit at the planner's desk, and look.

## Part 4 (217 words, about 1.4 min)
### Five rules, not fifty

**ADA:** The vendor's own guide warns that too many checks create noise. So here are five of our own, as a starting point for our pump.

Three stop the load.

Rule one, a unique key. There's one row for each site and job number.

Rule two, a known parent. Every job belongs to a pump that exists in the list.

Rule three, a complete load. The number of rows matches the source, within a margin that you've agreed. If half of the work orders arrive tonight, this is the rule that catches it.

The other two only warn.

Rule four, allowed values. The status is on the agreed list.

Rule five, fresh data. The newest row is less than twenty-six hours old.

For rule two, the article has a short query. It lists every job without a known pump. An empty list is good news.

### Two small traps

**ADA:** Two details from the documentation are easy to miss.

"Updated" doesn't always mean "new". An update that carries no data still counts as an update. So an old table can look fresh.

And a new name is a new check. If you rename a data expectation, its history and its alarm settings are lost.

Must every rule reach a hundred per cent? No. The UK Government's data quality framework asks what's good enough for a purpose.

## Part 5 (206 words, about 1.4 min)
### One map, two directions

**ADA:** Now imagine that a number looks wrong. With lineage, you look at a map first. Each line on it says, "This was made from that." On the left, the maintenance system. Then the clean jobs table. Then the view of the pump. And on the right, the answer from the AI.

Read to the left when you doubt a number. Which step made it, and which source?

Read to the right before you change something. Who'll notice?

A second invented team did exactly that. They wanted to change one status code. First, they read the map to the right. They found two reports and one assistant that used the code. They tested all three.

Foundry has an application for this, called Data Lineage. The vendor says that you can open the tables before and after a data set. Colours can show tables that are out of date.

**CHALLENGER:** So if the map is complete, the number is right?

**ADA:** No. The map shows the way that the data took. It doesn't say that the data is true. A wrong number can travel along a perfectly documented road.

And copies outside the platform may not be on the map at all. Think of the spreadsheet that somebody sent by email.

## Part 6 (291 words, about 1.9 min)
### A name behind every alarm

**ADA:** A tool can run a rule every night. It can't decide what "closed" means. For that, we suggest three roles.

The data owner agrees the rule and the target. When a check fails, the owner decides. Do we use the data, or do we wait?

The pipeline team builds and tests the check. When it fails, they find the step.

And the source team knows how the data is typed in. They correct the record in the source. The UK framework advises that too. Correct the root cause, as close to the source as possible.

Our first team kept only five checks. They made the empty table stop the load. They gave each alarm to one person. And they put the date of the data next to every AI answer. "No late jobs, data from Friday." Now everybody sees the problem.

### Weigh the tool

**ADA:** Do you need a large platform for this? In the vendor's description, moving, testing and mapping sit in one place, close to the AI. But the rules are built with one supplier's tools, and a later move can mean building them again.

There are others. dbt has data tests, and OpenLineage is an open project for lineage. For one source and a few reports, a scheduled query and some notes may be enough.

We give no price. Ask how the computing for pipelines and checks is measured. Ask whether you can export the rules and the lineage. And ask who writes new rules when the project team has left.

One legal point. A technician's name in a work order is personal data. In the United Kingdom and the European Union, the GDPR covers it in a pipeline too. Elsewhere, rules differ. Lineage can help you find where that name went.

## Part 7 (110 words, about 0.7 min)
### Tomorrow morning

**ADA:** Tomorrow morning, take one number from a report that people trust.

Try to follow it back to its source. If you get stuck, you've found the first gap in your map.

Then ask who gets the message if that number stops arriving. If the answer is a mailbox, find a name.

### Close

**ADA:** A good answer needs a good table behind it. Check the table first, and the assistant has a fair chance.

**NARRATION:** Thanks for watching. The teams, the pump and the empty table were invented. This is general information, not legal advice. Products and rules change, so check the current pages. The sources are with the article on the SCAITECHS website.
