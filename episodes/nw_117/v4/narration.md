# Before You Plan a Maximo to Evolution Migration: The Checklist: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1484. Estimated runtime at 150 wpm: 9:54 plus a 20 s end card.

## Part 1 (130 words, about 0.9 min)

### Hook

**NARRATION:** The invitations have gone out. There'll be sandwiches. There'll be a short speech, and a screen that counts down to the new system, live, on the first of the month.

Two weeks before the party, somebody asks who's going to sign the list of assets that don't fit.

It gets very quiet. You can almost hear the sandwiches.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The party and the team are invented. And MRI Software isn't affiliated with SCAITECHS.

If you're planning to move from IBM Maximo to MRI Evolution, somebody will ask you for a date. Today I'll give you the questions to ask before you answer. They're not about technology. Most of them are about who decides.

## Part 2 (265 words, about 1.8 min)

### It isn't a copy

**MARK:** Let's start with a misunderstanding. "Both systems know our buildings, our assets and our jobs. So we copy them across."

They do hold similar facts. But they organise them differently. Maximo is a general asset management platform. Evolution is made for facilities management, with a strong helpdesk, planned maintenance and service levels.

So Maximo's sites and locations become contracts, sites, buildings and locations. Classifications become asset types and attributes. Job plans become instruction sets. And a work order becomes a task.

It's like moving from a house into a flat. You have the same furniture. But the walls are in different places, and somebody has to decide where the piano goes. That's where most of the effort goes. Not into carrying. Into deciding.

### Every object needs a person

**CHALLENGER:** The migration team knows the data best. Why don't they decide?

**MARK:** They can propose. But they shouldn't decide, because they won't live in the flat.

For each kind of record, you need an owner in the business. Somebody who can say what comes along, accept the exceptions, and sign the result. And that takes days, and not minutes. So agree the time with that person's manager when you make the plan. If you ask later, they'll be on holiday.

Then look at the data together, before anybody mentions a date. How many fields are empty that shouldn't be? How many codes are duplicated? How many records have lost their parent? An owner who sees those numbers early makes a very different plan.

And ask which release of Evolution you're moving to. Purchasing, cost codes and service levels have changed in recent releases.

## Part 3 (182 words, about 1.2 min)

### Where does the building begin?

**MARK:** Now the structure, because everything else hangs on it.

In Maximo, a location can sit under another one, level after level, and some systems even allow more than one parent. Evolution is flatter. Contracts and sites, then buildings, then locations.

So which level of your old tree becomes "the building"? And what happens to the floors and the rooms? It sounds like a small question. It decides what every report will look like.

And be careful with the numbers. In Maximo, an asset number is unique only inside its site. You can have a pump called one hundred in two places. If Evolution needs one unique reference, you could put the site or the building in front.

But whatever you do, keep the old Maximo key on every record. It costs one field. It'll answer questions for years.

### Write down why

**MARK:** For each of those choices, write one short note. The options, the choice, the reason, and who agreed.

It takes ten minutes. And in six months, when a new person asks "Who on earth decided that?", you can answer without looking at your shoes.

## Part 4 (272 words, about 1.8 min)

### The things that come first

**MARK:** Before you can load an asset, a task or an order, some other things must be there. People, suppliers and cost codes.

In Evolution, who's a contact, and who can receive a task? Working calendars rarely translate field by field, so perhaps you rebuild them. Suppliers often exist several times in Maximo, so clean them first. And for cost codes, the finance system is the master. Not Maximo, and not the spreadsheet that somebody made in the spring.

**CHALLENGER:** We'll copy the security groups. That saves time.

**MARK:** I'd leave them behind. Evolution has its own roles. Ask what people need to do, and build that. If you copy the old groups, you also copy ten years of "just give him everything, he's in a hurry".

### What stays, what comes, what talks

**MARK:** Then three more decisions.

History. How much of the old work comes across? Only the open jobs? A recent period? A summary? Or does the rest stay in an archive that people can still search? Compliance work may need a longer period than the others.

Files. Count them, and check that they really exist on the disk. Look at the total size as well. Large drawings and photos can take longer to move than all the other data together.

And interfaces. Finance, HR, the building systems, the mobile apps. For each one, there are three possible futures. You rebuild it. You replace it with something that Evolution already does. Or you retire it. For the third group, my favourite question is, "Does anybody still read this?"

And don't forget the month-end report. If you change systems on the fifteenth, somebody has to explain how that month is counted.

## Part 5 (248 words, about 1.7 min)

### Rules before rows

**MARK:** Before the first load, write the rules for the data. Which fields must be filled. Which codes are valid. How long a text can be.

Evolution helps you here. It has something called the Table Register. It's a dictionary inside the product, and it shows which fields are required, unique or read-only. Export it early, and put it next to your own data.

And confirm the way in. MRI's published descriptions mention import and integration options. But ask which route, which format and which mandatory fields apply to each kind of record, in your version.

Then check the data in a waiting area, before it reaches the new system. If a record is rejected, everybody can see it, and the owner can repair it in Maximo before the next rehearsal.

And every record must have an ending. It was loaded. Or it was left out, for a reason that we agreed. Or it was rejected, and we know why. "We're not sure" isn't an ending.

### Again, and again

**MARK:** Then you rehearse. You take a full-size copy. You check it, you load it, and you measure each step. You produce the same report every time. And the owners repair what they find.

**CHALLENGER:** How many rehearsals do we need?

**MARK:** Until the lists of exceptions settle down. Then you freeze the rules, and you do one more, with a clock. That's the dress rehearsal.

And that's where your date comes from. Not from the calendar on the wall. From the hours that you measured.

## Part 6 (215 words, about 1.4 min)

### The door that closes behind you

**MARK:** On the day itself, there's one moment that you have to find in advance. The point of no return.

In the article's example, you freeze new work, purchasing and the planned jobs in Maximo. You take the last extract. You load it, and you check it. Until then, you can still go back. You open Maximo again, and you throw the new load away.

And then somebody creates the first real job in Evolution. The door closes. From now on, you repair forwards.

Your point may be somewhere else. But write it down, and write down what going back means. And rehearse that, too. A way back that nobody has tried isn't a way back. It's a sentence.

### The people outside the room

**CHALLENGER:** Our users will be fine. We'll send them an email.

**MARK:** Send it. But don't stop there.

Train people on your own data, from a rehearsal. If they see their own building and their own boiler, they learn the system. If they see "Test Building One", they learn to be polite.

Tell the suppliers about the new numbers, and where to send the invoices. Tell the callers how to report something urgent during the freeze. And name one person in each team who can answer the everyday questions. You'll be very glad of them in the first week.

## Part 7 (172 words, about 1.1 min)

### The empty box

**MARK:** So here's one small thing for this week.

Take a sheet of paper. On the left, write what you want to move. Sites, assets, planned maintenance, open jobs, suppliers, files. On the right, next to each one, write a name. Not a department. One person, who knows that you've written it.

Then look at the empty boxes. That's your real plan. The date can wait until they're full.

### Close

**MARK:** The article is on the SCAITECHS website, with the complete checklist, and links to a deeper article on each kind of record.

And the party? They moved it. They named an owner for each object, they looked at the data, and they took a new date from the first rehearsal. It was a very good party in the end. Nobody looked at the countdown, because nobody was afraid of it.

**NARRATION:** Thanks for watching. The team and the party were invented. Evolution can be configured in many ways, so confirm each point on your own version, and with your supplier, before you fix a date.
