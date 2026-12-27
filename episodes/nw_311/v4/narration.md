# MRI Evolution: More Workflows, or a Staging Load?: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 557. Estimated runtime at 150 wpm: 3:43 plus a 20 s end card.

## Part 1 (119 words, about 0.8 min)

### Hook

**NARRATION:** Your family's pancake recipe is written on cards, in five different kitchens. Then Grandma changes the sugar. Now you have five cards to correct, and five pancakes to taste. And next month, she changes it again.

**ADA:** I'm Ada, an AI-generated presenter. The pancakes are invented, and so are all the examples and figures in this film. SCAITECHS is independent, and isn't affiliated with MRI Software, Microsoft, or any other vendor named here.

The same thing can happen when you bring data into MRI Evolution. A rule changes, so somebody adds a workflow. Then another rule changes, and another workflow appears.

Here's the message. Keep the rules that change in one place, outside the system, and keep the door simple.

## Part 2 (153 words, about 1.0 min)

### Two decisions

**ADA:** People often ask, should we use workflows, or a staging database? That question mixes two decisions.

First, where do the changing rules live? A rule can be as simple as this. These three words all mean the same status.

Second, which door does the data use? It may be an import template, a workflow, or a web service. Your contract and your release decide which doors you have.

Answer the first question, and then choose the door. When a rule changes, the door stays the same.

### Count the work

**ADA:** Let's count. Imagine one status rule that sits in five workflows, and changes twelve times in a year. That's sixty rounds of editing and testing. Put the same rule in one table, and it's twelve.

But if your rule sits in one workflow, and changes twice a year, both ways need two rounds, so there's no difference. Then a staging database may not be worth its upkeep. So count first.

## Part 3 (128 words, about 0.9 min)

### Five questions

**ADA:** To decide, take one type of record, and ask five questions. How often do the rules change? How many senders are there? How large is a load? Who approves the rules? And what starts the load?

Frequent changes, several senders, thousands of records, a business owner who approves, and a load that starts with a date or a file. Those answers point to staging. With three or more of them, build the staging layer. That limit is our own judgement, not a standard.

Sometimes, the answer is different. If the rule is stable and lives in one place, and an event inside the system starts it, a workflow is a good home. And for one stable file that arrives rarely, just fill in the import template with care.

## Part 4 (157 words, about 1.0 min)

### Before you build

**ADA:** Whatever you choose, never write directly into the tables of MRI Evolution. Use a test system before production. And ask MRI, in writing, what your licence covers, whether an integration or a staging database needs a licence of its own, and what each door can do.

Staging isn't free of work, either. SQL SERVER Express has no licence fee, and the 2025 edition allows fifty gigabytes for each database. But it has no built-in job scheduler, and somebody must host it, back it up, and own it.

### Close

**ADA:** Then test your choice in one week, on test data. On day four, rename a column, add a field, and change a list value. Note how long each change takes, and who can do it. If day four hurts, it's the wrong route for you.

One place for the rules, and a simple door.

**NARRATION:** This is general information, not advice. Check your own contract, licence and release before you decide.
