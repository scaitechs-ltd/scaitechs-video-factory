# Find Every Automation Script on an Object Before You Change It: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 402. Estimated runtime at 150 wpm: 2:41 plus a 20 s end card.

## Part 1 (155 words, about 1.0 min)

### Hook

**NARRATION:** You turn off one light in your house, and the light comes back on. Somewhere, there's a second switch that nobody told you about.

Software can have hidden switches too. In IBM Maximo, a hidden switch is often a small script that nobody remembers adding.

**MARK:** I'm Mark, an AI-generated presenter. SCAITECHS is independent, and isn't affiliated with IBM.

Here's the message. Before you add a new script in Maximo, look for the scripts that are already there.

### Why it matters

**MARK:** An automation script is custom logic that Maximo stores and runs. A launch point tells Maximo when to run the script.

The Automation Scripts application opens one script at a time, so it's slow to see everything on one object. One work order object can hide many scripts.

And don't count on the order. When several scripts share the same object and event, never assume which script runs first. Two of those scripts can set the same field.

## Part 2 (247 words, about 1.6 min)

### Five checks

**MARK:** So here are five checks to make before you change anything.

Number one. Ask the database for every script with a launch point on your object. The article has a read-only query that lists each script, its language and its status.

Number two. Look for scripts that have no launch point at all. Some releases also run a script because of its name, for example a name that ends in dot save. The main documentation doesn't describe this behaviour, so treat each match as something to check, not as a certainty.

Number three. Open each launch point, and read its save context and its condition. The save context and the condition decide where your new logic belongs.

Number four. Question every launch point that's inactive. A script that was switched off during testing is easy to switch on again by mistake.

Number five. Repeat the search for the child objects, such as work order tasks and labour transactions.

Remember one limit. The queries in the article don't show a script that's only called from another script.

### Close

**MARK:** Get your system owner's approval, and run the queries outside production first. Then keep the results with your change record. The same tables exist in Maximo Manage 9.2, so your list can also help you to prepare an upgrade.

Both queries are in the article on the SCAITECHS website.

Look for the other switches before you add another one.

**NARRATION:** This is general information, not advice, and the queries come without warranty.
