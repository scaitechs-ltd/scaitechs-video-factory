# Why Is This Maximo Screen Slow? A Diagnosis in Seven Checks: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); SQL = "sequel" (built in); DB2 = "D B two" (built in). Read at about 150 words a minute.

Spoken words: 1393. Estimated runtime at 150 wpm: 9:17 plus a 20 s end card.

## Part 1: Hook (76 words, about 0.5 min)

### Hook

**NARRATION:** A screen takes nine seconds. You give the server more memory. Now it takes, at best, eight point three.

**MEI:** I'm Mei, an AI-generated presenter. This is general information, not advice, and the sources are in the article.

Today: seven checks, in order, for one slow Maximo screen. At the end you'll know whom to call. The network team, the database administrator, or the person who wrote the script. And you'll have the evidence before you dial.

## Part 2: Pin it down (271 words, about 1.8 min)

### Maximo is slow

**MEI:** A planner reports that Maximo is slow. One colleague restarts a server. Another asks for more memory. The database team rebuilds an index.

By the afternoon three things have changed, the screen is still slow, and nobody can say which change did what.

The trouble started with the sentence. "Maximo is slow" is too wide to act on. Here's a better one. On the work order list, the filter "pump" in Description takes nine seconds, every time, for everybody.

One action. One number. Now we can work.

### Check one: four questions

**MEI:** Check one is four questions.

Who? If it's one user, look at their computer or their saved query. If it's everybody, look at a query, the code or the server.

Where? One site points to the network. All sites point to the server side.

What? If only the list is slow, suspect a query. If only the save is slow, suspect code, or a lock.

And when? Only at certain hours means load, reports or jobs. Always means the design, or the size of the data.

Then measure it yourself, three times. The first run is often slower, because nothing is in memory yet. Use the second and the third.

**CHALLENGER:** What's normal, though? Isn't there an official number?

**MEI:** There is, and it's easy to misuse. IBM's performance pages, as they stood in December 2026, expect a standard transaction to finish in two seconds or less.

But that means a simple change to one record. IBM excludes customised applications, automation scripts, Start Centers, customised saved queries, bulk loads and reports. So it's a reference for a simple save. It isn't a promise for your screen.

## Part 3: Browser and big query (305 words, about 2.0 min)

### Check two: browser or network

**MEI:** Check two takes a minute. Press F twelve in the browser, open the Network view, and repeat the action. Find the slowest request.

The browser splits its time in two: waiting for the server, and downloading. Mostly waiting? The server side is slow, so carry on. Mostly downloading? Look at the network, a proxy or the VPN.

You can save that recording for the ticket. Treat it as confidential. It can hold session data and the contents of records.

### Check three: the one big query

**MEI:** Check three: the one big query. A query is the question Maximo sends to the database. Three kinds often hurt.

The first searches for text in the middle. Imagine a telephone book, and somebody asks for every name with "ann" somewhere inside. The alphabet can't help you. You read the whole book.

An ordinary index has the same problem. It helps when the search is exact, or when it gives the start of the text.

The second is a list with no first filter. It starts from every record since the first day.

The third puts a condition on another large table.

Look at saved queries too. A user can make one the default, and then it runs every time the application opens. The article has a read-only query that finds saved queries searching for text in the middle. Check its column names on your system first.

### See the statement

**MEI:** To see the slow statement itself, ask Maximo or the database. A Maximo property can write slow SQL to the log. One user in IBM's community reported that it did not work on version nine, so test it first.

A DB2 administrator can also read the list of recent statements. Compare two numbers there: how many rows it had to go through, and how many it gave back. Nine hundred thousand, to give back twenty? You've found your candidate.

## Part 4: Many rows, many trips (216 words, about 1.4 min)

### Check four: too many rows

**MEI:** Check four. A query can be quick, and still bring back far too much.

Somebody opens an unfiltered list and presses "select all". A very large set of records moves into memory, and the whole server suffers. Not only that user.

Maximo has properties that log such a request, or stop it. Check their names and defaults in System Properties, and read IBM's description for your release before you change them, because a limit that's too low can stop a legitimate job.

The simplest cure is a default filter. My site, not closed, last ninety days.

### Check five: many small queries

**MEI:** Check five is the sneaky one. Suppose a screen sends one hundred and sixty small queries, and each takes five milliseconds. That's nought point eight of a second. And none of them ever appears in a list of slow statements.

Now add distance. If every trip to the database takes one millisecond, the travel costs almost nothing. At ten milliseconds, it's one point six seconds. At fifty, it's eight seconds.

The database is fast. The screen is slow. The time is spent on the road.

That's why a screen can slow down after the database moves to another region, with no change in the code. IBM asks for less than fifty milliseconds, and strongly recommends less than ten in production.

## Part 5: Code and platform (224 words, about 1.5 min)

### Check six: custom code

**MEI:** Check six: your own code. On a test system, with a copy of the data, switch off the scripts for that object, one at a time. Repeat the action after each. If the time falls, you've found the place.

Look first for a script that runs for every row of a list, and for one that reads related records inside a loop. And list every script on the object before you begin. People often test the script they remember, not the one that runs.

**CHALLENGER:** Can't I switch a script off in production, just for a minute?

**MEI:** No. Scripts protect data, and a minute is long enough to save something wrong.

Be careful, too, with Maximo's activity dashboard, called Perf Mon. IBM warns that it can significantly slow the server. It recommends it only for one user, on a development or test system.

### Check seven: the platform

**MEI:** Check seven is the platform. Come here last, or when every screen is slow at the same time.

Look for memory limits and restarts. Look for heavy reports or scheduled jobs sharing a process with your users; IBM recommends keeping them apart. Look for a save that waits because another job holds the record.

And look at old statistics. The database plans its route from them. If it believes a big table is small, it takes a bad road, with great confidence.

## Part 6: Nine seconds, explained (167 words, about 1.1 min)

### The invented example

**MEI:** Let's put it together. This example is invented, but the method is real.

The planner's filter takes nine seconds. The team changes nothing. It measures.

Browser and network: nought point six. One big query, reading nine hundred thousand descriptions: six point nine. A hundred and sixty small queries: nought point eight. Maximo itself: nought point seven. Together, nine seconds.

Now look at the memory idea again. It could only touch that last line. Even if Maximo itself took no time at all, the screen would still need eight point three seconds.

So the team starts with the big query. The default query now limits site and status, and people search with the start of the text. Six point nine seconds become nought point one. The screen takes two point two.

Then it repairs the script behind the small queries, so it fetches all its values once. That time almost disappears. One point four seconds.

No new server. One change at a time, with a measurement after each.

## Part 7: Tomorrow morning (134 words, about 0.9 min)

### Mistakes, action and close

**MEI:** Three mistakes to leave behind. Changing three things in one afternoon. Starting with the server, because it's the thing you can see. And trusting a list of slow statements to show you a hundred and sixty fast ones.

Tomorrow morning, take the oldest complaint about a slow screen, and rewrite it.

Name one action, with the exact screen, filter and user. Add three measured times, and the hour. Split the seconds between browser and server. Then note what changed in the last week.

With the slow statement and the scripts on that object, the right person can start at once, instead of asking you what "slow" means.

The seven checks and both queries are in the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. Measure first, change one thing, and subtract. Don't guess.
