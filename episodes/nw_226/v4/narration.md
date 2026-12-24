# Migration Manager Without Fear: Move Maximo Configuration Between Environments: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1421. Estimated runtime at 150 wpm: 9:28 plus a 20 s end card.

## Part 1 (121 words, about 0.8 min)
### Hook

**NARRATION:** Seven in the evening. Six months of changes, in one package. Somebody presses deploy.

At half past eight, it stops with an error. Some of it is in. Some of it isn't. And nobody knows which half the business will see in the morning.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

Migration Manager gets the blame for evenings like that. But it did what it was asked to do. The package was too big, the order was wrong, and production was the first real test. So here's another way: four small packages, a rehearsal on a fresh copy, and a count before and after. The aim is a boring evening.

## Part 2 (186 words, about 1.2 min)
### Change, or snapshot?

**MARK:** Migration Manager carries configuration from one Maximo to another. Fields, screens, scripts, workflows, security groups. It carries the set-up of the house, not the people living in it. Work orders and other business records need a different route.

There are two words to keep apart. A package definition is the shopping list. The package is the bag you come home with. You can use the same list many times, and each bag holds what was on the shelf that day.

And there are two kinds. A change package follows what people do after you activate it. It's small. But whatever somebody did before that moment is missing, and the package won't mention it.

A snapshot collects the records that match a condition. For example, these nine scripts, by name. You can read that condition, review it, and run it again. For most teams, a snapshot with a tight condition is easier to understand. Keep it tight, though. A loose one brings old rubbish along.

This covers Maximo seven point six point one and Manage nine. Labels and options can differ, so confirm them on your release.

## Part 3 (288 words, about 1.9 min)
### Build from the bottom

**MARK:** Now the order. Think of a house again. You don't hang the curtains before there's a wall.

Package one is the foundation: domains, objects and fields. Package two is the logic: conditions, scripts and workflows. Package three is the screens. And package four is access, the security groups and their rights.

A screen needs its field. A script needs its object. A group needs the application that it opens. If the needed thing arrives later, the deployment fails, or the feature simply doesn't work.

The order has a second advantage. If you have to stop after package two, most users won't notice much. Nobody has the key to the new rooms yet.

With one exception. A new script, workflow or escalation on an existing object can start working at once. So plan that as a visible change.

Give package one its own time slot. New fields change the structure of the database. Normally, that means Maximo is closed to users, in what's called admin mode. Confirm that for your release and your database. And check first that no older structure change is still waiting in the queue. The article has a query for it. You want to see no rows at all.

### Leave these at home

**MARK:** Some things should never travel. The address of another system, because then test calls production, or the other way round. Passwords and keys. If your environments use different encryption keys, check how encrypted values behave before you include any. Users: you move groups, never people. And the switch that makes a scheduled job or an escalation active. You don't want one starting in the middle of your release.

So set the addresses and the passwords in each environment. And switch the jobs on after the checks.

## Part 4 (199 words, about 1.3 min)
### The fresh copy

**MARK:** Here's the step that takes the fear away. Rehearse on a fresh copy of production.

Not on the test system that everybody has been using for two years. That one has fields and groups and scripts that production has never seen. A package can pass there beautifully, and fail on the night.

Three rules.

Use the same files. If you correct something, create the package again, and rehearse it again. No clever fingers on the night.

Measure the time. The backup and the structure step often need longer than the packages.

And compare the versions first. Same product version, same fix level, same add-ons. If they differ, stop and ask.

**CHALLENGER:** And if it still goes wrong in production, we just uninstall the package?

**MARK:** We looked for an official uninstall, and we didn't find one. Confirm that with IBM for your release. Until then, plan as if there's no undo button. Your way back is a database backup that somebody has actually restored before. Or a second package that puts the old values back.

And agree on a time. If we aren't finished by then, we stop and go back. Decide it in the afternoon, while everyone is still cheerful.

## Part 5 (178 words, about 1.2 min)
### Two hundred and twelve records

**MARK:** Let's follow an invented team with a new inspection feature. Four packages, two hundred and twelve records. A hundred and twenty-nine of those are just groups and rights. Access is always bigger than you think.

The first rehearsal gives seven errors. Seven sounds terrible. But there are only two causes. Six rights point to an option that exists only in the old test system. And one field is shorter in development than in production.

They correct, and rehearse again. One error. A launch point, the part that tells a script when to run, was never on the list.

Third time. Nothing. Clean, in fifty minutes.

Seven errors on a copy cost an afternoon. The same seven, at night, in production, would have cost the release.

Now they can plan the real evening like a train timetable. Thirty minutes for the backup. Fifty for the packages. Twenty for the counts and the user tests. And twenty in reserve. Two hours. They didn't need the reserve. I imagine they went home and told nobody, because there was nothing to tell.

## Part 6 (231 words, about 1.5 min)
### Count it

**MARK:** Why do they count? Because "deployed" means that the tool has finished. It doesn't mean that everything has arrived.

Here's another invented release. Twelve scripts go to production. All twelve arrive. No error, anywhere. And two of the rules never run.

The package had twelve scripts, and only ten launch points. Two scripts were sitting there, perfectly healthy, waiting for somebody to call them.

IBM has a support page about script variables and launch points that weren't migrated, so it's worth watching.

The cure is almost embarrassing. Before the release, write down what you expect. Scripts, plus nine. Launch points, plus eleven. Afterwards, count again. If the numbers don't match, the next package doesn't start. Now you're comparing two numbers, instead of two opinions.

A count has a blind spot, though. It can't see that the content of a script has changed. For that, compare the scripts line by line with your copy in Git.

**CHALLENGER:** What about things that we deleted in development?

**MARK:** Good question, because they may still be alive in production. How a package treats a deletion depends on its type and its settings, and that's another point to confirm with IBM. So give each deletion its own line on the list. Rehearse it, and then look with your own eyes.

And test as a user, please. An administrator sees everything, including the button that nobody else can find.

## Part 7 (218 words, about 1.5 min)
### Small and often

**MARK:** One habit makes all of this easier. Release small, and release often. Ten items every two weeks are easier to understand than a hundred items twice a year. And when something breaks, you have ten suspects, not a hundred.

If you're on Manage, remember that the servers run in pods, and pods get replaced. Don't leave a package file sitting inside one. Confirm the supported way to move files for your release.

### Tomorrow morning

**MARK:** Tomorrow morning, take your next release, and write the list. Every item, with an owner and a reason. If somebody says "and a few small things", write those down too. That's usually where the evening goes wrong.

Split the list into four: foundation, logic, screens, access. Take out the addresses, the passwords and the users. Write the expected count beside each line.

Then ask for one thing, a fresh copy of production. And ask who has restored a backup before. If the room goes quiet, you've found your first job. It isn't the package.

### Close

**MARK:** The order, the counts and the checklist are with the article on the SCAITECHS website.

May your next release be so dull that nobody remembers it.

**NARRATION:** Thanks for watching. The releases and figures were invented, and the sources were checked in December 2026. Rehearse on your own release before you touch production.
