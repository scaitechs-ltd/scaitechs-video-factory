# Workflow Design in MRI Concept Estates: Quotes, Authorisations, Suppliers and the Clock

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

On a synthetic logistics park, reactive jobs waited an average of 3.1 days for authorisation and 1.4 days for the repair itself. The control meant to protect spend had become the slowest part of the service. Three changes cut authorisation requests by three quarters and the wait to just over half a day.

This guide is about the **control layer** of a facilities helpdesk in the MRI Concept product line (Concept Evolution, now MRI Evolution): quote and authorisation thresholds, permits, the defects that leak out of planned visits, supplier status rights, and how to measure all of it from the outside when the product's tables aren't public. Rules, escalations and notifications are covered in the companion guide on workflow automation in MRI Evolution.

SCAITECHS LTD is independent and not affiliated with MRI Software. Everything here comes from public material and general practice. Screens and options differ by release, so confirm every behaviour on yours.

---

## 1. Which "Concept" are you on?

Many teams still call their system "Concept". The product family came from FSI, a UK facilities software company. **MRI Software announced its acquisition of FSI on 16 August 2021**, and on **15 June 2022** announced that Concept Evolution would be called **MRI Evolution**. "Concept" in daily speech usually means an older release of the same line, or the renamed product with an old habit.

Public material describes the capabilities: a helpdesk, business rules, a service level matrix with escalations, task authorisation, permits, portals and mobile apps, all configured without programming. There's a public user guide for many screens, but we found no published table structure. So:

- **Design** carries across releases. Build your thresholds, rights and pause rules as documented data.
- **Measurement** is done from the outside, with an extract you design and own (section 6).
- **Get your release notes.** Ask your account team which release you're on. Many workshop arguments end when someone shows what the screen actually offers.

---

## 2. Every authorisation is a cost

Authorisation adds waiting time to every job it touches, and it uses the attention of the people you most need elsewhere. An approver who clicks 200 times a week stops reading what they approve. Keep authorisation for **spend, safety and compliance**, and use a verification sample for the rest.

### A threshold ladder by risk (synthetic office portfolio)

| Job value (GBP) | Control | Approver | Deputy |
|---|---|---|---|
| Below 1,500 | No authorisation. Monthly 1-in-10 verification sample | Contract manager reviews the sample | Assistant contract manager |
| 1,500 to 7,500 | Quote required, authorised before work | Site manager | Assistant site manager |
| Above 7,500 | Quote plus second authorisation | Site manager, then regional manager | Operations director |
| Any value, safety or statutory category | Permit or compliance check (section 4) | Safety lead or authorised person | Named deputy |

Hold the thresholds in **one table** with an owner, so a limit change is a data change. Check deputies twice a year, in late summer and before Christmas, when authorisations quietly stop because the deputy is away too.

### Typical first draft (avoid)

- A separate workflow per site.
- Authorisation on every job above 500.
- Eight emails per job.
- The helpdesk phoning suppliers to update statuses for them.

### Does waiting for authorisation pause the clock?

That's a contract question, not a configuration question. Some contracts pause the response clock while a client authorises a quote, and nowhere else. Agree the pause reasons, and how each one is evidenced, **before the first monthly report**. Then configure exactly that. A more generous pause looks good until the first audit.

---

## 3. Worked example: the logistics park (synthetic)

**Situation.** Every reactive job above 250 went to the park manager. That's about 1,200 jobs a year, mostly dock doors, lighting and small plumbing, and the park manager was rarely on site.

**Evidence.** The time-in-status query (section 6) produced this:

| Stage | Average days |
|---|---|
| Logged to assigned | 0.3 |
| Awaiting authorisation | **3.1** |
| Assigned to on site | 0.8 |
| Repair | 1.4 |

**Three changes.**

1. Threshold raised from 250 to 1,000.
2. The warehouse supervisor, who knows whether a dock door matters today, became the first approver. The park manager approves only above the second threshold.
3. One in ten lower-value jobs goes into a monthly verification sample, with an owner and a findings log.

