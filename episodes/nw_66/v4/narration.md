# Allow, Stop or Check: Using Another Database in MRI Evolution Workflows: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL SERVER read as words ("sequel server"); MRI = "M R I"; FSI = "F S I"; ICO = "I C O"; CSV = "C S V"; VAT = "V A T"; HR = "H R"; NHS = "N H S". Read at about 150 words a minute.

Spoken words: 1466. Estimated runtime at 150 wpm: 9:46 plus a 20 s end card.

## Part 1 (109 words, about 0.7 min)

### Hook

**NARRATION:** Imagine a lookup that takes four tenths of a second. You'd never notice it. Now save nine hundred tasks at once, and let each one wait that long for another database. If they run one after the other, you've built a six-minute queue.

And that's on a day when the other database is working.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll see four ways to bring an outside fact into a workflow, why the answer should never be just yes or no, and how to keep jobs moving when the other system goes for a lie down.

## Part 2 (268 words, about 1.8 min)

### A fact it doesn't own

**MARK:** A workflow is a set of automatic steps. In MRI Evolution, the facilities management system, the engine is sold as Workflow Pro.

Say an urgent job arrives. The workflow should assign the usual supplier, but only if that supplier's insurance is still valid.

The insurance date isn't in MRI Evolution. It lives in a compliance database that belongs to another team.

The tempting answer is a direct look into that database. It works in the demo. Then the other server restarts at lunchtime. Or its owner renames a column. Jobs stop, and the helpdesk has no idea why.

So before any technology, answer five questions. Who owns the fact? How old may it be? Do both systems use the same key for the same supplier? What happens when there's no answer? And which columns do you really need?

You can put the result in one sentence. The date may be two hours old, and without an answer, a person decides. That's a complete design rule.

### What the public pages say

**MARK:** Now, what does the product offer? The user guide has a screen called Data Connections, for third-party databases. It says that MRI and your administrator would usually set them up together.

But that page doesn't say that a workflow step can use one. And in December 2026, we found no public page on the workflow designer.

So ask MRI, for your release. Can a step run a query, or call a web service? With which account? Is there a time limit, and what happens after it?

The good news is that the design here works with any answer. Only the last step changes.

## Part 3 (248 words, about 1.7 min)

### Four ways in

**MARK:** There are four ways to bring the fact in.

A local copy, refreshed on a schedule. A field on the record itself, filled by an interface. A web service call, at the moment of the decision. Or a direct query to the other database.

The first two give you a fact that's a little old. But when the other system stops, your work continues.

The last two give you a current fact. But when the other system stops, your step waits, or it fails.

Start with the copy or the field. An insurance date changes once a day at most. Asking for it live, nine hundred times, is like phoning the bakery before every slice of toast.

Keep the service call for facts that must be current, such as free stock. Give it a short time limit and a plan for silence.

The direct query comes last, even if a Data Connection makes it possible. It joins two systems at their weakest point.

**CHALLENGER:** Our databases are all in Azure. Surely one can just query the other?

**MARK:** It depends which service you have. Microsoft's documentation says that Azure SQL Database has no linked servers, the usual bridge from one server to another. It has elastic query instead, which only reads, and was still a preview when we checked on the twenty-second of December 2026.

Azure SQL Managed Instance does have linked servers, but not to every kind of database. For one lookup, a local copy avoids the whole discussion.

## Part 4 (197 words, about 1.3 min)

### A small bridge

**MARK:** So let's build the copy. Put it in a companion database: a separate database next to the product, never inside it. The product stays as MRI delivered it, and an upgrade has nothing extra to break.

The owner of the insurance data gives you one view. A view is a window onto the data: here, a supplier key and a date. No contact names. You don't need them, so don't collect them.

That view is also a contract. The owner can rebuild everything behind it, as long as the window stays the same.

Now the copy job. Here's an awkward truth: a job can finish without an error, and still bring three rows instead of nine hundred.

So the new data lands in a waiting room first. Is it empty? Are there duplicate keys? Is it much smaller than last time? The script in the article rejects a file with fewer than eighty per cent of the previous rows. That limit is only an example. Choose your own.

Only a good file replaces the trusted table. And the trusted table always knows the time of its last good refresh. Not the last attempt. The last good one.

## Part 5 (177 words, about 1.2 min)

### Three answers

**MARK:** Now the workflow asks its question. Most designs return two answers: valid, or not valid.

You need a third. We don't know.

The article's function says allow, stop or check. It works like this. Is the last good refresh recent enough? If not, check. Is the supplier in the data, with a date? If not, check. Has the insurance run out by the day of the work? Then stop. Otherwise, allow.

Notice the day of the work. Not today. A policy that ends on Thursday is fine on Wednesday, and no use at all for a job on Friday.

Every answer carries its reason and the time of the data. Save both on the task. Your future self will be grateful.

**CHALLENGER:** So an emergency has to wait because a file is late?

**MARK:** Not unless somebody decided that. For a routine job, check may well mean wait for a person. In an emergency, waiting can be more dangerous than the missing date. A competent person in the business writes that rule. Not the developer, and not at midnight.

## Part 6 (158 words, about 1.1 min)

### One busy hour, one normal day

**MARK:** Let's do the sums, with an invented organisation and invented figures.

A bulk update saves nine hundred tasks, and a workflow starts for each. A direct query takes four tenths of a second. In total, three hundred and sixty seconds. That's our six minutes.

The local copy takes one hundredth of a second. In total, nine seconds.

Better still, look at why the workflow started. Only sixty of those nine hundred tasks had a new supplier. If it runs only when the supplier or the date changes, most of the work disappears.

Now a normal day in the same place. Four hundred decisions. Three hundred and seventy-two are allow. Eighteen are stop. Ten are check.

Ten questions for a person, in a whole day. That's acceptable.

Then one night the refresh fails. In the morning, all four hundred become check. It's loud, and it should be. But an alert must reach the owner before the first job does.

## Part 7 (142 words, about 0.9 min)

### The mistakes

**MARK:** What does the quiet version look like? Here's another invented story. A supplier with expired insurance received eleven jobs in one week. The nightly copy had been failing for nine days. The old rows still said valid, the workflow kept reading them, and nothing showed their age.

The cure was two things you've already heard. Check the time of the last good refresh. And send an alert the same morning.

Two more mistakes are worth a minute.

The first is doing things twice. If data comes in as events, the same event can arrive two times. Keep a small table of event numbers. If the number is already there, stop.

The second is the loop. System A updates system B. B updates A. They keep each other company all night. Give each fact one owner, and let updates flow in one direction.

## Part 8 (167 words, about 1.1 min)

### Tomorrow morning

**MARK:** Tomorrow morning, choose one workflow that uses a fact from another system. Just one.

Write the five answers on a page. Owner, age, key, failure, privacy. If nobody can say what happens when there's no answer, you've found your next job.

Then test the bad days in a test system. Switch off the other source. Send an empty file. Send half a file. Watch what the workflow does.

And check the account that reads the data. It should read one object, and change nothing.

### Close

**MARK:** A good workflow can say yes, and it can say no. A safe one can also say, I don't know, please ask a person. Quite a few meetings could use the same function.

The article on the SCAITECHS website has the SQL SERVER script and the checklist. The decision logic was tested, but not the whole script on a server, so start in an empty test database.

**NARRATION:** Thanks for watching. Confirm with MRI what a workflow step can do in your own release.
