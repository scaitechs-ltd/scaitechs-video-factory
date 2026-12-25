# Run the Power BI Gateway Like a Server That Matters: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; Power BI = "Power B I"; GB = "gigabytes". Read at about 150 words a minute.

Spoken words: 1443. Estimated runtime at 150 wpm: 9:37 plus a 20 s end card.

## Part 1 (99 words, about 0.7 min)

### Hook

**NARRATION:** A server fails. Two hours later, a new one is ready. The refreshes stay down for four days.

What was missing? A key. It was in the notes of a contractor who'd already left.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, and the sources are in the article. We read Microsoft's pages in December 2026, and the story of the key is invented.

You'll learn how to look after the Power BI gateway like a server that matters. That means the right machine, a second one, a monthly update, and a key that two people can find.

## Part 2 (228 words, about 1.5 min)

### The quiet service in the middle

**MEI:** The on-premises data gateway is software from Microsoft. It runs on a machine inside your network. It lets the Power BI service reach your databases and files.

For those sources, a report in the cloud doesn't talk to your database. It asks the gateway.

It's installed in ten minutes, often by the first person who needed a report. Three years later, forty reports depend on it, and nobody remembers that it's there.

When it stops, refreshes fail, and pages with live queries show errors. But imported reports still open. They look perfectly healthy, only with yesterday's data. Your readers may not notice for days.

### What do you have today?

**MEI:** So start with a list. The Power BI service has a page for connections and gateways. For each gateway, ask some simple questions.

Which machine does it run on? Is that machine ever switched off? Who are the administrators, and are they still with you? Which version is it? And who knows the recovery key?

Look closely at personal mode. Only one person can use a gateway like that, and it normally runs on that person's own computer. When the laptop closes, the refresh fails. Microsoft recommends standard mode.

And check the database account behind each connection. It shouldn't be somebody's personal login. Create one account for reporting that can only read, and only what the reports need. When a colleague leaves, nothing breaks.

## Part 3 (281 words, about 1.9 min)

### The right machine

**MEI:** Microsoft recommends eight processor cores, eight gigabytes of memory and a solid-state disk. Take that as a start, not a promise. A domain controller isn't allowed. And a machine that goes to sleep is a bad idea. Check the current page before you order anything.

Put the gateway close to the database, because the rows travel that way first. Then watch it during the busiest hour.

Watch the disk, too. By default, the gateway writes the data to a temporary folder before it sends it on. One large refresh can fill the drive.

Your security team will ask about the network, so tell them the good part first. The gateway needs no inbound ports. It only opens connections outwards, to a list of Microsoft addresses. The gateway app has a test for those ports. Save the result, and run it again after every firewall change.

### Two are better than one

**MEI:** A cluster is a group of gateways that work as one. If one machine is down, another takes the requests. Microsoft strongly recommends this for business-critical work.

Two machines also change your maintenance. You can update one while the other works.

**CHALLENGER:** With two machines, we're safe. Isn't that enough?

**MEI:** Not quite. Keep both on the same version, because mixed versions can cause failures that come and go. If one is offline, disable it in the cluster, or remove it. Otherwise, requests may still be sent to it first. And ask where they run. Two virtual machines on one physical host fail together.

Don't assume that they share the work evenly, either. There's a setting for that, and Microsoft's page describes the behaviour without it in two different ways. So look at the logs on both machines.

## Part 4 (284 words, about 1.9 min)

### Every month, one at a time

**MEI:** Microsoft releases a new gateway version every month, and it supports only the last six. So if you update once a year, you're out of support for about half of that year. After that, the Power BI service can block refreshes and live queries from the old gateway. Warnings can appear in the refresh history during the last ninety days before that. So somebody should read that history.

And 2026 gave us a stronger reason. Microsoft changed the way people sign in to its identity service. It announced that the change would reach every tenant by the thirty-first of August. On older gateways, the sign-in may fail when you install, update or recover.

Versions from May 2026 have the correction. So do patched builds for January to April.

Here's why that's nasty. An old gateway may still run its refreshes. Everything looks fine. The problem can appear only when you try to sign in to repair it. That's the worst possible moment. So check your version now.

### A calm update

**MEI:** A calm update has an order. Update a test gateway first, if you have one, and refresh a few reports. Then save an image of the first real machine, because Microsoft says there's no rollback.

Disable that member of the cluster. Now wait about thirty minutes, so that running work can end. This is the step that impatient people skip. Then update it, enable it, and check a refresh. After that, do the second one.

Check the disk before you begin, because the update needs at least ten gigabytes of free space.

No test gateway? Then choose a quiet weekday morning, when people are there to help. Not Friday evening, and not the day before month end.

## Part 5 (257 words, about 1.7 min)

### The key

**MEI:** Now, the recovery key. You choose it when you install the gateway. You need it to move the gateway, to restore it, or to add a second member. Microsoft doesn't have a copy, and can't get it back for you.

So remember our story. The new server was ready in two hours. But without the key, the team had to build a new gateway. They entered eleven connections again, and linked twenty-three reports to them. Four days.

Put the key in the team password vault. In your notes, write where it is, not what it is.

**CHALLENGER:** And if nobody can find our key today? The gateway still works.

**MEI:** Then it's an open risk, and today is a good day to notice. Plan a new gateway, with a new key, and move the connections while the old one still works. That's an ordinary project. After a disk fault, it's an emergency.

### Practise once a year

**MEI:** And practise the rebuild once a year. A plan that nobody has tried is only a hope.

Use the test gateway, never production. Remove it from its machine, install it on another one, and restore it with the key. Refresh one report. Write down how long it took, and every question that came up.

One warning for this exercise. Don't delete the gateway in the Power BI service. Microsoft's pages don't agree about whether you can get it back. One says no. A newer one describes a preview that keeps it for thirty days. Don't rely on a preview. Only uninstall the software on the old machine.

## Part 6 (176 words, about 1.2 min)

### Four signals and one clock

**MEI:** For daily life, four signals find most problems early. Is it online? Is there free disk space? Are the processor and memory too busy for a long time? And how old is the version? The article suggests limits for each. Adjust them to your own service. For example, act when the gateway is offline twice in a row, and not at every small hiccup.

The gateway also writes its own logs: each query, how long it took, and how it ended. Microsoft offers a free Power BI template that reads them. In December 2026, that was still marked as a preview.

Before you buy a bigger server, look at the clock. Many teams start every refresh at six in the morning.

Take an invented team with twenty-four refreshes, of about ten minutes each. All at six means twenty-four at once. Now make six groups of four, every twenty minutes, from twenty past four. Only four start together. The last group starts at six, so everything is still ready before half past.

That's a very cheap upgrade.

## Part 7 (118 words, about 0.8 min)

### Tomorrow morning

**MEI:** Tomorrow morning, ask three questions about your gateway. Which version is it? Who are its two administrators? And where's the recovery key?

Write the answers on one page, with the machine names, the connections and the date of the last update. If one answer is "I don't know", you've found your job for the week.

### Close

**MEI:** Nobody thanks a gateway for working. But forty reports are leaning on it, every single morning.

The checks, the limits and the one-page record are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The team, the key story and the refresh times were invented. Check Microsoft's current pages before you order a server, and test the rebuild on your own release.
