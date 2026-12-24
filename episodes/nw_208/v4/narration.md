# Maximo Stores: Reorder Points, ABC Classes and Cycle Counts Without Guesswork: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"); SQL = "sequel"; PM = "P M"; IBM = "I B M"; ABC = "A B C". Read at about 150 words a minute.

Spoken words: 1406. Estimated runtime at 150 wpm: 9:22 plus a 20 s end card.

## Part 1 (88 words, about 0.6 min)

### Hook

**NARRATION:** The screen says seventy-two filters. The shelf holds fifty-six. Sixteen are missing, and they're the cheapest part of the problem.

Because Maximo looks at seventy-two, decides that all is well, and orders nothing.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll follow that one filter from the shelf to the purchase order. You'll see how the reorder calculation works, why it sometimes stays silent, and how sixteen small counts a day can keep a whole storeroom honest.

## Part 2 (140 words, about 0.9 min)

### Where fifty-two comes from

**MARK:** The filter is invented, and so are all its figures.

Let's start with the reorder point, the level at which Maximo should buy more. A simple way to set it needs three numbers.

Daily use: four filters. Lead time, the days the supplier needs: ten. Safety stock, for bad days: twelve.

Four times ten is forty. Plus twelve is fifty-two. That's the reorder point.

Now, where did you get the ten? If it came from the catalogue, be careful. The lead time is what the supplier really needs, not what the catalogue promises. Compare order dates with receipt dates for the last year.

If the real figure is fifteen days, the same formula gives seventy-two. That's twenty filters of optimism.

One more number. The economic order quantity is the amount you prefer to buy each time. For our filter, forty.

## Part 3 (336 words, about 2.2 min)

### What Maximo really compares

**MARK:** Here's the part that matters. Maximo doesn't compare the shelf with the reorder point. It calculates an available balance first.

An IBM Support page explains it for Maximo Application Suite, versions eight point zero to nine point three.

Start with the current balance. Add what's already on requisitions and orders. Then take away what's reserved, what has expired, and what has shipped.

By default, only hard reservations count. A hard reservation is a firm claim on the stock. A soft one isn't firm yet.

If the result is below the reorder point, Maximo calculates a quantity.

So let's do it twice. To keep it simple, nothing is on order, and nothing has expired.

First, with the number on the screen. Seventy-two, minus eighteen reserved. Fifty-four available. That's above fifty-two. Maximo orders nothing, and goes back to sleep.

Now with the truth. Fifty-six, minus the same eighteen. Thirty-eight. That's below fifty-two, so it's time to buy.

How many? By default, Maximo aims one above the reorder point. Fifty-three, minus thirty-eight, is fifteen. Then it rounds up to whole multiples of the economic order quantity. So it orders forty.

Now look at the clock. Thirty-eight filters, at four a day, last nine and a half days. The supplier needs ten.

The order should leave today. And with the wrong balance, nobody even knows.

Nothing broke. The system did perfect arithmetic, on a false number.

### Settings that change the answer

**MARK:** A few settings can change that result. One property removes the extra one. One parameter counts soft reservations as demand. Another ignores the reorder point, and orders one economic quantity for each item, whatever the balance. Imagine finding that one by accident.

The names and the defaults are in the article, and older versions can differ. So preview before you run. A reorder can create real requisitions or orders. Test on a copy, use the preview for one storeroom, and agree who approves the result.

And include one item whose available balance is exactly at the reorder point, to see what your version does.

## Part 4 (131 words, about 0.9 min)

### When it stays silent

**CHALLENGER:** Our balance is right, and it still orders nothing. Is that a bug?

**MARK:** Look at the data first. IBM's older notes on the formula point to missing data, mainly units.

Is the reorder point filled in? Is the order unit filled in? If you buy boxes and issue pieces, is there a conversion between them?

Is there already an open order that covers the need? Is the storeroom listed in the scheduled task? And is there a vendor, with a contract that hasn't expired?

