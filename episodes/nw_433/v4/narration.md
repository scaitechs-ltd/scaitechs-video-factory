# Two Asset Registers, One Building: Reconcile Maintenance With Finance: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; IAS = "I A S"; FRS = "F R S"; IFRS = "I F R S"; KPMG = "K P M G"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1488. Estimated runtime at 150 wpm: 9:55 plus a 20 s end card.

## Part 1 (91 words, about 0.6 min)

### Hook

**NARRATION:** Ask the maintenance team how many assets the site has, and they say five thousand two hundred. Ask finance about the same site, and they say six hundred and forty.

Nobody made a mistake. Both numbers are right.

**ADA:** I'm Ada, an AI-generated presenter.

This is about data. It isn't accounting advice, and your accountants decide how an item is treated, under the rules that apply to you.

You'll learn how to link the two lists, how to sort the differences into four groups, and how to stop them drifting apart again.

## Part 2 (307 words, about 2.0 min)

### Two lists, two questions

**ADA:** The site is invented, but the situation is easy to recognise.

The maintenance register holds everything that someone inspects, repairs or replaces. The finance register, often called the fixed asset register, holds what the organisation bought, and spreads over several years as a cost.

That spreading is called depreciation. What's left on the books is the net book value. It isn't the price of a new machine. It isn't what a buyer would pay, either.

So the two teams see the same boiler house differently. Maintenance sees one row for each pump. Finance may see one row for the pump set. For maintenance, a location is a room. For finance, it's a cost centre. In one list, the end of life is the day the machine was removed. In the other, it's the day it was disposed of.

So don't aim for the same number of rows. Aim for a reason behind every difference.

### Why bother?

**ADA:** Because linked lists answer simple questions. Which machines on the books are no longer in the building? What did we spend on an asset with no book value left? Which replacements will reach next year's budget?

There's an accounting reason too. The international standard IAS sixteen covers this kind of equipment. KPMG explains one of its rules like this. Significant parts with different lives are depreciated separately. When such a part is replaced, what's left of the old part leaves the books.

Finance can only do that if somebody reports the replacement.

IAS sixteen isn't the only set of rules. In the UK and the Republic of Ireland, some organisations use FRS one oh two instead, and a revised version applies mainly from the first of January 2026. Your accountants know which standard is yours.

The maintenance team often knows first that a compressor was replaced. Finance may learn it two years later.

## Part 3 (223 words, about 1.5 min)

### A small table in the middle

**ADA:** Many teams start by adding one field to the maintenance asset, called "finance number". It works for a while. Then one finance record covers six machines. Or one machine was paid for in two projects. One field can't hold that.

Use a small bridge table instead. Each row links one machine to one finance record. So one record can have many machines, and one machine can have many records.

Add three more facts to each row. What type of link is it, for example, part of a set? Who confirmed it? And on what date? A link with a name and a date can be trusted, or questioned. A link without them can only be believed.

**CHALLENGER:** Why not give both systems the same asset number, and forget the bridge?

**ADA:** Because they don't list the same things. Two pumps in one set are two machines, and one investment. No shared number can be right for both.

To fill the bridge the first time, start with the finance record, because there are fewer of them. Look for the purchase order, the project number, the serial number or the invoice.

Some descriptions won't help you. "Plant room works, phase two" needs a person who was there.

And begin with the most valuable records. In many registers, a small number of rows holds most of the value.

## Part 4 (269 words, about 1.8 min)

### Four letters for every difference

**ADA:** When the first links are in place, the differences fall into four groups. Give each one a letter.

Group A is maintained, but not on the books. That's often normal. Organisations usually set a minimum cost, and cheaper items never reach finance. Leased equipment, or the landlord's equipment, may follow other rules. Record the reason once, and the item leaves your list.

Group B is on the books, with no machine linked. This one needs a walk. The machine may be gone. Or it's there under another name, and only the link is missing.

Group C is retired, but still on the books. That's a message nobody sent. The engineer closed the asset, and no one told finance.

Group D is the strangest. Finance has disposed of it, and maintenance still works on it. Sometimes the wrong unit was written off. Sometimes a machine was sold on paper, and it's still running.

The article has a query that starts from the finance register, and gives each record its group. We tested it in a small database, with five finance records and six machines, all invented. A second query finds group A, from the other direction.

Some records are disposed of, and have no machine linked. They get their own label. If the machine is really gone, nothing is wrong. But if only the link is missing, group D may be hiding there.

There's one more gap. A set with one retired pump and one live pump counts as "agrees". That's right for this query, but finance may want to know about the retired pump. So list those sets separately.

## Part 5 (210 words, about 1.4 min)

### Put money beside the letters

**ADA:** A list of ninety differences doesn't say much. The value behind them does.

In our invented example, the five records have a book value of fifty-seven thousand nine hundred. Records worth twenty-three thousand five hundred agree. A chiller worth twenty-two thousand has no machine linked. A retired boiler still shows twelve thousand four hundred.

Add the chiller and the boiler. Thirty-four thousand four hundred needs an answer. That's more than half of the book value, and it comes from two lines.

**CHALLENGER:** So if a machine has no book value left, can we ignore it?

**ADA:** No, and here's why. The fifth record is a passenger lift. Finance disposed of it, and its book value is zero. So in money, it doesn't appear at all. But the lift is still in use.

It can be the most urgent line on the page. A lift that's missing from one list may also be missing from an insurance or inspection list. And ask your insurer which value to insure, because the book value answers another question.

Money does not decide safety. An item with a book value of zero may still need inspections. Never stop maintenance because finance has closed a record. A competent person decides what a machine needs while it's in use.

## Part 6 (245 words, about 1.6 min)

### One walk, two directions

**ADA:** A site visit is expensive, so use it for both lists. Take the machines and the finance records for the same rooms, and check them together.

Go from the list to the floor, and you'll find what's missing. Go from the floor to the list, and you'll find what was never recorded. If you only do the first, group A stays invisible.

### Who tells whom

**ADA:** On the day you finish, the links are correct. To keep them correct, three events need a message. A new machine, a replacement, and a removal. If finance follows costs by site, a move between sites may be the fourth.

Say a machine is replaced. In the maintenance register, one goes out and one comes in. Finance gets the date, the reason and the cost, and decides how to treat it. Then the bridge gets its new link.

You don't need an interface. For most organisations, a monthly list is enough. A shared file with ten lines, sent on a fixed day, beats an automatic message that nobody reads.

Here's an invented case. Finance paid insurance for a chiller that had left. Its replacement, installed three years before, was on no insurance list. It had been booked as a repair.

Now the job form asks one question when it closes. Was a machine replaced?

And if you're planning a migration, build the bridge before the load. Keep the old numbers of both sides. They may be the only clue that joined two records.

## Part 7 (143 words, about 1.0 min)

### Tomorrow morning

**ADA:** Tomorrow morning, find one name in finance, and arrange half an hour together. Each of you brings a list for one building.

Start with the most valuable finance record. Can the maintenance side point to the machine? If yes, write the first line of the bridge, with a name and a date. Then take the next one.

In the first month, the fifty most valuable records are a realistic goal.

### Close

**ADA:** You won't have a perfect register after a month. You'll know how much of the book value you can point to, and that number can grow.

The query, the bridge table and the checklist are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The site, the machines and the figures were invented. Ask your accountants about the rules, and test the query on your own release before you use the result.
