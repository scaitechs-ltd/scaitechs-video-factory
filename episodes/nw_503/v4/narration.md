# Too Many Workflows: Find the Unused, Forgotten and Duplicate Ones: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; IBM = "I B M"; CSV = "C S V"; XML = "X M L". Read at about 150 words a minute.

Spoken words: 1473. Estimated runtime at 150 wpm: 9:49 plus a 20 s end card.

## Part 1 (113 words, about 0.8 min)

### Hook

**NARRATION:** Fourteen workflows show no start for a whole year. So a team plans to remove them all in one evening. Four of them are still needed.

**ADA:** I'm Ada, an AI-generated presenter.

That team is invented, and we'll come back to it. Its list had only one column: the last start.

You'll learn how to make one list of your workflows, in Maximo and in MRI Evolution. You'll see why a live workflow can look dead. And you'll hear a safe way to switch off the rest.

We read our sources on the twenty-sixth of December 2026. The Maximo guide is for version seven point six, so check the behaviour in your own release.

## Part 2 (176 words, about 1.2 min)

### Six facts for each workflow

**ADA:** Don't start with a clean-up. Start with a list, one row for each workflow, and six facts in each row.

When did it last run? Are there records still open inside it? Who owns it? That must be a person, not a team name. Which contract is it for, or do all contracts use it? What errors does it have? And is there a near copy, with the same object and the same steps?

Then each row gets one decision. Keep, merge, ask, or retire.

And count more than the drawn processes. Reminders, scheduled jobs and scripts also move records and send emails. If you list only the diagrams, you miss the rules that nobody can see.

You can build the list from screens and exports, with read-only queries, with a report from the supplier, or in a workshop with users. Most teams need a mix. Screens are slow, and show few run dates. Queries are fast, but you need the rights. And people are good at finding owners, but they forget what runs at night.

## Part 3 (190 words, about 1.3 min)

### Three queries for Maximo

**ADA:** For Maximo, the article has three queries. They only read. But we didn't run them on a Maximo system, and most of the names in them aren't confirmed by a public IBM page. So check each name in the Database Configuration application first. And use a reporting copy, not production.

The first query helps with exactly that. It lists the columns of the workflow and escalation tables, so you can see what your system really has.

The second one lists every process, also the inactive ones. For each, it shows the number of revisions, the last start, and how many records are open inside.

The third one looks at the shape. It counts the steps of each type, in every process that's active or enabled. Put the result in a pivot table, and compare the newest revisions, because an old one can still be enabled. Two processes on the same object, with the same numbers, are candidates for a comparison.

**CHALLENGER:** Same object, same numbers. So they're duplicates, and one can go?

**ADA:** Not yet. The conditions inside can differ. The numbers only tell you which two to put side by side.

## Part 4 (267 words, about 1.8 min)

### Four ways to look dead

**ADA:** Now the traps. There are four ways in which a live workflow looks dead.

The first is the most dangerous: the subprocess. That's a small workflow that a main one calls. To insert one, IBM's guide asks for a process that's enabled, but not activated. So a list of active processes can leave it out. And somebody who reads "inactive" may remove a part that a main process needs.

The Workflow Designer shows which subprocesses belong to a main process. And the count of starts may not show those calls. So an empty date there proves nothing.

The second trap is the yearly rule. It waits for one date, for example a contract renewal.

The third is missing history. Old rows were archived, so the last start is gone.

And the fourth is logging that's switched off. An escalation in Maximo is a timed check with an action. A public article by Bruno Portaluri explains that it writes a row for each successful run only when an option is on. So no rows can mean that it never ran. Or it can mean that nobody asked for a record.

**CHALLENGER:** And if a workflow does run, but very rarely? Then surely nobody needs it?

**ADA:** Not necessarily. Look at how it starts. IBM's guide says that automatic start covers records that users create and save. Records that the product creates itself, such as preventive maintenance work, don't start a process this way. There are separate options for each organisation that can route them. So a low count can be a fault in the design, not a lack of need.

## Part 5 (187 words, about 1.2 min)

### MRI Evolution: screens and questions

**ADA:** In MRI Evolution, the way is different. We found no public page that describes the tables behind its workflows. So the article gives you no query, and please don't guess table names from a forum.

You have three public routes.

The first is the scheduled task templates. The user guide describes an Enabled box, a Last Run field that fills itself, a contract, and a tab with logs.

The second is the export of a grid, for example to a CSV file. Whether the list of workflows in your release has that button is still to confirm.

The third is your supplier. The article has six questions that you can send. Can we have a list of all workflows, with their state? The last run and the last failure of each one? Which ones have a contract code in a condition? How do we switch one off, and what happens to the records that wait inside?

And ask one more thing before you plan anything. MRI's public listing says that there's no sandbox or test environment for its programming interface. Ask what this means for your service.

## Part 6 (105 words, about 0.7 min)

### Keep, merge, ask or retire

**ADA:** Now you've got the facts, so decide.

Keep a workflow when it runs, has an owner, and is unique. Merge it when it runs, but a near copy exists. Ask when a fact is missing: no run is known, or no owner is known.

Retire it only when four checks pass. It didn't run in a full business cycle. No open record is inside. Nothing calls it. And the owner agreed, in writing.

**CHALLENGER:** What if nobody knows who the owner is?

**ADA:** Ask who would complain if it stopped. If nobody answers, name the manager of the process, and give that person a date to decide.

## Part 7 (178 words, about 1.2 min)

### Switch off first

**ADA:** Before you touch anything, two warnings. Don't switch off a subprocess while another process still calls it. And don't clean the history tables by hand to make the list shorter. A reply from the support account in IBM's community doesn't recommend that. It points to an archiving tool instead.

Now the order. First, save the definition. Then check for open records and callers. Get the owner's yes. Only then, switch it off. That step can still be undone.

After that, watch one full cycle. For a monthly rule, that's a month. For a yearly rule, it's a year. Then archive it.

In Maximo, there are two switches. IBM's guide says that disabling a process stops new records, and doesn't affect those inside. But its instructions also ask you to stop any active instances first. So deactivate first. Let the open records finish. And disable last.

The guide also says that a process which was enabled, activated or used by a record can't simply be deleted. So inactive, disabled and archived is normally the final state. And that's fine.

## Part 8 (138 words, about 0.9 min)

### The fourteen

**ADA:** Back to our invented team. It had sixty processes on its list, and fourteen without a start in a year.

Three of the fourteen were subprocesses. And one was a yearly check of agreements that were about to expire.

So the team added two columns. "Called by", and "How often should it run?" Then ten processes were switched off, one each day. The other four received an owner.

### What AI can do

**ADA:** AI can help here. It can read exported names and conditions, suggest groups, and explain an old condition in plain words. But it can't know that a rule is needed once a year, or that a person has left. And it may present a guess as a fact. So a person makes each decision.

Remove personal names and contract details first, and use only a tool that your organisation allows.

## Part 9 (119 words, about 0.8 min)

### What to do tomorrow

**ADA:** What can you do tomorrow? Open a spreadsheet, and start with the workflows that send email. Users notice that improvement first.

Write the date of the query on the list, because a last run without that date means little. And save the result each month. Two lists show you what's new.

### Close

**ADA:** So a date in a database is only a hint. An owner can confirm it.

The article on the SCAITECHS website has the three queries, the names to confirm, the questions for your supplier, and a checklist for the finished list.

**NARRATION:** Thanks for watching. The team and its figures were invented. This is general information. Test every query and every switch outside production first, on your own release.
