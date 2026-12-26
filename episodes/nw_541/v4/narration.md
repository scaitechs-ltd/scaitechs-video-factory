# Databricks Costs: Jobs, Clusters, Warehouses and the Bills Nobody Expected: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DBU = "D B U"; AWS = "A W S"; BI = "B I". Read at about 150 words a minute.

Spoken words: 1562. Estimated runtime at 150 wpm: 10:25 plus a 20 s end card.

## Part 1 (118 words, about 0.8 min)

### Hook

**NARRATION:** A dashboard refreshes every thirty minutes, day and night. The warehouse behind it is set to stop after forty-five idle minutes. So it never stops.

In a month of thirty days, it's switched on for seven hundred and twenty hours. Each setting looked reasonable alone.

**MEI:** I'm Mei, an AI-generated presenter.

That team is invented, but a Databricks bill often grows just like that: quietly.

You'll learn where the money goes, which settings stop the waste, and how to find the owner of each cost.

One note first. We read the documentation of Azure Databricks, on the twenty-sixth of December 2026. On AWS and Google Cloud, names, defaults and prices can differ. So check the page for your cloud.

## Part 2 (217 words, about 1.4 min)

### Four things, in this order

**MEI:** How do you keep the cost under control? Do four things, in this order.

First, stop idle compute. Every warehouse and every shared cluster gets an auto-stop.

Second, put each job on the right compute. Scheduled work doesn't belong on a cluster made for people.

Third, tag everything from the first day. You can't tag old usage later.

And fourth, look every month at the ten largest costs, each with a name beside it.

A budget comes after these four. It mostly sends a message. It doesn't switch anything off.

### Two bills, or one

**MEI:** Databricks counts processing in Databricks Units, DBU for short. Each type of compute has its own price for one unit.

With classic compute, the machines run in your own cloud account. So you have two bills to add up: the units, and the machines with their disks and network.

With serverless compute, Databricks manages the machines, and the unit price already includes them.

**CHALLENGER:** So is serverless cheaper?

**MEI:** No rule says that it always is. A serverless unit looks expensive beside a classic one, but the classic price has no machine in it.

And a job that keeps its machines busy for hours can cost less on classic compute. So run the same job both ways, with the same data. Then compare the total cost of one run.

## Part 3 (169 words, about 1.1 min)

### Match the compute to the work

**MEI:** All-purpose compute is made for people who explore data. Jobs compute starts for a job, and ends with it.

The price differs too. Microsoft has an example for prepaid units, in the Premium tier. One DBU on all-purpose compute uses nought point five five prepaid units. On jobs compute, it uses nought point three. We read that on the twenty-sixth of December 2026.

For the same number of Databricks Units, that's about one point eight times as much.

There's a second reason to move jobs away. For a job on all-purpose compute, the usage table doesn't record a job number. So it's hard to say what that one job costs.

What about serverless jobs? Check the performance mode. The default starts in less than a minute. Standard mode usually needs four to six minutes to start, and can run longer. But it uses fewer Databricks Units, at the same unit price.

A nightly job can often wait. New jobs start in the default mode, so somebody must switch them.

## Part 4 (311 words, about 2.1 min)

### Surprises on the bill

**MEI:** Now, the bills that nobody expected. The article has six of them. Here are the ones to check first.

The first is the cluster that never stops. Be careful with the value zero. It doesn't mean "stop at once". It means "never stop".

Defaults are a trap too. In the web page, a serverless warehouse stops after ten idle minutes, and a classic or pro one after forty-five. In a deployment file, the default for classic and pro is a hundred and twenty. So always write the value yourself.

The default warehouse size is X-Large. Start smaller, and grow only when queries wait or run too slowly.

Next, the endless query. By default, a warehouse allows a query to run for up to two days. Set a shorter timeout.

Then there's maintenance that runs without a request. It's called predictive optimisation. It works on managed tables in Unity Catalog, and it's on by default. That isn't waste, because it tidies files and saves storage and query time. But it belongs in your report.

And the last one is a new price tier. On Azure, the Standard tier is ending. From the first of October 2026, the remaining workspaces are upgraded to Premium automatically, in phases. So compare the bill before and after.

### Back to the dashboard

**MEI:** What did our invented team do? The dashboard now refreshes ten times a day, on the twenty-two working days of the month. It runs on a serverless warehouse that stops after ten idle minutes.

