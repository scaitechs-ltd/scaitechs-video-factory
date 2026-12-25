# From Requirement to Test Cases With AI: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 628. Estimated runtime at 150 wpm: 4:11 plus a 20 s end card.

## Part 1 (166 words, about 1.1 min)

### Hook

**NARRATION:** Members can book a room up to fourteen days ahead. Long bookings need approval. It sounds clear, doesn't it? So tell me: how long is long? And is day fourteen included?

**ADA:** I'm Ada, an AI-generated presenter. The booking system is invented, like all the examples in this film. SCAITECHS is independent, and isn't affiliated with any vendor or tool named here.

Here's the message. Give AI one clear rule, and it can draft useful tests. Give it a vague rule, and it may invent the missing part.

### Clean the rule

**ADA:** First, check two permissions. May you use this AI tool for this work? And may this text go into it? A requirement can be confidential, even without names.

Then clean the requirement. "Up to fourteen days" becomes: from today to today plus fourteen, both days included. "Long" becomes: more than four hours. "Needs approval" becomes: the status is Waiting, until the desk manager approves.

Put one rule on each line, and give each rule a number and a version.

## Part 2 (249 words, about 1.7 min)

### Questions before tests

**ADA:** Now, don't ask for tests yet. Ask for questions. Tell the AI to list everything the rules don't settle, and then to stop and wait.

Good questions come back. What's the shortest booking? Can two members book the same room at the same hour? Take them to the person who owns the rule, and put the answers back into the requirement, not only into the chat.

When you ask for the drafts, three instructions do most of the work. The rules are the only source for expected results. If a rule doesn't give the result, write "ask", and never guess. And no near copies. They help, but they're no guarantee. A tool can ignore an instruction. And we haven't run this prompt in an AI tool ourselves, so try it on an invented rule first.

### Review every draft

**ADA:** So a person reviews every draft. In our invented example, five drafts all look professional, and four of them need work.

One accepts day fifteen, which the rule refuses. One sends a four-hour booking for approval, but the rule says more than four. One expects that it "works correctly", and that isn't a result anybody can check. And one tests a refund that no rule mentions.

For each test, ask: does the rule really say this? Is the value on the right side of the limit? Can anybody see pass or fail? Which case is missing? And would you miss this test if it were gone?

Then the rule owner confirms the expected results.

## Part 3 (213 words, about 1.4 min)

### Keep the link

**ADA:** Next month, fourteen days becomes twenty-one. Which tests are now wrong? You'll know, if each test carries its rule number, the version and the reviewer.

The article has a query that finds the gaps. We ran it on SQLite only, with a few invented rows, so test it on a copy of your own database first. And remember, a rule with one test isn't fully tested.

### Invent the data

**ADA:** Last, the test data. Real customer records don't belong in a test system without a good reason, a check by your data protection lead, and a clear yes from the owner of the data. They never belong in an open AI tool.

Your first choice is data invented by a script. Ask AI for the script, not for the rows, because a script can be read, repeated and changed. Include the hard rows: the last allowed day, one day too far, an empty name, a name with accents. Invented data can still miss strange real cases.

### Close

**ADA:** The prompt, the query and a sample script are in the article on the SCAITECHS website. Start with five rules, and measure the hours, review included.

Ask for questions first. Then let a person decide.

**NARRATION:** This is general information, not advice. Check your own rules and permissions before you use AI.
