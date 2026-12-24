# From Purchase Request to Invoice in Maximo: Three-Way Matching and Where It Stops: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1396. Estimated runtime at 150 wpm: 9:18 plus a 20 s end card.

## Part 1 (89 words, about 0.6 min)

### Hook

**NARRATION:** Somewhere in your Maximo system, there may be a box that somebody left empty. It's easy to read it as zero. No extra goods accepted.

It means the opposite. It means no limit at all.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

Today we follow one order, from the request to the invoice. You'll see how Maximo compares the papers, three gaps that let a wrong bill through, and how to find those bills in your own data.

## Part 2 (164 words, about 1.1 min)

### One bill, two mistakes

**MEI:** Here's our example, and it's invented. A team orders a hundred filters, at twelve pounds each. The storeroom receives ninety. Then the invoice arrives. A hundred filters, at twelve pounds sixty. One thousand, two hundred and sixty pounds, please.

What should they pay for now?

Take the price from the order, and the quantity from the receipt. Ninety times twelve is one thousand and eighty pounds. So the bill is a hundred and eighty too high.

Now split that figure, because it has two causes. Sixty pence too much on ninety filters makes fifty-four pounds. Ten filters that never came, at the invoiced price, make a hundred and twenty-six.

Two causes, two people. The buyer calls the supplier about the price. The storeroom finds out if ten filters are late, or lost.

That's three-way matching. Order, receipt, invoice. A two-way match compares only the price with the order. It would catch the sixty pence, and happily pay for ten filters that nobody has seen.

## Part 3 (232 words, about 1.5 min)

### Follow the path

**MEI:** In Maximo, the path has five steps. A requisition says what somebody needs. The purchase order fixes the price and the supplier. Receiving records what arrived. The invoice is compared with both. And payment often happens in the finance system.

The step to watch is the third one, receiving. If the receipt is there on time, the match is quick. If it isn't, the invoice waits. Or somebody guesses.

IBM's documentation says that when you enter a quantity on a material line, Maximo looks for receipts with that quantity.

But look at the order line first. It has a setting that says whether a receipt is required. If that's off, there may be nothing to compare, and your three-way match has quietly lost a leg. We couldn't confirm the exact behaviour of version nine. So test one line with the setting on, and one with it off.

### The helpful error

**MEI:** Then there's the price. A study guide for version seven point one describes the check: the price must stay within an allowed distance of the order. Later versions build on this, so test it in yours.

If the price is too far away, you get an error. And this is where good people do a bad thing. They raise the tolerance, and the message goes away.

An error here is good news. The control did its work. First find out why the price is different.

## Part 4 (212 words, about 1.4 min)

### Gap one: the empty box

**MEI:** A tolerance is the difference you accept without asking a question. On a purchase order line, there are three such fields for receipts: a percentage, a quantity and an amount.

And here's our empty box. IBM Support states that when those fields are empty, there's no limit on receiving too much. After that, any quantity can be invoiced, within the limits of the user's security group.

**CHALLENGER:** We've had this system for years. Surely somebody filled those in?

**MEI:** Perhaps. But look at an IBM presentation from twenty twelve. The upgrade to version seven point five set these fields to empty, to keep the behaviour that people knew. If nobody has filled them in since, they're still empty.

There are two more limits, and people mix them up. The invoice tolerance belongs to a security group, and controls the price difference a user may approve. There, zero really does mean no increase over the order. The approval limit sets the largest amount a user may approve.

Test all of them. IBM lists a problem report for Maximo seven point six point one, where a user could approve an order above the purchase limit. The details need an IBM login. So after every upgrade, try one order above each limit, and see who stops you.

## Part 5 (124 words, about 0.8 min)

### Gap two: work you can't count

**MEI:** Now, services. Nobody can count a repair at the door. The price is often an estimate until the work is finished, and IBM's page accepts that a service may go above the order when the invoice is approved.

So the control has to move forward, to the receipt. The person who saw the work confirms it, with the work order number and the hours. The person who approves the invoice shouldn't be the only witness.

### Gap three: a bill with no order

**MEI:** The third gap is simpler. Maximo can hold an invoice with no purchase order behind it. That's useful for a fee, or a utility bill. It also means that nothing is compared with anything. Keep a list of the cases you allow, and report all the others every month.

## Part 6 (273 words, about 1.8 min)

### Agree the tolerance first

**CHALLENGER:** So what's the right tolerance? Just give me a number.

**MEI:** I'd love to. There isn't a universal one. Set it from what a check costs you, and what a mistake costs you.

Here's an invented policy, to show the shape. A price above the order is accepted up to two per cent, and never above twenty-five pounds a line. Extra quantity: nothing. It goes back, or the order is revised. And a service may go five per cent above the estimate. After that, the work owner approves it in writing.

Try it on our filters. Two per cent of twelve pounds is twenty-four pence. The supplier added sixty. So the line stops, which is exactly what we want.

Why the maximum in pounds? Because on a line of a hundred thousand pounds, two per cent is two thousand. A small percentage can hide a big cheque. Let finance and your auditors agree the policy with you.

### Why bills stop

**MEI:** Next, count why invoices stop. In an invented month, four hundred arrive, and sixty-eight of them stop. Twenty-eight have a different price. Twenty-four have no receipt. Ten confuse boxes with pieces. Six are something else.

Price is the biggest group. But the twenty-four missing receipts aren't the supplier's fault. They're yours, and you can start on them this week. Record the goods at the door, on a mobile device, on the same day. Without those twenty-four, invoices that match first time go from eighty-three per cent to eighty-nine.

And the boxes and pieces? The order says ten boxes, the invoice says a hundred pieces. One correct conversion on the item, and that argument is over for good.

## Part 7 (176 words, about 1.2 min)

### Two questions for your database

**MEI:** The article has two queries. They only read data, and they run on D B two, Oracle and sequel server. Test them on a copy, and check the column names first.

The first finds a supplier invoice number that was entered more than once. The second finds order lines that were billed for more than was received.

Treat every row as a question, not as proof. A credit note can repeat a number for a good reason. A service may have a cost, but no quantity. And if the order counts boxes and the invoice counts pieces, the query will compare them with a perfectly straight face.

**CHALLENGER:** And if we find one that's already approved? Can't we just correct it in the database?

**MEI:** No. Please don't. Since version seven point five, Maximo can reverse an approved or paid invoice, and the original gets the status Reversed. There's a way to void a receipt too. Test both on a copy. And agree with finance how a reversal reaches the ledger, especially if they're the ones who pay.

## Part 8 (126 words, about 0.8 min)

### Tomorrow morning

**MEI:** So, tomorrow morning. Run the two queries, and look at ten rows together with somebody from finance. Then list the order lines where the receipt tolerance is empty. That may be a longer list than you'd like.

Later this month, write your tolerance policy on one page. And check that ordering, receiving and approving aren't all done by the same person.

### Close

**MEI:** The order knows the price. The receipt knows the quantity. The invoice is only a claim. Let the first two answer it, before anybody pays.

The queries and the links are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The figures were invented, and the sources were checked in December 2026. Test every setting on your own release before you rely on it.
