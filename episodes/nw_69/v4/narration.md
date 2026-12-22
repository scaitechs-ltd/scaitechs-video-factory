# The Golden Thread and Your CAFM Data: One Truth, Several Systems: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CAFM = "CAF-M"; SFG20 = "S F G twenty". Read at about 150 words a minute.

Spoken words: 1568. Estimated runtime at 150 wpm: 10:27 plus a 20 s end card.

## Part 1 (111 words, about 0.7 min)

### Hook

**NARRATION:** People ask which software to buy for the golden thread. Here's the surprise. The government guidance for England asks for a single source of truth, and that doesn't mean one database.

It means that every fact has one home, and that you can walk from one fact to the next without guessing.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not legal advice, and the sources are in the article.

You'll see which part of the thread lives in your maintenance system, how to join it to the rest with two simple keys, and what goes wrong when ten lines in a register stand for a hundred and twenty-four doors.

## Part 2 (350 words, about 2.3 min)

### What the thread is

**ADA:** The golden thread is the information that lets you understand a building and keep it safe.

The guidance is on gov dot UK, updated on the eighteenth of September 2024. It asks for a digital record that's secure, easy to use, and available to the people who need it.

Now, floor plans, risk assessments and maintenance history can live in different systems. That's fine. What isn't fine is two systems that disagree, and nobody who knows which one is right.

Your maintenance system, often called CAFM, for computer-aided facilities management, holds the part that changes every day.

What's there: the asset register. Where it is: the location tree. What should happen: the planned maintenance. What did happen: the work orders. And who changed the record: the audit history.

That makes it one of the most important pieces of the thread. And often the weakest.

### Which buildings

**ADA:** Which buildings are we talking about?

The duties come from Part 4 of the Building Safety Act 2022, and its regulations. They apply to higher-risk buildings in England, not to every building you look after.

For occupied buildings, the public guidance, as it stands in December 2026, says at least eighteen metres high, or at least seven storeys, with at least two residential units. That's the criteria page on gov dot UK, updated on the twenty-eighth of May 2025.

There are detailed rules for measuring height, for counting storeys, and for leaving some buildings out. A hospital or a care home of that height is covered while it's designed and built. But a building that's entirely one of those is outside the occupation rules. For Wales and Scotland, look for the national rules.

And whose duty is it, once people live there? It belongs to the accountable persons, and to the principal accountable person.

**CHALLENGER:** We've got a field called number of floors. Can't we just run a query?

**ADA:** Run it, by all means. It starts the list. Then a competent person confirms it, and your legal or compliance lead confirms the list of buildings.

A typing mistake in a floor count shouldn't become a legal conclusion.

## Part 3 (160 words, about 1.1 min)

### Two keys

**ADA:** In most organisations, the information already exists. It sits in four or five places, and nobody has written down which place is the master.

So begin there. One line for each kind of information. Where's the master? Who owns it? When was it last checked?

Then join the places with two keys. A key is just a code that means the same thing everywhere.

The first is the building code. The second is the asset number.

Picture a fire risk assessment saved as "final, version three, new". We've all met that file. Some of us have created it. It has no key, so only its author can find it, and the author left in March.

Save it under the building code, and a person can find it. So can a report. So can somebody who joins in five years.

The rule fits on a sticky note. No safety document without a building code. No inspection result without an asset number.

## Part 4 (350 words, about 2.3 min)

### Ten lines, one building

**ADA:** Let's test that on one set of doors. The building is invented, and so are its numbers.

Block A has ten storeys, and people live there. Its register has ten lines. Each one says "fire door set". One line for each floor.

Now walk the building and count. Forty-four doors in the shared areas. Eighty flat entrance doors. A hundred and twenty-four doors, hiding behind ten lines.

Does it matter? Let's look at the checks.

Regulation 10 of the Fire Safety (England) Regulations 2022 has been in force since the twenty-third of January 2023. The government's fact sheet on fire doors, updated on the twenty-fourth of July 2023, explains it.

