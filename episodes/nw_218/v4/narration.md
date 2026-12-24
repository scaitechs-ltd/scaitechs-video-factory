# Service Level Agreements in Maximo: Clocks, Calendars and Targets That Match the Contract: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SLA = "S L A"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1529. Estimated runtime at 150 wpm: 10:12 plus a 20 s end card.

## Part 1 (102 words, about 0.7 min)
### Hook

**NARRATION:** A team promised to fix something in two working days. Maximo gave them a target almost six days later than the contract.

Every report was green. The customer was furious. And no error message ever appeared.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

That team is invented, but the trap is real enough to test for. In the next few minutes you'll see why Maximo uses two calendars for one promise, how five days can turn into thirteen, and how twelve small requests can prove that your clock tells the truth.

## Part 2 (152 words, about 1.0 min)
### Is Monday at nine late?

**MEI:** Let's begin with a Friday. Your contract says: respond within four working hours. A request arrives at half past three. The team calls back on Monday, at nine in the morning.

Late, or not?

The working day runs from eight to five, Monday to Friday. So Friday gave you an hour and a half. Monday gave you one hour. Two and a half hours in total. You're fine.

But a clock that counts the weekend says you failed. And your team gets blamed for having a Saturday.

In Maximo, the promises live in a service level agreement. That's a record, and each promise inside it is called a commitment. Usually there's one for response, and one for resolution. When the agreement is applied to a ticket or a work order, it writes the target dates.

So the whole game is this: does the date in Maximo match the date in the contract?

## Part 3 (222 words, about 1.5 min)
### One agreement, two calendars

**MEI:** Here's what many teams miss. In Maximo seven point six, the agreement has two pairs of calendar and shift. They look alike. They do completely different jobs.

The first pair is called "applies to". It looks at the moment the record was created, and asks: can this agreement be used at all? That's how you separate day cover from night cover.

The second pair is the calculation calendar and shift. This one counts the working time and sets the target.

Think of a restaurant. The first calendar is the sign on the door that says open or closed. The second is the timer in the kitchen.

Get the door sign wrong, and the agreement never shows up. Annoying, but at least you notice. Get the kitchen timer wrong, and the agreement applies perfectly, with the wrong date. Nobody sees anything.

The names I'm using come from version seven point six. Check them on your own release, and that includes Manage nine.

**CHALLENGER:** Our sites keep different hours. Can't Maximo just take the calendar from the work order?

**MEI:** People have asked IBM for exactly that. The answer on its Ideas portal, dated March twenty twenty-six, was that it's not under consideration. Look at the page again before you decide, in case it has changed. Until then, plan one agreement for each set of hours.

## Part 4 (169 words, about 1.1 min)
### How five days became thirteen

**MEI:** Now the strange one. In twenty seventeen, a user told a story in the IBM community. The team worked nine hours a day, and typed in a commitment of five days. The targets came out about thirteen days later.

The user worked out a simple explanation. The system seemed to read one day as twenty-four hours. Five days became a hundred and twenty hours. Then it spent those hours in working days of nine. Divide, and you get a little over thirteen.

Typing forty-five hours, instead of five days, gave the right date.

Please be careful with this. IBM didn't confirm it in that discussion. So it isn't a rule for your version. It's a test you need to run.

And hours aren't magic either. If you close early on Wednesdays, then three working days is a different number of hours, depending on which day the phone rings. Ask the owner of the contract how a short day counts. Ask before you configure it, not after the first argument.

## Part 5 (172 words, about 1.1 min)
### One Friday, three clocks

**MEI:** Let's do the sum together. This example is invented.

It's Friday, the eighth of January, twenty twenty-seven, half past three. A priority two request comes in. We work eight to five, Monday to Friday, with no lunch break. I know. It's only an example.

Response is four working hours. Friday gives one and a half. The other two and a half finish on Monday, at half past ten.

