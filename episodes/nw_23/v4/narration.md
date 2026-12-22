# Maximo Monitor 9.2 Without the IoT Platform: What You Gain, What You Lose and How to Decide: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; MQTT = "M Q T T"; CSV = "C S V"; TLS = "T L S"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1438. Estimated runtime at 150 wpm: 9:35 plus a 20 s end card.

## Part 1 (89 words, about 0.6 min)

### Hook

**NARRATION:** For years, a team that wanted a few sensor dashboards in Maximo had to run a whole messaging platform to get them.

In version nine point two, IBM turned that around. Maximo Monitor can now run on its own. And it's the IoT tool that needs Monitor.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn what goes away, what stays, how data arrives without live messages, and one question that settles it for each type of device.

## Part 2 (145 words, about 1.0 min)

### Who needs whom

**MEI:** Maximo Monitor watches your equipment. It takes readings, draws trends and raises alerts.

Up to version nine point one, it couldn't be installed alone. It needed the suite's IoT tool, which receives messages from sensors in a light language called MQTT. The IoT tool needed Kafka, a system that carries streams of messages. So you installed three things to look at one chart.

IBM's release page for Monitor nine point two, from June 2026, ends that. The IoT Platform is now optional. The data goes into Monitor's own database. And devices and gateways still sign in the way they did before.

**CHALLENGER:** So the IoT tool is dead?

**MEI:** No. It's optional, which is different. IBM's catalog of the seventeenth of December 2026 still contains it for nine point two. If you need live sensor messages, you still install it. The installer just wants Monitor there first.

## Part 3 (162 words, about 1.1 min)

### What doesn't go away

**MEI:** Before anybody deletes a server, three cautions.

DB2 stays. IBM's installer asks for a DB2 database for Monitor nine point two, and says nothing else is supported for it. That's true even when Maximo Manage runs on ORACLE or SQL SERVER.

MongoDB stays as well. Monitor's IoT part has stopped using it. The suite itself hasn't.

And then there's Predict, the tool that estimates failures. Here IBM's own sources disagree. The release note says Predict no longer depends directly on IoT. The interactive installer, in December 2026, still offers Predict only when you select both IoT and Manage. If you want Predict without IoT, ask IBM Support which installation route it supports. Get the answer in writing, before the design is signed.

How much do you save? A post on IBM's community site, from August 2026, says about half the infrastructure if you use files only. That's an estimate in a blog. Measure your own cluster before you promise anything to finance.

## Part 4 (290 words, about 1.9 min)

### Data without live messages

**MEI:** So if there are no live messages, how do the readings get in?

By file. An ordinary CSV file, the kind any spreadsheet can save. Each row has a time, a device, and at least one reading or event. You upload it by hand, or a gateway does it for you. A gateway is a small collector that sits near the machines.

Monitor checks the file, loads it, and gives you a list of errors.

Two rules matter for your design. A file can be at most fifty megabytes. And you can use a file name only once for the same type of device, so put the date and time in the name.

### Do the sum first

**MEI:** Let's try it with an invented site. Four hundred devices, one reading a minute. Each row is about a hundred and twenty bytes, which is one short line of text.

In a day, that's five hundred and seventy-six thousand rows. About sixty-nine megabytes. Too big for one file.

In an hour, it's twenty-four thousand rows and just under three megabytes. Easy. Twenty-four files a day.

But look at what you've traded. With a file every hour, a reading can be sixty minutes old before it even leaves the site. With a file every fifteen minutes, it's fifteen. With one every minute, it's one. Loading time comes on top.

### The one question

**MEI:** So here's the question. Ask it for each type of device. If this reading is an hour old, does anybody act differently?

For energy use, running hours or a slow rise in temperature, usually not. For a trip alarm, yes.

And if it's about safety, it belongs in the control system of the plant, designed by a competent person. Monitor isn't a safety system, with or without live messages.

## Part 5 (213 words, about 1.4 min)

### Live is not the same as complete

**CHALLENGER:** Surely live is always better? If I can have it, why wouldn't I?

**MEI:** Because live messages have a memory problem.

In nine point two, a gateway can have a list of places to send to. Live first, then file storage. If the live route fails, it moves down the list. That's a good design. But read the small print in IBM's lab.

The gateway needs about four minutes to notice that the live route is down. IBM warns that readings from those minutes can be lost. After that it works with files, and tries the live route again every sixty minutes.

Put that on our invented site. The live connection drops for three hours, while the rest of the network is fine. The gateway notices after four minutes. One more minute passes before the first file. So the chart has a hole of five minutes, right at the moment something went wrong.

The fix was simple. The team kept a local record on the plant controller for twenty-four hours, and filled gaps from it by file. For the energy meters, they gave up live messages completely.

In IBM's own exercise without IoT, the gateway writes a file every minute. That can be simpler than a live link that keeps breaking, and more complete.

## Part 6 (254 words, about 1.7 min)

### Upgrade in the right order

**MEI:** Perhaps you already run both, on nine point one. You can keep both. But the order has changed.

Monitor goes first, and IoT follows. IBM's installer refuses a mix of old and new. The direct path to nine point two starts from nine point one, or from the earlier nine point two feature channel.

Your existing data is moved by IBM's scripts, including device attributes and configuration. That's good news, and it still deserves a rehearsal on a copy. Count the devices, the attributes and the readings, before and after. And keep a backup that you've actually restored once.

If you're installing fresh, without IoT, there's a small trap. IBM Support has a page from June 2026 about what it calls minimal mode. A new installation in that mode needs one role set by hand, or some functions don't work. You need an IBM sign-in to read the steps. The link is in the article.

**CHALLENGER:** Can we take IoT out in the same weekend?

**MEI:** Please don't. Those are two projects. The public sources behind our article don't describe how to remove IoT from a running Monitor that still receives live data. Confirm the steps with IBM Support.

A calm order looks like this. Upgrade both, and compare the data for some weeks. Move one type of device to files, with both routes side by side. Find out what else uses the IoT tool or its Kafka. Stop the last live device, and watch for a month. Then plan the removal, with a way back.

## Part 7 (125 words, about 0.8 min)

### The sensor that says nothing

**MEI:** One mistake is possible on both routes. A sensor that has stopped sending looks exactly like a calm one. A flat line, no alerts, everybody happy.

Monitor nine point two has an alert for that, called No Data. It fires when nothing has arrived for a time you choose, and it can create an alert in Manage.

If you use files, set that time longer than two file periods. With a file every hour, two and a half hours is a fair start. Shorter than that, and you'll be woken up by a file that was only a little late.

The other mistake is the error list that nobody opens. Monitor tells you which rows it refused. Give that list a reader, with a name.

## Part 8 (160 words, about 1.1 min)

### Tomorrow morning

**MEI:** Tomorrow morning, make a list of your device types. Not every device, just the types. Beside each one, write how old a reading may be before somebody would act differently.

Then add the rows for each day, and see how many files that makes.

Finally, ask who else reads from the suite's Kafka. If nobody knows, that's your answer about removing it. Not yet.

### Close

**MEI:** Two free files on the SCAITECHS website will help. An Excel planner works out the rows, the file sizes and a suggested route for each type of device. And a small Python program checks a file before you upload it, and cuts a big one into parts. It never changes your original.

You may find that most of your sensors were never in a hurry. They were just given an express ticket.

**NARRATION:** Thanks for watching. The site was invented, and IBM's documents for this design are still growing, so confirm each point for your own release.
