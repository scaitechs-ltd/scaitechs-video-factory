# Update Cadence: Keeping Maximo Application Suite Current Without Surprises: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1370. Estimated runtime at 150 wpm: 9:08 plus a 20 s end card.

## Part 1 (94 words, about 0.6 min)

### Hook

**NARRATION:** Between January and the seventeenth of December 2026, IBM published twenty-one sets of updates for Maximo Application Suite. In March alone, there were four.

You don't have to install them all. But whichever one you do install, IBM doesn't support going back to an older one.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll leave with a rhythm your team can keep, a safe way to carry one version from test to production, and a calendar with next year's dates already in it.

## Part 2 (324 words, about 2.2 min)

### An offer, not an order

**ADA:** With Maximo seven point six, a fix pack was a project every year or two. You could plan it, dread it, and then forget it.

The suite works differently. IBM publishes a dated catalog. That's a fixed set of operators, the programs that install and update each part, and IBM has tested them together. The date is in the name: year, month, day.

IBM aims for one a month. In practice there are more, because urgent fixes don't wait. The twenty-one come from IBM's public source code. Its web page lists fewer.

So a catalog is an offer. You decide when it enters your cluster. What you shouldn't decide is "later", again and again. Each month you skip makes the next step bigger, and you test more changes at once.

Two words are worth keeping apart. An update moves the catalog. It brings security fixes and corrections. An upgrade moves the suite to a new release, such as nine point one to nine point two. That's a different project. Today is only about updates.

### One cluster, one date

**ADA:** Here's the part that catches people. The catalog belongs to the whole cluster, not to one environment.

When it changes, every copy of the suite in that cluster gets the fixes. MongoDB and the other parts that IBM updates move in the same run.

**CHALLENGER:** We keep test and production in one cluster. Can't we just update test first?

**ADA:** No. If they share a cluster, your test update is also your production update. Congratulations, you're already in production.

You need a separate test cluster. It gets the catalog first, and your regression tests run there. Those are the tests that check that yesterday's work still works. Then one decision: pass, or wait. If it passes, production gets exactly the same catalog. If it fails, production stays where it is.

Write the full catalog name in the change record. "The December update" isn't a version. December 2026 had two by the seventeenth.

## Part 3 (311 words, about 2.1 min)

### Leave it on automatic

**CHALLENGER:** Shouldn't we set the operators to manual approval, so that nothing moves without us?

**ADA:** It sounds safer, and in its catalog guide IBM strongly discourages it. One update touches many operators in many areas of the cluster.

A newer IBM guide does describe a manual mode. You choose it at installation, and then each step waits for a person, for two hours by default. But automatic is still the default. And you haven't lost control, because the dated catalog already decides when things change.

### Choose a rhythm

**ADA:** So how often? There are three sensible answers.

Every month gives you the smallest steps, and twelve rounds of testing a year. It suits a team with automated tests.

Every second month means six rounds. For many teams, that's a good balance.

Every quarter means four. The steps are larger, and when something breaks, there are more suspects.

There's also a limit that's easy to miss. IBM's command line tool supports a rolling window of about four months of catalogs. A quarterly rhythm fits inside it. Miss one quarter, and you're outside, looking for an older tool to match your older catalog.

Let's put numbers on it, with an invented team. By hand, one round costs six days. One to read and prepare, three to test, one for the two updates, one to fix and report. If the tests are automated, three days of testing become one, and the round costs four.

Every month with automation is forty-eight days a year. Every second month by hand is thirty-six. Every second month with automation is twenty-four.

Our team chooses six rounds, and spends part of its budget on automating its ten most important tests. Not all of them. Ten.

Then it agrees a separate rule for urgent security fixes, because those don't care about your rhythm. For example: read the notes within two working days, decide within five.

## Part 4 (147 words, about 1.0 min)

### Next year's dates

**ADA:** Now the pleasant surprise. IBM lists its planned dates in advance.

In December 2026, the list for 2027 has twelve. The first is the twenty-eighth of January. The next are the twenty-fifth of February and the twenty-fifth of March.

They're plans, not promises, and the content is still marked "to be decided". But all twelve fall on a Thursday, which makes a rhythm easy to build.

One example round takes twenty-eight days. The catalog appears on Thursday. You read the notes on Friday, and decide. The next week, you back up, and update the test cluster. Then you test for two weeks. In the fourth week, you approve the change, back up production, and update it. For the last two days, you watch closely.

If a production date lands on month-end, or in the middle of a shutdown, you want to know in January. Not that afternoon.

## Part 5 (206 words, about 1.4 min)

### The other clocks

**ADA:** The suite isn't the only thing with a clock. Here's another invented team.

They planned their October update for a Tuesday evening. On Monday, someone ran the check, and found OpenShift four point one seven. The new catalog needed four point one eight or later.

Nobody had made a technical mistake. The suite calendar was in one file, the OpenShift calendar was in another, and the two owners never spoke. The update waited three weeks, while they upgraded OpenShift first.

So put the clocks together. OpenShift comes first. As this film is made, in December 2026, the current catalogs list versions four point one eight to four point two two. And IBM's catalog page says that extended support for four point one eight ends on the twenty-fifth of February 2027. If that's your version, plan the move now, before the suite update.

Then DB2. Since the catalog of the twenty-fifth of June 2026, IBM's default inside the cluster is DB2 twelve. If you still run version eleven there, an update to such a catalog stops until you have a licence file. Better to learn that now than at nine in the evening.

Then certificates, which expire on fixed days. And the business itself: month-end, audits, shutdowns.

## Part 6 (129 words, about 0.9 min)

### The night itself

**ADA:** When the evening comes, do it the same way every time.

Check the OpenShift version, and check which catalog you're on. Take a backup, and make sure you've tested restoring one. There's no simple undo, so that backup is your safety net.

Then start the update. In interactive mode, IBM's tool shows what it found, and what it's about to change, before it starts. Save that summary with the change record. In production, give it the exact catalog name that passed your tests, not simply the newest one.

**CHALLENGER:** And when it says it's finished, are we finished?

**ADA:** Nearly. Sign in. Open a work order and save it. Run one report. Send one message through each critical interface. And check that the scheduled tasks ran, because those fail very quietly.

## Part 7 (159 words, about 1.1 min)

### Tomorrow morning

**ADA:** Tomorrow morning, find out three things. Which catalog you're on. Which OpenShift version you have. And whether test and production share a cluster. The first two take a read-only command each.

Then open a calendar, and put in the first two rounds of 2027, with a name beside each one. A date without a name is only a wish.

After that, add the other clocks, and invite their owners to one short review a month.

### Close

**ADA:** Twenty-one catalogs sounds like a lot of work. Six calm rounds, with the same steps and the same tests, is a routine. And routine is exactly what you want from an update.

The yearly calendar, with the twelve planned dates and room for your own quiet periods, is with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The teams were invented and the dates were checked in December 2026. IBM can move them, so look at its catalog page before you confirm yours.
