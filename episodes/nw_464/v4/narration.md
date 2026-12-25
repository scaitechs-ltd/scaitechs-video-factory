# Test Your Small Script Before Anyone Trusts It: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; "csv" = "C S V"; MRI = "M R I". Read at about 150 words a minute.

Spoken words: 1442. Estimated runtime at 150 wpm: 9:37 plus a 20 s end card.

## Part 1 (94 words, about 0.6 min)

### Hook

**NARRATION:** A pump has a visit every month. The first one is on the thirty-first of January. So when is the next one?

There's no thirty-first of February. And somewhere, a small script has to decide what happens now.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, and the sources are in the article.

You'll learn how to write a few short tests for a Python script that calculates dates, how to break that script on purpose, and how to hand it over, before a whole team depends on a file on your laptop.

## Part 2 (264 words, about 1.8 min)

### Nobody plans it

**MARK:** It always starts innocently. You write twenty lines to save yourself an hour. A colleague asks for a copy. Six months later, the monthly plan depends on it.

And when was it checked? Once. On the day it was written, with the data of that day.

A test is a second small program that repeats the check whenever you want. It asks the script a question with a known answer, and it complains if the answer is different. A bit like a good auditor, but faster, and it doesn't need a parking space.

### The rule comes before the code

**MARK:** Back to our pump. This article uses a common rule. If the month is too short, take its last day. So the second visit is on the twenty-eighth of February.

That's a choice, not a law of nature. Your maintenance system may do something else. So ask the planner, and write the answer down, before you write any code.

Now, the third visit. Is it the thirty-first of March, or the twenty-eighth?

If you count every visit from the start date, you get the thirty-first of March, and then the thirtieth of April. The plan returns to the end of the month.

If you count from the visit before, the plan slides to the twenty-eighth in February. And it stays there, in March, in April, and after that.

And nothing looks broken. No error, no empty line, just a date in March that's three days too early for the rule you agreed.

Two scripts, both sensible, and different dates from March on. Keep that slide in mind. It comes back later.

## Part 3 (298 words, about 2.0 min)

### Easy to test

**MARK:** The script in the article reads a list of plans, and writes every visit that's due up to a given day. Three habits make it easy to test.

The calculation is separate from the files. So you can test a date with one line, and no file at all.

The article shows it as two small functions. One moves a date by a number of months. The other makes the list of visits.

The end day is an input. The script never asks what day it is today. The same input gives the same output next year.

And it refuses nonsense. If somebody types a frequency of zero months, the loop would never end. So the script stops, with a clear message.

### Write down what you already know

**MARK:** Now the tests. They use a module that comes with Python.

Choose a few questions, and work out each answer by hand, with a calendar. Never copy the answer from the output of the script. Then you'd only prove that the script agrees with itself. Most of us can do that without a computer.

Which questions are worth it? Four kinds.

The normal case, such as the fifteenth of January plus one month.

The edge: a short month, a leap year, the turn of the year.

The limit: a visit exactly on the last day of the period. Is it included or not?

And the nonsense: a frequency of zero must be refused.

**CHALLENGER:** Shouldn't we test every month of every year, to be sure?

**MARK:** No. Six dates and three rules cover the places where this calculation can really go wrong. If the tests take a week to write, nobody will write the next one.

The six dates sit together in one test. So Python reports four tests, and then two letters that make everybody happy. OK.

## Part 4 (204 words, about 1.4 min)

### Break it on purpose

**MARK:** But is that OK worth anything? You wrote the tests yourself, on a good day, and you already believed in the script. A test that can't fail is worse than no test, because it gives you false comfort.

So take a copy of the script, and damage it. Yes, deliberately. It's the most relaxing part of the job.

First damage: never go past day twenty-eight. The tests complain at once. The leap year fails, another of the known dates fails, and so does the test for the slide.

Second damage: count from the visit before, and not from the start date. That's the slide we talked about.

Now all six known dates still pass. Every one of them. Because each is only a single step, and a single step can't slide.

Only one test complains. It checks four visits in a row, from January to April, and it sees the twenty-eighth of March.

Without that one test, the error would reach the plan, with an OK on the screen.

So here's a good habit. When somebody finds a wrong date, don't correct the script first. First add a test that shows the fault. Then correct the script. The same fault can't come back unseen.

## Part 5 (248 words, about 1.7 min)

### A tiny file

**MARK:** Those tests cover the calculation. The file handling needs a check too, and one is enough.

Make a file with two plans. The first starts on the thirty-first of January, every month. The second starts on the first of March, every three months. Now count the visits by hand, up to the end of December 2026.

The first plan has twelve. The second has four: March, June, September and December. The script must report sixteen, and it does.

Keep that file with the script. A new colleague can run it on the first day, and see that everything works on their own computer.

### Let it fail out loud

**MARK:** Then somebody puts the script on a scheduler, and it runs at night. Nobody's reading the screen.

The scheduler usually looks at one number, the exit code. Zero means success. Anything else means a problem. If an error stops a Python script, and nobody catches it, the code is one. So Python does the right thing, if you let it. The job is marked as failed, somebody looks, and the bad row is corrected.

The tests work in the same way. So a scheduler can run them before each release of the script.

**CHALLENGER:** But one bad row shouldn't stop the whole plan. Can't the script just ignore it?

**MARK:** Not silently. If you hide every error, each failure becomes a success, and half a plan looks complete. If you really must skip a bad row, count it, write it to a list, and report the number.

## Part 6 (194 words, about 1.3 min)

### One page beside the script

**MARK:** Now you can hand it over. Write one page, and keep it beside the script.

Say what the script does, in two sentences. Say which rule it uses for short months, and who agreed it. Give the exact command, with an example, and the columns that the input file needs. Explain how to run the tests, and what a good result looks like. And name the person who looks after it, and the second person.

That last name isn't decoration. If only one person understands the script, you haven't handed it over.

Keep the script, the tests, the tiny file and the note together, in version control if you have it.

One limit is more important than all the code. Tests don't replace a planner. A script can calculate a date. But the frequency of a safety inspection isn't a programming choice. A competent person decides it, and checks the plan before it's used.

And if the real planning happens in MRI Evolution, look first at its own calendar and schedules. A script is good for checking a plan. It's a poor second planning system. SCAITECHS is independent, and isn't affiliated with MRI Software.

## Part 7 (140 words, about 0.9 min)

### Tomorrow morning

**MARK:** Tomorrow morning, think of the small script or the clever spreadsheet that your team would miss most.

Write down three questions, with answers that you work out by hand. One normal, one edge, and one piece of nonsense. If the last day of a month appears anywhere in it, you already have your edge case. Then ask your script, and see whether you agree.

If you don't, you've found something before the plan did.

### Close

**MARK:** Work out the answer first. Then break the script, and make sure that somebody complains.

The article on the SCAITECHS website has the script, the four tests, and the checklist for handing it over.

**NARRATION:** Thanks for watching. The pump and the plans are examples, and the tests ran on Python three point one three. Agree the date rule with your own planner before you use it.
