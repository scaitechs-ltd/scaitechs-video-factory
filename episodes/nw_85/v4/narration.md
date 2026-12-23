# Maximo for Civil Infrastructure and Maximo Spatial: How to Assess and Upgrade Them Together: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; GIS = "G I S"; EPSG = "E P S G"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1792. Estimated runtime at 150 wpm: 11:57 plus a 20 s end card.

## Part 1 (163 words, about 1.1 min)

### Hook

**NARRATION:** One night, two crews, one brand new system.

The first crew is in a tunnel. They're looking at a damp patch on the wall. It's forty metres long. They've just walked past it. The tablet says that its length is zero.

The second crew is in a field. According to the map, they're standing on a valve. According to their boots, they're standing on grass.

The valve is two hundred metres away.

**MARK:** I'm Mark, an AI-generated presenter.

Both crews are invented, and so are all the figures. This is general information, not advice, and the sources are in the article for each product.

It's a method for the IT side. A competent engineer decides whether a structure is safe. And a map is never permission to dig. Buried cables and pipes can kill, so a competent person decides how to locate them on site.

By the end, you'll know what went wrong for each crew, and how a pencil could've found it first.

## Part 2 (173 words, about 1.2 min)

### Two ways to say where

**MARK:** Ask where a pump is, and you get one answer. It's in the pump room.

Ask where a crack in a tunnel is, and you need a distance. It starts here, it ends there, and it's on this part of the wall. That's called linear referencing. You measure along the asset, from a point that everybody has agreed to call zero.

Maximo for Civil Infrastructure is IBM's industry solution for that world: bridges, tunnels, roads. It follows a chain, from the structure to the element, to the inspection, to the defect, and then to the repair.

Maximo Spatial answers the same question in another way. It connects Maximo to a geographic information system, a GIS, from Esri. The GIS knows where a valve is. Maximo knows what was done to it.

So one product says how far along. The other says where on the map. In both of them, a record can arrive safely, and be in the wrong place.

And a count won't tell you. You can count lost people very accurately.

## Part 3 (361 words, about 2.4 min)

### Back to the tunnel

**MARK:** Let's join the first crew. Before the upgrade, somebody could've taken the last signed inspection report, and a pencil.

There are four defects in it. For each one, you take the end, minus the start.

The first runs from a hundred and twenty metres to a hundred and fifty. Thirty metres. The second is twenty metres long. The third is sixty. And the fourth, our damp patch, runs from two thousand, three hundred to two thousand, three hundred and forty. Forty metres.

Together, that's a hundred and fifty metres of defects.

Now the new system. Four defects. Good. Thirty, twenty, sixty, and zero. A hundred and ten.

**CHALLENGER:** But all four arrived. Most reports would call that a success.

**MARK:** They would. And forty metres of damp wall have dried on the screen, without anybody touching the wall.

### The tunnel that was too short

**MARK:** Here's the reason. In Maximo, this tunnel ended at two thousand, three hundred metres. A later survey said two thousand, four hundred. Nobody had corrected the asset.

Then came the load. A custom script had a tidy idea. If a position is beyond the end of the asset, cut it at the end. So the damp patch started at two thousand, three hundred, and stopped at the same point.

The script did what it was told. It didn't tell anybody.

In our story, the engineer confirms the real length, and the team corrects it in the old system. And the script now stops and complains, which is what you want from a script.

You can look for this today. The article has queries that only read. They find linear assets with an impossible length, and work positions outside the limits of their asset. They're written for DB2, ORACLE and SQL SERVER, but they've only been tried on small invented tables in SQLite, not on a real Maximo system. So use a copy first.

### Where is zero?

**MARK:** Before you trust any of those numbers, ask four questions about the structure. Where's zero? Which way do the numbers grow? Which unit is it? And what happens to the numbers when a section is rebuilt?

If the answer is "ask the engineer who's retiring in March", write it down in February.

## Part 4 (302 words, about 2.0 min)

### Back to the field

**MARK:** Now the crew on the grass. Their problem has another shape, but it's the same family.

A position on a map is a pair of numbers. The coordinate system says what those numbers mean. Each common system has its own number, called an EPSG code.

Sometimes, the mistake is easy to see. One tool sends latitude first, another sends longitude first, and your valves are in the sea.

The dangerous mistake is a quiet one. Two systems look almost the same, and they're many metres apart. The map opens. The colours are lovely. And the valve's in the wrong street.

### A triangle on paper

**MARK:** You can test this at a desk. Take an asset that a surveyor has measured. Compare that position with the new map, in the same metre grid. How far east is it? How far north? Square both, add them, and take the square root. Yes, that lesson from school. It's finally found you.

