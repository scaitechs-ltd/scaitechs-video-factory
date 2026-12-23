# Maximo Application Suite 9.2: Where It Runs, Which Database, and What It Really Costs: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1561. Estimated runtime at 150 wpm: 10:24 plus a 20 s end card.

## Part 1 (154 words, about 1.0 min)

### Hook

**NARRATION:** There's a number on the whiteboard. Thirty-five percent. Somebody has drawn a circle around it. Then another circle.

It's the increase in the licence cost. For two weeks, every meeting has started in front of that number. And for two weeks, every meeting has ended there.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The whiteboard and its meetings are invented. The number isn't quite. In a public community discussion, one practitioner was worried about an increase of thirty-five percent, after the change to the new licence model.

That's one person's case. It isn't a forecast for yours. But I understand the circles.

The trouble is that it's only one line of the bill. So let's look at the rest. Where Maximo Application Suite can run, what to do with your database, and how to build a cost that your finance team can trust.

## Part 2 (148 words, about 1.0 min)

### What's behind the wall

**MARK:** First, what are you actually buying?

In Maximo 7.6.1, you had servers with WebSphere, and Maximo on top. In the suite, WebSphere gives way to Red Hat OpenShift. That's a platform that runs the application in many small units.

Maximo is now called Maximo Manage, and it sits beside other applications, for health, prediction, monitoring and visual inspection. Signing in belongs to the suite. Licences for each user become a shared pool of points, called AppPoints. The integration framework is still there, but inside the platform. And in version 9.2, the reports run on a newer BIRT engine.

Then there are the new neighbours. The suite also needs a MongoDB database, a licence service, certificates and object storage.

None of this is frightening. But each one needs somebody to look after it. And that somebody has a salary. Keep that in mind. We'll come back to the whiteboard.

## Part 3 (301 words, about 2.0 min)

### Four places to live

**MARK:** So where should it run? There are four options, and I think of them as four ways to have a home.

You can build your own house. That's on premises. You have full control, and the data stays with you. But you need people who know OpenShift, and they're rare. And the platform needs frequent upgrades.

You can rent a flat with a caretaker. That's a managed OpenShift service in a public cloud. It grows when you need it, and the provider looks after the patches. But you pay for storage, and for moving data. And when something breaks, there are two companies to phone.

You can stay in a hotel. That's software as a service. IBM or a partner runs everything, and it's the fastest start. But you can't move the walls. There are limits on what you can change, and you hardly ever get direct access to the database. They also decide when the maintenance happens.

And the fourth is a mixture. The hotel for Maximo, and your own place for the data and the reports. You keep control of your reporting. But somebody has to design how the data travels, and it arrives a little later.

### Before you sign for the hotel

**CHALLENGER:** We'll take the service. We can sort out the reports afterwards.

**MARK:** Please don't. That's the one to sort out before you sign.

Without direct access to the database, how will you make your reports? How will you give an auditor the evidence? How will you leave, if you ever want to?

So ask for a right, in the contract, to a copy of your own data, close to real time. It might be a replica. It might be a feed of every change. Or it might be a bulk export on a schedule. It protects your reports, and it protects your freedom.

## Part 4 (289 words, about 1.9 min)

### One brave thing at a time

**MARK:** Now the database. Maximo Manage supports DB2, ORACLE and SQL SERVER. The same three families as before. So you can probably stay where you are, if your version fits your release of Maximo Manage.

But at this point, somebody always says it. "While we're moving, why don't we change the database as well?"

IBM's path upgrades the database that you have. A change of engine is a separate migration. Do it before, or do it after. But if you do both together, you multiply the risk.

**CHALLENGER:** It's the same data. Why would it be so different?

**MARK:** Because databases have habits, and they don't talk about them.

One thinks that an empty text and a missing value are the same thing. Another doesn't. One sorts capital letters in one way, and another in a different way. Time zones move. A space at the end of a key matters here, and doesn't matter there.

And the worst part is that you don't get an error message. Nothing goes red. A search just finds fewer records than it did last week.

