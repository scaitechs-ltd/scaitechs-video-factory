# Take Maximo Reports Off the Production Database: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1499. Estimated runtime at 150 wpm: 9:60 plus a 20 s end card.

## Part 1 (163 words, about 1.1 min)

### Hook

**NARRATION:** Monday morning. A technician is standing in a plant room, with a phone in one hand and a torch in the other. The job's done. The pump is running. He only has to save the work order.

He presses the button. And a small circle begins to turn.

It turns, and it turns. He looks at the pump. The pump looks fine. He looks at the circle.

He doesn't know it, but at this exact moment, at six different sites, people have just opened the same report.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The whole story today is invented. The organisation, the technician, the reports and every number. It describes no real place.

But perhaps you know that circle. So let's see how our invented team made it go away. They found the reports that mattered, they gave them somewhere else to read, and they proved the numbers before they switched.

## Part 2 (139 words, about 0.9 min)

### One kitchen, too many cooks

**MEI:** This organisation has six sites. Every Monday, the planners at all six open the weekly backlog report, at the same time. It's natural. It's Monday.

That report reads the production database. The same one where the technicians save their work. So the technicians wait.

And there's more. Two Power BI reports refresh every hour, from the same place, and sometimes they block each other. And the database team has a new hobby. They look for reports that have been running too long, and they stop them by hand.

One database, and everybody needs it at nine o'clock.

**CHALLENGER:** So buy a bigger server.

**MEI:** You could. But first, answer one question. Which reports are we doing this for?

And when somebody asked that question, the room went quiet. There were forty reports. And nobody could say which ones were still used.

## Part 3 (219 words, about 1.5 min)

### Ask the log, not the people

**MEI:** So they measured, before they moved anything.

Maximo keeps a usage log for its reports. The team read six months of it. For each report, they looked at how often it ran, and how long it took on average. For Power BI, the workspace has its own usage metrics, and they tell you the same thing.

And the forty reports fell into four groups.

Fourteen were run rarely. Eleven were run every week or more, and they were fast. Nine were run every week or more, and they were slow. And six hadn't been opened by anybody, in six months.

Fourteen, eleven, nine and six. That's our forty.

Now look at the problem again. It isn't forty reports. It's nine. Nine reports that people use often, and that take a long time. Those are the ones to move first.

### Four groups, four decisions

**MEI:** The eleven fast ones? Leave them alone for now. They're not hurting anybody.

The fourteen rare ones? Ask the owners. If somebody has a good reason, keep it. If nobody claims it, let it go.

And the six that nobody opened? Retire them, but give notice first. Somebody may have a report that they need once a year, and you'd like to hear about it before you remove it.

That's the nice thing about measuring. The job usually becomes smaller.

## Part 4 (252 words, about 1.7 min)

### Two places to read from

**MEI:** So where do the nine reports go? The team had two choices.

The first is a live copy. SQL SERVER can keep a second copy of the database up to date, all the time, and it lets reports read from that copy. It's called a readable secondary. It's part of something called an Always On availability group.

What do you get? The data is almost live. And the queries hardly change, because the tables are the same.

But that's also its limit. The tables are the same. They're just as complicated as they were before. And you can't write anything to it. Remember that. It's going to bite somebody in a minute.

The second choice is a separate reporting database, which you load every night. Here, you can give the data a shape that's good for reports. But it's up to one day old, and somebody has to build the load, and watch it.

**CHALLENGER:** So which one is better?

**MEI:** It depends on who's reading, and what they do next.

The planners have a meeting in the morning. They need to know what's open now, not what was open yesterday. So their reports, the BIRT reports that are part of Maximo, read the live copy.

Power BI is different. Those are trends and overviews. So Power BI gets the nightly database. And that one is loaded from the copy too, not from production.

So they used both. And production can get back to its real job. Helping the technicians to save their work.

## Part 5 (308 words, about 2.1 min)

### The report that wrote

**MEI:** Now, before they moved anything, they tested. Outside production.

Maximo can run its reports against a separate data source. But a report that opens from a Maximo screen depends on things that Maximo passes to it. So for each one, they checked four things.

Does the report still get the right filter? If a planner selected twelve jobs, does it show those twelve?

Does each person still see only the sites that they're allowed to see?

Is the data recent enough for the people who read it?

And the strange one. Does the report write anything?

**CHALLENGER:** A report that writes? A report reads. That's the whole idea.

**MEI:** You'd think so. But two of these reports also updated some custom tables. Quietly, every time that somebody opened them.

Production had always allowed it. The copy is read only, so it said no. The team had to redesign both of them.

Now imagine that you find that out on the morning of the switch. So look for them early.

### A small model for Power BI

**MEI:** For Power BI, the nightly load builds a star schema. In the middle, there are the facts. The work orders, and the time that each one spent in each status. Around them, there are the things that describe them. The asset, the location, the site, the craft and the date.

The two hourly reports were rebuilt on that, with one refresh a day.

**CHALLENGER:** From every hour to once a day? Somebody's going to be angry.

**MEI:** That's why they asked first. The people who used those views confirmed that yesterday's data was enough. If they'd said no, the answer would have been different. Don't decide it for them.

And each site manager sees only their own site. That's row-level security. But it works only for people who have the Viewer role, or who use the app. So check the roles as well.

## Part 6 (249 words, about 1.7 min)

### Two weeks, side by side

**MEI:** Then came the part that everybody wanted to skip. They didn't switch.

For two weeks, the old reports and the new ones ran side by side. And every morning, an automatic check compared production with the reporting layer. How many work orders, for each site and each status? And how many hours of labour, in total, for the day before?

And it found three differences.

Three problems? No. One. The nightly load had handled the time zones wrongly.

They corrected the load, and only then did they switch.

Think about how that would have felt the other way round. The switch first, and then a planner who says, "My hours are wrong." After that, every number is under suspicion, including the correct ones.

### What changed

**MEI:** So what did they gain?

The slow reports don't run against production any more, and Power BI doesn't either. The database team stopped hunting for long queries. Now they watch one thing, the delay between production and the copy. It's a much calmer hobby. And Power BI loads faster, because it reads a model that was made for reports.

And of the forty reports, twenty were retired. The ones that nobody had opened, and the rare ones that nobody claimed. Half the catalogue, gone. And that helps later as well. In a move to Maximo Application Suite 9.2, that's twenty reports that nobody has to test.

So treat your list of reports like a garden. Cut it back regularly. If you never do, it only grows.

## Part 7 (169 words, about 1.1 min)

### This week

**MEI:** Here's one small thing to do this week.

Look at the report usage log, and read the last six months. Don't change anything. Just make the four groups. Rare. Often and fast. Often and slow. And never.

Then look at the third group. That's your real project. And it's probably much shorter than the list on the wall.

### Close

**MEI:** The article is on the SCAITECHS website, with the two choices side by side and the checklist for each report.

And our technician? It's Monday again. At six sites, the planners are opening their report. He's standing in the plant room, with the phone and the torch. He presses the button.

It's saved. The circle didn't even have time to turn. He looks at the phone, a little suspicious. And then he goes to get a coffee.

**NARRATION:** Thanks for watching. This story and all its figures were invented. Test every report outside production, and check the documentation for your own versions of Maximo and of the database before you move anything.
