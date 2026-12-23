# Maximo for Utilities: How to Assess and Upgrade an Industry Solution: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1553. Estimated runtime at 150 wpm: 10:21 plus a 20 s end card.

## Part 1 (130 words, about 0.9 min)

### Hook

**NARRATION:** A small job on an electricity network takes three quarters of an hour. It's in the library, it's been there for years, and nobody thinks about it.

After the upgrade, the same small job takes one hour.

Fifteen minutes. Who'd complain about fifteen minutes? The planner who needs forty of them.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. It's a method for the IT side. Isolation, permits and safe working on networks belong to the competent persons in your organisation, under the rules of your country.

The job and its figures are invented. But you'll learn how a quarter of an hour gets lost, how to catch it with a pencil, and what to ask IBM before you begin.

## Part 2 (205 words, about 1.4 min)

### A library of small jobs

**ADA:** Utilities do the same work thousands of times. Set a pole. Lay a cable. Replace a valve.

So they don't plan every job from zero. They keep a library of standard units. Each unit holds the labour, the materials and the tools for one piece of work. IBM calls them compatible units.

To plan a job, you pick the units, you say how many, and the system multiplies. That's your estimate.

It's a lovely idea, and it has one uncomfortable side. A mistake in a job spoils a job. A mistake in a unit spoils every estimate that uses it, from that day on.

Maximo for Utilities is IBM's industry solution for this way of working, in electricity, gas and water. Around the units and the estimates, there are crews, with their skills and vehicles. There are service addresses. And there's the link to the map.

### Some of it has moved

**ADA:** One thing to check early. By Maximo seven point six, crews and service addresses were already in the core product.

So a function that your team calls "the Utilities part" may not belong to Utilities any more. Check each one before you plan its test. Otherwise you'll test it in the wrong place, or twice, or not at all.

## Part 3 (231 words, about 1.5 min)

### What we could confirm

**ADA:** Now the version. In December twenty twenty-six, IBM's public pages show a nine point two line for Utilities, with its own patches. Each patch of Maximo Manage names the Utilities patch that goes with it. And Manage nine point two runs on Java 25.

We couldn't find a public table with the oldest Utilities version that may move directly. We also couldn't confirm which map versions are supported, or which mobile functions exist.

Put those questions to IBM, and get the answers in writing.

### Records are evidence

**ADA:** Then look at what the law expects. Each country has its own rules, so here's just one example.

In Great Britain, there are regulations from two thousand and two on the safety, quality and continuity of electricity supply. The official note to them says that certain inspection records are kept for at least ten years. Another rule covers maps of underground cables.

You don't need to be a lawyer to see the point. Your inspection history isn't only planning data, and neither is your location data. They're evidence.

**CHALLENGER:** So we have to move every old inspection into the new system?

**ADA:** Not necessarily. Ask the owner of that evidence what must stay readable, and for how long. An old system that's for reading only can be one answer, and we'll come to it. But ask early. It's a bad question to ask after the old server has gone.

## Part 4 (257 words, about 1.7 min)

### Rebuild an estimate by hand

**ADA:** Let's take our invented estimate. It uses three units, and we calculate it outside Maximo. Paper is fine.

Unit A. Twelve of them, at six and a half hours. That's seventy-eight hours. The old system says seventy-eight, and so does the new one.

Unit B. Eight of them, at four hours. Thirty-two. All three agree.

Unit C is the little one. Forty of them, at three quarters of an hour. By hand, thirty hours. The old system says thirty.

The new system says forty.

So the estimate was a hundred and forty hours, and now it's a hundred and fifty. Ten hours have appeared, and nobody did any work.

### Where the quarter went

**ADA:** What happened? A conversion script had created one column without decimal places. So nought point seven five became one.

And look how well it hid. The four hours of unit B stayed four. The six and a half hours of unit A were in another table, which was fine. Every row had arrived. A count would have been perfect.

