# Check the Process Map Against What Really Happened: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1446. Estimated runtime at 150 wpm: 9:38 plus a 20 s end card.

## Part 1 (89 words, about 0.6 min)

### Hook

**NARRATION:** The map on the wall says that every repair job takes the same five neat steps. New, assigned, started, done, closed.

Then somebody looks at two hundred real jobs. They took eight different routes. And only ninety-six followed the neat one.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not legal advice, and the sources are in the article. The data is invented.

You'll learn how to compare a process map with the status history in your system, and how to ask about the differences without blaming anybody.

## Part 2 (217 words, about 1.4 min)

### Two honest answers

**ADA:** Ask a manager how a repair job runs, and you hear the rule. Ask an engineer, and you hear yesterday. Both are honest.

But the system knows a third version. It stores each change of status, with a time.

Many teams draw their map from interviews only. That's a good start. Add one check before you design anything new, and compare the map with the history. The idea is a small part of what people call process mining. You need no special tool to begin.

### Three columns

**ADA:** You need a job number, a status, and the time of the change. Look for a history table, because the job table usually shows only today's status. Ask your administrator or your supplier where the changes are kept. And use a read-only account, or an export.

Before you count, check three points.

Does every change create a row? Some systems record only some statuses, or only since a certain date.

Was it a person, or an automatic task? A nightly task can close old jobs. Ask for a simple mark, automatic or not, and no names. Otherwise, you may study a computer's habits, and think that they belong to people.

And what sets the order? Two changes can carry the same time. Without a sequence number, you'll see routes that never existed.

## Part 3 (265 words, about 1.8 min)

### The real routes

**ADA:** The first query writes the statuses of each job in one line, in order. Then it counts the lines that are equal. So you don't get two hundred stories. You get a short list of routes, with the most common one at the top.

In our two hundred jobs, ninety-six follow the plain route. Forty-one go from assigned straight to done. Another twenty-two wait for a part, and come back to started before they're done.

Fourteen were assigned twice. Eleven went from new directly to done. Eight were done, and then started again. Five went from waiting to done. And three aren't finished yet.

**CHALLENGER:** So more than half of the jobs broke the rules?

**ADA:** No, and that's an easy mistake to make. The twenty-two jobs that waited for a part are on the map too. The map allows that. And an open job always looks as if it skipped the last steps. So separate open and closed jobs first.

### One number, with care

**ADA:** That leaves a hundred and ninety-seven closed jobs. The second query compares every real step with the steps that the map allows. Seventy-nine jobs left the map at least once.

So a hundred and eighteen stayed on it. That's sixty per cent.

Use this number as a start, not as a grade. It doesn't say that forty per cent of the work was wrong. It says that the map and the records disagree in seventy-nine jobs. And you don't know yet which of them is right.

One step explains more than half of the difference. Forty-one of those seventy-nine jobs went from assigned straight to done.

## Part 4 (252 words, about 1.7 min)

### Three reasons to disagree

**ADA:** When the map and the records disagree, there are three possible reasons.

The map is wrong. Good work takes another way, for good reasons. So correct the map.

The record is wrong. The work was right, but nobody pressed the button. So make recording easier.

Or the practice is wrong. A step that matters was skipped. So find out why, and correct it.

A query can't tell you which one it is. People can. For each unusual route, take five jobs at random. Read them together with somebody who does this work. Don't look up who handled them. The question is how the work runs, not who did it.

Forty minutes on the first two routes will teach you more than another week of queries.

### What people said

**ADA:** Here's what our invented team heard.

About the forty-one jobs without a start: "I press one button at the end." So the start time was missing, and the report on repair times had never been right. The team decided to ask for a start time only where somebody uses it.

About the jobs assigned twice: "The job needed another skill." The help desk now asks one more question.

About the jobs that were done and then started again: "The fault came back the same day." Keep that step, and look at the causes.

And about the five that went from waiting to done: "The part came, and we forgot the step." The answer was to remove the need for the extra step, not to send a reminder.

## Part 5 (280 words, about 1.9 min)

### Eleven good jobs

**ADA:** One answer changed the design of the new system.

The first design blocked every job that wasn't assigned to an engineer. It sounds sensible. No engineer, no work.

But eleven jobs had gone from new straight to done. When the team asked, the answer was simple. "We solved it on the phone." That was good work. It just wasn't on the map that everybody had agreed, and it wasn't in the design either.

Nobody had mentioned that in the workshop. The operators didn't think of those calls as jobs. The new rule would have stopped eleven good pieces of work.

So the design got a second route, solved by the help desk, with its own cause code. That's the first of our three reasons. The work was good, and the map was wrong.

### Ask without blame

**CHALLENGER:** The history also shows who made each change. Couldn't a manager use that?

**ADA:** Not with this method. The history shows when a button was pressed. It doesn't show how well somebody worked. It isn't evidence for a warning, a ranking or a pay decision.

Leave the names out of your export, and show results for routes, not for people. A job number can still lead back to a person. So keep the list inside the small group that needs it, and delete it when the work is done.

Looking at individual workers is monitoring, and that has its own rules. In the UK, government guidance says that an employer must be able to justify monitoring, and must tell staff that it happens, and why. The exception for monitoring without their knowledge is narrow.

Speak to the person responsible for data protection before anybody goes in that direction.

## Part 6 (188 words, about 1.3 min)

### What the history can't show

**ADA:** Even a perfect query has blind spots.

Work outside the system leaves no status. A call, a note on paper, a favour for a neighbour.

The time is the time of the change, not of the work. An engineer may type five jobs in the evening.

Rare cases are missing. Two hundred jobs don't include the flood that comes once in three years. Ask for such cases in the workshop.

And a route tells you what happened. It never tells you why.

Before you show a result, give every difference one of the three labels: map, record or practice. If one has no label, you haven't asked enough people yet.

So the method needs both sides. The talks explain the numbers, and the numbers find what nobody mentioned.

We tested the queries on two databases, SQLite and DuckDB, and not on any maintenance product. The article also names the functions to use in SQL SERVER, Oracle and DB2. Those forms weren't run, so test them on a copy. And very long histories can pass the length limit of a text field, so check that limit in your database.

## Part 7 (155 words, about 1.0 min)

### Tomorrow morning

**ADA:** Tomorrow morning, find out where your system keeps its status changes. Ask for one month of closed jobs, with a job number, a status, a time and a sequence. No names.

If you can't wait for the data, the article has a small script that builds the two hundred practice jobs.

Then run the first query, and take the list of routes to your next workshop. Begin with one friendly question. "Did you know that we work in so many ways?"

### Close

**ADA:** Remember how you ask, too. "Why did you skip the start?" sounds like a hearing. "Which of these steps helps you, and which one is only for us?" brings the truth.

The article on the SCAITECHS website has the three queries, the practice data and a checklist.

**NARRATION:** Thanks for watching. The jobs, the team and the answers were invented. Test the queries on a copy of your own data before you show a result.
