# Cut EAM and CAFM Running Costs Without Cutting Safety: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1605. Estimated runtime at 150 wpm: 10:42 plus a 20 s end card.

## Part 1 (126 words, about 0.8 min)

### Hook

**NARRATION:** It's Sunday, three in the morning. In a data centre somewhere, a test system is wide awake.

It's ready. It's fast. It's waiting for a tester. The testers are asleep, and they'll be back on Monday, after breakfast.

The meter is running.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The organisations, the prices and the savings in this film are invented.

After go-live, something funny happens to the monthly bill. It becomes normal. Nobody questions it, and yet many parts of it were sized for the project, not for daily life.

So let's walk through the house, and switch off some lights. But first, we'll put a label on the ones that nobody may touch.

## Part 2 (233 words, about 1.6 min)

### The fence comes first

**ADA:** Before you collect ideas, draw a fence. Write down what's protected, and agree on it, before anybody says the word "saving".

Inside the fence, you put alarms and emergency calls. Maintenance that the law requires, and its records. Permits and isolations. Backups, and the tests that prove you can restore them. And disaster recovery. Those change only with formal approval.

Outside the fence, you can look around. Test systems that do nothing. Servers that are too big. Extra copies of data. Reports that nobody reads. Interfaces that nobody owns.

**CHALLENGER:** Our list says that this alert is unused. Can't we simply remove it?

**ADA:** Not because a list says so. If a report, an alert, a schedule or an interface touches gas, electricity, lifts, fire, water hygiene or work at height, a competent person decides. The label "unused" never replaces that decision. A low cost figure doesn't, and a high one doesn't either.

In Great Britain, the Health and Safety Executive publishes guidance on maintaining and inspecting work equipment. The links are in the article.

### Start with what you can undo

**ADA:** Then give every idea two things. A risk, and a person who approves it.

And begin with the actions that you can reverse. If you stop a server and you were wrong, you can usually start it again quickly. If you delete a backup and you were wrong, you can't bring it back. You just have a very quiet meeting.

## Part 3 (250 words, about 1.7 min)

### A week has one hundred and sixty-eight hours

**ADA:** Now, back to our sleepless test system.

A week has one hundred and sixty-eight hours. Your testers need the system for twelve hours a day, on five days. That's sixty. For the other one hundred and eight hours, it costs money and helps nobody. That's sixty-four percent of the week.

So give each test system four things. An owner, a purpose, a timetable and an end date. If it has no purpose, it can go, once its owner has approved that.

**CHALLENGER:** What if somebody wants to test on a Saturday?

**ADA:** Then let them start it themselves. And keep the system on when there's a good reason. A rehearsal for an upgrade, a month-end test, or a team in another time zone.

There are two traps. Security updates and backups need to run while the system is on, or they may be missed. And check that a stop really ends the charge. If you only shut down the computer from the inside, that may not be enough. Storage usually still costs money, too.

Before you delete an old project system, keep its configuration, its scripts and its test results. And ask the project owner, because lost test evidence is hard to explain.

You may also hear about autoscaling, where capacity is added and removed by itself. It's good for parts that share the load well. But don't assume that every product supports it. For Maximo Manage, our article on sizing advises a fixed size, until you've confirmed it for your release.

## Part 4 (233 words, about 1.6 min)

### One database becomes forty-five terabytes

**ADA:** The next room in the house is storage. Many teams start with the attachments, because they grow every day. Photos, certificates, manuals.

But look at the copies first. Here's an invented database of half a terabyte. That's not very big. Every day, somebody takes a full copy, and keeps it for ninety days. Without compression, that's forty-five terabytes, and you pay for them every month.

If you keep thirty daily copies and twelve monthly ones, it's twenty-one.

**CHALLENGER:** So we delete half of the backups and we're heroes?

**ADA:** Please don't. Never delete copies only to meet a budget. First, agree with the business on three questions. How far back do you have to restore? Which records do you have to keep, and for how long? And could an attacker delete the copies, too?

The UK's National Cyber Security Centre publishes principles for backups that resist ransomware. And test a restore before you shorten anything.

