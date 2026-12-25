# Booked, but Empty: Measure How Meeting Rooms Are Really Used: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CAFM = "CAF M"; UK = "U K"; SQL = "sequel". Read at about 150 words a minute.

Spoken words: 1488. Estimated runtime at 150 wpm: 9:55 plus a 20 s end card.

## Part 1 (98 words, about 0.7 min)

### Hook

**NARRATION:** Elm is a meeting room. One day it was blocked for three hours. People sat in it for forty-five minutes.

Meanwhile, somebody was walking around the floor, looking for a place to talk.

**MEI:** I'm Mei, an AI-generated presenter.

Staff say that no meeting room is ever free. You look through the glass, and half of the rooms are empty. Both can be right, because a booking is a plan, and not a fact.

You'll learn how to compare the plan with real use, how to count no-shows fairly, and how to protect the privacy of the people inside.

## Part 2 (286 words, about 1.9 min)

### Three measures, three names

**MEI:** A calendar shows what people planned. A meeting can be cancelled by message, finish early, or never start. The room stays blocked.

So before you build another room, or remove one, ask three separate questions.

How much of the day is booked? That comes from the calendar. How much is the room used? That needs a sensor, or a walk. And how many of the seats are filled? For that, somebody or something has to count people.

Never call all three "occupancy". A report that says "occupancy, forty per cent" starts an argument if nobody wrote down which measure it is.

### Two lists

**MEI:** You need two lists. The first comes from the booking tool: room, start, end, number of people invited, and whether the meeting repeats. Keep the cancelled bookings too, with the time of the cancellation. They show how early the room came back.

The second list says when people were really in the room.

**CHALLENGER:** So we start by buying sensors?

**MEI:** Start with a walk. One person passes every room at fixed times, for example once an hour, and writes down a number. Only a number.

A walk sees just one moment, so it isn't perfect. But neither is the technology. People forget to check in at a door panel. A motion sensor may miss people who sit very still. A counting sensor costs more, and brings more privacy questions.

So choose the source by the question. A panel at the door is good for no-shows. A motion sensor is good for the start and the end of use. Only a counting sensor, or a person, can tell you about the seats.

After two weeks of walking, you'll know whether a sensor project is worth the money.

## Part 3 (253 words, about 1.7 min)

### One day, two rooms

**MEI:** Let's put the lists together. Here are two invented rooms, Oak and Elm, on one invented day. Both are open for ten hours, so together they offer twelve hundred minutes.

There are five bookings. Two are normal. In one, nobody came. One was booked for two hours and ended about an hour early. And one is our three-hour booking in Elm.

Together, the bookings take four hundred and eighty minutes. That's forty per cent of the day.

But people used the rooms inside those bookings for only two hundred and three minutes. That's about seventeen per cent.

And there's a third number. In total, the sensor saw people for two hundred and sixty minutes. So fifty-seven minutes were outside every booking. Forty-five of them were one meeting that nobody had booked. The other twelve were just before or just after a booking.

The article has a query that does this comparison. It was tested on a small database called SQLite, not on any booking or CAFM product, so other databases need changes. Test yours with a meeting where nobody came. It must show zero minutes, not the full booking.

Two details matter. Keep every booking in the result, even when no person matches it. Otherwise the empty meeting vanishes, and that's the line you're looking for. And if two sensor periods in one room overlap, join them first, or you'll count the same minutes twice.

One day proves nothing. Use at least four normal weeks. Leave holiday weeks out, or show them separately.

## Part 4 (228 words, about 1.5 min)

### What is a no-show?

**MEI:** Now count the no-shows. Two reasonable people will count them differently, so write the rule first.

Here's an example. A no-show is a booking that was not cancelled, and in which people used the room for less than five minutes.

Why five minutes? Without that limit, a cleaner who opens the door saves the booking. So does the meeting before, if it ends two minutes late.

Then count fairly. Some bookings aren't meetings. A block for a repair is a correct empty room, so leave it out.

Show early endings separately. A meeting that ends early is good for everybody, if the room becomes free again.

And count repeated meetings by series. One forgotten weekly meeting makes about fifty no-shows a year. It looks like a crisis in the report. One message solves it.

### The silent sensor

**MEI:** There's one trap that can spoil the whole study. A silent sensor looks exactly like an empty room.

Maybe it broke, or lost its connection. The table shows no people, and your report shows a no-show that never happened.

One signal in the day isn't enough, because a sensor can stop at noon. So check that it was working during the booking, for example by its regular "I'm alive" signal. If it wasn't, or you can't tell, show "no data", and don't count that booking. No signal is not the same as no people.

## Part 5 (217 words, about 1.4 min)

### Give the room back

**MEI:** What do you do with the result? The aim is a free room, not a list of guilty people. Four small rules usually help more than a report.

Send the organiser a reminder the day before. Let people confirm at the door when they arrive. If nobody confirms, release the room after an agreed number of minutes. And when a repeated meeting is missed three times, talk to its organiser.

Some booking tools can do part of this. Microsoft, for example, documents check-in and automatic release for Teams panels. It's off until an administrator turns it on, and a booking made on the panel itself is not released. Check the licence, the hardware and the settings for your own version.

**CHALLENGER:** Five minutes should be enough for anybody, shouldn't it?

**MEI:** An invented team thought so too. No-shows fell quickly, and complaints rose. People had checked in from the corridor and then waited for their guests. Others lost the room while they went to collect a visitor.

The team changed the limit to fifteen minutes, and let reception confirm a room for an expected guest.

So test your rule on two rooms for a month. Give reception a simple way to keep a room. And make sure that a short limit doesn't put people with a disability under pressure.

## Part 6 (259 words, about 1.7 min)

### Compare rooms, never people

**MEI:** Now look for patterns. Much booked and little used? Release rooms first. Much booked and much used? That may be a real shortage, so look at the size of the groups.

Little booked but much used means that people simply walk in, without the booking tool. And if a room is neither booked nor used, ask why before you close it. Maybe it's too warm, or the screen is broken. Look at the open helpdesk calls for that room.

In many buildings, the useful result is simple. Large rooms hold small meetings.

### Privacy from the first day

**MEI:** Presence data can become data about persons. Take a sensor in a room for two, add the name of the organiser, and you know where somebody was.

Microsoft describes how a room calendar can show the organiser's name instead of the subject. So your export may contain names that you never asked for. Remove names and subjects at the first step.

This is a practical start, not legal advice. In the United Kingdom, the Information Commission has guidance on monitoring workers. Read the current version. Speak with your data protection contact before the first sensor goes on the wall, and ask whether you need a written assessment first.

Tell people what is measured, why, and how long you keep it. Report by room, not by organiser. Don't publish figures for a very small room if they point to one person. Never use the data to check who was at work, or how well somebody works. And delete the detailed records once the totals are ready and checked.

## Part 7 (147 words, about 1.0 min)

### One sentence for tomorrow

**MEI:** Tomorrow, before you collect any data, write one decision. For example: "If large rooms hold fewer than four people most of the time, we'll divide one of them."

Write it before you see the data. Now the study can end with an action. After four weeks, compare ten bookings by hand with the result. Then change one rule, and measure for four more weeks.

And if a wall does move, close the old room in the room list, with a date, and tell the cleaning team.

### Close

**MEI:** So the next time somebody says, "We need more rooms," you can answer with a kind question. Booked, or used?

You'll find the query, the patterns and a checklist in the article on the SCAITECHS website.

**NARRATION:** Thank you for watching. The rooms, bookings and percentages were invented. Test the query, and every setting, on your own release before you use them.
