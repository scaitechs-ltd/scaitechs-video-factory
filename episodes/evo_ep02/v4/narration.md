# A Location Hierarchy in MRI Evolution That Survives Re-Tender

Spoken script. Presenter: Ada (AI-generated presenter). Challenger lines are read by a second voice, placeholder name "Challenger" (voices not chosen). Words are word for word the narration in scenecues.md; spoken forms (Sky Tecks, CAF-M, D B two) are as the voice should read them. Timings at 150 words a minute.


## Part 1 (895 words, about 5:58, starts 0:00)


### Cold open

**ADA:** One campus, one report, and four ground floors. Ground. G F. Level zero. Double zero.

**ADA:** Each one is real in the data, and the floor totals never add up.

**ADA:** I'm Ada, an AI-generated presenter.

**ADA:** Almost everything in a CAF-M system hangs off one list: where things are. Calls, planned maintenance, costs, certificates, sensor readings and client reports all group by it. If that list is wrong, every report carries the same quiet error, and no dashboard can fix it.


### The route

**ADA:** Here's the plan. The hierarchy the UK government has already published. Three tests that decide every level. One coding standard, built live. A caller's sentence turned into a record. A design that survives a re-tender. And six checks to run every month.


### The hierarchy that's already written

**ADA:** You don't have to invent a hierarchy. The UK government's facilities management standard for asset data, written for an estate of more than three hundred thousand public properties, sets out five levels: site, building, floor, space, and the asset itself.

**ADA:** It also fixes floor codes, following the ISO nineteen six fifty convention. Double zero is the ground floor, zero one to zero nine go up, B one to B three go down, M one is a mezzanine, R F is the roof, and there are codes for external areas, the whole building and the whole site. Four ground floors become one: double zero.

**ADA:** The same standard classifies spaces with the Uniclass tables, which gives you a ready-made list of space types instead of a list someone typed in a hurry. And it draws a clear line: a space is a place, an asset is a thing you maintain. Model a plant room as an asset and you'll never get its contents right.

**ADA:** MRI Evolution's own building blocks map onto that neatly. Buildings belong to sites, and a building can be a whole building or a wing with its own address. Floors sit under buildings. Locations sit on floors, each with a number, a description and a location type.

**ADA:** And here's where Evolution can bite you. In the builds we've worked with, a building has to be associated with a contract before anyone can log work against it. Load a new building, forget the association, and the helpdesk simply can't find it on Monday. Check that behaviour on your own release, and put the association on the go-live checklist.


### Three tests for every level

**ADA:** Before you add any level, ask whether it should be a level at all.

**ADA:** Three tests. First: when someone logs a job, do they ever pick it? Second: does any report total by it? Third: who, by name, keeps it right? Fail any one, and it becomes a field on the record instead of a branch in the tree.

**ADA:** That's why two estates end up with different shapes. A store estate where callers say the stockroom or the roof may need only four to six locations per building: sales floor, stockroom, plant, roof. On a campus, people give room numbers and floors, so the tree needs both.

**ADA:** Try the tests on three candidates. A wing with its own entrance passes all three, so it can be a building. A heating zone fails the first test, because no caller has ever said zone four, so it's an attribute on the location. A department fails the third, because departments move every year, so it lives on a lookup table that reports can join to.

**CHALLENGER:** Our managers want regions. Why not add a region level above the sites?

**ADA:** Run the three tests. A caller never picks a region, and regions get redrawn every time the management team changes. Report by region using an attribute or a lookup table you can change in a minute. Whether your release supports levels above site is one to confirm, but even where it does, ask whether it passes the tests.


### One coding standard, built live

**ADA:** The most valuable document in a hierarchy project is one page long: the coding standard. Let's build one for a synthetic college. The site gets three letters: N C L. Buildings take the site code, a B and two digits, which gives N C L B zero three for the Library block. External areas get their own X numbers. Floors from the standard list only. Then each location is the floor plus a three-digit sequence: zero one, zero one two. P for plant rooms and R for risers keep them easy to filter.

**ADA:** Three rules make it last. Codes for joins, names for humans.

**ADA:** Never put anything that can change inside a code: no contract, no client, no department. Keep codes fixed width, so they sort the same in every export. And never join a report on a name, because somebody will edit it.

**ADA:** So the floor list goes in first.

**ADA:** In the synthetic college, three old spreadsheets had produced one thousand nine hundred and sixty locations. Once every floor label was mapped to the standard list, two hundred and fourteen turned out to be the same room under a different floor name. The clean register had one thousand seven hundred and forty-six.

**ADA:** Every old label is mapped to its standard code. Then make the list a rule, not a reminder. If the import or the screen only accepts codes from the list, the fourth ground floor can never come back.

**ADA:** Keep the old labels too, in a field of their own, so engineers who still say level zero can search for it.


## Part 2 (757 words, about 5:02, starts 5:58)


### A caller's sentence becomes a record

