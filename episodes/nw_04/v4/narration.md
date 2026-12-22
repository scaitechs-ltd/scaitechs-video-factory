# Martyn's Law and Your Maintenance System: Does the Shutter Close?: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"); CAFM = "CAF-M". Read at about 150 words a minute.

Spoken words: 1541. Estimated runtime at 150 wpm: 10:16 plus a 20 s end card.

## Part 1 (97 words, about 0.6 min)

### Hook

**NARRATION:** Here's a question from a counter-terrorism law that a maintenance manager can answer. Does the side shutter close?

A new UK law puts four procedures at its centre. Three of them depend on things your maintenance team already looks after.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not legal or security advice, and the sources are in the article.

You'll get a way to list the sites that may be in scope, a way to link the procedures to doors, locks and speakers, and a clear line around what should never go into the system.

## Part 2 (250 words, about 1.7 min)

### What the law asks

**MARK:** Martyn's Law is the common name of the Terrorism (Protection of Premises) Act 2025. It became law on the third of April 2025, and you can read it on legislation dot gov dot UK.

As this film is made, in December 2026, its duties aren't in force yet. The regulator, the Security Industry Authority, expects them in spring 2027.

The guidance is already there. The government's statutory guidance dates from April 2026, and the regulator published its own in December 2026.

The law has two levels. The main test is how many people can reasonably be expected at the premises at the same time, from time to time. Staff count too.

From two hundred to seven hundred and ninety-nine people is the standard tier. You notify the regulator, and you have protection procedures. Procedures, not physical measures.

Eight hundred or more is the enhanced tier. That's everything in the standard tier, plus protection measures, and a document that goes to the regulator. If an organisation is responsible, it also names a senior individual.

But the number isn't the whole story. The use of the premises must be on the list in the Act. Places of worship and many schools have special rules. Some events with eight hundred people or more and controlled entry are covered as well. Check those points in the official guidance.

And be careful with any product that promises compliance. The law asks for people who know what to do. You can't install that from a download.

## Part 3 (180 words, about 1.2 min)

### Four procedures

**MARK:** So what are the four procedures?

Evacuation: move people out, away from danger.

Invacuation, which is a real word: move people to a safer place inside.

Lockdown: secure the premises, so that an attacker can't get in or move around.

And communication: tell people quickly what to do.

Both tiers need them, as far as is reasonably practicable. The people who work there need to know them, and their own part.

Now look at that list as somebody who maintains buildings. Doors. Locks. Shutters. Barriers. Lighting. Speakers and radios.

A lockdown plan can be beautifully written, and fail because the shutter has been broken for a month.

**CHALLENGER:** So should we fit stronger locks and keep more doors shut?

**MARK:** Not on the strength of a maintenance system, and not on the strength of a video. A door that locks for security can also be a way out in a fire.

Never change a lock, a door or an exit route because of a setting on a screen. The competent person for fire safety decides, together with the person responsible for security.

## Part 4 (349 words, about 2.3 min)

### Four invented sites

**MARK:** Before the doors comes a simpler question. Which of your sites are in scope?

On a large estate, nobody has that answer in one place. Capacity is in the fire documents, in the booking system, and in the memory of somebody who retired in spring.

Your CAFM system, the software that runs your buildings and their maintenance, already has a list of sites. Use it to bring the answers together.

Here are four sites, all invented.

A community hall. A hundred and ninety people on a normal day. Two hundred and sixty on two evenings a year. The figures come from the booking system. First note: standard, to confirm.

An exhibition venue. Nine hundred and fifty on busy days, from ticket sales plus staff. Enhanced, to confirm.

A small office with no public access. Sixty people, from a desk count. Probably out, to confirm.

And a library in a shared building. Two hundred and forty. How do we know? The site team guessed.

**CHALLENGER:** The hall is under two hundred almost every day. Why isn't it out?

