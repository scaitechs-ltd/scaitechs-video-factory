# Organisations, Sites and Sets in Maximo: The Decision You Cannot Easily Undo: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1529. Estimated runtime at 150 wpm: 10:12 plus a 20 s end card.

## Part 1 (111 words, about 0.7 min)
### Hook

**NARRATION:** There's a screen in Maximo that takes a few minutes to fill in. A name, a currency, two sets. Then you press save.

And three of those choices are now locked. Not until the next upgrade. Locked.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

Today we're looking at organisations, sites and sets. They sound like a map of your company. They're not, and that misunderstanding is where the expensive projects begin. I'll give you one question for each level, we'll test them on a company with seven addresses, and you'll know who has to agree before anyone presses that button.

## Part 2 (180 words, about 1.2 min)
### What the save button locks

**ADA:** You're creating an organisation. IBM's documentation is plain about it: once you've saved, the base currency, the item set and the company set can't be changed.

An item set is a catalogue of parts. A company set is a list of vendors. Every organisation uses exactly one of each. Several organisations may share the same set, and you can mix. Shared vendors, separate parts? That's allowed.

Now picture a building with four floors.

On the top floor is the system: users and currency codes. Everybody shares those. One floor down, the sets. Below that, the organisation, with its chart of accounts. And on the ground floor, the site. That's where the real work happens: assets, locations, stock and work orders.

The lower you go, the narrower it gets. A work order belongs to one site, and only one.

This picture comes from IBM's documentation for version seven point six. Maximo Manage nine is built on the same model, but confirm the details on your own release. A few records, such as job plans, can live on more than one floor.

## Part 3 (216 words, about 1.4 min)
### It's about sharing

**ADA:** The names are the problem. "Site" sounds like a pin on a map. "Organisation" sounds like a department.

An IBM Champion explained it better in the community. A site is there to separate data. An organisation is there to share it.

So stop asking what a thing is called. Ask who shares what.

For an organisation: who shares the money? A separate legal entity with its own general ledger needs its own. So does a different base currency. A department with an ambitious name does not.

For a site: who shares the daily work? If a facility has its own maintenance, its own stock and its own work orders, make it a site. If two buildings use the same storeroom and the same team, that's one site with two doors.

And for an item set: who shares the catalogue? A second set makes sense when the two catalogues have nothing in common.

**CHALLENGER:** Our companies buy separately. Surely two item sets are cleaner?

**ADA:** Cleaner on the day you build it. But think about pumps and motors. Maximo calls them rotating assets, because they move from place to place. IBM says one of those can move to another organisation only if both use the same item set.

If a motor might ever cross that line, share the set.

## Part 4 (244 words, about 1.6 min)
### Seven addresses

**ADA:** Let's try it. I've invented a company with seven facilities, called A to G. I spent no time on the names.

A, B, C and D are in one city. They share one storeroom and one maintenance team. E and F each have their own team and their own stock, but the same ledger and currency as the first four. And G is a separate legal entity, in another country, with its own ledger and its own money.

The first proposal on the whiteboard was one organisation and seven sites. Seven addresses, seven sites. It looks so tidy.

Now ask the questions.

A to D share the money, the work and the catalogue. So they're one site. The four addresses become locations inside it.

E and F share the money, but not the daily work. Two more sites.

G has its own ledger, so it gets its own organisation, with one site. But it uses many of the same parts, so it shares the item set.

The answer is two organisations, four sites, one item set. Not seven of anything.

### The catalogue sum

**ADA:** Does sharing the catalogue matter? Count it. The first organisation uses six thousand items. The second uses five thousand. Three thousand of them are the same part.

With two sets, you look after eleven thousand records, and you describe three thousand parts twice. In two slightly different ways, naturally.

With one set, it's eight thousand records, each described once. And the pump can travel.

## Part 5 (216 words, about 1.4 min)
### Too few, too many

**ADA:** You can get this wrong in both directions.

With too few sites, teams that work apart are living in one room. Before long, they ask to see only their own records. Then somebody builds the walls by hand, with extra fields and data restrictions. IBM staff and practitioners in the community call that long and error-prone work. Users asked IBM for a built-in "business unit" inside a site. In October twenty twenty-five, IBM declined.

With too many, the pain is quieter, but it comes every day. A team that covers five sites keeps switching between them. Each person has one default site for new records. So a central team, typing on behalf of others, can put a record in the wrong place without noticing.

**CHALLENGER:** We already have one big site with division fields. Do we have to split it?

**ADA:** Not because of a video. One large user told the community that exactly this design works well. And the advice from an IBM engineer was: if it works, don't split it.

The best structure is the one your teams can use on a wet Tuesday.

And don't turn sites into your security system. Give people one group for the job, and another for the place. Planner, plus site E. That's much easier to change than a wall.

## Part 6 (236 words, about 1.6 min)
### Why late is expensive

**ADA:** So what if you find out in three years that it's wrong?

One asset is easy. There's a standard action that moves it to another site. If its number is already taken there, the system asks you for a new one.

A whole site is another story. In October twenty twenty-five, experienced people in the IBM community agreed that no screen will split or merge one for you. They do it with scripts on the database. Every linked record has to move, together with its history. Locations, assets, meters, work orders, stock balances, purchase orders, receipts.

And that's only the database. The site code is also hiding in your reports, your interfaces and your saved queries.

So here's a warning to keep. Never change a site code with a quick update statement. Miss one table, and a work order can lose its asset. Treat it as a migration, with a plan, a restored copy, a test, a reconciliation and a way back. And before you touch the database directly, ask IBM Support what that means for your support.

Not sure how your sites are really used? The article has a read-only query that counts the work orders, assets and locations in each one. Run it on a copy. A site with only a few hundred records should be able to explain why it exists. And if one site holds almost everything, ask who's really sharing it.

## Part 7 (209 words, about 1.4 min)
### Ten ordinary tasks

**ADA:** Before you build anything, try the design on real life.

Write down ten ordinary tasks. Move a pump from E to G. Let the planner of site E look at the stock in site A. Order one part for two sites. Then walk through each one on your draft.

If a task needs a clever workaround on day one, change the draft. It's still a drawing. Drawings are cheap.

Next, build it in a test system, and get the decision signed. Finance confirms the legal entities and currencies. Operations confirms who shares stock and work orders. Stores agrees to one catalogue, or explains why there are two. And purchasing says whether vendors are shared.

Only then does the data go in. Not one record before the signature.

Look at your codes, too. Keep them short and neutral. If you name a site after a building, one day the team will move, and the old building will stay in millions of records like a ghost.

And ask the question that matters most. What happens to this design if you buy another company, or close a facility, or give maintenance to a contractor? You can add a site later without much trouble. The base currency has already made up its mind.

## Part 8 (117 words, about 0.8 min)
### Tomorrow morning

**ADA:** Tomorrow morning, take one sheet of paper and draw three columns. Who shares the ledger. Who shares the catalogue. Who shares the daily work.

Fill it in alone. Then ask a colleague to do the same, without looking at yours.

If the two sheets agree, you're nearly ready for that screen. If they don't, wonderful. You've just found the meeting you need, and it cost you two sheets of paper.

### Close

**ADA:** The queries, the checklist and the links to IBM's own guidance are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The company and its figures were invented, and the sources were checked in December 2026. Confirm the details in the documentation for your own release.
