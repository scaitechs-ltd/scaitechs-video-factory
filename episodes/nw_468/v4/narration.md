# Write the Way Back First: Rollback Plans for CAFM and EAM Changes: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; priorities P1 to P3 are written out as words. Read at about 150 words a minute.

Spoken words: 1482. Estimated runtime at 150 wpm: 9:53 plus a 20 s end card.

## Part 1 (109 words, about 0.7 min)

### Hook

**NARRATION:** A change goes live at six in the evening. At noon the next day, somebody finds a serious fault. The release plan has one line for this moment. "Restore the database backup."

But since last night, the helpdesk has logged a hundred and forty calls. A restore would remove every one of them.

**MEI:** I'm Mei, an AI-generated presenter.

Today is about the way back, for ordinary changes in a facilities or asset management system. You'll learn which changes you can undo, how to calculate the last moment to turn back, and how to reverse a data correction without losing the work done since. The teams and figures are invented.

## Part 2 (271 words, about 1.8 min)

### Three questions, not one sentence

**MEI:** Let's stay with that restore for a moment. Technicians have closed jobs. Orders have left for suppliers. The restore takes all of that out of the system. But it doesn't call back a single order.

So a rollback plan has to answer three questions for each change. How do we go back? Until when is it possible? And what do we lose?

This is about regular changes. Moving to a new system, or to a new main version, needs its own plan.

### Each change has its own way back

**MEI:** For a setting, you put the old value back. It gets difficult when new records already use the new value.

For a workflow or a form, you activate the previous version. But some records may be waiting inside the new one.

A report is easy. You publish the previous file. Still, somebody may have used the wrong number already.

For an interface, you switch back to the old one. But messages that were sent stay sent.

And a data correction is reversed from a saved list. That's the hardest one, so we'll come back to it.

There are two lessons here. First, the old version must exist somewhere. Save the setting, the workflow and the report before you replace them. Even a screenshot is better than a memory.

Second, the way back gets harder with every hour of use. At some moment, it closes. After that, you repair and go forward.

And check your own product. Some systems won't let you delete a list value that a record uses. Some supplier updates can't be removed at all. Ask the supplier in writing, before the release and not during it.

## Part 3 (267 words, about 1.8 min)

### Work from the end

**MEI:** So when does the way back close on the evening itself? You can calculate it, if you start at the end.

Our invented window runs from six until ten in the evening. That's two hundred and forty minutes.

Going back takes sixty minutes. Checking that the old state works takes thirty. The team keeps fifteen in reserve. Together, that's a hundred and five minutes.

Count a hundred and five minutes back from ten o'clock, and you arrive at a quarter past eight. That's the last moment to turn back.

The installation takes forty-five minutes, and the checks take forty. So at twenty-five past seven, the team knows if something is wrong. It then has fifty minutes to understand the problem.

**CHALLENGER:** And if they've nearly found it at a quarter past eight?

**MEI:** Then they go back. "Nearly" isn't a known cause. At eight in the evening, tired people always want ten more minutes. That's why the time is in the plan, together with the name of the person who decides.

And measure the sixty minutes in your test system. A way back that nobody has tried is only a hope.

### Agree the reasons in daylight

**MEI:** If you discuss the reasons at night, the loudest voice wins. So agree them before.

Go back when a daily task is blocked for a whole role. Go back when data is being saved wrongly. And go back when the last moment comes and nobody knows the cause.

Repair and go forward when there's a workaround. Or when the cause is known, and the repair is small and tested. Or when hours of new work would be lost.

## Part 4 (278 words, about 1.9 min)

### The quiet fault

**MEI:** Of all those reasons, wrong data is the strongest. A blocked screen makes people angry, but at least they notice it. A wrong date or a wrong price is saved quietly, thousands of times.

Sometimes there's a third way. Switch off only the new part. A new form that only one role can see is easy to hide again. And if you release a risky change to one site or one team first, the way back stays small.

### Save the old values first

**MEI:** Now the data correction. There's no "previous version" button for data. So the method is this. Save the old values first, and reverse only what nobody has touched since.

One warning before we start. Many suppliers don't support direct changes to the tables of their product. The application checks rules, writes history, and informs other parts. So use the import tool or the interface of the product, if there is one. Ask the supplier before you run any update, and try it on a copy first.

Here's our example. Open lift jobs with priority three, or with no priority, must become priority two.

Step one, save a list, with the old and the new value for each job. Step two, change only the jobs on that list.

Why the list, and not the same search again? Because a new job can arrive between the two steps. It isn't on the list, so it isn't touched.

One small gap stays open. If somebody changes a listed job at exactly that moment, step two overwrites it. So run both steps directly one after the other, at a quiet time. Then compare the number of changed rows with the number on the list.

## Part 5 (299 words, about 2.0 min)

### The next day

**MEI:** The next day, the business wants the old values back. Please don't reverse the whole list. First, ask what has happened to each job.

In our small test, the change touched four jobs. In the afternoon, an operator raised one of them to priority one. And a new lift job arrived, with priority two.

So we count. Three jobs still have our value. Those are safe to undo. One job has changed since. That one goes to a person.

Then we reverse the three. They get their own old values back, including the job that had been empty. The priority one job and the new job are left alone.

**CHALLENGER:** Why not just set every open lift job back to priority three? It's one line.

**MEI:** It is one line, and it would have damaged four records. The job that somebody raised to priority one. The new job. An older job that was already priority one before we came. And the job that had no priority at all.

### The weak point

**MEI:** The guard isn't perfect. Suppose somebody changed a job to priority one, and then back to two. It looks untouched. If that matters to you, compare the date of the last change as well, if your system keeps one.

There's a technical point too. In some databases, creating a table also commits the open transaction, so your earlier work is already final. Read the manual of your own database. The safe order is always the same: create the list before you start to change data.

Keep the list for as long as someone may ask what happened. Then delete it, especially if it holds personal data.

And a word about our test. We ran the SQL on two small databases, with invented data. It didn't run on a facilities or asset management product.

## Part 6 (121 words, about 0.8 min)

### Tell people what happens to their work

**MEI:** Now to the people who use the system.

A good release note tells each role what's new, what to do differently, and what's known to be wrong. Add two lines that most notes forget. Until when can this be undone? And what happens then to the work done in the meantime?

For our lift jobs, it could say this. "We decide by Friday at noon. If we go back, your calls and jobs stay. Only the priority returns to the old value."

Keep the note on one screen, and put the role first. People read the line that starts with their own job. And when the decision time is over, send a second message, so everybody knows that the change stays.

## Part 7 (137 words, about 0.9 min)

### One small rehearsal

**MEI:** Here's something you can do tomorrow. Open the plan for your next release, and find the line about rollback. If it only says "restore the backup", choose one change from that release and write its real way back. How, until when, and what's lost.

You don't need a full rehearsal for every small release. But for each kind of change, somebody should have gone back once, in the test system, with a clock.

### Close

**MEI:** Going back isn't a failure. Going back without a plan often is.

The article on the SCAITECHS website has the tested SQL, the timeline, and a page that you can add to every release plan.

**NARRATION:** Thanks for watching. The teams, jobs and figures were invented. Try each way back on your own release, in a test system, before the evening when you need it.
