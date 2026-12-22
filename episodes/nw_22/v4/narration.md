# AWS-Native Integration for Maximo Application Suite: Why Five Minutes Is Not a Safety Net: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; AWS = "A W S"; SQS = "S Q S"; MSK = "M S K"; API = "A P I"; HTTP = "H T T P"; JMS = "J M S"; CSV = "C S V"; FIFO = "fie foe". Read at about 150 words a minute.

Spoken words: 1443. Estimated runtime at 150 wpm: 9:37 plus a 20 s end card.

## Part 1 (91 words, about 0.6 min)

### Hook

**NARRATION:** Eight in the morning. Sixty purchase orders leave Maximo for finance. Twenty to nine, somebody helpfully presses resend on eight of them.

Finance now has sixty-eight orders. And the queue in the middle was the kind that removes duplicates.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

We'll build three connections between Maximo Application Suite and Amazon's cloud. You'll see why the default settings don't fit, how to work out the right ones, and which five tests to run before go-live.

## Part 2 (211 words, about 1.4 min)

### One job for each service

**MARK:** Maximo Manage is the part of the suite that holds your work orders and purchasing. It speaks HTTP, JMS, Kafka and files. We found no ready connector in it for Amazon's own queues and events. Confirm that with IBM for your release.

So you put a small piece in between, and you own it. Usually that's API Gateway, the guarded door, with Lambda behind it. Lambda runs a small program only when there's something to do.

Then give each service one job. SQS is the queue. It holds work until it's done. EventBridge is the announcer. It tells many listeners what happened. And S three is the storage room, where files arrive.

**CHALLENGER:** And Kafka? Can the suite use Amazon's managed version?

**MARK:** Yes. It's called MSK, and in December 2026 it's one of the four Kafka providers that IBM's installer names. IBM's automation can even create the cluster. Do check the Kafka version, though. The default there is three point three point one, which is older than IBM's default for Strimzi, another provider on the list.

But first ask whether you need Kafka at all. The installer asks for it when you choose the IoT tool, or the image processor of Civil Infrastructure in Manage nine point two. Many estates use neither.

## Part 3 (323 words, about 2.2 min)

### Sixty orders, once and in sequence

**MARK:** First connection. Finance must get each approved order once, and revision two must come after revision one.

SQS has a queue type for that, called FIFO. First in, first out. You give each message a group, and inside a group the order is strict. Make the purchase order number the group. If one order gets stuck, the rest carry on.

FIFO also removes duplicates. So what went wrong in our story? It's invented, by the way. The arithmetic isn't.

At eight o'clock, all sixty orders reached the queue. For eight of them, the answer to Maximo got lost in a network fault. So Maximo showed eight failures. At eight forty, an analyst did the sensible thing and sent them again.

The queue checks for duplicates over five minutes. Not forty. Five. To the queue, those eight were new messages.

On Azure Service Bus you can stretch that window to seven days. Here, five minutes is part of the service. So the memory has to live somewhere else.

The Lambda function keeps its own list of finished orders, by order number and revision. Before it calls finance, it looks at the list. Seen it? Confirm it and skip it. The repeat test, with the same eight sent again, delivers sixty.

The list can sit in a small database table, with an expiry date some months away. And ask finance to check the same key. Two locks on one door cost very little.

### One bad message, nine innocent ones

**MARK:** Next default. By default, Lambda reads up to ten messages at a time. If one fails and your program simply raises an error, all ten go back and run again.

There's a setting that lets the function return only the failures. It's called Report Batch Item Failures. Turn it on.

With a FIFO queue, there's one more rule. Stop at the first failure, and hand back that message and everything behind it. Otherwise revision two overtakes revision one while you're being efficient.

## Part 4 (244 words, about 1.6 min)

### Make the tries last

**MARK:** Now suppose finance is down for two hours. Will your messages survive?

