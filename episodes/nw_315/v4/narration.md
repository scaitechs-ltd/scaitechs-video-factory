# It Loaded Without an Error, and the Total Was Wrong: Tools and a Pilot for an ORACLE Move: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: none. Pronunciation: SCAITECHS = "Sky Tecks"; ORACLE read as a word ("Oracle"); AWS = "A W S"; RDS = "R D S"; ora2pg said "ora two P G". Read at about 150 words a minute.

Spoken words: 526. Estimated runtime at 150 wpm: 3:30 plus a 20 s end card.

## Part 1 (80 words, about 0.5 min)

### Hook

**NARRATION:** You buy two things. One costs ten pounds fifty. The other costs twenty pounds twenty-five. The till says thirty-one pounds. No alarm, no error message. Just a wrong total, and a polite smile.

**ADA:** I'm Ada, an AI-generated presenter. The shop is invented. SCAITECHS is independent, and isn't affiliated with any vendor named here.

Here's the message. Tools can move a database, and some can convert its code. But only a comparison of the answers shows that the result is right.

## Part 2 (152 words, about 1.0 min)

### What happened

**ADA:** That wrong total comes from a real test, on a tiny package that we invented. We used a free converter called ora2pg, set for PostgreSQL 16, and otherwise with its default settings. We worked from a file, not from a live ORACLE database.

The converted code loaded without an error. Then we called it. The right total was thirty point seven five, and it returned thirty-one. By default, one number type had become whole numbers. The manual explains this, and one setting corrected it.

There were other problems too. Closing an order stopped with an error, and the log said closed, while the order was still open. We found them only because we called every routine. The wrong total is the dangerous one, because nothing stopped.

To be fair, this was one small test. It doesn't measure the tool, and we tested no other converter. A paid one can also be wrong.

## Part 3 (131 words, about 0.9 min)

### If you stay on ORACLE

**ADA:** If you stay on ORACLE, you don't need a converter. You check, you copy and you compare. We haven't run ORACLE's tools ourselves. These terms come from what we could read of ORACLE's price page, on the twenty-fourth of December 2026.

To check, there's the Cloud Premigration Advisor Tool. It's free if you have access to ORACLE Support. To copy, Data Pump is included in the database licence, but some of its settings can need a paid option. Zero Downtime Migration is free too, with limited licences for two other products. Ask ORACLE what "limited" covers.

And in ORACLE's cloud, the Database Migration service is free for six months for each migration. The machines, storage and network around it are not. Terms change, so read the page again before you start.

## Part 4 (163 words, about 1.1 min)

### Four weeks

**ADA:** Then run a four-week pilot. Choose one schema that matters, but doesn't stop the company. It should have a job, a link to another system, and at least one difficult package. Use invented or masked data.

Each week has a question. Week one: can we get there? Start the network, rights and approvals on the first day. Week two: does everything arrive? Week three: is it right, and is it fast enough? Run the same inputs on both sides, and compare the results. Week four: can we go back? Rehearse the switch with a clock, and rehearse the return.

And before you begin, write down which result would stop the project. Without that, every pilot is a success.

### Close

**ADA:** The full test, the tools and the plan are in the article on the SCAITECHS website.

So don't only ask whether it loaded. Ask whether it still adds up.

**NARRATION:** This is general information, not advice. Check current licence terms, and test on your own system.