The article has a read-only query for the first three, and for items without an economic order quantity. Test it on a copy, and check the column names. It's a dull list of empty fields, and it may be the most useful page you print this year.

## Part 5 (287 words, about 1.9 min)

### Sixteen counts a day

**MARK:** So the balance has to be true. How do you keep it true, with two thousand items?

You can't count everything every week. So you sort. ABC analysis puts the items in order of the money that moves through them in a year.

Take an invented storeroom. Two thousand items, and one million pounds a year going out.

Class A is three hundred items, and they carry eight hundred thousand pounds. Fifteen per cent of the items, eighty per cent of the money.

Class B is five hundred items, and a hundred and fifty thousand pounds. Class C is twelve hundred items, and together they move only fifty thousand.

So give each class its own rhythm. Count class A six times a year, class B twice, and class C once.

Eighteen hundred counts, plus one thousand, plus twelve hundred. Four thousand counts a year. Over two hundred and fifty working days, that's sixteen a day.

At five minutes each, about eighty minutes. Count every item six times instead, and you'd need twelve thousand counts.

In Maximo, the class limits are in the inventory options of the Organizations application, and the standard ABC report can write the class back to the items. A public blog shows the steps for version seven point six. For Manage nine, confirm in your release.

**CHALLENGER:** So a seal that costs twenty pounds gets one count a year?

**MARK:** By the money, yes. And that's the trap. ABC measures money, not danger.

If that seal is used once in five years, it lands in class C. If a missing seal stops your only cooling plant, count it like a class A item. Keep a short list of critical spares, and let the engineers own it.

## Part 6 (268 words, about 1.8 min)

### Count, reconcile, ask why

**MARK:** In Maximo, counting and correcting are two steps. A physical count records what somebody saw. Reconciliation changes the balance.

Do it like this. Count without showing the expected balance. If the screen says seventy-two, people have a wonderful talent for finding seventy-two.

If the gap is large, count again. Then reconcile the same day.

Why the same day? Because the store doesn't stop. At eight in the morning, somebody counts our filter. Fifty-six. At half past nine, a technician takes five.

The new balance is fifty-one, not fifty-six. IBM's page for seven point six point one point two says reconciling takes those movements into account. A short gap keeps the sum easy to check.

Two limits from that page. An item needs the control and shrinkage accounts of the storeroom, or it isn't updated. And staged, obsolete and rotating items are not included.

If you use Count Books on mobile devices, test what happens when a part moves while its count is open. Users have reported questions about exactly that.

### The number to report

**MARK:** Then report one number. How many counts were right?

In an invented week, the team counts eighty items, and seventy-four are within the agreed limit. Ninety-two point five per cent.

Now the part that's often skipped. Ask why the other six were wrong. Not recorded? Wrong bin? Wrong unit?

If you only correct the balance, you'll correct it again next month. A better list of reasons is worth more than a faster count.

Remember our sixteen filters. Somebody took them in a hurry. That isn't a counting problem. Perhaps it's a scanner that's too far from the door.

## Part 7 (156 words, about 1.0 min)

### Tomorrow morning

**MARK:** Tomorrow morning, walk to the store before you open the screen. Choose five items that matter, and count them. Then compare.

After that, run the query, and fix the empty reorder data.

Compare the real lead times with the ones in Maximo.

Agree the limits for the three classes, and write the short list of critical spares.

Then start counting. Sixteen a day, or your own number. Reconcile the same day, note the reason, and report the share of counts that were right.

### Close

**MARK:** If you keep one thing, keep this. Reorder is only arithmetic, and arithmetic believes whatever you tell it. So tell it the truth, a few shelves at a time.

The article on the SCAITECHS website has the query, the settings, and a free calculator where you can change the balance and watch the order change with it.

**NARRATION:** Thanks for watching. The storeroom was invented. Preview every reorder, and test on a copy first.
