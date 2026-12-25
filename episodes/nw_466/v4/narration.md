# The Same Fault Came Back: Measure Repeat Calls in Power BI: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DAX = "dax"; UK = "U K"; SQL = "sequel". Read at about 150 words a minute.

Spoken words: 1444. Estimated runtime at 150 wpm: 9:38 plus a 20 s end card.

## Part 1 (99 words, about 0.7 min)

### Hook

**NARRATION:** A leak under an air handling unit. An engineer comes within the target, and closes the job. Seventeen days later, the leak is back. Another visit, on time again. Twenty days after that, it returns once more.

The report says three jobs, and three on time. The tenant tells a different story.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, and the sources are in the article. The calls and assets are invented.

You'll learn how to define a repeat call, how to measure it fairly in Power BI, and how to use the number without blaming anybody.

## Part 2 (208 words, about 1.4 min)

### Four decisions first

**ADA:** A job can be closed on time, and still not be fixed. A repeat rate brings that into the report. Of the jobs that you completed, how many were followed by a call for the same problem?

Before you build anything, agree four points, together with the people who'll be measured.

The same thing. We use the same asset. If your help desk doesn't record it, use the same location and trade, and say that the figure is less exact.

The same problem. We use the same problem code. A noise complaint after a leak is a new problem.

A window. We use thirty days from the completion of the first job. Choose one that fits the work, because a lamp and a boiler are different. Whatever you choose, write it down, so that nobody changes it quietly in a bad month.

And the right order. The second call must arrive after the first job was completed. If it arrives while the first job is still open, it's a duplicate, not a repeat. It's the same fault, reported twice.

Only a call with four yes answers is a repeat. If one answer is no, it may still be a real problem, but it doesn't belong in this number.

## Part 3 (264 words, about 1.8 min)

### Count the job that failed

**ADA:** Now there are two ways to build the percentage.

You can divide the repeat calls by all calls. That tells the help desk how much of its work is a return.

Or you can take the completed jobs, and ask how many of them were followed by a repeat. That tells you how often a repair didn't hold.

For improvement, the second one is better. It points at the job that failed, with its asset, its problem and its date.

The first one points at the return visit. So it points at the person who came to put things right. That's unfair, and it doesn't help. The person who solved the problem would carry the mark of the visit before.

### Be patient with new jobs

**CHALLENGER:** Last month looks excellent. Hardly any repeats. Can we publish it?

**ADA:** Not yet. A job that was completed yesterday has had one day to fail. If you count it as a success, the latest month always looks excellent, and then it gets worse.

So count a job only when its thirty days are over.

Suppose the data was loaded on the thirtieth of June. A job completed on the sixth of May can be judged. Its window closed on the fifth of June. But a job completed on the fifth of June has to wait until its window ends, on the fifth of July.

The same rule applies to failures. One of our jobs already has a return, but its window is still open. So it waits too. If you count returns early and successes late, the current month looks worse than it is.

## Part 4 (227 words, about 1.5 min)

### Twelve calls

**ADA:** Here's our invented example, with twelve calls. Follow it slowly, because the small cases are the interesting ones.

The leak gives three jobs. The first two were followed by a return, and the third wasn't. So one leak has already given us two failed repairs.

The same unit also gets a call about noise, a few days after the second repair. It's the same asset, but another problem. So it isn't a repeat of the leak.

A door jams, and it's reported twice. The second call arrives before the first job is completed, so it's a duplicate. It isn't a repeat. But it's still one of the completed jobs.

The same door jams again, fifty-eight days later. That's outside our window, so it's a new problem.

And a pump trips again in June, twenty-nine days after its first repair. That's a repeat.

Now count. Eight jobs can be judged, and three of them returned. Three out of eight is thirty-seven point five per cent.

But that figure still has the duplicate inside. If you merge the two door calls first, you have three out of seven. That's forty-two point nine per cent.

**CHALLENGER:** Which one is correct?

**ADA:** Both sums are correct. They follow different definitions, so write down which one you use. Merging first is cleaner. Otherwise, one fault that comes back can mark two jobs as failed.

## Part 5 (240 words, about 1.6 min)

### Building it

**ADA:** The article has the formulas for Power BI. Two calculated columns do the work. One asks whether the call came back within thirty days. The other asks whether the window is closed. Then three short measures give you the rate. They count the judged jobs, count the ones that returned, and divide.

A month with judged jobs and no returns shows zero per cent. A month with no judged jobs stays empty. Those are two different messages, and a reader should see the difference.

A few details can spoil the result.

Keep the time in your dates, if your system records it. With dates only, a call on the day of completion counts as a repeat. Even if it came in the morning, and the job was completed in the afternoon.

Watch the blanks. If calls without an asset could match each other, unrelated faults would look like one stubborn problem. The formulas leave them out.

And use the completion date on the axis, because the rate belongs to the job that failed.

If you have hundreds of thousands of rows, the first column will be slow. Then calculate the same flag in SQL, before the refresh.

We couldn't run the DAX for this article. We applied the same rules in Python to the twelve calls, and got eight judged jobs and three returns. So load those twelve rows into a test model first, and check that your columns agree.

## Part 6 (251 words, about 1.7 min)

### Look for causes, not for people

**ADA:** A repeat has many possible reasons, and poor work is only one of them.

The engineer may have made the site safe, while a part was on order. The diagnosis may have been wrong. The asset may be at the end of its life. Or the cause may be somewhere else in the system.

So let a supervisor choose a reason code when a repeat is reviewed. After a few months, the reasons say more than the rate.

Each reason needs its own answer. For a temporary repair, link the job that follows, and don't close the first one as fixed. For a wrong diagnosis, review the fault guide or the training. For a worn-out asset, compare the cost of repair with a replacement.

Start with the ten assets that have the most returns.

Don't rank engineers by this figure. The most experienced engineer may receive the hardest faults, and so more of them return. And if the figure becomes a punishment, people will choose a different problem code. The repeats will disappear from the report, but not from the building.

There's a data protection limit too. Job records can show the work of one person, even without a name. For example, when one engineer covers a site. So leave names out of the report.

If somebody wants to use the data about individuals, stop. Ask the people responsible for personnel and data protection first. The rules differ by country. In the UK, the Information Commission publishes guidance on monitoring workers.

## Part 7 (155 words, about 1.0 min)

### Tomorrow morning

**ADA:** Tomorrow morning, choose one asset that your team knows too well. Read its job notes from the last few months, in order.

Use the four questions from this film. Same asset, same problem, after the first job was completed, and within your window.

Did the same problem come back within thirty days? And did the report call every one of those jobs a success?

Then count the calls that have no asset at all, and show that number beside your repeat rate. If it's high, the rate is only a part of the truth.

### Close

**ADA:** "On time" tells you how fast you came. The repeat rate tells you whether you had to come again.

The article on the SCAITECHS website has the formulas, the twelve calls, and a checklist to use before you publish.

**NARRATION:** Thanks for watching. The calls and assets were invented. Test the columns with the twelve rows before you use your own data.
