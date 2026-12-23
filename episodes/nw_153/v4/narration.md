# Maximo Application Suite 9.2 on OpenShift With DB2: Decide, Avoid, Check: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1710. Estimated runtime at 150 wpm: 11:24 plus a 20 s end card.

## Part 1 (149 words, about 1.0 min)

### Hook

**NARRATION:** The database team is very pleased. They've just tested the big failure. The main DB2 database went down, and the second one took over, in less than two minutes.

Then the phone rings. And it rings again.

"Hello. We can't get into Maximo."

And so on, for forty minutes.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. That team is invented, and so are the other stories today and their numbers.

The database did exactly what it promised. It had moved. But nobody had told Maximo the new address.

That's what this film is about. You're moving from Maximo 7.6 to Maximo Application Suite 9.2, on Red Hat OpenShift, with DB2, on Azure or on AWS. We'll look at the choices that you can't change later, the defaults that cause trouble, and what to test before you go live.

## Part 2 (300 words, about 2.0 min)

### The same furniture, a new house

**MARK:** Let's start with the good news. Your business data comes with you. Maximo Manage upgrades the existing database.

Almost everything around it is new. The WebSphere servers are gone, and small units called pods run on OpenShift. The occasional fix pack becomes a regular catalogue, with a date on it. And your custom code has to be built and tested again, because Manage 9.2 runs on Java 25.

And there's a reason to hurry a little. Standard support for Maximo 7.6.1.x ended on the thirtieth of September 2025.

**CHALLENGER:** So the big risk is OpenShift. My team has never touched it.

**MARK:** It's a risk, but not the first one. The customisations and the integrations are bigger.

For a middle-sized organisation with moderate customisation, the article plans five to eight months. You build the platform, you rehearse the upgrade at least twice, on a full copy, and then you switch. With a way back.

### The road, and the door that closes

**MARK:** The road is short, if you start in the right place. IBM's migration guide names three starting levels: Maximo 7.6.0.10, 7.6.1.2 and 7.6.1.3. But that guide was written for version 8 of the suite. So for 9.2, confirm your level with IBM. And if you're on an earlier level of 7.6.1, go to one of those last two first.

And the database stays the same kind. DB2 to DB2, ORACLE to ORACLE, SQL SERVER to SQL SERVER. If you want to change from ORACLE to DB2, that's a separate project. Before, or after. Not in the same step.

Then there's one moment to remember. It's called activation. It upgrades the structure of the database, and it's one way.

So always do it on a restored copy first. Keep the original backup. And keep the encryption keys from Maximo 7.6, because without them, Manage can't read the encrypted data.

## Part 3 (243 words, about 1.6 min)

### Don't touch the pod

**MARK:** Now, one idea that explains almost everything on OpenShift.

In the old world, you walked up to a server, and you changed a setting. In the new one, there's a piece of software called an operator. It has a document that describes what you want. And all day long, it compares that document with what's really running.

So if you change a pod by hand, the operator notices. "That's not in my document," it says. And it puts everything back.

It's like a hotel room. You can move the chair. Tomorrow, it's back where it was.

So change the document. In OpenShift, it's called a custom resource. Change it there, and it lasts.

### The Tuesday surprise

**MARK:** Versions work in the same spirit. You choose a dated catalogue. That's a list of versions that IBM tested together.

Here's another invented story. At twenty past eleven on a Tuesday, production moved to a newer level. Everybody was logged out, in the middle of their work. Why? A scheduled script took the newest catalogue, and gave it to every environment. Nobody had chosen that date.

So give each environment its own fixed date. And the date for production changes only when the same catalogue has passed in test, and somebody has approved the change.

**CHALLENGER:** Then I'll set the operator updates to manual approval. That's safer.

**MARK:** It sounds safer. But IBM strongly discourages it, and its automation supports only automatic approval. Leave it on automatic. Your control is the date.

## Part 4 (432 words, about 2.9 min)

### A home for DB2

**MARK:** So where should DB2 live? There are three possible homes.

It can live inside the cluster. That's IBM's standard pattern, and the operator patches it. The article calls it the best choice for a new estate.

It can live outside, on virtual machines. That suits large databases, and teams with strong database administrators. It stays alive even if you rebuild the whole cluster. But you patch it yourselves.

Or a managed service. And here, be careful. Amazon has RDS for DB2, but the article found no confirmation from IBM that Manage supports it. And on Azure, there's no DB2 that Microsoft manages for you. So until IBM confirms it, plan for one of the first two.

