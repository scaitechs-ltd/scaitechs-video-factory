# Automate Reconciliation So Sign-Off Takes Hours, Not Weeks: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1571. Estimated runtime at 150 wpm: 10:28 plus a 20 s end card.

## Part 1 (137 words, about 0.9 min)

### Hook

**NARRATION:** There's a pen on the table. A nice one. Somebody bought it for the signature.

The owner of the data picks it up. The migration lead slides the report across. And then a voice at the end of the table says, "Sorry. Is that the version from this morning?"

The owner puts the pen down again. That was three weeks ago. The pen's still there.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The meeting, the people and the figures in my examples are invented.

Reconciliation means proving that the data in the new system matches the old one. And today isn't about which checks you need. It's about how to make them run by themselves, after every load, so that somebody can finally use that pen.

## Part 2 (134 words, about 0.9 min)

### Where do three weeks go?

**MEI:** If you compare two systems by hand, the comparing is quick. Really. You soon know that something doesn't match.

The time goes into everything around it. Somebody extracts the numbers. Somebody pastes them. Somebody writes, "Why is this different?" And then you wait. The answer comes, something is corrected, and you start again, with a new workbook.

So after five rounds, you have five workbooks. And the last meeting begins with the question that we've just heard.

**CHALLENGER:** So the spreadsheet was a mistake.

**MEI:** No. For the first rehearsal, it's a sensible tool, because you're still finding out what to check. But once you know what to check, it's a job for a machine. The machine doesn't forget to start. It doesn't paste into the wrong column. And it doesn't go on holiday in August.

## Part 3 (340 words, about 2.3 min)

### Three places to stand

**MEI:** Let's build it. First, where do you measure?

Most people measure at two points. The old system, and the new one. And when the numbers differ, you know that something went wrong. Somewhere.

So stand in three places. At the source, when you extract. In the middle, after you've reshaped the data, which we call staging. And in the target, after the load.

Now the gap tells you where to look. If the source and the middle are different, look at the extract, or at the transformation. If the middle and the target are different, look at the load. You've just saved yourself a long investigation.

### Four things to measure

**MEI:** And in each place, you measure four things.

First, the totals that a business person knows. The value of the stock, the value of the orders, the hours.

Then the records. How many did we extract, how many did we leave out on purpose, how many were rejected, and how many were loaded?

Then the keys. The complete list, so that you can say which record is missing, and not only how many.

And then a fingerprint. That's a short code, calculated from the fields of one record. If the two fingerprints are different, then something in that record has changed. You don't have to compare every column to know it.

**CHALLENGER:** We have millions of records. That will run all night.

**MEI:** It can be heavy, yes. So divide it, by site for example, and run the pieces at the same time. Or take a sample between the full runs, and keep it the same sample each time. But then say so, clearly, in the report. An honest sample is fine. A secret one isn't.

### Take the photograph at once

**MEI:** And one warning, before you build anything. The old system is still alive. People are working in it while you're reading these numbers. So measure the source at the moment of the extract, and keep the result.

If you ask it again tomorrow, you'll get tomorrow's answer. And then you'll spend a day looking for a mistake that nobody made.

## Part 4 (196 words, about 1.3 min)

### Nobody has to remember

**MEI:** Now, make it a job. The load ends, and the checks start. Nobody presses anything.

A check is a definition, and not a new script. Which object? What do we measure? How do we ask for it in each of the three places? How much difference is allowed? And how serious is it if it's more than that?

Then agree the limits with the owners, before the first rehearsal. After that, the job says pass, warning or blocker. And there's no debate, because you had the debate in the spring, when everybody was still friendly.

Every run gets a number. And the results are kept, never overwritten. So the trend across your rehearsals comes for free.

When something fails, the job opens an issue in your list, with the evidence attached. And when a later run passes, it closes that issue. Imagine that. An issue that closes itself.

**CHALLENGER:** And if we have to run the checks twice?

