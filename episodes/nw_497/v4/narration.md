# Turn One Business Rule Into Tests That Can Fail: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CAFM = "CAF M". Read at about 150 words a minute.

Spoken words: 1460. Estimated runtime at 150 wpm: 9:44 plus a 20 s end card.

## Part 1 (98 words, about 0.7 min)
### Hook

**NARRATION:** Small quotes should approve themselves. That's the whole request. The administrator sets it up, and tries a hundred pounds, a thousand, and eight thousand. Each one goes to the right place. Splendid. Live on Monday.

In the first week, a quote for exactly five hundred pounds waits for a manager who's on holiday.

**MARK:** I'm Mark, an AI-generated presenter.

Nobody tested five hundred, because nobody had asked whether "up to five hundred" includes five hundred.

You'll learn two simple methods that find such holes on paper, before anyone builds anything. The rule, the amounts and the team are invented.

## Part 2 (262 words, about 1.7 min)
### It sounds complete

**MARK:** Mistakes in rules live at the edges. At the limit, at zero, at an empty field, and where two rules meet. You can find them without any tool. A sheet of paper will do.

Our rule is for approving quotes in a CAFM system, the software that looks after buildings. It arrived by email, and it says this.

Quotes up to five hundred pounds are automatic. Up to five thousand, they go to the contract manager. Above that, to the director. If there's no budget, finance decides. Emergencies go ahead.

It sounds complete, doesn't it? Most rules do, until you count.

There are three bands for the amount. There are two answers for the budget, enough or not enough. And two answers for an emergency, yes or no. Three times two times two makes twelve combinations.

Now put them in a table, where each combination gets a result. Testers call this a decision table.

### Two dangerous words

**MARK:** One line in that table covers six of the twelve. It says, "Emergency: go ahead."

So an emergency quote for forty thousand pounds goes ahead. With no budget. And nobody is told.

Is that what the business wants? In our example, the answer was a very quick no. So the team split the line. Up to five thousand, an emergency goes ahead. Above that, somebody calls the director first.

That conversation took ten minutes. After go-live, it would have been an incident.

So take the table to the meeting, not the sentence. People agree quickly with a sentence. They start to think when they see an empty box.

## Part 3 (283 words, about 1.9 min)
### Words that need an answer

**MARK:** The table brought up more questions.

"Up to five hundred." Is five hundred included? Yes.

"No budget." Does that mean zero, or not enough for this quote? The team agreed that the budget left is smaller than the quote.

And the email said nothing at all about an empty amount. Now it's refused, with a message.

Notice who answers these questions. The business does. Not the person who builds the rule, late in the evening, with a guess.

### Both sides of the line

**MARK:** Now the second method. Testers call it boundary value analysis. It's simpler than its name.

At each limit, test the last value on one side, and the first value on the other. With money, the step is one penny. With whole days, it's one day. With a response time, it's one minute or one second, whichever your system stores.

So for the first limit, you enter five hundred pounds exactly. Then five hundred pounds and one penny. The first is automatic. The second goes to the contract manager.

For the next limit, the same. Five thousand, and five thousand and one penny.

The budget is a limit too, although nobody wrote a number for it. The edge is where the quote equals the money that's left. So one test has a quote for three hundred pounds, and a budget of exactly three hundred. The next has a budget with one penny less, and it goes to finance.

Emergencies have an edge as well. Exactly five thousand pounds goes ahead. One penny more, and the director's phone rings.

Then add the values that should never arrive, but do. Empty. Zero. A minus sign. They come from imports, from mobile forms, and from people in a hurry.

## Part 4 (284 words, about 1.9 min)
### Twelve quotes before lunch

**MARK:** Together, that makes twelve tests. The same number as the combinations, but that's pure chance. Some combinations share a test, and each limit adds more.

One person can enter these twelve quotes in a test system before lunch.

But there's one rule about the order. Write the expected result first, before the first run. Otherwise, something odd appears on the screen, and somebody says the most expensive sentence in testing. "It's probably right."

**CHALLENGER:** Do twelve tests really find more than four normal ones?

**MARK:** We wondered too, so we tried it. We wrote the rule as a small program. Then we made twelve damaged copies, each with one small mistake. In one, "less than five hundred" stood where it should say "five hundred or less". In another, the limit was six thousand, not five. In a third, the budget was checked before the emergency.

A detail for people who write code. The amounts use exact decimals, because ordinary computer numbers can't hold every penny exactly. That matters when a whole test is about one penny.

Then we ran two sets of tests on every copy. The kind set had four normal quotes: a hundred pounds, a thousand, eight thousand, and one emergency. The other set had our twelve.

The twelve edge tests found all twelve damaged copies. The four kind tests found none. Zero. All four passed, every time, with a smile.

### Read that with care

**MARK:** Now, be fair to the kind tests. We put the mistakes at the edges, because that's where this method looks. An approval email with the wrong name needs a different test.

So our run shows that normal values are blind to these mistakes. It doesn't show that twelve tests are enough for everything.

## Part 5 (242 words, about 1.6 min)
### Time and people

**MARK:** A rule lives inside a process. So when the twelve results are right, ask four more questions about time and people.

A quote is approved for four hundred and ninety pounds. Then somebody edits it to nine hundred. Is it still approved?

Two quotes arrive for the same job, four hundred pounds each. Each one is automatic. Together, they're eight hundred.

The approver is away for two weeks. Who gets the quote?

And a quote was already waiting on the day the new rule went live. Does it follow the old rule, or the new one?

The first two are ways around the limit. Sometimes by accident, sometimes not. The last is the one that people forget. A new rule usually meets old records on its very first morning. So decide, and then test one of them.

### Six parts, one line

**MARK:** Keep every test short enough to repeat. A good one fits on a single line.

It has a number that never changes. It names the rule or the ticket that it belongs to. It has the starting data, with exact values. One action, in one sentence. The expected result. And the role that performs it.

**CHALLENGER:** Does the role matter, if the numbers are right?

**MARK:** Very much. An administrator often has rights that hide a fault. Everything works for the administrator. It's a lovely life, but nobody else lives it. So use an account with the same rights as the real person, and never an administrator.

## Part 6 (138 words, about 0.9 min)
### A table that learns

**MARK:** Sooner or later, a fault will escape into the live system. When it does, repair it. Then write the test that would have caught it, and add it to the table.

After a year, that table explains your rule better than any document. The most important lines can join the tests that you repeat for every release.

Do you need this for everything? No. A new label on a screen needs one look. Keep the table for rules that decide about money, safety, access, or a contract deadline.

And if a safety rule is involved, a competent person must agree the expected results. That isn't a job for the person who happens to be testing.

The methods work for any rule with limits. Priorities, response times, reorder points, access rights. Wherever somebody writes "up to", there's an edge.

## Part 7 (153 words, about 1.0 min)
### Tomorrow morning

**MARK:** Tomorrow morning, find one rule in your system that has a number in it. An approval limit is perfect.

Write down three values. The limit itself, one step above it, and nothing at all. Next to each one, write what should happen.

If you can't fill in one of those boxes, stop there. You've found a question for the business, and you haven't even opened the system.

If you can fill them in, enter all three in a test system, and compare.

### Close

**MARK:** Somewhere, a quote for exactly five hundred pounds is on its way to you. It'd be nice to know the answer before it arrives.

The twelve tests and the small Python program are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. We ran the code on Python only, not on a CAFM product. The rule was invented, so write your own table, and test it on your own release.
