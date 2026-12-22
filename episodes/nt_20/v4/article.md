# Cognos or Power BI for Maximo and CAFM: The Five-Year Decision

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

On 1 April 2025, Microsoft raised the list price of Power BI Pro from $10 to **$14 per user per month**, and Premium Per User from $20 to **$24**. For 400 frontline viewers on Pro, that's **$67,200 a year** just to read reports. Price is one of five things that decide between IBM Cognos Analytics and Microsoft Power BI for maintenance data, and usually not the most important one.

This guide gives a method for choosing a reporting platform for Maximo and CAFM data. It covers the five questions that matter more than the demo, both platforms in brief, the route from the production database to a model, a five-year cost sheet with a capacity break-even test, one contractor pack built on both platforms, reconciliation, the PDF question, and how to make the decision reversible.

Prices are list prices in US dollars, as published by Microsoft and checked on 22 December 2026. Confirm current prices and the terms of your own agreement.

---

## 1. Five questions that matter more than the demo

| Question | Why it decides |
|---|---|
| Where does the data live, and who keeps that copy healthy? | Live queries on production hurt planners |
| Who builds and owns the model? | Definitions drift without an owner |
| How do reports reach people, including contractors outside your network? | Distribution is where the platforms differ most |
| What does it cost in year five, not year one? | Licences, hosting, network, skills |
| Who can you hire when your best report writer leaves? | Single points of failure carry a cost |

Maximo adds a complication. IBM positions Cognos as the reporting companion, while the rest of the company often builds its board pack in Power BI on Microsoft 365. Maintenance sits between the two.

---

## 2. The two contenders

| | Cognos Analytics | Power BI |
|---|---|---|
| Heritage | Enterprise reporting: authored layouts, governed models, bursting | Self-service analysis, now with paginated reports |
| Parts | Authored reports, dashboards, packages / data modules, scheduling and bursting | Desktop, service, paginated reports, Report Server, gateway |
| Hosting | On premises, containers, IBM cloud | Microsoft cloud. Report Server on premises |
| Licensing | Per role. From Maximo Manage 9.0, IBM documents bring-your-own Cognos Analytics 12 | Per user (Pro, PPU) or per capacity (Fabric) |
| In Maximo Application Suite | Practitioners report limited included authors and a Cloud Pak for Data footprint (see the BIRT, Cognos and Operational Dashboard guide) | Outside the suite, reached through a replica or warehouse |

### Power BI list prices (from 1 April 2025)

| Licence | Before | From 1 April 2025 |
|---|---|---|
| Pro, per user per month | $10 | **$14** |
| Premium Per User, per user per month | $20 | **$24** |

- Existing Enterprise Agreement customers kept the old price until renewal.
- Microsoft 365 E5 and Office 365 E5 annual subscriptions saw no change.
- **Free-licence users can view content only on F64 or P1 capacity or larger** (Microsoft guidance).

**AI assistants** (in recent Cognos releases, and Copilot in Power BI, which depends on capacity and tenant settings) speed up work on a clean, documented model, and produce confident nonsense on a messy one. Build the model first.

### What the included Cognos covers

An IBM Community explanation of the entitlement (January 2024) sets out the limits of the Cognos Analytics that comes with Maximo Application Suite:

- Use is limited to **Maximo Application Suite data**.
- Creating dashboards and content is limited to **no more than three administrative users**. More administrators need their own Cognos entitlements.
- Installing it consumes no extra AppPoints.
- **Joining other data sources**, such as finance or telemetry, needs additional Cognos licences: an administrator licence plus explorer or user licences for the people who read.

That matters for the five-year sheet. The included Cognos can't do the job Cognos does best, joining Maximo with the rest of the business. If that's your plan, price the full licence in the Cognos column. Otherwise the comparison flatters Cognos. Confirm the current terms with IBM, because entitlements are revised between releases.

---

## 3. The road to the data

Both tools can query DB2, ORACLE or SQL SERVER directly. Don't do it at scale. A busy dashboard fires dozens of queries per click, and planners feel it at 9 am on a Monday.

1. **Replica or nightly warehouse.**
2. **Thin reporting views** owned by the database team, with **status synonyms resolved**. Otherwise a site with its own "finished" status disappears from completion figures.
3. **Star model:** work order fact, status change fact, and dimensions for asset, location, date and supplier. Don't mirror the Maximo schema, where a work order has well over a hundred attributes.
4. **Cognos or Power BI** on top.

**Power BI in the cloud** reaches an on-premises replica through a **gateway** on a server you maintain. Give it an owner, patching and a second node for resilience, because when it stops, every scheduled refresh fails. If security won't allow the route, Report Server on premises is the alternative, with a different feature set.

**History.** Current status can't show last month's backlog. Snapshot open work nightly, or derive it from status history:

```sql
-- nightly backlog snapshot (illustrative)
INSERT INTO backlog_snapshot (snapshot_date, wonum, siteid, status, vendor)
SELECT CURRENT_DATE, wonum, siteid, status_group, vendor
FROM rpt_workorder
WHERE status_group = 'OPEN';
```

