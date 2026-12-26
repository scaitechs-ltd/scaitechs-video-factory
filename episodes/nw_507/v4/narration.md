# Maximo Application Suite 9.1 to 9.2: What Changed and Who Will Notice: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; IBM = "I B M"; MCP = "M C P"; BIRT = "birt"; SOAP = "soap"; JMS = "J M S"; XSLT = "X S L T". Read at about 150 words a minute.

Spoken words: 1493. Estimated runtime at 150 wpm: 9:57 plus a 20 s end card.

## Part 1 (96 words, about 0.6 min)

### Hook

**NARRATION:** The mobile task list opens without three custom fields, and one button does nothing. The team had expected the server work to be the difficult part. But in the rehearsal, that part went well.

**ADA:** I'm Ada, an AI-generated presenter.

That team is invented, but the changes behind its problem are real. They come with version nine point two of Maximo Application Suite.

This film is for you if you already run nine point one. You'll learn what changed, who will notice, and who must act before the upgrade. We read IBM's public pages in December 2026.

## Part 2 (148 words, about 1.0 min)

### Who must act first

**ADA:** So who will notice? Most of the work falls on three groups: administrators, integrators, and the people who look after mobile screens.

Report writers have a test to run. Planners and technicians get new screens, but little that stops them working.

IBM released version nine point two on the twenty-fifth of June 2026. If you're on nine point one, much of the hard work is behind you. You already have OpenShift, AppPoints and the suite sign-in.

The jump in Java is smaller too. You go from Java seventeen to twenty-five, not from eight to twenty-five.

But in nine point two, Maximo Manage runs on Java twenty-five only. There's no compatibility mode.

The article has a table of the main changes, with the IBM source for each one. The list isn't complete. IBM publishes separate notes for each application and add-on, and some of them open only after sign-in.

## Part 3 (213 words, about 1.4 min)

### Administrators have the longest list

**ADA:** Let's start with the administrators, because their list is the longest.

First, users now live in one place. The agents that copied users and groups between the suite and Manage are gone. So scripts that create or remove users may stop working.

Second, Maximo Assist. Here's the warning before anything else. Don't delete it before IBM has told you what happens to your content. That point is still to confirm.

Now the reason. Assist has no version for nine point two, and the name can mislead you. In nine point one, the screens already say Maximo Collaborate. But the cluster and IBM's tools still say Assist. This is the application that must go. IBM's upgrade tool stops if it finds it, and says that the Collaborate add-on replaces it.

Third, Monitor. Again, the warning comes first. Back up the Monitor database yourself, because IBM's backup command doesn't cover Monitor.

Only then think about the move. Monitor's data goes to one database, without MongoDB, and IBM provides scripts for the move from nine point one. The IoT Platform becomes optional. If you have both Monitor and IoT, Monitor is now upgraded first.

And if you use Civil Infrastructure, check for a shared Kafka. The upgrade tool warns that Defect Detection doesn't work without it.

## Part 4 (145 words, about 1.0 min)

### The setting that hides the home page

**ADA:** One old setting deserves its own minute. It's the routing mode, and it decides how the web addresses are built.

In nine point one, this setting had no effect. Some versions of IBM's installation tools wrote the value "path" into it. Version nine point two obeys the setting. And then the home page may not open.

The article has a short command that only reads this value. We didn't run it. An empty value, or the value "subdomain", is fine. If you find "path", settle that before the upgrade, not after it.

**CHALLENGER:** Path-based addresses are new in this version. Why not switch to them during the upgrade?

**ADA:** Because it isn't a switch for later. The release notes say that the routing mode can't change after installation. So keep the form you have in nine point one, and don't try the new one during the upgrade.

## Part 5 (184 words, about 1.2 min)

### Integrators: users, links and Java

**ADA:** Now the integrators. In the notes that we read, we found no removal of object structures, publish channels or API keys. Three other things are more urgent.

One: calls that manage users. The suite notes say that unused user APIs were removed, but they don't name them. So look in your joiner and leaver scripts, your portals and your test tools.