**MARK:** Because the Act speaks of numbers expected "from time to time". Two evenings a year need a decision, not an average. That decision belongs to your legal and security people. Your register makes sure that somebody asks them.

But the most useful line is the library. It has a number, but no method, and nobody knows clearly who's responsible. So the note says: count again, and find out who has control.

An empty field is better than a false one. An empty field gets a phone call. A false one gets believed.

### Who is responsible?

**MARK:** That second gap needs care. In a building with an owner, a tenant and a service provider, the Act looks at who controls the premises for the listed use.

Don't assume that the maintenance contract answers it. Ask, and record the answer.

So for each site, write down the main use, the expected number and how you found it, who gave the figure and when, who's responsible, and the level. Leave the level at "to confirm" until somebody has confirmed it.

## Part 5 (220 words, about 1.5 min)

### From procedure to repair

**MARK:** Now the part where a maintenance system earns its place.

Go back to our invented exhibition venue. It writes a clear lockdown procedure. Everyone approves it. In the first exercise, the shutter at the side entrance doesn't close.

The fault was reported five weeks earlier, with the lowest priority. Nobody did anything wrong, exactly. Nobody had told the system that this shutter mattered.

The fix is small.

First, mark the assets that a procedure depends on. One field, yes or no.

Second, raise the priority of a fault on a marked asset. A broken lock on a cupboard and a broken lock on the main entrance aren't the same job.

Third, check those assets on a schedule, and record the result.

Fourth, send the open faults on those assets to the person responsible for the site, every week.

Many of these doors already have a fire safety check. If the competent person agrees, add the new question to the existing visit. One door, one visit, two questions. Your engineers will thank you.

The article has an example of the weekly list, written for SQL SERVER.

But think about who receives it. The complete list, across all your sites, shows where protection is weak. So each site gets only its own lines, and very few people can run the full report.

## Part 6 (268 words, about 1.8 min)

### What to keep out

**MARK:** That leads to the mistake I'd worry about most: turning the maintenance system into a guidebook for an attacker.

A security plan is useful to the wrong reader too. And many people can open a CAFM system. The helpdesk. Contractors. Sometimes tenants.

**CHALLENGER:** But if the lockdown plan isn't in the system, how will anyone find it?

**MARK:** With a reference number. The plan itself goes into a restricted store. So does any list of weak points, and anything about camera gaps or routines.

What's fine in the CAFM system is dull on purpose. A yes or no mark on the asset. The date of the last check. A reference number.

Watch the free-text comments as well. "Side shutter does not close" is a normal fault.

"Side entrance is open to anyone after six" is a security weakness, in a system that fifty contractors can read. It's the same door. It's a very different sentence.

### The people

**MARK:** The other easy mistake is to forget the people.

The government material doesn't prescribe one special training course. It does expect people who work at the premises to know the procedures, and their own role.

That includes your engineers and your cleaners. Early in the morning, they may be the only staff in the building.

So keep simple records. Who works at each site, contractors included. When each person last had the short briefing. The date and result of each exercise. And the actions that came out of it, with an owner.

Then add one planned task a year to look at the procedures again. Buildings change. So do the things people do in them.

## Part 7 (177 words, about 1.2 min)

### Tomorrow morning

**MARK:** Tomorrow morning, start with the official guide. Read it before you read anybody's brochure.

Then open your site list, and add three columns: main use, expected number with its method, and responsible person. Fill in ten sites. The blanks will tell you where the work is.

After that, agree the level of each site with the people who can decide it. Link the procedures to the assets. And run a first exercise, while a shutter that sticks is still only an embarrassment.

The first two steps cost mainly time, and they're useful even if the date moves. A clean list of sites, uses, people and responsibilities also helps with fire safety, insurance and future tenders.

### Close

**MARK:** So, does the side shutter close? If you can answer that for every site, with a date next to it, you've already done something useful for the people inside.

The site table, the weekly list and the official links are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. Use the official guidance, and take competent advice for your own sites.