The team corrected the column, loaded the library again, and rebuilt the estimates. Then they compared the decimal places of every number field. Not only the one that had embarrassed them.

**CHALLENGER:** We'd test the biggest estimates. That's where the money is.

**ADA:** It's a natural choice, and it can miss this. The large units were correct. The smallest unit carried the whole error, because it's the one used most. So take a few real estimates of different types, and make sure they include the units that people use every day.

## Part 5 (288 words, about 1.9 min)

### Find it before it multiplies

**ADA:** You don't have to wait for a wrong estimate. The article has three queries that only read, for DB2, ORACLE and SQL SERVER. They ran on empty test tables, not on a real Maximo system.

The first lists the objects of the solution. The second lists the columns that it adds inside ordinary tables. And the third lists every number field with its decimal places, for the solution and for the job plans and work plans that receive its values.

Run that third one on both systems, and put the lists side by side. If a field has lost its decimals, you'll see it in a minute. And if a field is missing from the new list, look again. It may have become a whole number.

One limit. The query shows what Maximo expects, and not what the database really holds. If you're changing the database too, compare the real columns as well.

### How much do you still need?

**ADA:** An upgrade is also a good moment to look at the library itself. Old libraries are full of units that nobody has used for years.

You could bring everything as it is. The planners will be happy, and you'll test it all.

You could bring the solution, and retire the units that are finished. For most networks that estimate every day, that's a sensible start. There's one danger: the rare unit that's only used after a storm. So make it inactive. Don't delete it.

You could also drop the solution, and plan with ordinary job plans. Then there's no library with estimates. Try that in one district first, for a full season.

And with any of these, you can keep the old system for reading only. Then give it an owner, and an end date.

## Part 6 (160 words, about 1.1 min)

### The route

**ADA:** So the route has six steps. Get IBM's answers. Clean the library. Activate the solution on a copy. Rebuild the sample estimates by hand. Rehearse with the crews and the map. Then cut over.

The fourth step decides. If the estimates don't agree, you don't go.

Treat the map as a system of its own. It has its own versions and its own users, and often its own team. So agree on one person who owns the whole path, from the map to the work order. Otherwise you'll have two teams, and each can prove that its half works.

### The night of the cutover

**ADA:** And plan for emergencies.

**CHALLENGER:** We'd choose a quiet weekend.

**ADA:** Please do. The network hasn't promised to respect it. Things fail at night and at weekends, and also while Maximo is closed.

So decide how emergency work is written down during the cutover. Who enters it afterwards? And who checks what they entered? Try the whole thing once, before you need it.

## Part 7 (282 words, about 1.9 min)

### Signs to look for

**ADA:** Some signs tell you there's a problem already, before any upgrade.

The clearest one is a private spreadsheet. If your planners keep their own list of hours, they've stopped trusting the library. Don't be angry with the spreadsheet. Read it. It may be the most honest document you have.

Another is an asset on the map with no partner in Maximo, and a number that grows each month.

And here's a question for your next meeting. Who approves a change to a unit? If everybody looks at somebody else, you've found the first thing to fix.

AI can help with the search. It can find units that are almost the same, or hours that look strange. A planner decides which hours are right. And in many countries, customer addresses are personal data. So agree first which tool may read them.

### Tomorrow morning

**ADA:** Tomorrow morning, ask a planner for the unit that they use most. Not the biggest one. The most ordinary one.

Take a real estimate that contains it, and multiply it by hand. Compare it with the screen, in the system that you have today. If they agree, keep that sheet of paper. It's your first test case.

Then write to IBM, with your exact Maximo and Utilities versions, and ask about the direct move.

### Close

**ADA:** The queries, the comparison of the choices and the checklist are in the article on the SCAITECHS website.

A network is built from small jobs, repeated thousands of times. Look after the quarter of an hour, and the big estimates have a chance.

**NARRATION:** Thanks for watching. The job and all its figures were invented. For work on a real network, follow your own procedures and your competent persons.
