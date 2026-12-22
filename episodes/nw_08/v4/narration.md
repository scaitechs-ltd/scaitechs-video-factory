# Maximo Application Suite 9.2 on ORACLE Cloud: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1426. Estimated runtime at 150 wpm: 9:30 plus a 20 s end card.

## Part 1 (111 words, about 0.7 min)

### Hook

**NARRATION:** ORACLE publishes a design for running Maximo on its own cloud. It lets you choose between two databases: ORACLE Database, and MySQL.

We looked for an IBM page that lists MySQL as a database for Maximo Manage. We didn't find one.

So here's a published design, from a serious company, with a database on the menu that you shouldn't order until IBM confirms it.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

If your Maximo database is ORACLE, ORACLE Cloud looks like the natural home. You'll learn what's proved for version nine point two, what isn't, and three traps to avoid.

## Part 2 (282 words, about 1.9 min)

### Three companies, three statements

**MARK:** Three companies matter here, and each one speaks only for its own part.

Red Hat first. The suite runs on OpenShift, Red Hat's platform for running programs in containers. Red Hat says that it and ORACLE both test and support OpenShift on ORACLE's cloud. That's solid.

ORACLE second. Its design for Maximo is from November 2024, and it describes version eight of the suite. Useful, but not your version.

IBM third. In May 2026, it announced that IBM Consulting offers a managed Maximo service on this cloud. In August, an IBM blog said it was available. That's encouraging. But neither text names nine point two.

**CHALLENGER:** It's certified for OpenShift. Surely that covers Maximo?

**MARK:** It covers the floor, not the furniture. Certified for OpenShift doesn't mean supported for the suite.

If IBM confirms your exact versions in writing, start the proof. If it doesn't, a support case can stop at the platform. Then you have three suppliers, and every one of them is very polite.

### Where it's certified

**MARK:** ORACLE sells its cloud in several forms, and the status isn't the same for all of them.

For OpenShift four point two two, as of December 2026, the commercial public cloud and the UK Government Cloud are generally available. The EU Sovereign Cloud is a Technology Preview. You can try it, but Red Hat doesn't intend it for production.

That table can change with each release. So read the one for yours.

And we found no OpenShift service there that Red Hat or ORACLE manages for you. You install it, you upgrade it, and you answer the phone at night. Or you ask IBM Consulting about its service, and compare the price, the versions and the way out.

## Part 3 (193 words, about 1.3 min)

### The one great reason

**MARK:** So why go there at all? One reason is stronger than the others. Distance.

One Maximo screen sends many small questions to the database, one after the other. And every question pays for its own journey.

Here's an invented example. A screen sends a hundred and twenty queries. With the database next to the cluster, each trip takes one millisecond. In total, you wait about an eighth of a second. Nobody notices.

Now put the database in another cloud, twelve milliseconds away. The same screen waits almost one and a half seconds. The same database, at the same speed. Only the road is longer.

It's like shopping with a list of a hundred and twenty items, and driving home after each one.

So don't split them. Keep the cluster and the database in the same region, on any cloud where IBM supports both.

If your database stays ORACLE for years, your other ORACLE systems are already there, and you run OpenShift well, this cloud deserves a serious look. It also has two UK regions, in London and Newport.

If the reason is "we have credits to use", that isn't architecture. That's a voucher.

## Part 4 (263 words, about 1.8 min)

### Three traps in the templates

**MARK:** ORACLE publishes templates that build the network and the machines. They're useful, and they're maintained. They also have three traps.

Trap one is the default driver. A driver connects the cluster to ORACLE's storage and network. When we checked the template in December 2026, its default was made for OpenShift five. OpenShift five isn't in IBM's list for the suite. And the template doesn't check your release. So choose the driver from ORACLE's table, for the release you really use.

Trap two is a set of labels, called resource attribution tags. They're mandatory. ORACLE says the installation can fail if you create the cluster before the tags. So run the small tag template first.

