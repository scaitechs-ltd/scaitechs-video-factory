# From Two Hundred Workflows to Twenty Patterns: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; IBM = "I B M"; XML = "X M L". Read at about 150 words a minute.

Spoken words: 1538. Estimated runtime at 150 wpm: 10:14 plus a 20 s end card.

## Part 1 (115 words, about 0.8 min)

### Hook

**NARRATION:** Eleven approval workflows seem to have the same steps. On Friday, a team wants to switch off all eleven, and use one template instead. But one of them has a rule that its name doesn't mention.

**ADA:** I'm Ada, an AI-generated presenter.

That team is invented, and you'll hear how the rule was found.

You'll learn how to describe a workflow in one line, how to find the ones that match, and how to replace the copies with one template and a table of settings.

First, make the list of what you have, and retire what nobody uses. There's another article for that. It makes no sense to design a pattern for something that nobody needs.

## Part 2 (96 words, about 0.6 min)

### What two hundred could become

**ADA:** Let's take an invented example with two hundred workflows.

Forty-five are unused, so they're retired. Twenty-five are replaced by a built-in feature. A hundred and twenty-two are copies, and they fit into twenty patterns. And eight are real exceptions.

So twenty-eight designs remain to look after. Twenty patterns, and eight exceptions.

Those numbers aren't a target, and nobody measured them. Your own number may be eight, or fifty.

The idea behind them is simple. Compare the steps, not the names. Workflows with the same object, the same start and the same steps belong to one pattern.

## Part 3 (210 words, about 1.4 min)

### One line for each workflow

**ADA:** A diagram is hard to compare. A line is easy. So write each workflow as one line, with four parts, always in the same order. The object, the start, the steps, and the end.

For example: work order. Status change. Check limit, approve, tell requester. Approved.

Another workflow says "check value" in place of "check limit". It's still the same pattern. So agree on a short word list before you start. Check, approve, tell, wait, create, update, send. Keep the list short, for example fifteen words.

And leave the contract out of the line. If you need a contract name to explain the steps, you've found a setting, not a step.

### Setting or real difference?

**ADA:** When two lines differ, ask what kind of difference it is.

A limit, or a time, is a setting. Five hundred or a thousand. Four hours or eight. The person who approves is also a setting, and it should point to a role. Another greeting in a message needs only a shared text with fields.

An extra step, such as a second approval, can be an option in the template, if several contracts need it.

But another order of steps is another pattern. So is a legal control. Checking after the work isn't the same as checking before it.

## Part 4 (283 words, about 1.9 min)

### Let a script suggest the pairs

**ADA:** With thirty lines, sort them and read them. With two hundred, let a tool suggest the pairs.

The article has a small Python script. It only reads your file. It compares workflows with the same object and the same start, and it scores how alike their steps are, from zero to one. It shows only the pairs that score nought point eight or more.

We haven't used it on a real set of workflows. So try it on ten lines that you know. The file needs four parts in each line: the name, the object, the start, and the steps. Write the end as the last step, or two workflows with different ends look the same. The script skips any line that doesn't have exactly four parts, so count your lines first. And short workflows need a lower limit. In a list of three steps, one different word already gives nought point six seven.

**CHALLENGER:** And if the score is one? Then the two are identical?

**ADA:** The words are identical. The rule may not be. A condition that's hidden behind the word "check" can still differ.

So look at the exact definitions too, where you can. For Maximo, IBM's guide for version seven point six describes an export of workflow processes as XML. Export one process to each file, and compare two files with a tool such as Git. Some differences may be only names, numbers or dates that the system adds.

For MRI Evolution, the public G-Cloud fifteen listing says that the workflow module can export data as XML. It doesn't say that this includes the definitions. So confirm that with the supplier. Until then, compare the lines that you wrote by hand.

## Part 5 (279 words, about 1.9 min)

### One template, one table