Resolution is two working days. That's eighteen hours. Friday gives one and a half, Monday gives nine, and Tuesday gives the last seven and a half. So the target is Tuesday, at half past three.

Now break the settings. A clock that never stops says Sunday afternoon. That one punishes the team.

And a clock that reads two days as forty-eight working hours says Monday, the eighteenth, at half past nine. That one hides a service that's almost six days late.

Same promise. Same request. Three dates, and only one of them is in the contract. The people did nothing wrong. The settings did.

## Part 6 (295 words, about 2.0 min)
### Write it down before you click

**MEI:** So don't start in Maximo. Start with a table, one row for each promise.

Which records does it cover? What starts the clock, and what stops it? Which hours count, and what about public holidays? How much time do we have? And can the clock pause?

Then ask the contract owner to sign it. It feels formal. It's also the cheapest hour of the whole project.

Now each answer has a home. A condition selects the records. The two calendars hold the hours. And a ranking decides who wins when several agreements fit the same request.

One limit from IBM's documentation: the agreement only applies to a record that has a site. And if you apply it to a work order, the tasks inside aren't covered. A task needs its own.

### Who presses the button?

**MEI:** Even a perfect agreement does nothing until something applies it. A person can do it from the menu. People also forget.

So practitioners describe three automatic routes. An escalation, which runs in the background on a schedule, and suits planned work created overnight. A workflow, when somebody must check the data first. Or a script that runs on save, when you need the target immediately. But then somebody has to look after the code.

Whichever you choose, fill in the data first. If the condition looks at priority, and priority is empty, you'll get the wrong agreement. Or none.

**CHALLENGER:** And response plans? Aren't they the same thing?

**MEI:** No. The agreement says by when. A response plan says who does what. It can set the owner, apply a job plan, and start actions. If it also changes the priority after the agreement was applied, look at the target dates again. And ask IBM which licence includes the application. We haven't been able to confirm that.

## Part 7 (130 words, about 0.9 min)
### The pause button

**MEI:** Many contracts let the clock stop while you wait for the customer. Maximo has a function for this, called SLA Hold. But don't promise it yet.

In twenty twenty-five, an IBM Champion wrote that a hold stops the agreement, and restarts it with new dates. A year earlier, another user wrote that the setting was missing without IBM Control Desk. And in March twenty twenty-six, IBM declined a request to bring it to work orders.

These are mostly users talking, not IBM documentation. So look in your own system before the word "pause" goes into a contract.

No hold function? Record the wait as a status, with a reason. Then report two figures, with the wait and without it. Nobody has to argue about a delay that's on the page.

## Part 8 (287 words, about 1.9 min)
### Twelve requests

**MEI:** How do you know your clock is right? You work out the answer outside Maximo, and compare.

Create twelve test requests for each promise. Some early and late in the day. Some before the shift starts, and after it ends. Friday afternoon, Saturday and Sunday. The day before a holiday, and the holiday itself. Then two awkward ones: a user in another time zone, and a priority that changes after the agreement was applied.

Don't skip the time zone. IBM's own support page says the result depends on the time zones of the server and of the user.

There's a free Excel sheet with the article that calculates the expected dates. You type in what Maximo says, and it shows you the difference in minutes. It works in one time zone, so check those two awkward ones by hand.

Repeat all twelve after an upgrade, and every year when you load the new holidays.

### Tomorrow morning

**MEI:** Tomorrow morning, look for active agreements with an empty calculation calendar or shift. The article has a read-only query for that. An empty one is a question, not always a fault. A real promise of twenty-four hours a day may not need a calendar.

Then take the promise that causes the most arguments, and create one request for a Friday afternoon. Work out the date on paper. Look at the screen.

If the two agree, enjoy your weekend. The clock should let you.

### Close

**MEI:** The query, the test sheet and the table for your contract are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The example was invented, and the sources were checked in December 2026. Some points here come from users, not from IBM, so test them on your own release.
