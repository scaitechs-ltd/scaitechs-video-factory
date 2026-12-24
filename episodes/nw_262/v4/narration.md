# Four Supplier Updates a Year, Seven Hours Each: Read, Test and Tell: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CAFM = "CAF M"; IBM = "I B M"; MRI = "M R I"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1412. Estimated runtime at 150 wpm: 9:25 plus a 20 s end card.

## Part 1 (94 words, about 0.6 min)

### Hook

**NARRATION:** On Sunday night, a supplier updated a maintenance system and moved one button. On Monday, nine homes ended up with a completed visit that never happened.

The change to the button was not a secret. It was line twenty-three of thirty-eight in the release notes.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. For your own system, the contract sets the dates and your rights.

You'll learn how to turn a long list of release notes into eight short tests and one clear message.

## Part 2 (272 words, about 1.8 min)

### The button that moved

**MARK:** The example is invented. An estate left Maximo seven point six for a hosted CAFM system three months ago. The supplier updates it on a Sunday night.

On Monday, the "No access" button has left the first screen of the phone. It's now inside a menu.

Twenty-six engineers need that button on Monday. Seventeen of them call the helpdesk, for six minutes each.

That's a hundred and two minutes for the engineers, and the same again for the desk. Annoying, but no more than that.

The other nine engineers don't call. They close the visit as "done", because that's the button they can still find. The screen let them down.

Nine wrong records are worse than seventeen phone calls. A wrong record may hide a safety check that nobody did.

If that's possible, treat it as urgent. Tell the person responsible for the check at once, and they decide what happens next, under your own procedure.

### Six questions for the supplier

**MARK:** A supplier update is different from your own change. You don't choose the content, and often you don't choose the date.

So agree the rules before the next one arrives. Ask for the update dates of the test system and the live system. Ask how early you get the release notes.

Ask whether you can move the date, how often, and until which day. Don't assume that a pause is possible.

Ask which new functions arrive switched off, and who can switch them on. Ask how urgent security fixes reach you.

And ask about the phone app. If the app updates by itself, engineers may see a new screen on a day when nothing else changed.

## Part 3 (182 words, about 1.2 min)

### Sort every line

**MARK:** Now the release notes arrive. Don't send the whole document to everybody with the words "for information". Nobody will read it.

One person who knows the daily work reads each line, and asks four questions.

Do we use this part? Will somebody see or do something different? Can it change a number, a message or an access right? And is it on from the first day?

In our example, thirty-eight lines take three minutes each. That's a hundred and fourteen minutes.

Nineteen lines are about parts that the team doesn't use. Eleven are repairs that change nothing in daily work.

Six lines change something that people see or do. Two can touch data or a report. So eight lines need a test, not thirty-eight.

The other thirty lines still get a written reason. When somebody asks in May why nobody tested a change, the answer is one line long.

Some notes are too short to sort. "Improvements to the scheduler" can mean anything. Don't guess. Ask what a user will see, and put the line in the test group until you know.

## Part 4 (249 words, about 1.7 min)

### Eight new lines, five old journeys

**MARK:** Each line becomes a small test with an expected result. Write the expected result before you test. Otherwise, you'll accept whatever the screen shows.

Take the new layout of the job screen. The test is to close a visit as "No access". The expected status is "No access", and not "Done".

Test with the rights of the real user. An administrator sees buttons that an engineer never gets.

Use a real phone, also an old one, and also without a signal. And switch off outside messages in the test system, so no real supplier gets a test order.

Then test five old journeys that nobody announced as changed. Log a job, send it, close it, create a planned visit, and open the monthly report.

Old journeys catch the change that is missing from the notes.

### The time for one update

**MARK:** Let's add it up. Reading and sorting takes a hundred and fourteen minutes. Eight tests of twenty minutes take a hundred and sixty.

Five old journeys, at twelve minutes each, take sixty. The message takes thirty. Checking the first morning takes forty-five.

That's four hundred and nine minutes, or six hours and forty-nine minutes. Call it seven hours.

Four supplier updates take about twenty-seven hours. That's less than four working days in a year. Your numbers will differ, but a known time can be planned.

**CHALLENGER:** What if the supplier gives us only one week?

**MARK:** Keep the same order, and do less. Reading always comes first, because it tells you what you may leave out.

## Part 5 (241 words, about 1.6 min)

### Who sets the date

**MARK:** People who come from Maximo seven point six are used to choosing the update date themselves. After a move, that may no longer be true.

If you run Maximo Application Suite yourself, you choose when a monthly catalog enters. Every suite instance in the same cluster changes with it. You can't go back to an older catalog, so you need a tested restore.

If the suite comes as a service, IBM or a partner decides the windows. Ask what your tier allows.

For hosted MRI Evolution, ask MRI who sets the date, and write it in the contract. Check that your contract includes the separate test subscription.

In a migration, an update between the last rehearsal and go-live can spoil a load that already worked. Ask for a pause.

If you can't get one, repeat the load after the update with the same file. In our example, twelve thousand assets loaded before the update.

After it, eleven thousand nine hundred and forty loaded, and sixty were refused. The data didn't change, so the sixty rows point to the update.

A field had become mandatory. The team found it on a Tuesday in the test system, and not on the night of the go-live.

In a new implementation, keep your acceptance tests. They're your first update tests. And never load a new building in the week of an update. If schedules are missing, nobody can say which of the two caused it.

## Part 6 (249 words, about 1.7 min)

### Three answers

**CHALLENGER:** And if a test fails, can we simply say no?

**MARK:** Often not. With a supplier update, the useful question is what must happen before the date.

There are three answers. Go, when the tests passed or the differences are small. Go with a workaround, when people can work safely around a fault. Give the workaround an owner and an end date.

And ask to hold, when a fault stops work, spoils records or removes a safety step. Send proof the same day, and prepare a plan B, because the supplier may refuse.

"The app is broken" waits in a queue. "Twenty-six engineers cannot find the button for a failed visit" is a different message.

Don't hold back a security fix for the sake of comfort. A delay leaves a known weakness open. Your security lead decides about any delay, not the CAFM team alone.

### One useful sentence for each group

**MARK:** Users don't need the release notes. They need to know what's different on Monday, in their own words.

The supplier writes "new layout of the action bar". You write "No access is now under the three dots".

Tell the helpdesk first. Tell the users two or three days before, and again on the first morning. Remember the contractors who use your app.

Then count on the first morning. A normal Monday has about twenty-six "No access" visits. This Monday shows seventeen.

A gap of nine is easy to see on the same day. The engineers still remember the address, and the records can be corrected.

## Part 7 (125 words, about 0.8 min)

### Tomorrow morning

**MARK:** Tomorrow morning, take thirty minutes. Put the six questions about dates, notes, pauses, new functions, the phone app and security fixes in one email to your supplier.

Then save the numbers of a normal Monday: jobs logged, jobs closed by result, failed messages, and calls to the helpdesk about the system.

After the update, nobody can measure a normal Monday any more.

### Close

**MARK:** If you keep one thing, keep this. You often can't choose the update, but you can choose to read it, test it and tell people.

The article on the SCAITECHS website has the timeline of one update, the tables, and the full checklist.

**NARRATION:** Thanks for watching. The team, the update and all the figures were invented. Test every update on your own release.
