# From One Maximo LOCATIONS Table to Evolution Contracts, Buildings and Locations: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1621. Estimated runtime at 150 wpm: 10:48 plus a 20 s end card.

## Part 1 (149 words, about 1.0 min)

### Hook

**NARRATION:** Tuesday morning. A rehearsal has just finished, and somebody opens the new system to have a look.

There's a building missing. It has six floors and a car park, so it's quite hard to lose.

They find it in the end. It's in the list of rooms, between a plant room and a cupboard.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The building is invented, and so is everybody looking for it. We're talking about MRI Evolution today, and MRI Software isn't affiliated with SCAITECHS.

A six-floor building doesn't become a room by accident. A rule did that, and the rule looked perfectly sensible. So how do you give every place in Maximo 7.6 the right level, the right parent and the right contract in Evolution? And how do you prove that nothing fell out on the way?

## Part 2 (253 words, about 1.7 min)

### Everything is a location

**MARK:** In Maximo, a place is a place. A campus, a building, a plant room, a small cupboard. They all sit in one table, and they all have the same kind of key. A location code, inside a site.

So how do you know which one is the building? Mostly from its position in the tree, and often from its type or its classification.

And the tree isn't even in that table. Maximo keeps it separately, as pairs of parent and child. It also keeps a flat list of every ancestor, so that it can quickly answer the question, "What sits under this?"

Then it gets more interesting. One site can have several trees. One of them is marked as the primary. And in a special kind, called a network system, a location can have more than one parent.

### Evolution wants to know what you are

**MARK:** Evolution looks at the same estate in another way. From MRI's public user guide and release notes, you get separate kinds of record. Sites, which are groups of buildings. Buildings, with the address and the default contract. Floors, held under a building. And locations, which are the rooms, the plant areas and the zones inside.

Contracts come in from the side. They link to buildings, and they have their own settings and their own currency.

**CHALLENGER:** Is that the whole picture?

**MARK:** No, and please remember that. MRI publishes little detail at the level of fields. This is only the outline that the vendor documents openly. Confirm it on your own configured Evolution, before you design anything.

## Part 3 (204 words, about 1.4 min)

### Three decisions for every place

**MARK:** So for every location in scope, somebody has to decide three things. Which level is it? Who's its parent? And which contract serves it?

Two of those have consequences straight away.

Every location needs a building. If a Maximo room has no building anywhere above it, it has nowhere to go.

And the new tree is usually shallower. So some of the middle levels have to move into a name, an attribute or a floor.

### Floors and contracts

**MARK:** Floors deserve their own five minutes. Some estates keep them as a real level. Many others have them only inside a code or a description. If your new system uses floors, choose where they'll come from. The tree, a pattern in the name, or a list from the business. Then check that every room is on exactly one floor.

And the contract? Maximo has no direct level for it. Some estates keep it in a custom field, a classification attribute or the site. Others never recorded it at all.

**CHALLENGER:** Surely the database team can work it out?

**MARK:** Usually they can't, because it isn't usually a technical question. It's a conversation with the business. Start it early, because the tasks, the schedules and the costs all depend on the answer.

## Part 4 (311 words, about 2.1 min)

### The rule that counted from the top

**MARK:** Now, back to our lost building.

The team had used the simplest rule there is. Count the levels from the top. The second level is a building, and everything below it is a location. It's automatic, and on a regular tree it's lovely.

But one region had an extra level. Somebody, years ago, had put the buildings into area groups. So in that region, the area groups became buildings. And the real buildings moved down one step, and became rooms.

One extra level, in one region. Everything beneath it shifted.

### Other ways to decide

**MARK:** You could use the type or the classification instead. That copes with an uneven tree, if people used the values consistently. So count them first, for each site, and look for a value that only one place uses.

You could use the boundary of the site. It's easy to explain, and it keeps your security boundaries. But it tells you nothing about the levels inside.

