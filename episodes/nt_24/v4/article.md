# Contract Mobilisation and Data Gathering for CAFM and EAM: The First 90 Days

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

At midnight on the last day of the old contract, the outgoing provider's portal closes. Every certificate you haven't downloaded becomes a phone call, a favour or a gap. The asset register you inherit is probably not accurate either. In SFG20's *State of FM 2026* survey (nearly 200 respondents, reported in April 2026), only **15%** of facilities professionals said their asset register was fully accurate, and nearly one in ten had no register at all.

This guide is a 90-day plan for mobilising a maintenance and facilities contract, with data gathering at its centre. It covers four phases with four gates, the roles and data terms, a fourteen-area data request, profiling every file in staging, the minimum configuration for service start, the open-work handover, site verification, and a full synthetic mobilisation with its numbers. It's generic. No real contract, organisation or date is described, so adjust every number to your own contract.

---

## 1. Three patterns that hurt for years

Mobilisation runs from contract award to steady service, typically **30 days to 3 months**. Three patterns cause most of the long-term pain:

| Pattern | What happens | Years of consequence |
|---|---|---|
| Register loaded as received | Nobody checks it against the buildings | PPM visits removed assets and misses new ones |
| PPM switched on before the data is trusted | Hundreds of wrong tasks in week one | Engineers stop trusting the system |
| Statutory compliance assumed | Certificates in a box, an inbox, or a closed portal | Unknown exposure from day one |

None of these is a software problem. They come down to four questions: **who asks for which data, by when, how it's checked, and who signs it off.**

---

## 2. Four phases, four gates

Day 0 is contract award. Service starts on **Day 30** in this example. That's common but not universal.

| Phase | Days | Purpose | Gate | Gate passes when |
|---|---|---|---|---|
| 0 Set-up | 0–7 | Roles, data terms, requests | **A** | Data requests issued. Data terms signed |
| 1 Gather and baseline | 8–30 | Receive, profile, load the minimum | **B** | Service readiness (yes/no on evidence) |
| 2 Verify and correct | 31–60 | Site surveys, deltas, full PPM | **C** | Baseline register signed |
| 3 Stabilise and hand over | 61–90 | Targets met, handover | **D** | Mobilisation formally closed |

### The Day 30 minimum viable configuration

- Take calls against every building, with the right priorities and clocks.
- Raise reactive work.
- Track every statutory inspection due in the first 90 days, **with last-done evidence**.
- Record what engineers do.

You **don't** need the perfect hierarchy. Trying to load everything perfectly before service starts is the most common reason mobilisations slip. The start date rarely moves, because it's tied to the outgoing provider's exit, staff transfers and the client's plans. A smaller, trusted system on Day 30 beats a complete, untrusted one on Day 40.

---

## 3. Set-up: roles, data terms and access

**By Day 3, name in writing:**

| Role | Owns |
|---|---|
| Mobilisation lead | Plan, gates, risk log (risks, assumptions, issues, dependencies) |
| Client contract manager | Client decisions and sign-offs |
| Data lead | Requests, staging, profiling, gates |
| System lead | Configuration, loads, interfaces |
| Compliance lead | Statutory register and evidence |
| Operations lead | Engineers, suppliers, rotas |
| Outgoing provider contact | Extracts and the last-day handover |

Hold a **weekly mobilisation board** from week 1 to week 13 with a one-page status: gates, top risks, data received against requested, and decisions needed.

**Data terms before data.** Asset data usually contains some personal data, such as occupants in room schedules, contact names, and engineers named on history records. The UK Information Commissioner's Office lists what a controller–processor contract must cover, including documented instructions, confidentiality, security, sub-processors, deletion or return at the end, and audits. This isn't legal advice. Involve the data protection officers on both sides, and request only the data each purpose needs.

**Access on Day 1.** Request accounts, remote access, building passes and system roles on Day 1. They often take longer than the whole of phase 0.

### People data has its own clock

Under the UK's TUPE rules, the outgoing employer must give the incoming employer **employee liability information at least 28 days before the transfer date**. That information is personal data and belongs with HR, under the data terms, not in mobilisation spreadsheets.

