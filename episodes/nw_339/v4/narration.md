# A Review Gate for Tests Written by AI: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 599. Estimated runtime at 150 wpm: 4:00 plus a 20 s end card.

## Part 1 (172 words, about 1.1 min)

### Hook

**NARRATION:** An online shop promises free delivery from fifty pounds. A customer places an order of exactly fifty pounds, and still pays for delivery. Yet every test is green, and the coverage report says one hundred per cent. What went wrong?

**ADA:** I'm Ada, an AI-generated presenter. The shop is invented, like all the examples in this film. SCAITECHS is independent, and isn't affiliated with Microsoft or any other vendor.

Here's the message. Don't ask, is it green? Ask, can it be red?

### Four weak tests

**ADA:** For the article, we wrote a small program with that mistake, and four weak tests. They show patterns to look for. They don't measure how good any AI tool is.

One test accepts any price at all. One compares the program with itself. One is happy with every price from zero up. And one passes with or without the error it should demand.

All four pass, and the coverage report shows one hundred per cent. But coverage only says which lines ran. It doesn't say that anybody looked at the result.

## Part 2 (193 words, about 1.3 min)

### Break it on purpose

**ADA:** So break the program on purpose. It's called mutation testing. A tool makes many copies of the program, each with one small change, and runs your tests on every copy. If a test fails, good. Somebody noticed.

We tried it on the corrected program, with twenty-three small changes. The four weak tests noticed nine. Eight tests written from the rule noticed seventeen. With one more test, it was twenty.

Don't chase one hundred per cent, though. Microsoft's guide for .NET says so too. Look first where a hidden mistake would cost the most, and let a person decide which changes don't matter.

### The same idea for data

**ADA:** No program? Use the same idea in a data migration. Take a copy of the loaded data, damage it in ways you know, and see which checks notice.

We did it in SQLite, with a thousand invented rows and five faults. Counting the rows found one fault. A full comparison in both directions, with a search for duplicates, found all five.

Be careful: a copy of real data needs the same protection as the original. Agree it with your data protection lead, or use invented rows, and delete the copy afterwards.

## Part 3 (234 words, about 1.6 min)

### The gate

**ADA:** Now build your gate, with five checks. The test points to a rule. It has a real check. Somebody has seen it fail. It finds planted faults. And a named person signs.

When the risk is high, the reviewer isn't the person who asked for the tests. A second AI can add ideas, but it can't be the second person.

And never let a tool repair a red test alone. The easy repair is a weaker check. A person decides first what's wrong: the test, the data or the system.

### Count the hours

**ADA:** Count the review hours too. In our invented example, a hundred and twenty tests take sixty hours by hand, and forty-two with AI. But three hundred AI tests take eighty-seven, for the same rules. That leaves out the tool, the approval, the training and any review of the hand-written tests, so use your own figures.

### Not a go-live

**ADA:** One warning, and please remember it. A passed gate is not a go-live. It only says that these tests may join your set. The system must still pass them. And the release needs its other checks: security, performance, a trial by users, and a way back.

### Close

**ADA:** The examples, and a workbook for your own gate, are in the article on the SCAITECHS website.

Don't trust a test until somebody has seen it fail.

**NARRATION:** This is general information, not advice. Check the results on your own system before you decide.
