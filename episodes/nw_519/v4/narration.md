# Where to Run MongoDB: Own Cluster, Atlas, or a Compatible Service: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Asks the questions: Mei. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; MongoDB = "MON-go D B"; DocumentDB = "document D B"; IBM = "I B M"; AWS = "A W S"; DB2 = "D B two"; SQL SERVER = "sequel server"; PostgreSQL = "post-gres Q L"; Azure = "AZH-er"; AI = "A I"; ORACLE is read as a word. Read at about 150 words a minute.

Spoken words: 1428. Estimated runtime at 150 wpm: 9:31 plus a 20 s end card.

## Part 1 (92 words, about 0.6 min)

### Hook

**NARRATION:** The team ordered DocumentDB, because DocumentDB was on the list. The first sign-in worked. Then an update came, a fault appeared, and nobody could say who supported it.

They had bought the right word, and the wrong product.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, and the sources are in the article. The teams and figures in the examples are invented.

Maximo Application Suite needs MongoDB. But it doesn't have to sit in your cluster. Let's compare the places, find the traps, and see how to move without losing data.

## Part 2 (209 words, about 1.4 min)

### Change the place, not the kind

**ADA:** Start with one simple rule. You can change the place, but not the kind.

IBM's catalog page says that the suite can use any type of MongoDB instance. It names two hosted examples: IBM Cloud Databases for MongoDB, and MongoDB Atlas, the service of MongoDB itself.

One compatible service is certified. It's Amazon DocumentDB, and only with engine version five point zero point zero.

DB2, ORACLE, SQL SERVER and PostgreSQL can't take this role. The suite speaks the MongoDB language, and expects documents.

**CHALLENGER:** But if another service accepts the connection, and sign-in works, isn't that enough?

**ADA:** No. "It connects" and "IBM supports it" are two different sentences.

A test can find a problem. It can't make a combination supported. IBM says that a service which isn't in its compatibility report isn't supported. So check the official page for your exact release. The versions I mention were read on the twenty-sixth of December twenty twenty-six.

### Two names, two products

**ADA:** Now, the name that caught our invented team. Azure DocumentDB and Amazon DocumentDB are different products, with different engines. IBM's certification is for the Amazon one.

And Azure Cosmos DB? Microsoft itself says that it can't be used here.

So write the full product name and the version in your design, and attach IBM's answer.

## Part 3 (199 words, about 1.3 min)

### In the cluster

**ADA:** For a small suite without a database team, start in the cluster. IBM's installer creates a MongoDB there by default. It's close to the suite, and one team sees everything.

**CHALLENGER:** Then why would anybody move it out?

**ADA:** Because of shared fate. If the cluster is lost, MongoDB is lost with it.

And listen to this one, because it can cost you your data. IBM's backup tool keeps its copies in the same cluster, unless you switch on the upload. Lose the cluster, and you can lose the database and its backup together. So send every backup to a place outside.

Also spread the three members over three nodes, and over three zones if you have them.

Move it outside when you have a reason that you can name. That can be a recovery target, a company rule, or people who already run MongoDB well.

### On your own servers

**ADA:** You can also run it on your own servers. That gives you the most control and the most work. It fits a company with several MongoDB systems and people on call. You build the servers, the copies between them, the backup, the certificates and the alerts. For one small database, it's a lot to carry.

## Part 4 (220 words, about 1.5 min)

### Atlas and the version trap

**ADA:** Atlas runs MongoDB itself, so behaviour is the smallest worry. The provider does the backup and the patches.

But look at the borders. Which region? Who may see the data? And which network route? Open the route only to your cluster, never to the whole internet.

There's a gap in the backup too. The provider copies only MongoDB. In version nine point two, your users live in the Manage database. That one needs its own backup, close to the same time.

The real trap is the version. Atlas has a setting that upgrades automatically to the latest version. You can't choose which one it takes. IBM's list names seven point zero and eight point zero. Atlas already offers nine point zero, and that isn't on the list.

