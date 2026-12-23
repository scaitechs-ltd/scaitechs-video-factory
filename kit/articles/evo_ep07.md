---
title: Mobile Working With MRI Evo GO: The Field Basics
lead: Get jobs to engineers on time, and get honest times back. This article shows how to test offline work, shrink photos, measure the delay between helpdesk and phone, and ask engineers only for what matters.
theme: evolution
photo: plant
---
## Good Figures Start With One Button on a Phone

At 12:40, a van sits on a weak mobile signal. The phone is uploading 84 inspection photos, 252 MB in all. That takes about seventeen minutes. In this example, an emergency job waits behind the photos and reaches the engineer only when the upload ends. Test whether your app behaves like this, and always phone the engineer for an emergency.

Response times and compliance figures depend on the moment when somebody pressed a button in a plant room. So the mobile set-up decides the quality of your data. The examples in this article are synthetic.

## Know Which App You Are Rolling Out

In the app stores the app is called **MRI Evo GO**. The Apple listing still names the original developer, FSI (FM Solutions) Ltd. Use exactly this name in your training material, because people search the store for the name you give them.

| Version | Date | What changed (Apple App Store) |
|---|---|---|
| 6.1.2 | August 2025 | Better background sync; logouts after inactivity corrected |
| 6.2.0 | 10 February 2026 | Face ID and Touch ID login; attachments in SurveyJS surveys; servers sorted by distance at set-up |
| 6.2.1 | 24 February 2026 | Small interface improvements |
| 6.3.0 | 28 April 2026 | Better login; better quality of annotated photos |

The listing requires iOS or iPadOS 13 or later. MRI's G-Cloud 15 service definition describes native apps for Apple and Android.

MRI also describes a family of mobile apps: task management, audits, asset management, cleaning, ad hoc tasks and a supervisor view, with barcode scanning and risk assessments. The supervisor view is important. If supervisors can accept, reject or reassign work in the field, not every change of plan has to go through the helpdesk.

MRI has said publicly that the apps do not copy the desktop. Decide which tasks belong on a phone, and design them for a phone.

:::warn
**Before the roll-out, confirm with MRI which app version your release supports.** Decide too who owns the phones, who installs updates, who can wipe a lost device, and which version everyone uses. Two engineers on different versions see different screens and report different faults.
:::

## Store the Time of the Tap, Not of the Signal

MRI describes offline work like this: the device stamps the date and time, and synchronises when the connection returns. Prove it where the work happens: in basements, on roofs and in lift motor rooms.

:::fig change
{"title":"Two Clocks, and Only One Is Right","alt":"Comparison of two configurations when an engineer taps arrived at 09:02 without a signal and the phone reconnects at 09:47. Storing the sync time records an arrival at 09:47 and a late response. Storing the tap time records 09:02 and the true response.","left":"The sync time is stored","right":"The tap time is stored","rows":[["user","Tap “arrived” at 09:02","user","Tap “arrived” at 09:02"],["cloud","Signal returns at 09:47","cloud","Signal returns at 09:47"],["circle-x","Record shows 09:47","circle-check","Record shows 09:02"],["trending-down","45 minutes too late","shield-check","The true response time"]]}
:::

Use a test system or a test job, never a real statutory task:

1. Switch the phone to airplane mode in a plant room.
2. Tap **arrived** at 09:02. Complete a planned task with six readings and two photos.
3. Walk to a signal, switch airplane mode off at 09:47 and let the phone synchronise.
4. Open the job. Does arrival show 09:02 or 09:47?
5. Repeat the test with a restart halfway, and with battery saver on.
6. Look for duplicates. Each reading, photo and status change must appear once.

:::case
{"title":"The Basement Building","what":"In a hospital, the response performance of one building fell from 96% to 71% in a month. The wards had noticed no change.","why":"All its plant was underground, without coverage. The configuration stored the time when the phone reconnected.","fix":"One configuration check corrected it, and the next month showed 95%. The engineers had not changed anything."}
:::

