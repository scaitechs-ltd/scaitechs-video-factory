# Databricks Alternatives Compared: Fabric, Snowflake, BigQuery, Redshift, watsonx.data, PostgreSQL: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Asks the questions: Ada. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; PostgreSQL = "post-gres"; BigQuery = "big query"; watsonx.data = "Watson X data"; F sixty-four = "eff sixty-four"; AWS = "A W S"; AI = "A I". Read at about 150 words a minute.

Spoken words: 1504. Estimated runtime at 150 wpm: 10:02 plus a 20 s end card.

## Part 1 (149 words, about 1.0 min)

### Hook

**NARRATION:** A vendor's expert spends three days on a trial. The new platform is compared with the company's old database, and it wins easily.

But the old database had missing indexes and old statistics. Nobody had given it three days.

**MEI:** I'm Mei, an AI-generated presenter.

That story is invented, like every company and result in this film. This is general information, not advice for your contract, and the sources are in the article.

You'll learn what separates Databricks from six alternatives, how to cut the list to three, and how to test those three fairly in two weeks.

There's no ranking here, and no best product. Our evidence isn't equal either. We read Microsoft's documentation for Fabric, and extracts of IBM's pages. For the charging of Databricks, Snowflake, BigQuery and Redshift, we rely mainly on independent sources that agree. So check the official page of each product before you decide.

## Part 2 (232 words, about 1.5 min)

### Three kinds of answer

**MEI:** Seven names are easier when you sort them into three kinds.

The first is a database, such as PostgreSQL. It has few parts, and many people know it. But you plan its growth yourself.

The second is a cloud warehouse. Snowflake, BigQuery and Redshift belong here. They're built for SQL analysis, and offered as a service.

The third is a lakehouse platform, for tables and files together. That's Databricks, Microsoft Fabric and watsonx.data. There's more to learn.

The borders aren't sharp, because each product grows into its neighbour's area. So don't choose by the label. Choose by the work that you'll do on a normal Tuesday.

### Where to start looking

**MEI:** Three things decide more than any feature list: your cloud, your team's skills, and your kind of data.

Is Power BI the centre of your work? Put Fabric on the short list. Is your data already in Google Cloud? Look at BigQuery first. In AWS? Look at Redshift first.

If you want a managed SQL warehouse, and you want to choose the cloud yourself, look at Snowflake. If the lakehouse must be able to run on your own servers, look at watsonx.data. And if your engineers write Python for large data or machine learning, look at Databricks.

But if your work is SQL on tables, and the volume is modest, test PostgreSQL first, or the database that you already own.

These are starting points, not results.

## Part 3 (292 words, about 1.9 min)

### What still counts at night?

**CHALLENGER:** Can't we just compare the prices?

**MEI:** Not directly. One product counts hours, another counts the data that a query reads. A price for an hour and a price for a terabyte measure different things.

A better question works for all of them. What is still counted when nobody works?

With Snowflake, the compute you pay for is called a warehouse. Ask after how many quiet minutes it stops. Constant small loads can keep it awake.

With BigQuery, it depends on the model. If you're charged by data scanned, the hours don't matter, but a careless query does. If you're charged by slots, its units of compute, ask when they stop counting.

With Databricks, ask when each kind of compute stops, and who pays for the machines behind it.

A Fabric capacity that you bought through Azure can be paused by a person with the right role. Then its content isn't available. And use that was spread over later hours is added to the bill at that moment. Storage is charged separately.

### Two surprises in Fabric

**MEI:** We read more about Fabric, so here are two details. They aren't a judgement on the others.

First, capacity overage. For use above the size you bought, at the point where Fabric would otherwise slow down or refuse work, it charges three times the pay-as-you-go rate. Microsoft's page says it's switched on by default for a new capacity. Check that setting on the first day.

Second, the readers. Below a size called F sixty-four, each person who opens Power BI content needs a paid licence, or an individual trial. A small capacity with many readers can cost more than it seems.

Ask every other vendor the same question about the reporting tool. And check the official page, because these rules change.

