# Test an Alert on Past Data Before You Switch It On: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; BI = "B I"; SQL = "sequel"; KPI = "K P I". Read at about 150 words a minute.

Spoken words: 1454. Estimated runtime at 150 wpm: 9:42 plus a 20 s end card.

## Part 1 (87 words, about 0.6 min)

### Hook

**NARRATION:** Ping. Overdue jobs, forty-one. Ping. Forty-two. Ping. Forty-three. By lunch, the shift manager has five messages about one problem. By Friday, the phone is face down on the desk.

The alert works perfectly. Nobody reads it any more.

**ADA:** I'm Ada, an AI-generated presenter, and the figures in this film are invented.

You'll learn how to test an alert on your own past data, before you switch it on. You'll count the false alarms, turn five messages into one, and write a message that people can act on.

## Part 2 (243 words, about 1.6 min)

### What is an alert for?

**ADA:** An alert interrupts a person. That's worth it only if the person can do something now, which they wouldn't do otherwise.

We're talking about alerts on a figure, such as the number of overdue jobs. And there's a firm limit here. Don't use a report alert for danger to people. Gas, fire, or somebody trapped in a lift. Report data can be hours old. Those cases need their own alarm systems, chosen by a competent person.

Before you choose a number, write four things. What does the figure measure? Who gets the message? What do they do? And how quickly? If the answer to the third question is "they take note", you don't need an alert. Put the figure in a report.

### Replay twenty days

**ADA:** Thresholds are often chosen in a meeting, because forty is a round number. Your own history can do better.

Take the morning figure for the last twenty working days, or more. Ask the person who runs the shift to mark each day when a message would have been welcome. They do it from memory and notes, before they see any threshold. Otherwise, the number will influence the answer.

In our example, four of the twenty mornings were bad enough. The shift manager wanted a message on those four.

Now replay the days against several limits, and count three things: the messages, the ones that weren't needed, and the bad days that were missed. The article has a query that does this.

## Part 3 (181 words, about 1.2 min)

### Too many, or too late

**ADA:** Let's walk through the results. With a limit of thirty-five, there are eleven messages. Four are useful, and seven aren't needed. That's more noise than news, and people soon learn to swipe it away.

With forty, the round number from the meeting, there are six. Two of them aren't needed.

With forty-three, there are four messages, and all four are useful. No bad day is missed.

With forty-eight, there are only two. They're both useful, but two bad days pass in silence. The phone is quiet, and the shift manager still has a problem.

**CHALLENGER:** So forty-three is the perfect number. Can we switch it on now?

**ADA:** Don't fall in love with it. It fits these twenty days perfectly, because we chose it with these twenty days. Test it on another period first.

And if two limits are close, ask which mistake costs more. Is it one message too many? Or a bad day that nobody saw? That's a question for the team, and not for the database. The replay gives you the numbers. People decide which mistake they can live with.

## Part 4 (280 words, about 1.9 min)

### Five crossings, one problem

**ADA:** Now the phone that never stops. If you read a figure many times a day, it moves up and down around the line. Each crossing can send a message.

We took twenty-four invented readings, with a limit of forty. Ten of them are above the line. The figure crosses it upwards five times. But there was only one real problem, from reading eight to reading sixteen.

Two simple ideas find it.

The first is to wait. Send a message only when three readings in a row are above the limit.

The second is a lower line for the end. When the alert is on, it stays on until the figure falls below thirty-five. While it's on, no new message goes out. A heating thermostat works with the same idea. It doesn't switch at exactly one temperature.

### The price of waiting

**ADA:** Put the three rules side by side, on the same readings. If you send a message at every reading above forty, you get ten. At each upward crossing, you get five. With the wait and the lower line, you get one.

But that calm has a price, and it's time. The problem starts at reading eight. The message comes at reading ten, two readings later.

Can you accept that? For a daily decision about staff, two hourly readings are fine. For an emergency queue, they aren't. There, one job that nobody has accepted is already enough.

The article has the query that remembers the state. It needs readings that are numbered without gaps. If one is missing, it stops there, without an error. So check that first. And if you use another database, a few words in the query change. The article shows them.

## Part 5 (306 words, about 2.0 min)

### What can your tool do?

**ADA:** Before you design the perfect rule, check what your tool offers. We read the Power BI documentation in December 2026. These limits change, so read it again.

Power BI has two kinds of alert. The first is a dashboard alert. It works on a card, a gauge or a KPI tile, with a number that refreshes. The message goes only to the person who set it.

It's checked when the data refreshes. While the figure stays past the limit, it can repeat every hour, or every twenty-four hours, as you choose. It doesn't repeat for a value that hasn't changed. And we found no rule for waiting in the documentation. If the message must reach other people, Microsoft describes a link to Power Automate.

**CHALLENGER:** And if the person who set it leaves the company?

**ADA:** Then the alert has lost its owner. It can't be handed over, so somebody has to create it again. Put that on the list for the last day, next to the laptop and the keys.

The second kind is called Activator, and it can watch a visual in a report. It can write to people you choose, and it can wait until a condition has been true for some time.

By default, it asks Power BI for new data once an hour. So a message can come up to an hour late. You can change that interval.

Activator itself has been generally available since November 2024. But Microsoft's page still calls alerts on Power BI reports a public preview. It needs suitable Fabric or Premium capacity. The pages differ on the size, so ask your administrator.

There's also a way that works with any tool. Calculate the state in your database, and store it as a zero or a one. The alert watches that simple value, and you can test the rule.

## Part 6 (218 words, about 1.5 min)

### A message for the stairs

**ADA:** Imagine the reader on a stair, with a phone in one hand. The message says, "Alert, threshold exceeded." Now they need a laptop.

Here's a better one. "Forty-seven overdue jobs. The limit is forty. Above the limit since ten o'clock. Most are in plumbing. Please move one engineer, or call the shift manager by two."

It has the figure, the limit, the start, the largest cause, and the action. Where the tool allows it, send it to a role, or a shared mailbox. Then a holiday can't silence it, and nobody has to open a laptop to understand what's wrong.

### Is it still alive?

**ADA:** Work changes, and a threshold doesn't. So keep a small log. Write the date of each message, and one answer from the reader. Did you act on it, yes or no?

Read it every three months. If fewer than half of the messages led to action, raise the line, or wait longer. Half is our suggestion, not a standard.

And if there was no message for three months, send a test. A silent alert and a broken alert look the same. So test each one on purpose, at least twice a year, and make sure that the message reaches a real phone.

And if a bad day came without a message, replay that day, and find out why.

## Part 7 (139 words, about 0.9 min)

### One alert tomorrow

**ADA:** Tomorrow, take one alert that you already have. The one that everybody complains about is a good choice.

Ask the person who receives it one question. "What did you do after the last message?" If they can't remember, you have your answer.

Then take twenty past days, and ask them to mark the ones that mattered. Replay your limit. After that, you'll know more than the meeting did.

### Close

**ADA:** The queries, the table of limits, and a checklist for the first day are in the article on the SCAITECHS website.

A good alert is like a good colleague. It speaks rarely, and people look up when it does.

**NARRATION:** Thanks for watching. All the figures were invented. We tested the queries in one small database only, so test them, and every alert, on your own system before you rely on it.
