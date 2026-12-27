# Keep Workflows Healthy: Change Requests, Owners, Monthly Review and AI Help: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CAFM = "CAF M". Read at about 150 words a minute.

Spoken words: 1533. Estimated runtime at 150 wpm: 10:13 plus a 20 s end card.

## Part 1 (90 words, about 0.6 min)

### Hook

**NARRATION:** You clean up your workflows, and within months the pile has grown back.

Nobody did anything wrong. Somebody needed one more approval. Somebody else copied one for a new contract. And anyone could add one more.

**ADA:** I'm Ada, an AI-generated presenter.

Today you'll get a light routine for Maximo and MRI Evolution. There's one door for every change, a business owner for every workflow, and one hour a month for the few that look unhealthy.

And we'll see where AI can help, and where it must keep its hands off.

## Part 2 (237 words, about 1.6 min)

### How much control?

**ADA:** How strict should you be? Too little control brings the copies back. Too much control sends people around it.

With no rules, changes are fast, but nobody knows what changed. That's only for a trial system. A full change board gives you strong evidence, and it keeps duties apart. But it's slow for small changes. It fits money, safety and regulated work.

The light routine sits between them, and it suits most support teams. You can also combine them. Use the routine for most changes, and the board only for the large ones.

If you don't have a list of your workflows yet, make that first. A routine without a list has nothing to look at.

### Ask for the need

**ADA:** Now, the door. Somebody writes, "Please copy the approval workflow for the new contract." That's a solution. The need may be only a different limit.

So your request form has five short questions. What happens today, and what should happen? Who needs it, and by when? What goes wrong if we do nothing? Which contracts, sites or work types is it for? And when does the need end?

That last question prevents most of the future clean-up.

Then look for the smallest answer. Does a setting solve it? Or a new row in a rules table? Or a new version of a template? Only then, build something new.

And one person shouldn't ask for a change, build it and approve it.

## Part 3 (175 words, about 1.2 min)

### Small, medium, large

**CHALLENGER:** So a corrected word in an email needs a form, a meeting and three signatures?

**ADA:** No. Size the change first.

A corrected email text for one workflow is small. The workflow owner approves it, and you test one normal case and one email.

A new limit, a new approver group, a new reminder or a new contract row is medium. The owner and the administrator approve it. You test the limit, a rejection, an absence and one old case.

A new step, a new route or a link to another system is large. Then the owner and the administrator approve it, together with finance or safety. You run the full test set, and you rehearse the way back.

And sometimes a workflow blocks urgent work. Then the person on duty approves the change, and tests one case now. The full set comes after, and somebody reviews the change within two days.

But be careful with limits on money. They look like small data changes. Treat them as medium, because a wrong value can approve invoices silently.

## Part 4 (222 words, about 1.5 min)

### What else does it touch?

**ADA:** Before you approve, look at five sides of the workflow.

The data: which fields and statuses does it change? The callers: which other workflows, scripts and schedules start it? The people: roles, groups and deputies. The outside: interfaces, reports and mobile devices. And the records in flight, which are inside it right now.

The silent risk is a shared part. A role, an email template or a script can serve ten workflows. A small edit there changes all ten, and no workflow shows a new version.

### Two facts for Maximo, one question for MRI

**ADA:** IBM's guide for Maximo seven point six gives us two facts.

First, a changed subprocess doesn't reach the main process by itself. You have to synchronise the main process with the new revision.

Second, when you activate a new revision, the old one becomes inactive. IBM says it isn't disabled, because records may still be inside. But another part of the same guide says that enabling a new revision disables the old one. So test this on your release.

In MRI Evolution, the public listing says that administrators can add and edit workflows without programming. That's comfortable, and it's also why you need a rule about who may do it.

We found no public description of a version history for workflow definitions. So ask MRI. And until you know, keep your own copy of each version.

## Part 5 (170 words, about 1.1 min)

### One test set, again and again

