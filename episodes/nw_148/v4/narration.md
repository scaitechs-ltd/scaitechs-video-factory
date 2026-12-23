# Decode an Undocumented BIRT Report Before You Rebuild It: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1561. Estimated runtime at 150 wpm: 10:24 plus a 20 s end card.

## Part 1 (161 words, about 1.1 min)

### Hook

**NARRATION:** An aunt makes a wonderful lemon cake. Everybody asks for the recipe. So one day, she writes it on a card.

Her nephew follows the card exactly. Every gram, every minute. And it comes out flat, and a little sad.

He phones her. "Oh," she says. "I always leave the butter out overnight. Didn't I write that?"

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The aunt, the nephew and the cake are invented, and so are the small examples that follow.

Now imagine that the cake is an old Maximo report. Somebody built it years ago, and that person has left. You have to rebuild it in a new tool, and you have the card. The SQL. But the butter isn't on the card.

Today we'll find everything that nobody wrote down. And we'll finish with one page that a business owner can sign, and a developer can build from.

## Part 2 (252 words, about 1.7 min)

### Which file is the real one?

**MEI:** Many Maximo reports are made with BIRT, an open-source reporting tool. On the screen, you see only the result. The rules live inside a design file.

So the first question is simple. Which file?

There's one in a developer's folder. There's another in an email. There's one with the word "final" in its name, and one with "final two".

Ignore all of them. Maximo keeps its report designs in the database, and it can export them. So export the design from the environment that the business really uses. That's the only copy that you can trust.

Then write down three small things. The name of the report. The applications where it's registered. And how people start it. From a list, from a single record, or with the scheduler, at some hour when nobody's awake.

**CHALLENGER:** The developer's copy has better comments.

**MEI:** I'm sure that it does. Read the comments, by all means. But rebuild the one that's running.

### Open the file

**MEI:** The design file is XML. That means it's text, and you can read it. So open it twice. Once in the BIRT designer, and once in an ordinary text editor.

Inside, you'll find the data sets. Those are the parts that fetch the data. For each one, write down the SQL, the tables and the views that it uses, and any column that's calculated.

And look carefully for filters. Some of them are in the SQL. Others were added later, in the data set itself, outside the SQL. Those are the ones that people miss.

## Part 3 (262 words, about 1.7 min)

### The query that isn't there

**MEI:** Now, sometimes you look for the SQL, and there isn't any.

Don't panic. In many Maximo reports, the query is built by a script, at the moment when the report opens. The script takes a piece of text, adds another piece, adds a parameter, and at the end there's a query.

It's a letter made of words cut from a newspaper. You can't read it until somebody has glued it together.

So copy the script out. Take one set of inputs that you know. One site, one week. And build the final statement by hand, piece by piece. Only then can you see what really runs.

It's slow. It's also the most useful hour of the whole job.

### The same report, two answers

**MEI:** Next, the parameters. And here's a mystery that you've perhaps met already.

Two people run the same report, on the same morning. One gets forty lines. The other gets six. They're both sure that the report is broken.

It isn't. In Maximo, a user filters a list first, and then runs the report from that list. Maximo takes the filter, and passes it to the report. The report adds it to its own SQL. So the result depends on where you were standing when you started it.

If you rebuild the report without knowing this, you'll get a third answer. And then there'll be three people who are sure.

So write down every parameter. What's its default? Is it required? How does the SQL use it? And look twice at the dates, and at how they're converted, because time zones like to hide there.

## Part 4 (245 words, about 1.6 min)

### Five hiding places

**MEI:** So now you have the full SQL. Are we finished?

This is the moment when most people say yes. And this is where the butter is.

There are five places in a BIRT report where a rule can hide, outside the SQL.

The first is visibility. A row comes back from the database, and then the report decides not to show it.

The second is the layout. The groups and the totals can be made on the page, not in the query. So the number at the bottom exists nowhere in the database.

The third is the event scripts. They run while the page is being drawn, and they can change a value on its way to the paper.

The fourth is a report inside the report. A small table, with its own data set and its own ideas.

And the fifth is a shared library, a file that many reports use together. Your report may take its data source or its styles from there.

**CHALLENGER:** How do I write all of that down without another forty pages?

**MEI:** In plain English, one sentence for each rule. Here's the example from the article. "Rows with a status of cancelled are hidden unless the user ticks Show All."

That's all. No code. A business person can read that sentence, and say "yes", or say "really? Who decided that?" Both answers are useful. And one sentence like that can save you a week of looking for a difference later.

## Part 5 (238 words, about 1.6 min)

### Keep some slices

**MEI:** Now you think that you understand the report. How do you know?

You keep some of the original cake.

Go to production, and run the report with at least three sets of parameters. Not strange ones. Three that the business really uses. Save the results.

Then take the SQL that you've found, run it directly on the database, with the same inputs, and compare.

If they're the same, very good. If they aren't, don't adjust anything yet. A difference means that there's still a rule that you haven't found. Go back to the five hiding places and knock again.

And keep those saved results safe, because they have a second life. When the new report is ready, they're the test. The new one must give the same answers. It isn't a matter of opinion any more.

### The cheapest rebuild of all

**MEI:** But wait. Before you spend another day on this, ask one question. Does anybody still want it?

Maximo records report runs in a usage log. So look. If nobody has run this report for months, find its owner, and ask.

**CHALLENGER:** They'll say that they need it. They always do.

**MEI:** Some will. So don't ask, "Do you need it?" Ask what they did with it the last time. If the answer's a story, keep it. If the answer's a long silence, you may have a report that can retire.

And as the article says, retiring a report is the cheapest migration there is.

## Part 6 (235 words, about 1.6 min)

### One page

**MEI:** Now put it all on one page. Just one.

What the report is for, who owns it and who reads it. Where it's launched from, and its parameters. Where the data comes from. The business rules, in plain English. The known quirks, because every old report has a few. And the saved results that prove it.

One page is short enough for a busy person to read and sign. And it's complete enough for a developer to build the report again, on any platform.

### Copy it, or think again?

**MEI:** And with that page in your hand, you can make the last decision.

If the report is mostly plain SQL, rebuild it. It'll move well to Power BI, or to SQL SERVER Reporting Services, which is Microsoft's tool for printed pages. It's even easier if you already have a reporting model.

One note about that tool. The 2022 version is the last one. From SQL SERVER 2025, Power BI Report Server takes its place, and it runs the same kind of paged report.

But if the report is full of layout scripts, don't copy it. You'd only carry the old tricks into a new house. Start again from the reader. What do they need to see, and what do they do next?

**CHALLENGER:** If we redesign it, we don't need the page, do we?

**MEI:** You need it even more. You can't decide what to leave behind if you don't know what's there.

## Part 7 (168 words, about 1.1 min)

### This week

**MEI:** Here's one small thing to do this week.

Choose one old report that people really use. Export it from production, and open it in a text editor. Then look for just one hidden rule, and write it down in one plain sentence.

Show that sentence to somebody who reads the report every month. Then watch their face. Either they nod, or you've just learned something important.

### Close

**MEI:** The article is on the SCAITECHS website, with the seven steps, the five hiding places and the list for your one page.

And our nephew? He went to his aunt's kitchen, and he didn't ask for the recipe again. He stood there and watched. He wrote down everything she did, including the things that she didn't notice. The next cake was perfect. She says that hers is still better.

**NARRATION:** Thanks for watching. The people and the cake were invented. Work on an exported copy, test outside production, and let the owner of the report confirm the rules before you switch anything off.
