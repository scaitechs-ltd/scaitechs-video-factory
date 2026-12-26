# What Will It Cost? Estimating Azure and Fabric Before You Move: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SKU = "S K U"; BI = "B I"; US = "U S"; AI = "A I". Read at about 150 words a minute.

Spoken words: 1610. Estimated runtime at 150 wpm: 10:44 plus a 20 s end card.

## Part 1 (119 words, about 0.8 min)

### Hook

**NARRATION:** The report says five hundred and ten pounds a month. The real monthly cost is nine hundred and ninety. And nobody made a mistake in the sum.

**MEI:** I'm Mei, an AI-generated presenter.

Those prices are invented, but the gap is worth understanding. A free tool can price each SQL SERVER database in a few days. That price can already contain a three-year promise, for the wrong region.

You'll learn which settings to change, which costs to add, and how to turn a tool figure into a budget.

You won't hear any Microsoft prices from me. They change by region, contract and month. The rules I mention were read on the twenty-sixth of December 2026, unless I give another date.

## Part 2 (244 words, about 1.6 min)

### Three tools, then your own sum

**MEI:** You need three tools, and then your own sum.

The first one finds the size of the Azure target, from measured load. That's Azure Catalyst, the name of Azure Migrate since November 2026. For one server, SQL SERVER Management Studio 22 can do it too.

The second is the Azure pricing calculator. It prices that size, in your region and your currency.

The third is the Fabric SKU Estimator. It's in preview, and it gives you a first Fabric size. Then you correct that size with a trial.

### Two reports, two prices

**CHALLENGER:** We have two reports for the same server, and the prices are far apart. Which one is wrong?

**MEI:** Perhaps neither. They start from different settings.

The assessment with Azure Arc is the one that surprises most. Its region is West US, its currency is the US dollar, and both are fixed. And its price already contains a three-year reservation. Set that to "None" first, and take region and currency from the calculator.

Azure Catalyst starts with one day of load history. Change that to one month, with a month end inside. By default, it also ignores the busiest five per cent of the time. That's reasonable for a normal month. It's dangerous for one quiet Tuesday. Microsoft also says that this estimate leaves out backup storage, and doesn't count the log files.

So write seven things beside every price. Region, currency, hours, history, reservation, licence and date. Without them, you can't compare that price with anything.

## Part 3 (311 words, about 2.1 min)

### Three ways to pay less

**MEI:** An Azure SQL price has three main parts: computing power, the SQL licence and storage. Each discount touches only some of them.

Azure Hybrid Benefit lowers the licence part. You bring your own core licences, with Software Assurance or as subscriptions. But Software Assurance isn't free. It stays in another line of your budget. And the benefit doesn't cover serverless or new Hyperscale databases. Older Hyperscale databases could keep it until December 2026, so check yours now.

A reservation, for one or three years, lowers the computing part. It doesn't cover licence, storage or network.

And a database savings plan is a promise to spend a certain amount each hour, across several services. It can cover computing power and licence.

What about Fabric? In the pages we read, we found no similar benefit for your own licences. If you count on them there, ask Microsoft in writing.

### Before you sign a promise

**MEI:** Now a warning, before you sign any promise.

A reservation counts by the hour, and an hour without matching use is lost. Cancelling a reservation is limited, to fifty thousand US dollars in twelve months. A savings plan can't be cancelled or refunded at all.

And one rule changes on the first of February 2027. Microsoft says that reservations bought after that date can't be exchanged any more, if a savings plan covers the same service. It names Azure SQL Database. Those bought before keep one last exchange.

Here's an invented example. A team buys a three-year reservation for sixteen virtual cores, in the week before the move. The report recommended it. But the report was based on one day of load. After two months, tuned queries need only eight cores. Half of the promise is lost, every hour.

So buy a reservation after the move, when you know a month of real use. And buy it only for the part that never sleeps.

## Part 4 (145 words, about 1.0 min)

### What a Fabric size buys

**MEI:** Fabric works differently. You don't pay a price for each database. You rent a capacity, and everything shares it: databases, pipelines, queries and Power BI. Storage is billed separately.

The size is in the name. An F2 has two capacity units, and an F64 has sixty-four.

### The small database that fills a small capacity

**MEI:** Here's a trap. A SQL database in Fabric goes to sleep after fifteen minutes without activity. Then only storage is billed. But as long as it's awake, it's billed for at least two gigabytes of memory.

