# Parent, Child and Follow-Up Work Orders in Maximo: Use Each One for the Right Job: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"); SQL = "sequel"; PM = "P M"; IBM = "I B M". Read at about 150 words a minute.

Spoken words: 1414. Estimated runtime at 150 wpm: 9:26 plus a 20 s end card.

## Part 1 (92 words, about 0.6 min)

### Hook

**NARRATION:** A team does sixty inspections in a month. Every one of them on time. The month-end report says seventy per cent.

Nobody was late, and the report isn't broken. Eighteen repairs were added with the wrong kind of link.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll get one question that tells you whether extra work is a child or a follow-up, what each choice does to your status and your costs, and four traps to test before they find you.

## Part 2 (312 words, about 2.1 min)

### The question

**ADA:** A technician inspects a pump, and finds a worn coupling. The inspection is finished. But the coupling needs a part, and a second visit. How do you record the repair?

Ask this. Can the first job be finished without the new work?

If the answer is no, the new work is part of the job. Use a task, or a child work order.

If the answer is yes, it's a new job that you happened to find during the first one. Use a follow-up.

The inspection can be finished. So the repair is a follow-up.

Make it a child, and two different things share one fate. The inspection waits for the part. And the cost of the repair lands on the inspection.

This covers Maximo seven point six point one, and Manage in Maximo Application Suite nine. The rules come from IBM's documentation for seven point six and from IBM Support posts, so test them in your own version.

### The choices

**ADA:** Let's meet the family.

A task is a step in the same job. One asset, several steps. It can have its own status, dates and people, but no tasks of its own.

A child is a complete work order inside the job, with its own dates, people, tasks and failure report. Use it for a different asset, a different approval, or a different finish date. Its cost rolls up to the parent.

A follow-up is a new job with a link. Its cost stays separate.

And there's the asset list. Many assets on one work order, for the same small check. It's the lightest choice, but IBM Support warns that the costs are not split. Everything goes to one account. If each asset needs its own cost, use children.

You may also see related records. That's only a note between two records. It says "see also", and it has no effect on cost.

## Part 3 (114 words, about 0.8 min)

### What the link does

**ADA:** When you create a follow-up from a work order, Maximo writes the link on both sides. The first job knows its follow-up. The new job remembers where it came from.

IBM's documentation says the asset, the location and the general ledger account are copied. On IBM's community, users describe follow-ups that also carry the old description and classification.

So now you have two jobs called "Quarterly inspection". One of them is really a new coupling. Good luck to whoever plans the week.

Write a new description on every follow-up. "Replace coupling on pump twelve." It takes ten seconds. If your team forgets, an automation script can clear the field when the record is created.

## Part 4 (286 words, about 1.9 min)

### Sixty inspections, two stories

**ADA:** Now our month. The team and all the figures are invented.

Sixty inspections, all done on time. In eighteen of them, the technician finds a defect that needs a part, and adds the repair as a child.

The parts take three weeks. You can't honestly complete the parent while a child is still open. So eighteen inspections stay in progress, and the report shows forty-two out of sixty. Seventy per cent.

Now take the same month with follow-ups, and the report shows sixty out of sixty. And eighteen repairs, open, as separate jobs. The team did exactly the same work.

The money tells the same story. An inspection costs eighty, in any currency you like. A repair costs four hundred and fifty.

With children, the report adds eighteen repairs to the inspections. That's eight thousand one hundred, on top of four thousand eight hundred. Divide by sixty, and one inspection seems to cost two hundred and fifteen.

You can guess what happens next. Somebody asks why inspections are so expensive, and tries to make them shorter.

With follow-ups, an inspection costs eighty. And the repairs are shown as repairs.

Now the report says something worth saying. Cheap inspections found eighteen defects before they became failures.

**CHALLENGER:** So a follow-up makes the numbers look better. Isn't that hiding the problem?

**ADA:** It would be, if you used it that way. So here's the line you don't cross. A follow-up must not hide a danger.

If the asset isn't safe to run, tell the responsible person at once, before any record. Then write the result on the inspection. A competent person decides whether the asset can stay in service.

A new work order in a queue is not a warning.

## Part 5 (295 words, about 2.0 min)

### Status runs downhill

**ADA:** In a hierarchy, the status of the parent can pass to its children and tasks. On screen, the field is called Inherit Status Changes. It saves many clicks, and it causes most of the surprises.

Four traps.

A task added late can start as waiting for approval, in a job that's already running.

Applying a job plan can switch inheritance off on the tasks.

Closing the parent can overwrite a custom final status on a child.

And a parent may close while its tasks are still open.

Here's how the third one hurts. This case is invented. A route with forty stops creates forty children. Two assets are locked, so the technician marks both with a custom status, "skipped". Very correct.

Then the supervisor closes the parent. The change runs down to all the children. And the report shows forty out of forty, done.

Two assets that nobody inspected, and a perfect report. That's the most dangerous kind.

The team now tests inheritance before go-live. It keeps the reason in a separate field, and gives each skipped asset a follow-up.

**CHALLENGER:** Is that how it behaves in our version?

**ADA:** I can't tell you, and please don't believe anybody who says so without a test. Versions can behave differently. So close a parent with one open child, and look. Close a parent with one skipped child, and look. Add a task to a job in progress, and see who has to approve it.

Follow-ups avoid most of this, because each one lives in its own hierarchy. But ask your administrator whether an option in your system lets a follow-up change the status of the job it came from. If it's on, test a job with two follow-ups. The rules for that case are to confirm with IBM.

## Part 6 (131 words, about 0.9 min)

### Find the wrong links

**ADA:** Two read-only queries in the article find the wrong links in your own data. Run them on a reporting copy, and replace the work types with yours.

The first finds repairs that were added as children after the parent had started. Read each line, and ask our question. Could the parent have finished without it?

The second finds repairs with no link at all, raised within seven days of a planned visit to the same asset. Many of them belong to that visit, and nobody said so. Without the link, you can't show that your inspections find defects early. You did the good work, and lost the proof.

But don't correct old links in the database. A wrong parent can change costs and status. Agree the rule for new work first.

## Part 7 (184 words, about 1.2 min)

### Tomorrow morning

**ADA:** Tomorrow morning, write four questions on one page.

Is it a step on the same asset? Task.

Must it end before this job ends? Child.

Is it new work that can wait? Follow-up.

Is it the same quick check on many assets? Asset list.

Show that page in the next toolbox talk. Then make the right choice the easy one. On the mobile screen, put the follow-up action where the technician finishes the inspection. Check in your release whether the mobile app can create one from there.

And review the open follow-ups every week, with a priority and an owner. They keep the inspection clean, but they also create a queue. And queues get old very quietly.

### Close

**ADA:** If you keep one thing, keep the question. Can the first job be finished without the new work? If yes, let it finish.

The article on the SCAITECHS website has the comparison table, both queries, and the tests for your own statuses.

**NARRATION:** Thanks for watching. The teams and figures were invented. Test the status rules on your own release, and never let a queue replace a warning.
