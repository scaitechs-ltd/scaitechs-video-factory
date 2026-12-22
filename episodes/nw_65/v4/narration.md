# The Honest Empty Field: Purchasing in MRI Evolution Without Payment Details: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL SERVER read as words ("sequel server"); MRI = "M R I"; FSI = "F S I"; ICO = "I C O"; CSV = "C S V"; VAT = "V A T"; HR = "H R"; NHS = "N H S". Read at about 150 words a minute.

Spoken words: 1485. Estimated runtime at 150 wpm: 9:54 plus a 20 s end card.

## Part 1 (83 words, about 0.6 min)

### Hook

**NARRATION:** The most dangerous value in a purchase order migration may be a perfectly sensible one. Thirty days, for everybody.

It fills the empty box. The template accepts it. And nobody ever agreed it with a single supplier.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll see which payment facts to move, which to leave with finance, and how to carry open orders across without ordering or paying for the same job twice.

## Part 2 (308 words, about 2.1 min)

### Who knows what

**ADA:** Picture the scene. A team is moving its open purchase orders into MRI Evolution, a facilities management system. The template asks for payment terms. The old maintenance system has none.

It looks like a gap. Often, it's just a border.

In many organisations, the maintenance system raises the order and records what arrived. The finance system holds the supplier's account, matches the invoice, and pays.

The old system isn't hiding the payment terms. Nobody ever told it.

So don't start with, how do we fill this field? Start with, which system will pay suppliers after go-live?

If the answer is finance, a missing payment detail stops being a migration problem. It becomes a decision about an interface, or a report.

### Four facts, four answers

**ADA:** Now sort the missing facts.

The first is the finance supplier ID, the number that finance uses for each supplier. Bring it. It's the most valuable of all, because it joins the two systems.

Without it, people match by name. And a computer sees no family resemblance between Example Lifts Limited, written in full, and the same name with just L, T, D at the end.

The second is payment terms. Bring them only if somebody will use them in the new system. A copy that nobody maintains will one day disagree with finance.

The third is bank details. Leave those where they are.

The fourth is whether something is paid. That changes all the time, so a single load is out of date almost at once. Show it with an interface or a report.

**CHALLENGER:** What about tax codes? We don't have those either.

**ADA:** You may not need a source. For orders made from tasks, the user guide says that the tax rate comes from the contract, and the system looks for a matching VAT code. Test it with one contract. If nothing matches, the field stays empty.

## Part 3 (206 words, about 1.4 min)

### Why bank details stay put

**ADA:** Let me stay with bank details for a moment, because a spreadsheet is a poor place to keep them.

A request to change them is a known fraud route. The NHS Counter Fraud Authority in England publishes a guide to payment diversion fraud. Version three is dated July 2026.

Its advice is to check each change using contact details that you already hold. Not the ones in the request. The fraudster will be delighted to confirm their own phone number.

There's a privacy side as well. A sole trader's bank details can be personal data. The UK guidance, still on the website of the ICO in December 2026, explains a principle called data minimisation: hold what's adequate, relevant and limited to what's necessary.

If a migration does need bank details, let finance own that part, with its own checks.

### Look before you say it's missing

**ADA:** Then check that the fact is really missing. Sometimes the field exists, and nobody uses it.

If you come from Maximo seven point six, the article has a read-only query that lists the payment fields on companies and orders. Count how many are filled, and when they last changed.

Suppose a field is filled for six suppliers in a hundred. That's not a source. That's a leftover.

## Part 4 (354 words, about 2.4 min)

### Six orders, worked through

**ADA:** Now the orders themselves. You don't move the whole story. You move what's still open.

Three sums do the job. Ordered less received is what's still to come. Received less invoiced is what you have, but nobody has billed. Add those two, and you get the open commitment: ordered less invoiced.

Here's an example, with invented orders and invented figures, without VAT.

Six orders are worth two hundred and forty thousand pounds. Goods worth one hundred and fifty thousand have arrived. Finance holds invoices for one hundred and ten thousand.

