# What Published Maximo Application Suite Upgrades Teach, and How Far to Trust Each Lesson: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1385. Estimated runtime at 150 wpm: 9:14 plus a 20 s end card.

## Part 1 (87 words, about 0.6 min)

### Hook

**NARRATION:** Two teams finish an upgrade. Both report the same thing: thirty weeks. Both are telling the truth.

And one of them took forty-eight.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

I invented those two teams, and we'll come back to their arithmetic. What you'll get is a way to weigh everything you read about Maximo upgrades. Eight public lessons, sorted by how far you can trust them, and a cheap test for the ones you can't.

## Part 2 (155 words, about 1.0 min)

### Who says so?

**MARK:** Search for upgrade advice, and you'll find IBM pages, forum posts, partner blogs and success stories. On the screen they all look alike. They don't weigh the same.

IBM's documentation is strong on what's supported, and in which order. It says very little about a wet Tuesday in week nineteen.

A community post is the opposite. It's rich in real life. But the author may have started from another release, on another database, with ten customisations, when you have three hundred.

Partner articles are good at showing how a step looks in practice.

And success stories? Read them for ideas. Never for durations. A success story leaves out what went wrong. That's what makes it a success story.

Even an IBM page can be old. The guide that lists the supported seven point six levels still talks about versions eight point eight, eight point ten and eight point eleven. So always look for the date.

## Part 3 (208 words, about 1.4 min)

### Three lessons to plan on

**MARK:** Three lessons come from IBM's own documentation. Build your plan on them.

One. You build new, then activate on a copy. The suite goes onto OpenShift, the container platform it runs on. You copy the seven point six database, and activate Maximo Manage on that copy. The old system isn't touched. So you can rehearse as often as you like.

Can you go directly from version seven to version nine? IBM's command line documentation has a worked example that does exactly that. But neither that page nor the guide names nine point two. So ask IBM for a written answer, for your exact pair of releases.

Two. Every Java class is work. Manage nine point two runs on Java 25, and IBM asks customers to recompile their custom code, upgrade their add-ons, and retest reports and integrations. Build all of it in the first month. A failed build in month one is information. In month six, it's a delay.

Three. Updates never stop. Version nine point one came in June twenty twenty-five, nine point two in June twenty twenty-six, and new catalogs arrive about every month. A catalog is IBM's dated list of versions that belong together. So plan a team that updates, not a project that ends.

## Part 4 (281 words, about 1.9 min)

### Five lessons to test

**MARK:** The next five are different. Four come from people on the IBM Community, and one from an IBM support note. All of them are credible. None of them proves that you'll have the same problem. So each one gets a cheap test.

The first is about encryption keys. Maximo uses them to protect stored passwords. If you don't give it keys, the first activation creates new ones. In one public thread, that's how the stored passwords were lost, and the thread ends without a solution.

Test that one first, because the damage is hard to undo. After rehearsal one, check that one connection can still sign in. An experienced practitioner in that thread advises setting known keys at installation, and not relying on generated ones.

The second is about quiet settings: the time zone, the rule for upper and lower case, and the collation, which is how the database sorts and compares text. If they differ between old and new, a migration can fail without any message. Compare them before the copy. It takes ten minutes, and the queries are in the article.

The third says that rebuilding integrations takes more time than anything else. It may, or it may not. Rebuild two interfaces completely, and count the days. Now you have a number of your own.

The fourth is a known stop in the database update, on DB2, for nine point two and some nine point one releases. IBM's note tells you which column to check. So check it before you start.

And the fifth is for clusters without internet access. There, an upgrade can fail when a supporting service jumps a version. Compare each one with the release notes.

## Part 5 (223 words, about 1.5 min)

### From a post to a decision

**MARK:** Notice the pattern. Read it, and note the date. Ask if it fits your release, your engine and your size. Weigh who says it. Run one cheap check. Then decide, and write it down.

**CHALLENGER:** That's a lot of ceremony for a forum post.

**MARK:** It's a few minutes. Now the alternative, in an invented case. A team reads a post about a defect in maps, and spends three weeks preparing for it.

They did have the map product installed. But nobody had opened a map for two years.

Those three weeks would have paid for a full interface test. So today they ask one question first. Do we use the thing that broke?

### When experts disagree

**MARK:** Sometimes two careful people give you opposite advice. One goes straight to version nine. The other stops halfway, to split the Java work.

One cleans all the data first. The other moves everything, and cleans later.

Usually, both are right about their own system. So look for the difference between the systems before you choose a side.

Here's our reading, and it's only an opinion. Go direct, if IBM confirms it. A stop in the middle costs you a second round of rehearsals, tests and cutover. On data, first clean what would stop the update. And if you want to change the database engine, do it before or after. Never together.

## Part 6 (180 words, about 1.2 min)

### The arithmetic of thirty weeks

**MARK:** Back to our two invented teams.

Team A has twenty-five custom classes and scripts, and four interfaces. It started the clock at the first workshop. Thirty weeks later, it was live. So thirty means thirty.

Team B has two hundred and forty classes and scripts, and twenty-two interfaces. It started the clock when the suite was already installed. Eighteen weeks of discovery and installation had gone before, and nobody mentioned them. So its real duration is forty-eight weeks.

The headline is the same. Now imagine a manager with a system like Team B's, who reads only the headline. The plan says thirty weeks. On the first day, before anybody has done anything wrong, it's eighteen weeks short.

**CHALLENGER:** So should I ignore every duration I read?

**MARK:** Unless it comes with five facts. The start and target releases. The size of the database, and the engine. The number of custom classes and scripts. The number of interfaces. And what the clock includes.

If one of those is missing, you haven't found a benchmark. You've found an anecdote with a number in it.

## Part 7 (155 words, about 1.0 min)

### Mistakes

**MARK:** Three habits to drop.

The first is collecting advice without dates. A sentence that was true for version eight can be quite wrong for nine point two.

The second is treating a warning as a fact about your system. It's a fact about somebody else's. Yours needs a test.

The third is the opposite: ignoring a warning because it's "only a forum". That's often where people write down what surprised them. Give it ten minutes in a rehearsal.

### Tomorrow morning

**MARK:** Tomorrow morning, take the upgrade plan you have, and look for every number and every warning that came from outside.

Beside each one, write three things. The source, its date, and whether it fits your system. If you can't find the source, you've just learned something about the plan.

Then pick the two cheapest tests. I'd take the encryption keys, and the database settings. One belongs in your first rehearsal. The other you can do before lunch.

## Part 8 (96 words, about 0.6 min)

### Close

**MARK:** The evidence register is free, in the article on the SCAITECHS website. Each piece of advice gets a row, a weight and a suggestion: plan on it, test it first, or watch.

Eight rows are filled in as examples. Seven come from public pages, and one is invented, and says so.

And when your own upgrade is finished, please give something back. Publish what surprised you, with the five facts and without names. Somebody, somewhere, is searching for exactly that post.

**NARRATION:** Thanks for watching. Check every lesson against IBM's current documentation, and against your own rehearsal.
