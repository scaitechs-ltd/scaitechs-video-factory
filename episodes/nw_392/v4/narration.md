# One Job, Two Systems: Contractor Updates You Can Trust: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; CAFM = "CAF M". Read at about 150 words a minute.

Spoken words: 1448. Estimated runtime at 150 wpm: 9:39 plus a 20 s end card.

## Part 1 (94 words, about 0.6 min)

### Hook

**NARRATION:** "What's happening with the broken door?" Your system says "attended". So you phone the contractor. "Oh, we finished that on Tuesday. It's closed in our system."

Both systems are right about themselves. And the site manager still doesn't know if the door works.

**MARK:** I'm Mark, an AI-generated presenter. The examples in this film are invented.

The trouble lives in the space between two systems. You can't remove that space, but you can make it visible. For that, you need one route for updates, one agreed list of statuses, and one short comparison every day.

## Part 2 (252 words, about 1.7 min)

### Portal, file or interface?

**MARK:** Let's start with the route. There are three.

With a portal, the contractor types the updates into your system. There's no technical project, and it suits few jobs, or small companies. The price is typing everything twice.

With a file, you exchange a list at fixed times. It's easy to read and to check, and it works with most systems. But the news is hours old.

With an interface, the systems send messages to each other. Updates arrive within minutes. It needs care on both sides, though, and it's silent when it breaks.

Don't underestimate the typing. Say an office enters a hundred and fifty updates a week, at two minutes each. That's five hours, on your system. People who are short of time will do it all on Friday. Then your "live" status can be up to four days old.

So ask each contractor one question. How many of your jobs a week are ours? A family firm with five jobs is happy with a portal. A national company with hundreds will ask for an interface, and it's right to ask.

You can use all three routes at the same time. Just make sure that every route feeds the same statuses, and the same daily check.

**CHALLENGER:** If the interface is the fastest, why not start building it now?

**MARK:** Because you don't know enough yet. Exchange a file by hand for four weeks. You'll find the missing statuses, the strange job numbers and the wrong clocks, while they're still cheap to correct.

## Part 3 (272 words, about 1.8 min)

### Who decides each fact?

**MARK:** Two systems can hold the same field. But only one may decide its value. Without that rule, they keep overwriting each other.

You decide the job number, the site, the asset and the priority. The contractor decides the engineer's name, the planned visit, and the arrival and departure times. You check a sample of those.

Then comes the pair that deserves a meeting. "Reported done", and "closed". The first is a statement by the contractor. The second is your decision, after you've checked the evidence. They're different events, and they may be days apart.

Both systems must also store both job numbers. If a message arrives with only the contractor's number, somebody will match it by address, and guess.

### Translate the words

**MARK:** Now write one table that turns each of their statuses into one of yours. "Complete" becomes "Reported done", not "Closed". With several contractors, add the contractor to the table, because the same word can mean different things.

Think about the days when nothing fits. The door is locked. The tenant isn't at home. If there's no status for "no access", the engineer will press the nearest button. And that will probably be "complete".

The dangerous one is "rejected". The contractor has said no, and believes that the job is yours again. If that message lands in a log that nobody reads, no one is working on the job. And each side thinks that the other one is.

For emergencies, never rely on a message alone. Phone, and get a name. The electronic job follows, as the record. Five minutes in a queue don't matter for a dripping tap. They matter for a flood.

## Part 4 (229 words, about 1.5 min)

### The job that went backwards

**MARK:** Next, messages in the wrong order. An engineer is in a basement, with no signal. At ten to twelve, she presses "on site". At twenty to one, she finishes, and presses "complete" in the car park. That message leaves at once.

The first message is still waiting in a queue. It arrives at five past one.

If your system simply keeps the last message that arrived, a finished job goes back to "attended". Somebody phones to ask when she's coming.

This is ordinary behaviour, not bad luck. So plan for messages that come late, and for messages that come twice.

### Four fields

**MARK:** Four fields in every message solve most of it.

First, a message number that never changes. If the same number arrives again, ignore the copy. Second, your job number. Third, the time when it happened, with the time zone. And fourth, the time when it arrived, written by your side.

Then sort by the time when it happened, not when it arrived. Convert all the times to one zone first. Otherwise, a later-looking time from another country can really be the earlier one. And keep every message in a log, even the ones you reject.

One weakness remains. The time comes from the engineer's device. If that clock is wrong, the order is wrong. So report messages from the future, and messages that arrive many hours after the event.

## Part 5 (329 words, about 2.2 min)

### Six jobs, one query

**MARK:** The article has an illustrative query that reads this log. It ignores the copies, takes the newest event for each job, translates it, and compares it with your status.

We tested it on six invented jobs and twelve messages, in a small database. We didn't run it on any CAFM product. And use it as a check. Don't let it update your system directly. For that, use the import or the interface that your product supports.

Three of the six jobs agreed. One should have said "Reported done". One had a status that wasn't in the map, "awaiting access".

And one had no message at all. That's the job to phone about. Nobody has said no. Nobody has said anything.

### The morning list

**MARK:** But a log shows only what arrived. It can't show what was never sent. So ask the contractor for one plain list each morning. Every open job for you, with its status. And the finished ones that you haven't closed yet.

Compare it with yours, and you'll find three kinds of difference.

Only you have the job. It never arrived, or it was rejected. Phone now, then send it again.

Only they have it. Perhaps the number is wrong, or the job was cancelled, or somebody ordered it by phone. Ask who ordered it, before the invoice comes.

Or both have it, and the status differs. Correct the status, then find the cause.

**CHALLENGER:** We'll have a live interface. Surely we don't need a daily list as well?

**MARK:** You need it most on the day when the interface stops. An interface that stops makes no noise. A quiet day and a dead connection look the same. So keep the list. And raise an alert when no message at all has come from a contractor for longer than usual.

Make sure that both lists cover the same jobs, and the same moment. If theirs is from seven o'clock and yours is from nine, some differences are only two hours of work.

## Part 6 (146 words, about 1.0 min)

### Practise the bad days

**MARK:** Before you go live, test the bad days with each contractor. Send the same message twice. Send "complete" before "on site". Cancel a job when the engineer is already there. Switch the connection off for one hour, and see if everything catches up. And try the night when the clocks change.

Let the contractor see the results. Their side has the same problems. Often, one person there has been correcting them by hand for years.

After that, count a few things each month. Jobs with no answer after one hour. Differences in the morning list. The usual delay between "happened" and "arrived". And unknown statuses. Discuss the trend, not one bad day.

When a contract ends, stop the route on purpose. Finish the open jobs, collect the last list, and remove the logins and keys. Keep the message log for as long as your rules say.

## Part 7 (126 words, about 0.8 min)

### One list tomorrow

**MARK:** You can do the first test tomorrow, before any project starts. Ask one contractor for their list of your open jobs. Put it beside yours, and compare the two by hand.

If they agree completely, you may not need an interface at all. If they don't, you've just written the first page of your requirements. And you may have found a job that both sides were waiting for.

### Close

**MARK:** Both queries, the status table and eight tests for your contractors are in the article on the SCAITECHS website.

And the door? Somebody checked the evidence, and then closed the job. In both systems.

**NARRATION:** Thanks for watching. The jobs, times and messages were invented. Test the queries and every route on your own systems before you go live.