Its door checks cover residential buildings in England that have all three of these: two or more homes, shared areas, and storeys over eleven metres. The duty sits with the responsible person.

It names two checks. Doors in shared areas, at least every three months. And best endeavours to check flat entrance doors, at least every twelve months.

So, for Block A: forty-four doors, four times a year. That's a hundred and seventy-six checks. Add eighty flat doors, once a year. Two hundred and fifty-six door checks a year.

Try to record two hundred and fifty-six results on ten lines.

### The door that failed twice

**ADA:** Here's what happens. In our invented block, a quarterly check finds a faulty closer on floor three. A closer is the arm that shuts the door behind you.

A repair is raised. The repair is closed. Three months later, floor three fails again. Another repair, closed again.

On paper, two faults and two fixes. Lovely.

In the building, the first repair was made on the wrong door. The job said "floor three". It didn't say which door.

The solution isn't clever. Each door gets a number, on a label and in the register. The repair is raised from the failed check, so both carry the same number.

**CHALLENGER:** Why not use the flat number? Everybody knows it already.

**ADA:** Because flats are renumbered, and tenants move. The door stays where it is. Give it a number that means nothing except "this door".

## Part 5 (278 words, about 1.9 min)

### Five weak links

**ADA:** Doors are one example. The same five weaknesses turn up again and again in maintenance data.

Several items recorded as one. A location that's missing, or too vague. Work that's closed with no result. A repair that isn't linked to the fault. And a record that can change without leaving a trace.

You can count the first two today. The article has two queries for Maximo that only read, and change nothing. In MRI Evolution, look for the same two problems in an export of the register.

One warning. A query that looks for the word "set" will also find a single door with a set of hinges. It gives you clues. A person reads the list.

### How long to keep it

**ADA:** Then there's the question everybody asks. How long do we keep all this?

There isn't one answer, and that's the point.

For occupied higher-risk buildings, the list is in Schedule 1 of the Higher-Risk Buildings, Keeping and Provision of Information et cetera, England, Regulations 2024. In force since the sixteenth of January 2024, and free to read on legislation dot gov dot UK.

It sets a condition for each item. For the inspection of a building safety risk, the most recent report, if there is one. For records of maintenance and repairs planned to manage building safety risks, the records created in the last seven years.

**CHALLENGER:** So after seven years, we can delete?

**ADA:** Seven years isn't a signal to delete. Other laws, contracts and insurers can ask for longer. And that's the text as it was made in 2024, so check for later amendments.

Before anyone accepts a default setting in the software, your compliance lead compares it with the list.

## Part 6 (154 words, about 1.0 min)

### The order of repair

**ADA:** You don't need a large programme. You need the right order, because each step makes the next one possible.

First, confirm which buildings are in scope. Then name the master system for each kind of information.

Repair the location tree. Then give each safety-critical item its own record. That's where most of the work is, so be honest about it in the plan.

After that, link every failure to its repair.

And finally, test it. Pick one item, and retrieve its whole story.

Two habits keep it alive. When something is replaced on site, the job itself updates the register. And every quarter, somebody opens the map of systems and acts on the gaps.

### The mistakes

**ADA:** The mistakes are easy to make. Buying a product before naming the masters. Letting a query decide the scope. Building the tenant's name into a door number. And calling a job finished when all it proves is that somebody visited.

## Part 7 (165 words, about 1.1 min)

### Tomorrow morning

**ADA:** Tomorrow morning, choose one building and one fire door.

Ask for its number. Its last check, and the result. If it failed, the repair. And the document that goes with it.

Time yourself. If you get there in a few minutes, try a harder door.

If you get stuck, note exactly where. That's your weakest link, and you've just found it for free.

Then open the data map from the article. It's a spreadsheet, and it asks for the master, the key, the owner and the last check. Fill in the lines you know. The empty ones are your plan.

### Close

**ADA:** The golden thread isn't something you buy. It's a set of links, and most of them are short, dull and very useful. A code on a document. A number on a door.

The data map, the queries and the official sources are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. Laws and guidance change, so confirm each limit in the current official text.
