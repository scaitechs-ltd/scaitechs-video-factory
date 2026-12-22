# The Week After the MRI Evolution v7 Upgrade

Spoken script. Presenter: Ada (AI-generated presenter). Challenger lines are read by a second voice, placeholder name "Challenger" (voices not chosen). Words are word for word the narration in scenecues.md; spoken forms (Sky Tecks, CAF-M, D B two) are as the voice should read them. Timings at 150 words a minute.


## Part 1 (630 words, about 4:12, starts 0:00)


### Cold open

**ADA:** Monday, five past eight. Forty calls in the helpdesk queue, and the operator can't find the call screen.

**ADA:** Upstairs, the new dashboard says ninety-six per cent compliance. The grid says eighty-nine.

**ADA:** I'm Ada, an AI-generated presenter.

**ADA:** That Monday is avoidable. Upgrades rarely fail on the weekend. They fail in the fortnight after, one small surprise at a time.


### The route

**ADA:** Here's the route. What MRI Software has actually announced for version seven. The inventory that shrinks your test pack. The journeys worth testing. Counting before and after. The one definition that ends the dashboard argument. And the first fortnight, which is where upgrades are really won.


### What version seven brings

**ADA:** MRI Software's own announcement, published at the end of March twenty twenty-six, groups the release around a connected ecosystem. Evolution sits in the middle. Around it: Energy Management, Footfall Analytics, an IoT Hub for connected sensors, and Agora Insights dashboards.

**ADA:** And the newcomer everybody will ask about: Agora Assistant, which MRI describes as a helpdesk-style assistant that answers questions, helps with data insights and automates everyday tasks.

**ADA:** For most users, though, the biggest change is simpler. Your menus moved.

**ADA:** The interface is modernised, with simplified branding and a new navigation menu. There are self-paced onboarding tutorials, and in-app notices about releases and what's new videos.

**ADA:** Three modules are named as expanded: Reach Dashboard, Time Sheets and Customer Satisfaction.

**ADA:** Each of those touches people outside the CAF-M team. Reach Dashboard is what your clients see. Time Sheets touch payroll. Customer Satisfaction scores end up in contract reviews. So each needs a business owner before it's switched on, not after.

**ADA:** Here's where the new notices can bite you. If screens can change between releases, training material made in March can be out of date by go-live. Take screenshots from the release you'll actually run, in the week you train.

**ADA:** Notice what the announcement doesn't cover: hosting, mobile apps, upgrade steps or licensing. And the energy, footfall and sensor integrations come as starter packs through your account manager, so budget them as projects, not switches. If a date depends on a detail you can't find in your own release notes, ask MRI in writing.


### The inventory that shrinks your test pack

**ADA:** Forgotten configuration causes most of the surprises.

**ADA:** So list it before you test. Reports and their schedules. Saved filters and grid layouts. Notifications and emails. Workflows and escalations. Integrations and scheduled imports. Security and contract segregation. Mobile set-up. And the portal. Give each one an owner and a status: keep, retire, rebuild, or test only.

**ADA:** Two lines on that list matter more than they look.

**ADA:** Contract segregation decides who sees which work, so it gets its own test. And lock and status settings protect your compliance evidence: if a locked schedule becomes editable after the upgrade, nobody will notice until an auditor does.

**ADA:** Here's the reveal. In one synthetic estate, a hundred and forty-eight reports were in use, on paper. Sixty-one hadn't been opened in a year. Retiring them cut the report test pack by forty-one per cent before a single test ran.

**ADA:** How do you find the sixty-one? MRI lists S S R S as its reporting engine. If your reports run on SQL Server Reporting Services, its execution log records every run. But by default it keeps only sixty days, so check how far back yours goes, and extend it early, before you call any report unused. On a hosted service you may not have that access, so ask MRI for a usage extract instead of guessing.

**CHALLENGER:** Isn't the upgrade MRI's job, not ours?

**ADA:** MRI upgrades the software. But the configuration, the reports and the people using them are yours, whoever runs the upgrade. Begin with everything that leaves the building: reports, exports, emails and interfaces. That's what clients and finance see break first.

**ADA:** And if any report still relies on an older report writer or a hand-built extract, find it now, not on the first month-end.


## Part 2 (758 words, about 5:03, starts 4:12)


### Journeys, not screens

**ADA:** A screen test proves that pages open. A journey test proves that work moves from one person to the next.

**ADA:** Seven of them cover most of an F M operation. A reactive call, logged, dispatched, finished on a phone and closed. A planned maintenance cycle, from dormant to issued. The statutory compliance view. A portal request. An integration round trip. An engineer swapping a failed asset on site. And a permissions check, where a user on one contract must see only that contract's data.

**ADA:** Here's one, written so anyone can run it. At twenty to eight in the evening, log a priority two call against a test location. Check the targets it picks up. Send it to a phone, attend, record a temperature, finish with a photo, then close it. The expected result is the same service level outcome as today, on the same calendar.

**ADA:** In one synthetic first cycle, that journey failed at the targets step. The out-of-hours calendar had been rebuilt without the bank holidays, so a call on a holiday got a weekday target. Nobody would have seen it on a screen test. Calendars went onto the inventory, and every later cycle used a holiday date on purpose.

**ADA:** Use a clearly named test site with a Z Z prefix, so test records never mix with real ones.

**ADA:** The permissions journey deserves extra care, because a failure there is a data leak, not an inconvenience. Log in as a user on contract A and as a user on contract B, and check that each sees only their own work.

**ADA:** Include the login itself.

**ADA:** If your organisation moves to MRI's Agora Gateway single sign-on page at the same time, test it with a real user from each role, including someone who only logs in once a month. And check the mobile side: confirm with MRI which version of the MRI Evo GO app your release supports, and test it on the devices your engineers really carry.