**Result after three months.** Requests fell from about 1,200 to about 300 a year, a drop of 75%. That's from about 23 a week to about 6, and every one now gets read. The average authorisation wait fell from 3.1 to 0.6 days. In the first month, the sample found two jobs priced above the agreed rates. Both suppliers were told, and the third month's sample found none.

**The trap.** A sample that nobody reviews is just a weaker control. Log the owner, the date, what was found and the action taken.

### Quote against invoice: the second number

A threshold governs the price you authorise, not the price you pay. Close the gap with one more control:

1. Record the **authorised quote value** on the job at the moment of authorisation, in a field that can't be edited afterwards.
2. At completion, compare it with the **invoiced value**.
3. Set a **tolerance**, for example 10% or £200, whichever is lower. Above it, the variation needs its own authorisation, by the same rung of the ladder that would have authorised the new total, before the invoice is paid.
4. Report the variance by supplier every quarter.

In the synthetic logistics park, the first quarterly check found 8% of authorised jobs invoiced more than 10% above their quote, almost all from two suppliers. Both were asked to re-quote when scope changed on site, rather than absorbing it into the invoice. The following quarter the figure was under 2%.

| Measure | Why it matters |
|---|---|
| Jobs invoiced above quote plus tolerance, by supplier | Shows where scope creep is priced in after the event |
| Average variance on authorised jobs | Shows whether quotes are realistic |
| Variations authorised after the invoice arrived | Should be zero: the control came too late |

---

## 4. Permits and the defects that leak

### Permit as a gate

For high-risk categories, such as hot works, confined spaces, work at height and electrical isolation, a job shouldn't move to *in progress* without a valid permit reference.

- If your release can enforce it, make the permit a precondition of the status change.
- If it can't, make the permit field mandatory for those categories and run a **daily exception report** of jobs in progress with no permit reference.
- Keep the category list short and owned by the safety lead, so the gate protects dangerous work and doesn't slow down every light bulb.

### The leak from planned maintenance

An engineer on a planned visit finds a worn belt and writes "replace soon" in the notes. A note never gets a priority or a service level. Rules:

| Situation | Rule |
|---|---|
| A check fails | It raises a linked reactive job with a priority and a clock |
| A visit is missed | Its own status and reason. Never a quiet close |
| A statutory certificate is produced | Attached to both the task and the asset |
| A plant room is locked | Recorded as *no access*, never as *complete* |

A complete task that never happened is the worst record you can have.

---

## 5. Suppliers on the clock

Most response-time disputes come down to one unanswered question: **who may set which status?**

| Status step | Supplier | Helpdesk |
|---|---|---|
| Accept | ✔ | |
| Attend (on site) | ✔ | |
| Complete | ✔ | |
| Pause the clock (agreed reasons only) | | ✔ |
| Cancel | | ✔ |

Agree this in writing at supplier onboarding. When suppliers accept, attend and complete on the portal or the mobile app, the clock is stamped by the person on site, not by a helpdesk agent who heard about it later. If two parties can set the same step, the record shows whichever update arrived last, and a dispute about a missed target becomes a dispute about whose click counts.

**Suppliers who won't use the portal.** Report their response times separately. In a synthetic example, the one supplier still updating by phone had the lowest attendance figure (61% against 86 to 89% for portal users), and its acceptance time wasn't recorded at all. Six weeks on the portal showed whether the problem was slow engineers or slow phone calls.

**Monthly supplier scorecard:** accepted within target, attended within target, completed at first visit, and the share of updates made on the portal.

---

## 6. Measure it from the outside

When the schema isn't public, design your own extract and keep it stable. Take it from the reports or exports your release provides, and load it into any database you have.

| Extract table | Grain | Minimum columns |
|---|---|---|
| `job_extract` | One row per job | job_ref, site, priority, category, supplier, logged_at, completed_at, quote_amount (authorised quote), invoice_amount |
| `job_status_history` | One row per status change | job_ref, status, changed_at, changed_by_role |
| `authorisation_extract` | One row per authorisation request | job_ref, approver_role, threshold_level, requested_at, decided_at, decision, hours_to_decision |