Or the business can fill in a table by hand, one line for each location. That handles every exception, and leaves a clear trail for an auditor. But it needs an owner, a cut-off date, and time from people who know the estate.

**CHALLENGER:** So which one is right?

**MARK:** No single one. Most migrations combine two. Many let a rule give the first answer, write that answer into the table, and ask the business to review only the exceptions.

That's what our team did. They kept the counting rule for the regular sites, and wrote the uneven region into the table. The business reviewed only those rows.

And here's the nice part. Whichever way you choose, the result looks the same. One row for each Maximo location, with its level, its parent, its contract if there is one, and the reason for any exception. So you can change the method later, and the next steps don't notice.

## Part 5 (359 words, about 2.4 min)

### Try it before you love it

**MARK:** A rule always looks clean in a workshop. So before you commit, run it on a recent extract, and count the locations that don't fit any level.

That number is precious. It tells you how much of the table people must fill in by hand. So it belongs in the plan, and not in a surprise.

And write the rule as data, not as code. A small table, which says that this type, or this depth, becomes that level. The people who own the estate can read it, review it and sign it. Nobody signs a script.

### The awkward guests

**MARK:** Most of the effort goes into the records that don't fit. The same five groups come up again and again.

If there are several trees, use one. Normally, that's the primary. The others can become attributes, or links on the assets. And if a place has two parents, write down which one wins, and why.

Then the orphans. They have no parent, or their parent is inactive or out of scope. Attach them to a building, or hold them under a placeholder with a very clear name, or leave them out, with a reason.

Duplicates are the same space recorded twice, often once for each site or service. Merge them, but keep both of the old codes. Then the history and the assets still find their way home.

Addresses can sit in three different places in Maximo. Evolution keeps the address on the building. So choose the source that wins, tidy the format, and check the postcodes before you load.

And inactive locations may still carry history, assets or open work. Decide what happens to them, and make the same decision for their children.

**CHALLENGER:** Can't we just fix those as we go?

**MARK:** You can. And in the next rehearsal, you'll fix them again. Write every decision into the mapping table, on the same row as the level. Then the next run applies it, and nobody has to remember it.

One more thing goes into every record. The old Maximo site and location code, in a reference field. Evolution creates its own keys, so without the old code, you can't trace anything back.

## Part 6 (216 words, about 1.4 min)

### Loaded isn't finished

**MARK:** So the load ends, and there are no errors. Are you finished?

Not until the tree is complete. And that takes four checks.

First, count each level separately. Every difference must match an exclusion or a merge that's written in the table.

Second, the parents. Every location has a building. Every building has a site, and a contract where it needs one. A gap here is a blocker. It isn't a small defect for later, because the tasks, the assets and the schedules will all hang from these records.

Third, the links. Every asset and every schedule must refer to a place that exists.

### Walk through the building

**MARK:** And the fourth check needs shoes. Well, almost.

Take a few buildings. Ask people who really know them to walk through both systems, from top to bottom. The names, the floors, the addresses, the contracts.

A count would never have told you that a building had become a cupboard's neighbour. A person sees it in four seconds, and usually says something that we can't repeat here.

Run the same checks in every rehearsal, and keep the results side by side. By the last one, the counts should balance, and the list of exceptions should be empty, or signed. And the operations team should look at the tree, and recognise their own estate.

## Part 7 (129 words, about 0.9 min)

### One small thing for this week

**MARK:** This week, take one extract of your locations. For each site, count how many levels the primary tree has. That's all.

If every site gives the same number, you're lucky, and a simple rule may work. If one site is different, you've just found your lost building. And you found it before the rehearsal did.

Do the locations first, because everything else hangs on them.

### Close

**MARK:** The article is on the SCAITECHS website, with the five ways to choose a level, and the four checks at the end.

And our building with six floors? It's back in the right list. The cupboard misses it.

**NARRATION:** Thanks for watching. The building and the team were invented. Confirm the levels on your own Evolution, and with the vendor, before you design your mapping.
