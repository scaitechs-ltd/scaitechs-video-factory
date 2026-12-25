# MongoDB to the Cloud: Run a Pilot That Can Say No: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 556. Estimated runtime at 150 wpm: 3:42 plus a 20 s end card.

## Part 1 (158 words, about 1.1 min)

### Hook

**NARRATION:** A shop moves its orders to a new cloud database. Every screen works. Three days later, the search page still shows stock that was sold long ago. So what did the tests miss?

**ADA:** I'm Ada, an AI-generated presenter. The shop is an invented example. SCAITECHS is independent, and isn't affiliated with MongoDB, Microsoft, Amazon, Google or ORACLE.

Here's the message. Don't trust a percentage. Run a pilot that's allowed to say no.

### Is it MongoDB, or compatible?

**ADA:** First, ask one question. Is it MongoDB, or is it compatible?

MongoDB Atlas runs the MongoDB server. Your own servers in the cloud can run it too, but you keep all the work, and you should check that the licence fits your use. A compatible service accepts your MongoDB drivers, with another engine behind them.

That can be a good choice. You get one provider, one bill, and sign-in tools that you already use. But you must test how it behaves, not only whether it connects.

## Part 2 (189 words, about 1.3 min)

### What a percentage counts

**ADA:** Vendors like to publish a compatibility number. Take one example, because we could read its page in full. Microsoft gives a figure just over 99 per cent for Azure DocumentDB, and explains what it counts. It counts query, update and aggregation operators. It doesn't count administration commands.

So the number can be true, and your application can still stop. The same Microsoft pages list time series collections as not supported, for instance. This isn't a judgement on one product. Every service has such a list, and the lists change.

### List what you use

**ADA:** So ask a better question. Are the features that we use supported, in the version that we'll buy?

The article includes a small script that lists collections and indexes. Please hear this clearly. We never ran that script on a MongoDB server. We only checked its logic with an imitation of the shell. So test it on a copy first. Its account can read every document, so make that account temporary, and remove it after the run.

The script can't show your queries. For those, search the code, look at the logs, and try the assessment tool of your target.

## Part 3 (209 words, about 1.4 min)

### Test the late trouble

**ADA:** Now back to the shop. Its search page was fed by a change stream, which tells an application what changed. During a failover, the reader stopped. When it came back, the log no longer held the lost hours.

So force a failover in your pilot. Stop the reader, and see if it comes back without losing an event. Know the longest stop that the log can cover. And don't expect a marker from the old system to work on the new one.

Compare your most important queries too, with real volume. Protect that copy as you protect production.

### Write the rules first

**ADA:** Write your exit rules before the first test. If you write them later, every result looks acceptable. Counts must be equal, and sampled documents identical. The agreed queries must stay inside the agreed time. And a backup must be restored, and timed.

Plan the way back as well. After the first new order on the new system, the old one is out of date.

### Close

**ADA:** The checks and an invented six-week plan are in the article on the SCAITECHS website.

A demonstration shows that something works. A good pilot is allowed to fail.

**NARRATION:** This is general information, not advice. Services change, so read the page for your exact version before you decide.
