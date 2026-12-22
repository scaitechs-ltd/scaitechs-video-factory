# AWS Data Architecture for Mid-Sized Organisations: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"). NAT = "nat"; DMS = "D M S"; CSV = "C S V". Read at about 150 words a minute.

Spoken words: 1539. Estimated runtime at 150 wpm: 10:16 plus a 20 s end card.

## Part 1 (107 words, about 0.7 min)

### Hook

**NARRATION:** Same data, same eight hundred and eighty questions, same month. Save the files one way, and in our invented example the answers cost eight hundred and eighty pounds. Save them another way, and they cost four pounds forty.

No discount, no new product. Just a better layout.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll see how that works, with every step of the sum. And you'll get a data platform on Amazon Web Services that a small team can run: which services come first, where the hidden costs sit, and how to connect Power BI.

## Part 2 (281 words, about 1.9 min)

### Three services, not thirteen

**MARK:** AWS gives you many ways to do the same data job. For a small team, that choice is the first risk.

You can start with three services.

Amazon S3 keeps the files. That's your storage.

AWS Glue keeps the catalogue, which says what's in the files, and runs the jobs that transform them.

And Amazon Athena lets you ask questions in S Q L, directly on the files, with no server to manage.

Data comes in from your sources, and Power BI or another tool shows the results. That's a useful platform. The data stays in S3, and the tools around it can change.

### Earn your extras

**MARK:** Everything else is an addition, and each addition needs a reason.

DMS copies changes from a database during the day. Add it when somebody really needs changes during the day.

Redshift Serverless is a data warehouse. Add it when many people query large tables at once.

Lake Formation controls access. Add it when some people may see only certain rows or columns.

And Step Functions puts jobs in order. Add it when jobs depend on each other.

**CHALLENGER:** Wouldn't it be simpler to put it all in now, and be ready?

**MARK:** Ready for what? Each one is something else to pay for, watch and repair.

Take an invented team. They ran DMS all day, every day, to feed one report. Managers opened that report on the first Monday of the month.

The project had asked, how fast can we go? Nobody had asked, when is the number used?

A nightly export replaced it. In the invented budget we'll see later, that saves a hundred and forty pounds a month. For a monthly meeting, last night is fast enough.

## Part 3 (273 words, about 1.8 min)

### The eight hundred and eighty pounds

**MARK:** Now, that bill. The price in our example is a round number: five pounds for each terabyte. In December 2026, AWS used five dollars in the examples on its own pricing page, so check your region.

With Athena's on-demand price, you pay for the data each query reads. Not for the answer. For the reading.

So picture a library that charges you by the page. How much do you have to read to find one fact?

Our team has a job history of two hundred gigabytes, saved as CSV, plain text files. They run forty queries on each of twenty-two working days. Eight hundred and eighty queries.

In a CSV file there's no shortcut. Every query reads all two hundred gigabytes. Over the month, that's a hundred and seventy-six terabytes. Eight hundred and eighty pounds.

### Two changes

**MARK:** First change. Save the same data as Parquet. It's an open format that stores data by column, so a query reads only the columns it needs.

In our example, the files shrink to forty gigabytes, and a query needs a quarter of that. Ten gigabytes. The bill falls to forty-four pounds.

Second change. Split the table by month. Those pieces are called partitions, and a query skips the months it doesn't need.

Our team keeps thirty months and usually asks about three. So each query reads one gigabyte. Four pounds forty.

Nobody bought anything. Nobody negotiated. They just stopped reading pages they didn't need.

**CHALLENGER:** So split it by day, and pay even less?

**MARK:** Careful. Cut too small, and you get thousands of tiny files, and that makes queries slower. Start with months, and only then think about days.

## Part 4 (315 words, about 2.1 min)

### When rows change

**MARK:** There's a catch. Maintenance and finance records don't sit still. A job is opened, then approved, then closed. And plain Parquet files have no simple way to change one row.

That's the job of Apache Iceberg. It's an open table format that adds updates, deletes and history on top of the files. Athena can create these tables and change them.

