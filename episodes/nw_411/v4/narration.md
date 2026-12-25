# Rerun or Restart? What to Do When a Load Stops Halfway: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SSIS = "S S I S"; SQL SERVER = "sequel server"; SQL = "sequel". Read at about 150 words a minute.

Spoken words: 1490. Estimated runtime at 150 wpm: 9:56 plus a 20 s end card.

## Part 1 (105 words, about 0.7 min)

### Hook

**NARRATION:** It's three in the morning. A load has stopped, with six hundred of a thousand rows written. The person on call looks at the screen, and there's one friendly button.

That button can finish the work. It can also create six hundred duplicates. It doesn't say which.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn what a restart really skips in Pentaho, SSIS and Azure Data Factory. You'll see how to build a load that's safe to repeat. And you'll get a simple rule for the person who has to decide at night.

## Part 2 (271 words, about 1.8 min)

### Two words that sound alike

**MEI:** Let's separate two words. A rerun starts the job again from the beginning. A restart continues from a later point, and trusts that everything before it is complete.

A restart saves time. But it's safe only if two things are true. The finished steps are really finished, and the failed step can run again. Your tool can help with the first. Only your own design can give you the second. So before we talk about buttons, let's look at how the load writes.

### A thousand rows, three ways to write

**MEI:** So we built a small test in SQLite. A thousand invented rows, one for each job, with an hour and a half each. The load stops after six hundred rows. Then it runs again from the start.

First, we simply added the rows. This is called append. After the second run, the target had sixteen hundred rows. The hours went from fifteen hundred to two thousand four hundred.

And no error appeared. A table without a unique key is very polite. It accepts everything.

Second, we deleted the portion and inserted it again, in one transaction. One thousand rows. Correct.

Third, we updated or inserted each row by its key. One thousand rows. Also correct.

Then we ran each one once more. The append grew to two thousand six hundred. The other two stayed at a thousand. That's what "safe to repeat" means. You can press the button twice, and nothing gets worse.

But the two safe ways leave different things behind after the stop. With one transaction, the target had no new rows at all. With update or insert, it had six hundred, waiting for the rest.

## Part 3 (263 words, about 1.8 min)

### Choose the pattern that fits

**MEI:** Which one should you choose? Look at the table you're writing to.

Delete and insert is right for data that comes in clear portions, such as one day. With one transaction, your users see all of the new rows, or none of them. On SQL SERVER, make sure that an error rolls everything back. And before you delete, check that the source still holds that day. If it doesn't, the good rows go, and nothing replaces them.

But be careful with the date. It must be the date of the portion, given to the job as a parameter. If the job uses today's date, a rerun after midnight deletes nothing, and adds a second copy.

Update or insert by key is right for records that change. It needs a unique key in the target. And it has two habits you should know. It doesn't remove rows that the source no longer sends. And until the rerun ends, users can see a half-loaded night.

**CHALLENGER:** So append is always a mistake?

**MEI:** Not always. It's fine for a landing table, where every run keeps its own copy. Then store the run number with each row, and let the next step read one run only.

### Steps you can't take back

**MEI:** Some steps can never be repeated blindly. Sending an email. Calling a web service that creates a record. Moving a file out of the inbox. They all happen outside your transaction, so a rollback can't undo them.

Put each of them in a step of its own. Record that it was done. And before you do it again, check that record first.

## Part 4 (314 words, about 2.1 min)

### What SSIS really skips

**MEI:** Now to the tools. All three have a restart feature, and each one means something different by it.

SSIS has checkpoints. They're off by default. When they're set up, a package can restart at the failed task. But it can't restart in the middle of a data flow. The whole data flow runs again, so its target still needs a safe pattern.

Loops are a surprise too. A loop that had finished can run again. Microsoft's workaround is to put the loop inside a Sequence Container. And checkpoints together with transactions can repeat work that was already committed.

The checkpoint file also remembers the values of most variables from the failed run. So imagine that you find a wrong value, correct it, and restart. The restart can still use the old one.

That file can also contain private data, and the protection of the package doesn't cover it. So restrict access to the folder. And if you deploy a new version of the package, delete the old file when you want to start from zero. Microsoft says the identifiers must match, but an edited package can keep the same one.

### What Data Factory really skips

**MEI:** In Azure Data Factory, you can rerun from the start, from an activity you choose, or from the failed activity.

If you're copying whole files in binary format, the copy can continue with the missing files. In every other case, the copy starts from the beginning. If it appends to a table, you get duplicates. A loop goes through its list again too, although finished activities inside it may be skipped.

And here's something that's easy to miss. Microsoft warns that the service itself may run an activity again after a short fault. So nobody pressed a button, and you can still have double records. The advice is to use unique identifiers, and an upsert. That's our third pattern, update or insert by key.

## Part 5 (225 words, about 1.5 min)

### Pentaho, and your own list

**MEI:** For Pentaho, the documentation describes checkpoints for jobs. We haven't tested them. So before you rely on them, find four answers for your version. Which editions include the feature? Where is the last good checkpoint stored? How long does it stay valid? And how do you start from zero on purpose?

Many teams keep a list of their own instead. It's a small table with one row for each step, a status, and two counts. It works the same way in every tool, and anybody can read it without opening the job.

### The restart that trusted the wrong step

**MEI:** Now an invented story, and it's my favourite, because everybody in it does something reasonable.

A night load failed in its third step. The operator restarted from that step. It ended well, and the operator went back to bed. In the morning, the report showed too few hours.

What happened? Step two had finished without an error. But it had read a file that was only half written. The restart trusted step two, because step two looked finished.

"No error" is not the same as "complete".

So the team changed step two. It now compares the rows it read with the count in the file's control line. If they differ, it fails.

That's the rule I'd like you to remember. A step counts as finished only after its own check of the numbers.

## Part 6 (153 words, about 1.0 min)

### Rerun, restart, or stop

**MEI:** What should the person on call do, then? There are three choices.

Rerun everything, when every step is safe to repeat, and there's enough time before morning.

Restart from the failed step, when the earlier steps passed their counts, and the failed step is safe to repeat.

Or stop and call somebody. Do that when a step sends data outside, when the source has changed, or when nobody knows what was already written.

**CHALLENGER:** Isn't a full rerun the lazy choice?

**MEI:** It's the kind choice. If it's fast enough, prefer it. There are fewer cases to understand at three in the morning.

And before any of the three, ask two things. Is the cause fixed? And what did the failed step already write? Go and look at the target. Please don't guess.

Afterwards, compare the counts. A green light tells you that the job ended. The counts tell you whether the work is done.

## Part 7 (159 words, about 1.1 min)

### Tomorrow morning

**MEI:** Tomorrow morning, choose one night load, and take it to a test system. Stop it in the middle of its biggest step. Yes, on purpose.

Then repeat it, exactly as the instructions say. Compare the rows and one total with the source. Run it once more. Nothing may change.

Then give the page to a colleague, and say nothing. If they can do it from the page alone, so can the person on call.

Next to each step, write "safe to repeat", or "stop and call", with a name.

### Close

**MEI:** A failure will choose its own time. A test lets you choose yours, and I'd choose one with coffee.

The three patterns, the comparison of the tools and the restart test are in the article on the SCAITECHS website.

**NARRATION:** Thank you for watching. The rows and the story were invented, and our tests ran in SQLite. Try each restart feature on your own release before you trust it at night.
