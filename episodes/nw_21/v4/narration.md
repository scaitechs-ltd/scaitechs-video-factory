# Azure-Native Integration for Maximo Application Suite: Three Designs and the Settings That Matter: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; API = "A P I"; HTTP = "H T T P"; JMS = "J M S". Read at about 150 words a minute.

Spoken words: 1390. Estimated runtime at 150 wpm: 9:16 plus a 20 s end card.

## Part 1 (74 words, about 0.5 min)

### Hook

**NARRATION:** Ninety purchase orders leave Maximo during a busy hour. Finance receives a hundred and two.

Nothing crashed. Nobody clicked twice. One setting was still on its default: ten minutes.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll get three designs that connect Maximo Application Suite to Azure, the handful of settings that cause duplicates or silence, and five tests to run before go-live.

## Part 2 (190 words, about 1.3 min)

### Where the two worlds meet

**ADA:** Azure offers a dozen ways to move a message. Maximo Manage, the part of the suite that runs your work orders and purchasing, speaks only a few of them. HTTP, the language of the web. JMS and Kafka, two kinds of messaging. And plain files.

The easiest meeting point is HTTP. So most designs put a small piece in the middle, and you own it. In Azure that's usually a Logic App, which is a workflow you draw instead of program, or a Function, which is a small program.

Behind it sits Service Bus, Microsoft's message queue. Think of a post office with a very good memory.

**CHALLENGER:** Azure has Event Hubs, and it understands Kafka. Can't the suite just use that?

**ADA:** It's a fair idea, and it can cost you weeks. Event Hubs does accept Kafka programs, from the Standard tier. But Microsoft's architecture page for the suite, dated August 2026, says Event Hubs is currently not supported for it. It names Strimzi inside the cluster, or Confluent on Azure.

You can still put Event Hubs behind your own bridge, for analytics. Just don't plan it as the suite's Kafka.

## Part 3 (314 words, about 2.1 min)

### Approved orders, once and in order

**ADA:** First design. Finance must receive every approved purchase order once, with revision two after revision one.

Manage publishes the order. A first workflow checks it, stores it in a Service Bus queue and answers straight away. A second workflow reads the queue and calls finance.

Why two? Because if the first one also waits for finance, then Maximo waits for finance too. A slow afternoon in one system becomes a slow afternoon in both.

Now the settings. You need the Standard or Premium tier, because Basic has neither of the two features we're about to use.

Feature one is duplicate detection. Every message carries an I D, and the queue drops a second message with the same I D. That only works if the I D means something. Use the order number and the revision. A random number makes every copy look brand new.

Feature two is sessions. Service Bus keeps messages in order only inside a session, so make the order number the session. All the revisions of one order then travel in single file.

### The hundred and two

**ADA:** Back to our ninety orders. The case is invented, but the mechanism is real.

The first workflow stored all ninety. For twelve of them, its answer came back too late, so Manage recorded a failure. Twenty-five minutes later, Manage sent those twelve again.

The queue should have caught them. But the default memory for duplicates is ten minutes. After twenty-five, Service Bus had forgotten it ever met them.

Ninety plus twelve. A hundred and two.

The team set the window to one day, longer than their longest retry, and repeated the test. Ninety orders. Azure lets you choose anything from twenty seconds to seven days. A longer window costs some throughput, which rarely matters for business documents and does matter for sensor data.

They also added a second lock. Finance checks the order number and revision for itself.

## Part 4 (159 words, about 1.1 min)

### When finance goes down

**ADA:** You might think a queue makes an outage harmless. Not by default.

Service Bus counts every failed delivery. After ten, it moves the message to the dead-letter queue, a side room for messages that couldn't be delivered.

And a message that's handed back is ready again at once. So if finance is down for two hours, ten tries can be gone within minutes. Your perfectly good orders end up in the room for bad ones.

There's a second effect. Once revision one leaves the queue, revision two may walk straight past it. So finance has to refuse a revision that arrives without the one before.

The cure is to stop trying. When several calls fail in a row, switch off the second workflow and raise an alert. The messages wait in the queue. When finance answers, switch it on again.

And check how long messages are allowed to live there. It has to be longer than your longest outage.

## Part 5 (344 words, about 2.3 min)

### A partner sends work in

**ADA:** Second design, in the other direction. A contractor sends finished jobs from its own system.

You don't want that traffic hitting Manage directly. So put API Management at the door. It's Azure's guarded entrance, and it checks the caller's token and the limits.

The job goes into a queue. The contractor gets the answer two hundred and two, which means accepted. Then a workflow feeds Manage at a pace it can take.

The contractor never holds a key to Maximo. That key stays in Key Vault, Azure's safe for secrets. And if the contractor comes back from a holiday and sends five thousand jobs at once, they fill your queue, and your users don't notice.

One warning. Accepted isn't finished. Tell the contractor how it will learn the final result. And when Manage itself answers two hundred, which means okay, look inside. In a bulk call, single items can still have failed.

Also store the contractor's own reference in Maximo, in a field that must be unique. Then a job that arrives twice is easy to refuse.

### One event, several listeners

**ADA:** Third design. An asset changes status, and the space planning tool, the reporting store and a mobile app all want to know.

**CHALLENGER:** That's what Event Grid is for, isn't it?

**ADA:** Often, yes. But decide what you're sending. Event Grid is good at news. It calls every listener. It doesn't promise the order, and it may deliver twice.

By default it gives up after twenty-four hours or thirty attempts. Then the event is gone, unless you named a place to keep it. Some errors it doesn't retry at all. An expired token on the listener's side can lose a whole day of events, and nobody hears a thing.

If it's work that must arrive, use a Service Bus topic instead. A topic is a queue with several readers, and each reader gets its own copy.

For news, keep the event short. Asset, site, new status, date. Then let the listener call back and read the current state. If the news arrives late or twice, it does no harm.

## Part 6 (121 words, about 0.8 min)

### Three traps on the drawing board

**ADA:** Now three things that catch people late. All three come from Microsoft's pages, as read in December 2026, so check them again.

Private networks. Your security team will probably want a private address for Service Bus, and that needs the Premium tier. Settle it with them before anybody quotes a price.

Private workflows. The Event Grid trigger runs in the public cloud, so it can't reach a private logic app. Let Event Grid write to a queue, and let the workflow read the queue.

And big messages. In the Standard tier, a message can hold two hundred and fifty-six kilobytes. One photo of a broken pump is usually bigger than that. Put the photo in Blob Storage, and send the link.

## Part 7 (188 words, about 1.3 min)

### Tomorrow morning

**ADA:** So, tomorrow morning. If you already have a Service Bus, open it and look at two numbers. The duplicate window, and the size of the dead-letter queue. Nothing empties that queue for you. If nobody can say who reads it, you've found your first job.

Then plan five tests.

Stop finance for two hours. No good order may land in the dead-letter queue.

Send the same order twice, twenty-five minutes apart. Finance gets it once.

Send one bad message. The others carry on, and somebody is told.

Change the API key while traffic is running. Nothing is lost.

And send the volume of your worst day, while real users work. They should notice nothing.

### Close

**ADA:** The article on the SCAITECHS website has the scripts, the full table of limits, and a free Excel sheet. You give it seven facts about each interface, and it suggests a service, a tier and a duplicate window.

It's a suggestion. You still have to ask finance how long they're usually down. Bring biscuits.

**NARRATION:** Thanks for watching. The ninety orders were invented, so run the test on your own queue before you trust it.
