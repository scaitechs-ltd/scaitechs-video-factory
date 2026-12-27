# The Maximo Application Suite 9.1 to 9.2 Upgrade Plan, Step by Step: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; IBM = "I B M". Read at about 150 words a minute.

Spoken words: 1576. Estimated runtime at 150 wpm: 10:30 plus a 20 s end card.

## Part 1 (109 words, about 0.7 min)

### Hook

**NARRATION:** It's Saturday, the production upgrade has started, and the tool refuses to go where the team wants. It offers version nine point one, not nine point two. One application was still on nine point zero, and nobody had written it down.

**ADA:** I'm Ada, an AI-generated presenter.

That team is invented. Its rehearsal was green, because the test cluster never had that application.

You'll learn the order of work from nine point one to nine point two of Maximo Application Suite. You'll also hear what IBM's tool checks, what it doesn't check, and how to build a way back that you can trust. We read the sources in December 2026.

## Part 2 (255 words, about 1.7 min)

### Seven steps, and no simple undo

**ADA:** Before the steps, one warning. Neither the update of the platform nor the upgrade of the suite has a simple undo. So prove a restore before each one.

Now the plan. One: check compatibility. Two: update the platform and the catalog, while you're still on nine point one. Three: repair custom code. Four: rehearse on a copy. Five: freeze changes. Six: back up, and upgrade production. Seven: test by role, and then watch.

### What blocks you

**ADA:** Start with what can stop you. Every installed application must be on nine point one, or on the earlier feature channel of nine point two. If one stayed on nine point zero, upgrade that one to nine point one first.

Maximo Assist must not be there. In nine point one, the screens call it Collaborate. But don't delete it yet. Ask IBM about its content before you do.

Then read the routing setting. If its value is "path", version nine point two would obey it, and the home page may not open. Correct it while you're still on nine point one. Follow IBM's Support page, and read the value again afterwards.

For the December 2026 catalog, OpenShift has to be between four point eighteen and four point twenty-two. But the extended support of four point eighteen ends on the twenty-fifth of February 2027. If you have Predict, or if Collaborate is still installed on nine point one, the second number must also be even.

And each add-on needs a version for Java twenty-five. Ask the supplier, and get the answer in writing. The article has the full table, and commands that only read. We didn't run them.

## Part 3 (252 words, about 1.7 min)

### Build the way back first

**ADA:** Now the way back, because you need it before you change anything.

IBM's upgrade guide has no simple undo. IBM describes how to set an application back, but only inside one release. It doesn't take you from nine point two to nine point one. And even then, the database doesn't go back with it. In this upgrade, user data, Monitor data and the Manage database all change. So your way back is a restore.

Here's the trap. IBM's default backup leaves out your Manage data. The Manage application, its DB2 database and its attachments are options. If nobody selects them, the backup looks green, but it's incomplete.

**CHALLENGER:** And if we select all three, are we safe?

**ADA:** Not yet. The command covers MongoDB Community Edition, and DB2 inside the cluster. An external database needs its own backup.

Monitor, IoT and Predict aren't covered either. So back up the Monitor database yourself. For Facilities, IBM's page contradicts itself. That's to confirm with IBM.

IBM's limits for the restore name only S3 and Artifactory storage. But Artifactory is marked for development mode only, so plan with S3. And a backup that stays in the cluster can be lost with it. Use the same version of the tool for the backup and the restore, nineteen or later. And keep the Java seventeen build of your custom code, because a restored nine point one can't run the new one.

All parts must come from the same moment. And IBM strongly recommends a restore to the same suite version. So rehearse how you get back to a clean nine point one, and ask IBM Support to check your steps.

## Part 4 (236 words, about 1.6 min)

### Update the platform on another day

**ADA:** With a proven restore, you can touch the platform. An update moves the catalog for the whole cluster. An upgrade moves one suite instance to a new release. Do them on different days. If something breaks, you know which one did it.

But hear this before the update. It has no way back either. IBM doesn't support a return to an older catalog, and calls the move from DB2 eleven to twelve irreversible. Only a restore of your own backup takes you back. And Red Hat doesn't support a return to an earlier version of OpenShift.