We calculated what that means, with Microsoft's figures. It's about one point seven four capacity units. So one tiny database that something touches every ten minutes uses at least eighty-seven per cent of an F2, day and night.

**CHALLENGER:** What touches a tiny database every ten minutes?

**MEI:** A monitoring tool can do it. So look for that visitor, before you buy a larger size.

## Part 5 (232 words, about 1.5 min)

### Rent, reserve, or pay for each use

**MEI:** You can pay for Fabric in three ways.

Pay as you go suits office hours, or a pilot. You can pause it, but idle hours still cost.

A reservation suits a steady load. The Fabric price page speaks of a saving of about forty-one per cent, in a copy dated the twenty-seventh of October 2026. With that figure, a reservation is cheaper when the capacity runs more than fifty-nine per cent of the hours. That's about four hundred and thirty-one hours a month. Office hours alone stay far below that.

The third way is on-demand billing, in preview. You pay only for what runs. But for many kinds of work, each unit costs more, and the terms may still change. There's a spend limit, but it isn't a wall. It's checked every five minutes, and work that has started runs to its end.

### Before you press pause

**MEI:** Before you press pause, know what it does. Pausing takes the content of the capacity offline. Queries fail, and mirroring stops. So don't pause a capacity that holds a live application. And if Fabric had spread some of your use over later hours, that use is billed at that moment.

And think of the readers. From size F64, people who only view reports can use a free licence. Below that size, each viewer needs a paid one. With many readers, that line can be larger than the capacity itself.

## Part 6 (245 words, about 1.6 min)

### From the tool figure to a budget

**MEI:** Now let's build the budget. All these prices are invented.

A team has one Managed Instance. Each month, computing costs six hundred pounds, the licence four hundred, and storage a hundred and fifty. That's eleven hundred and fifty pounds, without any discount.

Suppose a reservation takes forty per cent off the computing part. Then it's nine hundred and ten. With their own licence, and no reservation, it's seven hundred and fifty. With both, it's five hundred and ten.

That's four correct prices for one database. The settings decide which one you see.

This team's report has both discounts switched on. So it says five hundred and ten.

Then they add what's missing. A test copy, three hundred. Network, seventy. Backup storage, sixty. Logs and alerts, fifty. The real monthly cost is nine hundred and ninety pounds.

### The first year

**MEI:** The first year also holds the move. Twelve months of the real cost come to eleven thousand, eight hundred and eighty pounds. The old server stays on for three months, and that's two thousand four hundred. Thirty days of work cost twelve thousand.

Together, it's twenty-six thousand, two hundred and eighty pounds. The tool alone would have said six thousand, one hundred and twenty.

And two things are still outside this sum. Software Assurance is paid elsewhere. And the reservation is counted from the first day. If the team measures for two months first, it pays the normal price in those months. That adds four hundred and eighty pounds.

## Part 7 (206 words, about 1.4 min)

### Six steps to an approved budget

**MEI:** So how do you get there? In six steps.

Measure one full month. Run the assessment with no discounts. Price the result in your region. Add the missing costs. Run a pilot, and compare your estimate with the bill. That's the step that corrects the estimate. And at the end, reserve only the base load.

You'll also need to know how fast your databases grow. The article has a query for that. It only reads the history of your full backups, and shows the largest one for each month. We didn't run it, so test it first. Months can be missing, if somebody clears old history.

### Three numbers, not one

**MEI:** Then give the budget holder three numbers: low, expected and high. Say what would move the cost from one to the next.

**CHALLENGER:** Can't I just ask an AI tool for the price?

**MEI:** Not for the price. It may give you last year's number, with full confidence. Prices come from the calculator or your contract, and licence rights come from your agreement. A person signs both.

But AI can read two reports, and list the settings that differ. It can also ask you for costs that you forgot. But remove the server names before you paste a report into any tool.

## Part 8 (108 words, about 0.7 min)

### What to do tomorrow

**MEI:** What can you do tomorrow? Take the last estimate you received, and look for the seven things. Region, currency, hours, history, reservation, licence and date. If one is missing, ask for it.

Then start measuring, so that you have a full month, with a month end inside.

### Close

**MEI:** The article on the SCAITECHS website has the settings of each tool, the licence rules, the budget table, the backup query and a checklist.

**NARRATION:** Thanks for watching. The teams and the prices in pounds were invented. This is general information, not an offer or a quote. Check the rules and prices on the day you decide, and test outside production first.
