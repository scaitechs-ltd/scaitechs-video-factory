# Maximo Application Suite 9.2 on IBM Cloud: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1394. Estimated runtime at 150 wpm: 9:18 plus a 20 s end card.

## Part 1 (90 words, about 0.6 min)

### Hook

**NARRATION:** IBM's own automation can build a cluster for Maximo, on IBM's own cloud. Leave the machine type at its default, and on the network IBM recommends, it fails.

The default belongs to the old generation. IBM's documentation says so, quite openly.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn which choice comes first on IBM Cloud, where the storage can let you down, which dates to put in the calendar, and how not to pay for OpenShift twice.

## Part 2 (177 words, about 1.2 min)

### What you really buy

**MARK:** Maximo Application Suite nine point two runs on Red Hat OpenShift, the platform that runs programs in containers. On IBM Cloud, IBM runs OpenShift as a service.

That sentence makes people relax a little too early.

IBM looks after the control plane, the part that directs the cluster. It also looks after the hardware underneath. Your suite runs on workers, which are machines created in your own account.

You start each minor upgrade. You apply the updates to the workers. And the suite, the database, the data and the recovery are yours.

So it's a well-lit road. IBM's tool can create the cluster and then install the suite on it. But you're still the driver.

**CHALLENGER:** Isn't there a version where IBM does all of it?

**MARK:** There was one called Maximo Application Suite Dedicated. IBM's life cycle page gives the twenty-fourth of May 2024 as its end of marketing, and it can no longer be ordered.

If you want IBM to run the suite, ask about software as a service. That's a different product, and a different conversation.

## Part 3 (258 words, about 1.7 min)

### New network, old examples

**MARK:** Now the choice that comes first. IBM Cloud has two generations of infrastructure. The old one is called Classic. The new one is called V P C, for virtual private cloud.

Choose V P C. In 2026, IBM closed the door to new Classic clusters. If your account has no Classic cluster in a region, it can no longer create one there.

The trouble is the internet's long memory. Many Maximo examples on the web still use Classic. Even the guide for IBM's command line tool shows Classic machine names.

So when you copy an example, look at the machine type first. If the name starts with B three C, it's Classic. For V P C, you want one like B X two.

The zone names and storage names are different too. The article puts old and new side by side.

### The locked door

**MARK:** There's one more surprise on the new network. Since OpenShift four point one five, a new V P C cluster blocks outbound traffic that the cluster itself doesn't need.

That's good security. It's also a confusing afternoon, because the suite installation needs some of those blocked addresses.

IBM's automation has a simple answer. It creates the cluster with that protection switched off.

Fine for a test. For production, talk to your security team first. They may prefer to keep the door shut, and open only the addresses on IBM's list.

And if you need a fully disconnected installation, ask IBM before you choose this platform. IBM's guide says its command for that doesn't work on these clusters.

## Part 4 (191 words, about 1.3 min)

### Where the files live

**MARK:** Storage next. The suite needs two kinds: one for a single writer, and one for files that many programs share.

IBM's installer proposes both. Pods, the small units that run the programs, can reach the shared files from all three zones. A zone is a separate location inside the region. Everything looks healthy.

But the file share itself lives in one zone. Lose that zone, and the files aren't available.

Picture three offices sharing one filing cabinet. It works beautifully, until the office with the cabinet has a flood.

**CHALLENGER:** Can't we just use a file share that covers the whole region?

**MARK:** IBM documents one. It survives the loss of a zone, and it gives up some speed in return. When IBM introduced it in September 2025, an account needed special access.

Whether your account has it, and whether IBM supports it for the suite, is to confirm with IBM. Ask before you design your attachments around it.

The other route is OpenShift Data Foundation, storage that runs inside the cluster. It also survives the loss of a zone, and the installer knows it. The price is extra workers, and extra skills.

## Part 5 (155 words, about 1.0 min)

### Two clocks

**MARK:** Every OpenShift release has an end date, and IBM Cloud keeps its own dates.

For V P C clusters, as published in December 2026, four point one eight ends on the twenty-sixth of May 2027. Four point two zero ends on the nineteenth of January 2028. Four point two two, on the thirtieth of June 2028.

IBM marks those dates as tentative, so read the page again on the day you plan.

There's a second clock: the suite's own catalog. The one of the seventeenth of December 2026 lists four point one eight to four point two two. The earlier end wins.

After the date on IBM Cloud, IBM helps you only to upgrade. And an unsupported cluster fails in the end, because its certificates expire.

You can't jump two minor releases with the control plane either. Start late, and you do several upgrades in a row. Nobody has ever called that a good weekend.

## Part 6 (235 words, about 1.6 min)

### A sizing example, and the licence question

**MARK:** Here's an invented example, in London. A team needs seventy-three virtual CPUs at its peak, and wants to survive the loss of one zone.

It takes workers with sixteen virtual CPUs each. Three in each zone, three zones, nine workers. Lose a zone, and six workers still give ninety-six.

The total is a hundred and forty-four virtual CPUs. IBM Cloud bills one OpenShift licence for every two. So that's seventy-two licences, included in the worker price.

But the suite comes with an OpenShift subscription too. So are you paying twice?

You might be. There's an option that tells IBM Cloud you bring your own entitlement, your right to use the software. Say this team's contract covers forty-eight. Forty-eight is invented too. Then twenty-four are left to pay, instead of seventy-two.

**CHALLENGER:** So everyone should switch that option on?

**MARK:** Not by habit. It's a statement that you own enough licences. IBM warns you not to exceed your entitlement, and not to use the same one in two places.

And here's the catch. IBM's automation always switches it on, without asking you. So check before you run it.

Check the unit as well. Red Hat's guide for clusters you run yourself counts two cores, or four virtual CPUs. IBM Cloud's page counts two virtual cores. The same number on two lists may not mean the same thing.

What your contract covers is to confirm with IBM, in writing.

## Part 7 (141 words, about 0.9 min)

### Three zones on paper

**MARK:** Now the mistake I'd check first. It's an invented case, and an easy one to repeat.

A team told its board that Maximo would survive the loss of a data hall. The region had three zones. The cluster had nine workers. All nine were in the same zone.

Nobody lied. The automation takes one zone, and everybody assumed that a region with three zones means a cluster in three zones.

The repair was two more groups of workers, in the other two zones. Then the team added one line to its monthly check: count the workers in each zone.

Do that before you install the suite, not after the board meeting.

And remember the bigger circle. IBM's list shows one UK region for these clusters, London. Three zones don't help if you lose the region. Decide where the recovery site goes.

## Part 8 (147 words, about 1.0 min)

### Tomorrow morning

**MARK:** Tomorrow morning, if you already have a cluster, run the read-only pre-check that comes with the article. It shows the release, the workers in each zone, the storage and the outbound setting. It changes nothing.

If you don't have one yet, send IBM two questions. How much OpenShift does our suite contract cover, and in which unit? And which shared storage do you support for us, if a zone fails?

Then write the end date of your release in the calendar, with a reminder well before it.

### Close

**MARK:** So: the new network, workers in three zones, a plan for the shared files, and an entitlement you can prove.

The commands, the storage table and the checklist are in the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. The examples were invented and the dates were read in December 2026, so check IBM's pages again before you build.
