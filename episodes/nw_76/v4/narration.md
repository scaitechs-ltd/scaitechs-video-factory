# Illustrative Scenario: Handing Over a New Building Into Maximo Application Suite 9.2: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); COBie is written "Cobie", said "coh-bee"; BS = "B S"; TBC = "T B C". Read at about 150 words a minute.

Spoken words: 1365. Estimated runtime at 150 wpm: 9:06 plus a 20 s end card.

## Part 1: Hook (99 words, about 0.7 min)

### Hook

**NARRATION:** The new building was ninety-eight point six per cent complete, on paper. Every target was met. And the handover still said stop.

**MARK:** I'm Mark, an AI-generated presenter. This is general information, not legal advice, and the sources are in the article.

The building, the teams and the numbers are invented, and they don't describe any real hospital. But if you've ever received a new building and four thousand PDFs, you know the feeling.

You'll see how to ask for the data early, how to score each delivery, and how to open the doors with Maximo Application Suite already working.

## Part 2: Finished building, unfinished data (107 words, about 0.7 min)

### The usual handover

**MARK:** Our healthcare estates team is waiting for a new ward block. Nine storeys, more than eighteen metres high. The contractor keeps the drawings, the manuals and the certificates in its own platform. The estates team runs the site on Maximo Application Suite nine point two.

At a normal handover, everything arrives in the last week. Then two people type asset records for months, while the new fire dampers wait for their first planned check.

The planned version looks different. Three deliveries of data during construction, called drops. Location codes that come from the owner. Certificates linked to assets. And maintenance schedules that are active on day one.

## Part 3: The law changes when the doors open (330 words, about 2.2 min)

### One building, two phases

**MARK:** First, know which rules apply, and when. This is England, and it's a simplified summary. The sources are gov dot U K and legislation dot gov dot U K, as listed in December 2026.

During design and construction, a hospital of at least eighteen metres, or seven storeys, is a higher-risk building, even with no homes in it.

In use, a building that consists entirely of a hospital is excluded. So the same building counts while you build it, and not once it's open. If the block also holds homes, such as staff flats, it needs its own legal check.

That means the golden thread, the digital information about safety, is kept for the building work. After opening, in this example, it's good practice, by choice. If you choose it, write that down, and don't call it a legal duty. The Fire Safety Order 2005 applies in use.

### Two rules, one number

**MARK:** Now a small trap. Two different rules about handover information are both called regulation 38.

One is in the Higher-Risk Buildings Procedures Regulations 2023, Statutory Instrument 909, for England. It's for higher-risk building work. The client hands over information by the date of completion. In our example, the building is no longer higher-risk in use, so the receiver is the responsible person under the Fire Safety Order. For a high-rise residential building, it would be the accountable person, plus the responsible person if there is one.

The other is in the Building Regulations 2010, and it's about fire safety information. The person who carries out the work gives it to the responsible person. For a building that is empty during the work, that's by completion or first occupation, whichever is earlier.

In both cases, the receiver is asked to confirm that the information arrived, and is sufficient to understand, operate and maintain the building. Try signing that for a pile of files.

So ask early, and in writing: who receives what, and when? The project's legal and building control advisers confirm it.

## Part 4: Ask before the contract is signed (203 words, about 1.4 min)

### The requirements

**MARK:** Before the tender goes out, our team publishes its asset information requirements. That's simply the list of data that the owner wants. It joins the contract. If you ask after the contract is signed, you're asking for a favour.

It says which classes of asset you'll maintain, which fields are mandatory for each, which certificate belongs to which class, and the dates of the three drops.

**CHALLENGER:** Why not ask for everything, to be safe?

**MARK:** Because a light fitting with forty mandatory fields only teaches people to type "not applicable".

And give the contractor your location codes, from the first drop. The team builds the location tree for the new block first. Then a room has one name, and it's yours.

### Cobie

**MARK:** For the format, many projects use Cobie, a spreadsheet format for handover data. The British code of practice for it, B S eleven ninety-two, part four, from 2014, was withdrawn on the sixteenth of September 2022. B S I names a successor, but that standard doesn't describe Cobie itself. So write the version and the columns you expect into your own requirements.

IBM documents how Cobie fields map to Maximo Manage. Confirm with IBM which import tools your nine point two installation includes.

## Part 5: Score every drop (320 words, about 2.1 min)

### Three drops

**MARK:** Now the data starts to arrive. Each drop is checked in a day, scored, and sent back with a list of exceptions.

Drop one: sixty-two per cent of the assets have all their mandatory fields. Nobody shouts. The contractor gets the list.

Drop two: eighty-four per cent. Drop three: ninety-eight point six.

A score that comes back in days lets the contractor correct the method. A score after six months only lets you argue.

One rule from the first day. "TBC" counts as empty. So does "not applicable". Accept them once, and they'll fill the gaps in every later drop.

### The gate says stop

**MARK:** So, drop three. 7,410 assets. The team set three limits: ninety-eight per cent for the mandatory fields, a hundred for a valid space, and ninety-five for the certificates. All three are met. Somebody has seen every safety-critical asset on site.

And the gate still says stop.

**CHALLENGER:** You set the limits, they met them, and you still won't sign?

**MARK:** Because of twelve assets. Out of 1,850 safety-critical ones, twelve have an open gap, such as a fire damper with no test certificate.

An average treats a fire damper and a towel rail in the same way. Ninety-eight point six per cent complete tells you nothing about which one point four is missing.

So the gate has one extra line. No open gap on a safety-critical asset. The contractor closed all twelve before handover. The other gaps got an owner and a date.

### While the ceilings are open

**MARK:** Do that site check early, too. Before opening, assume six minutes for each asset. That's a hundred and eighty-five hours for the 1,850. In a working ward, with permits, infection control and escorts, assume fifteen. About four hundred and sixty-three hours, and disturbed patients. Those minutes are assumptions, but the direction is clear.

And remember that a data survey is not a safety inspection. A competent person decides what to check on dampers, medical gas, electrical and lift equipment.

## Part 6: Load it, then count again (170 words, about 1.1 min)

### Parents first

**MARK:** Then the load, with parents before children. Locations. Classifications. Assets. Job plans and planned maintenance. Documents last. Break that order, and the rows are rejected.

The team rehearses once in a test environment. Of the 7,410 rows, 7,396 load, and fourteen are rejected. The reason? A spelling mistake in a classification. That's a cheap discovery on a Tuesday in test. It's an expensive one on opening night. After the correction, all 7,410 load in production.

### Prove it

**MARK:** Then count again, in the database. How many assets are in the new block? Compare that with the number you received.

And which assets have no active planned maintenance? That list isn't always an error. Some assets are maintained through a route or a location, and some need no planned work. A person reads it and decides.

Last, switch on electronic audit, which records changes to the fields you choose. Do it after the bulk load, and before the first real change. Then the history starts clean, and the load doesn't fill the audit tables.

## Part 7: Tomorrow morning (136 words, about 0.9 min)

### Before you open

**MARK:** Before you open, ask for one damper certificate, and start a stopwatch. Our team wanted it in under five minutes. It's a wonderful test, because nobody can prepare a presentation for it.

### What to do, and close

**MARK:** If you have a project coming, do three things tomorrow morning. Find out whether the data requirements are in the contract, or only in somebody's email. Send the contractor your location codes. And add one line to your handover gate: no open gap on a safety-critical asset.

Then ask your advisers which law applies in which phase, and who signs for what.

The scorecard and the checking script are with the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. The building was invented. The regulations are real and can change, so read the latest version. And never let an average open a door.
