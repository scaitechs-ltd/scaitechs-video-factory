# From 9.1 to 9.2 on the Same Cluster or a New One?: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Asks the questions: Mei. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; IBM = "I B M"; DB2 = "D B two"; MongoDB = "MON-go D B"; OpenShift = "open shift"; IoT = "I O T"; S3 = "S three"; Artifactory = "arti-FAC-tory"; AI = "A I". Read at about 150 words a minute.

Spoken words: 1556. Estimated runtime at 150 wpm: 10:22 plus a 20 s end card.

## Part 1 (101 words, about 0.7 min)

### Hook

**NARRATION:** It's the middle of the upgrade night. The tests have failed, and somebody asks how long it takes to go back.

If nobody knows the answer, the decision has already been made for you.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, and the sources are in the article. The companies, minutes and costs are invented.

You run Maximo Application Suite nine point one, and you want nine point two. Do you upgrade where you are, or build a second cluster? We'll compare three ways, count what they cost, and find the last minute when you can still go back.

## Part 2 (190 words, about 1.3 min)

### The short answer

**ADA:** Stay on the same cluster if it's healthy, if its OpenShift version suits both releases, and if you've proved a restore. Build a new cluster only when the cluster itself must change.

**CHALLENGER:** But surely a new cluster is safer?

**ADA:** It feels safer. But a new cluster doesn't remove the upgrade. IBM's restore guide strongly recommends the same suite version on both sides. So plan to bring a nine point one backup into a nine point one suite. And then that suite still has to be upgraded.

### Check every application

**ADA:** First, confirm the path. IBM's rule is simple: go up one release at a time. For the suite, nine point one to nine point two fits. A jump from nine point zero to nine point two doesn't.

But the suite core isn't the whole answer. In the IBM catalog that we read, in December twenty twenty-six, Manage has a nine point two version. For Assist, the newest one was still nine point one.

And we didn't confirm the level of each add-on for Manage. So check your exact list on IBM's official page, and ask about every gap. A missing line doesn't mean yes.

## Part 3 (235 words, about 1.6 min)

### Three ways, not two

**ADA:** People ask, "Same or new?" But the new cluster hides two different plans.

The first way is to stay, and upgrade in place. Names, addresses and network don't change. If something breaks, the new release is the first suspect. Your way back is a restore.

The second way is to move first, and upgrade later. You bring nine point one to the new cluster, let it settle, and upgrade on another night. There's one change at a time, but there are two nights and two rounds of tests. And on the upgrade night, the old cluster is no way back, because its data is old by then. You still need a restore.

The third way is side by side. You restore on the new cluster, upgrade there, and switch the users in one event. The old system stays whole, but many things change at once. When a fault appears, is it the release, the cluster or the network?

### Two databases

**ADA:** Side by side has one hard rule. The new cluster needs its own copy of the database. If the new Manage starts its upgrade on the old database, the old cluster is no longer a way back.

And keep the old system stopped for users, interfaces and scheduled tasks. Only one system may send messages.

So when would we use this way? Only if a restore can't fit in your longest window, and after two full rehearsals.

## Part 4 (173 words, about 1.2 min)

### Good reasons and weak reasons

**ADA:** So when is a new cluster right? When the reason is about the cluster.

Perhaps a network range is wrong, and it can't be changed later. Perhaps you're going to another cloud or region. Perhaps test and production share one cluster, and must be separated. Or perhaps somebody built it by hand, and nobody could build it again.

**CHALLENGER:** What about a clean start? Our old system is full of strange things.

**ADA:** Most of those strange things come with you. Your data, scripts and integrations move too, and they cause many of the faults after an upgrade. A new cluster doesn't clean them.

An old OpenShift is a weak reason as well. An update in place is often smaller than a move. But Red Hat doesn't support going back, so do it on an earlier date, not on the upgrade night.

If you do have a good reason, look at IBM's backup tool before you choose. It covers Manage, but not Monitor, IoT or Predict. One of these can decide the question for you.

## Part 5 (328 words, about 2.2 min)

### Put the way back inside the window

**ADA:** Now, the most important part. After an upgrade in place, there's no undo button. So the window must hold two things: the work, and the way back.