Two: links inside API answers. The Manage notes say that these addresses no longer contain a part for the server bundle. Test any program that stores them, or cuts them into pieces.

Three: your own Java classes. Compile them again with Java twenty-five, and replace the libraries that conflict.

IBM's test list for this change of Java starts with customisations, BIRT reports and SOAP web services. Then it recommends JMS queues, Kafka, and XSLT for inbound messages. For each interface, test one good message, one wrong one, and one duplicate.

There's also something new: the MCP server. It lets an external AI agent call Maximo Manage. Treat it like any other interface. Give it its own key, few rights, and a named owner.

## Part 6 (252 words, about 1.7 min)

### Technicians see cards, developers see new names

**ADA:** For a technician, the task list looks different. Tasks are cards now, and you can search, sort and filter them. The status of a task changes on its details page, not in the list. And a person with the new right to create tasks can add them, even offline.

Work history behaves differently too. With a connection, the device asks the server. Without one, it shows only what the device already holds.

**CHALLENGER:** So the mobile part is only a short training topic?

**ADA:** It is, if you never changed the mobile screens. If you did, plan real work.

The task controller has a new name, so code that uses the old name fails. Your own fields and buttons can be missing. IBM says to copy them from the old page file to the new one for the task list.

IBM has deprecated some relationships behind work history. If your own changes rely on them, they need work. The old work log component is deprecated too, and IBM plans to remove it in version nine point three.

The missing fields and the old name are what caught our invented team. Nobody had listed the mobile changes, because they were "only screens". They moved the fields, corrected the name, and put both on the list of customisations. In the second rehearsal, a technician tested the screens, not a developer.

The article has a search that finds the old names in an exported copy of your mobile files. It only reads, and we didn't run it.

## Part 7 (172 words, about 1.1 min)

### Planners and report writers

**ADA:** Most of the news for planners is in Maximo Optimizer. So it matters only if you use that application. It has new screens, and it can explain why work was left without a person. It also handles rotating shifts, and checks that materials and tools are available.

You can ask what-if questions in plain language. But they use generative AI, so check the licence and the running cost first.

Report writers have one test before anything else. Reports now run on BIRT four point twenty-one. IBM expects no functional effect, but it still puts report testing on its essential list.

Open your ten most used reports, and the ten most complicated ones. Compare totals, page breaks, attachments and two-sided printing.

And ask who used the licence report in the administration pages. In nine point two, it's gone from those pages. So save the last figures while you're still on nine point one. The release notes mention a licence usage dashboard. Whether it gives the monthly number you need is still to confirm.

## Part 8 (163 words, about 1.1 min)

### Now, or in a few months?

**CHALLENGER:** We have a lot of custom code and no test pack. Must we move now?

**ADA:** Not today. IBM's catalog of the seventeenth of December 2026 still contains new fixes for nine point one. So you have time to prepare, but that's not a reason to forget it.

You also get no new functions while you wait. And IBM's tool moves one release at a time. When nine point three arrives, you'll have a second step to make.

If you have few customisations, and your tests are ready, moving now is a good fit.

### Let AI sort, not sign

**ADA:** An AI assistant can help with the reading. It can sort long release notes by role, and draft the message to technicians.

It can't know which screens your people really use. It can also invent a version number or a removed function. So ask for the source behind each line, and open it. No source, no line. And don't paste keys, user names or business data into a public service.

## Part 9 (120 words, about 0.8 min)

### What to do tomorrow

**ADA:** What can you do tomorrow? Start four lists. Every script that manages users. Your custom Java, with its source code. Your mobile changes, with their file names. And the twenty reports for the test.

Then write one page for each role. A technician doesn't need to read about MongoDB. Four lines and one picture are enough.

### Close

**ADA:** So don't ask only what's new. Ask who has to act before the upgrade.

The article on the SCAITECHS website has the table of changes, the two read-only commands, the checklist, and every IBM source.

**NARRATION:** Thanks for watching. The team in this film was invented. This is general information, so check each point for your own release, and test every change outside production first.
