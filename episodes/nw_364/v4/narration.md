# Name Assets So That People Find Them: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; MRI = "M R I"; PMP = "P M P"; CIRC = "sirk"; HTG = "H T G"; AHU = "A H U"; CCTV = "C C T V"; UPS = "U P S"; EXT = "E X T"; SQL SERVER = "sequel server". Read at about 150 words a minute.

Spoken words: 1443. Estimated runtime at 150 wpm: 9:37 plus a 20 s end card.

## Part 1 (90 words, about 0.6 min)

### Hook

**NARRATION:** An engineer stands in a plant room and types one word: "pump". Nothing useful comes back. The register calls it "PMP CIRC HTG".

The pump is there. The record is there. They just haven't been introduced.

**ADA:** I'm Ada, an AI-generated presenter.

Today is about asset names. You'll get a pattern with three parts, a rule for abbreviations, and a safe way to rename old records. And you'll learn how to end the arguments about names, because everyone has an opinion, and a small test is much quicker than a meeting.

## Part 2 (264 words, about 1.8 min)

### Let the search decide

**ADA:** A name has one job. Somebody who has never opened the record must recognise the right asset in a list.

A caller, a new engineer and a planner all search in different ways. So don't discuss names. Test them.

In our invented test, ten people each looked for ten assets. That's a hundred searches. They could type what they liked, and they had one try.

With the old names, fifty-eight searches found the right asset. With names that followed a new standard, it was eighty-six.

Every failed search can become a job on the wrong asset, or on no asset at all.

Run your own test before you write any rule. And write down the words that people type. Those words are the best source for your standard.

### Thing, use, number

**ADA:** Now the pattern. Start with what it is. Then say what it serves. Then add a number, if there's more than one. Put a comma between the parts.

So "PMP CIRC HTG" becomes "Pump, heating circulation, one".

The thing comes first, so all the pumps stand together in a sorted list.

Where's the room? Not in the name. The place belongs in the location field. There's one exception, when the place is also the use. Take "Fan, extract, kitchen, one". The kitchen says what the fan serves, even when the fan stands on the roof.

**CHALLENGER:** We already put the number straight after the thing. Do we have to change everything?

**ADA:** No. The exact order matters less than having one order. If people already follow your pattern, keep it, and use the other rules to check it.

## Part 3 (289 words, about 1.9 min)

### What doesn't belong in a name

**ADA:** A name lives for many years. So leave out whatever may be different next year, because nobody will come back to correct it.

Rooms are renumbered. Contracts end, so the contractor's name goes in the contract field. The maker and the model are wrong after a swap, so they have fields of their own.

And then there's my favourite, the word "new". New is old in two years. Use the install date.

### A warning is not a lock

**ADA:** One case is serious. Some names say "do not use".

A safety message in a name isn't a safety control. It can be cut off on a phone, or never read. If a machine must not be used, follow your isolation and permit rules, and set the status. A competent person decides how a machine is taken out of use.

But don't just delete those words when you find them in an old name. Ask a competent person why they're there. Put the isolation and the status in place first. Until then, the name may be the only warning that people see.

### The first thirty characters

**ADA:** Names are also cut off on printed lists and in menus.

Imagine two units. One is "Air handling unit, supply and extract, offices, one". The other ends with "reception, one". After thirty characters, both say, "Air handling unit, supply and". On a phone, they look the same, and the engineer has to guess.

So move the difference to the front. "Air handling unit, offices, one." "Air handling unit, reception, one." The detail about supply and extract goes into its own field.

Thirty is only an example. Look at your phone app, your job sheet and your most used report. Count the characters of a name that each one shows. The smallest number is your limit.

## Part 4 (229 words, about 1.5 min)

### A short list of short forms

**ADA:** Abbreviations save space for people who know them. For everyone else, they hide the asset.

One rule is enough. Write the word in full, unless it's on the list. The list has one page, one owner, and one meaning for each entry.

CCTV can be on it, because people know it better than the full words. UPS can be there too, but explain it, because it's also a delivery company.

PMP is never allowed. It saves one letter. And EXT is worse. It could mean extract, external, extension or extinguisher. That's four chances to send somebody to the wrong thing.

**CHALLENGER:** My engineers have typed AHU for twenty years. Now they won't find anything!

**ADA:** They will, if your system has a field for other search words. Put AHU there. The engineer who types the short form still finds the unit, and the name stays clear for everybody else.

### Let a query do the checking

**ADA:** A machine can check four of these rules. Does the name start with an approved word? Do two assets on one site share a name? Are the first thirty characters the same? And is there a temporary word inside, like "new"?

The article has the query. On ten invented assets, it found eight problems, on six of them.

It ran in two small databases, not on Maximo or MRI Evolution. For SQL SERVER, it needs small changes, and the article names them.

## Part 5 (263 words, about 1.8 min)

### A person reads the result

**ADA:** Read that list with care. The search for "new" also finds "renewable".

And two assets with the same name may be one asset, recorded twice. Or they may be two assets that need a number. Only a visit can tell.

### Forty pumps go missing

**ADA:** Now you want to rename things. Here's a warning from an invented organisation.

On a Friday, forty pumps got better names. On Monday, the monthly pump report showed none of them. The report didn't use the asset class. It searched for names that began with PMP.

Names are used in more places than you think: in reports, letters, interfaces and labels, and in people's memory.

So go in small, planned groups. First, find the reports and interfaces that search by name. Then copy the old name into its own field. That's your way back if something goes wrong.

Next, put the old and the new names side by side in a list, and ask an engineer who knows the site to read it. Load one site first, and see what happens to its reports. Then repeat the search test.

In our story, the team changed the report to use the asset class. And it added a search of all report filters to its renaming steps.

Two things make this safer. The asset number never changes when the name changes. And an old instruction or certificate can still be matched, because the old name is on the record.

Don't try to rename everything. Start with the types that people search most. Or start with the site where most jobs are recorded without an asset.

## Part 6 (142 words, about 0.9 min)

### Make the good name the easy one

**ADA:** A standard in a folder doesn't change what people type. Small habits do.

Offer the first word as a list, so nobody has to remember it. Show two good examples beside the name field.

Let one person approve new first words, within a day. If it takes a month, people will invent their own.

When the query finds a problem, send it to the person who created the record, not to a central team. People learn from their own mistakes, if you tell them kindly.

And give the same page to contractors and project teams before they send you their asset lists. Afterwards, it's a repair.

If you work on large technical systems, you may also need formal reference codes. There's an international standard for those, and the article names it. The codes work beside a plain name. They don't replace it.

## Part 7 (166 words, about 1.1 min)

### Ten assets, one try

**ADA:** Tomorrow, do a small version of the search test. Choose ten assets. Ask a few colleagues to find them, with one try each. Don't help.

Write down every word they type, and count how many they find. Now you have a number, and a list of real words. That's a better start than any opinion, including mine.

Then write your pattern on one page, with five good examples. Add the approved first words and the allowed abbreviations, and put the owner's name at the top. When the first site is loaded, repeat the search test, and compare the two numbers.

### Close

**ADA:** A good name isn't the clever one. It's the one that a tired engineer finds at the first try, on a small screen.

The query, the abbreviation table and the renaming steps are in the article on the SCAITECHS website.

**NARRATION:** Thanks for joining us. All the names and figures here were invented. Test the query and the renaming on your own release, with one site first.
