# Is Databricks Right for Your Company? Ten Questions Before You Decide: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Asks the questions: Ada. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; SQL SERVER = "sequel server"; DB2 = "D B two"; DBU = "D B U"; JDBC = "J D B C"; AI = "A I"; ORACLE is read as a word. Read at about 150 words a minute.

Spoken words: 1477. Estimated runtime at 150 wpm: 9:51 plus a 20 s end card.

## Part 1 (145 words, about 1.0 min)

### Hook

**NARRATION:** A company builds its first tables on a new data platform in six weeks. In week seven, a load fails, and nobody can repair it.

The only engineer is on holiday. There was a budget for computers, but none for a second person.

**MEI:** I'm Mei, an AI-generated presenter.

That company is invented, and so are the others in this film. This is general information, not advice for your contract, and the sources are in the article.

You'll learn how to tell if Databricks fits your company, when the honest answer is no, and what really drives the bill.

One warning first. We couldn't read Databricks' own pages on prices and free offers. What I say about them comes from several independent sources that agreed in December twenty twenty-six. It may be wrong, or it may have changed. So check the official page before you decide.

## Part 2 (254 words, about 1.7 min)

### What it is, and when it fits

**MEI:** Databricks is a data platform. It's built on Apache Spark, an engine that spreads work over many computers. Your tables stay as open files in cloud storage, and a catalogue controls who may see them.

It deserves a serious look when three things are true together. Your data is large or mixed. Your people write and maintain code. And you have a use that a normal database handles badly.

If you have a few business systems, a team that works in SQL, and a wish for better reports, the answer is probably "not now". A well-kept database can do that work with fewer parts.

**CHALLENGER:** But Databricks has SQL warehouses. A team that writes only SQL can use it too.

**MEI:** It can, yes. The question is whether that team needs all the rest.

### Three questions that stop the project

**MEI:** The article has ten questions. Three of them can each stop the project alone: purpose, people and money.

Purpose. Which decision must improve, and who owns it? A platform without a decision becomes a copy of everything that answers nothing.

People. Who repairs it on Monday? One person who understands the platform is a risk, not a team. And if a partner will run it, ask who'll do that work in the third year.

Money. Who looks at the bill every week? When charges follow use, a mistake costs money the same night. Somebody must see it the next morning, and have the right to stop it.

If one of these has no name beside it, stop there. Find the name first.

## Part 3 (202 words, about 1.3 min)

### Measure before you call it big

**CHALLENGER:** Our data is huge, though. Surely that decides it?

**MEI:** Have you measured it? It's easy to guess the size wrong.

You need three numbers. The total size. The rows that change in a day. And the time of your longest load.

The article has a short query for SQL SERVER that lists your twenty largest tables. It only reads. We haven't run it for the article, so test it first.

Then look at the list and ask one thing. Do the reports really need all of this? Logs, attachments and old copies often fill the space.

Here's one public reference point. Microsoft has a design for moving an existing SQL SERVER warehouse of less than one terabyte. That design uses a database, not a lakehouse. For a completely new platform, the same page points to a lakehouse on Microsoft Fabric.

That's Microsoft's advice for its own products. It isn't a limit of Databricks. Our own view is that size alone never decides. But below that level, the larger platform has to prove its value.

And remember, a slow report is not proof of big data. Check the indexes, the statistics and the report's own query first. It's a cheaper place to begin.

## Part 4 (208 words, about 1.4 min)

### The clear cases for no

**MEI:** Now, when should you say no, at least for this year?

Say no when you need one good reporting database. Build that first. It's also the best preparation for a platform later.

Say no when your problem is that two totals don't agree. That's a question of definitions. A new platform shows the same argument on a new screen.

Say no when the data may not leave your own servers, because Databricks is a cloud service. But read the rule itself. Some rules forbid only certain regions, not every cloud.

And say no when the only reason is a competitor, or a good talk at a conference.

