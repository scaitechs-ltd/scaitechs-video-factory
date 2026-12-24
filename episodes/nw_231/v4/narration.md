# If Ransomware Stops Your EAM System: Work on Paper, Recover, Catch Up: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); IT = "I T"; EAM = "E A M"; ICO = "I C O"; GDPR = "G D P R"; UK = "U K"; DB2 = "D B two" (built in). Read at about 150 words a minute.

Spoken words: 1391. Estimated runtime at 150 wpm: 9:16 plus a 20 s end card.

## Part 1: Hook (85 words, about 0.6 min)

### Hook

**NARRATION:** After a ransomware attack, a restored maintenance system believes it's still last Sunday. Then it wakes up, sees a week of late work, and starts sending emails.

**ADA:** I'm Ada, an AI-generated presenter. This is general information, not advice, and the sources are in the article.

Today: what a maintenance team does when its system disappears for a week. You'll get a paper pack, a recovery order, and a way to bring back the missing records. Including the ones that most people forget were ever there.

## Part 2: Three jobs, one first hour (272 words, about 1.8 min)

### The question nobody planned for

**ADA:** Ransomware is harmful software that locks files and systems, so that criminals can demand money. Many attackers also copy data before they lock it.

Your IT recovery plan says how the servers come back. It rarely answers the supervisor who asks, on a Tuesday at a quarter past ten: which jobs must we do today, and where do I write them down?

The asset management system knew. It knew which safety check is due, who holds which permit, and which part is on the shelf. The pumps, the lifts and the boilers won't wait for it.

So plan three jobs, with three owners. IT and security contain and recover. The maintenance manager keeps safety work going on paper. And a data owner catches up afterwards.

### The first hour

**ADA:** In the first hour, one person leads the incident. Agree now who that is, and who may switch the maintenance system off.

The maintenance team's part is short. Don't restart, clean or reconnect anything. Call the incident lead by phone, not by email. Tell IT which interfaces and mobile devices are linked. Then open the paper pack, and note the time.

Watch the mobile devices. They may hold finished work that never reached the server. Nobody resets, updates or synchronises one until the incident lead agrees. It may be the only copy.

The law has a clock too. Under the UK GDPR, certain personal data breaches go to the regulator, the ICO, within seventy-two hours of becoming aware of them, where feasible. Losing access to personal data can also be a breach. Essential services have their own rules. Your data protection and legal advisers decide what applies.

## Part 3: The paper pack (285 words, about 1.9 min)

### What goes in the folder

**ADA:** Now the paper pack. One folder for each site, with five things inside.

The safety and legal checks due in the next fourteen days. The open urgent jobs. The critical assets, with their isolation points. The contacts, because email may be down. And blank job cards, already numbered.

A scheduled report can fill most of it. Renew the first two every week, and the assets and contacts every quarter.

Print it, or keep it on a device that isn't connected to the company network. If the pack lives only on a shared drive, the attack may lock it too. And keep the folder itself locked, because it holds names, phone numbers and sensitive places.

The article has a read-only query for the first list, written for Maximo on DB2. Work without a due date won't appear in it, so fix those records first. A planned job that isn't a work order yet is missing too. Add those dates from the maintenance plans.

### The number on the card

**ADA:** Why number the cards? Because each card needs a key that the system will never create by itself. P, North, one, for example. The parts, the hours, the photo and the invoice all hang on that number later.

Each card also needs the real start and finish time, and a name with a signature.

**CHALLENGER:** Surely permits can go on the same cards, just for a few days?

**ADA:** No. Work at height, electricity, gas, confined spaces and hot work need a permit system that a competent person has approved, on paper as well as on screen. The Health and Safety Executive in Great Britain publishes guidance on it. If you can't run the permit process safely, that competent person decides whether the work waits.

## Part 4: Recover in the right order (204 words, about 1.4 min)

### Not always the newest

**ADA:** IT leads the recovery. Your part is to say which system comes first, and what "ready" means.

The order goes like this. A clean platform with new passwords. A clean backup. The database. Then the application, started with its messages off. After that come the attachments, a test by real users, and the interfaces, one at a time.

The delicate step is the second. Attackers can sit in a network for days or weeks before they lock it, so the newest backup may hold their tools. The security team says which date is safe, and the business learns how much data that costs.

Ask one plain question today. Could a stolen administrator account delete every copy of our backup?

### In Maximo Application Suite

**ADA:** If you run Maximo Application Suite, IBM's backup guide for nine point one and nine point two, as we read it in December 2026, has limits to check. Without an upload to outside storage, the backup stays inside the cluster. Lose the cluster, and you may lose both. Databases outside the cluster need their own backup, and so do some of the applications.

The backup also contains passwords and keys. After an attack, treat them as known to the attacker, and plan to change them.

## Part 5: Quiet, please (104 words, about 0.7 min)

### The second flood

**ADA:** Now that Sunday problem.

In an invented case, a team restored its system and opened it at once. In twenty minutes it created three hundred planned work orders, and sent nine hundred emails. Half of those jobs were already done, on paper.

So before the first start, three things are off in the restored copy. Scheduled tasks and escalations. Outgoing email. And interfaces.

How you do that depends on your version. Agree it with your platform team or with IBM, and rehearse it. Write down the original settings first. Then switch each one on again, only after the records it needs are in place.

## Part 6: Two gaps (287 words, about 1.9 min)

### The one people forget

**ADA:** Here's the full sum, and it's invented too.

The last clean backup is from Sunday, two in the morning. The attack comes on Tuesday at ten. The system is back the following Monday.

How many records are missing? Most people count the paper. Forty cards on Tuesday, sixty a day from Wednesday to Friday, and twenty over the weekend. Two hundred and forty.

But there's another gap, before the attack. From Sunday to Tuesday morning the system was working, so nobody wrote anything on paper. Those records went into the system, and disappeared with the restore. Twenty on Sunday, a hundred and twenty on Monday, forty on Tuesday. A hundred and eighty more.

Look for them in the first two days, in confirmation emails, mobile devices, supplier messages, and the memory of the supervisors. Memory fades faster than paper.

### Forty-two hours

**ADA:** Together, that's four hundred and twenty records. At six minutes each, forty-two hours. Four people with three free hours a day need three and a half days.

So choose the order. Safety and legal checks first: sixty records, six hours, half a day for the team. Then jobs still open. Then jobs with parts or invoices. Then the rest.

**CHALLENGER:** If we're in a hurry, can't we just enter everything with today's date?

**ADA:** Then your history says that a whole week of safety checks happened on one Monday. Use the real dates. If the system doesn't allow it, put the real time in a separate field. Mark each record as downtime work, and keep the paper number.

Then two people count. Cards used, minus cards spoiled, equals records entered. If it doesn't, look for the missing number. And keep the signed paper as long as your retention rules say.

## Part 7: Tomorrow morning (154 words, about 1.0 min)

### Two hours, and close

**ADA:** Tomorrow morning, ask one question at one site. If the system is gone, where's the folder? If somebody opens a shared drive to look for it, you've learned something already.

Then plan a two-hour exercise on a normal weekday. Nobody switches anything off. Announce the scenario, call the incident lead by phone, choose the jobs of the day, and fill in five cards. Enter those five in a test system, with a watch. Then list the gaps, with an owner and a date for each.

Those five cards give you your own minutes for each record. Now you know how long your real catch-up takes, and it isn't a guess any more. Repeat it once a year.

The downtime pack in Excel, with the card, the log and the calculator, is with the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. When the screen goes dark, may the folder be easy to find.
