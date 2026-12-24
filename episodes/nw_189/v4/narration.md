# Test an Escalation Condition in SQL Before You Activate It: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 397. Estimated runtime at 150 wpm: 2:39 plus a 20 s end card.

## Part 1 (114 words, about 0.8 min)

### Hook

**NARRATION:** You switch on one small automatic reminder, and you go for a coffee. When you come back, the system has sent hundreds of emails, and some of them are about jobs from months ago.

**MARK:** I'm Mark, an AI-generated presenter. The coffee story is invented. SCAITECHS is independent, and isn't affiliated with IBM.

Here's the message. In IBM Maximo, count the records before you activate an escalation.

### Why it happens

**MARK:** An escalation is a scheduled check. Maximo looks for every record that meets a condition, and then it acts, for example with an email.

The condition can look perfect on the screen. But the first run also picks up old records that have met the condition for months.

## Part 2 (283 words, about 1.9 min)

### Four steps

**MARK:** So here are four steps to take, on a test system with a recent copy of your data.

Number one. Read the saved condition of the escalation. The condition is SQL, and a short query can show you the exact text.

Number two. Count the records that match the condition. If the condition contains a variable, such as the current user, give the variable a real value first.

Number three. Add the time rule from the escalation point, for example a target date that's already in the past. With the time rule added, the count gives you a good estimate of the first run.

Number four. Compare the count with what your team expects. If the count is as expected, you can activate the escalation. If the count is far too high, don't activate the escalation yet. Tighten the condition, for example to records created after an agreed date, or clear the backlog first.

### Two surprises

**MARK:** Two details can still surprise you.

A condition that's fast on a small test database can be slow on full data. If the condition uses a column without an index, check the query plan.

And look at the Repeat setting. Unless Repeat is selected, Maximo doesn't pick up the processed records again, so later runs can touch fewer records.

### Close

**MARK:** After the first scheduled run, compare your count with the records that the escalation really acted on. A large gap usually means that the escalation point adds a condition that your query didn't include.

The three queries are in the article on the SCAITECHS website. Keep your counts with the change record.

Count first, activate second.

**NARRATION:** This is general information, not advice. Test every query on a non-production system first.