**ADA:** Now build the template. A record starts it. The template reads the contract from the record, and looks in a settings table. There it finds the limit, the role and the time for that contract. Then it runs the same steps for everybody.

The table needs more than a value. Give each row a start date, an end date, and an owner. When a contract ends, its row ends too, and no workflow has to change. And you can prepare next year's row today.

But be careful. An ended row doesn't stop the template. The default takes over. So stop new starts for that contract as well, except for final invoices. And keep the row valid until the last invoice is approved.

The article has a query that only reads. It takes the contract's own row. If there isn't one, it takes the default. We didn't run it. Prevent two valid rows for one contract, or the result is a matter of luck.

**CHALLENGER:** And if there's no row, and no default either?

**ADA:** Then the record goes to a person. It must never pass by itself. Choose a careful default, such as a low limit. If no default is safe, don't create one.

And here's the price of this design. A wrong default now affects every contract at once. So only a few people may change the table. Record who changed what. Let a second person check each change. And nobody should change a limit for their own approvals.

In Maximo, create the table through Database Configuration, first in a test system. In MRI Evolution, ask the supplier which kind of lookup the workflow module supports. Don't create tables in the product database yourself.

## Part 6 (175 words, about 1.2 min)

### When one template is wrong

**ADA:** One template isn't always the answer.

With one template, one change serves everybody, and a new contract is mostly data. But a fault reaches everybody too. With separate workflows, a fault stays in one place, and a special rule is easy to see. But every change is repeated, and the copies drift apart.

Here's a useful limit. If a template needs more than about five yes-or-no options, split it. That number is our suggestion, not a product rule.

### Names and versions

**ADA:** Then give each pattern a short code that never changes, such as "approve, zero one". Raise the version when a step changes. A new value in the table isn't a new version, but it still needs its own dates and its own approval.

Maximo has one more rule. After you revise a subprocess, IBM's guide says that you have to enable the revision, and then resynchronise the active main process. Otherwise the main process doesn't use the new version. If many main processes share that subprocess, put this step on the release list for each of them.

## Part 7 (198 words, about 1.3 min)

### Move over in small groups

**ADA:** Now replace one pattern at a time. But before any test, block the emails. In the test system, send all messages to one test mailbox. If you don't, the replay writes to real people.

Then replay old cases from two contracts, and compare the results. Every difference needs an owner. After that, move two contracts. Then move the rest, in groups. Switch off the copies last. And where you can, let records that are already inside an old workflow finish there.

Test each contract with five cases. Below the limit. Exactly on it. Above it. With no setting. And with a setting that ended yesterday. Write down the expected result before you start.

**CHALLENGER:** Do we really need the last two? The old workflows never had them.

**ADA:** That's exactly why you need them. The settings table brings those cases with it.

### The forgotten rule

**ADA:** Now, our invented team with the eleven copies. Its comparison had looked only at the main path. The replay of old cases showed the difference. One copy had a second approval, for work outside normal hours.

So the team added one option, with a named owner. Two contracts moved first, then eight more. And the eleventh moved last.

## Part 8 (182 words, about 1.2 min)

### What to do tomorrow

**ADA:** What can you do tomorrow? Take ten workflows that you know, and write each one as a line. And for your first pattern, choose one that sends messages, not one that approves money. The risk is lower, and people soon notice when they get fewer and clearer messages.

AI can write the first draft of those lines, and group them. But it can also tidy away a difference that matters, such as "over five hundred" and "from five hundred". So a person confirms every merge. Remove names of people, contracts and sites first, and use a tool that your organisation allows.

### Close

**ADA:** The aim isn't a small number. It's that one person can explain every workflow on the list.

The article on the SCAITECHS website has the script, the settings table, the query, and a checklist for each pattern.

**NARRATION:** Thanks for watching. The team and the figures were invented. This is general information, from pages read on the twenty-sixth of December 2026. The Maximo pages are for version seven point six, so check your own release, and test every change outside production first.
