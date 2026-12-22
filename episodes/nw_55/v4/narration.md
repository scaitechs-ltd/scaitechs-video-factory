# Rolling Out Maximo Mobile: Offline Work, Devices and Data: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; IT = "I T"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1467. Estimated runtime at 150 wpm: 9:47 plus a 20 s end card.

## Part 1 (91 words, about 0.6 min)

### Hook

**NARRATION:** "Just delete the app and install it again."

It's the friendliest advice in IT. With Maximo Mobile, it can erase a day's work, because work that hasn't been sent may exist in only one place: that phone.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

In the next few minutes, you'll learn what offline really means, how much data each device should carry, how to choose devices, and how to grow from a pilot to every team without losing a job.

## Part 2 (322 words, about 2.1 min)

### A new project

**MEI:** Maximo Mobile is IBM's app for people who work away from a desk. It replaces Maximo Anywhere, which works only up to version eight point eight of the suite.

Nothing converts a customised Anywhere app. You deploy Mobile as new. So plan it as a new project, not as an upgrade.

Four questions shape it. Which people go first? Where is there no signal? What must each device carry? And who owns the devices?

Begin with one role. Technicians are the usual choice. They gain the most, and they give the app its hardest test.

### The life of a job without a signal

**MEI:** Offline is a promise in three parts. The data is on the device before the signal goes. The device keeps the changes while there's no signal. And later it sends them, and the server accepts them.

That last part causes the surprises.

A technician finishes a job in a basement at ten in the morning. The phone finds a signal at four in the afternoon. Only then does Maximo Manage, the main system, apply its rules. And it can say no.

Perhaps the office closed the work order at lunchtime. Perhaps a rule wants a field that the app never asked for.

**CHALLENGER:** Surely the app handles all of that by itself?

**MEI:** It sends the work. It can't settle a disagreement between two people. A refused record needs a person to correct it.

So create the trouble on purpose, in a test. Change a work order in the office while the technician has it offline. Let two people record work on the same job. Let the battery die before the data goes. Sign out with unsent work.

It's much nicer to meet these problems on a Tuesday with coffee than in a plant room with a customer.

And if something does get stuck, IBM Support says to look at the cloud icon. It shows the number of errors. Read them, and collect the diagnostics, before anyone clears data.

## Part 3 (376 words, about 2.5 min)

### What each device carries

**MEI:** A device holds two kinds of data. Work data is what one person needs today: their work orders, their tasks, their assets.

Supporting data is the lists behind the fields. All the assets, all the locations, all the failure codes.

Work data is small. Supporting data isn't. If you do nothing, every asset at every site can travel to every pocket.

So count first. How many open work orders does your busiest person have? How many assets does each site have? The article gives you read-only queries for both.

If one person has nine hundred open work orders, that isn't a mobile problem. It's a backlog, and Mobile is about to make it very visible. Clean it before the pilot.

### The morning queue

**MEI:** Now a worked example. This depot is invented.

A hundred and twenty technicians all start at seven. They share one network link of a hundred megabits a second, and in practice they get half of it. That's about six megabytes a second.

Each device needs sixty megabytes. Together, that's seven thousand two hundred.

The last technician waits about nineteen minutes. That's a lot of tea.

Now cut the lists, so that each device carries only its own sites. Twenty megabytes, not sixty. The wait falls to about six minutes.

Split the start into two groups, at different times, and each group waits about three minutes.

Same network. Same phones. Less luggage.

This counts the network only. The server needs time too, so measure with real devices.

**CHALLENGER:** Does every phone have to build those lists each morning?

**MEI:** No. IBM offers a preloaded database, a prepared copy of the supporting data. A scheduled task builds it on the server, and each device downloads it.

Check that the last build worked. And if you're on version nine point two, install Manage patch nine point two point three or later first. It corrects a memory leak in that task.

### One trap on DB2

**MEI:** There's one known trap if your database is DB2. An IBM technical note describes two relationships that used a row limit only Oracle understands. On DB2, they broke the mobile synchronisation.

The note describes versions nine point zero and nine point one. But your own relationships can hide the same old wording. There's a query in the article that finds it.

## Part 4 (329 words, about 2.2 min)

### Watch a shift before you buy

**MEI:** Before you choose a device, go and watch a shift. Gloves, rain, bright sun and ladders will tell you more than a data sheet.

You have three choices. One device for each person costs the most, but every piece of unsent work has a clear owner.

Shared devices are fewer, and suit shifts and stores. But test what happens when somebody signs out with unsent work.

Personal phones cost nothing to buy. They bring many models to support, and they need written privacy rules.

IBM publishes its minimums. On the twenty-second of December 2026, the page said Android eleven, or iOS fourteen point three, and three gigabytes of memory. Windows ten and eleven are listed too, with conditions.

The page doesn't say which release it describes. So read it again on the day you order.

And a minimum isn't a target. Buy devices that will still receive security updates in four years.

### If a phone is lost

**MEI:** Security belongs in the first week. These devices hold addresses, asset data and sometimes personal data.

A device management tool can demand a screen lock and wipe a lost phone. But a wipe also removes unsent work. So write down who may order it.

### One field, one hour

**MEI:** Then come the requests. "Could we add just one more field?"

Let's go back to our invented depot. A hundred and twenty technicians, six jobs a day, five seconds to fill in the field. That's one hour of work, every day, for one field.

So ask what happens without it. Sometimes the honest answer is: nothing.

Also remember that a field on a classic Maximo screen doesn't appear on the phone by itself. Mobile screens are changed in a separate tool. Give each version a number and a reason, and test it on pilot devices first.

And if you're training people now, train them on the nine point two screens. The task list has changed, and a technician now changes the status of a task on its details page, not in the list.

## Part 5 (242 words, about 1.6 min)

### The pilot that went too well

**MEI:** Now, the pilot. Here's another invented story.

A team ran its pilot at the main office. No faults. Everyone was delighted.

In the first real wave, thirty-one jobs were refused in three days.

Why? The office had a good connection, so nobody had ever worked offline. And the office staff closed jobs at noon, while the technicians still had them open.

The team made three repairs. They tested in flight mode. They agreed that only the technician completes the job. And they checked refused records every afternoon.

So choose a pilot site with a poor signal, and invite a sceptic. Enthusiasts forgive too much.

**CHALLENGER:** When do we know that we can go to the next team?

**MEI:** When the evidence says so, not when the calendar does. Put a gate between the waves.

No critical fault is open. Somebody checks unsent and refused records every day. Each shift has a named person to call. A lost device has been wiped in a test. And the paper fallback is printed.

My favourite gate is softer. Ask the last group whether they'd go back to the old way. If they say yes, you aren't ready.

For our depot, an example plan has twelve people in the pilot, then forty, then sixty-eight. Sixteen weeks in all, including the preparation.

Measure three things before and after. The time from finished work to a completed record. The share of jobs with readings. And the number of refused records.

## Part 6 (107 words, about 0.7 min)

### Tomorrow morning

**MEI:** So, what can you do tomorrow morning?

Tell your support desk one thing: nobody reinstalls the app until the errors on the cloud icon have been read.

Then find your busiest technician, and count their open work orders.

Then walk to the place with the worst signal in your building. Stand there with a phone in flight mode, and try to finish a job. That's your real test room.

The article on the Sky Tecks website has the queries and a roll-out checklist in Word, with six gates.

**NARRATION:** Thanks for watching. Mobile projects fail in the basement, not in the meeting room. So start in the basement.
