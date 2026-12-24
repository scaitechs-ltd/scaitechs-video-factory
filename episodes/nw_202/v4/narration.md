# Failure Codes in Maximo: A Short List That Tells You Why Things Break: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"); SQL = "sequel"; PM = "P M"; IBM = "I B M"; OTHER = "other"; BROKEN = "broken"; UNKNOWN = "unknown"; ISO = "I S O". ISO 14224 is written as spoken. Read at about 150 words a minute.

Spoken words: 1418. Estimated runtime at 150 wpm: 9:27 plus a 20 s end card.

## Part 1 (87 words, about 0.6 min)

### Hook

**NARRATION:** Give a technician twenty problems to choose from, ten causes for each, and six remedies for each cause. You've just built twelve hundred possible answers.

And the one you'll get is OTHER.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll see how to build a short list of failure codes from the decisions you want to make, when to ask for each code, and how a hundred and twenty vague repair records became one clear action.

## Part 2 (250 words, about 1.7 min)

### The question nobody can answer

**MARK:** A manager asks a simple question. Why do our pumps fail so often?

Maximo has five years of repairs. Half of them say OTHER. Most of the rest say BROKEN. Which is true, I suppose. That's why somebody was called.

The usual reaction is to add more codes, and that makes it worse. Think of a technician with wet gloves and the next job waiting. They won't search sixty items. They'll take the first code that lets them finish.

So go the other way. Ask for fewer codes, and only for those that change a decision.

### Four levels, four questions

**MARK:** In Maximo, the codes form a tree. IBM calls it a failure hierarchy. It has four levels, and each one answers one question.

The failure class. What kind of asset is it?

The problem. What did we see?

The cause. Why did it happen?

The remedy. What did we do?

The most common design mistake is to mix them. "Bearing" is a part. "Noise" is something you notice. "No lubricant" is a reason. Put all three in the problem list, and two technicians will choose different codes for the same failure. And both of them are right.

One thing to check before anything else. The class normally comes to the work order from the asset or the location. If the asset has no class, or the wrong one, the technician sees no list, or the wrong list.

That holds for Maximo seven point six point one, and for Manage in Maximo Application Suite nine.

## Part 3 (237 words, about 1.6 min)

### Count the paths

**MARK:** Don't count your codes. Count the paths through the tree.

Our long design has twelve hundred. Now try six problems, five causes for each, and four remedies for each. That's a hundred and twenty.

Say you have two hundred pump repairs in a year. Spread them over twelve hundred paths, and most stay empty. Nearly every line in your report shows one job. That isn't a pattern. That's a diary.

Over a hundred and twenty paths, groups appear, twenty or thirty jobs together. And a group is something you can act on.

A practical start is five to eight problems, and three to six causes for each. That's our suggestion, not a rule from IBM.

### Start from the decision

**MARK:** How do you choose the codes? Write the decisions first.

Should we train people on assembly? Then you need a cause for poor alignment or assembly.

Is the maintenance interval too long? Then you need three causes: normal wear, blocked, and lubricant.

Repair again, or replace? Then the remedy must separate a replaced part from a replaced unit.

And if no decision depends on a code, remove the code.

**CHALLENGER:** What about human error? We have a code for that.

**MARK:** Take care with that one. A code that blames a person will not be used honestly. Would you tick it, about yourself, on a Friday?

"Assembly", "instruction missing", "ran outside limits". They describe the same events, and they tell you what to correct.

## Part 4 (212 words, about 1.4 min)

### Ask at the right moment

**MARK:** Timing matters as much as the list.

When a fault is reported, nobody knows the cause. The person who calls can only say what they see. During the repair, the technician confirms the problem. At completion, they add the cause and the remedy. And sometimes the cause isn't known at all.

So ask for all three codes on repairs of important assets. Don't ask on inspections, cleaning or planned services.

Make the codes mandatory only where they matter. For example, on corrective work for critical assets, when the work order becomes complete. You do that with a condition, not with one rule for everything. A field that's always mandatory gets a false answer.

And give people an honest way out. Keep one code called UNKNOWN, with a note. Six jobs with no known cause are better than six invented causes.

**CHALLENGER:** But I need to know it was the bearing, in the motor, on that fan.

**MARK:** Then you have three designs. Use the parts as problems: motor, fan, filter. It's simple, but you lose the symptom.

Or register the component as its own asset, but only if you really maintain it separately.

Or add one field for the component, beside the codes. That needs a small configuration, and it keeps the lists short.

## Part 5 (245 words, about 1.6 min)

### One afternoon, 120 repairs

**MARK:** Now let's do it. The data is invented.

A team had a hundred and twenty pump repairs in a year. Fifty-four said OTHER. Thirty said BROKEN. So eighty-four of them, seventy per cent, said nothing.

The other thirty-six were spread over twenty-two codes. So they didn't say much either.

Two technicians and an engineer took the notes from the same hundred and twenty jobs, and coded them again by hand. This time with a list of six problems. It took one afternoon.

And the largest group stood up and waved. Leaks at the seal. Forty-two jobs, two hundred and ten hours. And in twenty-six of those jobs, the first cause was poor alignment.

Twenty-six jobs at five hours each. A hundred and thirty hours a year.

What would it cost to act? The team refits about forty pumps a year. An alignment check takes one hour each time. Forty hours.

What would it save? Suppose the check prevents only half of those leaks. Thirteen jobs, five hours each, sixty-five hours.

Sixty-five minus forty. A net gain of twenty-five hours, plus thirteen seals and thirteen interruptions.

I know. You were hoping for a million. But it's a modest and honest result, and it comes from one code.

Now the caution. A code shows a pattern, not a proof. It's what one person believed at the end of a job. So before you spend money, look at three or four of the real failures with an engineer.

## Part 6 (234 words, about 1.6 min)

### Read, then change

**MARK:** Before you change your list, look at the one you have. The article gives you two read-only queries for a reporting copy. Check the column names in your own system first.

One shows the pairs of problem and cause on breakdown jobs. Empty columns are repairs with no code. The other shows codes that no work order has ever used. Check their age before you laugh at them. Some may be new.

Then change the list in a safe order. Take one asset family with many repairs. Recode a hundred closed jobs by hand, in a spreadsheet. It looks slow, but it finds the errors early. If two people can't agree on a code for the same note, the list is unclear, and you've found out for free.

Only then build it in a test system. Pilot it with one team for a month. Write down which old code matches which new one, and review the list twice a year.

And don't rewrite history to make a chart look clean. Old work orders keep their old codes.

If you work in oil, gas or petrochemicals, there's a standard to know, ISO fourteen two two four, the 2016 edition. ISO confirmed it in 2022, and its site still showed it as current in December 2026. It gives a common structure for reliability and maintenance data. It's detailed, so use the parts that fit your decisions.

## Part 7 (153 words, about 1.0 min)

### Tomorrow morning

**MARK:** Tomorrow morning, pick one asset family that keeps your team busy.

Check that those assets have the right failure class.

Run the first query, and count how many repairs have no useful code. That's your starting number.

Then ask one technician and one engineer for an afternoon, with a hundred closed jobs and a lot of coffee.

And later, when something changes because of the codes, tell the people who entered them. If the alignment check starts because of their work, say so. That's what keeps the data alive.

### Close

**MARK:** If you keep one thing, keep this. A failure code is a question. Ask only the ones where somebody is waiting for the answer.

The article on the SCAITECHS website has the queries, and a free workbook with those hundred and twenty invented jobs to practise on.

**NARRATION:** Thanks for watching. The figures were invented. Look at the real failure before you trust the code.