So do it in the test cluster first, then in production. Choose one dated catalog that contains nine point two. Back up the databases and the suite. Bring OpenShift to a version that both catalogs support. And only then, update the cluster.

The suite stays on nine point one and receives its fixes. Run your normal tests, and use the system for some days.

Inside the cluster, the December catalog also brings MongoDB eight and DB2 twelve. The tool asks you to confirm each new major version. So don't confirm before the backup is safe. MongoDB moves only one major version at a time, so an old one needs more steps. And have the DB2 licence file ready.

If you use AI Service, the update may also replace a part under it. Then the AI functions stop for some minutes.

## Part 5 (160 words, about 1.1 min)

### Repair the code, and know the order

**ADA:** Before the first rehearsal, repair your custom code. Compile your Java classes with Java twenty-five, and replace old libraries. Find the scripts that manage users, and agree a replacement. Compare your mobile screens with the new page files. Automation scripts and reports aren't compiled in advance, so only a test shows a problem.

It also helps to know the order inside IBM's tool. A health check comes first, then the suite core, then Manage. Monitor, Optimizer and Visual Inspection follow Manage. IoT and Predict come after Monitor.

Monitor before IoT is new in nine point two. If your own automation has the old order, change it.

If a run stops in the middle, you can start it again for the same target. But find the cause first. A second run doesn't repair a full disk. And don't use the option that skips the health checks before and after the run. Without them, you find the problem later, with users online.

## Part 6 (124 words, about 0.8 min)

### Rehearse, then freeze

**ADA:** Now rehearse, with a copy of production data. Mask the data. And before that copy can reach other systems, switch off mail, outbound messages and cron tasks.

Test and production shouldn't share a cluster, because the catalog belongs to the whole cluster. If they do, plan a separate place for the rehearsal.

Rehearse the restore too. Write down the time of each task. Compare users, open work and totals before and after.

After the last good rehearsal, freeze the configuration. No new scripts, screens, workflows or user groups go to production. There's one exception: an urgent repair, which you also make in the rehearsal system.

The article shows an invented plan of ten weeks, with two rehearsals. It's for a small number of customisations.

## Part 7 (316 words, about 2.1 min)

### The night itself

**ADA:** Before the night, agree the last moment to return. Take the opening hour, and subtract the measured time of the restore and its checks. Say users start at eight in the morning, and the restore and its checks take three hours together. Then decide before five. One named person decides.

And know what each way back costs. A full restore is complete, but it takes hours. Once users have worked on the new version, it also loses their new work.

You can keep nine point two and repair forward. That keeps the new work, but nobody knows how long it takes. Or a second environment gives you the fastest return, at double cost for a time. But the new work is lost there too, and you need to ask IBM about the licence use.

And check that the encryption keys are in the vault.

Now the order. First, stop users, interfaces and cron tasks, and let the queues empty. Second, back up every part, and copy the backup outside the cluster.

Third, put the Java twenty-five build of your code in place. Version nine point one can't run it, so not earlier.

Fourth, and only now, run the upgrade. This is the step that changes the databases. Use the catalog, the tool version and the code build that you rehearsed. The article shows the command, and marks it clearly, because it changes the system. We didn't run it.

Then test by role, with the interfaces still closed. And decide: open the system, or restore.

**CHALLENGER:** Can an AI assistant write these commands for us?

**ADA:** It can draft the plan, compare two lists of channels, and explain the log of a failed task. But it can't see your cluster, and it may offer a command that changes something. Never run a suggested patch or delete command before a person has read it, and found it in IBM's documents.

## Part 8 (124 words, about 0.8 min)

### What to do tomorrow

**ADA:** What can you do tomorrow? Compare the list of IBM release channels in test and production. That's what our invented team does now, before each rehearsal. A difference is a reason to stop.

Then ask one question about your backup. Does it contain the Manage data, and has anybody restored it?

### Close

**ADA:** The upgrade command is one line. The plan around it decides if the night is quiet.

The article on the SCAITECHS website has the table of blockers, the commands, the three ways back, and a checklist for the last working day.

**NARRATION:** Thanks for watching. The team, the ten weeks and the hours were invented. This is general information, so check IBM's documents for your own release, and test every step outside production first.