### Time in each status

```sql
-- SQL SERVER
SELECT status, SUM(hours_in_status) AS total_hours, COUNT(*) AS episodes
FROM (
  SELECT job_ref, status, changed_at,
         DATEDIFF(minute, changed_at,
           LEAD(changed_at) OVER (PARTITION BY job_ref ORDER BY changed_at)) / 60.0
           AS hours_in_status
  FROM job_status_history
) s
WHERE hours_in_status IS NOT NULL
GROUP BY status
ORDER BY total_hours DESC;
```

| Database | Hours between `changed_at` and the next change `n` |
|---|---|
| SQL SERVER | `DATEDIFF(minute, changed_at, n) / 60.0` |
| ORACLE | `(CAST(n AS DATE) - CAST(changed_at AS DATE)) * 24` |
| DB2 | `(DAYS(n) - DAYS(changed_at)) * 24 + (MIDNIGHT_SECONDS(n) - MIDNIGHT_SECONDS(changed_at)) / 3600.0` |

In ORACLE and DB2, compute `LEAD(...)` in an inner query first, then apply the expression.

Jobs still in a status are excluded, because they have no next change yet. Report their age separately, or the wait looks shorter than it is.

### Approval delay by role

```sql
SELECT approver_role, threshold_level,
       AVG(hours_to_decision) AS avg_hours,
       SUM(CASE WHEN decided_at IS NULL THEN 1 ELSE 0 END) AS still_open
FROM authorisation_extract
GROUP BY approver_role, threshold_level
ORDER BY avg_hours DESC;
```

A role with a long average **and** a long open list usually needs a lower first threshold or a deputy.

### Reading the patterns

| Pattern | Usual cause |
|---|---|
| Long time in *assigned* | Suppliers aren't accepting, or their acceptance isn't recorded |
| Long time *awaiting authorisation* | Threshold too low, or the wrong approver |
| Breaches clustered on Mondays | Working calendar or bank holiday set-up, not engineers |
| Many *on hold* periods with no reason | Pause reasons not enforced (section 2) |

### Treat configuration like code

- Log every change: request, reason, approver, date.
- Test every change with the same small set of synthetic jobs (a low-value job, a job on each threshold, a permit category, a supplier no-show).
- The workflow module can export to XML, so keep the before and after exports as evidence.
- The public G-Cloud listing answers No to "API sandbox or test environment". Ask the vendor whether a non-production tenant is available, and plan interface testing there.

---

## 7. Carrying it into MRI Evolution

Most of the design travels as data:

1. The **threshold table**, with owners and deputies.
2. The **status rights matrix** agreed with each supplier.
3. The **pause reasons** and their evidence.
4. The **extract design**, so the time-in-status history continues across the move.

What shouldn't travel are the habits. A rule that only existed because of an old limitation (for example, a manual status update because an old portal couldn't do it) should end with the move. Start from the tables, rebuild only what still earns its place, and run the same synthetic test jobs on both systems before you switch.

---

## Checklist

- [ ] Release identified, release notes in hand.
- [ ] Authorisation only for spend, safety and compliance. A verification sample with an owner for the rest.
- [ ] Thresholds in one table, with deputies checked twice a year.
- [ ] Clock pause reasons agreed in the contract and evidenced.
- [ ] Permits as gates for high-risk categories, or a daily exception report.
- [ ] Failed checks raise linked jobs. Missed and no-access visits recorded as such.
- [ ] Supplier status rights agreed in writing. One owner per status step.
- [ ] Monthly supplier scorecard, with portal and phone updates reported separately.
- [ ] A three-table extract with time-in-status and approval-delay queries run monthly.
- [ ] Configuration changes logged, tested with fixed synthetic jobs and exported before and after.

---

## Questions we hear

**"Our client insists on authorising everything above 250. Can we refuse?"** You can't refuse, but you can show the cost. Run the time-in-status query for one quarter and present two numbers side by side: days waiting for authorisation and days of repair. Then propose a trial of a higher threshold with a verification sample, for three months, with the sample findings reported monthly. Most clients agree to a trial that comes with evidence.

