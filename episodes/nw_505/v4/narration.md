# Mobilisation and Demobilisation Without Leaving Workflows Behind: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CAFM = "CAF M". Read at about 150 words a minute.

Spoken words: 1619. Estimated runtime at 150 wpm: 10:48 plus a 20 s end card.

## Part 1 (111 words, about 0.7 min)

### Hook

**NARRATION:** A contract ends on Friday, and on Monday a former approver receives eleven reminders from it.

The team had disabled all six workflows. They'd counted to zero. And still, something was sending emails.

**ADA:** I'm Ada, an AI-generated presenter.

That team is invented, and we'll find their mistake later. But a forgotten workflow isn't only untidy. It can send emails about a closed service. It can create jobs that nobody will do. It can change records that belong to somebody else.

You'll learn how to list your workflows on the first day, how to switch them off in a safe order, and what evidence to keep. In Maximo, and in MRI Evolution.

## Part 2 (205 words, about 1.4 min)

### Plan the exit during the start

**ADA:** The idea is simple. Plan the exit while you plan the start.

Tag each workflow, each schedule and each email template with its contract, its owner and its end date. At the end, begin with the parts that create work, and leave the approvals until last. Then count to zero, and keep the evidence, not the workflow.

### Whose system is it?

**ADA:** Before the first list, ask one question. Who owns the system?

There are three situations. In the first, it's the provider's system, and other contracts share it. The danger is that you break a workflow that somebody else still needs.

In the second, it's the customer's own system. The workflows stay, so there's little to switch off. The work is to move roles, groups and mailboxes to the new team on the agreed day. The danger is an approval that still points to a person who's left.

In the third, the system ends with the contract. Then the danger is that the history is lost before anybody exports it.

And read the exit clauses early. One older model schedule from the United Kingdom government asks the supplier for an exit plan within three months of the start. Your contract may say something else. But the idea is sound.

## Part 3 (231 words, about 1.5 min)

### The birth list

**ADA:** Now make a birth list. That's one row for each thing you add for the contract. Fill it in while you build, because afterwards nobody remembers.

Each row carries the contract tag, and says what the item is, and what it does. Is it shared, or is it your own? Shared items must not be switched off. Who's the owner, and who's the deputy? What starts it: a save, a schedule or a person?

Then come the end date, an earlier review date, and the evidence you'll want to keep. The article has the full table, with an example.

**CHALLENGER:** We have six workflows. Do we really need a list for six workflows?

**ADA:** Yes, because it's never only the workflows. Escalations arrive with a contract too. So do schedules, roles, person groups, email templates, saved queries, scripts and interface routes. Those are the things that people forget.

Before you build anything new, check whether a template already exists. And keep contract rules as rows in a table, not as copies of a workflow. Then, at the exit, you end a row and not a workflow.

One tip for Maximo. IBM's notes on Migration Manager, for Maximo seven point six point one, say that an action which starts a workflow needs that workflow active in the target system. So move and activate the workflow first, and move the action afterwards. Plan two deployments.

## Part 4 (157 words, about 1.0 min)

### Open work on the last day

**ADA:** On the last day, some records are still in the middle of an approval. You have three ways to end them, and you can choose a different one for each process.

You can let them finish. That suits invoices, quotes and final accounts. The history stays complete, but you need approvers after the last day.

You can hand them over. That suits open repairs and safety work. The new team sees the work at once. But the approval starts again, and names must be mapped.

Or you can stop and record. That's for old requests that nobody needs. It's quick, but the record loses its place, and each one needs a reason.

### A warning first

**ADA:** Here's a warning, before we switch anything off. Never stop safety work to reach zero.

Open statutory inspections and dangerous defects need a named person on the receiving side. That person confirms them in writing. And a competent person decides what's safe to leave open.

## Part 5 (251 words, about 1.7 min)

### Five layers

**ADA:** Most trouble comes from the order. If approvals stop first, the final invoices have no route. If schedules stop last, the system creates new jobs for a contract that's ended.

So switch off in five layers. Rehearse it in a copy of the system first. But before you start, switch off the copy's emails and interfaces, or real people will get test messages. And write down how to switch each layer on again.

