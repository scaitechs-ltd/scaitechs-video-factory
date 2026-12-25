# Moving Reporting Services Reports to a New Home Without Losing One: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; SQL SERVER = "sequel server"; XML = "X M L"; BI = "B I". Read at about 150 words a minute.

Spoken words: 1451. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (94 words, about 0.6 min)

### Hook

**NARRATION:** Monday, seven in the morning. Sixty managers receive the same report twice. The two copies have different totals.

Nobody attacked the system. Somebody tested a new report server on Friday, and left it on.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not licensing advice, and the sources are in the article. They were read in December 2026. The teams in the examples are invented.

You'll learn how much time you have with SQL SERVER Reporting Services, how to choose a home for each report, and how to move without sending everything twice.

## Part 2 (232 words, about 1.5 min)

### No emergency, but an end

**MEI:** Microsoft has said that there will be no new version of Reporting Services after 2022. From SQL SERVER 2025, Power BI Report Server takes its place on your own servers.

Your reports aren't lost. Both products use the same report files, and Microsoft calls the existing files fully compatible.

The 2022 version is supported until the eleventh of January 2033. So if you're on it, you have time to choose. Check your exact version first, though, because older versions end earlier.

### The second clock

**MEI:** The new product has a very different clock, and it surprises people. Each release of Power BI Report Server gets security updates for twelve months only.

So after the move, somebody must update that server at least once a year. Put this in the plan and in the budget, with a name next to it.

### The licence may decide

**MEI:** The licence can also decide for you. According to Microsoft's published answers, the new server comes with SQL SERVER 2025, in the Enterprise and Standard editions.

For SQL SERVER 2022 and earlier, you need Enterprise core licences with active Software Assurance. A large reserved Fabric capacity is another route, from size F sixty-four.

There's a minimum number of cores for each server, too. If you license by user, ask about that. And ask your licensing contact to confirm your case in writing. Please don't plan a project on a sentence from a video. Not even mine.

## Part 3 (276 words, about 1.8 min)

### Four answers

**MEI:** Don't start by moving things, however good it feels. Start with a list, and give every report one of four answers.

It can stay on the 2022 version, if nothing else changes. It can move to Power BI Report Server, if the data must stay on your servers. It can go to the Power BI service, if your readers already work there. Or it can stop, because nobody reads it and nobody owns it. Then archive the file first.

The last answer is the cheapest one. A report that stops doesn't need a test. But each of the others has a price. If you stay, you get no new functions. On the new server, you get the yearly update. And in the cloud service, some functions are missing, and data on your own site needs a gateway.

### Who still needs it?

**MEI:** For that list, you need three facts. Who owns the report? How often is it needed? And when did it last run? The report server knows only the third.

The article has a query that puts them together. We tested it with five invented reports. Three had been run, so they move, and they get a test. One was called "Copy of Job history". No runs, and no owner. Ask, and then archive it.

The fifth was the year-end stock report. No runs either.

**CHALLENGER:** Then that one can stop as well, can't it?

**MEI:** No runs doesn't mean no use. The log keeps only sixty days by default. A year-end report can look dead for ten months, and be vital in the eleventh.

So raise that log setting today. And ask the finance and audit teams about their yearly reports.

## Part 4 (206 words, about 1.4 min)

### What doesn't travel

**MEI:** Now, what gets left behind?

If you move to Power BI Report Server, look for custom program files, fonts, special data drivers, and settings that somebody changed by hand in a configuration file. These live on the server, and not in the database. Copy the database, and they stay behind.

Two recent changes matter too. Since the release of May 2025, comments on reports are switched off by default, and Microsoft has announced that they'll be removed. And since September 2026, the setup no longer installs the driver for Access and Excel sources.

The Power BI service differs more. Shared data sources aren't supported there, so Microsoft's migration tool copies them into each report. Linked reports aren't kept as links. Custom assemblies and custom fonts aren't supported either. And subscriptions that take their readers from data need another form.

You don't have to open every report to find out. A report file is XML, so the article has a short script that looks for some of these signs, such as a custom assembly or a shared data source. It only reads. It can't see linked reports, because those are entries on the server, and not files. Run it only on report files from your own server.

## Part 5 (254 words, about 1.7 min)

### Six steps, and the first is a key

**MEI:** You can't upgrade Reporting Services in place to the new product. You install the new server, and connect it to a copy of the report database. If you come from the 2022 version, you need the May 2025 release of the new server, or a later one.

Stored passwords and connections in that database are encrypted. So the first step is to back up the encryption key, and its password. Without them, you must type all of those again. Keep the two in different safe places, and test the restore before the day of the move. A key that nobody has tried is only a hope with a file name.

Then back up both report databases. Restore the copies on the new database server, and keep the same names, because a renamed database causes errors. Install the new server, and connect it to the copy. Restore the key. And then test, before you switch anything on.

### Why it came twice

**MEI:** Now you can see what happened on our Monday. The copy contains every subscription, with its schedule. When the new service starts, it creates its scheduled jobs again. If the old server is still running, both of them send.

In our story, the new server also used a test database. So the totals were different. Two reports, and two truths before breakfast.

Agree with the administrator how the new server starts without sending. Mail not configured yet, or scheduled delivery off, or all subscriptions disabled by a script. Then switch each one on once, on one server only.

## Part 6 (267 words, about 1.8 min)

### Compare before you trust

**MEI:** Every report that moves gets the same short test. Run it on both servers, with the same parameters and the same data.

Are the totals and the row counts equal? Is the page count equal? A different font can push a table onto a new page. Does a person with narrow access see only their part? Use a real account for that. Does one subscription arrive, in the right format? And is it about as fast as before?

**CHALLENGER:** We have hundreds of reports. Do we really test them all like that?

**MEI:** Test the ten most used completely, and every report with a legal or financial use. For simple lists, a sample may be enough. Agree the sample with the owners, and write it down.

Remember the links as well. Addresses of reports sit in emails, on intranet pages, and behind buttons in the maintenance system. Test one with parameters, not only the start page. And ask the network team whether the old name can point to the new server.

### Switch off with a date

**MEI:** Two servers that both look official are worse than one old one. So choose the end date before you begin.

Then follow a fixed order. Make the old server read-only for the authors. Switch off its subscriptions. Put a message with the new address where people will see it.

After the switch, watch the log of the old server. Any run there is a reader you forgot. Call them. After a full month end without a surprise, stop the service. Keep the last backup, the key and the report files for as long as your records policy says.

## Part 7 (122 words, about 0.8 min)

### Tomorrow morning

**MEI:** Tomorrow morning, do two small things. Find out exactly which version of Reporting Services you have. And ask who has the backup of the encryption key, and its password.

If the answer to the second question is silence, you've found your first task.

### Close

**MEI:** You have time. Use it for the list, and not for the last weekend.

The article on the SCAITECHS website has the query, the script and a checklist. We tested both with invented data, but we didn't carry out a server migration. The steps and limits come from Microsoft's documentation, and they can change.

**NARRATION:** Thanks for watching. The teams and reports in the examples were invented. Read the current pages, and test on your own release before you plan.
