# OpenShift Monitoring for Maximo Teams: The Ten Signals That Matter: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ROSA = "Rosa". Read at about 150 words a minute.

Spoken words: 1425. Estimated runtime at 150 wpm: 9:30 plus a 20 s end card.

## Part 1 (90 words, about 0.6 min)

### Hook

**NARRATION:** OpenShift has a built-in alert for a program that crashes again and again. If that program is Maximo, the alert will probably say nothing.

It isn't broken. It was only ever told to watch OpenShift's own rooms, and Maximo lives down the corridor.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll get ten signals that a Maximo team can act on, a sensible starting limit for the important ones, and a way to stop the list turning into noise.

## Part 2 (227 words, about 1.5 min)

### Looking the other way

**MARK:** OpenShift is the platform that runs Maximo Application Suite. It arrives with Prometheus, which collects measurements, and Alertmanager, which sends the messages. It also brings a large set of alert rules.

So it's natural to think that you're covered.

Read the rules in the source code, though, and you find a filter. The alert for a crashing pod, the one for a pod that isn't ready, the one for a failed job, and the one for a full volume, all look only at system namespaces. A pod is one running copy of a program. A namespace is a named area of the cluster, a bit like a department.

They watch the area called default, and those whose names start with OpenShift or kube. Your suite lives in areas whose names start with M A S, and usually two more, for DB2 and MongoDB. No match, no alert.

Some alerts do cover you. If a whole node, one of the machines, isn't ready, there's an alert for that. If a part of the platform itself fails, there's one for that too. You only have to send them to a person.

And the data for your Maximo areas is already there. You can see it in the console. Only the alert is missing.

That's what the source code showed in December 2026. Check the rules in your own version.

## Part 3 (239 words, about 1.6 min)

### What users feel

**MARK:** Red Hat's advice is to alert on symptoms rather than causes, and to keep the list short. So we have ten signals, in four layers. The limits are starting points from the article, not numbers from a vendor.

The top layer is what users feel. It holds two signals.

One: can somebody sign in and open a work order? Let a small script try it every five minutes. Two failures in a row, and somebody looks.

The other: is there work that should have happened, and didn't?

**CHALLENGER:** If every pod is green, isn't the system working?

**MARK:** Green means that the containers are running. It doesn't mean that anybody can sign in.

Here's an invented example. On Monday morning, the planners open Maximo and find no new preventive work orders since Friday. They expected about four hundred. The dashboard is a beautiful, solid green.

On Friday, someone had switched off the preventive maintenance task for a test, and forgotten it. Nothing crashed. Nothing failed. The task simply didn't run for three nights.

The repair is one query, at six every morning. It compares the last time the task finished with the time it should have finished. It would have raised the alarm on Saturday, two days earlier.

No platform tool gives you that signal. You have to decide which tasks matter. Pick the five that would hurt if they were late, and write down the latest acceptable time for each.

## Part 4 (386 words, about 2.6 min)

### The application, the data, the platform

**MARK:** The second layer is the application, and it has three signals.

Pods that wait for ten minutes without getting ready. Pods that restart more than three times in an hour. And fewer copies running than you asked for, for fifteen minutes.

For the waiting pod, read its events. OpenShift usually tells you why, if you ask. For the one that restarts, read the log of the previous run, because the new one hasn't had time to do anything wrong yet.

The third layer is the data. Volumes with less than fifteen per cent free. And DB2: the age of the last good backup, and how full its log is. Start that one at seventy per cent.

The fourth layer is the platform. Nodes short of memory or disk. Certificates with thirty days left. And the operators, the software that installs and looks after the suite, if they aren't ready for half an hour.

Read the layers from the top down. The top tells you whether it matters. The bottom tells you why.

### One file for five signals

**MARK:** You don't have to build all that by hand. Five of the ten come from measurements that OpenShift already collects, and the article has a file with seven rules to start from.

It changes no application, but it does add rules to the cluster. So review it with the platform team, and try it in a test cluster first.

**CHALLENGER:** Can we load it on any OpenShift?

**MARK:** No. The file is for a cluster you manage yourself. On ROSA, Red Hat's managed OpenShift on AWS, leave the platform monitoring alone. Red Hat's engineers use it to run your cluster. You create rules in your own projects instead, normally one set for each. The rules can differ between types of ROSA, so read the current policy for yours. On Azure Red Hat OpenShift, read the support policy before you add anything to the platform's monitoring area.

The database signals work differently. Prometheus doesn't know when your last backup ran, or whether a scheduled task was late. The Manage database knows both, so you ask it, from a scheduler, with a read-only user.

The queries are written for DB2. Run the first one before the others. It checks that the columns exist in your release, because we didn't find a public IBM page that describes them all.

## Part 5 (119 words, about 0.8 min)

### Give it a memory

**MARK:** Now a mistake you only discover on a bad day. Without a permanent disk, Prometheus loses its history when its pod restarts. That's usually the moment when you want it.

IBM's automation can add the disk. The defaults are fifteen days of history on twenty gibibytes. IBM's own documentation expects a typical suite to produce one to two gigabytes a day.

Do the sum. At one gigabyte a day, fifteen days fit. At two, you need thirty, and the default disk is full after about ten days.

So begin with a question. If you want to compare this month-end with the last one, you need more than thirty-one days. At two gigabytes a day, thirty-five days take seventy gigabytes.

## Part 6 (163 words, about 1.1 min)

### An owner for every alert

**MARK:** The other mistakes are about people.

Built-in alerts reach nobody until you set a receiver. So send a test alert to the real phone, and wait until it rings.

Keep two levels. Critical wakes someone up. Warning waits for the morning. If everything is critical, people learn to sleep through it.

Give each alert one named person, a backup, and a first action. "Something is wrong with a pod" is a mood. "This pod is waiting, read its events" is an instruction.

**CHALLENGER:** And what if an alert keeps firing and nobody does anything?

**MARK:** Then it has told you something about itself. If it fired ten times and nobody acted, change it or delete it. Do that in a short weekly review.

And one gap to close by hand. The certificate check covers only certificates issued inside the cluster by its certificate manager. Those of your partners, your mail server and your identity provider need a simple register, with an owner and a date.

## Part 7 (201 words, about 1.3 min)

### Tomorrow morning

**MARK:** Tomorrow morning, list your namespaces, and compare them with the filters in the built-in alerts. It takes a few minutes, and it settles the argument about whether you're covered.

Then choose the five scheduled tasks that would hurt.

In the next two weeks, load the rules in a test cluster, and make one of them fire on purpose. Agree who gets critical and who gets warning. Automate one sign-in and one work order. And give Prometheus a disk that fits the history you want.

After that, ten minutes a week with a short read-only script is enough to start with for certificates, operators and suite status.

### Close

**MARK:** If your company already pays for a monitoring product, use it. The ten signals stay the same.

What changes is who finds out first. You, on Saturday, with a message that says what to do. Or the planners, on Monday, with four hundred questions.

The rules file, the queries and the table of ten signals are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The example was invented and the sources were checked in December 2026. Look at the rules and the support policy for your own OpenShift version before you change anything.
