# An Asset Register You Can Prove

Spoken script. Presenter: Ada (AI-generated presenter). Challenger lines are read by a second voice, placeholder name "Challenger" (voices not chosen). Words are word for word the narration in scenecues.md; spoken forms (Sky Tecks, CAF-M, D B two) are as the voice should read them. Timings at 150 words a minute.


## Part 1 (763 words, about 5:05, starts 0:00)


### Cold open

**ADA:** Tuesday morning. An engineer drives forty minutes to service air handling unit seven. It was removed two years ago.

**ADA:** In one synthetic estate, that happened a hundred and twelve times a year.

**ADA:** I'm Ada, an AI-generated presenter.

**ADA:** And that estate isn't unusual. In SFG20's State of F M survey for twenty twenty-six, only fifteen per cent of respondents said their asset register was completely accurate. Today: how to build one you can prove, and keep proving.


### The route

**ADA:** Six stops on the way. What trust actually means, measured. The granularity rule. One classification list. The attribute matrix. Onboarding one building, with the checks most teams skip. And the habits that keep it true after the surveyors leave.


### Trust, measured

**ADA:** The same survey has two more numbers worth knowing. About one organisation in ten has no asset register at all. And thirty-eight per cent either don't update theirs on a schedule or don't know how often it's updated.

**ADA:** You can tell a register is trusted when nobody keeps a private copy any more.

**ADA:** That rests on four properties you can measure. Complete means nothing that needs servicing or replacing is missing. Accurate means a walk round the building finds what the records say. Consistent means two boilers on two sites look alike in the data. Current means a change made on Tuesday is in the register by the following week.

**ADA:** Then turn each into a percentage you can publish. Completeness: statutory assets with live planned maintenance, divided by statutory assets found. Accuracy: from a sample walk, assets found exactly as recorded. Consistency: records that pass your attribute rules. Currency: site changes recorded within ten days.

**ADA:** The sample walk is the honest one. In a synthetic estate, forty assets were picked at random and walked. Thirty-four were exactly as recorded. Three didn't exist any more. Three were there, but in a different room from the one recorded. Anything you pass that isn't in the register goes on a separate list. Accuracy: eighty-five per cent, and six records to fix. The State of F M survey makes a related point. Organisations using software put their register accuracy at around seventy per cent, against around sixty for spreadsheets and paper. Software helps. It doesn't do the job on its own.

**ADA:** How much can forty assets tell you? Enough to see a problem, not enough to quote a number. At eighty-five per cent, a sample of forty carries a margin of about eleven points either way, at the usual ninety-five per cent confidence. To get that down to about five points, you need around two hundred.

**ADA:** So quote it honestly: eighty-five per cent, from forty, give or take eleven.

**ADA:** Then build up to two hundred over a few months of rolling walks, a different forty each time.

**ADA:** The UK government's asset data standard asks for exactly this: regular sample surveys, each covering different assets, so over time the whole register is checked.


### The granularity rule

**ADA:** Registers rarely fail because data is missing. They fail because the level of detail changes from one surveyor to the next. In a synthetic housing provider, one region recorded every emergency light fitting, twelve hundred and forty of them. The other recorded one line per building. So the two regions' compliance figures meant different things, and when a light failed its yearly test in the second region, the record could only say it was somewhere in the building.

**ADA:** So decide detail by asset type, never by surveyor, with three questions. One: is it serviced on its own schedule? Two: is it inspected on its own, for the law or for the insurer? Three: will anyone ever ask what that one item cost, or how often it broke? A single yes means its own record. Three noes mean a grouped line with a count, or a component under a parent.

**ADA:** When in doubt, look at the paperwork.

**ADA:** If the inspector's certificate lists items one by one, record them one by one.

**ADA:** Apply that and the answers sort themselves. Fire doors inspected door by door get a record each. Standard office light fittings get one grouped line per floor, with a count. Boilers, lifts, generators and fire alarm panels are always individual, because each one has its own service and its own certificate.

**ADA:** One yes is enough.

**CHALLENGER:** Why not record every component, just to be safe?

**ADA:** Every extra level is something to update each time a part is swapped, and in practice nobody does. A deep tree that's out of date is worse than a shallow one that's correct. Add a level only where it earns its keep: the supply and extract fans inside an air handling unit, say, because they fail and get serviced on their own.


## Part 2 (783 words, about 5:13, starts 5:05)


### One classification list

**ADA:** Every asset needs exactly one classification, from one controlled list. That single choice drives which planned maintenance it gets, its criticality, which attributes are mandatory, and how it's reported. So one person owns the list. Each class points to a set of maintenance tasks, or carries an explicit 'no planned maintenance' flag. And a catch-all class called other or miscellaneous is not allowed anywhere near production. When a surveyor finds something that fits nowhere, it waits in staging while the owner decides, ideally within a week, and a new class only goes live once its maintenance tasks are attached.

**ADA:** Many UK estates align their classes with a maintenance library such as SFG20, which publishes more than fifteen hundred maintenance schedules and updates them through the year.

**ADA:** SFG20 and MRI have presented an integration where Evolution pulls schedules through an interface, creating classifications and maintenance templates, with criticality carried across. It needs an SFG20 licence, and which route your edition supports is one to confirm with both companies.

