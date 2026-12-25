# One Supplier, Five Records: Match and Merge Without Breaking Open Orders: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; UK = "U K"; SQL = "sequel". Read at about 150 words a minute.

Spoken words: 1464. Estimated runtime at 150 wpm: 9:46 plus a 20 s end card.

## Part 1 (118 words, about 0.8 min)
### Hook

**NARRATION:** One lift company. Five supplier records.

The first has the insurance certificate. The second receives the orders. The third is on the contract. And next month, a migration will copy all five into the new system, with five fresh numbers.

**ADA:** I'm Ada, an AI-generated presenter.

Nobody decides to create a duplicate supplier. A help desk operator is in a hurry, searches for a name, and doesn't find it, because it was typed in capital letters, with "Limited" at the end. So they add a new one.

I'll show you how to find these pairs, which ones a person must check, and how to join two records without losing the orders behind them. The suppliers and figures are invented.

## Part 2 (233 words, about 1.6 min)
### What it costs

**ADA:** A duplicate looks harmless. It's only one more line in a list.

But your spend is split, so nobody sees the full amount. The insurance expires on one record, while the orders go out on another. An order travels to an old email address. And a performance report judges the company on half of its jobs.

### Clean the keys first

**ADA:** Two records are easy to compare when they're written in the same way. So first, build match keys. These are extra columns, made only for comparing. Never overwrite the original name.

For the name, use capital letters, take out the punctuation, turn the "and" sign into the word, and drop "Limited". For the postcode, use capitals without spaces.

The company number needs more care. A UK company number has eight characters, and many begin with a zero. A spreadsheet often reads it as an ordinary number, and drops the zero. Now it's seven digits long, and it finds nothing.

So if the key has only digits, add the zeros back on the left, up to eight.

Some numbers start with letters, like S C for Scotland. Keep the whole field as text, everywhere. And don't put zeros in front of the letters. In those numbers, a missing zero belongs after the letters. Our query doesn't repair them. It leaves them for a person to look at.

Companies House also says that this format may change one day.

## Part 3 (284 words, about 1.9 min)
### Seventy-two million pairs

**ADA:** Suppose you have twelve thousand suppliers. If you compare each one with all the others, that's almost seventy-two million pairs. And nearly all of them are nonsense.

So don't compare everything. Compare two records only when they already share something, like the same company number, the same postcode, or the same email. This is called blocking.

Use more than one of these. If a record has no postcode, it will never appear in a postcode block. And make sure that empty means really empty. Otherwise, all the records without a postcode will match each other, and you'll have a very strange family.

We tried the query on eight invented suppliers. Eight suppliers make twenty-eight pairs. The two blocks brought them down to five. On a large table, run one query for each block, and then join the results, because one query with both conditions can be slow.

### The score that proves nothing

**ADA:** For each pair, the query gives a name score between zero and one. One means that the cleaned names are the same.

Now listen to two pairs from our example.

Northgate Lifts Limited, and Northgate Lift Services. The score is zero point nine three. It's the same company, with an old trading name.

Westfield Cleaning, and Westfield Catering. The score is also zero point nine three. They're two different companies in one building.

**CHALLENGER:** Can't we just set the limit a bit higher, and let the system decide?

**ADA:** Where would you put it? Both pairs have the same score. If you accept one, you accept the other. No limit can separate them. Only another fact can. A company number, an email, or a phone call.

So a high score is not a decision. It's a reason to look.

## Part 4 (290 words, about 1.9 min)
### Three piles

**ADA:** That gives you three piles.

The first pile you accept by rule. Both records have the same company number. A person still checks a sample. And ask one question before you merge, because some teams keep one record for each branch on purpose.

The third pile you reject by rule. Both records have a company number, and the numbers are different. Keep a note of the rejected pair, so nobody asks again next month.

The pile in the middle goes to a person. The name is the same, or similar, but a number is missing somewhere. Even an identical name at an identical address isn't safe, because two companies in one group can share both.

For very large lists, there are tools that learn a weight for each field. One is Splink, from the UK Ministry of Justice. It's free and open source. But the three piles stay the same.

### Which value survives?

**ADA:** Now you know that two records are one company. Which address is right? Which phone number?

Don't simply keep the newer record. Agree a rule for each field.

The legal name and number come from the official company register. The address for orders comes from the latest accepted order. The certificates? Keep all of them, with their dates. The phone number is the latest one that the supplier confirmed.

And payment details stay out of the merge. Completely. A changed bank account is a well-known way to steal money. Finance checks it, with its own process. Never let a matching script write that field.

One more limit. A supplier can be one person, trading under their own name. Then the record holds personal data, and so do your matching lists. Keep those lists only as long as you need them.

## Part 5 (278 words, about 1.9 min)
### Move the links, then close the door

**ADA:** The merge itself is the dangerous part. An old supplier record is never alone. Orders, contracts, rate lists, certificates and users all point to it.

So go in order. Save both records as they are. List everything that points to the old one. Then decide what moves and what stays. That's the critical step, and you agree it with finance.

Closed orders and paid invoices normally keep their old number. They're history, and finance may already have reported them. Open orders and live contracts are the ones to discuss, one group at a time.

Then move the open items, and block the old record for new use. Block it. Don't delete it.

Last, keep the old number in a small list, called a cross-reference table. It holds the old number, the new number, and the date of the merge.

### The suppliers that came back

**CHALLENGER:** If the old record is blocked, who still needs its number?

**ADA:** Other systems do. Here's an invented case. A team merged three hundred and forty suppliers. It was careful work, and everybody was proud. One week later, sixty of the old numbers were active again.

Every night, the finance interface still sent the old numbers. The maintenance system didn't know them any more, so it created them again. Politely, and every night.

Now the interface looks in the cross-reference table first. If a number is unknown, it goes to a person. It never creates a supplier.

Reports need that table too, because it adds up the full spend across the old number and the new one.

And if you're in a migration, do all of this in staging, before the load. Then the new system never meets the duplicates.

## Part 6 (120 words, about 0.8 min)
### Keep the list clean

**ADA:** A clean list gets dirty again at the speed of the old process. So change the process a little.

Before anyone adds a supplier, they search by company number or postcode, not only by name. They ask for the number, or they write down why there isn't one. One small team approves new suppliers, within an agreed time. If approval takes too long, people will find a way around it.

Then run the matching query every month, on the new records only.

And measure two things. How many new duplicates did you find? That tells you whether the door is closed. And how many pairs still wait for a decision? That tells you whether anybody is working on the list.

## Part 7 (141 words, about 0.9 min)
### Tomorrow morning

**ADA:** Tomorrow morning, take the supplier you use most. Search for it by postcode, not by name.

If two records appear, don't merge them yet. Look at which one has the insurance, which one has the open orders, and which one is on the contract.

Then show that one example to procurement and finance, and agree who decides each field. One real pair will teach you more than a long policy.

### Close

**ADA:** Finding two records that look alike is the easy half. Knowing what hangs on each of them is the half that saves your orders.

The query, the field rules and the merge steps are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. Every supplier here was invented, and we ran the query on DuckDB only. The text functions differ in other databases, so test it on your own release.