"Not yet" is a fine answer too. Perhaps the need is real, but there's no second engineer. Put a date beside it, and the event that would change it.

### Check your sources by name

**MEI:** Before anyone draws an architecture, look for each of your systems on the connector page.

When we last checked, in December twenty twenty-six, Databricks listed managed connectors for ORACLE and SQL SERVER, among others. There was none for DB2.

That doesn't rule DB2 out. There's a general route with a JDBC driver. But then your team supplies the driver and the logic. Check the official page for your own engine and version.

## Part 5 (209 words, about 1.4 min)

### What drives the bill

**MEI:** Let's talk about money. The independent sources describe it like this.

Databricks counts compute in units called DBU, second by second. With classic compute, you get a second bill, from the cloud provider, for the machines, disks and network. With serverless compute, the machines are included, and the rate for each unit is higher.

**CHALLENGER:** So classic is cheaper, because the rate is lower?

**MEI:** You can't tell from the rate. Take one real job, put both bills on the table, and compare the whole cost.

The first driver is much simpler. How many hours is something running?

Think of a month with thirty days. Compute that nobody stops runs for seven hundred and twenty hours. In office hours only, ten hours on twenty-two working days, it's two hundred and twenty. And one job of thirty minutes each night? Fifteen hours.

The need didn't change. The habit did.

So in the first week of a trial, ask after how many quiet minutes each thing stops. Ask who gets a message when spending passes a limit, and whether anything stops by itself. And ask to see the cost of one job, one team and one report.

The largest line may be none of these. It's often the time of your own people.

## Part 6 (200 words, about 1.3 min)

### Two invented companies

**MEI:** Let's try this on two invented companies.

Company A wants the monthly cost of each site. It has a hundred and eighty gigabytes, four sources, and two people who write SQL. Nobody watches the bill yet.

The answer is no. Company A keeps its database, agrees its definitions, and moves the heavy reports to a separate copy. It looks again in a year. It loses little, because its definitions and most of its tables will still be useful.

Company B wants fewer machine stops. It has nine terabytes, and three hundred million sensor rows arrive every day. Four people write SQL and Python, and there's an AI model with an owner.

**CHALLENGER:** So company B can sign the contract.

**MEI:** Not at once. It runs a trial. There's still an open risk, because only one of those four engineers has run Spark before.

### If AI is the reason

**MEI:** What if AI is your main reason? Then ask first whether the model needs this platform at all. An ordinary database may hold everything it has to read.

AI can help with drafts. It can write a first load, or explain an error message. It can't know that the result is correct, and it can't take responsibility at night.

## Part 7 (112 words, about 0.7 min)

### Test the exit first

**MEI:** One question is almost always forgotten. How would you leave?

Open table formats make the data easier to move. They don't move the pipelines, the permissions, the notebooks or the dashboards. In our judgement, permissions, job schedules and dashboards are usually built again.

So test it during the trial. Read one table with a second tool. Compare the number of rows and one total, and write down how long it took.

There's a free edition for learning the screens, and a free trial for something closer to real use. Read their limits on the official page. And don't put company or personal data in a free account before your security team agrees.

## Part 8 (147 words, about 1.0 min)

### Tomorrow morning

**MEI:** Tomorrow morning, take one sheet of paper and write three lines. The decision that must improve, and its owner. Two people who can run the platform. And the person who'll watch the bill.

If a line stays empty, you've found your next job, and it isn't choosing software. If all three are full, measure your data, and answer the other seven questions with the people who'll use, run and pay for the platform.

If those answers still point to a platform, plan a short test, against at least one alternative. The article on the SCAITECHS website has all ten questions and a checklist.

### Close

**MEI:** Name the decision, the people and the money. Then talk about the platform.

**NARRATION:** Thanks for watching. The companies and their numbers were invented. This film is independent of the vendors named. Prices, limits and connectors change, so check the official pages before you decide.
