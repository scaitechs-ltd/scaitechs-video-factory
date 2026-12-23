# No New Jobs on Mobile: A Stopped Integration Queue After an Upgrade: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1547. Estimated runtime at 150 wpm: 10:19 plus a 20 s end card.

## Part 1 (145 words, about 1.0 min)

### Hook

**NARRATION:** Monday morning. An engineer sits in his van, with the engine off, and looks at his phone.

No new jobs.

He refreshes. No new jobs. He turns the phone off and on again, because that's what we all do. No new jobs.

For about a minute, it's the best Monday of his life. Then his supervisor rings. "Why haven't you started?"

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the source is in the article. The whole incident is invented for teaching. The organisation, the people, the figures and the times aren't real.

But the pattern is one that you can meet on any maintenance platform with queued interfaces. So let's follow it, from the first call to the last check. There are two faults hiding in this story. See if you can find the second one before I tell you.

## Part 2 (181 words, about 1.2 min)

### The upgrade went well

**ADA:** Here's the situation. A maintenance team looks after about four hundred buildings. Over the weekend, they moved from Maximo 7.6 to Maximo Application Suite 9.2. On Sunday, everybody was pleased. The upgrade ended well.

The engineers don't work inside Maximo. They use a mobile app from another supplier. A work order leaves the suite through an outbound interface, and lands on the engineer's device. When the job's done, it comes back through an inbound interface.

So there's a road in each direction. And on Monday morning, the supervisors ring the help desk. Nothing new has come down the road since Sunday evening.

Now the interesting part. Somebody looks in the suite, and this morning's jobs are all there. They were raised, they have numbers, and they look perfect. They're just not on the phones.

**CHALLENGER:** So the mobile app is broken. Call the supplier.

**ADA:** That's the natural first thought. But be careful. When a letter doesn't arrive, you don't start by blaming the letter box. The letter might never have left the post office. So first, somebody has to collect the facts.

## Part 3 (239 words, about 1.6 min)

### Twenty good minutes

**ADA:** The ticket is a P1. That's critical, because a core process has stopped for most of the field users. The only way around it is to pick up the phone and read the jobs out, one by one.

The help desk is level one. And level one has a very clear job. It doesn't repair the interface. It collects the facts, and it has twenty minutes.

First, the impact. Is it one engineer? One region? One type of job? In our story, it's all of them. Every region, and every type of job. That tells you a lot, because it means that nobody's phone is the problem.

Then, since when? About seven o'clock the evening before.

Then, evidence. Three work order numbers that should be on a device, and aren't. Screenshots of the app. And the time of the last job that did arrive.

And then the best question in all of IT support. What changed?

Well. We upgraded the whole system at the weekend.

### Send it to the right place

**ADA:** So level one sends the ticket straight to level three, and tells the person responsible for critical incidents.

It could have tried a few things first. Restart something, perhaps. It feels helpful. But every experiment costs minutes, and it can disturb the evidence.

In this story, nobody guesses. After twenty minutes, level three has everything that it needs, and it hasn't had to ask a single question twice. That's a very good twenty minutes.

## Part 4 (289 words, about 1.9 min)

### The queue

**ADA:** Level three doesn't look at the phones. It looks at the queue.

When Maximo sends work orders to another system, they can wait in a line, and leave one after the other. This line is a sequential queue. It sends every message strictly in order.

And there's a good reason for that. Imagine that a job is created, then changed, then cancelled. You want those three messages to arrive in that order. If "cancelled" arrives before "created", you'll have a very confused engineer.

But there's a price. Think of a narrow road with one lane. If the first car breaks down, nobody behind it moves. It doesn't matter that the other cars are fine.

In our story, about one thousand, eight hundred and fifty messages are waiting. And nothing has moved since four minutes past seven on Sunday evening.

**CHALLENGER:** One thousand, eight hundred and fifty failures? That's a disaster.

