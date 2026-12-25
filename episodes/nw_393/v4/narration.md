# Check Every Contractor Invoice Line Against the Agreed Rate: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CAFM = "CAF M"; PDF = "P D F"; SQL = "sequel". Read at about 150 words a minute.

Spoken words: 1464. Estimated runtime at 150 wpm: 9:46 plus a 20 s end card.

## Part 1 (94 words, about 0.6 min)

### Hook

**NARRATION:** The rates took weeks to negotiate. Now they live in a PDF, attached to a contract, in a folder. The invoices arrive every month. And a busy person compares a few lines from memory.

That's how a small error can live for years. Nobody notices, because no single line looks strange.

**MEI:** I'm Mei, an AI-generated presenter.

In this film, one invented invoice goes through one check. You'll learn how to keep your rates as dated data, how to sort the lines into piles, and how to settle a disagreement without holding up everything else.

## Part 2 (292 words, about 1.9 min)

### Prices with dates

**MEI:** Many of these errors are honest mistakes. A contractor's office uses last year's price list. Or two people enter the same visit. So the aim isn't to catch anybody. It's to let a computer read every line, so that people read only the lines that need a person.

First, turn the rate sheet into rows. Each row has the contractor, the code, the unit, the rate without tax, and the minimum quantity. The unit matters, because it prevents a price for a day being used for an hour. And each row has two dates: the first day of the price, and the first day when it no longer applies.

When a price changes, never overwrite the old row. Close it, and add a new one. A visit from March can be invoiced in May, and it still needs the March price.

If the old row ends on the first of April, and the new row starts on the first of April, there's no gap. And there's no day with two prices.

### Four small rules

**MEI:** Many arguments about pennies are really about a missing rule. So agree four things with the contractor first, in writing.

Which date decides the rate? Normally, it's the day of the work. How is time counted, and how is it rounded? What does the minimum cover? And do we round each line, or only the total? It sounds like a detail, until two offices do it in two ways.

The minimum causes the most trouble. Say it's two hours, and there are two short visits on one day. If the minimum is for each visit, you pay four hours. If it's for each day, you pay two. Both readings are reasonable. Only one is in your agreement, so look it up.

## Part 3 (284 words, about 1.9 min)

### One invoice, four piles

**MEI:** Now the check. For each line, the query finds the job, and the rate that was valid on the day of the work. It applies the minimum, calculates the price, and compares.

Our invented invoice has thirteen lines, and a total of one thousand four hundred pounds and three pence.

Six lines pass. That's six hundred and thirty-eight pounds and three pence, and those lines passed all the rules in the query.

Five lines have a question. Together, they're five hundred and one pounds. One line has a different price, for a hundred and seventy-four pounds. And one line has to wait, because nobody has accepted the job yet. That's eighty-seven pounds.

So seven lines need a person first, and six don't.

**CHALLENGER:** Then we send back the seven, and the contractor has a problem?

**MEI:** Slowly. A pile isn't a verdict. Look at what's behind the lines.

The different price is a visit in March, for four hours, charged at the April rate. It should be a hundred and sixty-eight pounds, not a hundred and seventy-four. So the real difference is six pounds.

The same line appears twice. That may be an error. It may also be two engineers, who worked two hours each. Ask before you accuse.

And one line has no agreed rate. It was a skip, for two hundred and forty pounds. The work may be fair, and needed. What's missing is an agreement on the price.

And here's one that passed, and may surprise you. An evening call took one hour, and was charged as two. That's correct, because the minimum for that code is two hours. Without the minimum in the table, you'd have started an argument, and lost it.

## Part 4 (245 words, about 1.6 min)

### What this check can't see

**MEI:** Now be careful with the word "Pay". The query has limits, and you should know them before you trust it.

It doesn't compare the hours with the visit times on the job. So a line with too many hours can still pass. Compare those separately, or read a sample.

It doesn't compare the unit, because these invoice lines don't have one. And it finds a repeated line from an older invoice only if you load the older invoices too.

In our example, the minimum applies to each line. If yours is for each visit, or each day, add up the quantity first. And this simple version doesn't handle credit lines.

We tested it in one small database, on those thirteen lines. We didn't run it on any CAFM product.

### Check the checker

**MEI:** The query also trusts your rate table completely. If two prices are valid on the same day, the invoice line comes back twice. In our test, one overlapping row turned thirteen lines into twenty.

So check the table first, every time. The article has a second query for overlapping dates, and it must return nothing. It doesn't see two rows with the same start date, so add a unique rule for that. Then count. The lines in the result must equal the lines on the invoice.

And give the table one owner. Let a second person read each new price against the signed document. One wrong rate there makes every later check wrong, with great confidence.

## Part 5 (252 words, about 1.7 min)

### Give a dispute an end date

**MEI:** Disputes become bitter when they live in email. Two people remember two different agreements, and the invoice stays open for months.

So make a short record for each one. Name the reason, from a short list. Attach the facts: the job, the visit times, the rate row and the photos. Name the person who must answer, and the date. When it's settled, write the decision and the reason on the same record. Then fix the cause, so that the same line doesn't return next month. That last step is the one that saves money.

And write down the difference, not the whole line. For our March visit, the record says six pounds. Nobody is arguing about the other hundred and sixty-eight.

**CHALLENGER:** Good. So we pay the rest, and keep the six pounds until they agree?

**MEI:** Ask before you hold any money. Your contract, and sometimes the law of your country, may say how you must tell a contractor that you'll pay less, and by when. The person who manages the contract decides that. The query doesn't.

If the facts don't settle it, talk. A dispute over hours can end in ten minutes, when both sides look at the same arrival time, the same photo and the same job note. Record the result, even when you were wrong.

### Say what passed

**MEI:** And there's a small habit that helps. Tell the contractor which lines passed. "Six lines are fine, seven have a question, and here's the list." That gets a faster answer than "Your invoice is wrong."

## Part 6 (137 words, about 0.9 min)

### The longest bar is yours

**MEI:** One disputed line is a small problem. The list of reasons is worth much more.

In an invented quarter, there were forty-six disputes. Seventeen had no agreed rate. Twelve had an old or wrong rate. Nine had hours or dates that didn't match. Five were the same line twice. And three had a wrong job number.

So the biggest group is your work, not the contractor's. Nobody had agreed prices for things that happen often. Add rates for the three most common extras, and that number goes down.

For the second group, send the contractor a fresh copy of the rate table, before each new price starts.

And look in the other direction as well. Search for lines that were charged below the agreed rate, and tell the contractor. Fairness that works only one way is noticed.

## Part 7 (160 words, about 1.1 min)

### Twenty codes

**MEI:** Tomorrow, find that PDF. Type in the twenty rate codes that you use most, with their dates. That may be the most useful typing you do this month.

Then export one month of jobs and invoice lines, and try the check with one friendly contractor. Run the overlap check first, then the line check. Read every line that didn't pass, with the job open beside it. And look for errors in your own data before you look for theirs. If the finish date on your job is wrong, you'll get a false question every time.

### Close

**MEI:** Both queries, the four rules and the dispute record are in the article on the SCAITECHS website.

The rates took weeks to agree. It would be a shame if nobody read them.

**NARRATION:** Thanks for watching. The contractor, the invoice and the figures were invented. Test the queries on your own data, and ask the person who manages your contract before you hold back a payment.