### Then the attachments

**ADA:** With attachments, use simple rules, by age and by type. Limit the size of photos in the mobile app, if your product allows it. Move the files of closed work to cheaper storage after an agreed time.

But check what it costs to read from that cheaper level, or to delete early. And keep safety documents and drawings quick to open. When the plant room is flooding, nobody wants to read "your file will be available in a few hours".

## Part 5 (262 words, about 1.7 min)

### The report with no reader

**ADA:** Now, the reports. An invented team sent one hundred and eighty scheduled reports. The logs said that one hundred and ten of them hadn't been opened for ninety days.

How does that happen? Somebody asks for a report, and it's added. Then that person leaves, and it's never removed. So every morning, a report arrives faithfully in the mailbox of a person who now works somewhere else.

And it isn't free. It uses the database at night. Somebody has to test it at every upgrade. And it may send personal data to an old address.

So did they delete all one hundred and ten? No. They gave each owner thirty days to answer. And two of the reports turned out to be yearly legal reports. Of course nobody had opened them for ninety days. They're yearly.

Those two stayed. The other hundred and eight were paused. The team kept the definitions for a year, and then removed them.

So pause first, wait for a full cycle, and then retire. And ask people as well, because an email log may not show whether somebody read the attachment.

### Interfaces are not light switches

**CHALLENGER:** Can't we just switch an old interface off and see who complains?

**ADA:** Never do that. The complaint may be a missing payment. Or a missing safety job. And an interface that looks silent may simply run once a year.

Find its two owners first, one on each side. Write down its purpose, its support cost and the date of its last message. If you can't find the owners, that's your first job, not switching it off.

## Part 6 (372 words, about 2.5 min)

### A smaller coat

**ADA:** Then there's the big server. The project team chose it before anyone knew the real load. Now you can measure.

But wait until you've seen a month end, a busy season and the largest batch job. An average hides the peak, and people only remember the peak.

Then test the smaller size with the same load. Change it in a quiet week, one size at a time. Watch it for a full month, and go back at once if users have to wait longer. Look at the memory and the speed of the disks as well, not only at the processor.

And your standby system still has to carry the full load. Otherwise, your recovery plan is a very nice document.

Only when you've found the right size, commit to one year or three years for a discount.

### What it's worth

**ADA:** So what does it bring? Our invented organisation has three test systems. Each costs a little over eighteen thousand pounds a year, if it never sleeps. That's without the storage.

Two of them go on a sixty-hour week. The third is deleted. Together, that saves about forty-two thousand pounds. The smaller server brings nine thousand. Two retired interfaces, six thousand. Fewer backup copies, a little over four thousand.

And moving the attachments, which was the first idea in the meeting? Three hundred and ninety-six pounds.

The total is sixty-one thousand, eight hundred pounds a year. The work costs ten thousand, so it pays for itself in about two months. Add a review of two thousand every year, and the first year brings forty-nine thousand, eight hundred. That assumes that every saving starts on the first day, so real life will give you less.

And notice that the reports aren't in that sum. They save people's time, and they make upgrades easier. They don't make the invoice smaller. So keep the two apart in your business case.

### When you've gone too far

**ADA:** You'll see it if you cut too deep. Month end gets slower. A restore test is postponed, because there's no system for it. Testers ask for access to production, because their own system is off. Or somebody switches off alerts to save on log storage.

If you see one of these, reverse the last change, and look again.

## Part 7 (129 words, about 0.9 min)

### One list this week

**ADA:** Here's one small thing for this week. Make a list of your environments. Next to each one, write an owner, a purpose and an end date.

The lines with three empty boxes will tell you where to begin.

### Close

**ADA:** The article is on the SCAITECHS website, with the table of actions, the approvers and the full calculation.

And when you've saved something, spend a part of it on what protects you. A restore test, for example, or the next rehearsal.

Our test system, by the way, now has a timetable. It's Sunday, three in the morning, and it's asleep. Like its testers.

**NARRATION:** Thanks for watching. The organisations and all the figures were invented. Check your own prices and contracts, and let a competent person decide on anything that touches safety.