What the CAFM or EAM system needs from the people side is different:

| Data | Why the system needs it | Source |
|---|---|---|
| Engineer name and login | To receive work on day 30 | Incoming HR, once transfer is confirmed |
| Competences (for example gas, electrical, refrigerant handling, work at height) | So statutory work is offered only to qualified people | Certificates, checked by the compliance lead |
| Competence expiry dates | So an expired ticket blocks assignment, not an audit | Same |
| Trade and team | For assignment rules | Operations lead |

Load competences as skills with expiry dates, and test before gate B that a statutory task can't be assigned to an engineer without the matching, in-date skill.

---

## 4. The data request

One request per data area. Each has an **owner on the receiving side, a format, a due date and a definition of complete.**

| # | Data area | Due (example) | Complete means |
|---|---|---|---|
| 1 | Locations (sites, buildings, floors, spaces) | Day 8 | Every building and floor, with one meaning per level |
| 2 | Asset register | Day 10 | 18 named columns, mandatory fields ≥ 95% complete |
| 3 | Asset classification and attributes | Day 10 | Mapped to the agreed class list |
| 4 | **Statutory inspection register** | **Day 7** | Every item due in 90 days, with evidence reference |
| 5 | Planned maintenance schedules | Day 12 | Regime, frequency, last done per asset |
| 6 | Open work orders | Day 28 test / last day real | Reconciles by count and reference |
| 7 | Work order history (2 years) | Day 20 | Statutory history first |
| 8 | Contract scope and service levels | Day 5 | Signed service level table |
| 9 | People (engineers, skills, rotas) | Day 10 | Everyone can receive work |
| 10 | Supply chain (subcontractors, scopes) | Day 10 | Each with contact, trade, area |
| 11 | Spare parts and critical spares | Day 20 | Location and quantity |
| 12 | Documents (O&M manuals, drawings, certificates) | Day 20 | Indexed to asset or location |
| 13 | Access and site rules | Day 10 | Per building |
| 14 | Existing integrations | Day 8 | Interface list with owners |

**Be specific.** "Please send the asset register" gets whatever is easiest to export. A specific request looks like this:

```
One row per maintainable asset, 18 named columns (template v2), by Day 10.
Mandatory for statutory items: last service date + evidence reference.
Owner (receiving side): data lead. Complete = all mandatory columns >= 95%.
```

---

## 5. Profile before you load

**Never load a file because it arrived.** Load it into **staging**: tables in any database that hold the data exactly as received, plus the source file name and load timestamp.

### Five profiling questions for every file

