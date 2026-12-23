# Sizing Maximo Application Suite 9.2 on Azure: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1655. Estimated runtime at 150 wpm: 11:02 plus a 20 s end card.

## Part 1 (123 words, about 0.8 min)

### Hook

**NARRATION:** Half past seven in the morning. Two hundred and eighty technicians open their tablets in the car park, and press the same button.

The system was sized with great care. For the people in the office.

Within twenty minutes, a screen that used to open at once takes nine seconds. In the car park, somebody says, "Is it the signal?" It isn't the signal.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The car park, the estates and all the workloads in this film are invented.

We're going to size Maximo Application Suite 9.2 on Azure. And we'll start with the thing that team forgot, which is to ask what people really do.

## Part 2 (330 words, about 2.2 min)

### Don't measure the furniture

**MARK:** Ask somebody how big their Maximo 7.6 is, and you'll often hear about the servers. Six Java servers, on four machines.

That tells you what somebody once bought. It doesn't tell you what you need.

Now listen to this version. Four hundred and eighty users, eleven thousand messages an hour, and nine thousand disk operations a second at the peak. That's a workload. You can size from that.

So measure for at least four weeks. Include a month end, a Monday morning, and the big run that creates the preventive maintenance work. And write down the exact peak window, because later you'll want to compare the new system with the same hour.

Count the users at the same moment, the scheduled tasks, the messages, the reports and the attachments. Look at the memory that Java still uses after it has cleaned up, because that's the real need. And save the twenty heaviest database statements.

If you're on ORACLE, check your licence before you use its diagnostic reports. They belong to a separate pack.

**CHALLENGER:** We know how many users we have. We pay for them.

**MARK:** You know how many you pay for. How many are there at nine in the morning?

Find that number twice. Sample the open sessions every few minutes. Then do a sum. A thousand logins in the peak hour, and each session lasts half an hour. That's five hundred people at once. If the two answers don't agree, find out why before you go on.

### Two things to settle first

**MARK:** Before the sums, two checks. Can your version upgrade directly? For release 9.0, IBM names the levels of 7.6 that can. For 9.2, confirm that list with IBM. If you need a step in between, measure again after it, at least the heavy statements and the memory.

And the database engine stays the same during the upgrade. ORACLE to ORACLE, DB2 to DB2, SQL SERVER to SQL SERVER. Moving from ORACLE to DB2 is a project of its own, before or after.

## Part 3 (305 words, about 2.0 min)

### From people to pods

**MARK:** Now, the suite runs in containers. A pod is one running copy of a piece of Maximo Manage. So the question becomes, how many copies?

IBM recommends separate groups. One for the screens, one for the scheduled tasks, one for integration, and one for reports. Then a heavy report doesn't push a planner out of the way.

For the screens, IBM's reference is fifty to seventy-five users for each pod, with a standard workload. It drops to thirty or forty when people do complex work in Work Order or Scheduler. It's a guideline, and it doesn't name a release, so confirm it for 9.2. And compare it with your own users for each Java server today.

Let's try our medium estate. Five hundred users at the peak. The mobile users add the load of sixty more. That's five hundred and sixty. At fifty for each pod, you need twelve, and one spare. Thirteen.

Add two for scheduled tasks, two for integration, two for reports, and one for the message queues. Twenty pods.

And there's the car park. That factor for mobile users is only a first guess. You replace it after a load test. But a guess is much better than nothing, and nothing is what our invented team had.

**CHALLENGER:** Why don't we just let it grow by itself? That's what the cloud is for.

**MARK:** It's a lovely idea. But the Manage operator owns the number of pods. An automatic scaler would argue with it over the same number. Whether you can use one is something to confirm for your release. Until then, plan a fixed size for the peaks that you know.

And more pods don't speed up a queue that works in strict order. It handles one message at a time, on purpose. If that's too slow, change the design of the interface.

## Part 4 (304 words, about 2.0 min)

### How many machines?

**MARK:** The pods need a home. The cluster runs on OpenShift, and Microsoft prefers its managed version on Azure, if it meets your needs.

Our twenty pods, with the suite's own services, ask for fifty-four processors and two hundred and sixteen gigabytes of memory. Add thirty per cent for surprises. That's about seventy processors, and two hundred and eighty-one gigabytes.