First, the schedules that create work. Look for jobs with a date after the end, and agree with both sides who'll do them.

Second, the automatic starts. New records for this contract should no longer enter the workflow. Only final invoices still may, because many arrive after the last day.

Third, reminders and escalations, but only when the work they watch has finished or moved.

Fourth, the approvals. Keep the route for final invoices until the accounts close.

Then test what users can still do. Without the workflow, someone may be able to approve a record simply by changing its status.

And fifth, emails, roles and interfaces. They go last, because the earlier layers use them.

The article shows this as an illustrative plan of twelve weeks. The last day of service is the end of week eight, and the final invoice approvals stay until week twelve.

**CHALLENGER:** Why not switch everything off on the last evening, and delete it?

**ADA:** Because the final invoices would have no route, and you need the evidence. And in Maximo, IBM's guide says that a workflow which has been used can't simply be deleted anyway.

## Part 6 (249 words, about 1.7 min)

### In Maximo

**ADA:** So let's look at Maximo. These facts come from IBM's guide for Maximo seven point six. Confirm them on your own release.

There are two switches. Active means that the process can route new records. Enabled means that it's validated, and locked for use.

When you disable a process, new records stop, and the records already inside aren't affected. But the same instructions also ask you to stop any active instances first. That means taking those records out of the process. So take the careful way. Deactivate first, let the open records finish, and disable last.

And be careful with a subprocess. The guide isn't consistent about it. Before you touch one, check which other processes call it, and test.

### In MRI Evolution

**ADA:** For MRI Evolution, the public listing says that administrators can add and edit workflows without programming. It doesn't describe how to retire one. So ask the supplier three things. How do we stop a workflow for one contract only? What happens to waiting records? And can we export the definition?

If the whole hosted service ends, watch the calendar. The copy of the listing that we read was saved on the twenty-third of December 2026. It describes two steps. The first shutdown happens on the agreed date. The permanent removal, which includes the backups, follows one month later, or earlier if the customer asks. Your own contract may set other dates, so check it.

But don't count on that month. The servers are switched off from the first shutdown. Export your data, and test the files, before that day.

## Part 7 (267 words, about 1.8 min)

### Count to zero

**ADA:** "We switched it off" is a statement. A count is evidence.

The article has a small, read-only query for Maximo. It counts the processes that are still active, and the records still inside them, for one contract tag. It hasn't been run, so check the table and column names first, and use a reporting copy.

**CHALLENGER:** And if it says zero, we're finished?

**ADA:** Not yet. Zero is also the answer when the tag is misspelt. So run it once before the switch-off, and compare the numbers with the birth list. Shared processes don't carry the tag, so count their open records in the application, by site or contract. And the query doesn't cover escalations. For MRI Evolution, use the screens, the grid exports and the supplier.

That's what caught our invented team. The eleven reminders came from an escalation with no contract tag in its name. A search by tag found nothing. They found it when they searched the conditions by site.

So repeat the count after one week, and again after one month. If a safety item or a final invoice must stay open, don't force the zero. List it, with a receiver and an end date, and sign the list.

### Keep the evidence

**ADA:** Years later, someone may ask who approved a cost. They'll need the decision, and the rule that applied on that day.

So keep the last definition of each workflow, the approvals, the limits with their dates, your counts, and the signed list of open work.

Approvals contain names, so they're personal data. Agree in writing who keeps the pack, for how long, and who deletes it.

## Part 8 (148 words, about 1.0 min)

### What to do tomorrow

**ADA:** What can you do tomorrow? Take one contract, and open a spreadsheet. Write one row for each workflow, and then one for each escalation, schedule and email template. Add an owner, a deputy and an end date.

AI can help you compare that list with an export, and show what's missing. But never give it caller details or live access, and it must not switch anything off. A person decides, and signs.

### Close

**ADA:** Give every workflow an end date on its first day, and the last day becomes much quieter.

The article on the SCAITECHS website has the birth list, the twelve-week plan, the query, and a checklist to use before both sides sign.

**NARRATION:** Thanks for watching. The team, the contract and the figures were invented. This is general information, not legal or safety advice. Test every step outside production, on your own release, before you switch anything off.
