# What Good Level 1 to Level 3 Support Looks Like - narration

Presenter: Ada (AI-generated presenter). Challenger lines use the placeholder voice 'Challenger' (no voice chosen).
Words: 1891. Estimated runtime at 150 wpm incl. 20 s end card: 13:00.
Written forms are shown (captions); the SSML step speaks them (DB2 as 'D B two', SCAITECHS as 'Sky Tecks', CAFM as 'CAF-M').


## Part 1  (377 words, about 2.5 min)

### 0. Hook
**Ada:** This ticket cost twenty-two dollars to log.
**Ada:** By the time it closed, it had cost almost nine hundred.
**Ada:** And nothing in it was hard.

### 0B. Roadmap
**Ada:** I'm Ada, an AI-generated presenter. Today we follow one ticket through every level of support, and watch what each level costs.
**Ada:** First the ticket that bounced. Then what level one, level two and level three should each have done. Then priorities, the vendor line, and the four numbers that tell you support is working.

### 1. The ticket that bounced
**Ada:** A synthetic regional airport. It's quarter-end, and finance says September's maintenance costs are eighteen per cent lower than the platform's own figures.
**Ada:** No error on any screen. Every dashboard green.
**Ada:** Here's what happened to the ticket. The service desk logged "cost report wrong" and passed it to the reporting team.
**Ada:** The reporting team checked the report, found nothing wrong with it, and sent it back.
**Ada:** The desk asked the user again and passed it to the application team, who found nothing wrong with the screens.
**Ada:** Someone raised a vendor ticket.
**Ada:** And on day nine, an integration specialist finally looked at the finance interface. The answer had been sitting on one screen all along. We'll get to which one.
**Ada:** Industry benchmarks from MetricNet put rough prices on each stop, and the costs add up: an escalated ticket pays for every level it touched. About twenty-two dollars a ticket at the service desk, sixty-nine at desktop or level two, a hundred and four at level three, two hundred and twenty for field support, and about six hundred when a vendor handles it.
**Ada:** These are general IT figures, not prices for your service. But the ratio is the point. Six handlings cost about eight hundred and eighty-five dollars. The right route, desk to specialist, costs about a hundred and twenty-five. Seven times less, and more than a week sooner.
**Challenger:** So the answer is to send everything straight to level three?
**Ada:** No. The answer is to send it to the right level the first time, with enough evidence that nobody has to ask again.
**Ada:** And notice that nobody was lazy. Each team checked its own part properly and found it fine. The fault lived between the teams, in the interface, and nobody owned the space in between. Fixing that starts at level one.


## Part 2  (354 words, about 2.4 min)

### 2. Level one: the first ten minutes
**Ada:** Everything that happens later depends on what level one captures in the first ten minutes.
**Ada:** "Cost report is wrong" is a description. "September's maintenance costs in finance are eighteen per cent below the platform's, nothing has posted since the nineteenth, and the board pack is due on Friday" is an impact statement.
**Ada:** Three questions get you there every time. Who is affected? What can't they do?
**Ada:** And by when does it matter?
**Ada:** Then the evidence, collected once: record numbers, the exact error copied as text, the time, the site, the user's role, and what changed recently.
**Ada:** At the airport, that last question was the one that mattered. Finance had closed some cost centres in mid-September.
**Ada:** And one routing rule beats all the others.
**Ada:** If the wrong data arrived through an interface or a load, it goes to the integration specialist, not to whoever owns the screen.
**Ada:** It helps to classify every ticket by type as well as priority: a question, an incident, a data problem or a change request. Each type has its own route, and a data problem is never fixed by hand at the desk.
**Ada:** When level one routes a ticket, it hands over a case file, not a phone number. One ticket reference for the life of the issue. A five-line summary at every handover: symptom, impact, evidence, what's been tried, and what's being asked. And an owner the user can always see. Handovers are the weakest point in most support models, and those habits fix most of it.
**Ada:** The best service desks also solve more themselves. MetricNet tracks tickets resolved higher up that level one could have solved. The average is about eighteen per cent; the best quarter keep it near ten.
**Ada:** The fix is a knowledge base written by the people who solve the problems.
**Ada:** Simple rule: if the same question reaches level three twice, the knowledge base has a gap.
**Challenger:** Isn't that a lot to ask of a service desk on a busy Monday?
**Ada:** It's about eight extra minutes a ticket. Set that against nine days of bounce, and they're the cheapest eight minutes in the whole service.


## Part 3  (238 words, about 1.6 min)

### 3. Level two: reproduce, then change
**Ada:** Level two is where people who know how the application behaves take over.
**Ada:** In Maximo, that's workflow, escalations, security groups, cron tasks and preventive maintenance generation. In MRI Evolution, it's helpdesk and task flows, contracts and sites, schedules and service levels.
**Ada:** The first habit is to reproduce before you change anything.
**Ada:** A change made in production to see if it helps is how one ticket becomes three. And if you can't reproduce it in test, that's evidence too: it points to production-only data, to timing, or to one user's settings.
**Ada:** Which only works if test looks like production. A test system four months old can't reproduce this month's fault, so agree a refresh cycle and keep to it.
**Ada:** Then fix through supported functions first. The screens and configuration tools respect business rules and leave an audit trail.
**Ada:** A direct database update is the exception, and it belongs to level three, under control.
**Ada:** The last habit is knowing when to stop. Agree the triggers in advance. If the data came from a load or an interface, if nobody knows how many records are affected, if the fix needs a script, or if it touches money or compliance, it goes up.
**Challenger:** Doesn't escalating fast just mean level two gives up too early?
**Ada:** Holding a ticket too long at level two is one of the most expensive habits in support. At the airport, two of the nine days were exactly that.