You can work it out. Each time a try fails, the message is hidden for a while before the next one. AWS calls that the visibility timeout. Multiply it by the number of tries, and you have roughly how long a message can hold on.

AWS advises at least six times the time limit of your function. Say the function may run for sixty seconds. Six times sixty is six minutes.

With ten tries, that's about sixty minutes. Finance is down for two hours. You lose.

With thirty tries, it's about a hundred and eighty minutes. You're through, with an hour to spare.

When the tries run out, the message moves to the dead-letter queue, a side room for messages that couldn't be handled. It's meant for bad messages. A long outage fills it with good ones. So for a planned stop, switch off the link between the queue and the function, and let everything wait.

**CHALLENGER:** So a dead-letter queue is always a good idea?

**MARK:** Nearly always. But when revision one is moved to the side room, revision two can walk past. AWS says not to use one with a FIFO queue if the exact order must never break.

So you choose. Either finance refuses a revision that arrives without the one before it. Or you leave the side room out, and set an alert on the age of the oldest message.

## Part 5 (265 words, about 1.8 min)

### One change, three listeners

**MARK:** Second connection. A work order is completed. Billing wants to know, the reporting store wants to know, and so does the customer portal.

You could send three messages from Maximo. Then a fourth listener turns up, and you're changing Maximo again.

Send one event to EventBridge instead. Each listener gets its own rule, and its own queue behind it. EventBridge tries for at most twenty-four hours and a hundred and eighty-five attempts. After that the event is gone, unless you gave it somewhere to go. With a queue behind the rule, the event is stored quickly, and the listener can be away for days.

EventBridge can also keep an archive and play it back. That's a lovely thing to have after a bad release. The replay may not keep the original order, so listeners should compare dates and ignore old news.

### Forty thousand readings before breakfast

**MARK:** Third connection. Our invented company also gets a file of forty thousand meter readings every night, by S three.

Cut it into eighty batches of five hundred. Say each batch takes twelve seconds. One at a time, that's sixteen minutes. Four at a time, four minutes.

So why not all eighty together? Lambda would do it happily. Maximo wouldn't, and neither would the people using it. The limit here is Maximo, so you set the number, and you measure. When each batch starts to take longer, you've found the edge.

Then finish with one line that a person reads. Forty thousand received. Thirty-nine thousand seven hundred and sixty loaded. Two hundred and forty rejected. If those three don't add up, the night isn't finished.

## Part 6 (108 words, about 0.7 min)

### The long weekend

**MARK:** One more default, and it's my favourite, because it's so quiet.

SQS keeps a message for four days. Suppose the program that reads the queue stops on Thursday evening, before a long weekend. Everybody's away. By Monday evening the first messages start to disappear. There's no error. They just expire.

You can set it to fourteen days. Do that, above all on dead-letter queues.

And watch the size. A message can hold one mebibyte, roughly a million bytes. Photos and drawings belong in S three, with a link in the message. These limits come from AWS, as read in December 2026, so check them before you size anything.

## Part 7 (201 words, about 1.3 min)

### Tomorrow morning

**MARK:** Tomorrow morning, look at three settings on every queue. How long it keeps messages. How long a message is hidden after a failure. How many tries it gets.

Multiply the last two. If the answer is shorter than your longest outage, you know what to fix.

Then run five tests.

Send the same order again after forty minutes. Finance gets it once.

Make the third message of a batch fail. The first two must not run again.

Stop finance for two hours. The dead-letter queue stays empty, and the main queue drains.

Put one message in the dead-letter queue, and see whether anybody is told.

And load a file with ten bad rows. The three totals must add up.

### Close

**MARK:** The article on the SCAITECHS website has the full table of limits, and a free Python program that reads the queue and keeps the list of finished orders. It has a self-test that needs no AWS account, so you can watch it handle a repeat and a failure on your own laptop.

Do that before breakfast. Then nobody has to explain sixty-eight orders after it.

**NARRATION:** Thanks for watching. The company and its orders were invented, so test these settings outside production first.
