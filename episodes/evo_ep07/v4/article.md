# Mobile Working With MRI Evo GO: The Field Basics

*By Flavio Negri, SCAITECHS LTD*

12:40. In a van, a morning's inspection photos are uploading over a weak mobile signal: 84 pictures at about 3 MB each, 252 MB in all. At 2 Mbit/s that takes about seventeen minutes. Queued behind the upload is an emergency job that cannot reach the engineer's phone until it finishes.

Response times, fix times and compliance percentages all come down to moments when somebody pressed a button on a phone in a plant room or a car park. That makes the mobile set-up a data-quality question before it is a technology question. This guide covers the field basics for MRI Evolution's mobile app, MRI Evo GO: what the app is today, offline working and the two clocks, photos and bandwidth, measuring sync, the field budget, a test for real-time status, and readings and evidence that stand up to an audit. All examples are synthetic.

## 1. What the app is

**The name.** In the app stores the app is called **MRI Evo GO**; the Apple listing still names the original developer, FSI (FM Solutions) Ltd. Use exactly that name in documents and training material; users search the store for what they are told.

**Recent releases (Apple App Store listing):**

| Version | Date | What changed |
|---|---|---|
| 6.1.2 | August 2025 | Background sync improved; logouts after inactivity fixed |
| 6.2.0 | 10 February 2026 | Face ID / Touch ID login; attachments in SurveyJS surveys; server list sorted by distance at set-up |
| 6.2.1 | 24 February 2026 | Minor interface improvements |
| 6.3.0 | 28 April 2026 | Login improved; annotated photo quality improved |

The listing requires iOS/iPadOS 13 or later. MRI's G-Cloud 15 service definition describes native app delivery for Apple and Android.

**A family of apps.** MRI's digital workforce page describes a configurable hub with several mobile apps: task management, audits, asset management, cleaning, ad hoc tasks and a supervisor view, plus QR and barcode scanning and risk assessments. The supervisor view matters more than it sounds: if a supervisor can accept, reject or reassign work from the field, the helpdesk stops being the bottleneck for every change of plan.

**Design principle.** MRI's earlier public listing said plainly that the apps are not meant to replicate the desktop. Decide which tasks belong on a phone and design them for a phone, starting from what the engineer must record on site.

**Before roll-out:**

- Confirm with MRI which app version your Evolution release supports.
- Decide device management: company or personal phones, who installs updates, who can wipe a lost device, and which version everyone runs. Two engineers on different versions see different screens and report different bugs.

## 2. Offline working and the two clocks

MRI's material describes offline working, with the date and time stamped on the device and synchronised when the connection returns. Prove it where the work happens: basements, roofs, lift motor rooms and remote sites, not the project office.

### The offline test

1. Switch the phone to airplane mode in a plant room.
2. Tap **arrived** at 09:02; complete a planned task with six readings and two photos.
3. Walk to signal at 09:47; let it synchronise.
4. Check the job: does arrival show **09:02** (tap time) or **09:47** (sync time)?
5. Repeat with the phone restarted halfway and with battery saver on.
6. Check for duplicates: readings, photos and status changes must appear once.

**Synthetic example: the basement building.** A hospital saw one building's response performance fall from 96% to 71% in a month while the wards reported no change. That building's plant was all underground, with no coverage, and the configuration was recording the moment the phone reconnected rather than the moment the engineer tapped. One configuration check fixed it; the building returned to 95% the following month. Nothing about the engineers' work had changed, only which clock was written down.

### Shared devices

Test a shared night-shift tablet with two engineers signing in and out in turn, online and offline. No job or photo may land against the wrong name, and signing out must clear the previous user's cached photos and readings. Biometric login (from version 6.2.0) helps only if each person has their own sign-in.

## 3. Photos and bandwidth

| | Photos | Size each | Total | Upload at 2 Mbit/s |
|---|---|---|---|---|
| Full size | 84 | ~3 MB | 252 MB | 2,016 Mbit ÷ 2 = 1,008 s ≈ **16 min 48 s** |
| Compressed | 84 | ~400 KB | 33.6 MB | 268.8 Mbit ÷ 2 ≈ 134 s ≈ **2 min 14 s** |

Around 400 KB is usually still sharp enough to read a rating plate. Check whether compression happens on the phone or on the server: only on-device compression shortens the upload.

Then reduce the number of photos, not just their size. Ask for a photo only where it answers a question someone will ask: the defect, the label, the completed repair. Version 6.3.0 improved annotated photos, so one marked-up picture can replace three plain ones.

### Photos are personal data

Keep photos inside the job record, never in a personal camera roll. A synthetic halls-of-residence team found pictures of students' rooms being shared in a group chat. A photo of a defect in someone's bedroom is personal data and must be handled like it: captured in the app, retained per your policy, never forwarded.

| Photo rule | Why |
|---|---|
| Compressed on the device | Uploads that do not block urgent jobs |
| Taken inside the job | Evidence linked to the work, not to a phone |
| Only where it answers a question | Fewer uploads, faster closure |
| Annotated where it helps | One clear picture instead of three |
| No people, no personal items | Data protection |

