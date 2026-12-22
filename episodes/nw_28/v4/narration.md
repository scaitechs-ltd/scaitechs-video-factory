# Bronze to Gold for an EAM Archive: A Small Pipeline You Can Run: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1358. Estimated runtime at 150 wpm: 9:03 plus a 20 s end card.

## Part 1 (87 words, about 0.6 min)

### Hook

**NARRATION:** A checksum can prove that nobody has changed one character of your archive. It can't tell you that half the rows were missing on the day you made it.

You'd have perfect proof of an incomplete copy.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll see how to build an archive that people can read and auditors can check. And you can run the whole thing on a laptop, because the script comes with the article.

## Part 2 (185 words, about 1.2 min)

### Two readers

**MARK:** An old asset management system is about to be switched off. Who comes back to its data?

First, an engineer. Engineers want the repair history of a pump, in words they understand.

Then an auditor. Auditors want proof that nothing was changed or lost.

One copy can't serve them both. The engineer needs clear names and joined tables. The auditor needs the original, untouched.

So a good archive has layers, and each layer makes one promise.

Bronze promises that nothing changed. Silver promises that the meaning is right. Gold promises that people will understand it.

### Our example

**MARK:** We'll follow one invented example from start to finish. It's the one in the script, so you can check every figure I give you.

One thousand work orders, at two sites. Two thousand status changes. Two hundred and fifty long descriptions.

Three faults are planted in there. Think of them as an egg hunt for data people.

The script uses Python and Duck D B, a free database that needs no server. It creates its own data and connects to nothing, so there's nothing of yours in it to break.

## Part 3 (203 words, about 1.4 min)

### Bronze: copy it as text

**MARK:** Bronze first. Export the tables, and load every column as text.

**CHALLENGER:** Text? Dates and numbers too? That sounds like a step backwards.

**MARK:** It feels wrong, and it's right. Suppose a date says the thirty-first of February. If you ask for real dates during the export, that value is lost, or the load stops. Text keeps what was really there, even when what was there is nonsense.

An auditor would rather see the nonsense.

There's one exception. If you read directly from the database into files, you can keep the types of the source. What matters is that no value is changed or dropped on the way.

Next, write a manifest. That's a small list with one entry for each file. Which table, which run, when the source was frozen, how many rows. And a checksum, which is a fingerprint calculated from the content. Change one character, and the fingerprint no longer matches.

Now remember the opening. The fingerprint only protects the file from that moment on. So compare the row count with the source database as well, and keep both results.

And store the manifest away from the files, with different access rights. A person who can change both can hide a change.

## Part 4 (183 words, about 1.2 min)

### Silver: give it meaning

**MARK:** Silver turns text into real dates and numbers, and codes into meaning.

The big decision is what to do with a value that doesn't fit. The script follows two rules. Never drop a row. Never guess. The row moves to a reject table, with the reason beside it.

Then come four traps that Maximo data sets for you.

Keys repeat. The same work order number can exist at two sites, so join the site and the number.

Sites invent their own statuses. Keep the word people saw, and the internal value behind it. In ten years an old email may say "awaiting parts", and nobody will remember what that meant.

Long text lives in a table of its own, with formatting tags inside.

And the one that's easy to miss: words are shared. In our example, the code for a closed record sits in two lists, one for work orders and one for purchase requests.

Join without saying which list you mean, and every closed work order appears twice. So does its cost. It's a very quick way to double your maintenance budget.

## Part 5 (297 words, about 2.0 min)

### Close the ledger

**MARK:** Now the part I like best. The ledger.

Every row in bronze must be in silver, or in the reject table. There's no third place.

In our example, one thousand rows went in. Nine hundred and ninety-seven reached silver. Three were rejected. The gap is zero.

There's our egg hunt. Two work orders have a status that nobody recognises, and one has an impossible date.

**CHALLENGER:** So the row count matches. Can we go home?

**MARK:** Not yet. Lose one row and double another, and the count is still perfect. The cost is wrong, and nothing tells you.

So add up the hours and the money too.

Bronze holds two thousand six hundred and sixty-nine labour hours. Silver has eleven and a quarter fewer, and those are sitting in the reject table.

The total cost is one hundred and sixty-nine thousand, seven hundred and forty-seven pounds. Silver holds one hundred and sixty-eight thousand, seven hundred and fifty-two. The other nine hundred and ninety-five belong to our three rejected rows.

Every gap is zero. The script also checks that each key is unique. If anything doesn't balance, it ends with an error code, so a scheduler sees a failure and doesn't carry on smiling.

### What about the rejects?

**MARK:** Rejected doesn't mean deleted. A named owner looks at each reason and decides.

Take the two with the unknown status, which is called "old code". Somebody removed it from the list years ago, while old records still used it.

The data owner confirms that it meant closed. The team adds one line to a mapping table, with the name, the date and the reason. Then they run silver again.

Bronze stays exactly as it was. That's the great gift of layers. You can correct the meaning as often as you like, because the original never moves.

## Part 6 (231 words, about 1.5 min)

### Gold: names for strangers

**MARK:** Gold is for people who never saw the old system.

In five years, who will know what a column called "act lab hours" means? So give every column a plain name. Site. Asset. Year. Labour hours. Total cost.

Let each view answer one question. And start with five or six views, not fifty. Work order history, asset history, cost by asset and year, purchase orders, and so on.

How do you choose? Ask the people who search the old system today what they type first.

### On the way to a real archive

**MARK:** A real archive needs more than my thousand rows. A few things tend to go wrong.

People export the tables and forget the dictionary. Maximo keeps the title and the remarks of each table and column in two tables of its own. Take them along. Without them, you've archived a crossword and thrown away the clues.

People forget the attachments. Those files need their own path, and an index.

People forget the oddities of text files. Character sets, line breaks inside a description, and images can all break an export. A direct read from the database avoids most of that.

And people lock the storage too soon. Bronze holds names and comments as well. Decide how long each table stays, and how a record is removed when a rule asks for it. Do that before you make the storage write-protected, because afterwards may be too late.

## Part 7 (172 words, about 1.1 min)

### Tomorrow morning

**MARK:** Tomorrow morning, give this half an hour.

Run the script. Look at the three rejected rows. Then open one of the exported text files, change one character, and calculate its checksum again. It no longer matches the manifest. It's oddly satisfying.

After that, choose one real table, and answer three questions. How many rows does the source have today? Which sum would prove that nothing was lost? And who will own the rejects?

If the third answer is a long silence, start there.

When the real archive exists, test it with real people. One search, and one restore.

### Close

**MARK:** Bronze keeps the truth, silver explains it, and gold makes it useful. The ledger is what lets you say so in front of an auditor.

The script is with the article on the Sky Tecks website, and the same logic carries over to larger platforms, though some functions have other names there.

**NARRATION:** Thanks for watching. All the data was invented, including the three mistakes. Yours will be real, so go and find them early.