**ADA:** Here's where that bites. If the same classes also arrive in your migration templates, you get two of everything, and planned maintenance doubles. Decide one source per class before the first load.

**ADA:** And keep criticality short. The government standard uses four colours: red for statutory, pink for business critical, amber for function critical, and green for discretionary. Make it drive reactive priority defaults and the order of capital replacement, or nobody will bother keeping it right.


### The attribute matrix

**ADA:** Start with the label on the machine. Give each survey team its own block of barcode numbers, so two teams can never issue the same one, and record the barcode in the same visit as the asset, never later from memory.

**ADA:** Evolution's asset record has dozens of fields, from manufacturer and model to replacement cost and risk scores. Try to fill them all for every asset and the survey never ends. The attribute matrix decides which fields are compulsory for which kind of asset. Four fields for everything: classification, location, description and status. Barcode, serial number and install date for statutory and safety assets. Condition, with its survey date, for those too. For expensive plant, add what it would cost to replace and how long it should last. And a quantity for anything grouped.

**ADA:** That survey date matters more than it looks.

**ADA:** A grade of C from six years ago tells you almost nothing about today.

**ADA:** If you need a scale, the government standard uses the British Standard eighty-five forty-four grades: A as new, B serviceable, C needing major repairs, D replacement advised, E upgrade needed, F asset required, and X for unknown. Agree the scale before the survey, not after.

**ADA:** Descriptions follow one pattern as well. Type and number, one key characteristic, then a hint of where: Boiler two, gas fired, two hundred and fifty kilowatts, roof plant room one. The location field stays the truth; the description just helps a human find it.


### Onboarding one building

**ADA:** Let's onboard one synthetic building. This time it's a synthetic sports centre. The surveyors arrive with everything decided in advance: the rooms they may use, the classes they may choose, the matrix, the grading scale, and a block of barcode numbers that only their team can issue. They start in the plant rooms, where most of the value is, and work down through the floors.

**ADA:** Before a single row goes near the live system, it sits in a staging sheet and gets checked. Three hundred and eighty-six rows came back. Seven named rooms the hierarchy didn't have, and three of those were a roof plant room built after the last survey. Four barcodes appeared twice. Eleven had the wrong class. And twelve statutory assets had no serial number or no install date.

**CHALLENGER:** Wouldn't it be quicker to import everything and fix it in the system?

**ADA:** Once a duplicate is live, planned maintenance and mobile tasks start using it, and now you're fixing history, not a spreadsheet. Correct the sheet, add the missing rooms to the hierarchy, then load. Afterwards, count the live records by class and by room and compare them with the sheet. Three rows were true duplicates and were removed; three hundred and eighty-three went live, and the counts matched to the row.

**ADA:** That matching count is your proof. If an auditor asks how you know the import was complete, you show two numbers that agree, by class and by room. And the duplicated barcodes? Three were the same asset listed twice. The fourth was an old label, peeled off and reused, which is exactly why each team gets its own block.

**ADA:** One more gate before go-live.

**ADA:** And nothing statutory goes live without a maintenance schedule attached, or a signed note saying why it doesn't need one.


## Part 3 (410 words, about 2:44, starts 10:18)


### Keeping it true

**ADA:** The day the surveyors leave is the most accurate your register will ever be, unless something changes in how work is closed. Our ghost air handling unit is the proof: it was replaced during a repair, and nobody told the register.

**ADA:** So the register has to be updated by the job itself, not by a yearly clean-up. When an engineer replaces an asset, closing the job should prompt for it. The old asset's status changes, never deleted, the new one is created, and the planned maintenance moves across.

**ADA:** It matters more with version seven's IoT Hub. A sensor reading is only useful if it's attached to the asset that's really there. Attach it to a ghost, and alarms go to a machine that left two years ago.

**ADA:** Add a rolling check on top. Each year, verify a share of sites on foot, using whatever mobile tools you're licensed for, so every site is walked at least once in your survey cycle. Give each region or contract a named owner for its slice of the register. And never delete an asset that has history; change its status, so its past work keeps its home.

**ADA:** In our synthetic estate, the monthly checks took ghost visits from a hundred and twelve a year to zero in six months. At an average of eighty-five pounds a visit, that's about nine and a half thousand pounds a year that was being spent servicing nothing.

**ADA:** Five queries, run on the first Monday of the month. Anything active that has no room. Anything statutory with no schedule running. Schedules still running on assets marked inactive, which is where ghost visits come from. Barcodes used twice. And grades that are older than your survey cycle.

**ADA:** And publish the four trust numbers every month.

**ADA:** In the synthetic estate, currency moved most, from forty to eighty-six per cent, simply because closing a job now asked the question.


### Close

**ADA:** So: measure trust with four numbers and a sample walk. Decide detail by asset type, and follow the certificate. One classification list, one source per class. An attribute matrix, with dated condition grades. And make replacement on site update the register on site.

**ADA:** Next time: planned maintenance in three layers, and why a hundred per cent compliance can hide a thirty-three day gap.

**ADA:** MRI Evolution is a product of MRI Software. Sky Tecks is independent and not affiliated with MRI Software. Examples are synthetic, and nothing here is professional advice.

**ADA:** Thanks for watching.


---
Total: 1956 words, about 13:02 at 150 wpm, plus about 0:10 of end-card music and holds (cap 15:00).
