# From Maximo 7.6.1.2 to OpenShift: The Platform Work Around the Upgrade: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Asks the questions: Mei. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; IBM = "I B M"; DB2 = "D B two"; MongoDB = "MON-go D B"; OpenShift = "open shift"; WebSphere = "web sphere"; AI = "A I". Read at about 150 words a minute.

Spoken words: 1500. Estimated runtime at 150 wpm: 10:00 plus a 20 s end card.

## Part 1 (95 words, about 0.6 min)

### Hook

**NARRATION:** The database is ready. The upgrade team is ready. And nobody can start, because a partner hasn't changed one line in a firewall list.

An upgrade can't begin until it has somewhere to run.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, and the sources are in the article. The teams and figures in the examples are invented.

Today we're moving from Maximo seven point six point one point two to OpenShift. We'll look only at the platform: what to ask for first, how to build it, and how to prove that it works.

## Part 2 (179 words, about 1.2 min)

### Check the path first

**ADA:** Before you order anything, check that your path exists.

IBM publishes a worked example, from version seven to version nine. It installs a new suite on OpenShift, and connects Maximo Manage to the existing database, or to a restored copy. The first start upgrades that database. After that, the old system can't use it any more. So work on a copy, and keep the same database engine.

**CHALLENGER:** So we can go straight from seven point six point one point two to nine point two?

**ADA:** That isn't confirmed. We didn't find an IBM sentence that names this pair.

An IBM guide does name seven point six point one point two as a starting level, but that guide was written for version eight. Several independent sources say the same for version nine. That's a good sign, but it's not a yes from IBM.

So treat the direct route with care, because it may be wrong. Ask IBM Support in writing. Give them your source level, your target release and your list of add-ons. And do it before you order a cluster.

## Part 3 (250 words, about 1.7 min)

### The quiet jobs of an old server

**ADA:** Now look at your old servers. A WebSphere server does more than run Maximo.

Over the years, it has also become a file share, a mail sender, and a home for small scripts that run at night. Partners trust its address. It holds certificates that somebody installed long ago.

None of this moves by itself. So write down every quiet job, and give each one a decision. Move it, replace it, or retire it.

Look at the scheduled scripts, the shared disks and the open connections. Then look at the connections again at night, and at month-end. Some systems only call once a month.

### Ask before you build

**ADA:** In IBM's small example, the cluster takes about one hour, and the suite two to three hours. A firewall change can take weeks, and you can't make it faster.

So the order of work is not the order of installation. In the first week, send four requests: network, names, storage and rights. Rights means the keys and licence files that let you download and run the software.

One of these can't wait at all. OpenShift uses its own address ranges inside the cluster, and they mustn't overlap with systems that it has to reach. Red Hat says that the service range can't be changed after installation. So get a written yes from the network team before the first build.

And ask if the cluster may download from the internet. If it may not, you need a private copy of the images, and that's a larger job.

## Part 4 (176 words, about 1.2 min)

### Three ways to build

**ADA:** There are three ways to get a platform.

You can start with one cluster and let it grow. It's quick, but the early mistakes stay. Or someone else runs it for you. That's less platform work, and also less control over dates.

The third way is to learn, and then rebuild. You make a small cluster, and you make your mistakes there. You correct the files that describe it. Then you build the real clusters from those files.

**CHALLENGER:** That sounds like paying for the same work twice.

**ADA:** You do pay for more machines, and for longer. But think about what you get. The build is proved twice, and your team has practised it before the day a cluster is lost.

There's a technical reason too. IBM's operator catalog is the dated list of tested versions, and it belongs to the whole cluster. If test and production share one cluster, a test update is also a production update.

So our view is this: for most teams that run their own platform, the first cluster is a classroom.

## Part 5 (321 words, about 2.1 min)

### Six gates

**ADA:** When is a platform ready? Not when the installer has finished. It's ready when it passes six gates, and each gate has a proof that another person can repeat.

First, the cluster is healthy. Second, storage works: one test pod writes a file, and another one reads it. A pod is simply a small running unit in the cluster.

Third, the routes are open. Fourth, a normal user signs in through the company sign-in, not only the first administrator.

Fifth, the rehearsal can't reach live systems. Your database copy still knows the live mail server and the live partners. So block those routes in the network before the copy arrives. To test the block, try to connect from a pod. The connection must be refused. Never test it with a real order or a real message. If the block fails, the partner receives it.

Sixth, a backup has been restored. A green backup job is not a proof. Open the suite from the restored copy, and write down how long it took. Do this on a cluster that you can afford to lose, never over your only good system.

**CHALLENGER:** The network team tested the route and closed the request. Isn't that enough?

**ADA:** It depends where they tested it from. In an invented team, one interface failed in the first rehearsal. The route had been tested from an administrator's laptop. But traffic from the cluster left through another address, and the firewall didn't know it.

So test every route from a pod. A test from a laptop only proves that the laptop works.

### One limit to know

**ADA:** IBM's backup command has limits. It covers MongoDB Community Edition and DB2 only when they run inside the cluster. And IBM's restore doesn't yet support every kind of DB2 inside the cluster, so ask about yours. If your database is outside, it needs its own backup. And a backup that never leaves the cluster can be lost with it.

## Part 6 (235 words, about 1.6 min)

### Two weeks that weren't there

**ADA:** Here's a small invented plan, and it's not a guide to your own time. A team expects one week for the partners' firewall lists, and then four weeks to build and to pass the gates. Five weeks.

But one partner needs three weeks to change one list. So the platform is ready after seven weeks, two weeks late.

Now start both on the same day. The slow partner still needs three weeks, but the build is running at the same time. The platform is ready after four weeks. Nobody worked faster. They only asked earlier.

One thing can't run at the same time. The address ranges must be agreed before the build starts.

### Not too early

**CHALLENGER:** Then why don't we build everything now, and let it wait?

**ADA:** Because a cluster gets older while it waits. OpenShift versions come to the end of their support. A new DB2 twelve without a licence file runs as a thirty-day trial, and that can stop a rehearsal in the middle of user testing.

Your rights to run seven point six may end too. IBM has announced the end of dual support in twenty twenty-seven. Ask IBM in writing for the exact day, and for your rights after it.

So on the day you build, put three end dates in one shared calendar: OpenShift, the licence and the first certificate. Versions and support dates change, so check the official page before you decide.

## Part 7 (244 words, about 1.6 min)

### Keep the way back

**ADA:** One more thing belongs in the platform plan, and that's the way back. An upgraded database can't return to seven point six. Your way back is the old system, so keep it whole.

Never connect the new suite to the live database. Give it the address of the copy, and let a second person check. Take the last copy only after users, interfaces and scheduled tasks have stopped. Work that's saved after the copy isn't in the new system. And never let both systems send messages.

The easy way back ends when users save work in the new suite. After that, going back means losing that work, or entering it again. So agree before that night who decides, and at what time.

### Tomorrow morning

**ADA:** Tomorrow morning, do two small things. Write to IBM Support about your exact version pair. Then open one old server, and list what it does besides running Maximo. Each line needs an owner and a decision.

AI can help you to sort those notes, if you remove passwords, names and addresses first. But it can't confirm what IBM supports.

The article on the SCAITECHS website has the six gates, the checks and the full list for your first rehearsal.

### Close

**ADA:** Ask early, build twice, and test from the inside.

**NARRATION:** Thanks for watching. The teams and figures were invented. The direct step from seven point six point one point two to nine point two is not confirmed, so ask IBM before you plan it.
