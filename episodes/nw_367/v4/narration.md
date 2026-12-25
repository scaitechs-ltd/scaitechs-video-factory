# What Is an Open Job? Build a Glossary That Settles It: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel". Read at about 150 words a minute.

Spoken words: 1447. Estimated runtime at 150 wpm: 9:39 plus a 20 s end card.

## Part 1 (94 words, about 0.6 min)

### Hook

**NARRATION:** One list, forty jobs, one simple question. How many are open?

The help desk says twenty-nine. Operations says twenty-two. The team leader says fifteen. The client says fourteen.

Four people counted, and nobody made a mistake.

**ADA:** I'm Ada, an AI-generated presenter.

Those jobs are invented, but you may know the meeting.

In this film, you'll learn how to write a short glossary for maintenance words. You'll turn a definition into a rule that a report can use. And you'll see how one new status can make your results look better, when nothing was finished.

## Part 2 (282 words, about 1.9 min)

### Four good reasons

**ADA:** A business glossary is a list of the words that an organisation uses, with one agreed meaning for each. It sounds like paperwork, until two reports disagree in front of a client.

Let's see why our four people disagree. The help desk counts everything that isn't closed or cancelled. Seven jobs are finished but not closed, and somebody still has to close them. So, twenty-nine.

Operations counts only the work that isn't finished. Take away those seven, and you have twenty-two.

The team leader can't send anyone to a job that waits for a part or for the client. That's seven more. So fifteen jobs can be done today.

And the client counts only unfinished reactive jobs. That's fourteen.

Each person is right. The trouble starts when all four numbers appear under the same word.

### Ten words, not three hundred

**ADA:** A glossary that begins with every word in the business rarely ends. So begin with the words that cause arguments.

You can find them in an afternoon. Look at the headings in your monthly reports. Look for emails that begin, "Your figure is different from mine." Look for terms that the contract uses but doesn't define.

In a maintenance team, the same words come back. Does "completed" mean that the work ended, or that somebody closed the record? Is a "response" a phone call, a visit, or a visit that finds the fault? Is a "site" one building, or a group of them?

And "overdue"? Is it after the target date, or after the agreed extension? Ask three people, and enjoy the silence.

You'll know your own list better than I do. Ten good entries that people use are worth more than three hundred that nobody opens.

## Part 3 (288 words, about 1.9 min)

### An entry that somebody can test

**ADA:** Here's a definition that sounds fine. "An open job is a job that's still in progress." But it only moves the question. Now we can argue about "in progress".

A useful entry passes a test. Two people sort the same forty jobs, and they reach the same total.

It has a name, and a meaning in one everyday sentence. It says which borderline cases count, and which don't. It names the field and the values that decide. And it has an owner, one person who may change it, with a date.

People often skip the borderline cases. But those are the lines that end the argument, because everyone already agrees on the easy ones.

Take "unfinished job". It's a job on which the physical work has still to be completed. It includes jobs that wait for a part or for the client. It excludes jobs where the work is done, but the record isn't closed. And it excludes cancelled jobs.

Never use the term to explain itself. "An overdue job is a job that's overdue" helps nobody.

Give one example that surprises people, too. It shows where the line is.

### Which definition wins?

**CHALLENGER:** So who's right in the end? Is it twenty-nine, or twenty-two?

**ADA:** Often, both. The help desk really must see twenty-nine, and operations really must see twenty-two. The word is the problem, not the number.

So give two meanings two names. "Unclosed job" is twenty-nine. "Unfinished job" is twenty-two. "Ready job" is fifteen. And "unfinished reactive job" is fourteen.

Then retire the old word, but keep it in the glossary with a short note: "Do not use. Choose unclosed, unfinished or ready." People will search for "open job" for years, so it must lead them to the new names.

## Part 4 (188 words, about 1.3 min)

### The contract comes first

**ADA:** Before you agree anything, look at the contract. If a contract or a service schedule defines a term, use that meaning in every report under that contract. A glossary explains words. It doesn't change an agreement.

### From a sentence to a rule

**ADA:** Now, a definition in a document still depends on every report author to read it. So put the rule in a small table, and let every report use it.

Each row has a term, a status, and a one or a zero. One means that this status counts for this term. Zero means that it doesn't.

In our example, one short query with that table returns twenty-nine unclosed jobs and twenty-two unfinished jobs. Both numbers come from one place, with their names attached.

Keep the zeros as well. A zero proves that somebody looked at the status and decided against it. A missing row means that nobody has decided yet.

And allow only one row for each term and status. If a pair is repeated, the report counts the job twice.

The table reads only the status. So a term like "unfinished reactive job" also needs a filter on the job type.

## Part 5 (232 words, about 1.5 min)

### Good news that isn't

**NARRATION:** Then, one day, the unfinished total falls from twenty-two to nineteen. The unclosed total falls from twenty-nine to twenty-six. Everybody smiles.

**ADA:** But no job was finished.

Somebody had added a new status to the system: "On hold". Three jobs moved to it. It was a sensible status, and nobody did anything wrong. But the rule table didn't know it, so those three jobs simply dropped out of the report.

That's how a definition breaks. Quietly, and with a nice green arrow.

The article has a second query that catches this. It looks for every status in the job list that has no row in the rule table. In our test, it found "On hold" at once, with three jobs, for both terms.

Run it before each reporting cycle. If it returns nothing, every status in the list has been classified for every term in the table. But a glossary term with no rows in that table isn't checked at all.

A job with an empty status also appears. Treat that as a data error.

When a new status arrives, the owner of the term decides whether it counts. Then the rule and the glossary entry change together.

We tested both queries in two small databases, not on a live maintenance system. Your table and column names will differ. And a number in a report also depends on its date and its filters.

## Part 6 (223 words, about 1.5 min)

### One hour, one word

**CHALLENGER:** Couldn't we send everybody an empty template, and collect the answers next month?

**ADA:** You'd collect ten different templates. Bring a draft that's good enough to be corrected.

Choose one word. Take twenty real records, including the difficult ones, and remove names and personal details first.

Ask each person to sort them alone. Counts, or doesn't count? Then talk only about the records where people disagree. Those give you the lines for the borderline cases.

Sorting alone matters. When people discuss first, the most senior person decides, and the others discover the difference later.

If you can't agree, write that down too: who disagrees, and who will decide, by when.

### Where people will see it

**ADA:** A glossary in a folder is soon forgotten. So keep one master list, and show its text where the words are used. In Power BI, a measure has a description. Copy the meaning there, with its version. Don't type it again for each report, because one definition soon becomes several.

Put one page of terms at the front of your contract review pack. Show new colleagues the ten words in their first week. And when somebody asks for a change to the system, ask which terms it touches.

And when a definition changes, publish the old and the new number side by side for one month. Otherwise, readers will think that the service changed.

## Part 7 (140 words, about 0.9 min)

### Your first word

**ADA:** Tomorrow, choose the word that causes the most trouble. If you don't know which one, search your emails for "different from mine".

Ask two colleagues to count it, separately, from the same list. If you get two numbers, don't look for the mistake. Look for the second meaning, and give it a name.

Then write one entry: the name, the meaning, what counts, what doesn't, the source and the owner. One finished entry is better than a plan for fifty.

### Close

**ADA:** A glossary doesn't have to be long. It has to stop one argument, and then the next one.

The rule table, both queries and a complete example entry are in the article on the SCAITECHS website.

**NARRATION:** Thanks for being here. The jobs, the people and the totals were invented. Test the queries on your own release, with your own statuses.