**Test shared devices too.** Let two engineers sign in and out of a night-shift tablet, online and offline. No job or photo may appear under the wrong name. Signing out must clear the cached photos and readings, but only after they have synchronised. Test a sign-out without a signal: nothing may be lost. Biometric login helps only if each person has their own sign-in.

## Make Photos Smaller, Then Take Fewer

:::fig bars
{"title":"Same 84 Photos, Two Upload Times","alt":"Bar chart of the upload time for 84 photos at 2 megabits per second. At full size, about 3 megabytes each and 252 megabytes in total, it takes 16 minutes 48 seconds. Compressed to about 400 kilobytes each, 33.6 megabytes in total, it takes 2 minutes 14 seconds.","items":[["Full size, 3 MB each",1008,"17 min",true],["Compressed, 400 KB each",134,"2 min"]],"why":"Only compression on the phone shortens the upload. Compression on the server is too late.","note":"Exact: 1,008 s and 134 s. 252 MB and 33.6 MB at 2 Mbit/s. Illustrative figures."}
:::

About 400 KB is usually still sharp enough to read a rating plate. Check whether your set-up compresses on the phone or on the server.

Then ask for a photo only where it answers a question that someone will ask: the defect, the label, the finished repair. One picture with a mark on it can replace three plain ones.

:::warn
**Photos can be personal data.** A photo of a defect in someone's bedroom is one example. Take it inside the app, keep it as long as your policy says, and never forward it. Show no people and no personal items.
:::

In one invented example, a team in student halls found pictures of rooms in a group chat. Photos belong in the job record, never in a personal camera roll.

## Measure the Delay Between Helpdesk and Phone

"Jobs arrive late" is a story, not a measure. Take twenty urgent jobs. For each one, record when the helpdesk assigned it and when the phone received it.

| Statistic | Example |
|---|---|
| Median (the middle job) | 36.5 s |
| 90th percentile (nine of ten jobs are faster) | 140 s |
| Slowest | 15 min |
| Mean (the average) | 105 s |

The mean describes no real job here, because one delay of 15 minutes pulls it up. Report the median and the 90th percentile, and give a reason for every slow job. In this sample, both slow jobs went to engineers in the same basement. If the target is two hours, a loss of fifteen minutes matters.

Repeat the measurement every month and after each release, always in the same way.

### Release App Updates in Rings

If the store updates phones by itself, every phone can change overnight. On managed devices, hold the update and release it in groups. Shorten the wait for an urgent security fix.

:::fig chain
{"title":"Five Phones First, Then Everyone","alt":"A chain of four boxes. Hold the update on managed devices. Five engineers from the hardest sites use it for a week and repeat the offline, photo and sync tests. Then a first wave, and a few days later a second wave. If the numbers get worse, the rollout stops.","items":[["lock","Hold","no automatic update"],["users","Five phones","hardest sites, one week"],["rocket","First wave","part of the team"],["circle-check","Second wave","a few days later"]],"key":1,"good":"**Numbers hold.** Release the next wave.","bad":"**Numbers get worse.** Stop and report it."}
:::

Keep one line for each release: version, date, ring and the change in the numbers.

## Ask for Six Things and No More

Each field on a phone costs attention, so give fields a budget. The test: one hand, with gloves, in less than two minutes of screen time.

:::fig columns
{"title":"The Field Budget for One Job","alt":"Two columns for the screen of one job. Show, read only: priority and deadline; location, access and safety notes; the last three jobs on the asset. Ask, six inputs: arrived; asset confirmed by scan; cause; completion code; short note; follow-on visit needed.","cols":[{"title":"Show","icon":"eye","color":"blue","fit":"Read only","points":[["-","Priority and deadline"],["-","Location, access, safety notes"],["-","The asset's last three jobs"]]},{"title":"Ask","icon":"pencil","color":"yellow","fit":"Six inputs","points":[["-","Arrived"],["-","Asset confirmed by scan"],["-","Cause"],["-","Completion code"],["-","Short note"],["-","Follow-on visit needed?"]]}],"note":"Illustrative mock-up."}
:::

