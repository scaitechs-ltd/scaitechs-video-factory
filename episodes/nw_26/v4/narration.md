# Why Maximo Data Belongs in a Modern Data Stack, and When It Does Not: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1407. Estimated runtime at 150 wpm: 9:23 plus a 20 s end card.

## Part 1 (93 words, about 0.6 min)

### Hook

**NARRATION:** Maximo can tell you where a pump is today. Ask where it sat in the hierarchy two years ago, and unless somebody switched on audit, the answer may be gone.

Nobody deleted it. Somebody saved a new value, and the old one quietly left the building.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

By the end you'll be able to say whether your Maximo data needs a separate data platform, what it might really cost, and when the right answer is no.

## Part 2 (254 words, about 1.7 min)

### Two kinds of question

**MARK:** Maximo is built to run work. Which jobs are open on this pump? It answers that very well.

It stores each record once, as it stands now, and spreads it over many related tables, so that saving is safe and fast.

Your board asks something else. What did this type of asset cost over five years? Which sites spend more since the contract changed?

Those questions need old values, several systems, and very large reads.

That's the job of a modern data stack. It's a set of separate tools that copy, store, shape and show data. You can replace one part without rebuilding the rest. That's the whole idea, and it matters more than any product name.

You'll hear two words for the store in the middle. A warehouse keeps tables for analysis. A lakehouse keeps tables as open files in cheap storage, and adds the control you'd expect from a database.

### Four signs

**MARK:** So how do you know you need one? Look for four signs.

One: most management reports join Maximo with other systems, such as finance or energy.

Two: you need history that Maximo won't keep.

Three: heavy reports slow down the live system.

And four: two reports give two numbers for the same thing.

One sign alone is weak. Two or three together make a case.

**CHALLENGER:** Our reports are slow. Isn't that enough to buy a platform?

**MARK:** Not by itself. A read replica, which is a synchronised copy of the database, often fixes slow reports for less money. Try the small thing first.

## Part 3 (167 words, about 1.1 min)

### Two numbers, both correct

**MARK:** Let's take that fourth sign into a meeting. The organisation and all its figures are invented.

The maintenance manager reports one thousand two hundred and forty open work orders. The finance partner reports one thousand one hundred and five.

Everyone looks at the person who wrote the report.

But both queries are correct. Finance leaves out jobs that are waiting for parts. That's ninety. Finance also leaves out tasks, the smaller steps inside a job. That's forty-five.

Add ninety and forty-five to the finance figure, and you get the maintenance figure exactly.

So nobody made a mistake. They had two definitions, and one name for both.

The article has a query that splits your own open work this way, site by site. It only reads.

Would a platform settle the argument? No. It can't choose the right definition for you. It gives you one place to write the choice down, test it, and use it in every report.

The choosing still takes two people and a table.

## Part 4 (258 words, about 1.7 min)

### Start keeping history

**MARK:** Now, the one good reason to start something early.

Some changes in Maximo replace the old value. Asset attributes, the location hierarchy, and the frequency of a maintenance plan are typical.

A platform can keep a dated copy of those tables every night. Later you can ask how the hierarchy looked at the end of a quarter, or when a frequency changed.

What it can't do is give you a past that nobody kept. History starts on the day you begin.

And the start is small. Take an invented estate: sixty thousand assets, with forty useful columns. That fits in a file of a few tens of megabytes. After that, store only the rows that changed.

One caution. Old copies hold old personal data too. Agree with your records team how long the history stays, before you collect it.

### Three sizes

**MARK:** When you do build, choose the smallest thing that works. There are three sizes.

A reporting copy suits one system with heavy reports. There's little to build, but it gives you no history beyond Maximo's own.

A warehouse suits several systems when most of the data is tables. SQL skills are enough. Keep an eye on the compute, because that's the part with a meter.

A lakehouse suits long history, documents and models. Storage is cheap. The engineering skill it needs is not.

And if a provider runs your suite as a service, ask first what access you have to the database. That answer decides whether you can copy with SQL, or only through the REST API or files.

## Part 5 (254 words, about 1.7 min)

### An honest sum

**MARK:** Let's talk about money, again with invented figures, not vendor prices.

Three people each spend fourteen hours a month pulling data by hand, at forty pounds an hour. That's one thousand six hundred and eighty pounds.

Meetings to explain the differences take ten more hours. Another four hundred. So today costs two thousand and eighty pounds a month.

Now the platform. Storage and compute, four hundred and fifty. Tools, three hundred. People to run it, nine hundred. Together, one thousand six hundred and fifty.

Notice the biggest line. It's the people.

You save four hundred and thirty pounds a month. If the build costs fifteen thousand, you wait almost thirty-five months to get it back.

**CHALLENGER:** Nearly three years? That's a hard thing to sell.

**MARK:** It is, and I'd say so in the business case. It gets weaker still if the manual work never really stops.

The stronger reasons are control and history. One definition for each figure. Evidence that survives when an old system is retired. Answers that no single system can give.

Start with those, and let the savings support them.

The workbook with the article asks eight questions and does this sum with your numbers. In its invented example, the need scores seventy-two per cent, and the result says build it.

Then look at one line. Can a team run the platform? One out of three.

A good score doesn't remove that risk. Settle it before you buy. And the limits in the workbook are our rule of thumb, not a standard.

## Part 6 (187 words, about 1.2 min)

### What goes wrong

**MARK:** Here's how these projects go wrong.

The first way is to copy everything. In another invented case, a team copied three hundred Maximo tables in four months. A year later, the reports used twenty-two of them.

They had started from a list of tables. Nobody had asked for a list of decisions. The repair was to stop two hundred and seventy-eight loads, and add a table only when a named report needs it.

The second way is to expect the platform to clean the data. A wrong location stays wrong. Now it's wrong in more places.

The third is to forget security. Maximo's security groups don't travel with the data. Limits by site, and limits on personal data, have to be built again.

And the fourth is to forget upgrades. A Maximo upgrade adds and changes columns, so put the copies in the same plan.

When should you not start at all? When nobody can run it. When no business owner will sign the figures. Or when the only complaint is one slow report. You'd get one more system to support, and the same argument about numbers.

## Part 7 (194 words, about 1.3 min)

### Tomorrow morning

**MARK:** So, tomorrow morning. Don't open a product page. Find one decision, and the person who owns it.

Work order cost by asset and year is a good first subject. It needs few tables, finance cares about it, and you can check the total against Maximo.

Then give it twelve weeks. Two weeks to agree the decision and the owner. A few weeks to copy the tables it needs. Then shape them, test them, and agree the definitions. In the last weeks, run the new figure beside the old report.

Write the stop rule on day one. If the figure doesn't match Maximo within the limit you agreed, or if nobody uses it by week twelve, stop. Find out why before you add anything.

### Close

**MARK:** If you keep three things, keep these. Maximo knows today, so history needs a home. A platform holds a definition, but people have to agree it. And the smallest answer that works is a perfectly respectable answer.

The query and the decision workbook are with the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. The examples were invented, so try the sums with your own numbers before you believe mine.