Print the data's "as of" time on every page. Many number disputes are really about refresh time.

---

## 4. Five years of money

Put everything on one sheet: authors, readers, servers or capacity, gateway and network, training and hiring, and licences you already own.

### Per-user arithmetic (synthetic: 40 authors, 400 readers)

| Line | Calculation | Five years at list |
|---|---|---|
| Everyone on Pro | 440 × $14 × 60 | **$369,600** |
| Readers alone | 400 × $14 × 60 | $336,000 |
| Readers, one year | 400 × $14 × 12 | $67,200 |

### Capacity break-even test

> **Break-even readers = monthly capacity quote ÷ 14**

With an **illustrative** quote of $5,000 a month, the break-even is about **357 readers**. Above that, capacity is cheaper on licences. Get a real quote, because region, term and agreement all change it. Capacity changes who pays, not the set-up each reader needs.

### Two common budget surprises

| Assumption | Reality |
|---|---|
| "Power BI is free, it's in our Microsoft licences" | Office staff may have Pro. Frontline readers usually don't |
| "Cognos comes with Maximo" | Included roles may not cover planned authors, and the platform must be hosted |

**People.** Power BI developers are easy to hire. Experienced Cognos authors are fewer. If reporting stops when one person leaves, add a line for contractor cover.

---

## 5. One pack, two builds

**Synthetic requirement:** each region sees planned maintenance compliance, reactive response and backlog by contractor, and each contractor gets a monthly PDF of only their own work. **Definitions are signed first** by the people who will be judged on them.

### Power BI

```dax
PM On Time % (target month) =
CALCULATE (
    DIVIDE ( [PM Completed On Time], [PM Due] ),
    USERELATIONSHIP ( WorkOrder[TargetFinishDate], 'Date'[Date] )
)
```

A work order has reported, target and finish dates, but the date table follows one relationship by default. Each measure names its date. Row-level security limits contractors to their own rows. The monthly PDF is a **paginated report** on the same model, delivered by **subscription** with a supplier parameter.

### Cognos

Definitions become **calculations in a data module**, contractor access uses **data security**, and the packs are one authored report **burst by supplier**.

### When the builds disagree

1. Which date put work into the month?
2. Were cancelled jobs excluded?
3. Were child tasks counted as jobs?
4. Compare **job by job**, not percentage to percentage. Two errors can produce the same headline.

---

## 6. Paper still matters

Contractor packs, committee papers, insurer returns and audit evidence are all documents. Cognos treats scheduled, burst output as central. Power BI splits it between interactive and paginated reports, both delivered by subscription, with some options depending on licence or capacity.

**Count your estate.** In a synthetic estate, 42% of reports were PDFs to distribution lists. Above about a third, give distribution a heavy weight. A synthetic airport sending several hundred burst packs a month kept Cognos for distribution and allowed Power BI for executive dashboards on the same warehouse, with one dictionary of definitions.

### Make the decision reversible

Build the **warehouse** and the **dictionary of signed definitions** first. Both outlast any tool. No faithful converter exists between the two platforms, so any later move is a rebuild of reports, not data. Migrate one audience at a time, so no meeting sees two numbers for one measure.

---

## Decision checklist

- [ ] Metric dictionary signed by the people who are measured.
- [ ] Replica or warehouse in place. No dashboards on production.
- [ ] Status synonyms resolved in views. Snapshot or status-history fact for trends.
- [ ] Network route agreed (gateway with an owner, or Report Server).
- [ ] Five-year sheet with list prices dated, the capacity break-even calculated, and skills costed.
- [ ] Interactive and PDF split counted.
- [ ] Security designed for personal data, contractor rates and sensitive locations.
- [ ] Proof of concept on your own data, using your hardest definition.
- [ ] Reconciliation done at job level.
- [ ] If two platforms run in parallel, an end date or a written coexistence rule.

---

## Worked example: scoring the decision

A synthetic housing association runs a CAFM system for repairs and Maximo for plant. Everyone uses Microsoft 365, finance runs its board pack in Power BI, and eleven Cognos reports survive from an old project. The team scores both platforms from 1 to 5 against weighted criteria agreed **before** the proof of concept.

| Criterion | Weight | Cognos | Power BI | Notes |
|---|---|---|---|---|
| Fit with where the data lives (warehouse on SQL SERVER) | 20% | 3 | 5 | Warehouse already feeds finance's Power BI |
| Distribution (PDF share 18%) | 15% | 5 | 4 | Low PDF share, so the weight is moderate |
| Five-year cost | 25% | 3 | 4 | 60 authors on Pro. 900 readers under capacity after the break-even test |
| Skills and hiring | 20% | 2 | 5 | One Cognos author, about to retire |
| Governance and security | 20% | 4 | 4 | Both acceptable with a signed dictionary and RLS / data security |
| **Weighted score** | | **3.3** | **4.4** | |