But Iceberg needs housekeeping. Many small updates leave many small files, and old versions of the table, called snapshots.

So plan a regular job. One command, optimize, packs the small files together. Another, vacuum, removes the old snapshots.

Vacuum also removes your history. So first agree how far back you need to look. It's a poor moment to find out when the auditor is already in the room.

### Close the doors

**MARK:** In the first week, before the real data arrives, close four doors.

Separate accounts for test and production.

People sign on with roles, and no access keys that live for years.

Public access to storage is blocked, and the data is encrypted.

And the audit trail sits somewhere the data team can't edit.

Then keep three zones in S3. Pipelines write to raw. Transformations clean the data and write to curated. Reports read only what's published. Nobody builds a report on raw, not even a quick one. Especially not a quick one.

And remember that the security rules of the source don't travel with the data. If a site manager may see only one site, rebuild that limit, in Lake Formation or in the reporting model. Decide which one is responsible.

If you choose Lake Formation, AWS documents two gaps with Athena. A row filter on a table doesn't apply to a view on that table. And the folder where Athena saves its query results isn't protected by it. Limit access to that folder as well, or your careful filter has a back door full of answers.

## Part 5 (273 words, about 1.8 min)

### The costs nobody draws

**MARK:** Now the whole bill. It's invented again, with round prices, for sixty people who use the reports.

The total is one thousand one hundred and sixty pounds a month. More than half of it, six hundred, is Power BI licences.

And the two things everybody argues about, storage and queries? Twenty pounds each. Forty together.

The network costs eighty. Twice as much, and it's the line nobody puts on the diagram.

Here's a common reason. Your jobs talk to S3 through a NAT gateway, a paid exit from your private network. The repair is a gateway endpoint for S3, a direct door with no extra charge. It works inside its own region, and not for traffic from your offices.

Look at storage too. Old file versions can stay for ever, unless a lifecycle rule gives them an end date.

### Put a limit on the accident

**MARK:** And one day, somebody will query the whole table by accident. Probably on a Friday.

An Athena workgroup, a group of users with shared settings, can cancel a query when it passes a set amount of data. You still pay for the data scanned up to that point, but no more.

There's also a limit for the whole workgroup. It sounds the same, and it isn't. It raises an alert, and by itself it doesn't stop anything. Set both.

If you do add Redshift Serverless, you pay for computing time while queries run, plus storage. So the setting to look at is the base capacity. In December 2026, the default is a hundred and twenty-eight units. The smallest is four, in selected regions. Change it before the first query, not after the first invoice.

## Part 6 (143 words, about 1.0 min)

### Connect Power BI

**MARK:** Plenty of organisations keep data on AWS and reports in Power BI. It works, with three checks.

The gateway. For refreshes in the Power BI service, you need a machine with the Athena driver installed. In our invented budget, that's a hundred and twenty pounds a month.

The mode. With Import, Athena is queried at each refresh. With DirectQuery, it's queried at each click, and you pay for each scan. A curious manager with a filter becomes a cost line. Import is the safer start.

And the direction. Data that leaves AWS can be charged. So send small, prepared tables, not the raw history.

**CHALLENGER:** If we're a Microsoft house, should we be on AWS at all?

**MARK:** Fair question. If your team lives in Microsoft tools and has no other reason for AWS, compare the Azure design first. There's an article for that too.

## Part 7 (147 words, about 1.0 min)

### Tomorrow morning

**MARK:** So, tomorrow morning. If you already use Athena, look at your largest table. Is it CSV or Parquet? Is it split by month?

Then check whether your workgroup has a limit for each query. The article has the command, and it changes nothing.

If you're starting from nothing, begin with one decision that needs data. Set up accounts, sign-on and budgets. Load one source, and compare the counts with the original before anybody sees a chart. That's where trust starts.

Publish one report. Then test a restore, and write down how you did it.

### Close

**MARK:** Remember the library that charges by the page. You don't need a bigger budget. You need a better shelf.

The article on the SCAITECHS website has the full sum, the commands, the cost workbook and every source.

**NARRATION:** Thanks for watching. Take real prices from the AWS calculator for your region before you decide.
