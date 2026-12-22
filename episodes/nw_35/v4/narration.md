# Azure Data Architecture for Mid-Sized Organisations: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1641. Estimated runtime at 150 wpm: 10:56 plus a 20 s end card.

## Part 1 (88 words, about 0.6 min)

### Hook

**NARRATION:** You set a budget in Azure. The spending passes it. And Azure carries on spending.

It sends you an alert. It doesn't stop.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

We'll design a data platform on Azure that two or three people can really run. You'll get three designs to choose from, the security to settle in the first week, a load that can fail safely, and a cost you can work out before you create anything.

## Part 2 (409 words, about 2.7 min)

### Design for the bad day

**MEI:** Look for a reference diagram of a data platform, and you'll often find fifteen services on it. Beautiful icons. Lots of arrows.

Now look at your team. A few people, who also answer the phone when a report looks odd.

Every service on that diagram needs updates, permissions, alerts, and somebody who understands it. So here's the first rule. Choose the smallest set of services that your team can repair on a bad day.

The second rule is about change. Keep the data in open formats and plain S Q L, so you can grow later without starting again.

Under the icons, every design has the same four groups. Sources, such as maintenance, finance and HR. Something that moves the data. Somewhere to keep it and shape it. And the reports that use it. Only the products change.

### Three designs

**MEI:** So let's meet the products.

The first design is database first. Azure S Q L Database, Data Factory to move the data, and Power BI on top. It has few parts and it's easy to explain. It suits a team that knows S Q L. It's less suited to large raw files.

The second is Microsoft Fabric. Pipelines, storage and Power BI live in one place and share one capacity, which means one pot of computing power. It suits a team with Power BI at the centre.

The third is Azure Databricks. Large volumes, machine learning, and engineers who write code. It's powerful, and you need to keep those skills in the team.

Three questions usually settle it. How much data changes in a day? Thousands of rows, or a few million, fit well in a database.

What does the team know today?

And do you need machine learning, or large files such as sensor data? If not, the third design can wait.

**CHALLENGER:** Doesn't Microsoft already tell us which one to pick?

**MEI:** It publishes reference designs, and they're useful. Read them as a menu, not as a shopping list.

Its database design is meant for moving an existing SQL SERVER warehouse of less than one terabyte. For a completely new platform, the same page points to Fabric. A small S Q L team can still prefer a database. Just compare both first.

And leave the door open. From the first day, keep the raw files in a data lake, in an open format called Parquet. If you change design later, you reload from your own files, not from the source systems.

## Part 3 (249 words, about 1.7 min)

### Boundaries first

**MEI:** Before the first pipeline, settle the boring things. They protect you most, and you only decide them once.

Keep test and production apart.

Then identity. Give access to groups, not to single people. And let services sign in with a managed identity. That's an account Azure looks after, with no password for you to store. A password nobody has is very hard to write on a sticky note.

Then the network. Many Azure data services have a public address unless you close it. People still need to sign in, but the door is visible from the street. Use private endpoints, a private way in from your own network, and then close public access.

Do it in that order, and test first. Power BI needs a way in too. That can be a gateway on a machine in your network. Close the public door too early, and the first thing you lock out is your own report.

### The key that opens everything

**MEI:** The data lake has one surprise.

It has roles, for the whole account or a container, and access lists on the folders. You might expect the stricter one to win. It doesn't. If a role already allows something, a strict list on the folder can't take it away.

And account keys go around both. So switch key access off, when nothing needs it.

You can check. The article has four commands that change nothing. One caution: if the answer for key access is empty, nobody has set it. And the default is allowed.

## Part 4 (217 words, about 1.4 min)

### A load that can fail

**MEI:** Now we move some data. And one night, the load will fail. That's not pessimism, it's a calendar.

The real question is whether you can run it again without harm.

Picture a bookmark. It marks the last change you loaded safely.

You read the bookmark. You copy the newer changes into a raw folder with today's date. You load them into a staging table, a waiting room. Then you merge them into the reporting table by business key, such as the site and the work order number. A row you know is updated. A new one is added.

