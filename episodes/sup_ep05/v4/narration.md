# Worked Example: A Six-Week Hypercare Plan After an MRI Evolution Go-Live - narration

Presenter: Ada (AI-generated presenter). Challenger lines use the placeholder voice 'Challenger' (no voice chosen).
Words: 1876. Estimated runtime at 150 wpm incl. 20 s end card: 12:55.
Written forms are shown (captions); the SSML step speaks them (DB2 as 'D B two', SCAITECHS as 'Sky Tecks', CAFM as 'CAF-M').


## Part 1  (305 words, about 2.0 min)

### 0. Hook
**Ada:** Week two after Go-Live. Engineers at five hospitals open their task lists and find hundreds of jobs nobody planned.
**Ada:** And the data had passed every check before Go-Live.

### 0B. Roadmap
**Ada:** I'm Ada, an AI-generated presenter. In the episode on hypercare design, we decided what to sign before Go-Live. Today, a synthetic plan actually running, week by week, with the numbers.
**Ada:** The setting and the team. Two checks a day. A day in week one. Week two, and that frequency problem. Month-end. And the exit meeting.

### 1. The setting and the team
**Ada:** Our synthetic organisation is the in-house estates team of a private hospital group: fourteen hospitals and six clinics, running around the clock.
**Ada:** They're moving twenty-one and a half thousand assets, six thousand eight hundred planned maintenance schedules, a year of task history and a hundred and sixty engineers onto MRI Evolution, with reporting in Microsoft Power BI.
**Ada:** Three interfaces carry about three thousand messages a day: finance, HR, and a portal for specialist contractors like lift and medical gas engineers.
**Ada:** The exit criteria are the four from the design episode, signed by the service owner three weeks before Go-Live. Same half per cent interface tolerance, same ten working days.
**Ada:** Go-Live was a Monday at the start of a month.
**Ada:** That gave a full week of live running before the first weekend, and almost a month of live data before the first month-end.
**Ada:** And the team follows the risk. The reporting lead ramps up towards month-end. The functional and technical leads ramp down after it. The steady-state support lead is there from day one, half time, then full time for the last fortnight.
**Challenger:** The migration's finished. Why keep the data migration lead?
**Ada:** Because migrated-data questions arrive fastest in the first fortnight, and only the person who wrote the mappings can answer them in minutes instead of days. Keep them until the curve flattens.


## Part 2  (478 words, about 3.2 min)

### 2. Two checks a day
**Ada:** Every morning at half past seven, before day staff arrive, the team runs six checks, each with a written green and a written red. Interface errors against the half per cent line. Scheduled jobs, including maintenance generation. Counts against the cutover baseline. The Power BI refresh. New tickets against the forecast. And the contractor portal sync. Written thresholds mean nobody makes a judgement call alone at half past seven. The cutover baseline counts were captured the weekend before, with the same queries the check now runs. Hold on to that list. None of these six checks caught the problem from our opening, and in week two you'll see why.
**Ada:** Every red becomes a ticket.
**Ada:** Hospitals don't stop at five, so there's a short second check at half past seven in the evening: interfaces, jobs, and anything urgent waiting for the night shift.
**Ada:** The refresh check has a story. Power BI switches off a scheduled refresh after four failures in a row and emails the owner. Here the owner was a project account nobody read. So the team checked refresh history directly each morning, and moving ownership to a monitored service account went on the handover list.

### 3. A day in week one
**Ada:** Here's Thursday of week one. At half past seven, the check finds three leavers rejected by the HR feed, because of a date format, and it's a ticket before any user notices. Stand-up at nine, fifteen minutes, decisions only. The fix, a mapping change for one date field, approved by half past ten, and the three leavers reprocessed in order. A drop-in for the helpdesk after lunch. The daily note at half past four.
**Ada:** And the steady-state lead reviews the day's tickets at five.
**Ada:** The daily note is short on purpose: what was checked, what turned red, what was fixed and what's still open, so the service owner can read it in two minutes.
**Ada:** Week one brought ninety-two tickets, and fifty-three were "how do I" questions. That's the cost of train-the-trainer with no end-user training. The knowledge base grew from fourteen articles to twenty-nine, because every repeated question became an article the same day.
**Ada:** It helped that every hospital had a named super user, trained before Go-Live, who answered most questions on the spot and sent the rest in as clean tickets.
**Ada:** On day three, the service owner agreed a standing rule. Data fixes under fifty records, with a tested script and a backup, could be approved by the hypercare lead and reported at the next stand-up. Bigger ones still went to the service owner.
**Challenger:** Isn't a standing rule just loosening control?
**Ada:** It moves control to where the risk is. Small fixes still need a script, a backup and a reconciliation. It just stops a three-record fix waiting a day for a signature. The design episode says agree it before Go-Live. Here it took until day three, and that became a lesson.


## Part 3  (165 words, about 1.1 min)

### 4. Week two: causes, not tickets
**Ada:** In week two, the team stopped working tickets one at a time and grouped them by cause.
**Ada:** Eleven tickets about slow searches. Nineteen about the same three tasks. Six about the contractor portal. Three causes, not thirty-six problems.
**Ada:** Slow task searches came from an unfiltered default query. A filtered saved query fixed them for everyone at once. A security review found nine users with administrator rights left over from testing, removed the same day. And the drop-in sessions switched from general questions to the three tasks that caused most calls.
**Ada:** New tickets fell to fifty-eight.
**Ada:** That fall came from removing causes, not from closing faster. One cause couldn't be removed in time. The contractor portal rejected task descriptions over five hundred characters, about three tasks a week. It became a known issue with a workaround, an owner and a monthly review, and a lesson: ask interface partners for their field limits during design.
**Ada:** And then the engineers at five hospitals called about their task lists.


