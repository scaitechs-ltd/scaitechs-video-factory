# Count Your T-SQL Before You Move: a Read-Only Inventory: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 509. Estimated runtime at 150 wpm: 3:24 plus a 20 s end card.

## Part 1 (99 words, about 0.7 min)

### Hook

**NARRATION:** An inventory finds sixty procedures. The plan says three weeks. But the real number is nine hundred. Who hid the other eight hundred and forty?

**ADA:** Nobody did! The account that counted them had too few rights, and SQL SERVER simply doesn't show what you may not see. Most of the time, there wasn't even an error.

I'm Ada, an AI-generated presenter. The team and its figures are invented examples. SCAITECHS is independent, and isn't affiliated with Microsoft or any other vendor.

Here's the message. Before you choose a cloud, count your code, and check that the count is complete.

## Part 2 (172 words, about 1.1 min)

### The script

**ADA:** With the article, there are two free files: an inventory script, and a workbook.

The script is for SQL SERVER 2016, Service Pack 1, and later. It isn't for Azure SQL Database. It only reads. It gives you twenty-seven results, each with its own label, and it prints no source code.

Now, please listen to this part. We never ran this script on a SQL SERVER. We compared it with the Microsoft documentation, and we checked its grammar with a parser. So read it first, and test it on a copy before you use it in production.

### Run it with care

Three habits help. First, ask for the read rights that the article names. If a count looks too low, check the rights before anything else.

Second, a missing result isn't a zero. A section can fail, so search the output for errors.

Third, run it in a quiet hour, and never during a release or an index rebuild. And treat the output as confidential. The names of your servers and databases can help an attacker.

## Part 3 (165 words, about 1.1 min)

### Read the results

**ADA:** Which results matter most? The links. Code that calls another database, or another server, decides which home fits.

But a script can't see everything. It can count the places where code builds a query as text, but a person must read those procedures. It doesn't search the commands inside scheduled jobs. And it can't see links from reports, Excel files or other applications. So ask for them.

Remember too that a hit is a question, not a fault. If a hundred and forty modules ask for the current time, you don't have a hundred and forty errors. You have one question. Which time zone counts?

### From counts to hours

Then type the counts into the workbook. It compares seven possible homes, and it shows where your code needs changes. Many cells say "Check", because we didn't confirm that point. Read the provider's page, and correct the cell.

The hours in the file are placeholders, not a benchmark. Repair three real procedures, measure the time, and use your own numbers.

## Part 4 (73 words, about 0.5 min)

### Close

**ADA:** One last idea. Move groups, not single databases. If orders and finance call each other all day, they travel together.

And that invented team? They got the right access, ran the count again, and compared it with what the database administrator sees. Now every count carries the name of the login that made it.

Count first. Then choose the cloud.

**NARRATION:** This is general information, not advice. Test every script on a copy first.
