# Maximo for Aviation: How to Assess and Upgrade an Industry Solution: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1456. Estimated runtime at 150 wpm: 9:42 plus a 20 s end card.

## Part 1 (107 words, about 0.7 min)

### Hook

**NARRATION:** One aircraft component. In the old system, it has seven thousand, three hundred and forty hours. In the new system, seven thousand, four hundred and thirty.

It gained ninety hours without leaving the ground.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. It's a method for the IT side. Decisions about airworthiness belong to the competent persons in the approved organisation, and to their authority.

The component is invented, and so is its owner. But by the end you'll know how to catch those ninety hours, what to assess first, and which questions only IBM can answer.

## Part 2 (219 words, about 1.5 min)

### The record is part of the aircraft

**MEI:** In most industries, a lost work order is an annoyance. In aviation, the maintenance record is part of the reason why an aircraft may fly.

Maximo for Aviation is IBM's industry solution for organisations that operate or maintain aircraft. It adds functions to the core of Maximo. And it holds the proof. What's installed, by serial number. How long each part may stay. Which tasks are due. Who did the work, and who released it. And the certificates.

So if an upgrade changes a counter, or loses a signature, that isn't only an IT defect.

### Who has to be in the room

**MEI:** Public rules say which records must exist and be kept. They don't say which software to use.

In the European Union, the main text is Commission Regulation thirteen twenty-one, of the twenty-sixth of November twenty fourteen. It covers continuing airworthiness. The United Kingdom keeps its own version of it in UK law. Both are in force, and they're now amended separately. Other countries have their own rules, and military aircraft often follow separate ones.

For the project, one conclusion is enough. The people who answer for those records join you in week one.

Ask them whether a change of system needs an approval, a notice, or a change to a manual. That answer is theirs. It isn't the supplier's, and it certainly isn't mine.

## Part 3 (159 words, about 1.1 min)

### What we could confirm

**MEI:** Now, the product. This is what we could confirm on IBM's public pages in December twenty twenty-six.

Aviation has a nine point two line, and each of its patches belongs to one patch of Maximo Manage. And Manage nine point two runs on Java 25.

What we couldn't confirm is just as useful. The oldest Aviation version that may move directly. Whether you need a separate licence for Asset Configuration Manager, the related product that compares what's really installed with the approved design. And which mobile functions exist.

Those are questions for IBM. Ask them in writing.

**CHALLENGER:** I've heard about something called Complex Assets. Is that the new Aviation?

**MEI:** No. IBM announced it in October twenty twenty-four. It's built on top of Aviation, and it gives the same functions neutral names, for sectors such as rail, marine and space. It needs Manage nine point zero with the Aviation component. The announcement doesn't name a version for nine point two.

## Part 4 (219 words, about 1.5 min)

### Three themes that need time

**MEI:** Our workbook has twenty questions in eight themes. Three of those themes take longer than teams expect.

The first is life limits. One component can have several limits at once: hours, cycles, landings, dates. The first one reached decides. So find out what feeds those counters, and what happens when a reading arrives late, or is corrected.

The second is signatures. In the new version, users move to the level of the suite. An old sign-off must still show the right person, even if that person left years ago.

The third is custom code. Aviation systems often have extra rules in Java. Every class is rebuilt and tested for Java 25. And if your class extends the solution, it depends on IBM's new version of it.

### Where the aviation data lives

**MEI:** You might expect me to give you a list of aviation tables. I won't, because we found no complete public data model, and I'd rather not guess.

Your own system can tell you. The article has three queries that only read. You put in the prefix of the solution, and they list its objects, its columns inside the core tables, and your scripts that mention it.

People forget the middle one. A solution also adds columns to ordinary tables, such as assets and work orders. So aviation data isn't only in aviation tables.

## Part 5 (143 words, about 1.0 min)

### The route

**MEI:** The technical route is the normal one. Get the answers from IBM. Bring seven point six to a supported level. Activate on a copy. Compare. Rehearse. Cut over.

Three things are different here.

First, all solutions move together. If you have others installed, each one needs a supported version for the same target. And you can't simply remove the difficult one. In May twenty twenty-five, IBM said it had no plans for an uninstall function in the suite.

Second, aircraft still fly on a cutover weekend. So you need a paper procedure. How are work, readings and releases recorded while Maximo is closed? Who enters them later, and who checks them? The approved organisation decides whether that's acceptable. Then you rehearse it, with real pens.

And third, the old system stays readable, until the owners of the records confirm that nothing is missing.

## Part 6 (336 words, about 2.2 min)

### Ninety hours from nowhere

**MEI:** Back to our invented component. The team takes a sample of five. For each one, they take the approved limit, subtract the used life, and compare the result with both systems. By hand, on purpose.

Four of the five agree. One doesn't. Its limit is twelve thousand hours. The old system says seven thousand, three hundred and forty used. So four thousand, six hundred and sixty should remain. The new system says four thousand, five hundred and seventy.

Ninety hours of its life have disappeared. The number of rows was right. The record was there. A count would have passed.

So where did they come from? After the restore, the interface sent the last ten daily readings again. Nine hours each. And a changed rule added them a second time.

The repair was simple. Stop the interface before the restore, and add a check for repeated readings. Then the owner of the records approved the corrected sample, before the next rehearsal.

**CHALLENGER:** But the part only looked older than it was. Isn't that the safe side?

**MEI:** This time, yes. The opposite error would hide used life, and that's the dangerous one. You don't know which one you have until somebody explains it. So a difference in either direction stops the run.

### Four comparisons, four owners

**MEI:** You need four comparisons, and each has a person who accepts it. The names of the roles differ between organisations.

Technical records accepts the configuration: the part and serial number in each position. The owner of continuing airworthiness accepts the life limits. Planning accepts the list of work due in the next ninety days. And quality accepts the signatures and certificates.

Our invented organisation has twenty-four aircraft, and one thousand, one hundred and fifty parts with a life limit. A query compares every one of them. And people recalculate sixty by hand, about five per cent.

Its plan runs for thirty-two weeks, and five of those are only for accepting the records. A normal upgrade plan doesn't have that line. This one can't do without it.

## Part 7 (199 words, about 1.3 min)

### Mistakes

**MEI:** Three mistakes to avoid.

The first is counting rows and calling it proof. A count can't tell you that a limit is right.

The second is inviting quality and technical records at the end, to sign. By then they can only say yes, or ruin your month.

The third is a paper procedure that nobody has tried. Enter it afterwards in a rehearsal, too. That's when you find out that the form has no space for the serial number.

**CHALLENGER:** Can the software supplier accept the records for us?

**MEI:** No. A supplier can show you the comparison. The responsible persons in the approved organisation sign it.

### Tomorrow morning

**MEI:** Tomorrow morning, start with two messages.

The first goes to the people who own the records. Invite them now, and ask that one question. Does this change need an approval, a notice, or a change to a manual?

The second goes to IBM. Give your exact Maximo and Aviation levels, and ask which of them may move directly to your target.

Then choose five life-limited components, and calculate what remains by hand. Do it in the system you have today. If you find a difference before the upgrade, that's a very good day's work.

## Part 8 (74 words, about 0.5 min)

### Close

**MEI:** The aviation workbook is free, in the article on the SCAITECHS website. It has the twenty questions, and a life check for your own sample.

An aircraft doesn't care which version of Maximo you run. The people who sign for it care very much that both versions tell the same story.

**NARRATION:** Thanks for watching. The organisation and all its figures were invented. For your own aircraft, follow your approved procedures, and ask your authority.
