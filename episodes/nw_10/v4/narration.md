# Migrating Maximo 7.6 Security Groups to Maximo Application Suite 9.2: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1431. Estimated runtime at 150 wpm: 9:32 plus a 20 s end card.

## Part 1 (94 words, about 0.6 min)

### Hook

**NARRATION:** In 2012, somebody made a Maximo security group for one project. The project ended. The group didn't.

When you upgrade, it comes with you, holding every right it was ever given.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn how to list your old security groups, how to find the ones that are nearly the same, and how to choose what to keep, merge, split or retire. Then the part people skip: proving that nobody gained or lost a right by accident.

## Part 2 (197 words, about 1.3 min)

### What moves, and what changes

**MARK:** A security group is a named bundle of rights. Put a person in the group, and they get the bundle.

In an upgrade from Maximo seven point six, those groups arrive with the database. That sounds like good news. But an upgrade copies your groups. It doesn't copy your intentions.

What changes is where you meet them. IBM says that from version nine point one, you can create and assign security groups in the pages of the suite. For nine point two, a partner reports that those pages are now called Access and usage, and that the tabs for sites and object structures have moved there too.

That last part comes from a partner, not from IBM. So look at your own test system before you write a procedure.

One change is certain. An object structure is the set of fields that an interface reads or writes. In seven point six, checking rights on object structures was optional. IBM states that from Manage eight point five, it's always on, and you can't turn it off.

So every interface needs its own rights, in a group. If you left that check off for years, plan the work now.

## Part 3 (180 words, about 1.2 min)

### How groups add up

**MARK:** Before you touch anything, you need to know how groups combine. This is where most surprises begin.

Take two ordinary groups. The first gives Work Order Tracking, but no site. The second gives the site North, but no application. Separately, they're useless. Put one person in both, and that person can use Work Order Tracking in North.

Some groups are marked as independent. Their rights stay with their own sites, and don't mix with the rest.

There's one exception. The group for everyone always combines, even with independent groups.

Two more rules. If two groups give different approval limits, the higher limit wins. And a data restriction in one group, such as a hidden field, can take away what another group gives.

Those rules come from IBM's documentation for seven point six. Test them again on your new release.

**CHALLENGER:** So can't I just compare the list of applications in each group?

**MARK:** It's a start, and it isn't enough. Two groups can show exactly the same applications and still behave differently, because of a site, a limit, or one hidden field.

## Part 4 (208 words, about 1.4 min)

### Start with a list

**MARK:** So, facts first. Restore a copy of the database, and run a query that lists every group, with its active members and the number of options it grants. An option is one single right, such as save, or change status.

Sort it by members. The groups with nobody in them come to the top, and they're the easiest decisions in the project.

Easy, but not automatic. A group with no members can still be in use. Search for its name in workflows, start centres, conditions, automation scripts and reports before you retire it.

### Find the near twins

**MARK:** Next, the copies. You know how they're born. Somebody needed one more right, so somebody copied the group and changed one line.

A second query compares every pair of groups by the options they share. It only reads, but it's heavy, so run it outside working hours.

Here's an invented pair. The first group of buyers has a hundred and twenty options. The second has a hundred and ten. They share a hundred. Together, that makes a hundred and thirty different options, so the two groups are seventy-seven per cent the same.

And the other thirty options? Those are your meeting. For each one, somebody has to say: is this a need, or an accident?

## Part 5 (247 words, about 1.6 min)

### Four decisions

**MARK:** Every group now gets one of four decisions. Keep it, if it has an owner, active members and a clear purpose. Merge it, if it's a near copy. Retire it, if nobody active is in it and nothing else uses it. Export it first.

The fourth one is split, and it often removes the most groups.

Imagine three job roles at ten sites, with one group for every combination. That's thirty groups. Now separate the two ideas. Three groups for the roles, ten for the sites. Thirteen. And when a new site opens, you add one group, not three.

**CHALLENGER:** Then why doesn't everybody split everything?

**MARK:** Because rights combine. Suppose somebody plans work in North, but may only read in South. Give them a planner group and two site groups, and they can now plan in both. That person needs an independent group, or a different design. So test a split before you promise it.

### An invented clean-up

**MARK:** Let's put it together. This organisation is invented, and so are its numbers. It finds a hundred and forty-eight groups.

Thirty-eight have no active members and no other use. They're retired.

Thirty mix a role with a site. They become thirteen.

Forty-five are near copies. They become fifteen.

And thirty-five stay as they are.

The result is sixty-three groups, less than half. But the number isn't the prize. The prize is that each of the sixty-three has an owner and a purpose, so when an auditor asks why it exists, somebody can answer.

## Part 6 (114 words, about 0.8 min)

### Before the upgrade, or after?

**MARK:** When should you do this? Both orders can work. The worst choice is the cutover weekend.

Clean up before, and your team knows the screens. A missing right shows up in daily work, not in the middle of upgrade problems. But it takes time from the project.

Clean up after, and you can see the final pages. The risk is that nobody ever comes back to it.

A practical middle way is to retire and merge in seven point six, some weeks before the upgrade. Do the splits on the new platform, once you've tested how it behaves.

And if a company directory feeds the membership, clean the directory groups at the same time.

## Part 7 (202 words, about 1.3 min)

### Prove it

**MARK:** Now the proof. Counting groups means nothing to a planner who can't save a work order. So compare people, not groups.

Export the rights of every active user from the old system. Build the new groups on a test copy. Export again, with the same query. Then compare the two files, and ignore the group names, because those changed on purpose.

Each difference goes to the owner, who accepts it or rejects it. Check sites, limits and data restrictions separately, because they aren't in that export.

Then let real test users do real work. Choose one for each important role. Include somebody with many groups, somebody with one independent group, and an integration user. An interface can fail on a missing right while all the people are perfectly happy.

### Seven in the morning

**MARK:** Here's why every difference counts. An invented story again. A team merged two groups for storekeepers. On the first morning, at seven, four people could issue parts, but couldn't return them.

The two groups had differed by just two options. The report said ninety-seven per cent the same, so nobody read the rest.

Now that team has a rule. Every difference gets a name and a decision, even when the similarity is high.

## Part 8 (189 words, about 1.3 min)

### Tomorrow morning

**MARK:** Tomorrow morning, take a restored copy of your database and run the first query. Look only at the groups with no active members. Pick five, search for other uses, and find out who would have to say yes to retiring them.

You'll also find out how many groups have no owner. That's worth knowing long before the upgrade.

Then keep the result clean. Give each group a name that says what it is: a role, a site or an integration. Write the owner in the description. Never let people and integration users share a group. Review the members on fixed dates. And when somebody asks you to copy a group and add one right, smile, and say no.

### Close

**MARK:** Somewhere in your system, that group from 2012 is still waiting. Give it an owner, or give it a retirement party.

The queries and the Excel map for your decisions are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The examples were invented and the sources were checked in December 2026. The queries were tested on small tables, not on every release, so try them on a copy first.
