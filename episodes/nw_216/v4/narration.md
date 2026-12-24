# From a Building Alarm to a Maximo Work Order: Filter First, Then Integrate: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; BACNET = "back net"; ASHRAE = "ash ray". Read at about 150 words a minute.

Spoken words: 1404. Estimated runtime at 150 wpm: 9:22 plus a 20 s end card.

## Part 1 (105 words, about 0.7 min)

### Hook

**NARRATION:** One tired pump, on the first hot Monday of the year. It stops. It starts. It stops. And every time, it creates a work order.

By noon, the supervisors are cancelling jobs without reading them. By Friday, somebody has switched the interface off.

And the interface did exactly what it was told.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn five questions to ask before a building alarm becomes a job in Maximo, and where each one belongs. Then, how to test your rules on old alarms, before you connect a single wire.

## Part 2 (78 words, about 0.5 min)

### The alarms that never come here

**ADA:** Before anything clever, one firm rule. Keep life safety alarms out of this design. Fire, gas, lift and medical alarms need their own approved route, to people who can act at once. Nothing in this video should delay them, group them or hide them.

Other alarms may belong there too. A refrigerant leak. A water hygiene limit. A cold store for medicines. A competent person decides what's on that list. Not the integration team, and certainly not me.

## Part 3 (160 words, about 1.1 min)

### An alarm is not yet a job

**ADA:** A building management system controls heating, cooling and pumps. When something leaves its normal range, it raises an alarm.

The Health and Safety Executive, in Great Britain, publishes principles for alarms in industrial plants. One of them fits buildings beautifully. Every alarm should be useful to the person who receives it, and it should have a defined response.

So start with the response. Every signal gets one of three answers.

Record it. A pump started, a door opened. There's nothing to do. Keep it for analysis.

Request work. A fan failed, or a room stays too hot. An engineer must look.

Or call someone now. That's the safety route, and it never waits for Maximo.

**CHALLENGER:** What about the alarms where nobody's quite sure what to do?

**ADA:** Then it isn't a job. If nobody can write down what the engineer should do, you'd be sending a person to look at a building and feel uncertain. Record the alarm, or remove it.

## Part 4 (191 words, about 1.3 min)

### Five questions

**ADA:** For the alarms that might need work, ask five questions, in this order.

One. Is there an agreed response? The alarm type is on a short list, with an action, a trade and a priority.

Two. Did it last long enough? A door that stays open for two minutes can warm a room. So set a waiting time for each type.

Three. Is it planned maintenance? If an engineer is working on the unit, of course it's complaining. But when the work ends and the alarm is still active, ask the questions again.

Four. Is a request already open? The tenth alarm for one pump belongs to the first request. Add a note, not a new job.

And five. Did something above it fail first? When the chiller stops, the rooms it cools get hot. Forty hot rooms, one broken chiller. Add those alarms to the chiller's request.

That last one needs a list of which unit feeds which rooms. Maximo can hold it, as locations and assets with parents. If you don't have it yet, start with the first four. In our example, they already remove most of the noise.

## Part 5 (249 words, about 1.7 min)

### Where each question belongs

**ADA:** Now, who should ask them? There are three places, and each knows something different.

The building system sees the value every few seconds. So it handles limits and waiting times. Many systems speak BACNET, a standard language for building equipment, published as ASHRAE Standard one three five. Its alarms can include a time delay: the condition must last some seconds before the alarm fires. Some also have a deadband. That's a small margin, so an alarm doesn't flicker on and off when a value sits exactly on the limit.

Use those two first. An alarm that never starts needs no filter later. Ask your controls engineer, because the names differ between products.

In the middle, the integration layer holds the list of agreed responses, and compares alarms with each other.

And Maximo knows the work: what's open, and what's planned.

For the first months at least, let the interface create a service request, not an approved work order. A person confirms the job, before anybody drives across town.

**CHALLENGER:** We've got Maximo Monitor. Doesn't it do all this for us?

**ADA:** It can receive readings, and raise its own alerts. In IBM's lab for version nine point one, a person creates the service request from an alert, with a button. In the nine point two lab, two types of alert have an option that creates an alert in Manage. An alert there isn't a work order yet. So the five questions stay the same. Only the place of the filter changes.

## Part 6 (194 words, about 1.3 min)

### Five hundred alarms

**ADA:** Let's run it. The numbers are invented. One building, one week, five hundred alarms. With no filter, that's five hundred work orders.

Agreed response? Three hundred have none. Pumps that started, doors that opened. Two hundred left.

Long enough? Ninety cleared by themselves. A hundred and ten.

Planned maintenance? Twenty came from one air handling unit, during its service. Ninety.

Already open? Sixty repeat a fault that has a request. Thirty.

Same cause? Twelve rooms got hot minutes after the chiller stopped. Eighteen.

Eighteen requests in a week. A person can read every one of them, and even think about it.

And the other four hundred and eighty-two aren't hidden. Each one is still recorded, with the reason for the decision.

### The pump that kept asking

**ADA:** That record matters, because filters can be wrong. Here's an invented pump that asked for help sixty times. The same short alarm, for three weeks. Each one cleared within the waiting time, so the filter wrote it down and did nothing. Politely. Correctly. Then the pump failed.

Nobody had counted them together. So add a counting rule. For example: more than ten short alarms from one asset, in one week, create one request.

## Part 7 (207 words, about 1.4 min)

### Test on old alarms

**ADA:** You can test all this today, without connecting anything. Export a few weeks of alarm history. With the article, there's a small Python program that applies the rules and prints the counts, and a sample of five hundred alarms to try first.

Change one waiting time. Run it again. Look at the difference.

It has limits. It can't see your open requests, so it treats an alarm as a repeat for seventy-two hours. And it doesn't check whether an alarm is still active after planned maintenance. Your real interface must do both.

Then comes the important part. Sit down with an experienced engineer, and read the alarms that your rules removed. One real fault in that list is worth more than a good percentage.

### When it goes quiet

**CHALLENGER:** If the alarm clears, can we close the request automatically?

**ADA:** No. A pump can restart, and fail again in the night. An alarm that stops doesn't mean a fault that's repaired. Add the time to the log, and let the engineer decide.

And be suspicious of silence. If a building normally sends seventy signals a day, and today sends none, it hasn't suddenly become perfect. The link is probably broken. Send one test signal every hour, and raise a request when it's missing.

## Part 8 (220 words, about 1.5 min)

### Tomorrow morning

**ADA:** Tomorrow morning, choose one building and ten alarm types. For each type, write one sentence: what should the engineer do? If you can't finish the sentence, cross it out. That's progress too.

Then match each point name to a Maximo asset. This often takes the longest. A name like L three, A H U seven, S A T means nothing to Maximo until somebody links it. Keep that list in one place, with an owner.

Replay your old alarms. And when you do go live, create service requests only, for three months, and review the counts with the engineers every week.

After that, ask whether the jobs were useful. The article has a query for it. Twenty requests from one asset, and no work order? Probably a wrong limit, or a faulty sensor. Twenty requests and twenty work orders? Perhaps that asset wants to retire.

### Close

**ADA:** One alarm, one work order. It's easy to build, and it lasts about a week. Teach the interface which alarms are work, and people may still be reading its jobs next summer.

The simulator, the sample and the sources are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The figures were invented, and the sources were checked in December 2026. A competent person must decide which alarms stay on their own safety route.