If you ask for fifteen inputs, about nine come back with their default value (a synthetic observation). Leave out what the helpdesk already knows or the system can work out, such as contract, cost code and problem type.

Review the budget every quarter with two engineers and a supervisor. A new field must replace an old one, or prove that it is worth the time.

Forms need an owner too. SurveyJS surveys make it easy to publish an audit form in an afternoon. Without a short review, every supervisor publishes their own, and the answers cannot be compared.

## Check Whether Times Are Real

Reports assume that people tap "arrived" and "completed" at the right moment. You can test this. A **batch** is three or more status changes by the same engineer within five minutes.

| Time | Event |
|---|---|
| 16:56 | Arrived, job A |
| 16:57 | Completed, job A |
| 16:57 | Arrived, job B |
| 16:58 | Completed, job B |
| 16:59 | Arrived, job C |
| 17:00 | Completed, job C |

Six events in four minutes: every response time on these jobs is now a guess.

The **real-time status rate** is the share of status changes that are not in a batch. For a synthetic team, 1,640 ÷ 2,000 = **82%**. The rate can warn you before the service level figures move. Publish it for each team, never for a person. Set a floor, for example 80%. Below it, the service level figures of that team carry a warning.

```sql
-- Illustrative names, SQL SERVER syntax; check your own schema
-- events_near counts the events in a five-minute window
SELECT e.engineer_id, e.event_time, e.status,
       (SELECT COUNT(*)
        FROM   task_status_history x
        WHERE  x.engineer_id = e.engineer_id
          AND  x.event_time BETWEEN DATEADD(second, -150, e.event_time)
                                AND DATEADD(second,  150, e.event_time)) AS events_near
FROM   task_status_history e;
-- flag events with events_near >= 3 as batched
```

The window is centred on each event, so the query can miss some events of a batch, or a whole batch. The true rate can be lower than the result. Use it as an estimate.

:::tip
**Ask why before you give orders.** One synthetic team had a rate of 54%. The login timed out between jobs, and the buttons were too small for gloves. After both problems were solved, the team reached 85% in two months.
:::

## Turn Readings Into Action

Record readings as numbers, and check them against two limits while the engineer types.

:::fig matrix
{"title":"Two Limits for Every Reading","alt":"Two water temperature readings with two limits each. Hot water outlet: valid range 20 to 90 degrees Celsius; action if it has not reached 50 degrees within one minute, or 55 degrees in healthcare. Cold water outlet: valid range 2 to 30 degrees; action if it is above 20 degrees after two minutes. The valid range catches typing errors; the action limit creates a repair job.","heads":["Valid range: catches typing errors","Action limit: creates a repair job"],"rows":[{"icon":"thermometer","label":"Hot outlet","color":"coral","cells":["20 to 90 °C","Not at 50 °C within 1 minute (healthcare: 55 °C)"]},{"icon":"droplets","label":"Cold outlet","color":"blue","cells":["2 to 30 °C","Above 20 °C after 2 minutes"]}]}
:::

The valid range catches a slipped decimal point, such as 5.2 typed for 52. It should ask the engineer to confirm, never block the entry: after a heater failure, 15 °C at a hot outlet is real and needs a repair job. When a reading crosses the action limit, the app should prompt for a repair job at once, linked to that reading.

:::warn
**The action limits follow HSE guidance HSG274 Part 2.** Outlets with a mixing valve need a different check. Your water safety scheme and your competent person set the values that you must use.
:::

### Check Assets During Normal Visits

A scan of the label is good evidence that the engineer stood at the asset. A short check confirms that the asset is still what the register says. In one synthetic quarter, engineers verified 1,350 assets during normal visits, and 4.2% did not match. The team corrected **57 records** without a survey and without extra visits.

Most errors were small: a wrong room, an old serial number, a missing label. Each could have caused a wasted visit. See [how to prove an asset register](/insights-mri-evolution-asset-register-you-can-prove).

## Use a Dashboard for Questions Across Jobs

The app is built for doing jobs in the field. It may not be the best place for a question such as "What is overdue on my list?" Look first at MRI Evolution's own dashboards and assistant. If they do not fit, add a read-only Power BI report beside the app.