**MEI:** You will. Loads get restarted, and somebody will correct a query. So a second run for the same load must give the same results, under the same number. The evidence can't depend on how many times somebody pressed start.

## Part 5 (227 words, about 1.5 min)

### The machine that explains itself

**MEI:** Now we come to the slow part. Explaining the differences.

A bad report says, "Three hundred and twelve records are different." Thank you. That's not information. That's a weekend.

A better job looks at each difference, and asks itself, "Can I explain this?"

Take a record that's missing in the new system. The job looks at the list of the ones that you left out on purpose, and at the list of the rejected ones. If it's there, with a reason, it's explained. If it's not there, it's a defect.

Or a value that's different. "Closed" in the old system, "Complete" in the new one. The job knows your mapping, so it applies the same rule to the old value first, and then it compares. And the difference disappears, because it was never a problem. You did that on purpose.

And then there's the third kind. A record in the new system that nobody expected. The job doesn't explain that one, ever. It shows you each of them. Perhaps something was loaded twice. Perhaps two keys collided. Perhaps somebody left a test record in there, called "Mickey Mouse".

So let's do the sum. Three hundred and twelve differences. Two hundred and forty were left out on purpose. Sixty-eight were changed by the mapping. How many are left? Four.

That isn't a weekend. That's a cup of tea.

## Part 6 (319 words, about 2.1 min)

### The report writes itself

**MEI:** Then the job builds the report for the owner. It has the same shape every time.

At the top, a summary, and each check has its limit next to it. Then the numbers from the three places. Then the exceptions, sorted by owner, each with a link to its issue. A few examples of changed values, with the rule that explains them. The number of the run. And links to the decisions, wherever somebody has accepted something.

It's stored read-only, with a checksum. That's a code that changes if the file changes. So you can prove that the report that was signed is the report that the machine made.

And that brings us to a hard rule. The owner never receives an edited copy. Not even if somebody only wanted to make it prettier.

**CHALLENGER:** Do we need all that before the final weekend? It's only a rehearsal.

**MEI:** Especially in a rehearsal. If owners see it every time, they learn to read it. By the third one, they'll see something strange before you do. And on the last weekend, there's nothing new on the table.

### One signature, one run

**MEI:** So now, the signature. It belongs to one object, and to one run. Not to "the data", in general.

If there's a blocker, nobody's asked to sign. The run has failed, and you wait for the next one. A blocker can't be signed away. Not by a nice person, and not at midnight. A warning can be accepted, but only with a decision that's written down, and linked.

If there's no blocker, the owner reads it, and then signs, or sends it back with a reason. The migration lead signs for the technical part. The owner signs for the business. And if a later run is signed, the old signature steps back. It's superseded, but you can still see it.

And that's how weeks become hours. The owner isn't reading faster. She's seen it before.

## Part 7 (218 words, about 1.5 min)

### One number for everything

**MEI:** If you remember one technical thing from today, take this. Use the same run number everywhere. In the dashboard, in the list of issues, and in the signed report. Then, wherever somebody starts, they arrive at the same evidence.

And when somebody asks, "Are we ready?", you don't need a meeting. You need a page.

### Start with one check

**MEI:** This week, choose one check that somebody does by hand after every load. Just one. The number of assets, for example.

Write down where the number comes from, how much difference is allowed, and who decided that. Then make it start by itself when the load ends.

Next week, you'll look at the result, and nobody will have done anything. It's a lovely feeling.

### Close

**MEI:** The article is on the SCAITECHS website, with the three points, the four measures and the checklist.

And the pen? At the next rehearsal, the owner opened the report. The four differences had been corrected. She asked two questions. Then she picked up the pen, and it didn't work. It had dried out, after three weeks on the table.

Somebody lent her a pencil. But for the evidence, please use something better.

**NARRATION:** Thanks for watching. The meeting and the numbers were invented. Agree your own limits, and your own rules for signing, with the people who own the data.
