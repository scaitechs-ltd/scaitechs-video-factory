# Two Jobs at the Same Time: Find Overlaps and Gaps in SQL: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; SQL SERVER = "sequel server"; DB2 = "D B two"; HR = "H R"; ORACLE is read as a word. Read at about 150 words a minute.

Spoken words: 1451. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (104 words, about 0.7 min)

### Hook

**NARRATION:** A technician makes six visits in one day. Add up the visits, and you get four hundred and thirty-five minutes. But the records cover only three hundred and ninety.

Forty-five minutes happened twice. At least, that's what the report says.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not legal advice, and the sources are in the article. Every technician and every visit here is invented.

You'll learn a short test that finds every overlap, a safe way to add up working time, and how to list the gaps in a day. And we'll talk about what you shouldn't do with that list.

## Part 2 (232 words, about 1.5 min)

### Before you touch real records

**MEI:** Let's start with people, because these are their hours.

The job times of a person are personal data. Calling somebody "Technician A" doesn't change that, if anyone can find the name.

So before you use real records, agree the purpose with the people responsible for staff and for data protection. Ask whether an impact assessment is needed. And tell the people concerned.

Then there's a clear limit. Don't use these queries alone to decide on pay, discipline, breaks or legal working time. That needs the HR or payroll team, and the agreed time records.

### One short test

**MEI:** Good. Now, when do two jobs overlap?

People often write four conditions, one for each way that two jobs can meet. You need only one rule. Each job starts before the other one ends. That's it.

Try it. Job A runs from eight to ten. Job B starts at a quarter to ten and ends at eleven. Each starts before the other ends, so they overlap, by fifteen minutes.

Now B runs from half past eight to nine, inside A. The rule finds it, thirty minutes.

And if B starts at exactly ten? Then it isn't before the end of A. They only touch, and that's not an overlap.

There's a simple idea behind this. The start belongs to the job, and the end doesn't. Use it everywhere, and one job can follow another without a false alarm.

## Part 3 (238 words, about 1.6 min)

### Pairs that clash

**MEI:** To find the clashes, compare the visits with each other, for the same technician. Keep each pair once, and don't let a job meet itself.

Our technician A has two pairs. Visits one and two share the time from half past eight to nine. Visits one and three share the last fifteen minutes before ten. Thirty plus fifteen. There are our forty-five minutes.

**CHALLENGER:** So the technician recorded the times wrongly?

**MEI:** We don't know that. An overlap is a question, not an accusation. Perhaps they checked one machine while another was filling. Perhaps the first job was closed late. Perhaps two people share one login. So ask before you correct.

If your table is big, add a date range on both sides, and an index on technician and start time. Otherwise, every job of a person is compared with every other job of that person, over all the years. It's a long way to go for fifteen minutes.

### Clean the rows first

**MEI:** One more thing has to happen before any of this. Some rows have no end, or an end that's before the start. They break every one of these queries.

Move them into a separate list, and send that list to somebody who can correct it. Until then, your totals are too low. So show the number of missing rows next to them.

And please don't guess an end time. A guess looks exactly like a fact, once it's in a table.

## Part 4 (275 words, about 1.8 min)

### Build blocks, then add

**MEI:** Now let's count each minute once. Join the visits into blocks first, and then add up the blocks.

Sort the visits by start time. Go through them one by one. A new block begins only when a visit starts after the latest end of all the visits before it.

For technician A, four visits become one block, from eight to twelve. Then there's a block from one to two, and another from half past two to four.

In minutes, that's two hundred and forty, plus sixty, plus ninety. Three hundred and ninety.

### The row before isn't enough

**MEI:** The words that matter are "all the visits before it". Many examples look only at the row before, with a function called LAG. And that goes wrong in a very quiet way.

Look at our morning. The first visit runs from eight to ten. The second lies inside it, and ends at nine. The third starts at a quarter to ten.

The row before the third visit ended at nine. So the query sees a gap, and starts a new block. But the first visit was still open until ten. Fifteen minutes are counted twice, and the total becomes four hundred and five.

It's closer to the truth than four hundred and thirty-five. That makes it harder to notice.

In our invented case, a report showed more hours than the shift was long, but only for a few people. They had one long job open while they closed short ones. The overtime didn't exist.

The repair is to remember the latest end of all earlier jobs. And keep one long job, with a short job inside it, in your test data for good.

## Part 5 (238 words, about 1.6 min)

### Turn the day round

**MEI:** When you have the blocks, the gaps are easy. A gap is the time between the end of one block and the start of the next.

But what about the time before the first job, or after the last one? For that, the query needs the shift. And there's a neat trick. Add the start and the end of the shift as two blocks with no length. Then the edges solve themselves.

Our shift runs from eight to five. That's five hundred and forty minutes. Work takes three hundred and ninety. The gaps are an hour at twelve, half an hour at two, and an hour from four.

Sixty, plus thirty, plus sixty, makes a hundred and fifty. Add the work, and we're back at five hundred and forty. If that sum doesn't close, look for the mistake before you show anybody the result.

What if work begins before the shift? The query cuts each block at the edges of the shift, or you'd get a false gap. But that outside time still happened. List it separately, and never drop it. It may be working time that somebody has to pay or count.

The query is written for one shift for each person. For many days, add the shift date, or the night between two shifts will appear as a gap. And the times are local. A shift in the night of a clock change needs extra care.

## Part 6 (228 words, about 1.5 min)

### A gap is not idle time

**MEI:** So now there's a list of gaps, with a person's code next to each. Here's the part that matters most.

A gap is not idle time. It can be travel, a break, a safety briefing, or a job that nobody recorded. Use the list to find missing records, and to plan better. Don't use it to rank or to judge people.

### How many at once?

**MEI:** Sometimes the question isn't about one person. How many jobs were open at the same moment?

Make two events from every visit. Plus one at the start, minus one at the end. Then keep a running total through the day. In our data the highest value is three, between half past eight and nine.

At the end of the day, the total must be zero. If it isn't, a row has no end, or its end isn't in the data.

**CHALLENGER:** Then three people were working at half past eight?

**MEI:** No, three jobs were open. There are only two technicians. To count people, use the blocks instead of the visits, because a person can be in only one block at a time.

The same idea works for a rota. You can find the hours when fewer people are on call than your plan asks for. But the query only counts. How many people a task needs to be safe is a decision for the person responsible for safety.

## Part 7 (136 words, about 0.9 min)

### Tomorrow morning

**MEI:** Tomorrow morning, begin with something that needs no names at all. Count the job rows without a valid end, and put them into their own list.

Then speak to the people responsible for staff and data. When the purpose is agreed, and the team knows, list one week of overlaps and ask about ten of them. The answers will teach you more than the query.

The article on the SCAITECHS website has every query, tested on PostgreSQL and DuckDB. They weren't run on SQL SERVER, ORACLE or DB2, nor on the database of any maintenance product. For real work, read from a reporting copy.

### Close

**MEI:** Count every minute once, and ask before you decide what it means.

**NARRATION:** Thanks for watching. The technicians, visits and minutes were invented. Test the queries on your own database and release first.
