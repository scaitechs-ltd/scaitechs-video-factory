# One Model for Maximo and MRI Evolution: Assets, Locations, Jobs and Contracts: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; IBM = "I B M"; UTC = "U T C"; SQL = "sequel". Read at about 150 words a minute.

Spoken words: 1474. Estimated runtime at 150 wpm: 9:50 plus a 20 s end card.

## Part 1 (119 words, about 0.8 min)

### Hook

**NARRATION:** The new dashboard shows one thousand one hundred and sixty jobs. The monthly pack shows one thousand and seventy. It's the same month. And both figures are right, each for its own question.

**MEI:** I'm Mei, an AI-generated presenter.

That month is invented, and we'll find the ninety jobs later. The figures come from two maintenance systems that use the same words for different things.

You'll learn how to build one shared model for Maximo and MRI Evolution in Databricks. What to share, how to make keys that never collide, and how to keep statuses, dates and history honest.

We read the Microsoft pages on the twenty-sixth of December 2026, and the IBM and MRI pages partly as stored copies.

## Part 2 (167 words, about 1.1 min)

### Do you need one model?

**MEI:** First, ask whether you need one model at all. It costs work every month, because both systems keep changing.

If the two systems cover different work, put two reports side by side. They're ready in days, but there's no common total.

If you need common totals, build a shared layer on top. That's the usual choice. The source stays visible, but the mappings need an owner.

And there's a third way, one merged register, with one record for each real asset. Use it only if a person confirms each match. A wrong match is hard to undo.

### Meet late, not early

**MEI:** Databricks describes three layers. Bronze holds raw data. Silver holds checked data. Gold is for business use.

With two systems, split silver in two. First, clean each system by itself, with its own rules and its own words. Only then, bring them together in a shared silver layer. That way, a change in one system stops at its own tables. The price is more tables to run and to explain.

## Part 3 (204 words, about 1.4 min)

### What does one row mean?

**MEI:** Share only four things. Places, assets, jobs and contracts. And for each table, write in one sentence what a row means.

That sounds easy, but every word has a trap.

Take places. In Maximo, locations are a free tree of any depth. In MRI Evolution, there are named levels: site, building, floor, location. So report on buildings, where both can agree.

Take assets. One plant can be one record, or twenty.

Take jobs. One round of checks can be one job, or forty. In Maximo, the work order table also holds tasks, activities, changes and releases, so you have to filter them. A useful sentence is: "One row for each visit that somebody can be sent to do."

And contracts are the hardest. Maximo has many contract types, mostly for buying, leasing and warranty. In MRI Evolution, a contract has rates, dates and service levels. It's the same word, with another meaning.

**CHALLENGER:** So how can we share a contract table at all?

**MEI:** Share only the service contract. That's the agreement that says which places are served, from which date, with which targets. If Maximo doesn't hold it, a named person fills a small table, with the building, the contract, the start and the end.

## Part 4 (301 words, about 2.0 min)

### Keys that can't collide

**MEI:** Now the keys. Two systems will use the number one thousand and one for different things. So put the source in every key.

Start with a readable text key. The source, the site and the number. It's long, but anyone can read it, and it's the same after every reload. A number that Databricks generates is short, but it can change after a rebuild.

Four details make the key safe.

First, empty parts. One common function skips an empty value. Then two different records can get the same key. The article shows a safer way, where the whole key becomes empty, and you can find the bad row.

Second, capital letters. By default, Databricks sees a small "a" and a capital "A" as different. Many SQL SERVER databases treat them as equal. Choose one form. But first check that no two codes become the same.

Third, the key can change. If an asset moves to another site, a key with the site in it is new. So keep the internal number of the source too, and link the old key to the new one.

**CHALLENGER:** And the fourth? Doesn't a primary key in Databricks stop duplicates anyway?

**MEI:** No, it doesn't. And that's the fourth detail. Databricks accepts a primary key, but doesn't enforce it. So test for duplicates after each load. The article has a view that puts the jobs of both systems into one list, and a query that looks for duplicates. It must return no row. We didn't run them, and some of the names are invented.

If one real pump is in both systems, keep both keys. Link them in a small table that says how they were matched, who confirmed it, and when. Match on the serial number first, then on the tag. Never on the description alone.

## Part 5 (128 words, about 0.9 min)

### A status map with an owner

**MEI:** Statuses need a map too. Keep it as a table with an owner, not hidden in the lines of a query.

In Maximo, first go from the word on the screen to the internal value. For MRI Evolution, use the states of your own system, and ask questions. Is there a state for "blocked", or only a note? Does "done" mean that the work is finished, or that somebody reviewed it?

The article has eight shared statuses, with the Maximo values, and a question for each one.

Two rules matter. Each source and code needs exactly one row in the map. With two rows, the jobs are counted twice. And a code that nobody has mapped must show as "unmapped", on the page, where people can see it.

## Part 6 (140 words, about 0.9 min)

### Two times for every job

**MEI:** Somebody reports a job in London, at half past midnight, on the first of July. In UTC, that's half past eleven at night, on the thirtieth of June. So the job moves to another month.

That's why you store both. UTC, to measure how long a job took. And the local time that people saw, to decide the day and the month. Store the name of the time zone as well.

In Databricks, the connector for SQL SERVER doesn't capture the time zone. The documentation says that dates arrive in UTC format. If your source column holds local time, it can get a wrong label. So take one job from a summer day, whose real time you know, and test it.

For MRI Evolution, the public page doesn't say how the time values are stored. That's to confirm with MRI.

## Part 7 (157 words, about 1.0 min)

### History, where a report needs it

**MEI:** A building moves to another contract in May. The jobs of March must stay under the old one. So you need one row for each version, with a start and an end.

Databricks can build such a table from a stream of changes, or from full daily copies. A daily copy misses a value that changed twice in one day.

Keep history for the contract of a building, the building of an asset, and how critical it is. Don't keep it for descriptions, phone numbers or corrected spelling.

**CHALLENGER:** So after the first load, last year's jobs find their old contract?

**MEI:** Normally not. With daily copies, history starts at your first load, not on the day of the contract. If you load in May, a job from March finds no version. And the wrong kind of join drops it, without a word. So load the old contract dates from a list, or count the jobs without a version.

## Part 8 (153 words, about 1.0 min)

### The ninety jobs

**MEI:** Back to our invented month. Maximo holds six hundred and twenty jobs. MRI Evolution holds five hundred and forty. Together, that's one thousand one hundred and sixty.

But ninety jobs are in both. The helpdesk logs a leak in MRI Evolution. And the specialist team opens a Maximo work order, for the same visit. So the real total is one thousand and seventy.

The team doesn't delete anything. It keeps both rows, and adds the key of the partner job. The count of visits uses only the row of the system that owns the job.

### Where AI helps

**MEI:** AI can suggest which columns match, draft the rows of a map, and find assets that look like twins. But it can't know that "complete" means "signed off" in your contract. And it can invent table names for MRI Evolution, where little is public. So give it your own column list, and let the owner approve every row.

## Part 9 (105 words, about 0.7 min)

### What to do tomorrow

**MEI:** What can you do tomorrow? Take one building and one month. Write one sentence for each table: what does a row mean? Then ask both owners whether they recognise the figures.

### Close

**MEI:** So share little, keep the source in every key, and give every map an owner.

The article on the SCAITECHS website has the comparison of the four tables, the status map, the queries, and a checklist for the first shared report.

**NARRATION:** Thanks for watching. The month, the leak and the figures were invented. This is general information. Your screens and your release may differ, so ask your administrator, and test everything outside production first.