## 4. Measure sync, not anecdotes

"Jobs arrive late" is an anecdote. Measure it: for twenty urgent jobs, record when the helpdesk assigned each one and when the phone received it.

| Statistic | Value (synthetic) |
|---|---|
| Median | 36.5 s |
| 90th percentile | 140 s |
| Slowest | 15 min |
| Mean | 105 s |

The median is healthy; eighteen of twenty jobs arrived within about two and a half minutes. The mean (105 s) matches no job anyone actually experienced, because one 15-minute outlier drags it up. **Report the median and the 90th percentile, and name every job in the tail.** In this sample both slow jobs went to engineers in the same basement. With a two-hour attend target, losing fifteen minutes before the engineer even knows is not trivial.

Repeat the measurement monthly and after every app or Evolution release (the store history shows sync behaviour does change between versions), with an identical method, so a change in the number means a change in the system.

### Release app updates in rings

If store updates install automatically, every phone can change overnight. On managed devices, hold updates back and release in rings: five engineers from the hardest sites run the new version for a week and repeat the offline test, the photo test and the twenty-job sync sample; if the numbers hold, the rest follow in two waves a few days apart. Keep a one-line log per release (version, date, ring, change in the numbers). Store-listed changes such as the background-sync fixes in version 6.1.2 are exactly what you measure rather than assume.

## 5. The field budget

Every field on a phone costs attention, so budget fields like money.

| Show (read-only) | Ask for (input) |
|---|---|
| Priority and deadline | 1. Arrived |
| Location, access and safety notes | 2. Asset confirmed by scan |
| The asset's last three jobs | 3. Cause |
| | 4. Completion code |
| | 5. Short note |
| | 6. Follow-on visit needed? |

**Test:** one hand, wearing gloves, under two minutes of screen time.

Ask for fifteen inputs and expect about nine to come back on their default value (synthetic observation). If the helpdesk already captured it or the system can derive it (contract, cost code, problem type), it does not belong on the engineer's screen.

Review the budget quarterly with two engineers and a supervisor: every new field must replace an old one or prove it is worth the seconds it adds to every job.

**Forms need owners too.** Version 6.2.0 added attachments to SurveyJS surveys, which makes it easy to publish a new audit form in an afternoon. Give forms an owner and a short review, or every supervisor will publish their own and none of the answers will line up.

## 6. Real time or fiction

Reports assume arrival and completion were tapped when they happened. You can test that assumption.

**Batches.** A cluster of three or more status changes by the same engineer within five minutes. A synthetic example at the end of a shift:

| Time | Event |
|---|---|
| 16:56 | Arrived, job A |
| 16:57 | Completed, job A |
| 16:57 | Arrived, job B |
| 16:58 | Completed, job B |
| 16:59 | Arrived, job C |
| 17:00 | Completed, job C |

Six events in four minutes: every response time on those jobs is now a guess.

**Real-time status rate** = status changes not in a batch ÷ all status changes. Synthetic team: 1,640 ÷ 2,000 = **82%**. It warns of falling reporting quality a month before the service level figures move. Publish it per team, never per person, with a floor (for example 80%) below which that team's SLA figures carry a warning.

An illustrative SQL SERVER query shape:

```sql
-- names vary by release
SELECT e.engineer_id, e.event_time, e.status,
       (SELECT COUNT(*)
        FROM   task_status_history x
        WHERE  x.engineer_id = e.engineer_id
          AND  x.event_time BETWEEN DATEADD(second, -150, e.event_time)
                                AND DATEADD(second,  150, e.event_time)) AS events_near  -- a five-minute window
FROM   task_status_history e;
-- flag events with events_near >= 3 as batched
```

**Ask why before you mandate.** A synthetic team at 54% was not careless. The login timed out between jobs and the buttons were too small to hit with gloves on. Fixing the friction took the team to 85% in two months.

## 7. Readings, evidence and verification

Capture readings as numbers, checked as they are typed against two limits:

| Reading | Valid range (catches typos) | Action threshold (raises a remedial) |
|---|---|---|
| Hot water outlet temperature | 20–90 °C | Below 50 °C within 1 minute |
| Cold water outlet temperature | 2–30 °C | Above 20 °C after 2 minutes |

The valid range stops a slipped decimal point (5.2 typed for 52). The action thresholds follow HSE guidance for hot and cold water systems (HSG274 Part 2), which looks for hot outlets reaching at least 50 °C within a minute and cold outlets falling below 20 °C within two minutes; your water safety scheme and competent person set the values you use. Crossing a threshold prompts a remedial job on the spot, linked to the reading that triggered it.

### Verification as a by-product

Scanning a label proves the engineer stood at the asset; a short check confirms it is still what the register says. In a synthetic quarter, engineers verified 1,350 assets during normal visits and 4.2% did not match: 1,350 × 0.042 = 56.7, so **57 records** were corrected with no survey team and no extra visits. Most were small (a wrong room after a move, a replaced unit carrying the old serial number, a missing label), and each would otherwise have become a wasted visit or a wrong report.

### What the app is not for

