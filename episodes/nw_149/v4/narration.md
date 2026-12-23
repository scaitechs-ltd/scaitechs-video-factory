# BIRT on SQL Data Sets: Reports That Move Easily to Power BI: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1617. Estimated runtime at 150 wpm: 10:47 plus a 20 s end card.

## Part 1 (162 words, about 1.1 min)

### Hook

**NARRATION:** A couple are moving house. The lorry is outside. Nearly everything is in it. There's only the wardrobe left.

It's a beautiful wardrobe. A carpenter built it for them, inside the bedroom, years ago.

Four people lift it. They turn it left. They turn it right. And then somebody says it, very quietly. "It was never going to fit through the door, was it?"

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The couple and the wardrobe are invented, and so are the small numbers in my examples.

Many Maximo reports are like that wardrobe. They look perfect in the room where they were built. Then one day, you want to upgrade, or you want to move to Power BI, and you find out what they're made of.

So let's look at how to build a report that comes apart, goes through the door, and stands up again on the other side.

## Part 2 (219 words, about 1.5 min)

### Two reports, one screen

**MEI:** Maximo reports run on BIRT. Inside each report, there's a data set, and in Maximo that data set is a script. It has two halves. One half opens the query and runs it. The other half takes each row, and puts it into the columns of the report.

And with those two halves, people build in two very different ways.

In the first way, there's one complete query. The joins are in it, the filters are in it, the totals are in it. The second half of the script does almost nothing. It only says that this value goes into that column.

In the second way, the logic is everywhere. A value is calculated in JavaScript, one row at a time. For each row, there's another small query. Some values come from Maximo's business objects. And the text of the query changes each time the report runs.

On the screen, you can't see any difference. Both reports show the same lines, with the same logo.

But the first one comes apart with a screwdriver. The second one was built inside the bedroom.

**CHALLENGER:** Ours work. Why should I care how they're built?

**MEI:** As long as nobody moves, you don't have to. But Maximo gets upgraded. Databases change. And one morning, somebody important says "Power BI". On that morning, you'll care.

## Part 3 (245 words, about 1.6 min)

### Four presents

**MEI:** So what do you get, when the whole query is plain SQL? Four things.

You can test it alone. You take the query, you run it in any SQL tool, and you compare the result with the report, row by row.

You can upgrade with less worry. If the script only fills columns, there's very little in it that can break. The upgrade becomes a test, not an adventure.

You can change the database. DB2, ORACLE and SQL SERVER have different ways to handle dates, or to join two pieces of text. In one query, you can see those differences, all in one place. In JavaScript, they're scattered like socks.

And you can use it again. The same query can become a view in the database, a data set in Reporting Services, or a source for Power BI.

### The user's filter

**MEI:** The article has a short example of this style, for work orders with their locations. It's an example, provided as it is. So review it, make a backup, and test it outside production, with the approval of the system owner.

There's one detail in it that's worth knowing. When somebody filters a list in Maximo and then starts the report, Maximo passes that filter along. The query adds it to its own conditions. So the report can respect what the user chose. Test that part with real filters, because this is where the two pieces have to fit together.

Keep that in mind. We'll miss it later.

## Part 4 (183 words, about 1.2 min)

### What goes in the box

**MEI:** Now, a rule that's easy to remember. Rules about the data go into the query. Everything about the appearance stays in the report.

A colour isn't data. A label isn't data. If you put them in the SQL, the next tool gets a query with paint on it.

And there are a few habits in Maximo that make a query last longer.

Don't filter on the word that a site uses for its status. Each site can add a word, or rename one. Use the internal value underneath, because that one stays the same.

Don't read everything in the work order table. It also holds tasks, activities and changes. So say clearly which ones you want.

And when you join an asset or a location, join on the site as well as on the number. Two sites can have a pump with the same number, and they've never met.

**CHALLENGER:** And if people work in two languages?

**MEI:** Then decide early whether the report reads the base description or the translation. It's a small question at the beginning. At the end, it's a big one.