1. Row count, and completeness of each mandatory column.
2. Duplicate references.
3. Orphans (assets pointing at locations that don't exist).
4. Values outside the agreed lists (for example asset classes).
5. **Statutory items due in the next 90 days with no last-done evidence.** Run this one first.

```sql
-- read-only, staging tables (DB2, ORACLE and SQL SERVER; on SQL SERVER write the parameter as @day0_plus_90)
SELECT COUNT(*) AS rows_received,
       SUM(CASE WHEN asset_class IS NULL OR location_ref IS NULL
                THEN 1 ELSE 0 END)            AS missing_mandatory,
       COUNT(*) - COUNT(DISTINCT asset_ref)   AS duplicate_refs
FROM stg_asset;

SELECT COUNT(*) AS orphans
FROM stg_asset a
WHERE NOT EXISTS (SELECT 1 FROM stg_location l
                  WHERE l.location_ref = a.location_ref);

SELECT COUNT(*) AS statutory_due_no_evidence
FROM stg_statutory s
WHERE s.next_due <= :day0_plus_90
  AND (s.last_done IS NULL OR s.evidence_ref IS NULL);
```

Keep the results for every version of every file. They become the data quality history you hand over at Gate D.

### The gate for the Day 30 load (example)

| Rule | Threshold |
|---|---|
| Mandatory columns complete | ≥ 95% |
| Duplicates | None unexplained |
| Orphans | < 2%, each listed |
| Out-of-list values | Mapped or listed |
| **Statutory items due in 90 days with evidence** | **100%, never relaxed** |

Tighten the thresholds for the Day 60 baseline. **If data arrives late, load less, not less checked.** Go live with statutory items, buildings and open work, then bring the rest through the same gate in phase 2.

---

## 6. Gate B and the open-work handover

1. **Day 28:** rehearse the open-work load with a test extract.
2. **The outgoing provider's last day:** they stop raising work. Take the real extract and load it.
3. **Reconcile by count and reference.** Every open job is loaded, closed by agreement, or listed as an exception.
4. **Day 31:** publish the reconciliation to the client.

**Gate B** is a short meeting a few days before service starts, with a yes or no on evidence:

- Can the helpdesk log a call against every building, with the right priorities and clocks?
- Is every statutory item due in the first 90 days in the system, with evidence?
- Can every engineer and subcontractor receive work?
- Is the open-work rehearsal reconciled?

Any "no" names a workaround, an owner and an end date, and goes into the risk log.

---

## 7. Verify on site, then widen the plan

The received register shows what someone believed was there. A survey checks what is.

- Survey **building by building, highest risk first** (critical plant and statutory items before low-risk offices).
- Give surveyors a **pre-filled sheet** from the register: confirm, correct or add.
- Survey results are a **delta file** that goes through staging, profiling and the gate like any other file.
- From **Day 45**, widen PPM from the statutory minimum to the full schedule, **only for surveyed buildings**. Check frequencies against the contract. If a licensed task library is used, make sure the licence covers the new provider.
- **Stagger start weeks.** If every new PPM starts on the same Monday, one week holds 600 tasks and the next holds 40.

---

## 8. A synthetic mobilisation, end to end

An invented provider mobilises an invented portfolio of **38 buildings**, with service starting on Day 30.

| Day | Event | Numbers |
|---|---|---|
| 9 | Register v1 arrives | 9,620 rows. 87% complete. 174 duplicates. 512 orphans |
| 9 | Statutory profile | 968 items due in 90 days. **47 without evidence**, which go to the board as the top risk |
| 10–20 | Client compliance team searches | Certificates found for 31 |
| 12–22 | Early inspections as a precaution | 16 inspected. Evidence gap 47 → 0 |
| 14–22 | Register returned twice with the profile attached | Duplicates and orphans fixed at source |
| 23 | Register v3 passes the gate | 96% complete |
| 28 | Open-work rehearsal | Reconciled with 9 exceptions agreed |
| 30 | Service starts with the minimum configuration | |
| 31–58 | Surveys, highest risk first | 81% confirmed, 11% corrected, 3% missing, 5% found and not in the register |
| 58 | Baseline register signed (Gate C) | Two days early |
| 90 | Gate D | All statutory work on time. Over 90% of calls logged against an asset or location. First monthly report produced from the system without manual rework |

**Handover at Gate D:** the risk log with every open item, the data quality history, the baseline register, the list of manual workarounds still open, and the integration plan.

---

## Week-by-week summary

| Weeks | Focus |
|---|---|
| 1 | Roles, data terms, access requests, data requests issued (Gate A) |
| 2–3 | Receive, stage, profile. Statutory evidence chase. Configuration of locations, priorities and clocks |
| 4 | Gate checks, minimum load, open-work rehearsal, Gate B |
| 5 | Service starts. Open-work reconciliation published. Surveys begin |
| 6–8 | Surveys and deltas. Full PPM for surveyed buildings, with staggered starts. Baseline signed (Gate C) |
| 9–13 | Stabilise against targets. Workaround closure. Handover pack. Gate D |

---

## Questions we hear

**"The outgoing provider won't cooperate."** Check what the outgoing contract says about exit data, and ask the client to enforce it. The client usually owns the data, even if the provider hosts it. Ask for the statutory register first, in whatever format exists, because its inspections fall due inside your first ninety days, and missing evidence is a legal exposure from day one.

**"We have no time to survey every asset by Day 60."** Prioritise by risk and record the order. A signed baseline can cover surveyed buildings, with the rest listed and dated. A credible plan with dates beats an incomplete survey presented as complete.

**"The client wants every asset loaded on Day 30."** Show the gate results. Loading data that fails the gate puts the client's own compliance reporting at risk. Offer to load the rest in phase 2 through the same gate, with a date for each building.

**"How do we handle personal data in history records?"** Ask whether you need it. For most purposes, history needs the asset, the work, the date and the result, not the name of the engineer who did it three years ago. Where names are needed, for example for statutory evidence, agree retention with the data protection officers.

---

## Mistakes we see

| Mistake | Consequence | Prevention |
|---|---|---|
| Loading files as they arrive | Duplicates and orphans in the live system | Staging, profiling, gate |
| Full PPM switched on at Day 30 | Week-one flood of wrong tasks | Statutory minimum first, full PPM after survey |
| Every PPM starting on one Monday | 600-task weeks | Staggered start weeks |
| Certificates left on the outgoing portal | Gaps you can't close after the last day | Statutory register requested first and downloaded before exit |

---

## Copy-ready kit

**Download idea: "Asset register template v2" (the 18 columns in the data request).** A starting set; rename to your own standard, but keep one meaning per column:

| # | Column | # | Column |
|---|---|---|---|
| 1 | Asset reference (unique) | 10 | Install date |
| 2 | Description | 11 | Condition (agreed scale) |
| 3 | Asset class (agreed list) | 12 | Criticality |
| 4 | Site | 13 | Quantity (for grouped assets) |
| 5 | Building | 14 | Statutory item (yes or no) |
| 6 | Floor | 15 | Statutory regime |
| 7 | Space or location reference | 16 | Last service date |
| 8 | Manufacturer | 17 | Evidence reference (certificate) |
| 9 | Model and serial number | 18 | Status (in use, out of service, removed) |

**The fourth profiling question (values outside the agreed lists):**

```sql
SELECT a.asset_class, COUNT(*) AS rows_affected
FROM stg_asset a
WHERE NOT EXISTS (SELECT 1 FROM ref_asset_class r
                  WHERE r.asset_class = a.asset_class)
GROUP BY a.asset_class
ORDER BY rows_affected DESC;
```

**Gate checklist (print it for each gate meeting):**

- [ ] Gate A (week 1): roles named, data terms signed, every data request issued with owner, format, due date and definition of complete.
- [ ] Gate B (before day 30): helpdesk can log against every building; every statutory item due in 90 days loaded with evidence; every engineer can receive work; competences loaded with expiry dates; open work reconciled.
- [ ] Gate C (day 60): survey delta loaded through staging; baseline register signed.
- [ ] Gate D (day 90): risk log, data quality history, baseline register and open workarounds handed over, with the client's signature.

**Read next:** *Hypercare After a CAFM or EAM Go-Live: Design It Before You Need It*

---

## Diagrams for the illustrator

1. **Hero: gated 90-day Gantt.** Four coloured phases with gates A to D that light up green in turn.
2. **The closing portal.** A login page greying out at midnight, with a 15% / 85% counter behind it.
3. **Staging gate.** Files wait behind a yellow line, a profile card prints, and the statutory rule has a padlock.
4. **Open-work relay.** Day 28 rehearsal → last-day extract → Day 31 reconciliation.
5. **Survey waterfall.** 81% confirmed, 11% corrected, 3% missing, 5% found.
6. **Evidence gap.** A red counter falling from 47 to 16 to 0.

---

## Sources (public pages, checked 22 December 2026)

- Electrical Times: SFG20 State of FM 2026 survey (21 April 2026). https://www.electricaltimes.co.uk/less-than-2-in-5-fm-professionals-have-100-accurate-asset-registers-reveals-new-survey/
- CBRE: Mobilisation, setting the foundations for success (3 August 2022). https://www.cbre.co.uk/insights/articles/mobilisation-setting-the-foundations-for-success
- Information Commissioner's Office: Contracts and liabilities between controllers and processors. https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/contracts-and-liabilities-between-controllers-and-processors-multi/
- Acas: Employee liability information, TUPE (at least 28 days before the transfer date). https://www.acas.org.uk/employee-liability-information

---

*General information only. All examples, figures and names are synthetic and describe no real contract, organisation or date. This is not legal advice. Adjust every number to your own contract and confirm data protection terms with the data protection officers involved. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.*
