# Mobilising an FM Contract: The Data Pack That Makes Day One Work: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1651. Estimated runtime at 150 wpm: 11:00 plus a 20 s end card.

## Part 1 (139 words, about 0.9 min)

### Hook

**NARRATION:** Seven minutes past eight, on the first morning of a new contract. The phone rings.

"There's water coming through the ceiling."

"Of course. Which building are you in?"

The caller says the name. The helpdesk types it. And the screen says that there's no such building.

There is, of course. The caller's standing in it. And her shoes are getting wet.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The caller, the building and the wet shoes are invented. This works in both IBM Maximo and MRI Evolution, and MRI Software isn't affiliated with SCAITECHS.

An FM contract, that's facilities management, is won on price and quality. But it's judged from the first morning. So today we'll build the data that has to be there before the phone rings.

## Part 2 (165 words, about 1.1 min)

### One leak, five pieces of data

**ADA:** Let's follow that leak, and see what it needs.

First, the building. Then the asset, or the space where the water is. Then a priority, because the priority starts the clock. Then an engineer who belongs to the right team. And finally a job on a mobile device, with the access notes, so that the engineer isn't standing outside a locked door.

Five pieces of data. If they're all there, nobody notices. That's the compliment you're hoping for.

If one is missing, somebody writes the job down by hand. The clock is wrong. And your very first report starts with an argument.

**CHALLENGER:** Can't we tidy up the data after we've started?

**ADA:** You can tidy up some of it. But the caller needs the building now. And mobilisation is short. The data from the outgoing provider often arrives late, and in uneven shape. So don't treat it as a pile of files. Treat it as a pack, with a structure, and rehearse it like a migration.

## Part 3 (299 words, about 2.0 min)

### Start at the bottom

**ADA:** Think of a building with eight floors. If the ground floor has a hole, you feel it all the way up.

At the bottom is the contract itself. Who's the customer, which buildings and which kinds of work are in scope, and how do you recognise work that you can charge for?

On top of that, the property. Sites, buildings, floors and spaces, with addresses, opening hours and access arrangements. Everything else hangs from this.

Then the asset register. What each thing is, where it is, and how critical it is. And a flag for the equipment that's statutory, or critical for safety.

Next, the service levels. How fast you respond, how fast you fix, which calendar the clock follows, and when it's allowed to pause.

### The upper floors

**ADA:** Now the people. Users, engineers, supervisors and subcontractors, with their roles and their devices.

Then planned maintenance. The schedules follow SFG20, which is the UK industry standard for building maintenance, or the customer's own standard. And every schedule needs its next due date. Remember that one, we'll come back to it.

Then the open work, the certificates, and enough recent history to answer a simple question. Has this broken before, and is it still under warranty?

And at the top, finance. Cost codes, purchasing, and the links to the customer's systems.

### The floor that everybody forgets

**ADA:** Teams often leave finance until the end. And it makes the most noise after go-live.

Picture the first week. The helpdesk works beautifully. The engineer finds the fault. And then he can't buy the part.

So prove three things early. The finance system accepts your cost codes. A purchase order that you raise in the FM system arrives on the other side. And a sample invoice matches its order. Do that before day one, and the first week will be much quieter.

## Part 4 (243 words, about 1.6 min)

### Send the empty boxes first

**ADA:** So how do you collect all this? In the first days, you send out templates. One for buildings, one for assets, and so on.

A good template explains itself. It says what each field means, and which fields are mandatory. It gives the agreed values for every coded field. And it shows how each record finds its parent, so that an asset knows its building.

**CHALLENGER:** The outgoing provider won't use our template. They'll send whatever they have.

**ADA:** That can happen. Sometimes their own format is all that they can supply. Accept it, and map it yourself. Your template still has a job, because it tells everybody what complete means.

And agree the codes before you collect anything. Building codes, space codes, asset numbers, team names. Once jobs are using them, they're very hard to change. So settle them with the customer early.

But don't throw the old reference away. Keep the outgoing provider's number in its own field, on every record. Months later, somebody will ask about an old job, and you'll find it in seconds.

### Begin with people

**ADA:** And here's one that surprises project managers. Begin with the people data, in week one.