Trap three is a small request that becomes a large disk. ORACLE's block volumes start at fifty gigabytes. Ask for five, and you can't get five. The suite creates many small volumes, so count them.

There's a limit on how many disks one machine can hold, too. ORACLE's page says up to thirty-two, and some machine types may allow fewer. A worker, one machine in the cluster, can run out of places for disks before it runs out of memory.

### Shared files

**MARK:** Storage needs one decision from you. The suite wants a disk for a single writer, and a place for shared files. ORACLE's block storage covers the first, not the second.

For shared files, OpenShift Data Foundation has the best evidence, because IBM's installer knows it. It costs more machines and more skills. ORACLE's File Storage is simpler. Ask IBM about it, and test it before you rely on it.

## Part 5 (168 words, about 1.1 min)

### The unit that halves your cluster

**MARK:** Now the size, and a unit that can halve your cluster without a single error message.

Most clouds count in virtual CPUs. ORACLE counts in a unit called the O C P U. On the usual Intel and AMD machines, one of those equals two virtual CPUs.

Go back to an invented load: seventy-three virtual CPUs at the peak. When we checked the template, it proposed three workers, each with six of ORACLE's units. That's eighteen, or thirty-six virtual CPUs. About half of what this load needs.

A better answer is nine workers, each with eight of those units. That's a hundred and forty-four virtual CPUs. Lose a third of them, and ninety-six are left. Still enough.

**CHALLENGER:** Nine workers in three zones, then?

**MARK:** Check before you draw it. ORACLE calls its separate data centres availability domains, and some regions have only one.

Inside each, there are three fault domains, separate groups of hardware. They protect you from a broken rack. They don't protect you from losing the site.

## Part 6 (270 words, about 1.8 min)

### Measure the database first

**MARK:** Before you choose a database service, measure the database you have.

The article has read-only queries for the version, the character set, the real size, and the paid options that ORACLE says were used.

Treat that last list as a question, not a verdict. It can show a feature that you don't have to pay for. Give it to your licence team. Don't send it to a supplier before they've read it.

If somebody says that licences are cheaper on ORACLE Cloud, they may be right. It still doesn't go into the business case until ORACLE confirms it in writing, for your contract.

And be careful with Autonomous Database, the version that runs itself. In June 2025, a user on IBM's community wrote that it's officially not supported. That's a user, not IBM. So ask IBM, for Manage nine point two.

### The offer that expired

**MARK:** Here's an invented organisation at the moment of decision. Nine hundred gigabytes of ORACLE data, a finance system already on ORACLE Cloud, and four OpenShift engineers.

It compared ORACLE Cloud with Azure. ORACLE Cloud sat next to the finance system. But Azure has a managed OpenShift, and running the cluster themselves meant forty-five extra hours a month. At an invented sixty pounds an hour, that's thirty-two thousand four hundred pounds a year.

It still preferred ORACLE Cloud. IBM's answer would take three weeks. The discount ended in two.

The team let the discount go. It used the three weeks to run the inventory, and found two database links that would have broken in either plan.

The offer date belonged to the seller. The support answer belonged to the project.

## Part 7 (139 words, about 0.9 min)

### Tomorrow morning

**MARK:** Tomorrow morning, send IBM one question with five parts: the suite version, the applications, the OpenShift release, the storage and the database.

Then run the inventory, on a copy. And measure the round trip to every system that would stay outside.

**CHALLENGER:** And while we wait for IBM?

**MARK:** Keep a second option alive. A project with one option isn't making a decision. It's waiting for permission.

### Close

**MARK:** ORACLE Cloud can be a good home for Maximo, when the database stays, the skills are there, and IBM has said yes to your version. Get that yes on paper.

The inventory script, the driver table and the checklist are with the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. The examples were invented and the pages were read in December 2026, so confirm everything for your own versions and your own contract.