But OpenShift keeps a part of every machine for itself. So in the example, you only count eighty-five per cent of the processors, and eighty per cent of the memory.

With a machine of sixteen processors and sixty-four gigabytes, you need six. One spare makes seven. Three zones, so you round up to a multiple of three. Nine.

And notice which one came closer to the edge. It was the memory, not the processors.

The small estate has a different story. Its workload needs three machines, and a spare makes four. But Microsoft recommends two workers in each zone. Three zones, two each, six machines. The rule decides, not the work.

### Losing a machine, losing a building

**MARK:** Now, the most expensive misunderstanding in this film.

**CHALLENGER:** Ours is highly available. It says so on the slide.

**MARK:** Good. And what can it lose?

Our large estate has nine bigger machines. If one fails, eight carry on, with room to spare. But if a whole zone goes, three machines go together. The six that remain can start every pod again. But they run at eighty-two per cent of their processors at the peak, and there's no comfort left.

In the article's invented test, somebody switched off a zone. Everything restarted. And the response times doubled.

So there are three choices. Pay for twelve machines. Accept a slower service on that day. Or reduce the reports and the scheduled tasks while it lasts. It's a business decision, so somebody in the business writes it down.

## Part 5 (305 words, about 2.0 min)

### The database is waiting for the log

**MARK:** Then the database. The sums are the same for every engine. Take the processors that you use at the peak. Leave room, and add some growth. Take the memory. Take the space, with three years of growth. Take the disk speed at the peak, and add thirty per cent.

Then check the machine. Every machine has its own limit, and when you reach it, faster disks don't help.

For production, IBM asks for less than ten milliseconds between Manage and the database, and more than two hundred and fifty megabytes a second from its disks.

One warning about services. According to Microsoft, Azure SQL Database isn't supported for the suite. SQL Managed Instance is tested and supported, says Microsoft, and you confirm it with IBM.

### Ten past two

**MARK:** And please look after the transaction log. When a user saves a work order, they're waiting for the log. Not for the data. The log.

In another invented story, the active log and its archive shared one disk. Then came the big quarterly maintenance run, and it wrote three times the usual amount. At ten past two in the morning, the disk was full, and Manage stopped accepting saves.

The archive had been sized from an average day. The fix is simple. Separate places for the active log, the archive and the backup. Space for the three busiest days. And an alarm at seventy per cent.

**CHALLENGER:** Can't we give the licence team a rest until it's all built?

**MARK:** Not if you use ORACLE. In the cloud, with multi-threading on, two virtual processors count as one licence. So there are machines with the same memory, and fewer processors. The machine costs the same. The licences don't. In the article, the same two hundred and fifty-six gigabytes need sixteen licences, or eight, or four. Confirm that with a specialist before you buy.

## Part 6 (288 words, about 1.9 min)

### A size is a theory

**MARK:** So now you have a design. It's a good theory. Now try to break it.

Build it away from production first. Then run a load test at a quarter of the peak, at half, at three quarters, at the full peak, and then at a hundred and twenty-five per cent. Run it for eight hours at normal load. Then switch off a machine, on purpose, while everybody's watching. IBM expects a standard transaction to finish in two seconds or less.

Put the measured numbers back into your sums. And after go-live, look at the same peak hour as before, and at the same twenty statements.

Sometimes, the answer is to go smaller. If the database stays below forty per cent of its processors for a month, you can go down one size, after you've checked the disks and the log. So buy the long reservations after that first adjustment, and not before.

### This week

**MARK:** Here's one small thing for this week. Start counting open sessions every five minutes, and leave the job running. It's one tiny query, and it's in the article. In four weeks, you'll have a number that no salesperson can argue with.

And count the people in the car park.

### Close

**MARK:** The article is on the SCAITECHS website, with every sum, for three estates.

And our two hundred and eighty technicians? The team added two pods, made the first download smaller, and gave each team its own time to synchronise. It's still half past seven. It's still raining. But nobody's asking about the signal.

**NARRATION:** Thanks for watching. The estates and their figures were invented, and they aren't IBM or Microsoft sizing figures. Confirm the points for your own release and region with your vendors before you order anything.
