# Why Is This Report Slow? Ask the Log Before You Change Anything: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; Power BI = "Power B I"; SQL = "sequel"; PDF = "P D F"; CSV = "C S V"; XML = "X M L"; HTML = "H T M L". Read at about 150 words a minute.

Spoken words: 1458. Estimated runtime at 150 wpm: 9:43 plus a 20 s end card.

## Part 1 (89 words, about 0.6 min)
### Hook

**NARRATION:** Forty-four seconds. That's how long the helpdesk waits for one report, with a caller on the line.

Two other reports are slow as well. So somebody says the expensive sentence. "We need a bigger server."

**MARK:** I'm Mark, an AI-generated presenter.

In ten minutes, you'll know how to find where a report spends its time. How to pick the one that deserves your week. And how to choose the repair.

This maintenance department, its reports and their figures are invented. The kind of log that solves the case is real.

## Part 2 (216 words, about 1.4 min)
### Three reports, three causes

**MARK:** Let's meet our three patients.

Job history takes forty-four seconds. Site pack takes thirty-eight and a half. Cost by asset takes thirty.

"The reports are slow," say the readers. That's a complaint, not a diagnosis.

Think of what happens after somebody clicks. First, the report server runs the queries and collects the rows. That's data. Then it groups, sorts, filters and calculates. That's processing. And then it draws the pages, for the screen, for PDF or for Excel. That's rendering.

Job history spends forty-two seconds on data. Cost by asset spends twenty-five and a half on processing. And Site pack spends thirty-three seconds just drawing.

Now give all three a new index. The PDF doesn't care. Give them a faster server, and a filter in the wrong place stays hidden, until the data grows again.

### The log knows

**MARK:** Nobody has to guess. The report server writes a row for each request into its execution log. With all three times, in milliseconds.

I'm talking about paginated reports here, on SQL SERVER Reporting Services or on Power BI Report Server.

**CHALLENGER:** What about the interactive Power BI reports? Ours are on the same server.

**MARK:** They're in the same log, but you read them differently. Their rendering time is always zero, because the browser does the drawing. So our query leaves them out.

## Part 3 (300 words, about 2.0 min)
### One view, one query

**MARK:** The log sits in the report server database. Microsoft offers several views of it, and recommends the newest one, called ExecutionLog3. Ask the database team for read access to that view only.

The query is in the article. It takes the last thirty days, and puts the reports with the most total time at the top. For each one you see the number of runs, the three average times, and the largest number of rows.

It counts only live runs that succeeded. Failed runs need a list of their own.

**CHALLENGER:** Why only live runs? Page two is a request as well.

**MARK:** It is, but it needs little or no data time. The same goes for a copy from the cache. Mix them in, and the average looks healthier than it is.

In our small test with invented rows, one report had six live runs and five others. All together, the average data time looked like half a second. The true figure was nought point seven. On a busy server, the gap can be much larger.

But that filter hides something too. A reader opens a report, and then exports it to PDF. The log calls that export "Session", not "Live". And its drawing can be slow. So run the query a second time for Session, and look only at the rendering time.

### Sixty days, and people's names

**MARK:** Two warnings about this log.

By default, it keeps sixty days, and deletes older rows every night. An administrator can change that. Do it before you need a year of history, because deleted rows don't come back.

And it holds user names, with the parameters people chose. Both can be personal data. So use it to judge reports, not people. Before you open it to more readers, or keep it longer, ask the person responsible for data protection.

## Part 4 (206 words, about 1.4 min)
### Which one first?

**MARK:** So you have a list. Where do you start?

The slowest report looks like the winner. Do the sum first.

Say one report takes forty seconds, and runs once a month. That's forty seconds a month. Another takes four seconds, and nobody complains. But it runs two thousand times a month. That's more than two hours.

The quiet one deserves your week.

Then talk to the readers. A slow report that arrives by email at six in the morning disturbs nobody. A slow report during a phone call does.

### When the data is slow

**MARK:** Now the repairs. Job history first, with its slow data.

Take the query out of the report, and run it alone, with the same parameters.

Still slow? Then sit down with the database team. Look at the query plan, the indexes, and any session that blocks it.

**CHALLENGER:** And if it's quick on its own?

**MARK:** Then compare again, with exactly the same values and the same account. Check the network between the two servers. And count the queries. A subreport inside each row can start its queries again, for every row.

Look at the row count, too. If the page prints forty lines and the report reads three hundred thousand rows, it's adding up in the wrong place.

## Part 5 (275 words, about 1.8 min)
### When the processing is slow

**MARK:** Which brings us to Cost by asset. Here the report server is doing the database's work.

Three habits cause most of that. Filters inside the report. Sorting inside the report. And sums over detail rows that nobody ever sees.

It's like ordering every file in the archive, to read one page, and sending the rest back. The reader sees the right page. Only the van driver knows.

So move the work into the query. The filter, the sum and the sorting all go there. Before, every cost line travelled to the report server. Afterwards, one row for each asset arrives, already filtered and sorted.

Microsoft's guidance agrees: filter in the query whenever you can.

But be careful. A moved filter is a changed report. Say you ask for every job whose status is not "closed". In SQL, that condition also removes the jobs with no status at all. So compare the totals of the old and the new version before you publish.

### When the drawing is slow

**MARK:** And Site pack? Its data was ready. The time went into the pages.

Microsoft describes CSV, XML and HTML as the fastest formats, using the least memory. PDF works the processor hard. Excel needs a lot of memory.

So use small picture files, and don't fetch them from a slow web server. Make one report for each building, not one file with thousands of pages. And keep the page breaks. One endless page on the screen is slow.

Then ask what happens after the export. A colleague opens the PDF, copies the table into Excel, and deletes the header? That person never wanted a PDF. A plain data file is quicker for everybody.

## Part 6 (219 words, about 1.5 min)
### The cache comes last

**CHALLENGER:** Couldn't we just switch on the cache, and go home?

**MARK:** It's tempting. With a cache, the first reader waits, and others with the same parameters get the stored copy until it expires. With a snapshot, the server produces the report on a schedule, say at half past five. Everybody reads that version.

That helps a good report that many people open. But neither works if the data depends on who's reading. And both need a data source with stored credentials, or with none.

Print the time of the data on every page, too. A cached copy looks exactly like a live one.

And use it last. The cache makes the first run no faster. And it keeps a wrong report wrong for longer.

### Prove it

**MARK:** Now prove your repair. Note the three times. Change one thing. Only one. Then repeat the run, with the same parameters, the same format, and at the same time of day.

**CHALLENGER:** I changed it, and the first run was slower. Do I put it back?

**MARK:** Not yet. The first run after a change is often slower, because the database hasn't loaded its data into memory yet. Run it several times, before and after. Compare the middle values, not your favourite one.

And compare the totals on the page again. Fast and wrong is worse than slow.

## Part 7 (153 words, about 1.0 min)
### Tomorrow morning

**MARK:** Tomorrow morning, do one small thing. Ask for read access to that one view.

Once you have it, run the query, and write down the three times for the report at the top. Then run it again on the first working day of each month. A report that slides from four seconds to nine may be telling you about growing data, months before the first complaint.

### Close

**MARK:** You may still need the bigger server one day. But then you'll know which seconds you're buying.

The query, the repairs and a checklist are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The department, its reports and their figures were invented. We tested the logic of the query on eighteen invented rows, not on a report server. So check the column names and your rights on your own version first. This is general information. Check Microsoft's current pages; the sources are with the article.
