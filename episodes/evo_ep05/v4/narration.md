# Case Study: A University Moves Its Planned Maintenance Into MRI Evolution

Spoken script. Presenter: Ada (AI-generated presenter). Challenger lines are read by a second voice, placeholder name "Challenger" (voices not chosen). Words are word for word the narration in scenecues.md; spoken forms (Sky Tecks, CAF-M, D B two) are as the voice should read them. Timings at 150 words a minute.


## Part 1 (623 words, about 4:09, starts 0:00)


### Cold open

**ADA:** A fume cupboard test, due on the tenth of March. Done on the second of April.

**ADA:** One scheduling setting decides how much slack next year's test has, and whether it lands in the exams.

**ADA:** I'm Ada, an AI-generated presenter.

**ADA:** Today we follow an invented university from seven spreadsheets to a compliance pack a committee can trust. Every name and number is synthetic. The method is the one we'd use on a real estate.


### The route

**ADA:** Seven steps. The brief. A week of profiling before anything moves. Six thousand eight hundred rows becoming a register. Frequencies, and that fume cupboard. Staggering a quarter. A pilot and three go-live waves. And the month the compliance number lied.


### The brief

**ADA:** DEMO University has forty-two buildings on two campuses: teaching blocks, laboratories, residences, a pool and two listed buildings. The work is shared between two dozen of the university's own engineers and specialist firms for lifts, fire alarms, water hygiene and fume cupboards.

**ADA:** Each trade keeps its own spreadsheet, seven in all, and the plant rooms still hold paper logbooks. Ask how many statutory checks are overdue this morning, and you get seven partial answers. The estates director wants a single regime an auditor can follow within six months, and a monthly pack the governing committee believes.

**ADA:** A campus adds one constraint most estates don't have. Labs are busy in term, residences are full in term, and some work can only happen when students are away. So the calendar is part of the design from day one.

**ADA:** The calendar comes before the schedules.

**ADA:** And one commercial point to settle early. MRI's public service description says its default is train-the-trainer: key staff become super users, and end-user training is delivered by the customer unless it's added through change control. Plan your own cascade, or the helpdesk will spend go-live answering how do I.


### Profile before you plan

**ADA:** The temptation is to import on day one.

**ADA:** This team resists. For one week, nobody loads anything; they count.

**ADA:** Six thousand eight hundred rows. Roughly a thousand and fifty are the same kit listed by more than one trade. Six hundred and ten point at a room called main plant room, on a campus where some buildings have nine plant rooms. Frequencies are written twenty-three different ways. And three hundred and eighty rows describe a job with no equipment behind it, such as clearing a block's gutters.

**ADA:** Then the finding that justified the whole week. In two of the sheets, the only sign that a job was a legal requirement was the colour of the row. Red meant statutory. There was no column for it.

**ADA:** A normal import reads values, not formatting, so it would have dropped the most important attribute in the file without a single error. A few lines of script turned the colour into a real column before anything moved.

**CHALLENGER:** So the week of counting is really about what a load would quietly throw away?

**ADA:** Yes. Before anything moves, every column, every abbreviation and every colour gets a written meaning and an owner.

**ADA:** The profiling week found one more gap, and this one wasn't in any sheet at all. The university has eighteen passenger lifts. The lifting equipment regulations expect lifts that carry people to be thoroughly examined at least every six months, and here the insurer's engineering inspector did those examinations. Because the insurer did them, no trade listed them.

**ADA:** That's thirty-six statutory examinations a year, invisible to every compliance figure. They went in as tasks delivered by the insurer, with the report attached as evidence. The same check found the pressure systems examinations, also done by the insurer, also missing. So ask every insurer, landlord and specialist which inspections they carry out on your behalf. If you can't see them, you can't prove them.


## Part 2 (779 words, about 5:11, starts 4:09)


### 6,800 rows become 4,950 assets

**ADA:** First the foundations: site, building, floor and room, with neutral building codes, because universities rename buildings after donors. The survey team loads the rooms that matter most first: plant rooms, then labs, kitchens and residences.

**ADA:** Then the register, and every step is on the bridge. Start with six thousand eight hundred rows. Take out a thousand and fifty duplicates. Move three hundred and eighty task-only rows to location tasks, because gutters aren't assets. Remove a hundred and twenty assets the survey proved had gone. Add two hundred and ten the survey found that no spreadsheet listed. And fold small items into grouped records under the registration rule, which takes out five hundred and ten more rows. Four thousand nine hundred and fifty.

**ADA:** Every one of the six thousand eight hundred rows ends up somewhere, with a reason.

**ADA:** The rule behind the merge is written down. Three triggers earn an item its own record: a legal inspection of its own, a breakdown history someone will want, or a replacement cost over the agreed limit. Anything without a trigger becomes one line per room with a count.

**ADA:** A three-week survey settles what the sheets can't. Two surveyors with tablets and pre-printed barcode labels walk every plant room, lab and riser, and the six hundred and ten main plant rooms become named, numbered rooms.

**ADA:** De-duplication runs in two passes. A script pairs rows that agree on building, equipment type and serial number. Then a weak match, on building and type alone, which a person reviews. In one plant room, the same air handling unit appeared in three trades' sheets, and a fourth line described a unit that had been taken out two years earlier.


### Frequencies, and the fume cupboard

**ADA:** The twenty-three spellings collapse into eight allowed values. The translation table stays on file, so any row can be traced back to what the sheet actually said. Watch bi-annual. In one trade's sheet it meant twice a year. In another, every two years. Same word, a four-fold difference in visits.

