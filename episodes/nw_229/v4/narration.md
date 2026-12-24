# Maximo Application Suite as Code: GitOps, Ansible and a Record of Every Change: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); AWS = "A W S"; CD = "C D". Read at about 150 words a minute.

Spoken words: 1303. Estimated runtime at 150 wpm: 8:41 plus a 20 s end card.

## Part 1: Hook (76 words, about 0.5 min)

### Hook

**NARRATION:** At month-end, somebody fixed production by hand. On Monday, a well-behaved robot broke it again. The robot was right.

**MARK:** I'm Mark, an AI-generated presenter. This is general information, not advice, and the sources are in the article.

Today: keeping the platform settings of Maximo Application Suite in files, with a record of every change. You'll get three steps, a sensible place to stop, and the one kind of change that going back in Git cannot undo.

## Part 2: Who changed production? (128 words, about 0.9 min)

### Ten seconds, no note

**MARK:** Maximo Application Suite nine runs on OpenShift, and many settings describe it. Versions, number of copies, memory, certificates, storage. Anyone with the right access can change one in a browser, in ten seconds. It works, and nobody writes it down.

Six months later, test and production behave differently. The person who knew why has left. That slow, silent difference is called drift.

### An old idea

**MARK:** The cure is an old idea. Write the state you want in text files. Keep the files in Git, which is a store that remembers every version. Then let a tool apply them. People call it infrastructure as code.

The gain isn't speed. Clicking is faster. The gain is a record. Every change has an author, a date, a reason, and a second person who agreed.

## Part 3: Three tools (211 words, about 1.4 min)

### Command line and Ansible

**MARK:** IBM publishes three open projects for the suite, and they do different jobs.

The first is the command-line tool. It installs, updates and upgrades. IBM calls it the right answer for ninety-five per cent of users.

The second is the Ansible collection. IBM calls that one a toolbox: roles you can combine in your own automation. Its sample playbooks carry a notice. They're a starting point, not intended for production as they are.

### GitOps

**MARK:** The third is GitOps. Here a program inside the cluster, usually Argo CD, reads the wanted state from Git. It compares it with reality all the time, and it can correct the difference without a person.

It suits a platform team with many clusters. It also brings more parts to run, and to understand at night. As of December 2026, IBM's published commands expect a secrets store from Amazon, AWS Secrets Manager. And IBM keeps a page of known limitations. Read that page first. Then ask IBM, in writing, how it supports this project for a customer who runs the suite alone.

**CHALLENGER:** So are we behind if we don't do GitOps?

**MARK:** No. You can have most of the benefit without it. Use the command-line tool for the work, and Git for the record. That's a good first year.

## Part 4: Three steps (238 words, about 1.6 min)

### Step one: record

**MARK:** Climb in three steps.

Step one, record what you have. This changes nothing in the cluster. You export the settings of the Manage workspace, and the version of IBM's catalog, into files. The commands are in the article, and they only read.

Before the first commit, open the files. Take out passwords, tokens and any web address with a key inside it. Git has an excellent memory, and that includes your mistakes.

Then run the same export every week. If something is different, and nobody announced it, that's drift. And you know the week when it began.

### Step two: the pipeline

**MARK:** Step two, let a pipeline make the change. A pipeline is an automated job that runs after somebody approves it. Each environment gets one small file, with its catalog version. The catalog is IBM's dated list of tested versions. So one line answers the question: which version are we on, and since when?

Two cautions. The update command changes the whole cluster, with every suite instance in it, so test and production need two clusters. And the same command updates some dependencies too, so read IBM's update guide before the first run.

Test runs with the new line first. Only then does production get the same line.

### Step three: maybe

**MARK:** Step three is GitOps, when you have many clusters. With two, a pipeline is enough for most teams. With ten, a program that compares them all every few minutes begins to pay for itself.

## Part 5: Git is not an undo button (165 words, about 1.1 min)

### Going back

**MARK:** Now the most expensive misunderstanding.

In normal software, something breaks, you go back one version, and you release again. A platform with a database doesn't work like that.

Did you change the number of copies, or the memory? Going back works. The old value is applied, and you're done.

Did you move to a newer catalog? IBM does not support going back to an older one. You go forward, to a newer one.

Did an upgrade change the database? Git can restore your file. It can't restore your data. For that, you need a backup that you've actually restored at least once.

And a password in a commit? Remove the line, and the history still has it. Change the password.

**CHALLENGER:** Then what's the point of having the history?

**MARK:** It tells you what changed, when, and who agreed. That's how you find a problem quickly. It was never a promise to reverse it. So the protection comes earlier: test before production, and keep that tested backup.

## Part 6: One master for every setting (263 words, about 1.8 min)

### The month-end story

**MARK:** Back to our robot. This case is invented, but the mechanism is real.

At month-end the screens are slow. An administrator opens the console, and raises the user interface pods from two to four. The screens recover. A small hero, and home in time for dinner.

On Monday at ten, the screens are slow again. Only two pods are running.

What happened? The weekly pipeline had applied the file in Git, and the file still said two. The automation did its job. The console change had never been recorded.

The repair took a ten-minute review. The change to four went into Git, and the next run kept four pods. The cost review also had its answer: who asked for two more, when, and why.

### The rules behind it

**MARK:** So give every setting one master. If people and automation both write the same setting, they undo each other's work, and both believe they're right.

Make the console a place for reading. Keep one emergency account for editing, with an alarm when somebody uses it.

Put in Git only what you decide. The operators, which are the programs that run each product, create many objects by themselves. Leave those alone.

Keep secrets outside. Git holds the name of the secret. A vault holds the value.

And if you use Argo CD, start with comparison only. It can correct drift by itself, and delete what's no longer in Git. Switch correction on later, one part at a time.

One boundary. Maximo's own configuration isn't here. Fields, screens and workflows live in the Manage database, and they travel with Migration Manager.

## Part 7: Forty settings (108 words, about 0.7 min)

### Two surprises

**MARK:** What does a first comparison look like? Here's an invented one.

A team compares forty settings between test and production. Thirty-four are the same. Four are different on purpose, such as the number of copies. Two are different, and nobody knows why.

The first is a memory limit that somebody raised in production, during a bad week. The second is worse. Test has an old archive of custom code. For a month, people have been testing code that wasn't the code in production.

The four planned differences get a comment. The two surprises get an owner. That's a good afternoon's work, and nothing in the cluster has changed.

## Part 8: Tomorrow morning (114 words, about 0.8 min)

### Start, and close

**MARK:** Tomorrow morning, export the workspace and the catalog of each environment. Read-only. Remove the secrets, and make the first commit.

Then compare test with production, and explain every difference. Send the comparison to one named person, every week.

Do only that for a month. If it comes back empty four times in a row, your record is true. Then think about automation. Automation on top of a false record only makes mistakes faster.

The commands, and the table of what you can and can't take back, are in the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. If you change production by hand tonight, tell the file. The robot reads it on Monday.
