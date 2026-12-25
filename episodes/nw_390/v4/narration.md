# Many Spellings, One Manufacturer: Clean a Text Column Into a Standard List: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; TX1 = "T X one"; TX2 = "T X two". Read at about 150 words a minute.

Spoken words: 1444. Estimated runtime at 150 wpm: 9:38 plus a 20 s end card.

## Part 1 (92 words, about 0.6 min)

### Hook

**NARRATION:** "How many pumps do we own from this manufacturer?" The report says a hundred and forty. The true answer is at least two hundred and forty-four.

Nobody lost a hundred and four pumps. They're all in the register. The maker's name is just written in six different ways.

**MEI:** I'm Mei, an AI-generated presenter, and the makers in this film are invented.

You'll see how to group those spellings in minutes, where the computer should stop and ask you, and how to keep each decision, so you never have to make it twice.

## Part 2 (216 words, about 1.4 min)

### The records are fine

**MEI:** Capital letters. "Limited" at the end, or "Ltd". A comma. Two letters swapped. It happens in every column where people type freely what should come from a list. Manufacturer, trade, room type, even the colour of a pipe.

This isn't the same job as removing duplicate records. Here, no asset is merged, and no asset is deleted. You keep every record, and you correct one column. At the start there are five hundred assets, and at the end there are still five hundred.

### Count first

**MEI:** Start with a list of the different values, and the number of records behind each one. Put the biggest count at the top. Don't open the records yet.

Our invented column has five hundred assets and four makers. It holds sixteen different texts. The five most common ones cover three hundred and eighty-five records. That's seventy-seven per cent.

So if you review in that order, the first few minutes bring most of the benefit. It's a good feeling, and you should enjoy it. The rest is slower.

Look at the bottom of the list as well. A value that appears only once or twice is often a typing error. But it can also be a rare maker, and perfectly correct. So rarity is a reason to look. It isn't a reason to change.

## Part 3 (226 words, about 1.5 min)

### A fingerprint for text

**MEI:** Now let the computer do the easy part. It makes a fingerprint, which is a simplified copy of the text, used only for comparing.

The recipe is short. Write the text in capitals. Remove the punctuation and the extra spaces. Split it into words. Drop legal words, like Limited. Then put the words in alphabetical order, without repeats.

So "Pumps, comma, Brayford" and "Brayford Pumps Limited" become the same two words, in the same order. Same fingerprint, same group.

Notice that the original text doesn't change. The fingerprint never replaces it in the register or in a report. It's only a way to put similar things on the same pile.

On our column, sixteen texts became eleven groups. One maker had five spellings in one group, with two hundred and forty records. Another had two spellings, with a hundred and ten. Each group also shows its most used text, and that's a good candidate for the standard name.

Read every group before you accept it. A fingerprint can join two different makers whose names contain the same words. And it can't know that a company changed its name.

One technical trap. If your data has names with accents, turn the accented letters into plain letters first. The version in the article replaces them with a space. So a name like Müller would be cut in two.

## Part 4 (280 words, about 1.9 min)

### One letter from trouble

**MEI:** The fingerprint finds capitals, commas and word order. It misses typing errors. For those, we can measure the edit distance. That's the number of letters you must add, remove or change, to turn one text into the other.

Take our invented makers. "Kestrel Air", and the same name with one wrong letter, have a distance of one. It's the same maker. "Brayford", with two letters swapped, has a distance of two. That's the same maker too.

Now "Oakmoor Controls" and "Oakmere Controls". The distance is three. And those are two different companies.

**CHALLENGER:** So we set the limit at two, and let the computer join everything up to it?

**MEI:** On these few pairs, that would even work. That's what makes it dangerous. A typing error and a different company are only one step apart. Think of short names, like TX1 and TX2. They differ by one character, and they may be two makers. No fixed limit is safe for the whole column.

So use the result as a list of suggestions, with the number of records beside each pair. A person who knows the assets says yes or no. And for some names, only that person can help. No program knows that an old brand now belongs to a company with another name. When someone tells you that, write the reason down.

Start with the pairs that cover the most records, and look hard when both names have many.  A typing error rarely appears seventy times.

Power Query Online has a similar tool, called Cluster values. It uses a similarity threshold, which is nought point eight unless you change it. The same advice applies. Read the groups before you use them.

## Part 5 (297 words, about 2.0 min)

### Write it down once

**MEI:** Now you have decisions. Where do they go?

Not into a long series of corrections by hand. Nobody can check those later, and the next file brings the same errors again. Put them in one mapping table, with a row for each original text, who decided, and when.

There are three kinds of decision. "Map" gives the standard value. "Blank" says that the text means nothing, like "N slash A". And "ask" says that somebody is still finding out.

Here's the clever part. A correct value gets a row too, mapped to itself. Then a missing row always means one thing. Nobody has looked at this text yet. When next month's file arrives, you'll see the new spellings at once, and all the old decisions simply work again.

### Twelve records called Brayford

**MEI:** After one review, our five hundred records look like this. Four hundred and sixty-five are mapped to a standard maker. Twenty-three are agreed blanks, because the field said "N slash A". And twelve aren't mapped yet.

Those twelve say only "Brayford". One word.

**CHALLENGER:** That's obviously Brayford Pumps. Why not just map it?

**MEI:** Is it? It could be the pump maker. It could also be a place. So we ask, and we don't guess. That's why the answer at the start was "at least" two hundred and forty-four.

### The maker that disappeared

**MEI:** Guessing has a price. In another invented example, a team replaced every text that contained the letters O, A, K with one maker. A supplier of safety controls vanished from the register.

The rule had searched for a part of a word. And it had overwritten the original text, so nobody could see what had been there. The team had to restore the column from an export. Now it maps whole texts only, and the original value stays in its own column.

## Part 6 (167 words, about 1.1 min)

### Close the column

**MEI:** Cleaning is only half of the work. If people can still type anything, new spellings arrive the next morning.

So the field should use a list, not free text. One named person can add a value. And there must be a quick way to ask for a missing one, because an engineer with a new pump won't wait two weeks.

Each time you load data, report the texts that have no row in the mapping table. That report should be short, and somebody should read it.

Avoid a value called "Other", if you can. It tends to become the most popular maker in the building. If you need it, make a comment mandatory, and read those comments each month.

Two details for the technical people. Some databases ignore capitals when they compare, so your counts may differ from ours. And if the field is completely empty in some records, count those separately first. Our invented column has none. Otherwise, they'll look like texts that nobody has mapped.

## Part 7 (166 words, about 1.1 min)

### Five values tomorrow

**MEI:** Tomorrow, choose one column. Manufacturer is a good start. Count the records behind each different value, and look only at the top five.

If two of them are the same maker, you've already found something worth fixing. Write those five decisions in a small table, with your name and the date. That's the first page of your mapping table.

Then show the list to the people who use the report. They should see the new names before the numbers change.

### Close

**MEI:** Both queries and the table are in the article on the SCAITECHS website. We tested the grouping in one database, and text functions have other names in other products. So adapt them first, and read every group before you accept it.

The computer is very good at finding names that look alike. Knowing which ones are alike is still your job.

**NARRATION:** Thanks for watching. The makers, assets and figures were invented. Try the queries on a copy of your own data, and keep the original text.
