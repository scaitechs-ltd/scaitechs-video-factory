# Stock Count Differences: Explain Them Before You Correct Them: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL SERVER reads as words ("sequel server"); SQL = "sequel". Read at about 150 words a minute.

Spoken words: 1464. Estimated runtime at 150 wpm: 9:46 plus a 20 s end card.

## Part 1 (97 words, about 0.6 min)
### Hook

**NARRATION:** Twenty past eleven. A storekeeper counts ten seals. The screen says twelve.

At two o'clock, a technician takes four seals and records them. The screen says eight. At five, somebody corrects the stock, and types in the counted number. Ten.

Now the shelf holds six, and the system says ten.

**MEI:** I'm Mei, an AI-generated presenter.

The count was careful. The record was careful. And the correction made everything worse. In this film, you'll learn why, how to run a clean count, and how to tell a missing part from a late record. All the examples are invented.

## Part 2 (257 words, about 1.7 min)
### Post the difference

**MEI:** What went wrong with the seals? The correction compared two different moments. The count was true at twenty past eleven. By five o'clock, it was history.

But something else was still true. At twenty past eleven, the shelf was two short. It's still two short at five.

So here's the rule. Post the difference, not the count. The screen says eight. Take away two, and you get six. That's exactly what's on the shelf.

**CHALLENGER:** Doesn't the system do that by itself?

**MEI:** Some do, and some surprise you. One system calculates the difference from the moment you enter the figure. Another uses the moment you started the count list. So test yours with one part, before you trust it with five hundred.

### The day before

**MEI:** A lot of trouble can be avoided the day before. The goal is simple. When the first person starts to count, nothing is half recorded.

So record every paper slip, and every open issue. Receive the deliveries that are standing on the floor, or mark them. Put returned parts back, and record them. Label the kits, and the parts reserved for jobs. Check that every shelf has a label you can read. And tell everyone what time the count starts.

Some things mustn't be counted, like goods that still belong to a supplier. A coloured label on the box is enough.

If you can close the store for two hours, close it. If you can't, hang a sheet on the door. Everyone who takes a part writes down the part, the quantity, and the exact time.

## Part 3 (257 words, about 1.7 min)
### Hide the answer

**MEI:** Now the count itself. Give the counter the part number, the description, the shelf and the unit. Don't give them the number on the screen. That's called a blind count.

**CHALLENGER:** Isn't that a bit insulting? It sounds as if you don't trust them.

**MEI:** It isn't about trust. It's about how eyes work. A person who reads "twelve", and sees about twelve, stops counting. A person without the number has to count.

Print the unit on the sheet as well. Is it a piece, or a box of fifty? And leave a space for the time on every line. A date isn't enough. We've just seen what can happen between eleven and five.

And leave some empty lines at the bottom. A list printed from the system can never find a part that the system doesn't know. So ask people to walk along the shelf, not down the list.

### Two times for every movement

**MEI:** Now the most useful idea in this film. Every stock movement has two times.

One is when it happened. A technician took three belts at ten past nine in the morning.

The other is when it was recorded. The same technician typed it in at twenty to five, after a long day.

If you count at eleven, the shelf and the screen disagree. And nothing is missing. The belts are where they should be, inside a machine. Only the news is late.

So keep both times, and compare your count with both pictures. What did the screen say at that moment? And what was really true at that moment?

## Part 4 (255 words, about 1.7 min)
### Four lines, one real question

**MEI:** The article has a query that makes this comparison. You run it in the evening, when all the slips of the day are recorded. We gave it four invented lines.

The filters agree. Thirty counted, thirty on the screen.

The belts don't. Seventeen on the shelf, twenty on the screen. But three were taken before the count and recorded after it. So it's a late record, and the difference is zero.

The screws look terrible. Four on the shelf, two hundred on the screen. A scandal! Until you see that somebody counted four boxes of fifty.

And the seals. Ten on the shelf, and twelve in both pictures. No late record explains it, and no box does either. That line needs a second look.

So three lines out of four didn't match the screen at that moment. Only one is a real question for the shelf.

If you'd corrected all three without asking, you'd have created two new mistakes while repairing one.

### What the query can't know

**MEI:** A few limits. The history must be complete. If old movements were archived, begin with an opening balance.

If a part lives on two shelves, add the shelf to both tables. And in SQL Server, be careful with the times. There, the type called timestamp isn't a date at all.

And people type the time of the event, so it can be wrong. Treat "late record" as a likely explanation, not as proof.

Some systems store only one time for each movement. Find out which one it is, before you use this method.

## Part 5 (330 words, about 2.2 min)
### Which differences matter?

**MEI:** Nobody has time to investigate one missing screw. So agree limits with finance, in quantity and in value, and write them down before the count. If you set them afterwards, they look like an excuse.

A cheap item with a small difference, inside the limit? Accept it, and post it with a reason.

A larger difference? A second person counts again. Do the same for any difference on a critical spare, even a small one.

And if it's still there after the second count, or if the same part differs again and again, look for the cause before you post anything.

One tip for that second count. Look at the next shelf too. If one filter is five short, and a similar filter is five over, somebody probably put five in the wrong place. Two corrections would hide the mistake, and it would happen again.

### The beautiful total

**MEI:** Be careful with a total that's close to zero.

Suppose one line is four hundred pounds over. Another is three hundred and ninety short. Together, the difference is ten pounds. Lovely. Everybody goes home early.

But add them without the plus and minus signs, and it's seven hundred and ninety pounds of mistakes. So always report both numbers.

### A reason you can act on

**MEI:** Every correction needs a reason. And "count difference" isn't one, because every correction is a count difference.

Use a short list, where each reason tells you what to change. "Taken without a record" means that you make recording quicker, close to the shelf. "Wrong unit" means that you correct the pack size. "Damaged" means that scrap needs a clear place, and a record.

And keep "not known" on the list. If people can't choose it, they'll choose something false. Then the whole list becomes useless.

The person who counts shouldn't be the only one who approves the correction. In a small team, a manager can approve a one-page list once a week. And finance needs to know, because a stock correction changes the value in the accounts.

## Part 6 (118 words, about 0.8 min)
### The cable that was always short

**MEI:** An invented store had one type of cable that was always about forty metres short. Every quarter. They counted, they corrected, and they waited for the next quarter.

Then somebody asked why.

Each drum came in as a hundred metres. The technicians recorded what they used. But nobody recorded the short ends that went into the bin.

So the team began to record the short ends as scrap, with a quantity. The difference almost disappeared. And purchasing chose a better drum length.

That's what a count can give you. It's expensive work, so take more from it than corrected numbers. How many lines agreed? Which reason came up most often? And which lines were wrong last time too?

## Part 7 (150 words, about 1.0 min)
### Tomorrow morning

**MEI:** Tomorrow morning, choose twenty lines. Not the whole store.

Record the open slips. Count without seeing the number, and write the time on every line. In the evening, compare each count with that moment. Then recount what's left, and post the difference with a reason.

Now look at your twenty lines. How many differences are really missing parts, and how many are only late records? That tells you where to look next: at the shelf, or at the way people record.

### Close

**MEI:** A count is a photograph, and the stock keeps moving after the click. So always write the time on the back.

On the SCAITECHS website, the article has the query, the reason list, and the checklist for the day before.

**NARRATION:** Thanks for watching. The seals, belts and screws were invented. We tested the query on SQLite and DuckDB, so try it on a copy of your own release first.
