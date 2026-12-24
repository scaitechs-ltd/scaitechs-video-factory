# Rotating Assets in Maximo: One Motor, Three Places, One History: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1442. Estimated runtime at 150 wpm: 9:37 plus a 20 s end card.

## Part 1 (97 words, about 0.6 min)

### Hook

**NARRATION:** You move a repaired motor back to the store. Maximo says: success. The transaction is written. And the stock balance doesn't change.

That's a known defect in Maximo Manage nine point zero, nine point one and nine point two. If your store holds rotating assets, it could be happening to you today.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll see how Maximo follows one motor through its whole life, where that story breaks, and how to find storeroom balances that no longer match the shelf.

## Part 2 (116 words, about 0.8 min)

### Three small repairs

**ADA:** Let me introduce a motor. It's invented, but you've probably met one like it.

In four years, it was repaired three times. First in pump house A, for four hundred pounds. Then in the boiler room, for six hundred and fifty. Then in pump house C, for nine hundred.

Each site manager saw one normal repair. Nobody was careless. And nobody added it up. One thousand, nine hundred and fifty pounds. A new motor costs two thousand three hundred.

So the team spent eighty-five per cent of a new motor, one reasonable decision at a time.

Maximo can show you that number. But only if the motor is a rotating asset, and somebody records every move.

## Part 3 (230 words, about 1.5 min)

### The type, the unit, the place

**ADA:** Three words to keep apart.

The item is the type. It answers: how many of these do we have?

The asset is one real unit, with a serial number. It answers: what happened to this one?

The location is the place where it works. It answers: what keeps going wrong here?

A rotating item joins the first two. IBM describes it as serialised units that share one item number. The stock balance counts them, and each unit also has its own asset record. Using it doesn't consume it. A filter gets used up. A motor just goes out to work, and comes home again.

Don't forget the place, though. If three different motors fail in pump house C, stop blaming the motors. It's probably the pump house.

### What should rotate?

**CHALLENGER:** So why not make everything a rotating item, and have the history of everything?

**ADA:** Because each unit needs a label, a record and a scan at every move. Somebody has to do that, on a wet Friday, with gloves on.

Do it for things you repair and use again, that move around, and where the serial number matters. Motors, pumps, valves, meters. Filters, seals and small relays can stay normal items.

And one limit from IBM's page. An item can't be a spare part and a rotating item at the same time. So check your spare parts lists before you change that flag.

## Part 4 (190 words, about 1.3 min)

### One swap, five steps

**ADA:** Now follow one swap.

Issue the good motor from the store, by its asset number. Record it at the pump house. Move the old motor to the repair location. Repair it on its own work order. Then move it back to a bin in the store.

Three details decide whether the history survives.

First, name the unit. "One motor" isn't enough. Maximo needs the item number, and the asset number.

Second, the repair gets its own work order, on the motor. If you book it on the pump house, the cost stays with the building when the motor leaves.

Third, choose the right action at the end. IBM Support explains the difference. Return is for a unit that was issued, and never used. Move is for a unit that worked, and comes back.

One more thing to check. A move planned on a work order may wait. For older mobile products, IBM notes that it takes effect when the work order closes, or at once, with a command called Execute Now. See how your version behaves, before you go looking for a motor that's standing right in front of you.

## Part 5 (299 words, about 2.0 min)

### The missing digit

**ADA:** Back to that defect. It's the most urgent point in this video.

It happens when you use the action Move Modify Asset, to bring a rotating asset from an operating location into a storeroom bin. Maximo reports success, and writes the transaction. But the bin balance doesn't go up. And if the bin had no balance record, none is created.

It came in with an earlier correction. Software has a sense of humour.

IBM updated its page on the fourteenth of December, twenty twenty-six, and the page now names a fix. The September twenty twenty-six patches are the first place to look. Read the version table on that page, compare it with your own patch level, and test one move after the update. The defect number and the link are in the article.

If you're on Maximo seven point six point one, there's a similar report. Without an IBM login, that page shows no fix.

**CHALLENGER:** One missing digit in a storeroom. Is that really urgent?

**ADA:** Here's an invented store. Five motors stand on the shelf. The screen says four. The reorder point is five. So Maximo does its job, and orders a motor that nobody needs. Two thousand three hundred pounds. That's an expensive digit.

### Find it, but don't fix it by hand

**ADA:** The article has a query that finds this. It only reads data. For each storeroom, it compares the balance of each rotating item with the assets recorded there, and shows you where they differ. It's written for D B two, Oracle and sequel server. Test it on a copy, and check the column names first.

But please don't correct a balance with S Q L. Balances belong to transactions, and to accounts. Go and count the shelf. Then use the functions in Maximo, on the advice of IBM Support, and test on a copy.

## Part 6 (131 words, about 0.9 min)

### Why the average moves

**ADA:** Now a surprise that isn't a defect at all. When a repaired motor returns to the store, the average cost of the item changes. IBM Support says this always happens, whatever your settings.

Invented numbers again. Three motors in the store, at an average of twelve hundred pounds. That's three thousand six hundred in total. A used motor comes back, with an inventory cost of four hundred. Now there are four motors, worth four thousand. The average is one thousand.

So if the store uses average cost, the next job that takes a motor may be charged a thousand pounds, and not twelve hundred. Even if it takes one of the good ones.

Nobody did anything wrong. But tell finance before they ask. It's a much nicer conversation that way round.

## Part 7 (199 words, about 1.3 min)

### The motor with a clean record

**ADA:** Last trap. You open the motor, look for its history, and the list is empty.

The work orders are probably still there. The screen is asking a narrow question. In a discussion among Maximo users, they explain that the standard view filters by asset number and site. When a motor moves to another site, it can get a new number. The old work orders stay with the old one.

They also say that one field doesn't change. It's called asset I D, written as one word. A query on that field can bring the story together again. That comes from users, not from an IBM manual. So test it, with one motor that has really changed site.

Why does it matter? Think of a planner. A fourth repair is waiting for approval, and the motor looks as if it has never been ill. One search on that field, and there it is: one thousand nine hundred and fifty pounds, next to two thousand three hundred for a new one.

That gives us a simple rule. Above half the price of a new unit, look at the whole history first. The half is only an example. Agree your own figure.

## Part 8 (180 words, about 1.2 min)

### Tomorrow morning

**ADA:** Tomorrow morning, two checks. Run the balance query on every storeroom. And compare your patch level with IBM's page on the defect.

Then choose one type of equipment that you repair and use again. Just one. Label each unit with its asset number, and teach the store the difference between move and return. Ten minutes, with a real motor on the table.

And repeat the balance check every month. IBM's page on reconciling says that rotating items aren't part of the normal reconcile step. So don't assume that something else is quietly doing this for you.

**CHALLENGER:** Doesn't our cycle count catch it anyway?

**ADA:** Keep your cycle counts. This check doesn't replace them. It completes them.

### Close

**ADA:** One motor, three places, one history. That's the promise. Your part is to record every move, and to look at the shelf now and then.

The queries are free, with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The motor and its costs were invented, and the sources were checked in December 2026. Confirm the defect, the fix and your patch level with IBM.