Then you compare the counts with the source. And only after that, you move the bookmark.

Always last. If you move it first and the load fails, you've skipped those changes, and nothing will tell you.

In the database, put the merge and the bookmark in one transaction, so they all happen or none of them does. After a failure, you're exactly where you were. Run it again. The article has the code. Test it outside production first.

Start reading from a few minutes before the bookmark, to catch a record that was saved late. The pattern accepts the same row twice.

It won't notice deleted rows, though. Give those their own check, perhaps a weekly comparison of keys.

## Part 5 (374 words, about 2.5 min)

### Put a price on it

**MEI:** Now the money. I'm going to use an invented example, with invented round prices. Yours come from the Azure pricing calculator.

Sixty people use the reports, and the design is database first.

Power BI licences are six hundred pounds a month. The reporting database, three hundred and twenty.

Two virtual machines come to two hundred and forty. One moves the data, and one is the Power BI gateway. Microsoft advises against putting both on the same machine, and the second is the one everybody forgets.

Pipelines, logs, private endpoints and lake storage add a hundred and eighty together.

The total is one thousand three hundred and forty pounds a month.

Which line did you expect to be big? Many people say storage. Storage is twenty pounds. The licences for people are about forty-five per cent.

So keep your raw files. They're not the problem.

And growth isn't as frightening as it looks. If the lines that grow with data go up by half, the total goes from one thousand three hundred and forty to one thousand five hundred and seventy.

### When it's Fabric

**CHALLENGER:** With Fabric, can't we just pause it at night and save seventy per cent?

**MEI:** You can pause pay-as-you-go capacity, and the sum looks lovely. Ten hours on twenty-two working days is two hundred and twenty hours, about thirty per cent of a month.

But storage is still billed. Usage that was spread over later hours is added to the bill when you pause. So the saving can be smaller than seventy. And while it's paused, nobody can open the content.

Then there are people. An invented team chose a small capacity, so they could pause it at night. Three months later, it had never been paused.

Why? One report refreshed at three in the morning. Nobody had written down who needed it. It had two readers.

They moved the refresh to seven. Now the capacity starts at half past six in the morning and pauses at seven in the evening.

Check viewer licences too. In Microsoft's documentation, in December 2026, the line is the size called F sixty-four. From there up, people who only view can use a free licence. Below it, they need a paid one. Read the current page before you decide.

## Part 6 (156 words, about 1.0 min)

### Mistakes

**MEI:** So, the mistakes to avoid.

Trusting a budget to stop the spending. It warns you. In December 2026, Microsoft's page said that costs arrive eight to twenty-four hours late, and the budget is checked every twenty-four hours. If you want an automatic stop, you build it yourself, and you test what it switches off.

Starting six sources at once. One trusted report wins more friends than six half-finished feeds.

And a backup that nobody has restored. Until you've tried it, it's a hope with a file name.

### Ninety days

**MEI:** What does a sensible start look like? About thirteen weeks, as an example to adapt.

The first two weeks are for questions, owners and the cost. By week four, the foundations are in. By week eight, one source is loaded and agrees with the original. By week ten, there's a first model and a first report.

The last three weeks are for a restore test and a proper handover.

## Part 7 (148 words, about 1.0 min)

### Tomorrow morning

**CHALLENGER:** We already have half of this running. Where do we begin?

**MEI:** With the four commands that change nothing. Tomorrow morning, see which storage accounts and database servers are open to the public, and which resources have no owner tag. Those are the ones nobody will dare to delete later.

Then draw your platform on one sheet of paper. Beside each service, write the name of the person who can repair it.

If a box has no name, you've found your next decision. Train somebody, or take the box away.

### Close

**MEI:** A good platform isn't the one with the most icons. It's the one your team can fix on a wet Tuesday, with one colleague on holiday.

The article on the SCAITECHS website has the commands, the load pattern, the cost workbook and every source.

**NARRATION:** Thanks for watching. Check prices, limits and licences on Microsoft's own pages before you decide.