**ADA:** Don't write new tests for each change. Keep one set for each pattern, and repeat it.

But before the first case, block the emails. In the test system, send all messages to one test mailbox. Otherwise your test can reach real people. That mailbox is also a test result, because you can count the messages.

Then run the normal case. Try a value exactly on the limit, because "over" and "from" are easy to confuse. Reject a record, and see if it returns with a reason. Make the approver absent, and see if a deputy receives it.

Try a role that finds nobody. The record mustn't disappear. Change two hundred records together, and watch for a storm of emails. Send in a record from another contract, which shouldn't be caught. And check that an old record, already inside, still finishes.

Compare the result with the old version, not only with the request. Store it with the change request and the new definition. And write the way back before the release.

## Part 6 (234 words, about 1.6 min)

### The monthly hour

**ADA:** Now the monthly hour. A review of every workflow is dull, and soon nobody comes. So look only at those that cross a line.

Spend ten minutes on changes without a request. Then fifteen on workflows that crossed a line. Ten on missing owners and end dates that have passed. Fifteen on possible duplicates. And the last ten on decisions, names and dates.

Here's an invented review of sixty workflows. Forty-one needed no attention. Eight hadn't started in twelve months. Five were possible duplicates, and four had no active owner. Two had changed without a request. So the meeting discussed nineteen workflows, not sixty.

**CHALLENGER:** Eight that nobody used for a year? I'd delete those today.

**ADA:** Please don't. A silent workflow may protect you against a rare emergency. "Not started" is a question, not a verdict. Ask the owner, and retire it only if the owner agrees. Then announce it, switch it off, and wait. Remove it only if the product allows it, and the evidence is safe.

To find changes without a request, save the list of workflows each month, with the version and the change date. Then compare two lists. Add the shared roles, email templates and scripts, because their changes don't show in a workflow version.

The article has six numbers for your dashboard, and says when to look closer. Those lines are suggestions. Set your own after two months of numbers.

## Part 7 (245 words, about 1.6 min)

### Where AI helps

**ADA:** Comparing long definitions is tiring work, and here AI can help. But first, protect the data. Use only a tool that your organisation has approved. Check your customer contracts too, because they can forbid it. And remove the names of people, customers and sites.

On the seventh of September 2026, the United Kingdom's National Cyber Security Centre warned about AI tools that the organisation hasn't approved. Data sent to consumer services may be stored, or used to improve the service.

Then write one card for each workflow, as text. The trigger, the conditions, the steps, the roles, the emails and the statuses.

Compare the exact text without AI first. The article shows a free command for that, which we haven't run. Then ask AI about the meaning. It must quote the line that supports each answer, or write "not stated". And tell it not to recommend a merge.

**CHALLENGER:** If two workflows are the same, why shouldn't it say so?

**ADA:** Because it sees only the card. An invented team had two approval workflows with the same steps and the same roles. AI suggested that they were the same, and an administrator wanted to retire one.

But one of them also stopped any job that had no safety permit. That rule was in a script, and the card didn't say so. The owner refused the merge.

So AI may list differences, suggest pairs and draft tests. A person checks them in the live system, decides, and signs.

## Part 8 (160 words, about 1.1 min)

### What to do tomorrow

**ADA:** What can you do tomorrow? A spreadsheet and a calendar entry are enough to start.

Name an owner for each workflow, and make sure that person has agreed. Put the five questions on one form. Save your first monthly list. And put twelve review dates in the calendar.

The largest cost is the hour of the owners. Protect it. Send the numbers two days before the meeting.

And don't change workflows in the last three days before a contract start or a month-end.

### Close

**ADA:** One door, one owner, one hour a month. That's how a clean list stays clean.

The article on the SCAITECHS website has the table of change sizes, the test set, the six numbers, the prompt for AI, and what the tools cost, as read on the twenty-sixth of December 2026.

**NARRATION:** Thanks for watching. The teams and figures were invented. This is general information, so check it on your own release. And test every change outside production first.
