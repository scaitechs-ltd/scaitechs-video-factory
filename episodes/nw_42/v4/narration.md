# Test Scenarios That Catch Real Defects in a Maximo Application Suite Upgrade: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SOAP = "soap"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1421. Estimated runtime at 150 wpm: 9:28 plus a 20 s end card.

## Part 1 (91 words, about 0.6 min)

### Hook

**NARRATION:** Open a work order. Save it. Record a pass. The row turns green, and everybody feels better.

Then comes the first Monday. An old work order can't be closed, and a partner system gets every message twice.

The test wasn't wrong. It was too kind.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll leave with four ways to make a test less kind, a simple sum that ranks your scenarios, and a gate that tells you when testing is finished.

## Part 2 (246 words, about 1.6 min)

### Where defects hide

**MARK:** Look at what that kind test used. A new record. An administrator. One good message, or none. And no history at all.

Real defects live where two things meet. Old data and new code. Or a script and a different version of Java.

So change four habits.

Instead of a new record, take an old one, still open, that came from Maximo seven point six.

Instead of asking whether the screen opens, ask whether the total agrees with the old system.

Instead of an administrator account, sign in as a real role, with real limits. An administrator can do everything, so an administrator never finds a missing permission.

And instead of one good message, send three. A good one, a wrong one, and a duplicate.

### Eight areas

**MARK:** Our free test pack has forty scenarios in eight areas. They start with sign-in and security, then work, assets, stock and purchasing. Then come the technical ones: your customised logic, integration, reports, and the background jobs nobody sees until they stop.

IBM adds a list of its own, for the move to Java 25, the version that Maximo Manage nine point two runs on. It starts with a review of customisations, a test of reports, and a test of SOAP web services, an older style of interface.

Treat IBM's list as the minimum. It was written for systems coming from Java 17. A seven point six system starts from an older Java. So its custom code needs more tests, not fewer.

## Part 3 (300 words, about 2.0 min)

### Rank by damage, then by doubt

**MARK:** You'll never have time for everything. So give each scenario two marks, from one to five.

Impact: how much does it hurt if this fails in production? Likelihood: how probable is a defect after this upgrade? Multiply them.

An old open work order that has to continue: impact five, likelihood four. That's twenty. In the pack, twenty or more is class A. Twelve to nineteen is class B. Everything below is class C.

With our example scores, that makes eleven scenarios in class A, twenty in class B, and nine in class C.

Now you know what to run first when somebody takes two days out of your test plan. And somebody will.

**CHALLENGER:** Can I use your scores as they are?

**MARK:** As a starting point. Then sit down with the business owners and change them. A site with no mobile workers has a different list from a site where everybody carries a tablet.

### Ask both systems the same question

**MARK:** Next, the expected result. "Looks right" isn't one. It's an opinion with a tick next to it.

You have something much better: the seven point six copy that you upgraded. Keep it running, and keep it read-only. Then ask both systems the same question.

How many active maintenance plans at each site? How many units in each storeroom? The article has the queries, and they only read. Run them on both sides, and compare.

One of them counts your active automation scripts. If it finds ninety scripts, and your plan has twelve script tests, your plan isn't finished.

And before any of this, one scenario comes first. Make the copy harmless. Switch off its outbound connections, its mail and its escalations, which are the timed actions Maximo runs by itself. Otherwise your test can send a real order to a real supplier. They'll be delighted. You won't.

## Part 4 (168 words, about 1.1 min)

### Five parts of a scenario

**MARK:** A good scenario is one that somebody else can run. It has five parts.

The start: which data, and which role. The action: the steps, in order. The expected result: a number or a state. The evidence: a file, or the result of a query. And the owner: the person in the business who accepts it.

The third part has a rule. Write it before the test. If you write the expected result afterwards, the test always passes, and it proves nothing.

Take an inbound interface. You start with a test partner account that has the same rights as the real one.

You send a valid message. Then one with an asset that doesn't exist. Then you send the first one again.

And you've already written what should happen. One record saved. One error, with a clear reason. And no second record.

That third message is the one that finds defects. Partners really do send again, after a timeout. Repeat the test for every inbound interface you have.

## Part 5 (205 words, about 1.4 min)

### Three runs

**MARK:** Here's how the whole pack looks in practice. This example is invented, figures included.

A team runs all forty scenarios, three times.

In the first run, twenty-five pass. Eleven fail. And four are blocked, which means they couldn't even start. Blocked is not a pass. So fifteen are still open.

One of the failures is that old work order. The team takes fifty of them, all open since before the upgrade. Fourteen refuse to close.

New work orders had closed perfectly. So what's different? A script reads a custom field that people have filled in only since last year. On the older records, it's empty. The old system gave a warning. The new one gives an error.

The repair is two lines in the script. In the next run, all fifty close. A test with new records would never have shown it.

In run two, thirty-four pass, five fail, and one is blocked. In run three, thirty-nine pass. One fails: a report arrives by mail with the wrong logo.

The owner accepts that one, with a date for the repair. Nobody stops a go-live for a logo.

**CHALLENGER:** Who says so? Somebody in marketing might.

**MARK:** Exactly. That's why you agree the gate before the first run.

## Part 6 (129 words, about 0.9 min)

### The gate

**MARK:** An exit gate says how much may still be open when you go live. If you set it after the results, every result turns out to be acceptable.

Here's an example. Anything with impact five, and anything in class A: none open. No exceptions on the night.

Class B: two at most, each with a tested workaround and an owner. Class C: five at most, each with a repair date.

Those are our numbers. Agree yours with the people who'll sign.

The spreadsheet does the counting. It supports the decision. Named people still take it.

And two rules keep everybody honest. If something changes after the last run, the related class A tests run again. And a scenario without evidence counts as not run, however confident the person sounds.

## Part 7 (282 words, about 1.9 min)

### Mistakes

**MARK:** Three mistakes to avoid.

The first is counting tests instead of risks. Two hundred green rows look wonderful, and they can all be the same kind test.

The second is calling blocked scenarios "nearly done". Nobody knows what's behind a door that didn't open.

The third is automating the wrong end. Screens change most often, so screen scripts break most often. Start with the queries that compare totals. They're cheap, stable and fast. Then the interfaces, then a load test. Keep only a few screen paths.

Ten good screen scripts are worth more than two hundred that nobody repairs.

**CHALLENGER:** Is automation worth it, for one upgrade?

**MARK:** It's never one. IBM publishes catalog updates about every month, so you'll run this pack many times. But keep people for the tests that need judgement, such as planning, mobile work and month end.

### Tomorrow morning

**MARK:** So, tomorrow morning. Open your current test plan, and pick the ten scenarios that matter most.

Beside each one, ask four questions. Does it use an old record? A real role? Is the expected result a number or a state, written down already? And who accepts it?

Then find one old, open work order in a test copy, and try to close it as a normal user. It takes a few minutes. It may be the most useful test you run all week.

### Close

**MARK:** The test pack is free, in the article on the SCAITECHS website. Forty scenarios, the scores, room for three runs, and the exit gate.

Be kind to your colleagues. Be a little less kind to your tests.

**NARRATION:** Thanks for watching. The figures were invented, so agree your own scores and limits, and check IBM's current list for your release.
