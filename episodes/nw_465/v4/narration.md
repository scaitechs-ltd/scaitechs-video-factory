# A Regression Pack That Fits in Two Hours: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CAFM = "CAF M"; EAM = "E A M". Read at about 150 words a minute.

Spoken words: 1446. Estimated runtime at 150 wpm: 9:38 plus a 20 s end card.

## Part 1 (100 words, about 0.7 min)

### Hook

**NARRATION:** Twelve test journeys need two hundred and forty-five minutes. The team has two hours. So which tests do you drop?

Most teams answer that question without noticing. They start at the top of the list, and stop when they're tired.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, and the sources are in the article. The team and its figures are invented.

You'll learn how to choose a small set of repeat tests that covers the most damage in the time you have. And how to keep it alive after month ten, when everybody's enthusiasm has gone on holiday.

## Part 2 (263 words, about 1.8 min)

### The pack that nobody opens

**MEI:** Many teams have a regression pack. It has two hundred lines, it was written for the last big project, and nobody has opened it since. Each month, somebody checks "a few things" before the release.

A regression test asks one question. Does everything that worked yesterday still work today? A confirmation test asks something else. Is the fault that you repaired really gone? After each change, you need both.

The problem is time. Maintenance systems change often. A new form, a new contract, an update from the supplier. If the pack takes two days, people skip it.

So start from the other end. Decide how long the team can really spend at each release. Then put the best tests into that time.

### Follow the work

**MEI:** What's a good test? Not a screen. A screen test opens one page and saves it.

A journey follows one piece of work from start to end. A caller reports a fault. The job gets a priority. It reaches a phone. A technician closes it. One journey of twenty minutes passes through many settings, rights and interfaces.

And that's where things break. Every screen can open perfectly, and the job still never reaches the phone.

To find your journeys, ask three questions. What do people do every day, and what would stop them within an hour? What broke in the last two years, according to the closed tickets? And which settings do you change most often? Their neighbours are at risk.

For the second question, really read the tickets. Memory is kind, and it forgets the small faults that came back.

## Part 3 (316 words, about 2.1 min)

### Give the damage a number

**MEI:** Next, list the areas that matter, such as logging a call, sending a job to a phone, or making the invoice file. Give each one a weight, from one to five. How much does it hurt if this breaks for one day?

Ask the people who run the service, not only the IT team. They know where it hurts. In our example, logging a call gets a five. A list of rooms gets a two.

Our invented team has fourteen areas, and their weights add up to fifty-three points. It has twelve journeys, and a limit of a hundred and twenty minutes.

### Let the points choose

**MEI:** Now try the usual way. Start at the top of the list. The first five journeys take a hundred and five minutes, and they cover thirty-one points.

Then try the better question. Which set of journeys covers the most points within the limit? A small script in the article tries every possible set.

It also chooses five journeys. They take a hundred minutes, and they cover fifty points out of fifty-three. Five fewer minutes, and nineteen more points. The other twenty minutes are for preparing the data, and for writing down the results.

What stayed out? For example, a test that prints each report. It takes forty-five minutes, and it adds only three points.

With twelve releases a year, the chosen pack costs twenty hours. The full list costs forty-nine.

**CHALLENGER:** And if nobody on the team writes scripts?

**MEI:** Use cards. Write each journey on a card, with its minutes and its areas. Take the card that adds the most points for each minute, then the next one. You may miss the best set, but you usually come close. In our example, the cards also reach fifty points, in a hundred and fifteen minutes.

The number of sets doubles with each new journey. So the script suits a list of about twenty, not two hundred.

## Part 4 (256 words, about 1.7 min)

### Say what you leave out

**MEI:** The chosen pack doesn't touch the monthly report. That's a decision, so a person should make it, and not a script. There are three honest answers.

You can add time. Thirty more minutes add the journey for the end of the month. Then you cover all fifty-three points, in a hundred and thirty minutes.

You can check it in another way. Save the totals before the release, run the same query afterwards, and compare. For reports, that's often the best answer, and nobody has to click through anything.

Or you can accept the risk. Then the service owner agrees, and you write it down, with a date.

The bad answer is the fourth one. Nobody mentions it, and everybody finds out in the first week of the month.

### Three sizes

**MEI:** A new logo and a new version of the product don't need the same test. So agree three sizes. These times are examples.

The quick check takes about ten minutes, after every deployment. Sign in, send one job to a phone, and open one report.

The core pack takes about two hours, before each planned release. Those are your chosen journeys.

And the wide pack takes one to three days. You need it for a new version, a move, or a new interface.

The quick check also runs in the live system after the release. So use a test site or a test asset that everybody knows. Close the test job, and leave it out of the reports. And make sure that no real supplier gets the order.

## Part 5 (252 words, about 1.7 min)

### How packs die

**MEI:** Test packs don't explode. They fade. The data gets old, a screen moves, and one test fails every month for a reason that everybody knows. Soon, people ignore red results, and then the pack is only decoration.

A test that sometimes passes and sometimes fails, on the same system, is called flaky. In maintenance systems, look at the dates and the leftovers first. A contract that ended. A target time that falls on a Sunday. A job that the last run didn't close.

A few habits help. Write dates as "today plus seven days", never as a fixed date. Create the starting data at the beginning of each run. Record the version, the date, the person and the result.

And when a new test comes in and the time is full, one must go out. It's like a small wardrobe.

When a fault escapes to the live system, write the test that would have caught it. Give that test an owner. And when the feature is gone, or another test covers it, let the old test retire.

When a test breaks for a reason of its own, repair it within one release. After that, people stop looking.

### Before you press start

**MEI:** One warning, and please take it seriously. Don't test with outgoing messages switched on. A copy of the live system can send real orders to real suppliers, and real texts to real tenants.

Check the email, text message and interface settings before each run. Every run, because a fresh copy brings the live settings back.

## Part 6 (120 words, about 0.8 min)

### What to automate

**CHALLENGER:** Why not automate all of it, and give everybody the two hours back?

**MEI:** Because automated screens need the most repair. Screens change often. So don't start there.

Start with the queries that compare counts and totals. Then the interfaces. Then two or three central journeys. Keep people for the parts that need judgement. A planner who looks at next week and says "this is wrong" is very hard to program.

Once a quarter, look at two numbers. How many faults escaped to the live system? And how many of those should the pack have caught? If the second number isn't zero, change the pack.

And if no test has failed for a year, ask whether your tests can still fail.

## Part 7 (139 words, about 0.9 min)

### Tomorrow morning

**MEI:** Tomorrow morning, don't write a single test. Take ten cards.

On each one, write a journey that your team does every day, and how many minutes it would take to test. Mark the areas that it passes through.

Then ask one person who runs the service what would hurt most if it broke for a day.

Put that card on top, and give it an owner. Your pack has started, and it already covers something that matters.

### Close

**MEI:** Two hours that people really spend are better than two days that they skip.

The article on the SCAITECHS website has the script, the three sizes, and the habits that keep a pack honest.

**NARRATION:** Thanks for watching. The team, the journeys and the points were invented. Use your own weights, and check the message settings of your test system before every run.
