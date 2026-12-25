# Is the Target Changing the Work, or Only the Numbers?: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; KPI = "K P I"; SQL = "sequel"; UK = "U K"; MRI = "M R I". Read at about 150 words a minute.

Spoken words: 1468. Estimated runtime at 150 wpm: 9:47 plus a 20 s end card.

## Part 1 (93 words, about 0.6 min)

### Hook

**NARRATION:** Ninety-six point eight per cent on time. The contract promised ninety-five. It was a very good month.

And in the same month, the complaints rose.

**ADA:** I'm Ada, an AI-generated presenter.

The sum is correct, and the callers are angry, and both are true. A service figure can improve while the service stays the same.

You'll learn how to see whether a target is changing the work, or only the numbers. You'll get a few checks that only read data. And you'll learn a fair way to ask about the result, without accusing anybody.

## Part 2 (240 words, about 1.6 min)

### Look at when, not only whether

**ADA:** Our team is invented. Last month it finished four hundred jobs, and three hundred and eighty-seven were inside the target.

Now don't ask whether each job was on time. Ask how much of the allowed time it used.

Two hundred and thirty-six jobs used less than half. After that, the numbers fall step by step. Thirty-four, twenty-seven, twenty-one, seventeen.

Then, in the last tenth before the limit, there are suddenly fifty-two. Just after the limit, there are two.

Real work rarely stops at a contract limit by itself. Something happens in that last tenth.

It may be good. A supervisor may chase every job that's close to its limit. It may be bad. Jobs may be closed first, and finished later. The chart can't tell you which. It tells you where to look.

### Good people, strange numbers

**ADA:** There's a well-known idea behind this. When a measure becomes a target, it stops being a good measure. People work on the figure, because the figure is what gets noticed.

**CHALLENGER:** So we should get rid of targets?

**ADA:** No. The Institute for Fiscal Studies described research on the four-hour emergency target in English hospitals. Many patients left the department just before the limit, and more were admitted to a ward. But average waits became shorter, and the researchers linked this to fewer deaths.

So a target can bend the numbers and improve the work, both at the same time. Your task is to find out whether yours does.

## Part 3 (228 words, about 1.5 min)

### Was it really finished?

**ADA:** So wait until thirty days after the last job, and go back to those fifty-two. Then ask one more thing. Did the fault come back within thirty days?

Of the fifty-two jobs closed in the last tenth, nine came back. That's about seventeen per cent.

Of the three hundred and thirty-five that were closed earlier, seventeen came back. That's about five per cent. So the rate is more than three times as high near the limit.

If both rates were about the same, the jump would probably show good supervision. Here, the next step is a sample.

But don't treat this as proof. Hard jobs take longer, and hard jobs may also come back more often. Compare jobs with the same problem type. And visit ten of the fifty-two. An inspection on site answers what a query can't.

### Run it on a copy

**ADA:** The query for this is in the article. Work on a copy of the data, never on the live system.

Run it for each priority as well. A mix of short and long targets can hide a jump, or create one.

And look at an old month, from before the target existed, or before it carried money. If the jump wasn't there, the target probably brought it.

We tested the queries on two small databases, with invented rows. We didn't run them on Maximo, MRI Evolution or another live system.

## Part 4 (286 words, about 1.9 min)

### The caller who waited all day

**ADA:** Here's the second pattern. A leak is logged at ten past eight in the morning. At five to three in the afternoon, the job is cancelled. At two minutes past three, there's a new job. Same place, same problem.

The caller has waited since ten past eight. The report starts at two minutes past three.

A second query finds these pairs. It looks for a cancelled job, and a new one for the same place and problem, later on the same day.

It may be a new clock for an old job. Or the first entry may have been wrong, and somebody corrected it honestly. It could even be two real faults. So read the notes of both jobs. And the query misses a job that's logged again the next morning, so extend it by a day if you suspect that.

For the rule itself, decide that a replacement job keeps the first call time.

### Three smaller signs

**ADA:** Three more checks don't need difficult SQL.

Many jobs closed in one minute. Ten or more at one site is a list, not ten decisions. Maybe somebody closed them without a check. Or maybe an office user is typing the paper sheets for everybody.

Finish times that were typed hours later. For this check, your system must store both times, the finish and the entry, so look at that first. If the gap is hours, the finish time is a memory. The cause may be simple, such as no signal in the plant room.

And priorities that were lowered in the last tenth of the time. Each one needs a reason, and an approver.

Do you see what these signs have in common? Every one of them has an innocent explanation.

## Part 5 (278 words, about 1.9 min)

### Before the first run

**ADA:** That's why this part of the film matters most. These checks can show the work of one person.

So speak to the people responsible for personnel and for data protection, before the first run. Tell the teams what you check, and why.

Group the results by process or by site, not by name. A site with one engineer is still one person, so join small sites together.

And don't use the results for discipline or pay. A pattern alone is not evidence against anybody.

The rules differ by country. In the UK, the Information Commission, the data protection regulator, publishes guidance on monitoring workers. It took over from the Information Commissioner's Office on the thirtieth of September 2026.

### A question, not a charge

**ADA:** Then think about how you ask. If your first question sounds like a charge, the pattern will move to a place where you don't look.

**CHALLENGER:** "Why did you close these jobs?" Isn't that a fair question?

**ADA:** It's fair, and it closes the conversation. Try this one. "What usually happens to a job in its last few hours?" Now somebody can tell you about the part that never arrives before Thursday.

Go in this order. Check a second month. Read ten jobs in full. Ask what's difficult at that point. Visit a sample. Then change the measure or the rule, and run the check again after two months.

If a client runs the checks, share the queries with the provider before the first result, and leave out names and user codes. If the provider runs them, show the client the result and the correction together. A problem that you report yourself is easier to discuss than one that somebody else finds.

## Part 6 (193 words, about 1.3 min)

### Repair the measure

**ADA:** Most helping of the numbers starts with a reasonable thought. The job is nearly done. The part arrives tomorrow. The miss wasn't our fault.

So repair the measure first. A figure that's easy to help has a weak point. Close it, and most of the strange patterns lose their purpose.

Pair every speed figure with a quality figure. Speed alone rewards a quick closure. Put the return rate beside it, and you reward a repair. If one rises while the other falls, that's your signal.

Ask for proof at closure, a photo or a named contact. If it's a photo, keep people and private papers out of the picture. And list the cancelled jobs with their reasons, so that they don't disappear.

### Allow an honest miss

**ADA:** Then do something that feels strange. Allow a miss.

If the only safe answer is "met", you'll receive "met". Every month, whatever happened. So record a reason for each miss, and review the reasons together. A team that can write "part arrived late" doesn't need to invent a finish time.

And please don't add ten more measures. Each new one brings its own weak point, and nobody can watch them all.

## Part 7 (150 words, about 1.0 min)

### One hour

**ADA:** Tomorrow, speak to the people for personnel and data protection. Show them this idea, and agree how you'll group the results.

When they agree, begin with the first query and one old month. How many jobs ended in the last tenth of their time? How many ended just before that, and just after?

If the counts fall smoothly through the limit, you have good news to share. Your figure describes the work. If they jump, you know which ten jobs to read first.

After that, one hour, four times a year, is a good habit.

### Close

**ADA:** When a number looks too good, be curious before you're suspicious.

Both queries, the five patterns and the quarterly checklist are in the article on the SCAITECHS website.

**NARRATION:** Thanks for being here. The team, jobs and figures were invented. Test the queries on your own release, on a copy, before you show anyone a result.