## Part 4 (152 words, about 1.0 min)

### Give the small answer a fair chance

**MEI:** Now the candidate that people forget. A well-kept SQL database is often enough. But "well-kept" is the important word.

So give it the care that a new product would get. Move the reports away from the live system, to a copy. Shape the tables for the reports. Calculate the heavy totals once each night. Cut very large tables into parts, for example by month. And check the indexes and the statistics.

The trial must compare a new platform with this database, not with the neglected one.

**CHALLENGER:** And when is a database really not enough?

**MEI:** When the loads still don't fit in the night after all that work. When most of your data is files or sensor streams. Or when several teams need large compute at the same time.

And "free" still has a price. PostgreSQL has no licence fee. But it needs updates, backups, and a second person who can repair it.

## Part 5 (285 words, about 1.9 min)

### Cut the list to three

**MEI:** Seven trials would take months. So remove products first, each for a reason that you can write down.

Where may your data be stored? Do you already have a contract and people in one cloud? Is there a supported connection for each important system, in your version? Can two of your people work with it after a short course? And can your company buy it, and leave it, on acceptable terms?

Keep two candidates, and add your tuned database. That makes three.

### The same three tasks

**MEI:** Every candidate then gets the same three tasks, with the same frozen data and no personal details.

Task one is to load. Load a full table, then a file of changes, with one deleted row and one row that arrives late. Then load the same file again. The totals mustn't change the second time.

Task two is a report. Take a question that your present system answers slowly. Add a reader who may see only one site. Run it with one person first, and then with as many people as open it on a Monday morning.

Task three shows daily life. A person who didn't build it adds a column. Then somebody stops a load in the middle, and you measure the time until the numbers are correct again. Do that only in the trial environment, never on a live system. For your own database, use a separate copy.

Plan ten working days. And set a spending limit before the first one. An alert only tells you. Ask whether something really stops.

Test at the size that you plan to buy, too. Microsoft sets up a Fabric trial with either four or sixty-four capacity units. A report that's fast on sixty-four can be slow on a smaller size.

## Part 6 (186 words, about 1.2 min)

### Read an invented result

**MEI:** Here's an invented result. We call the platforms X and Y, because these figures say nothing about a real product.

The tuned database needed twenty hours of work for the three tasks. Platform Y needed twenty-three, and platform X thirty-one. The control totals were correct everywhere.

But the slow report took twenty-four seconds on the database. On the platforms, it took five or six.

**CHALLENGER:** Then the platforms win. It's four times faster!

**MEI:** It depends on the rule that you wrote before the trial. This company's rule was simple. The report must open in thirty seconds, and the simplest candidate that passes wins. All three passed, so it keeps the database.

With a limit of ten seconds, only X and Y would pass, and Y needed less work.

The rule comes first, then the winner.

And for the cost, describe your own month on one page. How long do loads run? How many people open reports? How much data is stored? Price that page for every candidate. Then do it again with twice the use, because the cheap one today can be the expensive one next year.

## Part 7 (208 words, about 1.4 min)

### Plan the way out

**MEI:** Before you sign, test how you'd leave. Export one table and count the rows. Run ten queries somewhere else. List the pipelines you'd have to rebuild. And export the list of access rights. If nobody can produce that list, it's a warning.

Open formats help with the data only.

Can AI help? It can translate SQL, and draft the load for each candidate. It can't tell you which product is best for you. It may state a limit that changed last month. So open the official page, and read the sentence yourself.

### Tomorrow morning

**MEI:** Tomorrow morning, don't open a trial account. Write your pass rule in one sentence. How fast must the report be, and who must be able to repair the load?

Then choose your slowest important report, and give your present database some care. That's your first candidate, and you already own it.

The article on the SCAITECHS website has the full comparison, the two-week plan and the checklist.

### Close

**MEI:** Write the rule, tune what you have, and give everybody the same test.

**NARRATION:** Thanks for watching. The companies, platforms X and Y, and all their figures were invented. This film is independent of the vendors named. Prices, licences and limits change, so check the official pages before you decide.
