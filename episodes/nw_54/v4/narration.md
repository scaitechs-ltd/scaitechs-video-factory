# What Is New in Maximo Manage 9.2: Tickets, Alerts and Calibration: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1456. Estimated runtime at 150 wpm: 9:42 plus a 20 s end card.

## Part 1 (93 words, about 0.6 min)

### Hook

**NARRATION:** A technician records a failed calibration. Somebody opens the data sheet again later, and it says pass.

Nobody repaired anything. The software changed the word.

That was a real fault in Maximo Manage, and IBM lists the correction in a patch dated the eighteenth of September 2026.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll see three changes in Maximo Manage nine point two: tickets, alerts and calibration. More usefully, you'll learn how to test each one before somebody relies on it.

## Part 2 (313 words, about 2.1 min)

### How sure are we?

**MARK:** Maximo Manage is the maintenance application inside Maximo Application Suite. Version nine point two came out on the twenty-fifth of June 2026.

First, a confession about the evidence. On the twenty-second of December 2026, we couldn't open IBM's own page on what's new in this version.

So I'll tell you where each claim comes from: IBM, a post on the IBM Community, or an independent blog called The Maximo Guys. If it's the blog, check it with IBM before you plan around it.

### One list for every ticket

**MARK:** Start with the service desk. A Community post, based on a test system, describes one application called Tickets.

Service requests, incidents and problems appear together, with saved views, filters, bulk actions and a search for similar tickets.

One detail will catch your integrations. The same number can exist in each class. Ticket one thousand and one can be a request, an incident and a problem, all at once.

So always name a ticket by its class and its number. Otherwise two people can have a very polite argument about two different tickets.

### A condition, before it is work

**MARK:** The same post describes Alerts, a new record in the Service Desk module.

An alert says that something about an asset or a location needs attention. A reading is out of range, for example. It doesn't create a work order by itself, and you can stop alerts during start-up, shutdown or maintenance.

Alerts can also arrive from Maximo Monitor, the part of the suite that watches sensor data. IBM's own lab shows two new alert types that can do this.

One fires when a condition happens several times in a period. The other fires when a device goes silent. In a plant, silence isn't always good news.

**CHALLENGER:** So the alert decides that we need a repair?

**MARK:** No. With the separate Maximo AI Service, an alert can show a likely cause and suggest an action. A person still decides.

## Part 3 (204 words, about 1.4 min)

### Who watches the watchman?

**MARK:** Now calibration. You check an instrument by comparing it with a better one. The better one is called the standard.

If the standard isn't accurate enough, the result means very little. It's like checking your watch against a clock that stopped at lunch.

According to the independent blog, nine point two checks the standard when you choose a rotating asset for that job on the work order. The check can warn the user, or stop the user.

The blog also describes a box that bypasses the check for one asset or one standard. And an organisation can allow people to remove tool records from a calibration that's already complete.

Both are useful. Both are also exactly what an auditor will ask about. Decide who may use them, and review their use.

### Patch first

**MARK:** Before you test calibration on a phone, install a recent patch.

Patch nine point two point three corrects the fault from the opening, where fail became pass after a save or a reopen. It also corrects the Calibration Due report, but you must import that report again by hand.

Patches are cumulative, so a later one includes the earlier fixes. IBM released nine point two point seven on the ninth of December 2026.

## Part 4 (321 words, about 2.1 min)

### A gauge you can test tomorrow

**MARK:** Here's one worked example, and it's invented. A pressure gauge reads from zero to ten bar. Its tolerance, the error we accept, is one per cent of that range. So it may be wrong by zero point one bar, up or down.

The technician records two sets of readings. As found means before any adjustment. As left means afterwards.

As found, the gauge is fine at zero, at two and a half, and at five bar.

At seven and a half, it reads seven point six two. That's zero point one two too high. Fail.

At ten, it reads ten point one four. Fail again.

The technician adjusts it. As left, the biggest error is zero point zero four, and all five points pass.

**CHALLENGER:** It passes now. Why keep the bad news?

**MARK:** Because of yesterday. If the gauge was wrong when you found it, somebody must ask what it measured since the last good check.

In our invented case, a tester typed only the as left readings. The work order closed with a pass, and the two failures disappeared from the conversation.

The script had checked that the screen accepts numbers. It hadn't checked that a failure leads to a question.

So enter the same five points in your old release and in nine point two. The results should match at every point.

Then try a reading exactly on the limit: five point one at five bar. Rounding errors like to live there.

Next, choose a standard that's clearly too weak, and see whether the system warns you, stops you, or says nothing.

Finally, repeat the test on a mobile device with no connection. Save the sheet, close it, open it again. A failure must stay a failure.

And remember who's in charge. The software calculates. A competent person sets the tolerance and the interval, and decides what happens after a failed check. That matters most when the instrument protects people.

## Part 5 (193 words, about 1.3 min)

### Four things called an alert

**MARK:** Back to alerts, because the word itself is a trap. People use it for four different things.

An escalation, where a scheduled rule finds a late record. A workflow notice, where a task waits for a person. A Monitor alert, where a rule on sensor data fires. And now the Manage alert, the new record.

Each has a different owner and a different test. So never write "test the alert" in a plan. Write "test the escalation notice on late service requests". It's longer. It also means something.

### Count the messages

**MARK:** Then count what you already send. Imagine a desk with sixty late requests in a week.

An escalation writes to the owner. A workflow writes to the supervisor. An old report writes to a shared mailbox. That's a hundred and eighty messages.

Add the shiny new alert, and it's two hundred and forty. Still sixty late requests.

So make a rule: a new alert replaces an old one, or it doesn't go live.

And in any copy of production, point the mail server setting at a test mailbox before the scheduled tasks start. Otherwise your test system will write to real people, with great confidence.

## Part 6 (208 words, about 1.4 min)

### Find the changes nobody announced

**MARK:** No blog knows your configuration. Your own database does.

Maximo keeps a row for every field, and a row for every action that a security group can receive. Export both lists from the old release. Export them again from an upgraded copy. Compare.

The differences become your test list, once a person has matched them with IBM's notes. The article has the read-only queries and a free script that does the comparison.

**CHALLENGER:** Can't we compare with an empty demonstration system?

**MARK:** You can, and every field that you added yourself will look as if it had been removed. Use an upgraded copy of your own data.

The method also has a blind spot. It finds fields, actions and applications. It doesn't find a new screen layout, or a change in behaviour. So you still read IBM's notes.

Then look at security. If someone can suddenly do more than they could yesterday, that's an audit finding, even if they never press the button.

### Use, switch off, or wait

**MARK:** Give every change one of three decisions. Use it now, if it removes a step or a risk, real users tested it, and somebody owns it.

Switch it off, if it repeats something you already have. Or decide later, with a date, if a fact is missing.

## Part 7 (124 words, about 0.8 min)

### Tomorrow morning

**MARK:** So, tomorrow morning, three small jobs.

Find out which patch your test system runs.

Count your tickets by class and by status, and keep the result. After the upgrade, the numbers should match. If they don't, find out why before anyone tests a screen.

And list your active escalations. For each one, ask who receives it, and what that person does next. If the answer is "nothing", you've found a candidate to switch off, in a test system first, because an escalation can also change records.

The article on the Sky Tecks website has the queries, the calibration table and a test register in Excel.

**NARRATION:** Thanks for watching. A good system remembers the failure as well as the repair. Make sure that yours does.
