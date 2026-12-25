# Score Asset Criticality So That It Changes a Decision: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; MRI = "M R I"; SQL = "sequel"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1456. Estimated runtime at 150 wpm: 9:42 plus a 20 s end card.

## Part 1 (106 words, about 0.7 min)

### Hook

**NARRATION:** Twelve hundred assets in the register. Seven hundred and eighty of them are marked "High". That's sixty-five per cent.

On a stormy morning, three "High" calls arrive together. And the help desk still has to guess which one comes first.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not safety advice, and the scale you'll see is a starting point, not a standard. For anything that can hurt people, a competent person must decide the score.

I'll show you how to score assets with four plain questions, why you should never add up the points, and how to make the result change a real decision.

## Part 2 (276 words, about 1.8 min)

### What the word means

**MARK:** Criticality answers one question. How bad is it if this asset stops doing its job?

It doesn't say how old the asset is. It doesn't say how likely it is to fail. That chance changes with age, condition and repairs. So keep condition in its own field, and combine the two when you plan replacements.

Why does everything end up as "High"? Usually because each person scored from memory, with no written definitions. Then "High" means "I wouldn't like to explain this failure".

### Four questions

**MARK:** So write the definitions first. Ask about four consequences: safety, service, cost and environment. Score each one from zero to three.

Take service. Zero means nobody notices. One is a single room, or a few people. Two is a floor or a team that stops. Three is the whole building.

For cost, our example starts below five hundred pounds and ends above fifty thousand. Change those limits to fit your organisation. But keep the same table for every building, or you can't compare the results.

Safety has stricter rules. Score the worst harm that's reasonably possible, even if it seems unlikely or well controlled. Ask also how the asset can hurt somebody while it fails. It can fall, burn, leak or burst, or give an electric shock.

For alarms, fire protection and other protective devices, assume that the danger they guard against has already arrived. If you're in doubt, take the higher score until a competent person has decided.

And if losing a service can hurt people, like cooling for medicines, score it under safety too.

Legal inspection duties don't belong in this table. Give them their own field, whatever the scores are.

## Part 3 (306 words, about 2.0 min)

### Two assets, three points

**MARK:** Now you have four numbers, and somebody will want to add them up. It feels scientific.

Look at two invented assets. A fire pump scores three for safety and zero for everything else. Total: three. An office cooling unit scores zero for safety, then one, one and one. Total: three.

So on paper, a fire pump that fails is exactly as bad as a warm office. People in a warm office will tell you so. The fire pump won't say a word.

The scores are only ranks. A three is worse than a one, but nobody has shown that it's three times worse.

Use the highest single score instead. One three makes class A, whatever the other answers say. If the highest score is two, it's class B. If it's one, class C. And if all four are zero, class D.

Always store the four scores, not only the letter. When a manager asks why a small pump is class A, the answer is on the record.

### The machine in reserve

**CHALLENGER:** We have two chillers for the server room. If one stops, the other takes over. So neither is critical, right?

**MARK:** Not so fast. First, score the lost function as if there were no standby. Then record, in a separate field, whether a standby exists and has been tested under load.

A tested standby can lower the service score and the cost score by one step. In this method, it never lowers safety or environment. Both machines can fail together, for example because they share a power supply.

And a standby that nobody has tested counts as no standby. Store the date of the last test. If the test is overdue, or either machine is out of service, the field goes back to "no".

A competent person plans that test, because a test under load can itself stop the service.

## Part 4 (242 words, about 1.6 min)

### A hundred hours, or twelve and a half

**MARK:** Twelve hundred assets, at five minutes each, is a hundred hours of meetings. Nobody will come to the second one.

So score each type once. Say you have forty-five types, at ten minutes each. That's four hundred and fifty minutes. Then you look at sixty exceptions, at five minutes each. That's three hundred more. Together, it's twelve and a half hours.

Where do the exceptions come from? From the place, not from the machine. A cooling unit in an office is about comfort. The same model in a room with medicines or servers is something else. So ask the people who use each building for a list of such rooms, before you start.

Invite three voices: someone who maintains the assets, someone who uses the building, and someone responsible for safety. Two engineers alone tend to score how hard the repair is, not what the failure does.

### Let the system pick the letter

**MARK:** People enter the four scores. The class should be calculated. Then nobody can type an "A" without a reason.

The article has a query that does this. It ran in two small databases on ten invented rows, not on Maximo or MRI Evolution. So treat it as a pattern.

It has one test that you shouldn't drop. If one of the four answers is missing, the result is "Not scored". Without that test, an asset with a missing answer would quietly become class D. Treat an unscored asset like class A until somebody has answered.

## Part 5 (256 words, about 1.7 min)

### Is the list any good?

**MARK:** A finished list can still be wrong. So test it.

Look at the spread. If more than about a fifth of the assets are class A, read your definitions again. That limit is a suggestion, not a standard.

Then take pairs. Do your experts agree on which of two assets is worse?

Count the blanks, building by building.

And look at history, which is the most convincing test. Take the ten failures that caused the most trouble last year, and look up their class. If three of them are class D, your definitions miss something that people care about.

But don't force the spread, and never lower a safety score to improve it. A building full of life-safety systems will have many class A assets. That's correct.

### Make the letter do some work

**MARK:** If the class changes nothing, people stop keeping it right. So agree what it drives.

In our example, a missed planned visit on class A is reported at once. On class B, monthly. Class C, every quarter. Class D, once a year. But a missed visit that a law or an insurer asks for is reported at once, whatever the class.

The class can also suggest a priority for a call. Suggest is the important word. A loose label on a class A boiler isn't an emergency. A panel that hangs loose over a staircase is one, even in class D.

If people may be in danger, the emergency procedure of the site comes first. And the person who takes the call must be able to change the suggestion.

## Part 6 (146 words, about 1.0 min)

### The class D trap

**CHALLENGER:** So for class D, we can stop the maintenance and save some money?

**MARK:** Class D alone is no reason to do that. A competent person decides, and you record the name, the date and the reason.

Four things must all be true. The safety score is zero, also for the way the asset can fail. It isn't a protective device, and no other safety system depends on it. No law, insurer, warranty or manufacturer asks for the maintenance. And somebody will notice the failure, and report it.

A low class never cancels a legal inspection.

### When to look again

**MARK:** Don't plan to review the whole list every year. It's slow, and people skip it. Review one asset when something happens. A store becomes a server room. A standby fails its test. Somebody was hurt, or nearly hurt.

Write down who changed the score, when, and why. One sentence is enough.

## Part 7 (124 words, about 0.8 min)

### Ten bad days

**MARK:** Here's your job for tomorrow. Find the ten failures that hurt most in the past year. Look up the criticality of each one.

If they're all "High", ask how many other assets are "High" too. If some are "Low", you've found the first definition to repair.

Then start with one building, and connect the class to one real decision this month.

### Close

**MARK:** A letter in a register is worth nothing until it changes what somebody does on a stormy morning.

You'll find the scoring table, the query and a checklist with the article on the SCAITECHS website.

**NARRATION:** Thanks for your time. The organisations, assets and figures were invented. A competent person approves the safety scores, and you should test the query on your own release.
