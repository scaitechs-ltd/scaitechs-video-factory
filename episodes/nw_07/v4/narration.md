# Maximo Application Suite 9.2 on Google Cloud: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1413. Estimated runtime at 150 wpm: 9:25 plus a 20 s end card.

## Part 1 (105 words, about 0.7 min)

### Hook

**NARRATION:** There's a real, public guide that installs Maximo Application Suite on Google Cloud. Red Hat wrote it, and edited it as recently as March 2026.

It names OpenShift four point one four as the latest release that Maximo supports. In December 2026, IBM's list starts at four point one eight.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

So can you run nine point two there? I'll show you what's documented, what only IBM can tell you, and how to prove the rest in ten weeks, without betting the company on an old web page.

## Part 2 (181 words, about 1.2 min)

### What we know, and what we don't

**MEI:** The suite runs on Red Hat OpenShift, the platform that runs programs in containers. And OpenShift does run on Google Cloud. That part is solid.

The suite on top is less clear. Until December 2024, IBM's catalog pages gave Google Cloud as an example of a place where the suite runs. The newest pages leave the list of examples out, and point to IBM's compatibility reports.

That's a change in a web page. It isn't a statement that support has ended.

There are two more signs, and they point in different directions. IBM's installation code accepts Google Cloud as a provider. But IBM's technical overview names only IBM Cloud, AWS and Azure as examples.

We found no IBM page that confirms nine point two on Google Cloud. We found none that excludes it.

So the old guide proves the idea. It doesn't prove your version.

**CHALLENGER:** Google has its own Kubernetes service. Why not just use that?

**MEI:** Because it isn't OpenShift. Kubernetes is the engine inside OpenShift, but the suite needs the whole car. Google Kubernetes Engine is not an option here.

## Part 3 (247 words, about 1.6 min)

### Two ways in

**MEI:** You have two ways to get OpenShift there.

The first is OpenShift Dedicated. Red Hat runs the cluster, inside your own Google Cloud project. You run the suite. You pay Google for the machines, and OpenShift is paid to Red Hat or through Google's marketplace.

The second is to run OpenShift yourself. You control every date and every setting. The nights and the repairs are yours too.

The first suits people who want to run Maximo, not clusters. The second suits people who already run OpenShift well.

If you choose the first, show your security team one rule before they find it alone. Red Hat must have administrator rights in that project, at all times. So give the cluster a project of its own, with nothing else in it.

### What managed leaves with you

**MEI:** And read the small print about backups. Red Hat saves the cluster's own objects every hour, day and week. It doesn't save the persistent volumes, the disks where your data lives.

Your DB2 data, if it's in the cluster. MongoDB. Your attachments. All of that is on those disks, so all of that is your backup.

One more surprise belongs in your calendar, or rather, outside it. If a serious security problem puts the cluster at risk, Red Hat's page gives you forty-eight hours to move to the fixed version. After that, the cluster can be updated automatically.

Agree now, with the business, how a change like that works. Hour forty-seven is a poor time to introduce yourselves.

## Part 4 (244 words, about 1.6 min)

### Storage is the part to prove

**MEI:** If I could test only one thing, it would be storage.

The suite needs two kinds. One for a single writer, like a private notebook. And one that many programs can write to together, like a whiteboard.

On IBM Cloud, Azure and AWS, IBM's installer recognises the storage and proposes it. For Google, it lists nothing. You choose by hand, and nobody checks for you.

The notebook is Google's Persistent Disk. The whiteboard is a service called Filestore.

Filestore has several levels, and the level matters. Basic and Zonal don't survive the loss of a zone, which is one separate location inside a region. Regional does.

Google now lists the two Basic levels as legacy. An old example may lead you straight to one. For production, start your questions with Regional. Check that your storage driver can create it, and ask IBM whether Filestore is accepted.

### A test you can run

**MEI:** Then test it, before you install anything.

The article has a small file that starts two pods on two different machines. A pod is the smallest unit OpenShift runs. Each pod writes one file to the shared disk, and then looks for the other one's file.

If both pods see two files, you have a whiteboard. If one reports "permission denied", you've learned something valuable, before the installation instead of during it.

It creates real storage, and that costs money. So use a test cluster, delete it afterwards, and look in Google's console to be sure it's gone.

## Part 5 (207 words, about 1.4 min)

### Six looks fine, until it doesn't

**MEI:** Now, how many machines? Here's an invented example. Maximo needs seventy-three virtual CPUs at its peak. Each worker, one machine in the cluster, has sixteen.

Red Hat notes that about one of those is reserved on each worker. So count fifteen.

Two workers in each of three zones makes six. Six times fifteen is ninety. More than seventy-three. Lovely. Order them.

Now lose a zone. Four workers are left, and four times fifteen is sixty. Too small, on the worst possible day.

With three in each zone, you buy nine. Lose a zone, and you still have ninety.

**CHALLENGER:** Red Hat has a minimum number of workers. Can't we start from that?

**MEI:** You can start there, but you can't stop there. With several zones in your own project, the minimum is three workers. That's the minimum for the platform to live. It isn't a size for Maximo.

### One choice you can't undo

**MEI:** And decide on the place early. Red Hat says that the region, and the choice between one zone and several, can't be changed after the cluster is built.

Its list shows one Google Cloud region in the UK, London. If your recovery site must be in the UK too, you need an answer to that before the first cluster, not after.

## Part 6 (264 words, about 1.8 min)

### Ten weeks, three gates

**MEI:** So how do you go from "perhaps" to "yes"? With a proof that is allowed to say no. This plan is an illustration, so change the weeks to fit your team.

Weeks one to three: written answers from IBM and Red Hat. That's gate one.

Weeks three to five: the cluster, the storage test and the core of the suite. Gate two.

Then Maximo Manage, with a copy of your database.

And in weeks eight to ten, be unkind to it. Give it load. Take away a zone. Restore a backup. That's gate three.

Here's how a gate earns its place, in another invented case. A team liked Google Cloud for its analytics. In week two, IBM's answer arrived. It covered Maximo Manage, but not one of the two extra applications in the plan.

The team stopped. It kept analytics on Google Cloud, ran the suite where every application was covered, and sent a nightly extract across. The lesson cost two weeks.

Remember that ending. Good analytics on Google Cloud doesn't need Maximo on Google Cloud. Sometimes a data feed is enough.

**CHALLENGER:** And if we pass gate one, can we just follow the Red Hat guide?

**MEI:** Follow the idea, and change three details. The playbook it runs, the recipe that installs the suite, no longer exists under that name, so use the current one. Take the OpenShift release from IBM's current catalog. And use a dated catalog, so production gets exactly what you tested.

Also set the suite channel to nine point two yourself. In December 2026, the default is still nine point one.

## Part 7 (165 words, about 1.1 min)

### Tomorrow morning

**MEI:** Tomorrow morning, write one message to IBM. Don't ask, "Is Google Cloud supported?" That question gets you a friendly answer to something you didn't need to know.

Ask this instead. Is suite nine point two, with these applications, supported on OpenShift Dedicated on Google Cloud?

Then add the details. The OpenShift release, and whether the suite's own OpenShift entitlement applies. Filestore for shared files, and Persistent Disk for DB2. The database engine, and where it may run. And how IBM and Red Hat share a support case.

While you wait, run the storage test. It needs only a test cluster and a little patience.

### Close

**MEI:** Google Cloud isn't a wrong answer. It's an answer with fewer signposts, so you bring your own torch.

The test file, the storage table and the questions are with the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. The examples were invented and the pages were read in December 2026, so confirm your own combination with IBM and Red Hat.
