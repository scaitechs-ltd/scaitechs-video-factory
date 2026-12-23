# Integrations, Attachments and Sign-In After the Move from Maximo 7.6: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1519. Estimated runtime at 150 wpm: 10:08 plus a 20 s end card.

## Part 1 (139 words, about 0.9 min)

### Hook

**NARRATION:** The phone rings during a rehearsal. It's a supplier, and he's very happy.

He wants to say thank you for the orders. All of them. They arrived this morning, and his team is already packing.

Nobody in the room has ordered anything.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The supplier and the team are invented.

The test system was a copy of production. So it had production's addresses. And nobody had told it that it was only a copy.

When you move from Maximo 7.6 to Maximo Application Suite, people who've done it often say that integrations take the most time. More often than custom code. So today, let's look at everything that Maximo talks to, and at what happens to those conversations when Maximo moves house.

## Part 2 (280 words, about 1.9 min)

### The letters arrive, the postman doesn't

**MARK:** Here's why it's confusing. The definitions of your interfaces are in the database. Which data, which direction, which partner. And the database comes with you. So on the first day, you open the screen, and everything seems to be there.

**CHALLENGER:** Then we're nearly done, aren't we?

**MARK:** I'm afraid not. A definition isn't an interface. Around it, there were queues in WebSphere. There were files in a folder on a server. There were certificates. There was a known address that your partners trusted. And there was a machine that ran the scheduled jobs.

None of that moves by itself.

And there's something to confirm with IBM. Its migration guide says that migrating integration definitions isn't supported. The public material doesn't make clear what that covers. So ask what it means for your interfaces. And plan to validate every one of them again, and to rebuild some.

### Start with other people

**MARK:** So where do you begin? Not with technology. With other people's calendars.

Calls out of Maximo now leave from the OpenShift cluster, often from different addresses. Your partners have lists of the addresses they accept. Their firewalls have rules. And calls into Manage use new names.

Those changes belong to other teams, in other companies, and they need time. So ask as soon as you know the new names. A firewall request is a ten-minute job that takes three weeks. Those numbers are invented, by the way, but the waiting is real.

And write a catalogue. One line for each interface. Where it goes, how it signs in, when it runs, and who owns it. Then prove that each one works today, on 7.6. Otherwise you'll spend a week repairing something that was already broken.

## Part 3 (244 words, about 1.6 min)

### A new home for the queues

**MARK:** Many interfaces wait in a queue. In 7.6, the queue usually lived inside WebSphere. Manage doesn't support that any more, and IBM describes two replacements.

The first is a JMS server for Manage. It's the familiar kind of queue, in its own server bundle. You have to plan its size and its storage. The second is Apache Kafka, outside Manage.

**CHALLENGER:** Kafka is the modern one. Shouldn't we take that?

**MARK:** If you already run Kafka, and somebody in your company supports it, it's a good choice. If not, JMS is the smaller change. That's a rule of thumb from the article, and not a rule from IBM.

Because Kafka changes the work of your support team. In the old world, a message got stuck, and somebody opened WebSphere and deleted it. With Kafka, you can't delete a message from Manage. It stays until its time runs out. You deal with errors in another screen, called Message Reprocessing.

So write the new procedure, and rehearse it. The first stuck message always arrives on a Friday.

### Only one pair of hands

**MARK:** With either choice, decide where each scheduled job runs. Manage can run as several copies at the same time, and those copies are called pods. Make sure that each job runs once across all of them. And plan for the integration bundle in every environment. The article explains when IBM asks for it.

And in every copy of production, switch off outbound sending. Do it first, before any scheduled job starts.

## Part 4 (286 words, about 1.9 min)

### A key for every caller

**MARK:** Next, how do other systems prove who they are?

In 7.6, many of them used a Maximo user name and a password. IBM's guide lists that native login as not supported on Manage. Instead, you use an API key. It's a secret that belongs to one integration user, and that user has only the rights it needs.