**"Who should own the verification sample?"** Someone with commercial authority who isn't the approver for those jobs, usually the contract manager or a commercial lead. The sample checks price against agreed rates, scope against the request, and whether the job was needed at all.

**"Our permits are on paper. Can the system still gate them?"** Yes. The gate needs a reference, not a scan. Record the paper permit's number in the job before it moves to in progress, and spot-check a few references each week against the permit book.

**"Suppliers say the portal is slower than a phone call."** Usually it is, for the first two weeks. Agree a short trial with a named contact at the supplier, make sure their engineers have working logins on day one, and show them the scorecard. Once suppliers see that portal updates protect them in disputes, most stop resisting.

## A first 30 days on an existing estate

| Week | Action | Output |
|---|---|---|
| 1 | Design the three-table extract and load one quarter of history | Time-in-status and approval-delay results |
| 2 | Review results with the contract manager. Draft the threshold table and status rights | Draft tables with owners |
| 3 | Agree pause reasons with the client. Set up the permit exception report | Signed pause list, daily report |
| 4 | Start the verification sample. Publish the first supplier scorecard | Sample log, scorecard |

---

## Copy-ready kit

**Download idea: "Control layer workbook".** Four tabs that travel to any release:

1. **Threshold ladder:** band from | band to | control | approver role | deputy role | sample rate | owner | last reviewed.
2. **Status rights matrix:** status | who may set it (helpdesk, supplier, engineer, client) | evidence required | pauses the clock (yes or no) | contract clause.
3. **Pause reasons:** reason | pauses response, fix or both | evidence | who approves.
4. **Quote against invoice:** job | authorised quote | invoice | variance % | within tolerance (10% or £200, whichever is lower) | variation authorised by.

**Variance check (any database, on your own extract):**

```sql
-- jobs invoiced above tolerance: 10% or £200, whichever is lower
SELECT supplier,
       COUNT(*) AS jobs,
       SUM(CASE WHEN invoice_amount - quote_amount >
                     CASE WHEN quote_amount * 0.10 < 200
                          THEN quote_amount * 0.10 ELSE 200 END
                THEN 1 ELSE 0 END) AS over_tolerance
FROM job_extract
WHERE invoice_amount IS NOT NULL
  AND quote_amount IS NOT NULL
GROUP BY supplier
ORDER BY over_tolerance DESC;
```

Every job counted in `over_tolerance` needs its variation authorised before the invoice is paid.

**Read next:** *Workflow Automation in MRI Evolution: Rules, Escalations and Notifications That People Still Read*

---

## Diagrams for the illustrator

1. **Hero: two clocks.** An "awaiting authorisation" stopwatch overtakes a "repair" stopwatch over a loading bay silhouette.
2. **Status-history ribbon.** One job's life as a horizontal ribbon coloured by status, with the authorisation stretch in amber and hours labelled.
3. **Threshold ladder.** Three rungs (sample, site manager, regional manager), each with a deputy chip.
4. **Permit gate.** Status chips with a gate between *assigned* and *in progress* that opens only when a permit chip snaps in.
5. **Status rights matrix.** Supplier against helpdesk, ticks building row by row.
6. **Four things that travel.** Blocks lift out of an old system outline into a new one.

---

## Sources (public pages, checked 22 December 2026)

- MRI Software: MRI Software acquires FSI, a cloud-based facilities management solution (16 August 2021). https://www.mrisoftware.com/uk/?p=39788
- MRI Software: FSI becomes MRI Software (15 June 2022). https://www.mrisoftware.com/uk/?p=55307
- UK Digital Marketplace, G-Cloud listing: MRI Evolution (workflow without programming, XML export, no API sandbox). https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/718272186792788

---

*General information only. All examples, figures and names are synthetic. SCAITECHS LTD is not affiliated with MRI Software. Check behaviour and options on your own release with your vendor, and test before changing a live system. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.*
