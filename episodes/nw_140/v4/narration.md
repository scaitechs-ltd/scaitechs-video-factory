# Data Quality Rules as Code: Checks That Run on Every Load: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1610. Estimated runtime at 150 wpm: 10:44 plus a 20 s end card.

## Part 1 (130 words, about 0.9 min)

### Hook

**NARRATION:** Ruth is on a beach. Her phone is in her bag, under a towel, and it's ringing.

"Sorry to bother you. It's about your spreadsheet. Which filter do you use to find the bad assets?"

Ruth thinks. "Column K. Not blank. Then take out the yellow ones."

There's a silence. "Column K is the postcode."

"Ah," says Ruth. "Then they've moved the columns again."

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. Ruth, her beach and the figures in my examples are invented.

But a check that lives in one person's head is a real problem. So let's take what Ruth knows, and turn it into rules that run by themselves, on every load. And then let's leave Ruth alone.

## Part 2 (209 words, about 1.4 min)

### A promise that a machine can check

**MEI:** What's a rule? Here are two sentences. "Asset data should be good." And, "Every active asset must have a location."

The first one is a wish. Everybody agrees with it, and nobody can test it. The second one is a rule. It's so exact that an owner can say yes or no, and a machine can check it.

In a spreadsheet, that check is a filter. Somebody applies it by hand. The logic is hidden in a formula, and the result is a yellow cell. And next month, there's a new extract, and somebody has moved the columns.

As code, the same check runs in the same way every time. You get a list of the records that failed. And you can look back, and see what it found last month.

**CHALLENGER:** Our data owners don't read code.

**MEI:** They don't have to. Every rule has two halves, and they always stay together. One half is a sentence in plain words. That's what the owner signs. It says how serious it is, and who owns it. The other half is the query. The owner doesn't have to read it. But if the sentence and the query say different things, you have a problem. That's why they live in the same place.

## Part 3 (136 words, about 0.9 min)

### Six kinds of question

**MEI:** What can you ask about data? Most rules belong to one of six families. Let me take one asset, and ask it six questions.

Are you complete? You should have a location. Do you?

Are you valid? You have a status. Is it on the list of allowed values?

Are you unique? You have a number. Does anybody else have the same one?

Do you have a parent? You say that you're in a certain room. Does that room exist?

Do you make sense? You were removed before you were installed. Really?

And are you ready for your new home? You have a classification. Does the new system know it?

That last one is easy to forget. Data can be perfectly healthy in the old system, and still have nowhere to go in the new one.

## Part 4 (318 words, about 2.1 min)

### Where do they live?

**MEI:** You can build this in two ways.

In the first, you have a table, with one row for each version of each rule. A small program goes through the table, and runs every rule that's active.

In the second, each rule is a file in a repository. There are open-source tools for this, such as dbt tests and Great Expectations. They can save you the work of writing that small program.

Both are good. And in both, version control is where the truth lives. If somebody wants to change a rule, they ask for a review. So you always know who approved what.

The article shows the table, and one complete check. It finds the active assets with no location. And every check gives back the same two things. Which record, and what we found there. That's a small detail, and it's a clever one. Because if they all answer in the same way, one program can run all of them.

### A space is not nothing

**MEI:** Now a little trap for people who like databases.

Somebody typed a space into the location. Just a space. On the screen it looks empty. Is it empty?

The query in the article removes the spaces, and then it asks whether anything's left. That works. But ORACLE has its own opinion. For ORACLE, an empty text is the same as no value at all. So the same query, on ORACLE, would let that record pass. The article gives you the version to use there.

**CHALLENGER:** How would we ever notice a thing like that?

**MEI:** You test the rule. Yes, the checks need a check.

Keep a few small sample records for each rule. Some should pass, and some should fail. Because the most common mistake isn't a rule that finds too much. You'd see that. It's a rule that finds nothing, because the name of a column is wrong. Everything's green, everybody's happy, and nobody has checked anything.

## Part 5 (322 words, about 2.1 min)

### Three gates

**MEI:** So when do the rules run? Think of three gates.

The first one is right after the extract. What has to be repaired in the old data?

The second one is after the transformation. You've changed the shape. Will the new system accept it?

And the third one is after the load. You read the data back, and you ask, did it really arrive?

At each gate, some rules are only there to report. If a minor rule fails, you write it down, and the load goes on. But some rules are blockers. If a blocker fails, above the limit that you've agreed, the load stops.

**CHALLENGER:** Stops? At night? Who decides that?

**MEI:** The owners do. But not at night. They agree the limits before the load, in daylight, with coffee. A debate in the middle of the night helps nobody.

Every run has a number, and it remembers which version of each rule it used. Then you compare it with the run before. Each failure is new, or it's still open, or it's solved. And now you don't have a pile of errors any more. You have a direction.

And keep it fast. If the checks take too long, somebody will skip them one evening, just this once. And then every evening.

### The day the numbers doubled

**MEI:** Here's an example from the article. Between two loads, the failures on asset locations doubled. Everybody blamed the new extract. They looked for the mistake, and there wasn't one.

Somebody had improved the rule. They'd made it a little stricter. A good idea, and with the best intentions. But they'd changed it in place. So the two runs had measured two different things.

If you change the ruler, you can't compare the lengths.

So now, nobody edits an active rule. A change makes a new version. It starts at the beginning of a load, so that one run never mixes two versions. And every result says which version produced it.

## Part 6 (301 words, about 2.0 min)

### A list that people can finish

**MEI:** Now you have the failures. All of them, in one table. The migration team is delighted. Please don't send it to the owners.

Imagine that you own the pumps. Somebody sends you nine thousand rows. You'd close that file very quietly, and you'd go and do something else.

So make it short. Show them only their records. One row for each record, with all of its problems together. Say it in plain words, with the value that you found. "This pump has no location." Never the query. And put the new problems at the top, with the age of the old ones.

And when a blocker fails for the first time, open one issue, with a link to the list. One issue. Not one for every pump.

**CHALLENGER:** And the ones that we can't fix?

**MEI:** Some of them, you don't have to fix. Somebody can decide that they're all right as they are. Then you write it down in a small table, with the decision. They stay visible, but they don't count against the owner any more.

That's so much better than the old way. You know the old way. Somebody deletes the awkward rows, and the total looks beautiful.

### Rules get old, too

**MEI:** A rule also has a life. Somebody has an idea. It's drafted. The owner tries it on real failures, and says, "Yes, that's what I meant." Or, more often, "No, that's not what I meant." Then it's active, on every load. And one day it retires, with a reason, and its history stays.

So go through the list now and then. A rule that never fails may be ready to retire. A rule that fails on almost everything may be wrong, or it may be showing you a mistake in the mapping. And if nobody can explain a rule, write it again.

## Part 7 (194 words, about 1.3 min)

### Start with Ruth

**MEI:** You don't need any new software this week. You need a chair, and you need your Ruth. Everybody has one.

Sit down next to her, before she goes on holiday. Ask her, "What do you check when a new file arrives?" Then write down each answer as one sentence, that somebody could sign.

You'll be amazed how many there are. And that none of them were written anywhere.

### Close

**MEI:** The article is on the SCAITECHS website, with the six families, the table for the rules, and the query for both kinds of database.

And our Ruth? She came home from the beach, and nobody had called again. The checks had run on every load. There was a short list on her desk, with three records on it, and all three were new.

She fixed them before her coffee was cold. And then she took the yellow ones out of column K, one last time, just to say goodbye.

**NARRATION:** Thanks for watching. Ruth and the numbers were invented. Test every rule on sample records in your own database, and agree the limits with your own data owners, before a rule is allowed to stop a load.
