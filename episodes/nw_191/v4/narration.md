# One Date Table for Every Work Order Date in Power BI: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 416. Estimated runtime at 150 wpm: 2:46 plus a 20 s end card.

## Part 1 (135 words, about 0.9 min)

### Hook

**NARRATION:** A repair is reported in January, and finished in March. So in which month does your report count the finished job? If the answer is January, your chart is wrong, and perhaps nobody has noticed.

**MEI:** I'm Mei, an AI-generated presenter. The repair is an invented example. SCAITECHS is independent, and isn't affiliated with Microsoft.

Here's the message. In Power BI, one date table can serve every date on a work order, if each measure uses the right date.

### Why it happens

**MEI:** A work order usually has at least three dates. The job was reported, the job was due to start, and the job was finished.

But Power BI allows only one active relationship between two tables. If your calendar is joined to the reported date, a chart of completed jobs counts them by the month they were reported.

## Part 2 (281 words, about 1.9 min)

### Four steps

**MEI:** So here are four steps to put each job in the right month.

Number one. Remove the time from your dates. Date fields in Maximo, and in most systems for facilities management, usually hold a time as well. Add date-only columns in Power Query, or only the rows stamped at midnight will match.

Number two. Build one date table with no missing days, and mark it as a date table. Make the date table long enough for target dates in the future.

Number three. Connect the date table to the three new date-only columns, not to the original dates. Keep the date that most reports use active, and leave the other two relationships inactive.

Number four. In each measure that needs another date, switch on the right relationship inside the measure. The DAX function for this job is called Use Relationship, written as one word.

### Check the count

**MEI:** Then check your work. Count the jobs completed in one month in the source system, and compare that count with your report. If the two counts differ, look for a wrong column, a time left in the date, or jobs with no finish date.

### Two exceptions

**MEI:** Sometimes, you do need a second date table. Use a second date table, with its own active relationship, when one visual must filter by two dates at once. And use a second date table with row-level security, because security filters never travel through inactive relationships.

### Close

**MEI:** An example measure is in the article on the SCAITECHS website. In your own measure, use the date-only column.

One date table, and the right date in every measure.

**NARRATION:** This is general information, not advice. Check your own figures against the source before you share a report.