Let's take an invented night with twelve hours. That's seven hundred and twenty minutes.

On the same cluster, the work is finished at minute four hundred and fifty. A restore takes two hundred and forty more. So the last minute to decide is four hundred and eighty. The team has thirty minutes to spare.

Side by side, the way back takes only thirty minutes, because the old system is waiting. But the work is longer, with a copy and a restore before the upgrade. It ends at minute six hundred and thirty, and the last decision is at six hundred and ninety. That's sixty minutes to spare.

**CHALLENGER:** So the expensive way gives us only half an hour more?

**ADA:** In this example, yes. A new cluster shortens the way back, but it makes the work longer.

Now cut the window to ten hours. On the same cluster, you must decide just as the upgrade ends, before one test has started. Side by side, the work alone doesn't fit. Neither plan has a real way back. You need a longer window or a faster step, not another cluster.

### What can break the restore

**ADA:** A restore plan can fail quietly. A backup that stays inside the cluster can be lost with it. IBM's restore reads only from S3 or Artifactory storage. And it doesn't yet support every kind of DB2 inside the cluster, so ask about yours. A database outside the cluster isn't in IBM's backup, so it needs its own, from the same moment.

And IBM's restore guide doesn't describe a restore over a suite that's already on nine point two. Ask IBM what must be removed first, and count that time as well.

Both ways share one limit. When users have saved work in nine point two, going back means losing that work, or entering it again.

## Part 6 (369 words, about 2.5 min)

### What double running costs

**ADA:** A second cluster continues to cost money after go-live. To compare, use one simple unit: your production cluster, running for one week. We'll call it a cluster-week.

In our invented case, the same cluster needs two extra cluster-weeks, for the rehearsal copy. Moving first and upgrading later needs eight. Side by side needs ten.

Multiply that by what one week costs you. Then add storage, database servers and the people who look after two platforms. And ask IBM in writing how your licences work while two systems run. Don't assume that a short overlap is free.

### Prepare, then upgrade

**ADA:** If you stay, rehearse on a separate copy, never inside the production cluster. Block mail, interfaces and scheduled tasks before that copy starts, or it can send real orders. IBM's operator catalog, the list of tested versions, belongs to the whole cluster. Change it, and you change it for every suite there.

An invented company learned this in the middle of a morning. The new catalog for production also changed a training system in the same cluster, and a course stopped. Nobody had asked the neighbour. So list every suite in your cluster before each change, and tell its owners.

Some of the work can be done days or weeks earlier, such as bringing OpenShift and MongoDB to versions that suit both releases. It makes the night shorter. But it changes production too, and there's no simple way back. So give each step its own window, and take a backup before each one.

Nine point two also brings its own surprises. Manage runs on Java twenty-five, so rebuild and retest your custom code. Keep the Java seventeen build too, for the way back. The way that users and groups are synchronised has changed, so test sign-in. And look at the routing setting. IBM describes a home page that can't be reached after the upgrade when that setting is "path". Set it to "subdomain" before you start the upgrade, and try that on the copy first. Don't leave it for later, because the release notes list a change that prevents a switch after installation.

If DB2 runs in your cluster, check its version too. Treat a move from eleven to twelve as a one-way step, on its own date. It needs a licence file.

## Part 7 (160 words, about 1.1 min)

### Tomorrow morning

**ADA:** Tomorrow morning, ask your team one question. Why would we need a new cluster? If the answer isn't about the cluster, plan to stay.

Then find three numbers: the time for the upgrade, for the tests, and for a full restore. If nobody has measured them, that's your first rehearsal. Don't promise a window before you have them.

And write down one name. Who decides to go back, and at which minute? Open the interfaces only after that decision, because a message that has reached a partner can't be called back.

AI can check the sums in your plan. It can't tell you that your restore works.

The article on the SCAITECHS website has the full tables, the eight steps and the checklist.

### Close

**ADA:** The safest cluster is the one that you've already restored.

**NARRATION:** Thanks for watching. The companies, minutes and costs were invented. Versions and support rules change, so check the official IBM and Red Hat pages before you decide.
