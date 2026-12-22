# Helpdesk, Reactive Jobs and SLAs in MRI Evolution: Define the Clock

Spoken script. Presenter: Ada (AI-generated presenter). Challenger lines are read by a second voice, placeholder name "Challenger" (voices not chosen). Words are word for word the narration in scenecues.md; spoken forms (Sky Tecks, CAF-M, D B two) are as the voice should read them. Timings at 150 words a minute.


## Part 1 (578 words, about 3:51, starts 0:00)


### Cold open

**ADA:** Friday, twenty to eleven at night. Water is coming through a ceiling, and a stopwatch starts.

**ADA:** On Monday, two managers look at the same job. One says the service level was breached. The other says it was met.

**ADA:** I'm Ada, an AI-generated presenter.

**ADA:** Both of them are reading the system correctly. The argument isn't about the data. It's about a clock that was never written down, so each of them is using a different one. Today we write it down.


### The route

**ADA:** We'll follow one job from the phone call to the monthly report. Timestamps first. Triage in under two minutes. The clock, with hours and holidays. Pauses, and that Friday leak. Escalation on the same clock. The denominator that decides your headline figure. And three warnings from the field.


### Timestamps, not statuses

**ADA:** Every reactive job goes through the same steps: logged, triaged, dispatched, attended, made safe, fixed, closed, and feedback. Service levels are measured between timestamps, so each step change needs one.

**ADA:** And the most important habit isn't in the software at all. Engineers record arrival and completion on site, on the device, at the moment they happen.

**ADA:** An engineer who attends at nine and types the arrival at five has turned a measurement into an estimate, and every chart downstream repeats it. MRI describes real-time service level monitoring and automatic escalation. Both depend on that tap.

**ADA:** And a basement plant room with no signal is no excuse: MRI's mobile material describes offline working with the date and time stamped on the device, sent when the signal returns.

**ADA:** Everything after this rests on that one tap.

**ADA:** The system stamps logging, dispatch and closure by itself. Arrival, made safe and fixed only exist if a person on site taps them. So those three taps are what you train, audit and talk about in toolbox meetings.


### Triage in under two minutes

**ADA:** Triage is the most valuable two minutes in reactive work. The operator chooses the place from the hierarchy rather than typing it. Links the equipment if the caller can name it, so its breakdown record grows. Chooses what's wrong from a fixed list. And takes a name and number for updates.

**ADA:** Priority shouldn't be a guess either. Each problem type carries a starting priority, and how critical the location is moves it up or down. Loss of heating is urgent in an office, an emergency on a care home ward, and routine in a store room.

**ADA:** Here's the matrix at work. A caller says the server room is getting hot. Location: the data room on floor one. Problem type: loss of cooling, which defaults to urgent. The room is flagged high criticality, so it becomes an emergency automatically, and nobody had to decide under pressure.

**CHALLENGER:** So how many problem types should we have?

**ADA:** Usually around thirty. A list people can hold in their heads beats an exhaustive one nobody uses. Review them twice a year against real calls, and watch the share logged as other. If it climbs past about three per cent, a new type is hiding in the free text.

**ADA:** Some contracts are strict about this. One public sector F M contract schedule we've read counts a wrongly assigned priority as a performance failure in its own right. So triage isn't admin. It's the first measured step.

**ADA:** Version seven adds Agora Assistant, which MRI positions as an intelligent helpdesk. If it suggests problem types or priorities, hold it to the same controlled list and the same matrix, and review a sample of its suggestions every week.


## Part 2 (713 words, about 4:45, starts 3:51)


### Define the clock

**ADA:** A service level is a promise, and a promise needs a clock. Per priority, the page answers four questions. How fast must someone arrive? How fast must it be fixed? Which hours count: all of them, or office hours, and with which holidays removed? And when may the clock stop, who stops it, and who signs that off?

**ADA:** Both sides sign that page before anyone touches configuration.

**ADA:** Then lock the targets in Evolution, so nobody can quietly extend them one job at a time. Changes to the page go through the same two signatures, and apply from the first of a month, to new calls only.

**ADA:** Now the arithmetic. Take a routine fix target of five working days, on an eight-till-six clock: fifty counted hours. The call comes in at four thirty on a Thursday. That day counts ninety minutes. Friday counts ten hours, the weekend nothing, then ten each on Monday, Tuesday and Wednesday, and the final eight and a half on the next Thursday. It falls due at four thirty, exactly a week later.

**ADA:** Now let the same call arrive on the Thursday before Easter. Good Friday and Easter Monday don't count, so the due time lands on the Monday after, eleven days from the call. A calendar without the holidays would show a breach on a job the contract says was on time. And which calendar? Easter Monday is a bank holiday in England, Wales and Northern Ireland, but not in Scotland. Name someone to update the calendars every year.

**ADA:** And one line people leave off. On an office-hours clock, a call that arrives at seven in the evening doesn't start counting until eight the next morning. Put it on the page.

**ADA:** If you want a reference point, published public sector contracts show the same shape. One council's F M service schedule sets its top priority at two hours to attend, or three in its non-core category, six hours to put right, and one hour to release someone trapped in a lift.


### Pauses, and the Friday leak

