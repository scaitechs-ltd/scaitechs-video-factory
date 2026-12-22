# Where to Host Maximo Application Suite 9.2: the Hosting Map: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1376. Estimated runtime at 150 wpm: 9:10 plus a 20 s end card.

## Part 1 (96 words, about 0.6 min)

### Hook

**NARRATION:** Three big clouds. Three managed OpenShift services. And in the lists we checked in December 2026, each one has a single region in the UK.

All three are in London.

So if your recovery site must be in a second UK region, three famous names leave the table before anybody opens a price list.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll get a map of eight places to run Maximo Application Suite nine point two, and a one-hour meeting that cuts eight to two.

## Part 2 (202 words, about 1.3 min)

### The rule under the map

**ADA:** One rule explains the whole map. The suite doesn't run on a cloud. It runs on Red Hat OpenShift, the platform that runs programs in containers.

So don't ask, "Which cloud?" Ask, "Where can I run an OpenShift release that IBM supports, with storage the suite can use?"

IBM's catalog of the seventeenth of December 2026 lists OpenShift four point one eight to four point two two.

Red Hat announced OpenShift five in November. It isn't in that list. Your cloud provider's menu may offer it with a cheerful button. Leave the button alone.

Think of four layers. The suite. The storage. OpenShift. And the place, with its country and its contract. You need one written answer that covers all four.

**CHALLENGER:** But IBM says the suite runs anywhere OpenShift runs, doesn't it?

**ADA:** It did say that. Catalog pages up to December 2024 said the suite will run anywhere you can run a supported OpenShift release, on the common AMD sixty-four processor type.

The newest pages don't repeat it. They send you to IBM's compatibility reports, and say that services not listed there are not supported.

So the report for your exact versions is the answer that counts. A sentence from 2024 isn't.

## Part 3 (328 words, about 2.2 min)

### Eight places

**ADA:** Now walk around the map. I'll tell you how much public evidence we found for each place. That's evidence, not quality.

Start at home, in your own data centre. Choose it when data can't leave the building, when the site is disconnected, or when you already run OpenShift well. In return, you own the hardware, the second site and every upgrade.

Next, Azure and AWS. Both have a managed OpenShift, a published design, and storage that IBM's installer recognises. Most teams end here, for a simple reason: their network and their skills are already there.

IBM Cloud is also well documented. IBM's own tool can create the cluster for you.

Google Cloud has a Red Hat guide for the suite. It was published in October 2024, and it still names an OpenShift release that has left IBM's current list.

ORACLE Cloud supports OpenShift, but you run it yourself. ORACLE's published design is for version eight of the suite. IBM Consulting announced a managed Maximo service there in 2026, without naming nine point two.

Then there's software as a service, where IBM runs everything. It needs a DB2 database. If yours is ORACLE or SQL SERVER, a guide by AWS and IBM says that you convert it first.

And the eighth place is a partner who hosts it for you. There, everything depends on the partner.

### A name to check

**ADA:** One warning about old documents. You may read about a Dedicated version of the suite, run by IBM. IBM's life cycle page gives the twenty-fourth of May 2024 as its end of marketing. It can no longer be ordered.

If your plan has that word in it, your plan has a hole in it.

**CHALLENGER:** So if IBM's tools don't cover a cloud, it's not supported?

**ADA:** No. Those are two different things. It means the public tools don't help you there. You choose the storage by hand, and you carry more of the proof.

Whether it's supported is a question for IBM, in writing.

## Part 4 (157 words, about 1.0 min)

### Five filters

**ADA:** Most teams begin with a scoring sheet. Forty rows, weights, colours. Begin with a filter instead. A filter is pass or fail, and it's much harder to argue with.

First: may the data be in this country? Include the backups and the second site.

Second, the critical one: does IBM support this exact combination, for the applications you plan to use?

Third: is your database engine supported there?

Fourth: can every integration reach it fast enough?

Fifth: do you have the people to run it?

One failure, and the option is off the map. However attractive its price is.

The first filter catches people, because two words sound alike. Zones, and regions. Three zones protect you from losing a building. They don't protect you from losing the region.

And a cloud region isn't enough by itself. The OpenShift service has to be offered in it. For Azure, the article has a read-only command that lists those regions.

## Part 5 (245 words, about 1.6 min)

### From eight to two

**ADA:** Let's use the filters on an example. It's invented.

An organisation has five hundred and twenty people working at the same time at its peak. Its database is ORACLE. All data stays in the UK, with recovery in a second UK region. It has three platform engineers, and an Azure network.

IBM Cloud, Google Cloud and AWS fall at the first filter. One UK region each.

Software as a service falls on the database, because the ORACLE data would need a conversion first.

Their own data centre falls on people. Three engineers aren't enough for this team.

No partner was on the table.

Two places are left. Azure, where the team checked that the OpenShift service exists in both UK regions. And ORACLE Cloud, with regions in London and Newport.

Neither has won yet. Azure needs an answer about ORACLE on virtual machines. ORACLE Cloud needs a written answer on support.

But look at what the team didn't do. It didn't calculate a price for the six others.

### The size is almost the same

**ADA:** Then it sized the two. The load needs seventy-three virtual CPUs. Each worker, one machine in the cluster, has sixteen. And the system must survive the loss of one zone out of three.

Three workers in each zone makes nine. Lose a zone, and six are left. That's ninety-six virtual CPUs, above the seventy-three it needs.

Nine workers here, about nine workers there. That's why price lists rarely decide this. People, support and the way out do.

## Part 6 (171 words, about 1.1 min)

### Two expensive mistakes

**ADA:** Now the mistake that costs the most, in another invented case.

A team signed a three-year commitment with a cloud provider. Then it asked IBM about the combination.

Somebody had read, "certified for OpenShift", and heard, "the suite is supported there". Those are two statements, by two companies.

The repair is only a change of order. Ask IBM first. Sign second.

**CHALLENGER:** We already have a test cluster. Can we just check that?

**ADA:** Yes, and it takes about two minutes. The article has four read-only commands. They show the OpenShift release, the processor type and zone of each worker, the platform, and the storage classes.

A storage class is a named kind of disk that the cluster can hand out. The suite needs one that many programs can write to together, and one for a single writer.

Here's the second mistake. The command shows you names, not abilities. A class called "shared files" may not be shared at all. IBM says its installer can't verify that either. So check the storage documentation.

## Part 7 (177 words, about 1.2 min)

### Tomorrow morning

**ADA:** Tomorrow morning, do two things.

Book one hour with the people who know the data rules, the database, the integrations and the platform. Take the five filters, and allow only pass, fail, or "to confirm". There's a workbook with the article that calculates the result. The answers inside are the invented example, so replace them with yours.

Then write one message to IBM. Name the suite version and every application. Name the OpenShift release, and who operates it. Name both storage classes, the database, and the regions for production and recovery. Ask for the compatibility report and a written answer.

It's a boring email. It may be the cheapest insurance in the whole project.

### Close

**ADA:** So, filter before you score. Ask before you sign. And check the second region before you fall in love with the first.

The full map, the commands and the workbook are with the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. The examples were invented and the lists were read in December 2026, so check IBM's current reports for your own versions.