## Part 4  (411 words, about 2.7 min)

### 4. Level three: the cause, not the symptom
**Ada:** Level three finds root causes, and they cluster in three places: integration, the database, and reporting.
**Ada:** Back at the airport. Cost postings flowed to finance through a sequential queue. One posting was rejected, because its cost centre had been closed. On a sequential queue, everything behind a failed message waits. It had waited eleven days before anyone noticed, and nine more days while the ticket bounced.
**Ada:** A continuous queue does the opposite: processing carries on, and errors pile up side by side, just as quietly. Either way, somebody has to read the error list every morning.
**Ada:** The error was there all along, in the message reprocessing screen. Nobody's morning check looked at it.
**Ada:** The tempting fix is to delete the stuck message and unblock the queue. That throws away a cost posting. The right fix corrected the one message, reprocessed it, and watched the backlog drain in order.
**Ada:** Then level three reconciled totals in both systems, and the gap closed to zero.
**Ada:** The database work follows the same path. Trace a bad record back to the process that created it, measure how far it spread, and only then write a controlled correction. In Maximo, electronic audit on the right objects makes that trace possible; Bruno Portaluri's blog has a clear walk-through.
**Ada:** And any correction to production data gets the same five controls, however urgent it feels. A written description of what's wrong, and who confirmed the right values. A tested, peer-reviewed script with a row-count check. Approval from the service owner. A backup of the affected rows. And a reconciliation afterwards that proves the fix did what it said, and nothing else.
**Ada:** And then reporting, where refreshed doesn't always mean right.
**Ada:** A wrong figure might be the query, a relationship, a lookup, or a refresh. Ask in order: did it refresh, is the row count plausible, and does a direct count from the source match? And know this: Microsoft Power BI switches a scheduled refresh off after four failures in a row, and emails the owner. If nobody reads that mailbox, the report quietly shows old data.
**Ada:** Level three always delivers two things: the fix, and a short root cause note with a recommendation. At the airport, the note said cost centres were being closed in finance with no check for open work.
**Ada:** The recommendation was a closure check, and the queue's error count on the daily health check. That note is what turns support from a cost into an improvement.


## Part 5  (386 words, about 2.6 min)

### 5. Priorities and the vendor line
**Ada:** Priorities should mean something, with examples everyone recognises. P1: production down, or no work reaching engineers. P2: a key deliverable failing on its due date. P3: limited impact, with a workaround. P4: cosmetic faults and questions.
**Ada:** A priority can change as the impact becomes clear, as long as the reason is written on the ticket.
**Ada:** And "urgent" from a user isn't a priority. It's a request to check the definitions.
**Ada:** Then the vendor line: what your vendor promises, and what it doesn't.
**Ada:** MRI's published service definition for Evolution lists response targets: a live call for critical cases, three hours for serious and six hours for normal. It says plainly that these are response times, not resolution goals. Your own priorities and promises have to allow for that.
**Ada:** Know the vendor's escalation route before you need it, too. MRI's runs from the helpdesk to a team leader, then a support director, then your account manager.
**Ada:** For Maximo seven point six point one, IBM's regular base support ended on the thirtieth of September twenty twenty-five. The one paid extension year ended in September twenty twenty-six. What remains is sustained support, from release seven point six point one point three, and it brings no new fixes. So more of level three lands on your own team.

### 6. Measuring support that works
**Ada:** Ticket counts alone say very little. Measure these four instead.
**Ada:** Repeat incidents on the same root cause. Tickets resolved at the first level able to resolve them. Escalations sent back for missing evidence. And root cause actions completed.
**Ada:** A falling number of repeat incidents is the clearest single sign that support is working.
**Ada:** One more benchmark. With a strict single point of contact, about twelve per cent of the tickets resolved higher up could have been solved at level one, against about twenty-five per cent without one. One front door roughly halves the waste.
**Ada:** Here's what that's worth. Say levels two and three resolve a thousand tickets a month, and eighteen per cent could have been solved at level one. That's a hundred and eighty tickets. At sixty-nine dollars of extra handling each, it's about twelve thousand four hundred dollars a month, before you count the waiting.
**Ada:** Shift-left is how you get that money back.
**Ada:** Every root cause note feeds a knowledge article, the desk gets the article, and the next ticket like it stops at level one.


## Part 6  (125 words, about 0.8 min)

### 7. Close
**Ada:** So, three habits. Capture impact and evidence in the first ten minutes. Reproduce before you change. Fix the cause, and write it down.
**Ada:** Do that, and the airport ticket costs a hundred and twenty-five dollars, not nine hundred.
**Ada:** One thing to try this week. Pull ten tickets that reached level three, and ask of each one: could level one have solved it, with the right article? That count is your starting point. The article has the triage checklist, the escalation triggers and the data-fix controls.
**Ada:** Next: how to design hypercare after a CAFM or EAM Go-Live, before you need it.
**Ada:** Thanks for watching. Ada and her voice are AI-generated, and every example is synthetic. SCAITECHS is independent and not affiliated with MRI Software or IBM.

