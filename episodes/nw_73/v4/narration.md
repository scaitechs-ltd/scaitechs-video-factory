# Keeping Asset Data Accurate: The Weekend and the Two Years: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CAFM = "CAF-M"; SFG20 = "S F G twenty". Read at about 150 words a minute.

Spoken words: 1490. Estimated runtime at 150 wpm: 9:56 plus a 20 s end card.

## Part 1 (88 words, about 0.6 min)

### Hook

**NARRATION:** Here's an invented asset register. The migration goes beautifully. One year later, the register has lost sixteen points of accuracy, and nobody has made a single typing mistake.

The building changed. Nobody told the system.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll see the arithmetic behind those sixteen points, a short set of checks that works before, during and after a migration, and one small habit that lets your engineers keep the register right for you.

## Part 2 (172 words, about 1.1 min)

### Two ways to lose a register

**ADA:** There are two ways to lose the same register.

The first is sudden. A migration moves thousands of records in one weekend. If one rule is wrong, it's wrong on every site by Monday. The good news is that you find out within days, and there's a team ready to help.

The second is slow. One pump is replaced without a note. One room is renamed. One unit is removed.

Each error is tiny. Nobody notices for two years. And then trust fades, and people start keeping their own private lists. You know the ones. "Real asset list, use this one."

Most organisations prepare for one of the two. The project has a plan, a budget and an end date, and then everybody leaves. Or a careful person looks after the register for years, and a migration arrives with a fixed date and no time for the data.

The answer to both is the same. A short set of checks that never stops. The project builds them, and daily work inherits them.

## Part 3 (199 words, about 1.3 min)

### The arithmetic of drift

**ADA:** The slow kind has a name: drift. It's the part of the register that becomes wrong each month, because a change on site wasn't recorded.

Let's put numbers on it, with that invented register.

On the day after the migration, it's ninety-six percent accurate. Every month, one and a half percent of the assets change on site. They're replaced, moved or removed.

If nobody records those changes, where are you after twelve months? At about eighty percent.

That's the sixteen points. No disaster, and no villain. Just twelve ordinary months.

Now suppose half of the changes are recorded. You end near eighty-eight.

And with eighty-five percent recorded, you end near ninety-three. That's the difference between a register that people use and one they apologise for.

**CHALLENGER:** Where does one and a half percent come from?

**ADA:** It's an assumption, so replace it with your own. Count the replacements, the moves and the removals in a normal month. Divide by the number of assets.

The model is simple on purpose. It ignores repairs to the data, and it treats every asset the same. But it's good enough for a budget meeting. Put those sixteen points next to what your last clean-up gained.

## Part 4 (329 words, about 2.2 min)

### Six checks, three lives

**ADA:** So, which checks? There are six.

Count the assets, by class and by site. Test the mandatory fields. Look for duplicates.

Then test that each location is right. Test that the maintenance schedules point to live assets. And test that the old number is there.

What's nice is that each check has three lives. Only the question changes.

Take the count. Before the move, it asks: what do we have? At each load: did it all arrive? And every month after: what was added, and what was lost?

Or the schedules. Before: which assets have none? At the load: did each one arrive? Every month after: are we still planning visits to something that's gone?

If those checks live in a consultant's private spreadsheet, they leave with the consultant. Put them in a shared place, with an owner who stays.

### Limits before results

**ADA:** Next, decide what "good enough" means. As a number, and before the first load.

After the first load, every limit looks like an excuse or an attack.

For example, every safety-critical asset has a valid location. A hundred percent. Every statutory schedule has a next due date. A hundred percent. Mandatory fields are filled, across all assets: ninety-nine percent. Active assets that share a number: zero. And differences that nobody can explain in writing: zero.

Those are examples. Yours depend on the kind of asset, and on the risk.

### Every record goes somewhere

**ADA:** Then every record in the old system needs a destination. It's loaded. Or it's excluded, for a reason that somebody approved. Or it's rejected, with a reason and an owner.

And rejected isn't a place to live. Each one is repaired and loaded, or it's excluded properly.

Add up the groups, and you should be back at the number you started with.

**CHALLENGER:** If the total matches, we're done, aren't we?

**ADA:** Not yet. One building can be ten assets short while another has ten too many. The total looks perfect.

Compare by site and by class. Never only the grand total.

## Part 5 (225 words, about 1.5 min)

### History, and one small field

**ADA:** There's something a late project loves to drop. The history. It's often larger than the register itself, and nobody asks for it on the first Monday.

For some buildings, that's a legal question. For occupied higher-risk buildings in England, there's a list in Schedule 1 of the Higher-Risk Buildings, Keeping and Provision of Information et cetera, England, Regulations 2024. They've been in force since the sixteenth of January 2024, and you can read them on legislation dot gov dot UK.

The list includes records of certain maintenance and repairs created in the last seven years. Agree the choice with your compliance lead, and write it down.

And always store the old asset number in the new record. It costs one field. It's the only bridge back to the archive.

### The handover

**ADA:** When a new building is finished, you get keys, drawings and a list of defects. A migrated register deserves the same, because the people who know its problems are about to leave.

So the owner should receive the checks, in a form they can run. The score on the day of go-live. The open list, with a name and a date on every line. The old and new numbers, side by side. And the decisions, with the reasons.

Bring that person in before the last rehearsal, not after go-live. Then they'll know why each rule exists.

## Part 6 (295 words, about 2.0 min)

### The pump that was always broken

**ADA:** Now daily work. Your engineers see the assets every day. They're the best source of change you have. But they won't fill in a second form, and I can't blame them.

So make it part of closing the job. Was the unit replaced? Yes, or no.

If it's yes, the old asset is retired, and it keeps its history. A new asset is created, with its own number. The maintenance schedule moves across to the new one. And the data owner checks a sample every week.

**CHALLENGER:** Isn't it quicker to type the new serial number over the old one?

**ADA:** Much quicker. Here's what it costs, in an invented plant room.

One pump shows fourteen failures in six years. Terrible pump. A replacement is approved.

But the pump in the room is eight months old. It had been replaced twice, and each time somebody typed over the serial number. The new pump had inherited the crimes of its grandparents.

New unit, new record. Then you can count failures for each unit, and separately for the position in the building. If the third pump in the same spot fails, perhaps the pump isn't the problem.

The step people forget is the schedule. The article has a query for Maximo that finds active maintenance on closed assets, and it only reads. In MRI Evolution, ask the same question of an export.

### Compare two exports

**ADA:** And here's the cheapest check of all. Save an export of the register on the first day of each month. Compare it with the last one.

Don't only compare the totals. One asset can vanish and another can appear, and the total doesn't move.

And if a large site shows no replacement and no move for six months, that isn't perfection. The site is probably not reporting.

## Part 7 (182 words, about 1.2 min)

### The mistakes

**ADA:** The mistakes, gathered in one place. Setting the limits after seeing the results. Trusting the grand total. Leaving the old numbers behind. Typing over a serial number. And letting the project close before the register has an owner.

### Tomorrow morning

**ADA:** Tomorrow morning, take one export of your register and save it with today's date. That's it. You've got a baseline.

Then ask one engineer a friendly question. When you replaced something last month, how did you tell the system? Listen carefully to the pause.

Next month, take the second export and compare. The article has a small Python script for that. It reads two files, and it changes nothing.

And if a migration is coming, start now with the limits. Write down five numbers, and get them agreed while everybody's still calm.

### Close

**ADA:** A migration gives you one good day. What you do in the ordinary months decides how long it lasts.

The drift script, the sample files, the query and the sources are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. Use your own numbers, and test every check outside production first.