An app built for doing one job at a time is not always the best place for questions across many jobs ("what is overdue on my list?"). Evaluate Evolution's own dashboards and assistant first; where they do not fit, a read-only Power BI view can sit alongside the app. That is the subject of the next guide.

## A monthly mobile scorecard

One page, reviewed with team leaders on the first working day of the month. Every measure has a definition, an owner and a trend, and none of them names individuals.

| Measure | Definition | Synthetic value | Floor / target | Owner |
|---|---|---|---|---|
| Sync median | Assignment to device receipt, 20 urgent jobs | 36.5 s | ≤ 60 s | Mobile lead |
| Sync P90 | As above, 90th percentile | 140 s | ≤ 180 s | Mobile lead |
| Tail jobs | Jobs over 5 minutes, each with a named cause | 2 (same basement) | Every one explained | Mobile lead |
| Real-time status rate | Status changes not in a batch ÷ all | 82% | ≥ 80% | Team leaders |
| Offline arrivals with tap time | Offline arrivals whose stored time equals tap time | 100% | 100% | CAFM administrator |
| Inputs left on default | Default values on optional fields | 9 of 15 before budget; 1 of 6 after | Falling | Process owner |
| Readings outside valid range | Typos caught at entry | 0.6% | Falling | Supervisors |
| Remedials from thresholds | Remedials raised from readings, closed within 30 days | 92% | ≥ 90% | Compliance lead |
| Assets verified by scan | Assets scanned during normal visits, and mismatch rate | 1,350; 4.2% | Rolling cycle met | Asset data owner |
| App version spread | Devices not on the supported version | 3 | 0 | IT / device manager |

Two rules keep the scorecard honest. Change a definition only from the first day of a month, and keep the twenty-job sync sample method identical every time. When a measure moves, the first question is whether the method changed; the second is whether a release did.

## Mobile checklist

- [ ] App name and supported version confirmed with MRI; devices managed
- [ ] Offline test passed: tap time stored, no duplicates, restart and battery saver tested
- [ ] Shared-device sign-out clears cached data
- [ ] Photos compressed on the device; photo rules published; personal data handled
- [ ] Sync measured monthly (median, P90, named tail)
- [ ] Field budget: show four, ask six; reviewed quarterly
- [ ] Forms owned and reviewed
- [ ] Real-time status rate published per team with a floor
- [ ] Readings with valid ranges and action thresholds; remedials linked
- [ ] Asset verification by scan during normal visits

## Template you can build in ten minutes: the monthly mobile scorecard

| Tab | Columns |
|---|---|
| Sync sample | Job, priority, assigned at, received on phone at, gap seconds `=(D2-C2)*86400`, engineer, site |
| Summary | Median `=MEDIAN(Sync!E:E)`, 90th percentile `=PERCENTILE.INC(Sync!E:E,0.9)`, slowest three with reasons |
| Real-time rate | Team, status changes, changes in a cluster, rate `=1-C2/B2`, below floor (80%) flag |
| Field budget | Screen, field, shown or asked, owner, added on, replaces which field |
| Release log | App version, date, ring (5 phones / wave 1 / wave 2), sync median and P90 before and after, notes |

Keep the twenty-job method identical every month. A change in the number should mean a change in the system, never a change in how you measured it.

## Related guides in this series

- Before this: *Helpdesk, Reactive Jobs and SLAs in MRI Evolution: Define the Clock*
- Next: *A Power BI Technician Dashboard for MRI Evolution*
- See also: *An Asset Register You Can Prove*

## Diagrams for the illustrator

1. **The lunchtime queue.** A phone in a van with an upload bar at 14% and a red P1 card waiting behind it.
2. **Two clocks.** A phone timeline: tap "arrived" offline at 09:02, signal at 09:47, sync; two clock faces with an arrow showing which one must be stored.
3. **Upload bars.** 1,008 s versus 134 s for the same 84 photos.
4. **Sync histogram.** Twenty bars with median (36.5 s) and P90 (140 s) markers, an outlier at 15 minutes and a faint mean line at 105 s.
5. **Field budget phone.** Wireframe split into "show" (top) and "ask" (bottom, six inputs); labelled "Illustrative mock-up".
6. **Batch bracket.** Six status chips between 16:56 and 17:00 with a red bracket.

## Sources

- Apple App Store, "MRI Evo GO" (FSI (FM Solutions) Ltd), version history: https://apps.apple.com/gb/app/mri-evo-go/id619735661
- MRI Software, Evolution digital workforce: https://www.mrisoftware.com/products/evolution/digital-workforce/
- MRI Evolution G-Cloud 15 service definition (January 2026): https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf
- HSE, HSG274 Part 2: The control of legionella bacteria in hot and cold water systems: https://www.hse.gov.uk/pubns/books/hsg274.htm

## Disclaimer

This article is general information, not professional advice. All organisations and figures are synthetic except the cited public sources. App behaviour varies by version and configuration; validate with MRI Software's documentation, your water safety scheme and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. MRI Evolution and MRI Evo GO are products of MRI Software; SCAITECHS LTD is independent and not affiliated with MRI Software.
