# Merge Two Spare Parts Catalogues Without Losing Count of the Stock: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; IBM = "I B M"; SQL = "sequel"; F three hundred is read as written; part endings are read letter by letter. Read at about 150 words a minute.

Spoken words: 1461. Estimated runtime at 150 wpm: 9:44 plus a 20 s end card.

## Part 1 (92 words, about 0.6 min)

### Hook

**NARRATION:** Three boxes of bearings, at fifty-eight for each box. That's a value of a hundred and seventy-four. Now somebody loads the same stock as three single pieces, at fifty-eight each. The value is still a hundred and seventy-four.

Finance is happy. But the shelf holds thirty bearings, and the system says three.

**ADA:** I'm Ada, an AI-generated presenter.

You'll learn how to merge two spare parts catalogues without that surprise. We'll match the parts, convert the units, and prove that the stock survived. The parts, the makers and the prices are all invented.

## Part 2 (279 words, about 1.9 min)

### The same bearing, twice

**ADA:** Two maintenance teams join one system. Each one brings its own catalogue of spare parts, also called an item master. Both use the same bearing, but under two different numbers.

If you load both lists as they are, the new system sees two parts. It will order one, while the other sits on a shelf.

If you join them carelessly, it's worse. Then the count itself can be wrong, as you've just heard, and an engineer can't trust the number on the screen.

### Don't trust the description

**ADA:** So how do you find the pairs? Most people start with the description. But descriptions are written by people. One team writes "bearing, twenty-five millimetres, sealed". Another writes "pump bearing". It may be the same thing, and it may not.

The best key comes from outside: the maker, plus the maker's own part number.

You need both. Two makers can use the same short number for different things. In our example, there's an F three hundred from one maker at about four, and an F three hundred from another at nineteen. They aren't the same part.

And use the maker's number, not the order code from the shop.

### Clean gently

**ADA:** To compare the numbers, remove the spaces and the dashes, and use capital letters. Then stop.

Don't remove zeros, letters or endings. Two of our bearings differ only in the last few characters, and they're different parts. The ending often describes the seal, the voltage or the material.

Even gentle cleaning can go wrong. Without the dashes, two different numbers can look the same. So always show the original text to the person who confirms the match. They'll often see in a second what the cleaned version hides.

## Part 3 (285 words, about 1.9 min)

### What does "one" mean?

**ADA:** Now the units, because they decide whether your stock is right.

A part has at least two units. The order unit is what the supplier sells, for example a box of ten. The issue unit is what the engineer takes, one piece. A conversion factor joins them.

For every part, ask three questions. What does "one" mean in the stock count? Does the price belong to a piece, or to a box? And which conversion does the new system need before it can order?

That last question is very practical. An IBM Support note explains it for Maximo. When the order unit and the issue unit are different, and no conversion joins them, the reorder skips the item. In IBM's example, the item doesn't appear in the preview at all.

The note lists releases from five point two to seven point six. On Maximo Application Suite, do the same test yourself. In another product, ask the same question.

So check that every item with two units has its conversion, even when the factor is one. And test one reorder before go-live.

### A box is not a unit

**ADA:** Some units are friendly. A metre is always a metre, although a cut piece may no longer be useful stock. A set raises a question, too: what's in it? But a box, a roll or a drum has no general size. The size belongs to the part.

**CHALLENGER:** Can't we just say that a box is ten? It nearly always is.

**ADA:** "Nearly always" is how you get the wrong stock. Never use one general rule. Ask for the pack size of each part. And if there's no answer, don't let the system guess. Put that part on a list, and let a person find out.

## Part 4 (278 words, about 1.9 min)

### Let a query propose

**ADA:** With clean numbers and known pack sizes, a query can find the pairs. It builds the two keys, turns every quantity into pieces, and groups the records. We tested it on six invented records, in one small database.

Look at the bearing in the result. Two records, two different units, seventy pieces, and a value of four hundred and thirty-four. That's six point two for one piece. And the two F three hundreds stay apart, because their makers are different.

When you read the list, look first at the groups with more than one unit. Those are the ones that can go wrong, because somebody has to know what each unit means. Our bearing is one of them: pieces in one catalogue, boxes in the other.

Then look for what isn't there. The query leaves out records without a part number. Otherwise, all of those from one maker would fall into one group, and look like the same part. List them separately, and include them in your totals.

The makers' names need cleaning as well. "Brightwell" and "Brightwell Limited" are one maker.

### Let a person decide

**ADA:** The query proposes. A person who knows the parts confirms, at least for everything that's critical or expensive.

And please remember that similar doesn't mean interchangeable. Two makers may sell parts that fit the same machine. That doesn't make them one item. If your engineers use either of them, record the second one as an alternate. The stock stays correct, and the storekeeper sees the choice.

For fire, gas, electrical, lifting or pressure equipment, a query must never decide that one part can replace another. That's a decision for the responsible engineer, with the maker's documents.

## Part 5 (253 words, about 1.7 min)

### Three totals, not one

**ADA:** Now you've loaded the stock. How do you prove that it's right?

Many teams check one number, the total value. You already know why that isn't enough. Thirty pieces at five point eight, and three pieces at fifty-eight. Both give a hundred and seventy-four.

So use three totals for each storeroom.

The first is the value. It must agree with the source, and with finance.

The second is the pieces, after conversion. In our six records, the plain sum of the quantities is eighty-eight. The true number of pieces is a hundred and fifteen. If your new system shows eighty-eight, some boxes were counted as pieces.

The third is the records. Every old item number was either loaded, merged, or left out for a reason.

And add one more test for merged parts. Compare the cost of one piece in the two catalogues. For our bearing, it's six point five in one and five point eight in the other. That's believable. If one were ten times the other, the unit would probably be wrong.

### The numbers that people forget

**ADA:** Here's an invented case. A team converted the stock perfectly. But the merged item kept the reorder point from the first catalogue, and the order unit from the second.

So the system ordered forty boxes, and not forty pieces.

They had forgotten that stock isn't the only quantity. The reorder point is one. So are the order quantity and the minimum. Now every number that means a quantity is on one list, and the same factor changes them all.

## Part 6 (152 words, about 1.0 min)

### The order of work

**ADA:** Let's put it in order. First, set aside the dead items. No stock, no movements for years, and no link to an asset or a job plan. They may not need to move at all. Let the owner sign that list, and keep it.

Then clean the makers and the part numbers. Then confirm the pack sizes, because most errors start there. Then propose the pairs, and an engineer confirms them. Load the stock. And at the end, count a sample of real shelves.

**CHALLENGER:** If all three totals agree, why does somebody still have to walk to the shelves?

**ADA:** Because the totals compare one list with another. Only the shelf can tell you whether the list was true.

And keep a table of old and new numbers for as long as old labels exist. Print the old number on the new label for the first year. People search with what they know.

## Part 7 (122 words, about 0.8 min)

### Ten parts

**ADA:** Tomorrow, choose ten parts that arrive in boxes. For each one, find the pack size, the price, and the number in the system. Then go to the shelf and count the pieces.

If all ten agree, you've got a good start. If one doesn't, you've found it while it's still one part, and not a whole catalogue.

### Close

**ADA:** A merge has worked when the money agrees, the pieces agree, and an engineer opens a drawer and finds what the screen promised.

The article on the SCAITECHS website has the query, the results and the checklist.

**NARRATION:** Thanks for watching. The parts, makers, prices and quantities were invented. Test the query and one full reorder on your own release before you sign the stock load.
