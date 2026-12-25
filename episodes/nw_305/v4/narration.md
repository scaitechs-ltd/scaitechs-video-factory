# A Maximo Reporting Copy You Can Trust: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 549. Estimated runtime at 150 wpm: 3:40 plus a 20 s end card.

## Part 1 (87 words, about 0.6 min)

### Hook

**NARRATION:** It's Friday, and a server fails. By the evening, all the data is back. Everyone breathes out. Then somebody opens the dashboard tool, and thirty-four dashboards are gone.

**ADA:** I'm Ada, an AI-generated presenter. That Friday is an invented example. SCAITECHS is independent, and isn't affiliated with IBM or the other vendors named here.

Here's the message. A small nightly copy of your Maximo data can feed every dashboard. But you can trust it only if you check it every day, and back up two things, not one.

## Part 2 (218 words, about 1.5 min)

### Licence first

**ADA:** Before you copy anything, settle the licence. For Maximo 7.6, get a written answer from IBM first. For Maximo Application Suite 9.1, IBM's guide describes a reporting copy without entitlement, but still confirm it. For 9.2, check its own guide.

### One direction

**ADA:** The design is simple. An account that can only read takes a few fields from Maximo. A nightly job loads them into PostgreSQL. The dashboard tool reads only that copy. Data moves one way, and nothing flows back.

Leave out names, phone numbers and free text, unless a reader really needs them.

### Four details

**ADA:** Now, four details help your numbers to match.

One. Work order numbers can repeat between sites. So the key must be the site and the number together. With the number alone, you lose rows.

Two. Tasks are stored as rows as well. If you don't filter them out, you count the steps of a job as jobs.

Three. Statuses can have synonyms. Your site may have its own words for "in progress". So copy the status list too, and let your reports use Maximo's internal value.

Four. Records can disappear from Maximo. So each night, also bring the list of all keys, and mark the rows that are gone. If that list is suddenly shorter than usual, stop the job. The network may have failed halfway.

## Part 3 (244 words, about 1.6 min)

### Prove the numbers

**ADA:** Every morning, compare Maximo with the copy. Take the same moment, and count the rows for each site and each status. If the open jobs don't match, don't refresh the dashboards. And show the time of the data on every page.

### One site for each reader

**ADA:** Next, who sees what? Maximo's security doesn't travel with the data. Some tools have rules for each site, and some keep them for a paid edition. So check the edition and the version that you install. If there are no such rules, separate the data before it reaches the tool. A hidden filter isn't security.

### Two backups

**ADA:** And now, back to that Friday. The reporting tables can be loaded again from Maximo. Only the rows marked as gone can't. But the charts, the users and the rules live in the tool's own small database. Nobody had backed that up.

So back up both. Then restore them on another server, twice a year. A backup that nobody has restored is only a hope.

### Close

**ADA:** The code is in the article on the SCAITECHS website. We ran the PostgreSQL part with invented rows. We did not run the Maximo query on a Maximo system, so test it on a copy first.

And remember, no licence fee doesn't mean no cost. Servers, updates and people's time still need a budget, and a named owner.

One small copy, checked every morning, with two backups.

**NARRATION:** This is general information, not advice. Your own agreement with IBM decides what you may copy.