So ninety thousand is still to receive. Forty thousand has arrived and hasn't been invoiced. Together, the open commitment is one hundred and thirty thousand.

One order is finished: received, invoiced, nothing open. It goes to the archive.

Three orders can move now. Their open commitment is seventy thousand.

The last two must wait. Their open commitment is sixty thousand. One supplier has no finance ID. The other is on hold in finance.

Seventy plus sixty is one hundred and thirty. The picture closes.

Notice those last two. The migration team can't correct either of them, however late it stays. Each needs an owner outside the team, and a decision.

**CHALLENGER:** And the invoices that finance hasn't paid yet? Don't we move those?

**ADA:** No. In this example, finance has paid ninety-five thousand of the one hundred and ten. The other fifteen thousand is a debt that finance already holds, and finance will pay it. Move it, and you risk paying it twice.

### How to load what's left

**ADA:** You have two ways to load an open order.

You can load only the open balance, as a new order, with the old number as a reference. It's simple, and it needs no invented receipts. The total won't match the original order, so write that down.

Or you can load the full order plus its receipts so far. The totals match. But the receipts can create stock, or cost, a second time.

Whichever you choose, watch the goods that arrived without an invoice. They have nothing left to receive, so a list of open receipts won't show them. The invoice will still arrive.

## Part 5 (254 words, about 1.7 min)

### The order that made itself

**ADA:** Here's the part that surprises people. The new system may create orders by itself, if it's set up that way.

MRI's user guide describes a preference that creates a purchase order when a task changes status. For example, when it's assigned, or completed. It exists from release six point two, and it can be set for all contracts or for each one.

That's a helpful function on a normal day. Migration weekend isn't a normal day.

You load the open order. You load the open task for the same job. Then somebody changes the status of the tasks in bulk. The rule looks at the task, finds no order, and kindly makes one.

Now one job has two orders.

There's one protection in the guide. No automatic order is created if the task already has a purchase order. So the link between the task and the order isn't decoration. It's the lock on the door.

A second preference, from release six point one, marks the order lines of a task as received when the task is completed. Useful, unless the goods never came.

**CHALLENGER:** Can't we just switch both rules off for the weekend?

**ADA:** You can plan for that. Write down each setting before you change it, and put it back afterwards. But keep the link as well, because the rules will come back on.

And test it first, with one invented order and one invented task. Check that no email leaves for a real supplier. Suppliers read their email, and some are wonderfully quick.

## Part 6 (109 words, about 0.7 min)

### Label the gap

**ADA:** Which brings us back to thirty days.

An invented story, but an easy one to believe. Nine hundred suppliers arrive in the new system with thirty-day terms. The template wanted a value, so somebody typed one. No document says that it was only a filler.

Buyers read the screen. They promise those terms to suppliers who had agreed something else.

An empty field makes people ask. A plausible default makes them stop asking.

So if a field is mandatory and you have no source, use a value that nobody can mistake for a fact. For example, held by finance. First confirm that no process calculates a date from it.

## Part 7 (171 words, about 1.1 min)

### Tomorrow morning

**ADA:** Tomorrow morning, ask finance one question. After go-live, which system pays our suppliers? Get the answer in writing.

Then take your list of suppliers with open orders. Mark every one that has no finance ID. Each of those needs an owner, and that takes longer than any load.

Next, take a handful of open orders and do the three sums. The article has a workbook with the six orders and the formulas, ready for your own figures.

And ask MRI which payment fields are mandatory in your template and your release. The public pages we checked in December 2026 don't mention payment terms or bank details, and they aren't a full list of fields.

### Close

**ADA:** If you remember one thing, let it be this. A gap you can see is safe. A default that looks real isn't.

The article on the SCAITECHS website has the queries, the workbook and the checklist.

**NARRATION:** Thanks for watching. Confirm the settings with MRI for your own release, and the payment rules with your own finance team.
