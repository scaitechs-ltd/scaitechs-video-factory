# When the Maker Stops the Part: Last Orders and Dead Stock: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel". Read at about 150 words a minute.

Spoken words: 1456. Estimated runtime at 150 wpm: 9:42 plus a 20 s end card.

## Part 1 (106 words, about 0.7 min)
### Hook

**NARRATION:** A letter arrives from a maker. After March, they won't sell your control board any more. You have forty machines that use it.

In the same store, sixty lamps are waiting for light fittings that somebody removed three years ago. They're very patient lamps.

**MARK:** I'm Mark, an AI-generated presenter.

Too few of one part, too many of another. It looks like two problems, but it's one. Nobody connected the life of the part with the life of the machine.

You'll learn how to calculate a sensible last order, and how to clear dead stock without throwing away something you need. The machines and figures are invented.

## Part 2 (252 words, about 1.7 min)
### Before the letter

**MARK:** The letter is often the last sign, not the first. There are earlier ones.

Delivery takes longer, perhaps because the maker now builds in small batches. The price jumps, perhaps because few buyers are left. A new model of the machine appears. Or the software stops getting updates, and repair may stop too.

So once a year, for your most important parts, ask the supplier a direct question. Is it still made, until when, and what replaces it? Put the answer, and its date, on the part record.

### Five answers, not one

**MARK:** When a part does end, the first idea is usually, "Buy a lot of them, quickly." It's the fastest answer, and often the most expensive. Compare it with the others first.

You could use a replacement part that does the same job. You could have failed units repaired, so keep every failed one. You could reuse tested parts from machines that you remove. Or you could bring forward the date of the new machine, if several parts are ending together.

The last order is number five. In practice, people mix them. A smaller last order, plus repair.

One warning here, and please don't skip it. "It fits" is not enough. A replacement can have the same size, and a different rating, material or approval.

For electrical, gas, pressure, lift and fire equipment, a competent person approves the part in writing before anyone fits it. That's true for a new part. It's just as true for a repaired one, or one from a removed machine.

## Part 3 (256 words, about 1.7 min)
### How many is the last order?

**MARK:** Now the sum. A last order must cover the time until the last machine leaves. You need three facts. How many machines are in use each year, how often the part fails, and how many good ones are already on the shelf.

Our board is used in forty machines. The plan removes eight a year, from the third year. So it's forty, forty, thirty-two, twenty-four, sixteen, and eight.

Add those together, and you get a hundred and sixty machine-years.

About one board in ten fails each year. So expect sixteen failed boards.

**CHALLENGER:** So we order sixteen, and we're finished?

**MARK:** Many teams do exactly that. But sixteen is the average, so the real number will often be higher. With sixteen boards, the chance of having enough is only about fifty-seven per cent. That's a little better than tossing a coin.

If you want a ninety-five per cent chance, you need twenty-three. You have three on the shelf, so you order twenty.

The article has a short Python script for this. It uses the Poisson distribution, like many calculations for rare failures.

### The number that matters most

**MARK:** Now change one guess. If five per cent of the machines fail each year, instead of ten, the last order is ten. If it's fifteen per cent, the order is twenty-nine.

Ten boards, or twenty-nine. So before you argue about ninety or ninety-five per cent, look in your job history, and find the real failure rate. And remember that old machines may fail more often. If yours do, use a higher rate for the later years.

## Part 4 (218 words, about 1.5 min)
### Is the plan real?

**MARK:** The sum trusts the replacement plan. If the plan slips by two years, the shelf runs empty while machines still need the board.

So ask three questions before you sign.

Is the plan funded? An approved budget is a plan. A line in a presentation is a wish.

Will the part survive the wait? Rubber ages, and drives can need special care after long storage. Ask the maker for the storage life and conditions, in writing.

And what happens to the parts left at the end? With a target of ninety-five per cent, you'll usually have some left. In our example, that's seven boards more than the average. At three hundred pounds each, they cost two thousand one hundred.

That isn't waste. It's the price of the insurance, and it's honest to show it to the person who pays.

If the machine plan changes later, do the sum again. And look at the remaining stock every year.

### Now the lamps

**MARK:** So much for too few. Now, too many.

The usual filter is "no movement for two years". It's a good first filter, and a dangerous last one. It puts a valuable critical spare in the same pile as the lamps.

Two facts separate them. Is a machine that uses this part still in service? And is the part marked as critical?

## Part 5 (337 words, about 2.2 min)
### Five parts, five answers

**MARK:** The article has a query that asks exactly that. We gave it five invented parts, and got five different answers.

The first is a different board, worth two thousand five hundred pounds. It has never been issued. An ordinary report might sell it. But it's critical, and its chiller is still running. Keep it, and inspect it.

The second is a valve. Its only pump has been removed. That's a candidate to release.

The third is our lamps. No link to any machine at all. The answer isn't "sell". It's "find out what it fits".

The fourth is a belt, used in October. Active. Leave it alone.

The fifth is a seal. A count touched it in June 2026, so a report on last movement would call it active. But nobody has issued one to a job since January 2024. Its pump is still in use, so ask the engineer.

That's why the query looks only at parts issued to a job. Counting a thing isn't using it.

And if half of your lines say "find out what it fits", don't start to sell. Link the parts to their machines first, ten lines at a time, with the people who know the plant.

### A candidate is not a decision

**MARK:** Two people agree each release. One knows the machines, and one is from finance, because the value leaves the accounts as well as the shelf.

First, an engineer confirms that no machine needs the part. No confirmation, no release. Then offer it to your other sites. Then ask the supplier to take it back. Then sell it, with an honest description. What's left is recycled under the local waste rules.

Batteries, fluorescent lamps, oils, gases, chemicals and electronic boards often have special rules. Before anything leaves the store, ask a licensed waste contractor or the environmental regulator which ones apply to you.

And not everything may be sold. For parts from gas, pressure, lift, fire and electrical safety equipment, ask the competent person first. Never sell a part that's damaged, or past its date.

## Part 6 (154 words, about 1.0 min)
### The stock that came back

**MARK:** Here's my favourite invented disaster. In May, a team sells a whole pallet of old lamps. Everybody's pleased. In June, a new pallet arrives.

What happened? The stock fell to zero. The minimum level was still twenty. So the system did its job, and ordered more.

Switch off the reorder rule before you empty the shelf. Then close the catalogue line, but don't delete it. Old jobs still refer to that part. A closed line keeps the history, and stops new orders.

### Stop the next pile

**CHALLENGER:** Can we stop dead stock before it starts?

**MARK:** Mostly, yes. It's made on the day that a machine leaves. So add one question to the form that removes a machine. Which parts did only this machine use? On that day, those parts still have a value.

And when a new machine arrives, ask the opposite. Which spares does it need, for how long will the maker sell them, and who confirmed it?

## Part 7 (133 words, about 0.9 min)
### Tomorrow morning

**MARK:** Tomorrow morning, make two short lists.

On the first, put the twenty most valuable lines that nobody has issued for two years. For each one, ask whether its machine is still in service.

On the second, put the ten parts that you couldn't replace. Send the suppliers one question. Is it still made, and until when?

Both lists fit on one page. Look at them twice a year.

### Close

**MARK:** Do that, and the next letter from a maker is only news. It isn't an emergency.

The script, the query, and the steps for a safe release are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The boards, lamps and prices were invented. Your failure rate is your own, so test the sums and the query on a copy of your own release.
