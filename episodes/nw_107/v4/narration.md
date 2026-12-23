# Maximo 7.6 to Maximo Application Suite 9.2: Prove That Nothing Was Lost: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1510. Estimated runtime at 150 wpm: 10:04 plus a 20 s end card.

## Part 1 (140 words, about 0.9 min)

### Hook

**NARRATION:** Somebody orders ten ladders. One thousand pounds.

Then she changes the delivery address. Then she changes the date. It's still ten ladders, and it's still one thousand pounds.

But the migration report says three thousand.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The ladders and the lady who ordered them are invented.

Nobody bought thirty ladders. In Maximo, every revision of a purchase order is a separate row. There were three versions, and somebody added them all up.

So before we can prove that the new system agrees with the old one, we have to know how to count. That's what we'll do today, for a move from Maximo 7.6 to Maximo Application Suite 9.2. Five small sums, a few good checks, and one page that somebody can sign.

## Part 2 (238 words, about 1.6 min)

### Follow the records downstairs

**MARK:** Think of a staircase. All your records are standing at the top. At every step, some of them leave. And each time, you write down who left, and why.

Let's use invented numbers. There are one hundred thousand work orders in the old system.

First step. Twenty thousand stay out, because of a rule that the business agreed. Eighty thousand are in scope.

Second step. Three hundred fail a quality check before they leave. So seventy-nine thousand, seven hundred are extracted.

Third step. Two hundred fail during the load. So seventy-nine thousand, five hundred are loaded.

Fourth step. Afterwards, you check them in the new system, and forty have a defect. Seventy-nine thousand, four hundred and sixty are verified.

Four subtractions. And at every step, everybody who left has a name and a reason.

### The fifth one

**MARK:** There's a fifth sum, for the day when you switch the old system off. Everything that was in it at the freeze has to be in the archive, with a label that says what happened to it. Migrated, left out, rejected.

**CHALLENGER:** We're upgrading the whole database in one go. Do we need all of this?

**MARK:** Less of it. The first three steps become one line for each table. The rows in the source, and the rows in the target. If you deliberately removed old data first, count that as excluded.

But the principle is the same. If a difference has no reason, nobody signs.

## Part 3 (227 words, about 1.5 min)

### Look from more than one side

**MARK:** Now, let's say the counts agree. Beautiful. It proves that the right number of things arrived. It doesn't prove that they're the right things.

So look from several sides. The article has fifteen checks, and I'd put them into five questions.

Are all the rows there? Is the money the same, to the penny, for each site and each currency? Do the contents and the links match? Is the set-up the same, including who's allowed to do what? And finally, can people do their work?

You need the last one, because a system can pass every technical check, and still not let Janet in the storeroom issue a filter. Janet is invented. The filter is waiting.

### Things that people forget

**MARK:** Some of these checks look small, and they aren't.

The long descriptions, for example. They live outside the main tables, and so do the attachments. So people check the work orders, and forget the forty pages of notes and the photos. Count them. Check the length of the text. And open the files. A row that says "photo" isn't a photo.

And then there's the next number. Maximo gives new records a number from a counter. If the counter is behind the highest number that you've loaded, the first new work order on Monday morning meets an old one with the same number. So check that the counter is above it.

## Part 4 (231 words, about 1.5 min)

### Two photographs

**CHALLENGER:** How do we compare two systems that are both moving?

**MARK:** You don't. You take two photographs.

One of the source, just before the final backup. And one of the target, just after the load. The counts, the totals, the fingerprints.

Keep them somewhere separate from both systems. Because test environments get refreshed, and then your evidence disappears, together with the environment.

And label every result. Which run, which system, which object. In three weeks, a sheet with forty numbers and no title is modern art.

### Count the ladders properly

**MARK:** So, back to the ladders. When you add up the purchase orders, use the current revision. Leave out the ones that were replaced, and the ones that are still being prepared. Count those separately.

**CHALLENGER:** Can't we just filter on the history flag? Old things are history.

**MARK:** It looks right, and it's a trap. Maximo also sets that flag on orders that are closed or cancelled. So if you filter on it, their value disappears. And here's the nasty part. It disappears on both sides. So the two totals agree perfectly, and they're both wrong.

There's a similar trap with statuses. A status can be defined for the whole system, for an organisation, or for one site. If your query takes all of them, some work orders are counted twice. Take the most specific one for each. The article has both queries, ready for you to adapt.

## Part 5 (293 words, about 2.0 min)

### A fingerprint for every pump

**MARK:** Now the contents. How do you compare fifty fields, on thousands of assets, without going blind?

You calculate a fingerprint. You take the important fields of one asset, put them in a row, and turn them into one short code. It's called a hash. You do it on both sides. If the codes are the same, the fields are the same. If one letter is different, the code is different.

But first, both sides have to write in the same way. The same date format, the same time zone, no spaces at the end. And decide what an empty field looks like, because different databases have different opinions about nothing.

If you skip that, and you've changed the database engine, every single row will be different. And you'll have a very bad afternoon, for no reason at all.

### The empty chair

**MARK:** There's one more subtle thing, and I like it, because it's so quiet.

Imagine five people on five chairs. The one in the middle goes home, and everybody after him moves up. If you only read the names, you can't see which chair is empty.

Some database functions do exactly that with empty fields. They skip them. So a value in one column can look like the same value in the next column, and the fingerprint is identical. The answer is to put a marker on the empty chair. The query in the article does that.

### Orphans and trees

**MARK:** Then check the families. Is there a material line without its work order? The answer has to be zero.

And the tree of locations. The site, the building, the floor, the room. Compare how deep it is, and how many places there are at each level. A tree can have all its leaves, and still have lost a branch.

## Part 6 (209 words, about 1.4 min)

### Don't call it a defect yet

**MARK:** So you put the two photographs side by side, and you find differences. Don't panic, and don't open forty tickets.

There are only four kinds. Something's missing. Something's there that shouldn't be. A value is different. Or a fingerprint is different.

Take each one, and look in your ledger first. Was it excluded by a rule? Was it rejected? Then it's explained, and you can move on. Only what's left is a real problem. And what's left stops the signature.

### One page, one colour

**MARK:** At the end of each rehearsal, make a pack. The first page is for people with five minutes. It has one colour.

Green means that all the sums close. Amber means that there are differences, and that they're explained and accepted. Red means that something has no explanation.

**CHALLENGER:** We have ninety-nine point nine percent. Surely that's green?

**MARK:** It isn't a school exam. If the last bit has an explanation, and the owner accepts it, it's amber. If it doesn't, it's red. Even if it's one record. Especially if you don't know which one.

And the people who own the data sign, one object at a time. Work orders. Assets. Purchase orders. Behind the first page, they'll find the ledger, the list of exceptions, and the evidence, with every query.

## Part 7 (172 words, about 1.1 min)

### One total this week

**MARK:** You don't need the new system to begin. This week, take one total, on a copy of Maximo 7.6. The value of your purchase orders, for one site.

Calculate it twice. Once with every revision, and once with only the current one. Then look at the difference.

If it's zero, wonderful. If it isn't, you've just found an argument that was waiting for you in the last week of your project. And you've had it early, on your own, with a cup of tea.

### Close

**MARK:** The article is on the SCAITECHS website, with the five sums, the fifteen checks and the queries. They're written for SQL SERVER, with notes for DB2 and ORACLE.

And the ladders? The report now says one thousand pounds. The two earlier versions are there as well, counted separately, one line below. Ten ladders arrived. Somebody counted those, too.

**NARRATION:** Thanks for watching. The ladders and the numbers were invented. Test every query on a copy of your own system, and let your data owners decide what they can accept.
