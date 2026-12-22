# Maximo 7.6 Dual Support Ends on 30 April 2027: One Date, Two Contracts: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"); CAFM = "CAF-M". Read at about 150 words a minute.

Spoken words: 1506. Estimated runtime at 150 wpm: 10:02 plus a 20 s end card.

## Part 1 (92 words, about 0.6 min)

### Hook

**NARRATION:** Two companies run the same version of Maximo, on the same kind of servers, on the same morning in May 2027. One is out of compliance. The other isn't.

The software is identical. The difference is a document that somebody signed when they bought the suite.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not licence advice, and the sources are in the article.

You'll learn which of those two companies you are, where old copies of Maximo hide, and how to plan the weeks before the thirtieth of April 2027.

## Part 2 (263 words, about 1.8 min)

### One date, two results

**MARK:** Start with the words. Dual support lets a customer run Maximo seven point six point one and Maximo Application Suite at the same time.

It exists for one reason: to give you time to move. IBM's support page gives the last day: the thirtieth of April 2027.

What happens next depends on how you bought the suite.

In the first case, you traded your old licences for a perpetual one, a licence with no end date. IBM calls it a perpetual trade-up. After the thirtieth of April, your right to use Maximo seven point six expires. Carry on, and you're out of compliance.

There's a small irony there. The licence with no end date is the one that puts an end date on your old system.

In the second case, you moved to a subscription. You stay within the subscription terms. But the old version is no longer supported.

So the first is mainly a licence problem. The second is mainly a support and security problem. Both need a plan. Not the same plan.

**CHALLENGER:** And what if we never traded anything?

**MARK:** Then dual support isn't your topic, because it comes with a suite licence. Your dates are the ones for Maximo seven point six itself.

Standard support ended on the thirtieth of September 2025. IBM's lifecycle page gives the thirtieth of September 2030 as the last date for the paid options that follow.

Paid is the important word. The options aren't equal, and each has its own terms. Ask what's offered for your exact version, what it costs, and what it leaves out.

## Part 3 (177 words, about 1.2 min)

### Which case is yours

**MARK:** Please don't answer this from memory. Not yours, and not the memory of the colleague who was in the room at the time.

Three documents hold the answer.

The order or trade-up document that replaced your old licences. The current entitlement in your IBM account, with the number of AppPoints, the units IBM uses to license the suite. And any separate agreement for extended or sustained support.

With those on the table, ask four questions.

Did we trade up at all? If so, is the suite licence perpetual or a subscription?

Do we pay for any support that covers the old version itself?

And the one that surprises people: have we already finished the migration?

IBM says that once the technical migration to Maximo Manage is complete, the customer must stop using the old product. Maximo Manage is the part of the suite that replaces it.

On that reading, the right ends with the migration, even if you finish well before April.

So finishing early is excellent. Finishing early and leaving the old one running is not.

## Part 4 (254 words, about 1.7 min)

### Where the old version hides

**MARK:** Which brings us to the old one, and all its relatives.

Teams plan the switch of production, and forget the rest. So go looking.

Look at test and training systems that nobody closed. Look at scheduled reports that still read the old application, and at interfaces that still call the old server.

And look hardest at the read-only copy.

Finance or audit asks for old work orders, so somebody leaves the old application on, just in case. It feels like an archive. It's still a running copy of the software.

**CHALLENGER:** Surely a read-only copy doesn't count?

**MARK:** Don't assume that. Ask IBM how your agreement treats it after the date, and get the answer in writing.

Better still, separate two things that people treat as one: the history and the application. Move the history to a place that doesn't need Maximo to read it. Check the terms of any vendor content inside. Then the application can go.

### Is it really idle?

**MARK:** Somebody will tell you that nobody uses the old system. That may well be true. Get evidence anyway.

The article has two read-only queries. One shows who signed in during the last ninety days. The other lists the scheduled tasks that are still active. They're written for DB2, with the date changes for Oracle and SQL SERVER.

One warning. An empty sign-in list isn't proof. Login tracking may simply be switched off. And other tools can read the database directly, without signing in to Maximo at all. So ask your database administrator for the list of connections too.

## Part 5 (280 words, about 1.9 min)

### Counting back

**MARK:** Now the calendar. From Monday the twenty-eighth of December 2026 to the thirtieth of April 2027, there are a little under eighteen weeks.

The New Year break sits inside them. So does Easter, from the twenty-sixth to the twenty-ninth of March in England.

A small estate with few customisations may fit. A large one with many interfaces may well not. Better to know that in January than in March.

Work backwards. The last weeks belong to support after go-live, and to closing the old system. Not to the upgrade.

Here's an example. The team is invented, and so is its plan. One production system, one test system, one read-only copy.

By the eighth of January, its licence case is confirmed in writing. If not, it escalates.

By the twenty-ninth of January, the scope is agreed. Interfaces that can wait, wait.

On the nineteenth of March, the second trial upgrade is finished. If that slips, the team decides on a smaller scope, there and then.

On the first of April, the business signs the tests. And no, that isn't a joke. If the date slips, go-live can move by one week. Once.

Go-live is complete on the eleventh of April. The old copies are closed on the twenty-eighth.

Look at the gap. From go-live to the final date is nineteen days. That's all the time this team has to support its users and close everything old.

So it prepares the archive before go-live, not after.

Notice something else in that plan. Almost every date has an answer to the question "what if it slips?" Only the last one doesn't. By the twenty-eighth of April, there's no time left to slip into.

## Part 6 (270 words, about 1.8 min)

### If you can't finish

**MARK:** Perhaps you've just counted your own weeks, and they don't fit. Say so early. You have far more room to act in January than in the last week of April.

You can discuss four options, and you can combine them.

Reduce the scope, and let some sites or interfaces follow later. Ask IBM for terms, meaning a written answer about what's possible after the date, and the price.

Let someone else run the platform, if a hosted service fits your rules. Or stop the old system on time, and work from the archive, if the business can live with that.

**CHALLENGER:** What about just carrying on for a few weeks and hoping nobody asks?

**MARK:** That's the fifth option, and it's the one to refuse. In the perpetual case, on IBM's wording, you're out of compliance. In the subscription case, you leave an important system without support. Hope isn't a clause in either contract.

### The mistakes

**MARK:** Two mistakes deserve a mention.

The first is a project plan that ends at go-live. Everybody celebrates, and the test, training and read-only systems keep running, because nobody owns their closure. The licence date was in a contract file that the project never read.

The cure is dull and it works. One task for each old environment, with an owner, and a date before the thirtieth of April. Then keep the proof that it was closed.

The second is adding a database change in a hurry. Moving from Oracle or SQL SERVER to DB2 is a separate project. If time is short, keep the database you have, as long as your target release supports it. Change it later.

## Part 7 (170 words, about 1.1 min)

### Tomorrow morning

**MARK:** So, tomorrow morning. Find the trade-up document and read it. Write down, in one sentence, which case applies to you.

List every environment that still runs Maximo seven point six. Server, purpose, owner, closing date.

Then write to IBM or your business partner. Ask what you may run after the thirtieth of April 2027, including test, training and read-only copies, and what support applies. The article has the wording ready to send.

If you do only one of these, send that message. It's the only one where you wait for somebody else's answer.

And put the date in the project plan, with a name next to it.

### Close

**MARK:** None of this needs a large budget. It turns a date in a contract into a decision, while there's still time to make one.

The article on the SCAITECHS website has the queries, the plan and the links to IBM.

**NARRATION:** Thanks for watching. IBM's pages can change, so check them again on the day you decide. Your own agreement has the last word.
