# One Job, Three Teams: Count It Once in Power BI: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; Power BI = "Power B I"; DAX = "dax"; CROSSFILTER = "cross filter"; SQL = "sequel"; SQLite = "S Q Lite". Read at about 150 words a minute.

Spoken words: 1455. Estimated runtime at 150 wpm: 9:42 plus a 20 s end card.

## Part 1 (93 words, about 0.6 min)

### Hook

**NARRATION:** Six jobs cost nine hundred and fifty pounds. The report shows a cost for each team. Somebody adds up the column, and gets nineteen hundred.

Exactly double. And not one number in that column is false.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not legal advice, and the sources are in the article.

You'll learn how to model work that several teams share. You'll see why there are two honest answers for each team, how to split a cost so that the rows add up, and where security can surprise you.

## Part 2 (236 words, about 1.6 min)

### Three teams, one job

**ADA:** A job can need several teams, and a team has many jobs. That's called a many-to-many relationship. You meet the same shape when one job covers several assets, or one contractor holds several trades.

The first attempt is often a join. Jobs are joined to the labour lines. Then the job row is repeated for each team, and so is its cost. The dashboard looks fine, until somebody adds up the column.

Our example is invented. In job one, three teams worked together, and it cost three hundred pounds. So the electrical team shows three hundred. Plumbing shows three hundred. Joinery shows three hundred. One bill, sent three times.

It's an honest mistake, and nearly everybody makes it once.

Over all six jobs, electrical shows six hundred and twenty pounds. Plumbing shows six hundred and fifty. Joinery shows five hundred and thirty. And one job, with no team recorded, cost a hundred. Together, that's nineteen hundred.

The electrical team really did attend jobs worth six hundred and twenty pounds. That's true. The mistake is to add it to the others.

### Build a bridge

**ADA:** So keep one row for each job, and one row for each team. Between them, put a bridge table, with one row for each pair. This job, that team.

The cost lives once, in the job table. It's never copied to the labour lines. Hide the bridge from report authors, because it's only there to connect.

## Part 3 (273 words, about 1.8 min)

### The filter that stops halfway

**ADA:** Now there's one problem. When a reader chooses a team, the filter reaches the bridge, and stops there. It doesn't travel on to the jobs. Filters normally flow only from the "one" side to the "many" side.

Without help, every team shows the full nine hundred and fifty pounds.

You can open the relationship in both directions. Microsoft does that in its own example, about bank customers with joint accounts. In a simple model, it's a fair choice.

**CHALLENGER:** Then why not do that, and finish early?

**ADA:** Because it changes every visual in the model. Microsoft also warns that two-way relationships can slow the model down, and can create more than one path between tables.

There's a calmer way. Open the second direction only inside the measure that needs it. DAX has a function for that, called CROSSFILTER. The rest of the model stays as it was. The price is small: each measure that needs it must say so.

There's a third way, a direct many-to-many relationship, with no bridge at all. Between two tables of facts, leave it alone. It hides the rows that don't match, and it limits what you can filter by.

### Say what the number means

**ADA:** With that, each team shows three jobs. And the total shows six.

Three, three and three, and a total of six? It looks like a mistake. It's correct. Two teams can attend the same job, and the total counts each job once.

But the reader can't guess that. They'll take a calculator, and then they'll take the phone. So the name has to say it. Not "Jobs". Call it "Jobs attended". One extra word saves you a long conversation.

## Part 4 (229 words, about 1.5 min)

### When the rows must add up

**ADA:** Sometimes the rows must add up. "What did the work of each trade cost?" is a question like that. Finance won't accept a total that's smaller than its parts.

So give each pair in the bridge a share. The shares of one job add up to one. Then the measure multiplies each share by the cost of the job.

Where does the share come from? From the minutes. You calculate it once, when you load the data, and not again in every report.

Back to job one. Electrical worked a hundred and twenty minutes, plumbing sixty, and joinery sixty. That's two hundred and forty. So electrical takes half, and the others take a quarter each. A hundred and fifty pounds, seventy-five, and seventy-five. Three hundred, once.

If a job has no minutes at all, it's split equally. But if only some minutes are missing, that team's share is too low, or even zero. So make a list of those lines, and complete them.

### The job nobody owns

**ADA:** And the job without a team? Don't let it disappear. Give it a row of its own: "No team recorded". Then its hundred pounds stay visible, and somebody can ask why.

Now add up the shared cost. Electrical, three hundred and twenty. Plumbing, two hundred and seventy-five. Joinery, two hundred and fifty-five. No team, a hundred. That's nine hundred and fifty. The real cost, at last.

## Part 5 (345 words, about 2.3 min)

### Two honest answers

**ADA:** So each team has two numbers. Electrical attended jobs worth six hundred and twenty pounds. Its share of the cost is three hundred and twenty. Both are true. They answer different questions, so give them different names.

Which jobs did this team go to, and how large were they? Use the first number. What did this team's part of the work cost? Use the second. Only the second may be added up.

### Teams, not people

**ADA:** Now please stop for a moment.

The same model would work with one row for each person. Technically, it's easy. But then it holds personal data about your staff.

A share of minutes divides a cost. It doesn't show who works well. So don't rank people with it. And a team of one is a person, too.

**CHALLENGER:** What if the team says that it's fine?

**ADA:** A quick yes from the team doesn't replace the proper check. Speak first to whoever is responsible for data protection in your organisation. Agree on the purpose, on who may see the figures, and on how staff will be told.

In the United Kingdom, the Information Commission publishes guidance on monitoring workers. Until the end of September 2026, it was called the Information Commissioner's Office. Other countries have their own rules.

### Where security stops

**ADA:** Security needs its own test. Suppose each team leader may see only their own team. That rule filters the bridge. But it doesn't filter the jobs.

By default, row-level security uses filters in one direction, even on a two-way relationship. There's an option to change that, at a possible cost in speed. So test the role on a page that shows jobs, not only on a page that shows teams.

And remember who the role doesn't limit. It applies to people with the Viewer role in a workspace. Admins, Members and Contributors see everything.

Some users also report that the CROSSFILTER function gives an error under a security role. Microsoft's page doesn't mention it, and we haven't confirmed it. So open each measure as that role before you publish. If it fails, the article has another version.

## Part 6 (153 words, about 1.0 min)

### Two quiet mistakes

**ADA:** Two more traps, and both are quiet.

The first is a pair that's in the bridge twice. A team often has several labour lines on one job. They must become one row before you calculate the share. So load the bridge with a unique key on job and team. Otherwise, the shares are wrong, and the cost is counted again.

The second is a filter on a labour detail, such as travel. The share is fixed for the whole job. If a page shows only the travel lines, the shares no longer add up to one. So keep details like that in a separate labour table.

And after each load, run one check. For every job, the shares must add up to one. The list of exceptions must be empty. If it isn't, look at it before your readers do. An addition is cheap, and a wrong total in a board paper isn't.

## Part 7 (126 words, about 0.8 min)

### Tomorrow morning

**ADA:** Tomorrow morning, open a report that shows cost by team, or by trade. Add up the rows yourself, and compare them with the total.

If they differ, that may be perfectly fine. Then look at the name of the measure. Does it tell the reader why? If not, that's your first repair, and it takes a minute.

### Close

**ADA:** One job, three teams, one cost. The model has to know all three of those facts.

The queries, the measures and the checklist are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The jobs and the figures were invented. We ran the queries in SQLite, but not the measures in Power BI. So check them against six small jobs of your own first, on your own release.