It has the longest lead time. Accounts, security roles, training logins, mobile devices. They all need names. And names are often confirmed late.

Load what you have, even if some details change before go-live. An account with the wrong job title can be corrected. An engineer with no account can only watch.

## Part 5 (306 words, about 2.0 min)

### Look at it the day it arrives

**ADA:** One afternoon, the big file arrives from the outgoing provider. Don't put it in a folder called "to review".

Look at it the same day. Count what's complete, and what's wrong. Are there duplicates? Assets in a location that doesn't exist? Impossible dates? Codes that aren't on anybody's list?

Then write a short report on the quality, and send it to the customer within days. Not within weeks. While it's early, it's a fact about the data. If you wait until after go-live, it'll sound like an excuse.

Some gaps can be filled from other sources. Others can't. Somebody has to walk into the plant room and look. So what do you do with those assets?

**CHALLENGER:** Leave them out until they're checked?

**ADA:** No. Load them, and flag them as unverified. If you hold them back, the helpdesk can't log a job against them. And that flag gives your survey team its list, ready to print.

Then somebody signs. Each layer has a named owner on the customer's side, who reviews it. So the decision to go live becomes a list of signed layers. It isn't a feeling in a meeting room.

### The avalanche

**ADA:** Now, those due dates.

Imagine that you load every maintenance schedule, and every schedule starts on day one. The system does exactly what you asked. It produces a mountain of work, and no team can deliver it.

So go back to the history. If there's a last completion date, calculate the next due date from that. The work spreads itself out again.

And there's one list that you mustn't skip. Every statutory inspection that's already overdue on the day of the handover. The customer must know about it, and the new provider mustn't inherit it without a record. What to do about each one is a decision for a competent person, not for a spreadsheet.

## Part 6 (251 words, about 1.7 min)

### Two kinds of proof

**ADA:** Now you rehearse. Load everything into a test environment, parents before children. The building first, then the asset. Use scripts, so that you can repeat it.

Then prove it in two ways.

The first way is to ask the data. Does every asset have a real location? Does every schedule have a team? Does it point to an asset or to a place? Can every building reach a helpdesk route? Does every priority have its times? The article has a query that checks all of this, and it gives you one number for each question. How many records fail?

The names in it are generic, so adapt them to your own system.

**CHALLENGER:** And we need zero everywhere?

**ADA:** Zero, or a reason that everybody has agreed. "Eleven failures" is a problem. "Eleven failures, all in a building that opens next year" is a decision. I invented the eleven, by the way.

### Then ask the people

**ADA:** The second way is to ask the people who'll do the work.

Take a sample of buildings. Log a job for each one. Follow it all the way to the mobile device. And let the real helpdesk and the real engineers do it, not the project team.

A query can tell you that the access note is there. Only an engineer can tell you that it says "ask Dave", and that Dave has left.

Then keep the scripts from the last rehearsal, and use the same ones for the real load. Nothing should run for the first time on go-live night.

## Part 7 (248 words, about 1.7 min)

### The pack has a second life

**ADA:** On the night, you run the same jobs on the live system, and then the same checks. In the morning, you watch the first jobs go through. The helpdesk, the devices, the reports. You fix what you find during a short period of extra care.

And afterwards, don't throw the pack away. It's the baseline when the asset register changes. It's the starting list for your surveys. And one day, years later, when the contract ends, it's the heart of a clean handover. A contract that starts with good data can also finish with it.

### Start with one building

**ADA:** This week, do something small. Pick one building from your next contract. Any building.

Then invent a leak on the second floor, and follow it. Can you find the building? The space? The priority? The team? The access note?

Where you stop, that's the layer to work on first.

### Close

**ADA:** The article is on the SCAITECHS website, with the eight layers and the readiness query.

And our caller? Let's give her a better morning. In the rehearsal, somebody tried her building, and it wasn't there. One line was missing in the property layer. They added it. So on the first morning, the phone rang at seven minutes past eight, and the job was on a device while she was still talking.

She did still need new shoes.

**NARRATION:** Thanks for watching. The caller and the figures were invented. Check the documentation for your own version, and let competent people decide on statutory inspections and safety.