**CHALLENGER:** Can't we make one key, and give it to everybody?

**MARK:** You can also have one front door key for the whole street. It's very convenient, until somebody loses it.

One caller, one user, one key. And the key lives in a secret store, not in a script or a shared document. If a partner has a problem, you cancel that key, and all the others keep working. And decide now who creates the keys, how often they change, and how you tell a partner. Practise it once before go-live.

There's one more point to confirm. No public statement was found on whether basic authentication for integrations is off by default in Manage 9.2. So check the 9.2 documentation, and test each caller early.

### Five things that don't come along

**MARK:** IBM's guide also lists features of 7.6 that Manage doesn't support. We've met two of them. The WebSphere queues, and the native login.

The third is remote Java calls. Those callers move to the REST interface.

The fourth is Maximo Archiving. So agree what you keep and what you delete, and do it before the upgrade. Deleting is final, so try it on a copy first, and have a backup that you can restore. It also makes the database conversion shorter.

And the fifth is changing the brand of your database during the upgrade. If you want that, make it a separate project, before or after.

## Part 5 (318 words, about 2.1 min)

### The pictures and the PDFs

**MARK:** Then there are the attachments. Photos, certificates, manuals.

In 7.6, they usually sit in a shared folder. Maximo doesn't hold the file. It holds the path to the file. And the pods can't see your old folder.

There are two routes. The first is a persistent volume. That's storage that's connected to the pods. You copy the files, and you keep the stored paths. The second is object storage, in the S3 style. For that, there's a conversion tool in Manage. Its exact name, its steps and the settings are to confirm in the 9.2 documentation.

But the interesting part comes before the copy. Look for records without a file. Look for files without a record. You'll find both, because people have been tidying up for years.

Solve those on 7.6, before the first rehearsal. Then, after each move, count the files by type and by owner, and open a few with your own eyes. A count tells you that something is there. Only a person can tell you that it's the right drawing, and that it opens.

### Signing in

**MARK:** People sign in differently, too. They arrive at the suite, and the suite checks who they are. It can do that with its own users, with a company directory, or with single sign-on.

Where the user records are kept depends on the version. Before 9.1, the suite copied them to Manage. In 9.1, the copy goes mainly the other way. And in 9.2, the users are in the Manage database only.

What stays is security. Groups, sites and data restrictions come with the upgrade. But review them. With the new licences, the applications that a person can reach decide the licence tier. So a generous group from ten years ago can now cost money.

And plan an emergency administrator account before you build the first environment. If single sign-on fails, somebody still has to be able to open the door.

## Part 6 (104 words, about 0.7 min)

### Prove it end to end

**CHALLENGER:** When do we know that an interface is finished?

**MARK:** When the message has gone the whole way. Not when Maximo says "sent". When the partner says "received", and the content is right. If the partner can't take part, use a faithful stand-in.

Do the same with people. Don't test sign-in only with the administrator, who can always get in. Test a field technician, a planner, somebody who only makes requests, and the integration users.

And use real examples of your user names. There are reports from the community about workarounds for unusual patterns. It's better to learn early that your naming rule is unusual.

## Part 7 (148 words, about 1.0 min)

### One line, one name

**MARK:** Here's a small job for this week.

Write down your interfaces, one line each. For each one, add the name of the person on the other side. Not the company. The person.

Then ask the first of them how long it takes to change an address in their firewall. The answer will tell you more about your timetable than any project plan.

### Close

**MARK:** The article is on the SCAITECHS website, with the comparison of the queues, the attachment routes, and the final checklist.

And our happy supplier? They called him back, and he unpacked everything. He was very kind about it. Since then, the first step after every copy is written in large letters. Switch off sending. Then have your coffee.

**NARRATION:** Thanks for watching. The supplier and the orders were invented. Confirm the open points with IBM for your own version, and test every interface before you go live.