Each refresh takes five minutes. Add the ten idle minutes, and you have a quarter of an hour. That makes fifty-five hours a month, if nothing else runs there.

**CHALLENGER:** From seven hundred and twenty hours to fifty-five. So that's the saving?

**MEI:** No, those are hours, not money. The two types of warehouse have different prices. Multiply each by its own total cost per hour, and then compare.

## Part 5 (265 words, about 1.8 min)

### Put the limits into a policy

**MEI:** You can't remind everybody every week. So put the limits into a compute policy. That's a set of rules for classic clusters. People can still create a cluster, but only inside the limits.

The article has an example. We haven't tested it, and its names and numbers are invented. It sets a range for the auto-stop, from ten to sixty minutes. It limits the size of one cluster, and it allows only two team names as a tag.

The minimum of ten is important. Without it, somebody can enter zero. And remember, a limit on the size of one cluster isn't a limit on the bill of a month.

Then check who can avoid the policy. One right is called "Allow unrestricted cluster creation", and it also covers SQL warehouses. Give it to very few people.

### Tag first

**MEI:** A tag is a label. Three are enough to begin: team, project and environment.

Before you write one, a warning. Databricks stores tags as plain text. So don't put names of people or other sensitive data in them.

Serverless ignores cluster policies. So for their tags, serverless jobs, notebooks and pipelines need a serverless usage policy. That was in public preview on the twenty-sixth of December 2026.

Existing jobs don't receive it automatically. And if a user has several policies and doesn't choose, the first one in the alphabet wins. So the cost can land on the wrong team.

A pipeline doesn't inherit the policy of the job that starts it. Set it on the pipeline too. A SQL warehouse is simpler: put the tags in its own settings.

## Part 6 (119 words, about 0.8 min)

### Find the owner

**MEI:** Databricks writes usage to a system table. The article has a query for it. The query only reads, but we didn't run it, so test it first. It shows thirty days of cost at list price, by product and by team.

Read the result with care. The list price isn't your price. Discounts and prepaid units aren't in it.

The virtual machines of classic compute aren't in it either. Find those in Microsoft Cost Management.

Records normally arrive within twelve hours, so don't judge the current day. And keep the negative rows. They correct earlier mistakes.

The most useful line is the one that says "no tag". If it's large, repair the tags before you discuss who should save.

## Part 7 (244 words, about 1.6 min)

### Budgets warn

**CHALLENGER:** Why not just set a budget, and let it stop everything at the limit?

**MEI:** Because for normal compute, it can't. A budget compares list prices, in US dollars, with a threshold. Then it sends an email, up to twenty-four hours later. The documentation offers blocking only for some AI services.

So the real limits are auto-stop, policies, timeouts and warehouse sizes. And the email needs a named reader, with an agreed action. A mailbox that nobody opens saves nothing.

What about prepaid units? They lower the DBU price, if you commit for one or three years. But all purchases are final, and they don't cover machines, storage or network. So buy only after some months of clean, measured use.

### Thirty minutes a month

**MEI:** Then hold a review of thirty minutes each month. Take one full month, from both bills. List the ten largest costs, and put an owner beside each. No owner, no saving.

Before you stop or shrink anything, ask that owner. The expensive job may feed the month-end report. A warehouse that's too small makes queries wait, and a job that gets only half of its former compute may miss its deadline. So agree on how fresh each report must be.

Then decide: keep, shrink, move or stop. Next month, check the result.

AI can explain a policy, draft the query, or point to a job whose cost jumped. But it can invent a column name, and it doesn't know what your business needs. The owner decides what's switched off.

## Part 8 (119 words, about 0.8 min)

### What to do tomorrow

**MEI:** What can you do tomorrow? Open the list of your warehouses and clusters, and read each auto-stop value. Look for a zero, and for a value that nobody chose.

Then compare it with the refresh times of your dashboards. And look for scheduled jobs that run on all-purpose compute.

### Close

**MEI:** So don't start with the budget. Start with the machine that never sleeps.

The article on the SCAITECHS website has the policy, the query, all six surprises, and a checklist to use before the next bill.

**NARRATION:** Thanks for watching. The dashboard team, the policy and their figures were invented. This is general information, so check the prices for your own cloud and agreement, and test every setting outside production first.