Say that the team accepts ten metres.

One asset is three metres east and four metres north. The distance is five. Fine.

Another is six and eight. That makes ten. Exactly at the limit.

Our valve is a hundred and twenty metres east, and a hundred and sixty north. Two hundred metres. Stop, and explain.

**CHALLENGER:** We checked ten assets. They were all perfect.

**MARK:** From how many layers?

**CHALLENGER:** One.

**MARK:** Then you've proved one layer.

In our story, a supplier had delivered a single layer in another coordinate system. Somebody gave it the usual label, and didn't convert the points. Every other layer was right. So take at least one surveyed asset from every layer.

And one small trap. Many web maps use stretched metres. At sixty degrees north, a distance on that kind of map is about twice the real one. It's good for drawing. Please don't measure with it.

## Part 5 (174 words, about 1.2 min)

### The right place, the wrong valve

**MARK:** There's a third way to get lost. The map is right, the work order is right, and the link between them is wrong.

Normally, that link is one identifier, shared by both systems. So take the list from the GIS, and the list from Maximo. Look for duplicates in each list first, or the sums won't work. Then make three piles.

In our example, nine hundred and fifty assets are in both. Fifty are only on the map. Thirty are only in Maximo.

Check it. Nine fifty plus fifty is a thousand, and that's the map. Nine fifty plus thirty is nine hundred and eighty, and that's Maximo.

Do it in the old system, before you move. Afterwards, you want the same three piles, with the same members. The same size isn't enough. If one asset goes out and another comes in, the pile looks just as it did.

And decide who owns each field. If both systems can change it, the last one to write wins. And nobody will remember who that was.

## Part 6 (325 words, about 2.2 min)

### If you have both

**MARK:** So why put these two products in one film? Because they meet on the screen. A road or a tunnel is a line, and sooner or later somebody wants to see that line on the map.

In December twenty twenty-six, IBM's notes for a patch of Manage nine point two list fixes for exactly that. They're about linear assets on the map, when Civil Infrastructure is installed.

So don't test the tunnel in one room and the map in another. Test them together, on the exact patches that you'll run in production.

Some things we couldn't confirm. The oldest versions that may move directly. The mobile functions. The supported versions of the GIS. Ask IBM, and ask Esri as well. You need one pair of versions that both support on the day you go live, and a year later.

And Manage nine point two runs on Java 25, so custom Java classes have to be rebuilt.

### Who moves first?

**CHALLENGER:** Why not upgrade Maximo and the GIS on the same weekend? One outage, one round of tests.

**MARK:** You can. And then every fault has two suspects, and each of them has its own support desk.

It's often easier to move the GIS first, if the old Maximo accepts the new one. If it doesn't, try the other order. The vendors' answers decide.

Until then, connect your test Maximo to a test map service, or give it read-only access. With edit rights on the real GIS, a test can move a real valve. On the screen, at least.

### Do you need the big map?

**MARK:** And a question that can save work. If people only want to see their jobs as points, Maximo has a simpler map without Spatial. It may be enough. Let the crews try it before you decide.

Both products can also reserve AppPoints, the licence currency of Maximo Application Suite. The figures that we found are for version nine point one. So ask IBM for today's figures, and what they mean for you.

## Part 7 (294 words, about 2.0 min)

### Get your boots dirty

**MARK:** The plan starts with somebody else's calendar. Inspections need dry weather, or a closed road, or an hour without trains. Those dates were booked long before your project. So find the gap between two seasons, and let people finish and send the inspections that they've opened.

Then rehearse under the bridge, not in the office. The office has excellent signal, and no bridge.

Record a defect, with a photo, where the signal is poor. Come back, and see if the photo and the position came with you. Open a job from the map, and walk to it. And invite the GIS team. They shouldn't hear about the upgrade from a user.

AI can help to sort photos, or suggest links that are missing. But it can miss a defect that's wet, or dirty, or in shadow. So "nothing found" doesn't mean "safe". An engineer judges the crack, and a person confirms the link.

### On Monday

**MARK:** On Monday, take one structure with a signed report. Write down its zero, its direction, its unit and its length. Measure the defects by hand, and compare the total with the screen.

If you have a map, pick one surveyed asset from each layer, and draw the triangle.

You're not testing the new system yet. You're testing the one that everybody already trusts. That's sometimes the more interesting result.

### Close

**MARK:** The queries, the comparison tables and the checklists are in two articles on the SCAITECHS website, one for each product.

As for our two crews, they did nothing wrong. They went exactly where the system sent them. Our job is to make sure that there's something there.

**NARRATION:** Thanks for watching. The tunnel, the valve and all the figures were invented. On a real site, follow your own procedures and your competent persons.