**ADA:** That means the oldest handset still in the van, not the new one in the project office. Sign in, download a day's work, go offline in a plant room, complete a job, and watch it sync when the signal comes back.

**ADA:** And run three cycles. The first finds the problems. The second proves the fixes. The third proves the timing.

**ADA:** While the tests run, train the heaviest users first. Managers pick up a dashboard in a half-hour briefing. Operators need hands-on time: ten real call types, logged on the new navigation, before Monday.


### Count before, count after

**ADA:** Now the cheapest insurance in any upgrade. Just before the upgrade, take five counts. Open reactive tasks by status. Dormant planned tasks for the next ninety days. Active assets by site. Active locations. And live users by role.

**ADA:** Add one count per integration as well: messages sent and received in the last full day, so a silent interface shows up as a zero instead of a complaint on Wednesday. Repeat them all straight after. In this synthetic example, with one integration, that's six counts: four matched and two didn't. Twenty-five dormant planned tasks were rebuilt when a contract setting was re-saved during testing. And an account review that same day had switched off three leavers.

**CHALLENGER:** So every count has to match exactly?

**ADA:** No. What matters is that every difference has a reason.

**ADA:** A difference with a written reason and a named owner is fine. An unexplained one is treated as a defect until proved innocent. Write that rule into the go-live checklist, and give the counts to the person who signs it.

**ADA:** Put the counts on the weekend plan. Freeze and count on Friday evening. Upgrade on Saturday. Recount on Sunday afternoon, explain the differences by four, and make the go or no-go call at six, with the counts on the table.

**ADA:** That way the decision rests on numbers, not on how tired everyone is.

**ADA:** Write the no-go triggers down on Friday, before anyone is tired or invested. Any of the seven journeys failing with no workaround. A count difference nobody can explain by four o'clock. The login failing for any role. Or an integration count of zero. Hit one, and you roll back, with no debate.

**ADA:** And a rollback is only a plan if it's been timed. Agree with MRI, or whoever hosts you, how a rollback works, how long a restore takes, and who decides. If a restore takes five hours, the six o'clock call has to allow for it. And freeze configuration changes for the fortnight before, so what you tested is what you upgrade.


## Part 3 (602 words, about 4:00, starts 9:15)


### One definition ends the argument

**ADA:** Back to Monday, and the two compliance numbers. Ask the same question three ways: the grid with filters, the new dashboard, and the assistant if you're licensed for it.

**ADA:** In this synthetic month, six hundred and forty statutory tasks were due, forty-seven were suspended, and five hundred and seventy were done on time. The grid divides by all six hundred and forty: eighty-nine per cent. The dashboard leaves out the suspended ones: ninety-six. Both are right. They answer different questions.

**ADA:** So write a measure dictionary before anyone presents a dashboard.

**ADA:** On time to attend and on time to finish are different numbers. Suspended tasks are in or out, decided once, in writing. The same goes for the expanded Customer Satisfaction module: decide whether a survey nobody answered counts as neutral or doesn't count at all, before the first score reaches a client.

**CHALLENGER:** Can't the new AI assistant just give us the right number?

**ADA:** An assistant can only be as consistent as the definitions and records behind it. That's our inference, not a statement from MRI. So run a twenty questions test: write down what managers really ask, answer each one three ways, and chase every disagreement to a filter or a definition, before a director finds it. In our synthetic set, fourteen questions agreed all three ways. Four differed because of a filter, and two because of a definition. Six fixes, made in a week, before anyone senior asked.

**ADA:** And decide who checks the assistant. Name an owner for its answers, keep a log of the questions people ask, and review a sample every week for the first month. If it automates tasks, start with tasks you can undo.


### The first fortnight

**ADA:** The upgrade isn't finished on Monday morning. Plan the first fortnight as well. Put floor walkers next to the helpdesk for the first three days, because operators won't log a ticket about a menu; they'll just slow down.

**ADA:** Keep a daily surprise log: every small oddity, who found it, who owns it. In one synthetic upgrade, twenty-three surprises were logged in ten days, most of them in the first three. All twenty-three were closed or accepted at the day ten review. That review is your real finish line.

**ADA:** Only then switch on the connected modules, one at a time, and answer five questions first. Where does the data attach in your hierarchy? Who owns the thresholds? How many tasks could it create in a bad hour? Who notices when a feed goes quiet? And, for service providers, does sensor-raised work count against the contract's response times?

**ADA:** The same discipline applies to the IoT Hub. In one synthetic pilot, temperature sensors went into twelve stores on default thresholds. Seven days later the helpdesk was drowning in alarms from chiller cabinets that warmed up for a few minutes while deliveries came in. A named threshold owner, a twenty-minute delay before a reading counts, and a weekly false-alarm review fixed it.

**ADA:** The point of a pilot is to tune the rules. Nobody doubted the sensors.


### Close

**ADA:** So, the week after version seven. Read the release notes for your exact edition, and budget the starter packs as projects. Inventory first, and retire what nobody opens. Test journeys, not screens. Count before and after, and explain every difference. And agree definitions before anyone shows a dashboard, or asks an assistant.

**ADA:** Next time: the location hierarchy, and the one design choice that breaks every report when a contract is re-tendered.

**ADA:** MRI Evolution is a product of MRI Software. Sky Tecks is independent and not affiliated with MRI Software. Examples are synthetic, and nothing here is professional advice.

**ADA:** Thanks for watching.


---
Total: 1990 words, about 13:16 at 150 wpm, plus about 0:10 of end-card music and holds (cap 15:00).
