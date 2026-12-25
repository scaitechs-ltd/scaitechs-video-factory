# The Job Changed After the Call: Which SLA Target Applies Now?: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SLA = "S L A"; SQL = "sequel"; IT = "I T". Read at about 150 words a minute.

Spoken words: 1476. Estimated runtime at 150 wpm: 9:50 plus a 20 s end card.

## Part 1 (99 words, about 0.7 min)

### Hook

**NARRATION:** A caller reports a noisy boiler. It's logged as routine, with seventy-two hours to fix. After twenty-six hours, the boiler stops, and the building is cold. So the job becomes an emergency, with six hours to fix. Four hours later, it's repaired.

Did the job meet its target?

**MARK:** I'm Mark, an AI-generated presenter.

It's a simple question, and there are three answers. It depends on a rule that many contracts leave out.

You'll get six short rules for jobs that change after the call. They're our suggestions, not an industry standard. Your contract decides. And the examples are invented.

## Part 2 (272 words, about 1.8 min)

### One boiler, three due times

**MARK:** Let's count. The engineer finished thirty hours after the first call.

Say the old target stays. Then the job was due at hour seventy-two. Met, easily. The team even had forty-six more hours to restore the heating. In a cold building, that isn't a great comfort.

Now say the new target counts from the first call. Then it was due at hour six. So it was already twenty hours late before anybody knew it was urgent. That one asks for a time machine.

Or the new target counts from the change. Twenty-six plus six is thirty-two. Finished at thirty. Met, and for a sensible reason.

### Going up

**MARK:** So that's the first rule. When the priority goes up, the new target starts at the moment of the change. Nobody can react to an emergency before it exists.

But there's a trap. Take a routine job that has used seventy of its seventy-two hours. Somebody raises it to urgent, with twenty-four hours. Count from the change, and it's now due at hour ninety-four.

So the job became more urgent, and it gained twenty-two hours. Lovely, if you're the one who's late.

That's why the rule has a second half. The due time can only move earlier. In this case, it stays at seventy-two.

One thing is different: a wrong first priority. If the caller described an emergency, and the operator chose routine, that late start is part of the service. Record it as a triage error, and agree whether the target then counts from the first call.

And a danger to people never waits for this discussion. A competent person decides what to do at once.

## Part 3 (266 words, about 1.8 min)

### Going down

**MARK:** The second rule needs more care, because lowering a priority gives time away.

An urgent job has twenty-four hours. At hour twenty-three, somebody lowers it to routine, with seventy-two. The repair is finished at hour forty-nine.

If nobody approved the change, the old promise stands. The job missed its target by twenty-five hours.

If it was approved, count from the first call. Due at seventy-two, finished at forty-nine, met. It gets exactly the time that any routine job gets.

Don't count from the change. That would make it due at hour ninety-five, more than any routine job ever receives. You'd be paying a bonus for changing your mind late.

**CHALLENGER:** So who gets to approve it? The supervisor's sitting right there.

**MARK:** And the supervisor's team is the one that gains the time. So, no, not alone.

Ask for three things. A reason, from a short list. A name on the client's side, or a person that both sides have agreed. And a time that's before the old due time. If you lower the priority after the target has passed, you haven't repaired the miss. You've decorated it.

And tell the caller. Somebody who was promised today and gets Friday will ring again.

### Moving sideways

**MARK:** The third rule is short. If a job moves to another team, the clock continues.

The caller sees one fault. If every handover restarts the clock, a job that visits four teams looks better than a job that visits one.

You can still measure the hours in each team. Keep that figure inside the service. It explains a miss. It doesn't replace the contract result.

## Part 4 (284 words, about 1.9 min)

### The fault that comes back

**MARK:** Rule four. A job is closed after twenty of its twenty-four hours. Thirty hours later, the caller rings. The fault never went away.

Open a new job with a new clock, and you'll report two successes for one failure. That's quite an achievement.

So use the same job and the same clock. The thirty closed hours don't count, because the team believed the work was done. There are four hours left.

Fix it in three, and you've used twenty-three. Met. Fix it in five, and you've used twenty-five. Missed.

The reopening itself is still a failure, so count it in a figure of its own. Otherwise, a quick second visit hides a poor first one.

Two limits keep this workable. Set a window, for example fourteen days. After that, it's a new job. And check that it's really the same fault. The same asset and the same type of problem are a good first test, but a person confirms it.

### Split and cancelled

**MARK:** Rule five is about splitting. An engineer stops a leak, and the ceiling needs a plasterer. Ask one question. Does the caller still have the fault?

If water still comes in, all the parts belong to the first promise. If the leak has stopped, the first job is finished, and the ceiling is new work. Link the two jobs either way.

Rule six: cancelled jobs. They have no fix time, so they leave the percentage. That makes the cancel button the easiest way to lose a job that's about to be late.

So show them below the main figure. How many, why, and how many were already late. A cancelled job that was already late counts as missed, unless both sides agree the reason.

## Part 5 (257 words, about 1.7 min)

### Let a query do the sums

**MARK:** Now, you don't want to argue this case by case every month. The rules about priority can be one query, and it's in the article.

It needs one row for each priority that a job has had, with the hours on your service clock. First, it removes the lowerings that nobody approved, so they change nothing. Then it finds the right starting point. And at the end, it takes the earliest due time. So raising a job can never add hours.

We gave it six test jobs. The boiler is one of them. Due at thirty-two, fixed at thirty, met. The job that was raised at hour seventy stays due at seventy-two. It was fixed at eighty, so it's missed.

We ran it on two small databases, and compared it with a separate calculation on three thousand random jobs. All the due times agreed.

**CHALLENGER:** So I can load it into our live system tonight?

**MARK:** Please don't. We didn't run it on Maximo, MRI Evolution or any other live system. And it has limits that you should know.

It doesn't check whether a lowering came too late. You have to record that one as not approved.

A job that was raised and later lowered again needs a person. Counted from the first call, its new due time can be earlier than the old one. So list those, and agree them by hand.

Cancelled jobs show up as "not fixed yet", so they need their own list. And two changes at the same clock time need a sequence number.

## Part 6 (166 words, about 1.1 min)

### What does your system do?

**MARK:** Your software has an opinion about all this too. Each product behaves in its own way when a priority changes, and settings can alter it. ServiceNow, for example, documents a setting for a retroactive start. So don't assume. Test.

Make six test jobs. Raise one early. Raise one just before it's due. Lower one without approval. Move one between teams. Close one and reopen it. And cancel one that's late. After each step, write down the due time on the screen.

If the system disagrees with the contract, you have three choices. Change the setting, change the rule, or calculate the result in the report. The third is acceptable, but then the screen shows a different due time. Tell the people who plan their day from it.

### One line under the percentage

**MARK:** Even fair rules can hide a habit. So each month, add one line below the result. How many jobs were raised, lowered, reopened, split and cancelled. If that line suddenly grows, you'll want to know before your client does.

## Part 7 (132 words, about 0.9 min)

### Start with last month

**MARK:** Tomorrow, take last month's lowered jobs and reopened jobs. Only those. Apply the rules by hand, and compare the result with the figure you've already sent.

If nothing changes, enjoy the coffee. If something does, you know how urgent this is.

Then write the six rules on the same page as the targets, and have both sides sign it. Start on the first day of a reporting month.

### Close

**MARK:** The aim is modest. Two people look at the same changed job, and they reach the same answer.

The rules, the query and the six test jobs are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The jobs, hours and targets were invented. Your contract decides which rule applies, so test the due times on your own release before you report them.