## Part 4  (301 words, about 2.0 min)

### 5. The frequency problem
**Ada:** Here's the most instructive issue of the six weeks. In the old system, the frequency field held the number three, and the unit, months, was implied by the schedule type. The import template had a separate unit column. For those schedules it was left blank, and the load defaulted it to weeks. Every three months became every three weeks.
**Ada:** That hit eleven hundred and twenty schedules, at the five hospitals whose data came from that old system. Four visits a year became about seventeen, and several hundred extra tasks landed in the first fortnight alone, on engineers who were already learning a new system.
**Challenger:** How did the cutover reconciliation miss eleven hundred schedules?
**Ada:** It counted schedules, and the count was right: six thousand eight hundred in, six thousand eight hundred loaded. It never compared next-due dates.
**Ada:** A behaviour check takes each migrated schedule, compares its next-due date in the old system with the first date the new one generates, and flags any difference of more than a few days. It would have flagged all eleven hundred and twenty before Go-Live.
**Ada:** The fix was one scripted correction for all eleven hundred and twenty. Tested on a copy. Approved by the service owner, because it was well over fifty records. Checked against the old system's next-due dates for a sample of fifty. And the extra tasks were cancelled with a recorded reason.
**Ada:** The lesson: reconcile behaviour, not just counts.
**Ada:** For planned maintenance, that's next-due dates. For costs, open balances. For service levels, the due times on open jobs. A count that matches only proves the records arrived.
**Ada:** The five whys went further. The unit column in the template was optional, the mapping specification never mentioned units, and the test migration had used a sample from a different source system, where units were explicit.


## Part 5  (179 words, about 1.2 min)

### 6. Rehearse, then close
**Ada:** Week three was the month-end rehearsal: the full Power BI estates pack, on month-to-date data. It found two real problems. One clinic was missing from the hospital breakdown, and a cost measure double-counted tasks with two cost lines. Both were fixed and re-tested by Friday.
**Ada:** A rehearsal in week three gives you more than a week to fix structural problems calmly. Skip it, and you find them on working day three, with everyone waiting.
**Ada:** Week four was quieter on purpose. The team closed the rehearsal fixes, ran the three-way reconciliation a second time, and the steady-state lead started shadowing every ticket.
**Ada:** Then the real thing. The month closed early in week five. A final refresh after the overnight extract. A green data health panel. And task counts and costs reconciled three ways, across MRI Evolution, Power BI and finance. One late purchase order explained the only difference, and the pack went out on working day three, the Friday of week five. Because the three-way check had been rehearsed twice, on the day it took an hour, not a morning.


## Part 6  (448 words, about 3.0 min)

### 7. Exit on evidence
**Ada:** Then weeks five and six, and the handover.
**Ada:** From week five, the steady-state team handled every new ticket under supervision and ran both checks themselves. The numbers tell the story. New tickets fell from ninety-two to fifty-eight, then thirty-seven, twenty-six, fifteen and eight. Level one resolution rose from forty-five to seventy-one per cent. And interface errors fell from about one per cent on an average day to well under a tenth, with even the worst day inside tolerance from week three.
**Ada:** At the exit meeting on Thursday of week six, each criterion was checked against evidence. The last P2 had closed on day nineteen, ten working days earlier. The worst interface day in the last fortnight was zero point two per cent. Month-end was issued and reconciled.
**Ada:** And level one ran at sixty-eight, then seventy-one per cent, with forty-four knowledge articles and three runbooks accepted in writing.
**Challenger:** And anything still open just carries on?
**Ada:** Only with an owner. Every open issue was fixed, accepted with a workaround, an owner and a review date, or transferred with notes. A known issue without an owner is just a problem that's been forgotten politely.
**Ada:** Hypercare closed on the Friday with an evidence pack: the signed exit table, the known issues, the runbooks, the baselines and reconciliation, a change log of every production change, and confirmation that service accounts now own the datasets and jobs. Total effort across six weeks was about a hundred and seventy-five person-days, heavy at the start, light at the end.

### 8. Lessons and close
**Ada:** The team wrote six lessons, each into a template so the next Go-Live starts with it. Reconcile behaviour, not just counts. Agree the standing fix rule before Go-Live. Give datasets and jobs to monitored service accounts at cutover. Ask interface partners for their field limits during design. Rehearse month-end in week three. And remove administrator rights left from testing before Go-Live.
**Ada:** So: sign the exit criteria before Go-Live, staff to the risk, and reconcile behaviour, not just counts. Know your organisation's own clock, too. Here, estates never stops, so the plan had two checks a day. A school estate might treat the first week of term as week one. A leisure site might move its check to six in the morning, before the gates open.
**Ada:** One thing to try before your next Go-Live: run a next-due-date comparison on a sample of fifty migrated schedules. It takes an afternoon. The article has the day-in-week-one timeline, the behaviour query, the effort budget and the exit pack.
**Ada:** And that closes the Support and Hypercare series.
**Ada:** Thanks for watching. Ada and her voice are AI-generated, and every example is synthetic. SCAITECHS is independent and not affiliated with MRI Software or Microsoft.

