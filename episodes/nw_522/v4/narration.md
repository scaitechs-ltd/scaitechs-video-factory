# Tuning Maximo Manage on OpenShift: Pods, JVM, Database and Limits: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Asks the questions: Mei. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; IBM = "I B M"; JVM = "J V M"; CPU = "C P U"; ORACLE = "Oracle"; OpenShift = "open shift"; Liberty = "liberty"; AI = "A I". Read at about 150 words a minute.

Spoken words: 1432. Estimated runtime at 150 wpm: 9:33 plus a 20 s end card.

## Part 1 (90 words, about 0.6 min)

### Hook

**NARRATION:** Maximo is slow at nine in the morning, so somebody doubles the pods. The bill goes up. And at nine the next morning, Maximo is still slow.

More pods won't repair a slow query. More memory won't repair a busy processor.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, and the sources are in the article. The teams and figures in the examples are invented.

Today we're tuning Maximo Manage on OpenShift. We'll find out which limit slows it down first, and we'll change one thing at a time.

## Part 2 (177 words, about 1.2 min)

### Which setting first?

**ADA:** Which setting should you change first? None. First, you measure.

Take one busy hour, and measure five things for that same hour. How long do three fixed user actions take? How often is the processor held back? How much memory does Java still hold after it cleans up? How much time goes to the database? And how many database connections does each pod keep open? A pod is one running copy of Manage.

Then name the one limit that you've reached. Change only that, and do it on a test system first. If you can't name the limit, don't change anything.

**CHALLENGER:** Our pods use only forty per cent of the processor. So the processor can't be the problem, can it?

**ADA:** It can. An average hides short peaks. A pod can use up its share for a moment, and then it has to wait. That's called throttling. The pod looks healthy, but every user on it waits.

And if only one screen is slow, look at its query or its script first. That's probably not a platform problem.

## Part 3 (135 words, about 0.9 min)

### The right work in the right pod

**ADA:** Before you change a number, look at who shares a pod. If a heavy report runs beside fifty users, no memory setting solves that.

IBM calls it best practice to separate four kinds of work: screens, scheduled tasks, integration and reports. Each kind gets its own group of pods, called a server bundle.

But creating a bundle for scheduled tasks is only half the job. The screen pods must also stop running those tasks.

Be careful here on a live system. Before you take a task away from one bundle, check that another running bundle may run it. Otherwise it runs nowhere, and no pod shows an error. Escalations and integration queues depend on such tasks too. So one mistake can stop your interfaces quietly. After the change, look at what really ran, and when.

## Part 4 (329 words, about 2.2 min)

### Three numbers, three questions

**ADA:** A pod has a request and a limit. The request is what the cluster reserves for it. The limit is the most it can take. People often change both together, but they answer different questions.

The request decides where a pod can start. The processor limit decides who waits. And the memory limit decides who dies. A container that goes above its memory limit is stopped, and its users must log in again.

Now the warning for a live system. Most of these changes restart pods. The user's session lives in the pod, so people can lose unsaved work. Make the change in a quiet hour.

Before you raise a request, check that the machines have room. If they don't, the new pod waits and doesn't start. Before you lower a memory limit, compare it with the highest use that you've measured.

### Java needs room around it

**ADA:** Java keeps its objects in a space called the heap. But the pod needs memory outside the heap as well.

If nobody sets the heap, Java takes three quarters of the pod's memory. That comes from an IBM page for version eight of the suite, so check the real value in your own log.

Here's an invented pod with ten gigabytes. If Java takes seven and a half, and the rest needs almost two, only a little more than half a gigabyte stays free. That's very tight.

**CHALLENGER:** So we give Java more memory, and we're safe?

**ADA:** It depends on what you see. If the heap is stable but nearly full, raise the heap and the pod's limit together. If it grows every day, it may be a leak, and more memory only delays the stop. And if the pod was stopped while the heap was half empty, a larger heap makes it worse.

So never raise the heap alone. The pod could be stopped at the busiest moment. And don't copy old Java settings from Maximo seven. IBM warns that they may not apply to the suite.

## Part 5 (213 words, about 1.4 min)

### Count the connections

**CHALLENGER:** Fine. But surely two more pods can't hurt?

**ADA:** They can hurt the database. Each pod keeps its own open connections, and the database sees all of them together.

Take an invented system with eleven pods. The database accepts three hundred connections. At the peak, with an update running and a few reporting tools, the system needs two hundred and fifty-seven. That looks comfortable.

Now somebody adds four pods for the screens. The total goes to three hundred and twenty-nine. On a normal day, nobody may notice. But during an update, new pods can start before the old ones stop. Then the database could refuse connections at the worst moment.

So why not simply raise the limit in the database? Talk to your database administrator first. A higher limit needs memory. And on ORACLE, changing it means a restart of the database. That's not a small change on a live system.

Also ask why the connections are busy. A slow statement or a lock may be holding them. A bigger pool then only sends more waiting work to the database.

An older IBM guide, for Maximo seven point six, gives default values for this pool. It isn't confirmed that they still apply to Manage nine point two. So ask IBM before you change one.

## Part 6 (127 words, about 0.8 min)

### More, bigger or less

**ADA:** So you have three ways to get faster.

Add pods when every pod is busy, and the database isn't. Make pods bigger when they're throttled or short of memory. But when the time goes into a query or a script, do less work. That costs nothing extra on the platform, and it helps every user.

Don't plan on automatic scaling for the screen pods. When a pod is removed, its sessions go with it. The IBM pages that we read don't describe it for Manage, so ask IBM before you rely on it.

And look at the router, which sends each user to a pod. Leave its session cookies switched on. Without them, the next click can reach another pod, and that pod doesn't know the user.

## Part 7 (194 words, about 1.3 min)

### Five days, two changes

**ADA:** Let's follow an invented team for five days. Saving a work order takes almost five seconds at nine in the morning. In the afternoon, it takes less than two.

On day one, they only measure. The screen pods are held back in more than a third of the periods. On day two, they move a heavy report from nine to six in the morning. Saving drops to three point four seconds. On day three, they raise the processor limit of the screen pods from two cores to four. Now it takes one point nine.

On day four, they change nothing.

**CHALLENGER:** Nothing? That sounds like a lost day.

**ADA:** It's the day that proves the result. One good morning can be luck. The numbers stayed the same, so on day five they recorded the change and kept it.

They had wanted to double the pods. The report would still have been there at nine.

In real life, try this on a copy first, and wait for the same weekday. And never run a load test on the live system. Don't tune during an update either. Wait until the new version has shown you one normal week.

## Part 8 (167 words, about 1.1 min)

### Tomorrow morning

**ADA:** Tomorrow morning, don't tune anything. Choose three actions that your users do every day, and time them in the busy hour. Then ask your database administrator two questions. How many connections did we use at the peak? And how many can we have?

Save those numbers for a normal week. Without them, nobody can say what slow means.

AI can summarise a log or compare two weeks for you, if you remove names and records first. But never let it change production by itself.

Settings and defaults change between versions, so check the official page before you decide. The article on the SCAITECHS website has the full checklist, and the queries to count your connections. We didn't run those queries for the article, so try them on a test system first.

### Close

**ADA:** No limit named, no change.

**NARRATION:** Thanks for watching. The teams and figures were invented. The connection pool defaults for Manage nine point two are not confirmed. Test every change outside production, and keep a way back.
