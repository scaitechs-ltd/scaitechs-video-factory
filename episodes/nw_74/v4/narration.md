# Illustrative Scenario: Golden Thread Data for Twelve High-Rise Residential Blocks: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below). Read at about 150 words a minute.

Spoken words: 1318. Estimated runtime at 150 wpm: 8:47 plus a 20 s end card.

## Part 1: Hook (84 words, about 0.6 min)

### Hook

**NARRATION:** Eight fire doors on one floor. One inspection. One result: pass. And two of those doors had a broken closer.

**MARK:** I'm Mark, an AI-generated presenter. This is general information, not legal advice, and the sources are in the article.

Everything you'll see is invented: the housing association, the blocks and the numbers. The problem will feel familiar.

You'll learn how to count your doors correctly, how to split a grouped record without losing its history, and how to protect that work when you upgrade.

## Part 2: Four days for one question (114 words, about 0.8 min)

### The board asks

**MARK:** Our association manages twelve residential blocks in England, between eight and sixteen storeys. It records maintenance in IBM Maximo seven point six. A move to Maximo Application Suite nine point two is fixed for next year.

One day the board asks a simple question. What's the full maintenance history of the fire doors on floor nine of Block Four?

Three people need four days, and the answer still has gaps. Nobody did bad work. The data was never built to answer that question.

The team has limits too. No new software this year. Standard features only. The same contractor, with no major change to its process. And every repair has to survive the upgrade.

## Part 3: What the law says (289 words, about 1.9 min)

### The golden thread

**MARK:** The golden thread is the set of digital information that shows how a building is kept safe.

For occupied buildings in England, it rests on section 88 of the Building Safety Act 2022, fully in force since the sixteenth of January 2024, and on two sets of regulations. The texts are on legislation dot gov dot U K, as listed in December 2026.

The regime covers buildings of at least eighteen metres, or at least seven storeys, with at least two residential units. Some uses are excluded, for example a building that is entirely a hospital or a hotel.

In short, section 88 says that each accountable person keeps the prescribed information and documents up to date, as far as possible.

The Keeping and Provision of Information Regulations 2024 say which information is kept. For building safety risks, the list includes the planned maintenance schedule, and the maintenance records made in the last seven years. The Management of Safety Risks Regulations 2023, in regulation 7, ask for information that is electronic, accurate and secure, and changed only by a procedure that records who and when.

### The door checks

**MARK:** Then there's fire safety law. The Fire Safety, England, Regulations 2022 came into force on the twenty-third of January 2023.

Regulation 10 is about doors, in residential buildings with a top storey above eleven metres. Communal fire doors: at least every three months. Flat entrance doors: best endeavours to check them at least every twelve months, with a record of the steps taken.

None of these texts tells you how to build an asset register. One record and one result for each door: that's our own reading. The accountable person takes legal advice on their duties, and a competent person decides on fire safety.

## Part 4: Count doors, not records (224 words, about 1.5 min)

### Sixty-six per cent, and wrong

**MARK:** So how many doors are there? The team goes to the drawings and the past surveys. One thousand, six hundred and ten fire doors. Maximo holds one thousand and sixty-four door records. That looks like sixty-six per cent. Not wonderful, but not terrible.

It's also the wrong number. Seventy-one of those records stand for a group: "set of eight doors, floor nine". Between them, they hide four hundred and ninety-seven doors.

So nine hundred and ninety-three doors have their own record. Four hundred and ninety-seven sit inside a group. And a hundred and twenty aren't in the system at all. Only sixty-one point seven per cent can show their own history.

And that's how our two broken doors passed. One record can hold one result. The inspector had no place to say that six passed and two failed.

### What else is hiding

**MARK:** Then the team runs queries that only read. Thirty-eight safety-critical assets have no location. Over the last twenty-four months, twenty-three per cent of the closed inspections have no result. And a hundred and forty-six failed inspections have no linked repair.

**CHALLENGER:** A hundred and forty-six failures that nobody repaired? That's a scandal.

**MARK:** Maybe. Or somebody raised the repair by hand, and never linked it. A missing link doesn't prove a missing repair. So read the hundred and forty-six before you report them. But read them this week.

## Part 5: Repair in the right order (235 words, about 1.6 min)

### Places first

**MARK:** Locations come first. If the floor is wrong, a perfect record sends the inspector to the wrong place. So the team completes the floors of three blocks, and gives those thirty-eight assets a location.

### Splitting a group

**MARK:** Then the delicate part. Somebody visits each door, fixes a tag, and records its rating and its position. One grouped record becomes eight assets.

The old record is retired, never deleted. Its work orders stay on it, and each new door carries a reference to its old group.

**CHALLENGER:** Why not copy the old pass results on to the new doors? Then the history looks complete.

**MARK:** Because it would be evidence that never existed. A pass for the group doesn't prove that anyone checked this door. Leave the old results where they are. And leave the empty results empty, marked as reviewed.

After that, the team adds the hundred and twenty missing doors, merges the duplicates, and switches on electronic audit for a few key fields. Audit records who changed a value, and when. It starts on the day you switch it on. You can't create it for the past.

### Make good evidence easy

**MARK:** Two more changes shape the daily work. An inspection of a safety-critical asset can't be closed without a result. And a repair is created from the inspection, so the link exists from the start.

The engineers get a twenty-minute briefing. It explains why the result matters, not only which button to press.

## Part 6: Does it fit the people? (210 words, about 1.4 min)

### The sum before the schedule

**MARK:** More records mean more checks. So do the sum before you change a single schedule.

Three hundred and ninety communal doors, four times a year. That's one thousand, five hundred and sixty checks. Add one thousand, two hundred and twenty flat entrance doors, once a year. Two thousand, seven hundred and eighty checks.

At ten minutes each, which is an assumption, that's about four hundred and sixty-three hours a year, without travel or repeat visits. If the contractor planned for seventy-one groups, better to discover it now than in the first quarter.

One inspection route for each floor keeps the number of work orders low, and still gives each door its own result.

### Sixteen weeks later

**MARK:** Sixteen weeks later, one thousand, five hundred and seventy-eight doors have their own record. Ninety-eight per cent. No asset is without a location. New inspections close with a result ninety-nine times in a hundred. And the question about floor nine takes under an hour.

Thirty-two doors are missing from that number. All are flat entrance doors, where nobody could get access yet. The team lists each one, with the date of every attempt, because regulation 10 asks for a record of the steps taken. An honest gap with an owner is worth more than a perfect percentage.

## Part 7: The upgrade, tomorrow, and close (162 words, about 1.1 min)

### Protect it

**MARK:** Now, the move to Maximo Application Suite. An upgrade can undo all of this without a warning. "Let's only bring two years of history" sounds tidy, until you remember that the 2024 regulations list maintenance records from the last seven.

So write it into the requirements. The retired groups and their work orders are kept. The reference from each door to its old group is kept. The audit tables and settings come across, and they're tested. The links to certificates still open. And the board's question about floor nine becomes an acceptance test.

### Tomorrow morning

**MARK:** Tomorrow morning, search your asset descriptions for two words: "set of". Every result is a group hiding something.

Then choose one floor, and ask your board's question before your board does. Time it.

The queries are in the article on the Sky Tecks website. Run them on a copy first.

**NARRATION:** Thanks for watching. The scenario was invented. The legislation is real and can change, so read the latest version.