**ADA:** No. And this is the most useful sentence in the film. It's one failure, and a very long line behind it. So don't read all of the messages. Read the first one.

### The first car

**ADA:** The first message has an error. It's an authentication error. In plain English, the mobile app said, "I don't know who you are."

Now, the address and the settings that Maximo uses to send data out are called an endpoint. And during the upgrade, that endpoint had been created again. With default settings.

The mobile app needs two special things in there. An API key, which is like a password for software. And a custom header, a little extra label on every message. Neither of them had been carried across.

So Maximo knocked on the door, without a key. The door stayed shut. And everybody behind waited politely.

## Part 5 (143 words, about 1.0 min)

### The second fault

**ADA:** Did you find the second fault? Here's a clue. When a message fails, shouldn't something try again?

Yes. There's a scheduled job in the background for that. In Maximo, it's called a cron task. This one retries the messages that failed. During the cutover, somebody had switched it off. And nobody had switched it on again.

**CHALLENGER:** Who switches off a thing like that?

**ADA:** Somebody careful, probably. It can make good sense to keep things quiet while you're moving. The mistake wasn't switching it off. The mistake was that no list said, "Switch it on again."

So keep these two apart in your mind. The first fault stopped the messages. The second one meant that nothing was even trying to send them again. If you correct only the first, the line may not move by itself. And the next failure will just sit there.

## Part 6 (409 words, about 2.7 min)

### Repair it, in the right order

**ADA:** Now they know. The temptation is to run to production and correct it in ten seconds. They don't.

They correct the endpoint in test first, and see that it works. Then they correct it in production, as an emergency change, approved by the owner of the service. Emergency means fast. It doesn't mean secret.

Then they send the first message again, the one that was blocking the road. It goes through. They switch the retry job back on. The next one moves. And the next.

Meanwhile, somebody's still on the telephone, reading out the urgent jobs. And the supervisors have been told when to expect the devices to wake up. That costs one message, and it saves a lot of phone calls.

In our story, the queue is empty about forty minutes after the repair.

**CHALLENGER:** Empty queue. Close the ticket.

**ADA:** Not yet. An empty queue isn't the end.

An empty queue tells you that the messages left. It doesn't tell you that each one arrived once. And after you've sent something again, there's a question that you have to ask. Has any job arrived twice?

Think about what that means on the ground. Two engineers, in two vans, at the same door, for the same dripping tap.

So they take the list of what was sent, and compare it with the list of what the mobile app received. Line by line. In this story, there are no duplicates. Now they can say that it's solved.

The ticket goes down to a P3, because they still have to deal with the cause. And only after that is it closed.

### The lesson that goes on a list

**ADA:** So what's the cause? You could say, "Somebody forgot." That's true, and it helps nobody. People will always forget things at a cutover.

The better answer is that an upgrade can create configuration again, and the plan didn't know that. So four things go on the plan.

The settings of every endpoint, with the headers and the credentials, go on the cutover checklist. Not the secret key itself, of course. Just the line that says, "Check it." The check after the cutover gets a new line. "Are the integration tasks switched on?" There's an alert when a queue grows beyond an agreed limit, so that a machine rings you on Sunday evening, instead of a supervisor on Monday morning. And you write down which of your queues are sequential, because those are the ones where one bad message can stop everything.

## Part 7 (141 words, about 0.9 min)

### One question for this week

**ADA:** You don't need an upgrade to use this. This week, ask the person who looks after your integrations one question. "Which of our queues are sequential?"

If they know, buy them a coffee. If they don't, you've just found something worth knowing, on a quiet day.

Then ask who gets a message when one of those queues stops moving.

### Close

**ADA:** The article is on the SCAITECHS website, with the steps and the checklist.

And our engineer in the van? His phone made a sound. Then it made another one. Then it didn't stop for a while. He looked at the list, he started the engine, and he said goodbye to the best Monday of his life.

**NARRATION:** Thanks for watching. This incident was invented. Check how the queues work in your own version, and test every correction before you touch the live system.