So choose a fixed major version that IBM certifies, and do it on the first day. The way back from automatic upgrades is open only for a short period after a new major release. The free clusters, and some other types, have no choice of version at all.

A fixed version isn't for ever, either. Atlas writes to you at least six months before a version ends. If you do nothing by the date in the message, it upgrades the cluster itself. Send those messages to a team mailbox, not to one person.

## Part 5 (177 words, about 1.2 min)

### Another engine answers

**ADA:** Amazon DocumentDB can make sense when everything else is already on AWS. But it's another engine that accepts MongoDB drivers.

IBM's performance wiki says that it can serve the suite core and the licence service. It also warns about functional differences, and names one special setting for retrying writes. AWS lists the differences, so read that page for your engine version. The suite is a finished product. If one of its queries fails, you can't rewrite it.

### Distance

**ADA:** Wherever you go, measure the distance. A program often asks a database many small questions to build one answer.

Imagine a screen that asks twenty, one after the other. At one millisecond for each trip, you wait twenty milliseconds. At forty milliseconds, you wait eight hundred. The database is equally fast in both cases. Only the road is longer.

So keep MongoDB in the same region as the cluster. And measure from a pod, not from your laptop. Remember the firewall too. If a network change closes the route, the suite stops, just as it would with a broken disk.

## Part 6 (115 words, about 0.8 min)

### Hours, not only the bill

**CHALLENGER:** A managed service costs money every month. Is it really cheaper?

**ADA:** Not always. Count the hours as well as the bill. Here's an invented team of three.

In the cluster, they spend sixty hours a year on updates, restore tests, alerts and certificates. With a managed service, they spend thirty-two. That's twenty-eight hours saved.

They put a price on those hours, and compare it with the yearly bill. For one small database, the bill may be higher. For six databases, the managed service may be the better choice.

But notice what didn't fall to zero. The restore test. A provider can keep a perfect backup, and your suite can still fail to start from it.

## Part 7 (275 words, about 1.8 min)

### Moving without losing data

**ADA:** You don't have to decide for ever. You can move later, as a planned change with a short stop.

First, check the target on IBM's list. That step can stop the plan. Then rehearse in test. Make a backup, and prove that you can restore it.

Next, stop the suite, and only then copy the data. Use copy steps that IBM has confirmed.

**CHALLENGER:** We already have IBM's backup tool. Can't we back up here and restore there?

**ADA:** Not to an outside MongoDB. IBM's restore guide says that the tool can't restore to an external or Enterprise MongoDB. So that backup isn't your way out of the cluster. Ask IBM for the steps before you need them, and don't copy anything until IBM has confirmed them.

Keep the MongoDB version the same, if the target offers it. And don't upgrade the suite in the same window. Make sure that the suite trusts the new server's certificate authority before the switch. And change the connection only in the suite's own configuration, with IBM's documented steps.

Then agree on the way back. After the first change in the new place, the old copy is out of date. If you go back, you lose that change. So test sign-in and licences first, and decide "stay" or "go back" before you let users in. Keep the old copy until an agreed date.

### Before you leave a provider

**ADA:** One more warning, for the day you leave. In Atlas, deleting a cluster also deletes its snapshots, unless you choose to keep them, or a compliance policy holds them. So have your own full copy in a standard format. Restore it somewhere else first. Only then delete anything.

## Part 8 (141 words, about 0.9 min)

### Tomorrow morning

**ADA:** Tomorrow morning, open your design and find the database line. Does it give the full product name, the version, and the date of IBM's report? If not, complete it.

Then ask two questions. Is our backup stored outside the cluster? And if MongoDB is already hosted, who decides when its version changes?

AI can help you write the questions for IBM. It can't tell you what IBM supports, and it can mix the two DocumentDB products.

The article on the SCAITECHS website has six questions to settle in writing, before you sign.

### Close

**ADA:** Choose the place that you can support, and the backup that you can restore.

**NARRATION:** Thanks for watching. The teams, hours and waiting times were invented. Versions, prices and support change, so check the official pages for your exact release. Prove a restore before you move or delete any data.
