# Test a Cloud Migration in Eight Levels, With Entry and Exit Rules: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 530. Estimated runtime at 150 wpm: 3:32 plus a 20 s end card.

## Part 1 (176 words, about 1.2 min)

### Hook

**NARRATION:** You move house. Forty boxes leave the old kitchen, and forty boxes arrive at the new one. Perfect! Then you open box twelve, and every plate is broken. You counted the boxes. Nobody looked inside.

**ADA:** I'm Ada, an AI-generated presenter. The examples are invented. SCAITECHS is independent, and isn't affiliated with the vendors named here.

A cloud migration can be checked like those boxes, too. So here's the message. Put your tests in a fixed order, and agree when each level is finished before you load anything.

### A small test

**ADA:** We tried it. We put ten thousand invented orders into MySQL, and a copy into PostgreSQL. Then we damaged sixty-eight rows of the copy on purpose.

The row count was equal. The sum of the amounts was equal. The first and last dates were equal. All three checks looked fine, and the data was wrong.

A count of the filled notes revealed twenty-five of the damaged rows. Only a fingerprint of every row covered all sixty-eight. So each test sees only one kind of fault, and you need several.

## Part 2 (156 words, about 1.0 min)

### The order

**ADA:** Our plan has eight levels. First, is the target ready? Then the structure, the data, and the code. After that come interfaces, reports and jobs. Then performance, then resilience and security. The last level is a full rehearsal, with acceptance by the business.

Why this order? Because you shouldn't test on top of something unproven. Imagine a report with a wrong total. Is it the report, the routine behind it, or the data? If the data has already passed, one large suspect is gone.

### Two doors

**ADA:** Now give every level two doors. The entry rule says when it may start. The exit rule says when it's finished.

Take the data level. It starts when the scope and the mapping rules are signed. It's finished when no row is missing without a reason, and the fingerprints agree, or each difference has a reason.

Write the exit rules early. After a bad result, everybody is tempted to move the line.

## Part 3 (198 words, about 1.3 min)

### Two warnings

**ADA:** Two warnings. First, a test can damage a live system. A copy of production still knows the real addresses. So before the first test, switch off its emails, payments, jobs and interfaces, or point them to test partners.

Second, never repair a fault by hand in the target. Here's an invented team. They find three hundred wrong dates in a rehearsal, and correct them directly. At the real cutover, the dates are wrong again! The mapping script was never changed. Correct the script, then repeat the failed test, and the tests that depend on it.

### Limits

**ADA:** Can you test everything? Nobody can. So go deepest where a fault is expensive, or hard to see. Money, safety and legal records come first.

And plan the cost. The tools are the small part. Most of it is time, and two systems running side by side.

### Close

**ADA:** The article on the SCAITECHS website has all eight levels, and a free workbook for the plan. Its go or no-go page only makes a suggestion. People decide.

Don't just count the boxes. Open them, in the right order.

**NARRATION:** This is general information, not advice. Check the plan against your own systems before you use it.