**ADA:** Here's the test of all that work. The phone rings. The hand dryer in the gents next to the reading room, upstairs in the Library, is sparking. The operator chooses the Library block, floor zero one, type W C, and the list shrinks to a single room: zero one, zero one two, W C Male one. Nobody types free text, nobody guesses, and the repair cost lands on the right room.

**ADA:** Ten minutes later: the barrier at the main gate won't lift. It's outdoors, but it still has a home, because each site has one external building with its own locations. Main Gate Barrier comes up on the first search.

**ADA:** Notice the description pattern: function first, then an identifier.

**ADA:** A description built on a person's name is wrong the day they move office. Built on what the room is for, plus a number, it stays right until somebody knocks a wall down. And a location type does more than describe; depending on your configuration, it's also what makes a room bookable or selectable for certain work, so keep the type list as controlled as the floor list.

**ADA:** One more rule saves a painful rebuild. A synthetic school trust built a nursery onto its main school and recorded it as four more rooms. Within a year the nursery had a separate front door, its own postal address and its own electricity meter, and the trust still couldn't show what the nursery cost to run. The test is simple: its own door, its own address or its own meter means its own building, from the first day. Evolution lets a building be a wing, so use that on purpose.

**ADA:** The other special cases each get one rule. Outdoor areas sit in that one external building per site. Plant rooms and roofs are locations, because that's where most of the planned maintenance lives. Risers sit on the floor where you get in. Rooms that are sometimes joined into one use group locations, so nothing is recorded twice. And tenancy is an attribute, because tenants leave and buildings stay.

**ADA:** One case trips up almost every campus: shared plant. A boiler house heats four buildings. Recording the boilers under each building feels helpful, and it creates four records, four services and four certificates for one set of boilers. Put plant where it physically stands, in the energy centre or plant building, and record the buildings it serves as a relationship or an attribute. Engineers find it where it is, and costs can still be split across the buildings it serves. If the same serial number ever appears in two buildings, that's the tell.

**ADA:** Record plant where it stands, and what it serves beside it.


### Built for change

**ADA:** Now the design choice that breaks everything. In a synthetic service provider, the top level of the hierarchy was the client contract. Then the contract was re-tendered and split in two. Forty sites had to move to a new branch, and every historic report broke at the boundary.

**ADA:** Anything a procurement team can re-tender doesn't belong in the tree.

**ADA:** The same thinking covers every other change. When you acquire buildings, code them to your standard, never the seller's, and keep the seller's codes as a reference field. When a building closes for a while, suspend it and check that its planned maintenance stops issuing. And before a refurbishment opens, map every old room number to its new one, so the history follows the room.

**ADA:** So the tree describes bricks and rooms only. Contracts are attached to it, through associations and segregation settings. At the next re-tender you re-point the associations, and the tree, and its history, stay exactly where they were.

**CHALLENGER:** And when one building is split into two?

**ADA:** The bigger half keeps the old code. The smaller half gets a new building record. Move its locations and assets, check that their planned maintenance followed, and associate the new building with its contract, or nobody can log work there. Write it in the change log, and warn report owners to expect a step.

**ADA:** The government standard lists what that log needs: the reason, the date, who asked, who approved, and confirmation that every required field is complete.

**ADA:** Sold buildings go to history. Delete one, and its jobs lose their address.

**ADA:** If you plan to link drawings, MRI lists a two-way Autodesk CAD integration. That only works if the space codes on the drawings and in the hierarchy are the same codes, so agree them before either side is loaded. Fixing them afterwards means touching both systems at once.


## Part 3 (297 words, about 1:58, starts 11:00)


### Six checks, every month

**ADA:** A hierarchy needs a monthly health check, and it fits on one screen. Count rooms without a floor. Count location numbers used twice in one building. Count floor codes that aren't on the list. Count live rooms sitting in closed buildings. And count buildings that have no rooms under them at all.

**ADA:** And the most telling one: calls logged only at building level when the building has rooms. In our synthetic college it was eighteen per cent. That isn't lazy operators. It means people can't find the room, so the descriptions or types need fixing.

**ADA:** Watch the trend rather than the number: if it falls month on month, the hierarchy is getting easier to use. Run all six checks on the same export, on the same day each month, and keep the results in one sheet, so a year later you can show exactly when a problem started and when it was fixed.

**ADA:** Give the checks owners. The CAF-M administrator holds the coding standard and signs off anything structural. Each data owner checks their own slice of the estate. The helpdesk lead collects every place a caller couldn't find. And engineers report missing rooms from site, because they're the only people who walk every corridor.


### Close

**ADA:** So: start from the five levels the standard already gives you. Test every level against how people speak and report. Load the floor list first and enforce it. Keep the tree physical and contracts as associations. And run the six checks every month.

**ADA:** Next time: the asset register, and the engineer sent to service a machine that was removed two years ago.

**ADA:** MRI Evolution is a product of MRI Software. Sky Tecks is independent and not affiliated with MRI Software. Examples are synthetic, and nothing here is professional advice.

**ADA:** Thanks for watching.


---
Total: 1949 words, about 12:59 at 150 wpm, plus about 0:10 of end-card music and holds (cap 15:00).
