# Maximo Data Into Snowflake: Batch Extracts or Change Data Capture?: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1525. Estimated runtime at 150 wpm: 10:10 plus a 20 s end card.

## Part 1 (135 words, about 0.9 min)

### Hook

**NARRATION:** Four people share a kitchen. Every evening, one of them opens the fridge and writes down what's new. Milk. Tomatoes. A chocolate cake.

On Thursday, the list still says that there's a chocolate cake.

There's no chocolate cake.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The kitchen and the four people are invented, and so are the small examples in this film.

The person with the list did nothing wrong. They wrote down everything that was new, every single evening. But nobody asked them to write down what had gone.

That's exactly how a copy of Maximo in Snowflake can start to lie. So let's look at two ways to move the data, how each one fails, and three questions that choose between them.

## Part 2 (275 words, about 1.8 min)

### The evening list

**MEI:** The first way is the evening list. It's called a batch extract.

On a schedule, usually every night or every few hours, a job reads the Maximo database. It can copy whole tables. That's a full extract. Or it can copy only the rows that changed since last time, and that's an incremental extract.

To find those rows, it needs a column that moves forward with each change. Maximo offers two. There's the row stamp, which every persistent table has. And there's the change date, which many of the main business tables have too, such as work orders and assets.

It's simple. You need SQL, and something that runs it on time. The cost comes in short bursts that you can predict.

The price is the delay. Your data is some hours old.

### The notebook on the door

**MEI:** The second way is different. Imagine a notebook that hangs on the fridge door. Every time somebody opens it, they write a line. Cake in. Milk out. Cake out.

A database already keeps a notebook like that. It's the transaction log. And change data capture reads that log. After the first copy, it leaves the tables alone.

So it sees every insert, every update and every delete, in the order in which they happened. And it applies them to Snowflake, often within minutes.

SQL SERVER has this built in. For DB2 and ORACLE, there are replication products that read the log and do the same job.

**CHALLENGER:** Minutes instead of hours, and nothing gets lost. Why would anybody still use the evening list?

**MEI:** Because a notebook needs somebody to look after it. We'll come to that. First, let's go back to the cake.

## Part 3 (284 words, about 1.9 min)

### The rows that leave quietly

**MEI:** You might say that people don't delete things in Maximo. And it's true that users rarely delete business records.

But configuration tables change. Child records disappear, such as labour transactions. And when somebody repairs bad data, some rows are removed on purpose.

An incremental extract never sees it. It follows a column that changes, and a deleted row has no columns left to change.

So your copy keeps the row, for ever. A few hours of labour that no longer exist, still sitting in the monthly cost.

The repair is a weekly check. You take all the primary keys from Maximo. Only the keys, not the whole rows. You compare them with the keys in Snowflake. And when a key exists in Snowflake but no longer in Maximo, you mark that row as deleted.

In our kitchen, that's one person, once a week, who takes the list and really looks inside the fridge.

### The wrong clock

**MEI:** There's a second quiet mistake, and it's about those two columns.

The change date is set by the application. So when somebody saves a work order on the screen, it moves. But if somebody corrects data directly, with a SQL script, the change date may not move at all. The row is different, and your extract walks straight past it.

The row stamp is maintained by the database, on every write. So prefer the row stamp, wherever your extract tool can read it reliably.

And the third mistake is simply the time of day. Some history tables are large. The status history, for example, or the material transactions. Don't read them from the live database at eight in the morning, when everybody's arriving. Use a read replica, or a restored copy.

## Part 4 (308 words, about 2.1 min)

### Looking after the notebook

**MEI:** Now let's be just as strict with change data capture.

It needs to read the transaction log. The database team will be careful about that, and they're right. So expect a security review, a dedicated account, and a conversation about how long the log is kept.

That last point sounds boring. It isn't.

Databases don't keep the log for ever. At some point, the old part is cut off. If your replication tool is slow, and falls behind, and the log is cut before the tool has read it, then the tool has lost its place. And you must copy the whole table again.

It's as if somebody tore the first pages out of the notebook, before you'd read them.

### Too much news

**MEI:** The other problem is the opposite. You get everything, including the noise.

One work order can be updated dozens of times in a day. Somebody opens it. Somebody changes the priority. Somebody adds a comma.

In Snowflake, you pay for computing power, and that power is called a warehouse. If you merge every small change at the moment it arrives, the warehouse never rests. And the bill grows quickly.

**CHALLENGER:** But we bought it because it's live.

**MEI:** You did. So ask who's looking at it, minute by minute.

Collect the changes in small groups, and merge them every fifteen or thirty minutes. The warehouse works in short bursts, and then it sleeps. The business usually gets the same value, for a fraction of the computing.

### The upgrade

**MEI:** And one warning for both routes. A Maximo upgrade changes the tables.

A move from Maximo 7.6 to Maximo Application Suite 9.2 adds columns, and alters others. Your batch queries may need the new columns. Your replication may need a new first copy of the tables that changed.

So put this in the upgrade plan. Not in the list of surprises after the go-live.

## Part 5 (258 words, about 1.7 min)

### Three questions

**MEI:** So which one? Don't choose once, for everything. Choose for each table, with three questions, in this order.

The first question. Who needs the data, and how fresh must it be?

If it's a monthly report, or a trend over the year, a nightly batch is fine. Nobody has ever needed last month's average within ninety seconds. But if it's a live view of urgent jobs that are still open, against a promised time, then minutes may be worth the money.

The second question. Do deletes matter for this table? If they do, and you still choose batch, that's all right. But put the weekly comparison of keys into the plan, with time for somebody to do it.

And the third question is my favourite. Who will run it at two in the morning?

**CHALLENGER:** We have a contractor who built it. He's excellent.

**MEI:** I'm sure he is. And when he's on a beach with no signal?

A pipeline that only one person understands is a liability, however fast it is. A clear batch job, that your own team can start again, is often the better asset.

### Both is a good answer

**MEI:** For many organisations, the answer is a mix.

Batch for the large tables that change slowly, for history, and for the monthly reports. Change data capture for a handful of operational tables, where somebody really does watch the screen. And only if there's a team to run it.

That's not a compromise. It's a decision. As long as every table has a route that's written down, and a person who owns it.

## Part 6 (117 words, about 0.8 min)

### Prove it every day

**MEI:** Whichever route you choose, the pipeline should prove itself every day.

Count the rows for each site, on both sides. Count them for each status. Then compare a few totals that people care about, such as the actual labour hours from yesterday.

**CHALLENGER:** And if they don't match, we'll hear about it from the users.

**MEI:** That's how most people find out. It's also the most expensive way, because after that, nobody trusts the correct numbers either.

So write down each difference as an exception, automatically, and let your own team see it first.

And there's a small bonus. When you count every day, you know exactly what you load, and why. That keeps the Snowflake bill honest too.

## Part 7 (148 words, about 1.0 min)

### This week

**MEI:** Here's one small thing to do this week.

Choose one table that you already copy with an incremental extract. Take its keys from Maximo, and take its keys from your copy. Then compare the two lists.

If they're the same, very good. Do it again next week. If your copy has rows that Maximo doesn't have, you've just found your cake.

### Close

**MEI:** The article is on the SCAITECHS website, with the full comparison of the two routes and the daily checks.

And our four people? They kept the evening list. It's simple, and it works. But now, every Sunday, somebody opens the fridge and compares. The list is correct again. The question of who ate the cake is still open.

**NARRATION:** Thanks for watching. The comparison describes typical behaviour, and the kitchen was invented. Check the vendors' documentation for your versions, and test on your own data before you choose.
