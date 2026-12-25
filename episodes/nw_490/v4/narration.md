# Report Parameters People Get Right First Time: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; SQL SERVER = "sequel server"; BI = "B I"; RDL = "R D L"; PDF = "P D F"; BIRT = "birt". Read at about 150 words a minute.

Spoken words: 1451. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (83 words, about 0.6 min)

### Hook

**NARRATION:** The November report shows five jobs. The help desk logged seven.

There's no error. There's a title, a total and a page number. It looks finished, and it's wrong.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The team and its jobs are invented.

You'll learn to set up dates and lists that people get right the first time. And you'll meet three small faults that leave work orders out, without a word.

## Part 2 (304 words, about 2.0 min)

### It changes the question

**ADA:** A parameter is a value that the report asks for before it runs. A building, for example, or a date. A wrong parameter doesn't break the report. It changes the question. Then you get a perfect answer to something you didn't ask.

Today's examples are paginated reports. Those have a fixed page layout, for print or PDF. All this applies to SQL SERVER Reporting Services, to Power BI Report Server, and to the Power BI service.

### Ask less

**ADA:** Every parameter is a decision for the reader. So show only the choices that people really change. The site, the period, the status. Give everything else a sensible default. If every parameter has a valid one, the report runs as soon as it opens.

Some things don't belong there at all, like internal codes and database names. And one thing matters more than all the others. Who may see what.

**CHALLENGER:** What if we hide that parameter? Then nobody can change it.

**ADA:** Hidden isn't locked. A value can often be set in the web address, even when the parameter is hidden. So a parameter must never decide who may see what. Filter on the signed-in user instead.

Report Builder has a stricter setting as well, called "internal". Nobody can change that value on the server after you publish. It needs a default value, or permission to be empty.

### A period that moves

**ADA:** Most maintenance reports are about last month. Don't make people type that. The article has two short expressions, for the first and the last day of the previous month.

We checked the date logic for three difficult days. In January, it goes back to December of the year before. And on the first of March 2028, it ends on the twenty-ninth of February.

A moving default also helps scheduled reports. With fixed dates, a subscription sends the same month for ever.

## Part 3 (254 words, about 1.7 min)

### The last day

**ADA:** So where did our two jobs go?

The reader chose the first to the thirtieth of November. A date picker returns a day at midnight. So the report compared every job with midnight at the start of the thirtieth. But a job has a date and a time. Two jobs were raised during that last day, after midnight, and the report left them out.

That's the first fault. And now comes a repair that looks clever. Move the end to the next day, and keep the same comparison. We tried it on eight invented jobs. Now it finds all eight, and one of them was raised at midnight on the first of December. That one belongs to the next month.

Five was too few, and eight is too many.

The right question has two halves. From the first day, and before the day after the last one. That finds seven. Every job of November, once. And if another report links to yours and sends a time together with the date, remove that time first. Otherwise, part of the next day may slip in.

You could also remove the time from the column in every row. Avoid that. It can stop the database from using an index on that column.

And print the period in the page header, in words. "Jobs raised from the first to the thirtieth of November, both days included." Then a reader can see what the report understood. If the question is wrong, they'll notice it before they use the answer.

## Part 4 (193 words, about 1.3 min)

### When "all" isn't all

**ADA:** The second fault hides behind two friendly words. "Select All".

When a parameter has a list of values, the reader can tick that box. It selects all the values in the list. Think about that for a moment. In the list.

One of our jobs had no trade. So it isn't in the list of trades, and an empty value never matches. The reader ticked "Select All", and got six of the seven November jobs. The missing one is exactly the kind of record that somebody should correct.

The repair is to make the gap visible. Replace the empty value with a word, such as "none", and do it in both places. In the query for the list, and in the query for the report. If you change only one of them, they won't match.

With that change, our test found all seven.

If the table is large, use a small lookup table of trades, with a real entry for "no trade". That's quicker than searching every job for the different values.

Then print the chosen values in the header too. If the list is long, and everything is selected, print "All trades".

## Part 5 (245 words, about 1.6 min)

### The comma

**ADA:** The third fault appears when the report uses a stored procedure. A procedure can't receive a list in the same way. So the usual method joins the values into one text, with commas between them, and the database splits it again.

Now imagine a trade called "Heating, ventilation". It has a comma in its name. The database cuts it in two, and finds neither half.

In our test with three jobs, joining the descriptions found only one. Joining the codes found all three. So join codes, never descriptions.

The function that splits the text exists from SQL SERVER 2016, and the database needs compatibility level a hundred and thirty or higher.

### Lists that depend on each other

**ADA:** Often, one choice should shorten the next. You choose a building, and then you see only the assets of that building. Microsoft calls these cascading parameters.

Each list has its own query, and the second one uses the first choice. The step that decides if it works is the order. A parameter can use only the parameters that stand above it. So if a list stays empty, or the report complains about a forward reference, check the order first.

And test a building that has no assets.

Remember that each dependent list runs a query when the choice above it changes. Reporting Services can keep a stored copy for lists that rarely change. The Power BI service has no such store for paginated reports. So every extra list costs your reader a little time.

## Part 6 (224 words, about 1.5 min)

### Long lists, strange dates

**ADA:** There are a few more limits. Long lists are slow, and hard to use. For the Power BI service, Microsoft warns against lists of more than a thousand values. Add a level, such as the site before the building, or let the reader type an asset number.

In that service, dates in a list with several values also show the American format, whatever the reader's settings are. So use a label like "November 2026". Then nobody confuses the third of April with the fourth of March.

### Test the choices

**CHALLENGER:** We tested the report with one building and one month. It was fine.

**ADA:** Most tests look like that. But faults hide at the edges. So keep a few invented records whose right answer you know.

One job from the afternoon of the last day. One at midnight, just after the period. One with no trade. One building with no jobs. One value with a comma, or an apostrophe. And run the report as if it were January.

What does the reader see when there's nothing to show? An empty page looks like a broken report. There's a property for a message, so use it. "No jobs match these choices."

Keep those records after the test. The next time somebody changes the report, run them again. You already know the answers, so you'll see at once if something broke.

## Part 7 (148 words, about 1.0 min)

### Tomorrow morning

**ADA:** Tomorrow morning, take the report that your team uses most. Ask it for last month. Then count the jobs from the last day of that month in the system itself, and look for them in the report.

If they're missing, you've found the first fault, and you know the repair. If they're all there, tick "Select All", and look for a job without a trade.

### Close

**ADA:** A report can only answer the question that it received. So make that question easy to see, and hard to get wrong.

The article on the SCAITECHS website has the expressions, the conditions and a list of tests. We ran the conditions in SQLite, and not on a report server. So try them on a test copy first.

**NARRATION:** Thank you for watching. The team, the jobs and the trades were invented. Test every choice on your own release before you publish the report.