**ADA:** So every bi-annual is checked with the trade that wrote it.

**ADA:** Now the fume cupboard. In this example the maximum allowed between tests is fourteen months. Due on the tenth of March, tested late on the second of April. With a fixed fourteen-month interval, the next is due fourteen months after the due date: the tenth of May next year, about thirteen months after the test, so a month of slack. With a floating interval, it's due fourteen months after the test: the second of June. Zero slack, and in the middle of exams.

**ADA:** Float it, and let it run late three times in a row, and each cycle starts from a later date. The anniversary slides from March to June to the autumn, out of the vacation and into term, when the labs can't be shut down. And with zero slack, the first day late is a breach.

**ADA:** So the competent person chose differently from a simple maximum-interval rule. Fume cupboards run on a fixed twelve-month cycle, planned into the Easter vacation, inside the fourteen-month maximum.

**ADA:** Even a test a month late stays legal, and the date never leaves the vacation.

**ADA:** Condition-based tasks, like filter changes, float. Evolution calls the floating version shiftable; check the naming on your release. And note that specialist lab kit, like fume cupboards and local exhaust ventilation, is often missing from generic task libraries, so the university's competent persons wrote and signed those instruction sets themselves.


### Staggering a quarter

**ADA:** Fifteen hundred and sixty quarterly jobs. The spreadsheets piled far too many of them into the first week of the quarter: four hundred and eighty-four jobs, thirty-one per cent of the quarter, in one week.

**ADA:** Spread over twelve start weeks, the target is a hundred and thirty a week. The method is simple. Sort buildings largest first, and drop each one into the week with the lowest running total, keeping a building's jobs together so engineers aren't sent back three times.

**CHALLENGER:** If the target is a hundred and thirty a week, why is the new peak still twelve per cent?

**ADA:** Because a hundred and eighty-seven jobs, in residences and labs, can only be done when students are away. They all land in the Easter vacation week: twelve per cent, already over the target before anything else is added. The other eleven weeks carry a hundred and twenty-four or a hundred and twenty-five. The peak isn't a planning failure; it's the calendar, made visible, and the team staffs that one week with extra subcontract cover.

**ADA:** Then the statutory schedules are locked. Only the planned maintenance coordinator can unlock them, and every unlock records who, when and why. Locked doesn't mean frozen, though: the coordinator reviews the stagger every quarter, as buildings open, close and change use.


## Part 3 (530 words, about 3:32, starts 9:20)


### Pilot, then three waves

**ADA:** Six buildings run as a pilot for a month. Every week, Evolution produces the coming period's tasks, and the team lays them next to what the old sheets would have asked for. The sheets said two hundred and ninety-six. Evolution says three hundred. Four apart, and each of the four must be explained.

**ADA:** Eight more fume cupboard tests, for cupboards the old sheets never listed: the old regime was wrong. Six fewer water hygiene outlet checks, because those outlets had no schedule yet: the new regime was wrong, and was corrected. Two more pool tasks, because one plant item had been split into three on purpose. Plus eight, minus six, plus two: four.

**ADA:** The numbers didn't need to match. They needed to be explained.

**ADA:** The pilot also caught fourteen schedules on removed assets, and monthly emergency lighting tests landing on the same day in every building. All fixed. Then the remaining thirty-six buildings went live in three waves of twelve, timed into the summer vacation, each wave with its own first-run reconciliation. MRI's delivery method works in sprints, with components going live at sprint ends, which suits waves well.

**ADA:** Each wave started with the cascade. Six super users trained the supervisors, and supervisors trained their engineers on the phones they'd use, the week before their buildings went live. Helpdesk questions in each wave's first week fell from wave one to wave three, as the super users got better at it.


### The month the number lied

**ADA:** In month three the pack showed ninety-six per cent of statutory tasks done on time. Then a committee member asked how many faults those inspections had found. Nobody knew. The answer, once someone dug it out: thirty-one failed emergency lights, still not repaired after two months.

**ADA:** The fix was a process, not a report. Remedials are raised from the inspection itself, so the link is kept, and the pack shows remedials open more than thirty days, next to on-time compliance.

**ADA:** Finding a fault isn't the same as fixing it.

**ADA:** By month six: six hundred and forty statutory tasks due, six hundred and eight on time, ninety-five per cent. Thirty-two missed their date: eighteen were finished late, and fourteen are still open. Add eight still open from before, and the overdue figure at month end is twenty-two. Put that on the slide in words, or someone will subtract and get it wrong. The pack itself was built in Power BI on a read-only feed, and that build gets its own episode later in this series.

**ADA:** The committee now sees on-time compliance, overdue with its carry-over, and remedials, side by side, every month, from one set of definitions.


### Close

**ADA:** So: profile for a week, and look for meaning hidden in colour. Build the register on a bridge where every row has a reason. Fix statutory intervals, and read every bi-annual twice. Stagger around the calendar, and accept an honest peak. Reconcile every first run, and report remedials next to compliance.

**ADA:** Next time: a ceiling leak on a Friday night, one job, and two managers who can't agree whether the service level was met.

**ADA:** MRI Evolution is a product of MRI Software. Sky Tecks is independent and not affiliated with MRI Software. Examples are synthetic, and nothing here is professional or legal advice.

**ADA:** Thanks for watching.


---
Total: 1932 words, about 12:52 at 150 wpm, plus about 0:10 of end-card music and holds (cap 15:00).
