# Performance, Failover, Restore and Cutover Tests Before You Go Live in the Cloud: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 587. Estimated runtime at 150 wpm: 3:55 plus a 20 s end card.

## Part 1 (128 words, about 0.9 min)

### Hook

**NARRATION:** A new café tests its kitchen with five friends. Every coffee arrives in two minutes. On Monday morning, three hundred people walk in. And the kitchen stops.

**ADA:** I'm Ada, an AI-generated presenter. The examples and their times are invented. SCAITECHS is independent, and isn't affiliated with the vendors named here.

A new cloud system can fail in the same way. The data is right, the functions work, and Monday is still a disaster. So here's the message. Go live on measured proof, not on a good feeling.

You need five proofs. Speed, failover, restore, access, and a rehearsal of the whole night.

Run these tests on the final target, before go-live, with no live users. They can break connections and damage data. Afterwards, load the target again, clean.

## Part 2 (187 words, about 1.2 min)

### Speed

**ADA:** Proof one is speed. Measure the old system while it still runs, because you can't do that later. Choose ten to twenty things that people really do, such as opening an order.

Then look at two numbers. The median is the normal experience. The ninety-fifth percentile is the slow one. Ninety-five runs in a hundred are at least that fast.

In our invented example, the median of a search improves, from about nine tenths of a second to seven tenths. Lovely! But the ninety-fifth percentile jumps from about one second to almost four. With the median only, you'd never see it. And agree the time of a heavy load test with operations, because it can look like an attack. Switch off real emails and payments first.

### Failover

**ADA:** Proof two is failover. A managed database sometimes moves to another machine, and open connections break. Does your application come back alone?

Force a failover under load, and watch for one trap. The save worked, but the answer got lost. If the application simply tries again, you may have the same order twice. A unique request number can stop the double.

## Part 3 (272 words, about 1.8 min)

### Restore

**ADA:** Proof three is restore. A backup is only a hope until you restore it. Damage a test copy, never a live system. Restore to the minute before, connect the application, and only then stop the clock.

In Azure SQL Database, a restore always creates a new database. So the application must be pointed to a new name, and the copy is billed until you delete it. Other services have other rules.

### Access

**ADA:** Proof four is access. Try the wrong doors. Sign in with a disabled test account. Try to change data with a read-only account. Both must fail. For a real attack test, get written permission first, and follow the rules of your cloud provider.

### The whole night

**ADA:** Proof five is the rehearsal. Plan at least two. The first finds what's missing in your list of steps. The second proves that the corrected list works.

And keep time to go back. Say your night has eight hours. Going back needs ninety minutes, and you want an hour in reserve. Then you must decide after five and a half hours, at the latest.

Once users write to the new system, going back is much harder, because the old database is out of date.

### Close

**ADA:** So give the decision to one named person who's allowed to say no. And budget for all this at the start, because rehearsals cost whole nights for the whole team.

The article on the SCAITECHS website has the queries, the limits and a checklist.

Don't open the doors on a feeling. Open them on five proofs.

**NARRATION:** This is general information, not advice. Cloud limits change, so check the current page for your own service.
