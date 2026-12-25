# One Hour Out: Dates and Time Zones in a Data Migration: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; UTC = "U T C"; UK = "U K"; IBM = "I B M"; SQL = "sequel"; RFC = "R F C"; CSV = "C S V"; SQL SERVER = "sequel server". Read at about 150 words a minute.

Spoken words: 1463. Estimated runtime at 150 wpm: 9:45 plus a 20 s end card.

## Part 1 (81 words, about 0.5 min)

### Hook

**NARRATION:** A job was reported on the first of July 2026, at midnight. After the migration, the new system says the thirtieth of June, at eleven in the evening.

One hour is missing. So the day is wrong, the month is wrong, and the quarter is wrong too. Not bad for one hour.

**MEI:** I'm Mei, an AI-generated presenter.

You'll learn why dates move when nobody touches them, how one query shows you the cause, and which ten dates belong in every rehearsal.

## Part 2 (226 words, about 1.5 min)

### Four things called a date

**MEI:** In our example, the June report now has one job more, and the July report has one less. A due date can move from today to yesterday, and suddenly a job is late.

The cause is almost always the same. One program believed that a time was in one time zone, and another program believed something else.

It helps to know that people say "date" for four different things.

The first is a day. "Installed on the fourth of May." It has no time, and you must never convert it.

The second is a local time. "Visit at nine o'clock, at the site." It belongs to a place.

The third is a moment. A record was saved at this instant, and that instant is the same everywhere in the world.

And the fourth is a placeholder. The first of January 1900 doesn't mean that your pump is a museum piece. It means that nobody knew the date.

Most errors come from mixing the first and the third. A system stores a day as midnight. A tool sees a time, and converts it, very politely. Midnight becomes eleven in the evening, and you're in yesterday.

So before the mapping, list all your date columns, and give each one a kind. Reported, started, finished, due, installed, warranty end, last changed. The list is often longer than people expect.

## Part 3 (318 words, about 2.1 min)

### What does the source mean?

**MEI:** A column rarely tells you its time zone. So ask three questions.

Which zone does the database write? It may be the zone of the server, the application or the user. Or it may be UTC, the world reference time, which has no summer time.

Did the answer ever change? A move to another data centre, or to the cloud, can change it. Then old rows and new rows follow different rules.

And what do the interfaces send? A mobile app may send UTC, while the desktop saves local time. Both land in the same column.

Don't trust the answers until you've tested them. On a summer day, save a record at a time you write down. Then read the raw value in the database. Do it once from the screen, once from mobile, and once from an interface.

If you use Maximo Manage, there's an IBM support note about this. It says that the server's time zone must be the same as the database's time zone. Otherwise, parts of the application can show different times. An older note, for versions seven point five and seven point six, is about sites in different time zones. You'll need an IBM login to read either of them in full.

### Two strange nights

**MEI:** Twice a year, the clock itself is the problem. In the UK, clocks change on the last Sunday in March, and on the last Sunday in October.

On the twenty-ninth of March 2026, the clock jumps from one o'clock to two. Half past one doesn't exist. If a record says half past one, it's an error, or it wasn't in local time. List those records, and ask where they came from.

On the twenty-fifth of October, half past one happens twice. Once in summer time, and again an hour later, in winter time. The local time alone can't say which one it was. So agree one rule, and write it down.

## Part 4 (234 words, about 1.6 min)

### Read the pattern

**MEI:** Now, the query. It compares the source with the target, record by record, and counts how many minutes each date moved. Then it groups the result by month. It also counts how many records landed on a different day.

One wrong date tells you little. A pattern tells you the cause.

We tested it on six invented jobs. January and February didn't move. July and August moved back by sixty minutes. Summer only, exactly one hour. That's local time and UTC, mixed. Correct the conversion, and load again.

If everything moves by the same amount, all year, look for two fixed zones. Check the setting of each tool.

If only the seconds differ, one side keeps less detail. Agree a limit in writing, and move on.

And then there was one job in May. It moved by forty-one thousand seven hundred and sixty minutes. That's twenty-nine days.

**CHALLENGER:** Surely no time zone is twenty-nine days wide?

**MEI:** No. The job was reported on the fourth of May, and it arrived as the fifth of April. Somebody read the month as the day, and the day as the month.

This one hides well. Only days from one to twelve can be swapped. From the thirteenth on, the load gives an error, and people notice. So if your load rejected dates after the twelfth, look at the ones it accepted, too. Those are the ones that said nothing.

## Part 5 (294 words, about 2.0 min)

### Convert once

**MEI:** On its way, a date can pass through five tools. The extract, a CSV file, a staging table, a transformation, and the target. Each of them may try to help.

Two corrections in different places can hide each other. Everything looks right, until the clocks change.

So convert once, in one place. Extract the value as it's stored, as text. Write the source zone beside it. Convert it in the transformation, and nowhere else. Load it with its offset, or in UTC. Then read it back, and compare.

In files, use a format that can't be read in two ways. RFC thirty-three thirty-nine describes one. It starts with the year, and it carries the offset from UTC. For a value that's only a day, write the day, and nothing more.

**CHALLENGER:** So if we store the offset, we've stored the time zone?

**MEI:** Not quite. An offset says how far a clock was from UTC at that moment. It doesn't say which country, so it can't tell you the right time after the next clock change. For a future visit, store the local time and the name of the zone, such as Europe, London.

Database functions can apply the clock changes for you. But read what yours does with the missing hour, and with the double hour. For the missing hour, SQL SERVER uses the offset after the change. For the double hour, we couldn't confirm which one it uses. So test half past one, on the October night, on your own version. Other products may choose differently.

And if your migration calculates durations, do it in UTC, or with a type that stores the offset. A night shift across a clock change is an hour shorter or longer than the clock on the wall says.

## Part 6 (167 words, about 1.1 min)

### The rehearsal that only saw winter

**MEI:** Here's an invented team. In February, their rehearsal was perfect. In April, they went live, and every new job was one hour late.

One tool treated local time as UTC. In winter, UK time and UTC are the same. So the test couldn't see the fault.

Now their test set always holds records from January and July, and one from each clock change.

### Dates that mean nothing

**MEI:** Placeholders need a decision too. Convert the first of January 1900, and it can become the last day of 1899. Your new system may refuse it. Other old systems use the last day of the year 9999, or the day of the last migration.

To find them, count the most frequent values in each date column. A real installation date appears a few times. A placeholder appears thousands of times.

Ask the owner what it means, and load it as empty, if the target allows that. An asset that seems to be a hundred and twenty-six years old will distort every report on age.

## Part 7 (143 words, about 1.0 min)

### Tomorrow morning

**MEI:** Tomorrow morning, start your list of ten difficult dates. Noon in winter, and noon in summer. Midnight in summer. Half past one, on both strange nights. The fourth of May, and the thirteenth. A day without a time, and your most common placeholder.

Put them in every rehearsal. Then check them where people see them. On the screen, in a report, and in the mobile app, because each of those may convert again. And add the pattern query to your automatic checks, so it runs after every load.

### Close

**MEI:** Ten awkward dates will find more than ten thousand easy ones.

You'll find the query, the full list and the table of patterns on the SCAITECHS website, with the article.

**NARRATION:** Thanks for watching. The jobs and the project were invented. Clock rules and functions differ, so test with your own systems and your own release.