So the more you change, the more you have to prove. If you keep the engine, you compare counts and checksums. If you move to a managed database in the cloud, you also compare the performance. And if you change the engine, you compare the fields in every table that moved, and you test the searches.

### Check the combination

**MARK:** One example of why the details matter. On Azure, Microsoft's architecture guide says that Microsoft and IBM tested Azure SQL Managed Instance. But Azure SQL Database isn't supported. The names are almost twins, and the answers are opposite.

So confirm your exact combination in IBM's compatibility information, for your exact release, before you size anything.

## Part 5 (145 words, about 1.0 min)

### Somewhere for the old things

**MARK:** You'll probably leave some history behind. So it needs a place. And that place is often useful for reports, too.

The quickest answer is a copy of the old database that nobody can change. Your old queries still work. But it's still a database, with patches and a licence.

You can put it into a cloud database. That's familiar, but the cost grows with the size.

You can use a lakehouse. That means large tables kept as files, in very cheap storage. It's excellent for a lot of history. But business people need friendly views on top, and somebody needs the skills to build them.

Or you can buy an archiving product, with retention rules and legal hold included. You pay for a licence, and your data lives in their format.

**CHALLENGER:** And which one wins?

**MARK:** None of them. It depends on why you're keeping it.

## Part 6 (361 words, about 2.4 min)

### Fifteen boxes instead of one circle

**MARK:** So, back to the whiteboard. Leave the thirty-five percent where it is. Draw a table around it.

Five lines. Licences and support. Infrastructure. Skills. Data and reporting. And the archive.

And three columns. Before, during and after.

Before is what you pay today. The licence and the support, the servers, the people who know WebSphere. Many of those costs are so old that nobody sees them any more.

During is the expensive middle. For a while, both systems run. You need extra environments for the rehearsals. You need an integrator. People forget this column all the time, and then it arrives.

And after is the new subscription, the new platform and the new skills. But also what disappears. The old servers, and the old licences that you no longer need. That's real money, and it never gets a circle.

**CHALLENGER:** Over how long?

**MARK:** Three to five years. One year is too short. In the first year, you see the pain, and none of the relief.

### Four quiet traps

**MARK:** There are four traps in the licence line itself.

Size the AppPoints for year three, not for year one. People discover new applications, and the use grows.

Some applications take points as soon as you install them, even if nobody ever opens them.

Integrations and robots have their own rules. Read IBM's licensing guide, and ask.

And if you're paying for Sustained Support on Maximo 7.6, that isn't a neutral cost. Normal support ended in September 2025. Sustained Support carries a premium, and every month of it is the price of waiting. Give it its own line, and call it that. The cost of delay.

### Design these early

**MARK:** Some things are cheap to design early, and painful to add later.

Certificates that renew themselves. Because one day, one of them expires, and it's never on a quiet day. Keys for the integrations, and a team that changes them regularly. The network paths to finance, to the mail server, and to the printers. Somebody always forgets the printers.

And size each part of the platform separately. The screens, the scheduled jobs, the integrations and the reports. After the upgrade, measure the database again. Your old numbers belong to the old house.

## Part 7 (163 words, about 1.1 min)

### One sheet of paper

**MARK:** This week, take one sheet of paper, and draw the table. Five lines, three columns, fifteen boxes.

Don't look for the numbers yet. Just write a name in each box. Who could tell us this?

You'll probably find that one person knows four of them, and that nobody knows the "during" column. That's your next conversation. And it's a much better one than another circle.

### Close

**MARK:** The article is on the SCAITECHS website, with the hosting options, the database scenarios and the full table. Product facts and licence terms change, so confirm them with IBM and in your own contract.

And in our meeting room, the thirty-five percent is still on the whiteboard. It's in the first line, third column. It has fourteen neighbours now, and nobody draws circles around it any more.

**NARRATION:** Thanks for watching. The meeting was invented, and the thirty-five percent was one person's comment, not a price. Ask IBM or a business partner for your own figures before you decide.