**ADA:** Back to the leak. Priority two, fix within twenty-four hours, clock running around the clock. Logged on Friday at twenty to eleven. Attended at ten past one and made safe. The source is a burst pipe in the flat above, and nobody can get in. At half past two on Saturday morning the clock is paused for access, and the duty supervisor approves it ten minutes later, with the reason: no access to the flat above. Access comes at half past five on Sunday morning. Fixed at ten past seven.

**ADA:** Do the sums on the clock, not the calendar. Elapsed time: thirty-two and a half hours. Paused: twenty-seven. Clock time: five and a half hours against a twenty-four hour target.

**CHALLENGER:** So which manager is right, A or B?

**ADA:** It depends on one field. If the contract allows access pauses and the pause was approved, by the named person, with a reason, it's met. If nobody approved it, manager A is right, and it's breached by eight and a half hours.

**ADA:** So every pause needs a reason and an approver, recorded on the job.

**ADA:** Keep the list of pause reasons short: no access, waiting for parts, waiting for the client's decision. Let engineers request a pause, but only a named supervisor approve it, within an hour, or the clock keeps running.


### Escalate on the same clock

**ADA:** The point of escalation is a warning while there's still time to act. A common pattern alerts a supervisor at the halfway mark and a manager at eighty per cent. On a four-hour attend target, those fall at two hours and at three hours twelve minutes.

**ADA:** In a synthetic example, a team switched escalation on for routine jobs. At one minute past eight on Monday, a hundred and forty emails arrived at once.

**ADA:** The alerts had been timed in plain elapsed hours, weekend included, while the targets ran on office hours. Different clocks for the same jobs. Once the alerts used the working calendar too, the flood stopped, and the test pack gained two awkward cases: a Thursday-afternoon call, and one on the eve of a bank holiday.

**ADA:** And send alerts to named people.

**ADA:** A shared mailbox reads them to nobody. Emergencies go to the duty manager's phone; routine alerts go to the supervisor who owns that contract.


## Part 3 (659 words, about 4:23, starts 8:36)


### The denominator

**ADA:** Now the headline figure. Routine jobs closed this month: four hundred and twelve. Inside target: three hundred and seventy-one. Ninety per cent.

**ADA:** Looks healthy. Now look at what's missing.

**ADA:** Meanwhile twenty-three jobs are still open and already late. Put them in the bottom of the fraction and the figure drops to eighty-five point three. Neither number is a calculation error. The contract has to say which one it means.

**ADA:** We recommend the target basis: a breach is reported in the month it happens, not in the month someone finally closes the job. Otherwise the worst jobs hide in next month's figures, or never appear at all.

**ADA:** First-time fix has the same trap. Of a thousand jobs, ninety-six needed a second visit, and forty-four were the same fault returning within a fortnight. That leaves eight hundred and sixty, eighty-six per cent. But you can only spot a returning fault if the job is linked to the asset. Without the link, those forty-four look like new jobs and the score looks better than it is.

**ADA:** Duplicates distort the figure from the other side. When something visible breaks, three people phone it in. If the operator logs three jobs and closes two as duplicates five minutes later, those two count as fixed inside target. In this month's four hundred and twelve, nineteen were duplicates closed that way. Take them out, and on-time drops from ninety per cent to eighty-nine point six.

**ADA:** So give duplicates their own closure code, linked to the original job.

**ADA:** Exclude that code from every service level calculation, and callers still get updates through the original job. Then watch the duplicate rate itself. A building that generates many is telling you its problem is visible to a lot of people, and nobody has told them it's in hand.

**ADA:** Work out met or breached in exactly one place, and have every screen read that answer: the helpdesk view, Evolution's dashboards, the client portal, and Power BI if you use it. Then every meeting starts from the same number. And before the monthly meeting, pick twenty jobs at random from a plain export, work out the clock by hand, and compare. If even one disagrees with the system, find out why before the slide goes anywhere.


### Three warnings

**ADA:** Three warnings. First, priority inflation. A synthetic college saw its urgent calls double in half a year while the buildings stayed exactly the same. On-time performance for urgent work slid from ninety-four per cent to seventy-nine. When everything is urgent, nothing is.

**ADA:** The fix: a monthly review of urgent calls against the matrix.

**ADA:** Second, unapproved pauses. A provider reported ninety-seven per cent. The client's audit found eighty-eight. The gap was sixty-one jobs where someone had stopped the clock for access and nobody had signed it off.

**ADA:** Third, late status updates, entered from the van at the end of the day. They turn every service level report into fiction.

**ADA:** All three are cured the same way. Write the rule down, look at it every month, and talk it through internally before any figure goes to a client. And when a definition changes, switch it on the first day of a reporting month, never halfway through, so no figure mixes two sets of rules. If you use version seven's expanded Customer Satisfaction module, define its score the same way, and decide whether an unanswered survey counts.


### Close

**ADA:** So: timestamps tapped on site. Two-minute triage with a matrix, not a guess. One page that defines the clock, the holidays and the pauses, signed by both sides. Escalation on the same clock. And one met flag, on the target basis, used everywhere.

**ADA:** Next time: mobile working with MRI Evo GO, and two hundred and fifty megabytes of photos uploading at lunchtime while a priority one waits behind them.

**ADA:** MRI Evolution is a product of MRI Software. Sky Tecks is independent and not affiliated with MRI Software. Examples are synthetic, and nothing here is contractual or legal advice.

**ADA:** Thanks for watching.


---
Total: 1950 words, about 13:00 at 150 wpm, plus about 0:10 of end-card music and holds (cap 15:00).
