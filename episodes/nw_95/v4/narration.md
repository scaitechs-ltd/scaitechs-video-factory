# Ready for Maximo Application Suite 9 in Five Steps: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1467. Estimated runtime at 150 wpm: 9:47 plus a 20 s end card.

## Part 1 (127 words, about 0.8 min)

### Hook

**NARRATION:** Somebody in a meeting asks when the new Maximo will be ready. Everybody looks at the project manager. The project manager looks at the calendar, and says, "September."

September is a lovely month. But nobody in the room knows how many custom classes there are, how long the database takes to convert, or who owns the interface to the finance system.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The meeting is invented, but I suspect you've been in it.

Before you promise a month, there are five checks. Four of them need nothing new. You can do them on the Maximo 7.6 that you have today. The fifth one proves whether the other four were right.

## Part 2 (286 words, about 1.9 min)

### The furniture stays, the building changes

**MARK:** First, why isn't this just a new version?

Because your data stays, and almost everything around it changes. The business tables keep their names and their keys. That's the good news.

But the WebSphere servers become containers, on Red Hat OpenShift. Your users are managed in the suite. The old user licences become AppPoints. And your custom code moves into a different kind of package.

If a team treats that as a version change, it usually finds the gaps during user testing. That's when they cost the most to repair.

So let's find them now.

### Step one: what makes you different?

**MARK:** Step one. List everything that makes your system different from the one that IBM delivers.

A first list comes straight from the database. The article has four short queries. They look for custom classes on objects, on fields and on scheduled tasks, and they count your automation scripts. Read the result yourself, because some add-ons use unusual names too.

Then add what the queries can't show. Changed screens, launch points, escalations and workflows. Automation scripts usually move as they are. But review any script that uses Java classes, writes files or calls an outside service.

And give every item one of three answers. Keep it, and test it on the new Java. Replace it with configuration or a script. Or retire it.

**CHALLENGER:** Most of it was written fifteen years ago. We're afraid to touch it.

**MARK:** Then look at it with that in mind. Back then, scripting was weaker, so people often wrote Java because they had to. You may not have to. And there won't be a cheaper moment to let it go.

At the end of step one, you have a register. Every item has an owner, and a decision.

## Part 3 (203 words, about 1.4 min)

### Step two: the database

**MARK:** Step two is the database. When you activate Manage, it converts your database, table by table. So a healthy database gives you a smooth weekend. And an unhealthy one gives you a long Sunday.

You want three things. Clean, supported, and small.

Clean means that you run the Integrity Checker, in report mode, and clear its errors. And that no configuration changes are waiting to be applied.

Supported means that your type and version of database is right for the exact release that you're going to. Manage works with DB2, ORACLE and SQL SERVER, but the versions change from release to release. IBM has a compatibility report. Use it, and don't rely on what was true last year.

And small. Large tables of old transactions make the conversion slower. If your retention policy allows it, archive or purge before you move. You save that time in the real upgrade, and in every rehearsal.

### And the attachments

**MARK:** Don't forget the attachments. If they sit on a Windows share or on a local disk, they need a new home. That's a decision, not a detail.

And one thing to keep out of this weekend. Moving from ORACLE to DB2 is a separate project. Before or after. Not during.

## Part 4 (258 words, about 1.7 min)

### Step three: the edges

**MARK:** Step three is where most surprises come from. The edges. Everything that connects Maximo to something that you don't control.

Write one line for each integration. Which direction it goes. What it carries. How it connects, how it signs in, when it runs, and how much it moves. One line. It sounds too simple, and it's enough to plan the build, the tests and the order of the cutover.

And something nice happens. You often find interfaces that nobody uses any more.

Then look for the ones that will have to change. An interface that drops a file on a local disk needs a new design. A program that signs in with a Maximo user and a password should move to an API key. And because the calls now leave from a different place in the network, your partners have to change their firewalls and certificates.

**CHALLENGER:** That's their job, not ours.

**MARK:** It is their job. But it's your go-live. Tell them early, because their change request may take longer than your whole test.

### Reports and mobile

**MARK:** Reports are part of this step. If the logic is in one SQL query, the report usually moves with little change. If it's in scripts or in custom Java, it may need work.

And if IBM or a partner is going to host the system, look at every extract that connects directly to the database. That door may be closed.

One more. If your technicians use the old Anywhere apps, Maximo Mobile isn't an upgrade of them. It's a new deployment, with its own plan.

## Part 5 (223 words, about 1.5 min)

### Step four: other people's decisions

**MARK:** Step four is different, because you can't do it alone. These decisions belong to other teams, and if they arrive late, they stop you.

Where will it run? On an OpenShift that you look after, with a managed service, or as a service from IBM? That decides who repairs what, at night. And it decides whether you can still reach the database with your own SQL.

Who signs in, and how? Users now sign in to the suite. And the way that user records move between the suite and Manage has changed from release to release. So check it for your exact version.

How many licence points do you need? Count people by what they really do, and not by the old list of names.

Do your add-ons have a supported version? Ask for each one.

And how many environments do you want? Each needs its own workspace and its own database, and somebody has to own it.

### Who should be in the room?

**MARK:** So you need names. The Maximo administrator, and the database administrator. The owner of each connected system. The people who run the platform. The person who manages the licences. And the business owners, because they'll run the tests.

Ask for their time at the start. The assessment is short, but it needs an hour here and a morning there, from a lot of busy people.

## Part 6 (236 words, about 1.6 min)

### Step five: with a clock

**MARK:** Step five is the one that proves the rest. A rehearsal, on a copy of production, at full size. And with a clock running.

Restore the copy. Activate Manage against it. Let it convert the database, which is often the longest part. Then test it, compare it with the old one, and write down every time.

You want three kinds of proof. Do the important processes work? Do the integrations answer? And is the data the same? Rows, open work, the next due dates for maintenance, stock values and open orders.

Then practise going back. How long does a restore take? Which interfaces do you have to stop first? And at what point does going back cost more than fixing the problem? Agree on that point now, while everybody's friendly.

**CHALLENGER:** What if the first rehearsal is a disaster?

**MARK:** Then it was worth every hour. You wanted to find that out in a test, and not in front of eight hundred users. Correct it, and rehearse again, until the times and the results are good enough.

### Five short documents

**MARK:** When you've finished, you have five short documents. The register of customisations. The database report. The list of integrations and reports. The decisions about platform and licences. And a runbook, with real times in it.

They're not there to impress anybody. They're there so that when somebody asks, "When?", you can answer with something better than a month that sounds nice.

## Part 7 (134 words, about 0.9 min)

### Where to start on Monday

**MARK:** If you want to begin on Monday, begin with the queries. You don't need a budget, or a new server. Ask your administrator to run them on a copy, and count the lines.

At the same time, start the Integrity Checker, in report mode.

When both have finished, you'll have two numbers. How much custom code you have, and how many errors are in your database. Take those into the next meeting, before anybody says "September".

### Close

**MARK:** The article is on the SCAITECHS website, with the queries, the five steps, and the list of people that you need.

And perhaps it will be September. But this time, it'll be a September that somebody measured.

**NARRATION:** Thanks for watching. The meeting and its numbers were invented. Supported versions change, so check IBM's documentation for your exact release.