## Part 5 (362 words, about 2.4 min)

### What Maximo did for you

**MEI:** So you have your clean query, and you take it to Power BI. Finished?

Not quite. In the old house, there were things that you never noticed, because they were always there. The heating. The light in the hall. Maximo did three things for BIRT, and Power BI doesn't inherit them.

The first is that filter. In Maximo, it arrived with the report. In Power BI, you design it yourself, with slicers, parameters or fixed views.

The second is security, and please take this one seriously. Maximo decides which sites a person may see. In Power BI, you have to build that again, with row-level security and a map that says which user belongs to which site. If you forget, a person can see sites that Maximo would never have shown them. And they won't complain.

The third is the way to the data. BIRT reads the live database. Power BI needs a gateway, or a replica, or extracts. A gateway lets the Power BI cloud read a database that's on your own site. And sometimes, there's no direct access at all, for example when somebody else hosts your Maximo Application Suite. Then you need extracts, through the REST API or another agreed feed.

### One model, not forty

**MEI:** There's also a change in how you think.

In BIRT, each report usually has its own query. In Power BI, please don't build forty small models. Build one that everybody shares. The facts, such as the work orders and the labour. The things that describe them, such as assets, locations, sites and dates. And the measures, each one defined once.

Your clean queries are the quickest road to that model. Their joins and their filters have already been proved, on your own data.

### How fresh?

**CHALLENGER:** But the old report was live. Will this one be live too?

**MEI:** Usually, it shows the data from the last refresh. The heavy work happens on a schedule, once, for everybody.

So ask how fresh each subject really has to be, and match the refresh to it. There's a way to read the source live, called DirectQuery. Keep it for the few cases that need it. And load only the history that the model uses.

## Part 6 (276 words, about 1.8 min)

### The order of the boxes

**MEI:** Now, how do you move forty reports without losing your weekends?

First, count. Which reports run, who runs them, and how often?

Second, retire the ones that nobody runs. You don't pay the lorry for things that you're going to throw away.

Third, move the reports with clean SQL. They're ready.

And fourth, the difficult ones. The wardrobes. Here's the important part. Rewrite the logic in SQL, but do it in BIRT first. Prove it there. And only then, move it.

**CHALLENGER:** That's twice the work. Why not rewrite it directly in Power BI?

**MEI:** Because if the numbers differ, you won't know who did it. Was it the rewrite, or was it the new model? In BIRT, you compare the old version with the new version, in the same tool. When they agree, you move. After that, if something's different, you know where to look.

And the fifth step is the comparison. Run the BIRT report and the Power BI page with the same parameters, on the same copy of the database. Compare the totals, and a sample of the rows. For each difference, write down the cause.

It sounds dry. But people accept a new tool much faster when it shows them the numbers that they already know.

### Some things stay

**MEI:** And you don't have to move everything. Work packs, printed forms, a document that starts from one Maximo record. Those are happy in BIRT, and Maximo Application Suite still includes it.

Power BI is the better home for dashboards, for trends, and for questions that go across several systems.

So leaving a report where it is can be a decision too. Just make sure that it's a decision.

## Part 7 (170 words, about 1.1 min)

### This week

**MEI:** Here's one small thing to do this week.

Choose one report that many people use. Open it, and look for logic that isn't in the query. A calculation in a script. A small extra query for each row. A lookup through a business object.

Count what you find. If it's zero, that report is ready for the lorry. If it's twelve, you've found a wardrobe. And it's much better to find it now than on moving day.

### Close

**MEI:** The article is on the SCAITECHS website, with the example, the five habits and the order of the move.

And our couple? They called a carpenter. He took the wardrobe apart, very carefully, and he put it together again with screws. It's in the new bedroom now. It looks exactly the same. But this time, it can leave whenever it likes.

**NARRATION:** Thanks for watching. The couple and the wardrobe were invented. Review every script before you use it, test outside production, and check who can see what before you share a new report.
