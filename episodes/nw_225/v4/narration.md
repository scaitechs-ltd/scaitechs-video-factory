# Automation Scripts in Git: Version, Test and Release Maximo Scripts Like Real Software: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1380. Estimated runtime at 150 wpm: 9:12 plus a 20 s end card.

## Part 1 (121 words, about 0.8 min)
### Hook

**NARRATION:** On a Sunday, an administrator fixes a fault in production. One line. Urgent jobs go to the right supervisor again. Well done.

Three weeks later the fault is back. And the thing that brought it back was the new release.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

The story is invented. The mechanism isn't. Maximo keeps its automation scripts in the database, and there the last person to save wins. So let's give your scripts a memory. You'll see how to keep the master copy in Git, how to test a rule in seconds without a Maximo server, and how to find every script that somebody quietly changed in production.

## Part 2 (161 words, about 1.1 min)
### The last save wins

**ADA:** An automation script is a small piece of your own logic. It's written in JavaScript, or in Python syntax, in a variety called Jython. Maximo stores it, and runs it.

An administrator can open one in a browser, change a line, and save. It's live, often within seconds. In development, that's a joy. In production, it's a rumour. Nobody reviewed it. Nobody can see what was there before. And next month, the tested version arrives and writes over it.

Git is a tool that keeps every version of a file, with the author and the reason. So we move the truth, not the scripts. Maximo still stores and runs them. But the master copy lives in Git.

Now a change has a reviewer. A question like "who did this?" has an answer. And going back means releasing the last good version, instead of asking around for what people remember.

This is for Maximo seven point six point one, and Manage nine.

## Part 3 (182 words, about 1.2 min)
### One script, one file

**ADA:** Start simply. One script is one file, and the file has the script's name.

Next to it, keep its launch point. That's the part that says when the script runs: on which object, on which event, under which condition. A script without its launch point is half a change. It's a light bulb with no switch.

Don't assume that the two always travel together. IBM has a support page about script variables and launch points that Migration Manager didn't carry.

Then two more folders. One for tests. One for release notes, that say what went out and why.

To fill them the first time, export the scripts with a read-only account. The queries are in the article. Check the column names on your release.

And before your very first commit, stop. Look for passwords. Old scripts sometimes hold a password, a key, or a server address. Git remembers everything, and that's its whole charm. So if you delete the line tomorrow, the secret is still there in the history. Move the secrets to a protected place, change them, and only then commit.

## Part 4 (375 words, about 2.5 min)
### Split the rule out

**ADA:** Now, testing. Most scripts are hard to test because two things are tangled together. The rule itself, and the calls that read and write Maximo fields.

Separate them. Put the rule in a function that has never heard of Maximo. Numbers go in, a number comes out. Then keep the Maximo part as thin as you can. It reads the fields, calls the rule, and writes the result.

Let's take a tiny example, with invented fields. A work order has ninety planned minutes and four people. How many minutes is that for each person?

Twenty-two and a half. You can check that on your laptop, with no server, no login and no data. If there are no people, the rule gives back nothing, and it doesn't fall over.

Then you can hand the script a pretend work order, a small fake record that holds two numbers, and see if the right field gets filled.

### The missing half minute

**ADA:** But here's the trap, and I'm fond of it, because it's so quiet.

Your laptop probably runs Python three. Ninety divided by four gives twenty-two and a half. The test is green.

Jython follows Python two. There, when you divide one whole number by another, the answer is rounded down. Ninety divided by four is twenty-two.

Same line of code. No error message. Half a minute has gone, and your test says everything is fine.

The repair is one word, which tells the script to treat the number as a decimal. And the lesson is bigger than the repair. Test in the language that Maximo runs. Jython is free, and it only needs Java. Let it run your tests by itself, whenever somebody proposes a change.

We ran the example in Python three, but not in Jython, and not on a Maximo server. So treat it as an illustration. We assume Jython two point seven. Confirm the exact version in your release with IBM, and also which engine runs your JavaScript there.

**CHALLENGER:** If the tests are green, why test in Maximo at all?

**ADA:** Because a fake record only knows what you taught it. It doesn't know about security, or field validation, or the other script on the same object. So keep one short test in a real environment, for every script.

## Part 5 (177 words, about 1.2 min)
### Release a set

**ADA:** How does a change get to production? As a set, not as a single script that somebody carries across.

You change it on a branch, which is a safe side road. The tests run. A second person reads it. You put a tag on the release, which is simply a name for that exact set of files. You load the same tag into test, and then into production.

There are three common ways to load it. A Migration Manager package, and then you check that the launch points arrived. Database configuration scripts, in Manage. There, IBM warns that a second run applies them again. Or an extension for the editor V S Code, which is quick and pleasant in development. Keep that one away from production.

And whichever you use, take away the right to edit scripts in production from almost everyone.

**CHALLENGER:** And when it breaks on a Sunday night?

**ADA:** Then a named person fixes it, in production, on Sunday night. And commits it to Git on the same day. The emergency is allowed. The secret isn't.

## Part 6 (192 words, about 1.3 min)
### Seven surprises

**ADA:** The last step is the one that people forget. Compare production with Git. Every week.

An invented team put eighty-four scripts in Git, and thought the job was done. Then it exported the scripts from production and counted eighty-seven.

Eighty were the same in both. Four were different. Three existed only in Maximo.

So somebody had to look at seven scripts. Of the four that differed, three held good fixes that nobody had written down. Those went into Git. One was taken back. Of the three strangers, one was real and joined the others. Two were old tests, and they were switched off.

It took one afternoon. Without it, the next release would have wiped out three good corrections. Just like our Sunday.

There's a small free program with the article that does the comparison. It reads a folder and an export, and it changes nothing. It ignores spaces at the end of lines, because those often change on the way to the database. When it finds a difference, it can set off an alarm. It looks at the code only, so export the launch points again, and compare those in Git.

## Part 7 (172 words, about 1.1 min)
### Tomorrow morning

**ADA:** Tomorrow morning, don't begin with a grand plan. Begin with an export.

Take all your own scripts and launch points. Search them for passwords and addresses, and move those secrets out first. Then commit the scripts as they are, ugly ones included. History starts today.

Then pick the script that breaks most often. Split out its rule, and write two tests: the normal case, and the empty value.

Run the comparison, and give every difference an owner. And then, only then, close the right to edit in production. If you lock that door first, you lock the surprises in with you.

Don't wait until every script has a test. A complete history with few tests already beats good tests for half of your scripts.

### Close

**ADA:** The folder structure, the example with its test, and the comparison program are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The stories and figures were invented, and the sources were checked in December 2026. Test every script on your own release before you trust it.