- **Read-only:** all updates still happen in the app or on the desktop.
- **Personal:** engineers see their own work first, and supervisors see their team. Row-level security in Power BI filters the rows only for people with view access. Workspace Admins, Members and Contributors see every row, so give engineers the Viewer role or an app. Test every role before you publish.
- **Short:** today's work, statutory tasks, own performance and repeat failures are enough.
- **Honest:** use the same definitions as the client reports, and show the time of the last refresh.

Agree the data route with MRI and your IT team. [A scenario of a technician dashboard](/insights-scenario-technician-power-bi-dashboard) shows one design.

## Review One Page Every Month

Review the page with the team leaders on the first working day. Each measure has a definition and an owner, and none names a person.

| Measure | Example | Target | Owner |
|---|---|---|---|
| Sync delay, median of 20 urgent jobs | 36.5 s | 60 s or less | Mobile lead |
| Sync delay, 90th percentile | 140 s | 180 s or less | Mobile lead |
| Jobs over 5 minutes, each with a cause | 2, same basement | All explained | Mobile lead |
| Real-time status rate | 82% | 80% or more | Team leaders |
| Offline arrivals stored with the tap time | 100% | 100% | CAFM administrator |
| Inputs left on default | 9 of 15 before the budget, 1 of 6 after | Falling | Process owner |
| Readings outside the valid range | 0.6% | Falling | Supervisors |
| Repair jobs from readings, closed in 30 days | 92% | 90% or more | Compliance lead |
| Assets verified by scan; mismatch rate | 1,350; 4.2% | Cycle met | Asset data owner |
| Devices on an unsupported version | 3 | 0 | IT or device manager |

Two rules keep the page honest. Change a definition only on the first day of a month, and never change the method of the twenty-job sample. When a number moves, first ask whether the method changed, then whether a release did.

:::checklist
{"title":"Mobile checklist","items":[["smartphone","App name and supported version confirmed with MRI, devices managed"],["cloud","Offline test passed: tap time stored, no duplicates, restart and battery saver tested"],["lock","Signing out of a shared device clears its data, but only after it has synchronised"],["upload","Photos compressed on the phone, with photo and privacy rules published"],["timer","Sync measured monthly: median, 90th percentile, every slow job explained"],["pencil","Field budget kept, and forms owned and reviewed"],["activity","Real-time status rate published for each team, with a floor"],["thermometer","Readings have valid ranges and action limits, linked to repair jobs"],["map-pin","Assets verified by scan during normal visits"]]}
:::

### Build the Scorecard in Ten Minutes

| Tab | Columns and formulas |
|---|---|
| Sync | Job, priority, assigned at, received at, gap in seconds `=(D2-C2)*86400`, engineer, site |
| Summary | Median `=MEDIAN(Sync!E:E)`, 90th percentile `=PERCENTILE.INC(Sync!E:E,0.9)`, slowest three with reasons |
| Real-time rate | Team, status changes, changes in a batch, rate `=1-C2/B2`, flag below 80% |
| Field budget | Screen, field, shown or asked, owner, added on, replaces which field |
| Release log | App version, date, ring, median and 90th percentile before and after, notes |

For the clock behind the figures, read [helpdesk and service levels](/insights-mri-evolution-helpdesk-slas).

## Sources

- [Apple App Store, MRI Evo GO, version history](https://apps.apple.com/gb/app/mri-evo-go/id619735661)
- [MRI Software, Evolution digital workforce](https://www.mrisoftware.com/products/evolution/digital-workforce/)
- [MRI Evolution G-Cloud 15 service definition, January 2026](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
- [HSE, HSG274 Part 2: legionella control in hot and cold water systems](https://www.hse.gov.uk/pubns/books/hsg274.htm)
- [Microsoft Learn, row-level security with Power BI](https://learn.microsoft.com/fabric/security/service-admin-row-level-security)
- [Microsoft Learn, best practices for mobile-optimised reports](https://learn.microsoft.com/power-bi/create-reports/power-bi-create-mobile-optimized-report-best-practices)