If it's in the cluster, there are two kinds of DB2 resource, and the article names them. Choose the newer one. The older one is deprecated, but the automation still picks it by default. So change that on the first day, because moving later is a migration.

And check the DB2 licence before you build. A new DB2 12 without its licence file runs as a trial, for thirty days. And without that file, an upgrade from version 11 to 12 fails.

### Shelves you can't move

**MARK:** Next, the storage. This is where the defaults hurt.

The installation gives you small volumes. About fifty gigabytes for the data, and thirty for the archived logs. That's fine for a quick try. It isn't a production system.

In one invented rehearsal, the upgrade ran for five hours, and then it stopped. It was two in the morning. The archived logs had filled a volume that nobody had made bigger. So measure the peak in your rehearsal, add fifty per cent, and set an alarm at seventy.

And there are two kinds of volume. Some can be used by one machine only. Others can be shared by many. You can't change that later without building the volume again.

That's how some attachments disappeared, in another of our stories. With one user pod, everything worked. They went up to three pods, and two of them couldn't start, because the volume belonged to one machine.

### The disk in the other zone

**MARK:** One more trap. A zone is one or more separate data centres in a cloud region.

Imagine that the DB2 disk is in zone one. You update the machines on a Saturday. Everything comes back, except DB2. Because now, the only machine for DB2 is in zone two. And the disk can't follow it.

So have a machine for DB2 in every zone where it may have to start. And before each change, check that there's one next to the disk.

## Part 5 (255 words, about 1.7 min)

### The spare that nobody tried

**MARK:** So now let's go back to our database team.

DB2 can keep a second database up to date. The main one sends its log to a standby. It's called HADR.

You can put the standby in another zone, and then you survive the loss of a zone. Or in another region, and then you survive the loss of a region, but you may lose seconds or minutes of work. If DB2 runs with the stand-alone operator in the cluster, confirm with IBM that this is supported for your release.

But it protects DB2 only. The suite has other parts. There's another database, called MongoDB. There are the licences, the attachments and the keys. Each one needs its own plan, and its own backup, outside the cluster.

And Manage must find the new database. So give it one stable name that always leads to the current one. That's what our team didn't have. Two minutes for DB2, forty for the people.

**CHALLENGER:** Our standby dashboard has been green for six months.

**MARK:** So was the one in our last story. Every night, a job loaded some data without writing it to the log. And what isn't in the log never reaches the standby. Three areas of the database couldn't be used, and they found out in the yearly exercise.

There's a setting that blocks those loads. The article names it. Switch it on, but find the jobs that load data in that way first, because they'll have to be rewritten. And still look at the standby every month.

## Part 6 (168 words, about 1.1 min)

### Do it twice, with a clock

**MARK:** And finally, rehearse. At least two times, and time every step.

Here's an illustration. In the first rehearsal, the database upgrade took nine hours. In the second one, six. Copying the attachments took thirty hours the first time. The second time, two. Because by then, most of them were already there, and only the changes had to move.

And during those rehearsals, don't just check that people can sign in. Let them work. Test the integrations and every report. Then take a machine away while everybody's busy. And agree beforehand what makes you stop.

**CHALLENGER:** Is there anything we should still ask IBM?

**MARK:** Yes, and the article keeps a list. The exact levels of OpenShift, DB2 and MongoDB for your own patch. Your support for a standby in the cluster. Whether your licence lets you read from it. And if you're already on 9.1, look at one setting called routing mode before you upgrade. With the wrong value, the home page can become unreachable. IBM has published the details.

## Part 7 (163 words, about 1.1 min)

### This week

**MARK:** Here's one small thing to do this week.

Take a sheet of paper, and write down three things. Your exact Maximo level. The kind of database, and its size today. And the place where your encryption keys are kept, with the name of a person who can really open it.

If you can fill in all three, you've started. If the third line stays empty, you've found something more important than OpenShift.

### Close

**MARK:** The article is on the SCAITECHS website. It's a long one, with the storage tables, the sizes, the risks and the checklist to sign.

And our database team? They gave the database one name that never changes. Then they did the test again, but this time with real users connected. The phone rang once. Somebody wanted to know when the test would start.

**NARRATION:** Thanks for watching. The stories and their figures were invented. Confirm every version, every size and every support question with IBM, for your own release, before you build.
