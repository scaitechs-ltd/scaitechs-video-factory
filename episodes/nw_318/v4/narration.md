# Free Tools to Migrate SQL SERVER, and a Four-Week Pilot: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 522. Estimated runtime at 150 wpm: 3:29 plus a 20 s end card.

## Part 1 (100 words, about 0.7 min)

### Hook

**NARRATION:** Imagine a walking guide that sends you over a bridge that closed last year. Some migration guides do the same. They still tell you to install tools that Microsoft has retired.

**ADA:** I'm Ada, an AI-generated presenter. The examples in this film are invented. SCAITECHS is independent, and isn't affiliated with Microsoft or the other vendors named here.

Here's the message. Check the date of your tools, and then test them in a small, honest pilot.

### Two retired tools

Data Migration Assistant was retired in July 2025. Azure Data Studio was retired in February 2026. Don't start a new project with either of them.

## Part 2 (207 words, about 1.4 min)

### What to use now

**ADA:** So what's current? We read the Microsoft pages on the 24th of December 2026. We didn't run these tools, so test them on a copy first.

To assess, look at SQL Server Management Studio 22. It's free, and it runs on Windows only. Add its migration part from the installer. The migration report judges homes in Azure only. For a virtual machine in another cloud, the same tool has an upgrade assessment.

To move data to Azure, there's Azure Database Migration Service. For Azure SQL Database it works offline only, so the downtime starts when the copy starts. And we didn't confirm its price.

To move whole databases to a virtual machine, in any cloud, a backup and a restore can be enough. But a backup carries the database, not the logins, the scheduled jobs or the linked servers. Plan those separately.

And take care. You can't restore a backup to an older version of SQL SERVER. If you upgrade during the move, prepare another way back.

Amazon and Google have migration tools too. We didn't confirm what's free there, or for how long.

One word about "free". A free tool still leaves a bill for the target, the storage, the network, and above all, people's time.

## Part 3 (149 words, about 1.0 min)

### Four weeks

**ADA:** Now the pilot. Choose a small group of databases that's real, but not critical. It should have at least one job, one link and one long procedure.

As an example plan, take four weeks. First, assess, and build the target. Next, move the data, and repair the code. Then compare the data and the speed. In the last week, rehearse the switch and the way back, and decide.

For the tests, SQL SERVER Developer editions are free, for development and test only. Never use them for production.

### Test the real size

But watch the size! An invented team copies a two gigabyte database in ten minutes, and everybody's happy. The real one has nine hundred gigabytes. The pilot tested the tool, but not the time. So copy one full-size backup too, and measure the speed.

Write down the length of the stop, the hours of repair, and the real cost from the bill.

## Part 4 (66 words, about 0.4 min)

### Close

**ADA:** At the end, one page is enough. Go. Go after repairs. Or choose another target. Then delete the test copies, because they hold real data.

The tools, the limits and the full pilot plan are in the article on the SCAITECHS website.

Use today's tools, and test at the real size.

**NARRATION:** This is general information, not advice. Check each tool's page and licence before you start.
