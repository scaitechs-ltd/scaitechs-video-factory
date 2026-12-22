# Moving Maximo Application Suite to a New OpenShift Cluster: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1382. Estimated runtime at 150 wpm: 9:13 plus a 20 s end card.

## Part 1 (97 words, about 0.6 min)

### Hook

**NARRATION:** You can't pick up Maximo Application Suite and put it down on another cluster. IBM's support page is plain about it: there's no native lift and shift.

So a cluster move is really a new house, built from the ground. The only thing on the van is your data.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll see what travels and what you build again, the limits that can stop your plan, and how to run the night so that you can still change your mind.

## Part 2 (152 words, about 1.0 min)

### Why you can't just copy it

**MEI:** People move for ordinary reasons. A contract ends. The company changes cloud. The cluster, the group of machines that runs the suite on OpenShift, was built with a setting that can't be changed. Or its OpenShift version has reached the end of its life.

And the first question is always the same. Can't we copy it?

The trouble is that the suite is tied to its cluster in many small ways. Certificates. Internal addresses. Storage. And operators, the programs that install and look after each part. A copy would arrive carrying all the old names.

So IBM describes six steps. Prepare the new cluster. Back up the old one. Reinstall with IBM's tools. Restore. Validate. And close the old cluster.

Your Manage database travels. So do the suite settings, which live in MongoDB. The cluster itself is built new. Storage is chosen again. Network names and manual certificates are updated by hand.

## Part 3 (350 words, about 2.3 min)

### Three routes

**MEI:** There are three routes people talk about. Two of them get you there.

The first is IBM's own backup and restore. It carries the suite core, Manage, and DB2 inside the cluster, for suite nine point one and nine point two. If everything lives in the cluster, this is the natural choice.

The second is a fresh installation, connected to a copy of your database. If your database is already outside the cluster, this is often simpler. Most business settings are in that database. What you repeat is the suite level: sign-in, mail, users and licences.

The third is a general cluster backup. It's useful for volumes, but Red Hat's tool for this doesn't cover operators, and the suite depends on operators. So it's a helper, not a route.

### The limits

**MEI:** Before you promise anybody a date, read IBM's limits. As this film is made, in December 2026, several of them can stop a plan. The full list is in the article. These are the ones to check first.

Manage is covered. Monitor, IoT and Predict aren't. If you use them, they need their own route. For Facilities, IBM's guides are not fully consistent, so ask.

You restore to the same suite version, and you keep the same instance ID. That's the short name the suite was installed under, and somebody will want to improve it. Don't let them.

The restore pipeline reads only from S three storage or Artifactory, so you need a place that both clusters can reach.

And there are two kinds of DB2 resource. IBM's restore guide says the newer one, called D B two U instance, isn't supported for now. Find out which one you have, and confirm the route with IBM.

**CHALLENGER:** We're building a new cluster anyway. Why not upgrade the suite at the same time?

**MEI:** Because on Monday something will be wrong, and you'll have three suspects. A new suite version, a new DB2 version and a new address, all on the same night. No test can tell you which one did it.

Move at the same version. Upgrade when the new home is stable.

## Part 4 (166 words, about 1.1 min)

### What gets forgotten

**MEI:** Now the things that aren't in the backup, or don't happen by themselves.

The sign-in return address at your identity provider. The outbound addresses that your partners have on their allow lists. Attachments, if they're stored outside the cluster. Monitoring rules. Firewall rules, in both directions.

Then the encryption keys. Manage stores some passwords in encrypted form. IBM's tool takes the keys with it. On the second route, you carry them yourself. Leave them behind, and the new Manage can't read its own interface passwords.

And licences. For a few weeks, you have two installations. Ask IBM in writing how your AppPoints, the suite's licence units, and your licence file may be used in that time. Check DB2 as well. A new DB2 twelve without its own licence file runs as a thirty-day trial.

If you own a neutral address, one that names neither the cloud nor the cluster, keep it, and change only what's behind it. Every bookmark and every mobile device will be grateful.

## Part 5 (173 words, about 1.2 min)

### Every order, twice

**MEI:** Here's an invented example, and it's the one to remember.

A team runs its first rehearsal. The restored copy starts at two in the afternoon. Everyone is pleased. By twenty past two, it has sent thirty-six purchase orders to suppliers. The old system had already sent the same ones.

Nobody pressed anything. The outbound queue came with the backup. The addresses were real. And the new cluster could reach the internet.

**CHALLENGER:** Couldn't they just switch the interfaces off after it starts?

**MEI:** By then it's a race, and Manage has a head start. The safest block is a network rule, because it works before Manage starts. The article has an example. It changes the cluster, so adapt it and test it first.

The suite core can send mail too, so it needs its own rule. And ask the network team to prove the block, from inside the cluster, before you restore anything.

Then open one destination at a time. Check the queue, check the scheduled tasks, check the mail settings. Then open the next.

## Part 6 (270 words, about 1.8 min)

### Twelve weeks and one night

**MEI:** How long does all this take? Our invented plan has twelve weeks.

Start with the inventory, and your questions to IBM. Then build, and install the same version. Rehearse in weeks five and six. Correct things. Rehearse again in week nine, with a clock. Move in week ten. Then keep the old cluster for two more weeks, closed to users.

The first rehearsal answers "does it work?". The second answers "how long does it take?". Don't promise a window before the second.

Now the night, with the same invented team. The window is eight hours, or four hundred and eighty minutes, from eight on Saturday evening.

Stopping users and emptying the queues takes forty-five minutes. The final backup takes ninety, and copying it takes thirty. The suite core comes back in an hour. DB2 and Manage take two. Then seventy-five minutes of testing and counting.

That's minute four hundred and twenty. Now one named person decides. Go, or go back.

If it's go, you switch the addresses and open the interfaces. Fifteen minutes. You finish with forty-five to spare.

**CHALLENGER:** And if it's go back?

**MEI:** Thirty minutes. You open the old system again, and leave the addresses alone. It's that easy because nobody has saved any work in the new system yet.

The moment users save work, that changes. Going back then means losing it, or typing it in again. So the decision comes before the doors open, and never after.

One small thing helps. Some days before, shorten the time that computers remember your address, for example to five minutes. Otherwise, some people will visit the old house for hours.

## Part 7 (174 words, about 1.2 min)

### Tomorrow morning

**MEI:** Tomorrow morning, take a picture of the old cluster. The article has commands that only read. They show your versions, your storage, your addresses and your kind of DB2. Keep the files private, because they contain internal names.

Then open a question with IBM Support. Give your suite version, your DB2 kind, your list of applications, and the route you prefer. Their answer may change your plan, and it's much cheaper this week than in week nine.

And set the date to remove the old cluster now. Otherwise it stays, "just in case", and costs as much as one you use.

### Close

**MEI:** So don't ask how to copy the cluster. Ask what must travel, who carries the rest, and until which minute you can still turn round.

The move inventory, with owners and a minute plan for the night, is with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The examples were invented and IBM's limits were checked in December 2026. They can change, so read the current guides before you set your date.