Decision: standardise on Power BI, rebuild the eleven surviving Cognos reports (four as paginated), run both for two months, and switch Cognos off on a fixed date. A synthetic airport with 42% PDF share and a strong Cognos team scored the same criteria the other way, and kept Cognos for distribution.

## Questions we hear

**"Can we run Power BI directly on Maximo Application Suite's database?"** You can connect, but don't run dashboards on production. Use a replica or warehouse, as in section 3.

**"Does Microsoft 365 E5 include Power BI Pro?"** Microsoft's April 2025 announcement says there was no price change for Microsoft 365 E5 annual subscriptions. Check your own agreement to see which users hold which licences, and remember that frontline staff are often on different plans.

**"Should contractors get Power BI licences?"** Usually not. Give them paginated PDFs by subscription, or a portal that shows their own data. Licensing external users is possible but adds identity, security and cost questions.

**"How long does a proof of concept take?"** Two to four weeks on your own data, with your hardest definition (usually backlog as at month end), one contractor pack, and a reconciliation against today's numbers.

---

## Mistakes we see

| Mistake | Consequence | Prevention |
|---|---|---|
| Choosing on the demo | A platform that fails the PDF or security test later | Proof of concept on your own data and hardest definition |
| Counting Power BI as free | Unbudgeted reader licences or capacity | Licence inventory by user group |
| Counting Cognos as included | Too few authors, unplanned hosting | Written entitlement from IBM |
| DirectQuery on production | Slow Maximo for planners | Replica or warehouse import |
| Mirroring the Maximo schema | Slow, fragile models | Star model on thin views |
| Two platforms with no end date | Two numbers for one measure, forever | End date or a written coexistence rule |
| Prices quoted without a date | Out-of-date business cases | Date every price, and recheck at decision time |

## Five-year cost sheet (template)

| Line | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 |
|---|---|---|---|---|---|
| Author licences | | | | | |
| Reader licences or capacity | | | | | |
| Platform hosting (servers, Cloud Pak for Data, capacity) | | | | | |
| Gateway / network route | | | | | |
| Warehouse and replica | | | | | |
| Build (model, reports, reconciliation) | | | | | |
| Support and upgrades | | | | | |
| Training and hiring | | | | | |
| Existing licences you'd retire (negative) | | | | | |

---

## Copy-ready kit

**Download idea: "Platform scorecard".** Score each platform 1–5 on the five questions in section 1, weight them (distribution weighs more when over a third of your reports are PDFs), and keep the five-year cost sheet above on the second tab, so the score and the money sit side by side in the decision paper.

**Before the decision meeting:**

- [ ] Count of report authors and of readers, split into office staff and frontline.
- [ ] Share of current reports that are PDFs to a distribution list.
- [ ] A written capacity quote, divided by 14 (per-user list price) to get the break-even reader count.
- [ ] Written confirmation of what the included Cognos covers for your entitlement.
- [ ] Gateway or network route agreed with the security team.
- [ ] Metric definitions signed before either build.

**Read next:** *Migrating BIRT Reports to Power BI and SQL Server Reporting Services: The Security You Lose Without Noticing*

---

## Diagrams for the illustrator

1. **Hero: five-year cost bar.** A stacked bar that grows as each cost line is named, with a dashed capacity line crossing it at the break-even.
2. **Price tag flip.** $10 → $14, multiplied out to $67,200 a year.
3. **Road to the data.** Live database → replica → views (synonyms merge) → star → tools, with a gateway icon on the cloud route.
4. **Two builds.** Measure, RLS and subscription on one side. Data module, data security and burst on the other. Matching rows linked.
5. **Paper share.** A 58/42 pie with a "more than a third" marker.
6. **Reversible stack.** Warehouse and dictionary as the base, with removable tool blocks on top.

---

## Sources (public pages, checked 22 December 2026)

- Microsoft Fabric Community: Important update to Microsoft Power BI pricing (posted 12 November 2024. New prices effective 1 April 2025). https://community.fabric.microsoft.com/t5/Power-BI-Updates-Blog/Important-update-to-Microsoft-Power-BI-pricing/ba-p/5174341
- The Register: Microsoft ups the price for Power BI Pro by 40 percent (2 April 2025). https://www.theregister.com/software/2025/04/02/microsoft-ups-the-price-for-power-bi-pro-by-40-percent/881318
- IBM Community: Why BIRT reports are being phased out (thread, Oct–Nov 2025; practitioner statements on Cognos in Maximo Application Suite). https://community.ibm.com/community/user/discussion/why-birt-reports-are-being-phased-out-in-maximo-implementations-and-whats-replacing-them-1
- IBM Community: Cognos licensing clarified (12 January 2024). https://community.ibm.com/community/user/blogs/kim-woodbury1/2024/01/12/cognos-licensing-clarified

---

*General information only. All examples, figures and names are synthetic. Prices are list prices in US dollars at the dates shown. Confirm current prices, capacity quotes and licence terms with the vendors and your agreements. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.*
