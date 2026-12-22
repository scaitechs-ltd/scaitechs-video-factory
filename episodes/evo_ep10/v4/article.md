# CAFM or IWMS? A Decision You Make Once a Decade

*By Flavio Negri, SCAITECHS LTD*

Most organisations choose their facilities platform about once a decade. By the next time, the person who chose last time has usually left, so the decision is made with little practice, a lot of money and many persuasive demonstrations, and the chosen platform shapes how engineers, the helpdesk and clients work for the next ten years.

This guide sets out a neutral, weighted method for comparing MRI Evolution with any other platform: what the labels mean, sizing problems before looking at products, options and weights agreed before demos, scripted scenarios, assurance and five-year cost, migration and exit, and a synthetic result tested with a sensitivity slider. Vendors other than MRI are anonymised; all scores and costs are synthetic.

## 1. What the labels mean

Think of the labels as nested circles:

| Label | Adds | Typical scope |
|---|---|---|
| CMMS (maintenance management) | Work orders and PPM on assets | Engineering teams |
| CAFM (computer-aided facilities management) | Space, helpdesk, contracts and SLAs for buildings | FM teams and service providers |
| IWMS (integrated workplace management) | Real estate, leases, capital projects, sustainability | Corporate real estate |
| CPIP (connected portfolio intelligence platform) | Real-time data, analytics and AI on top of IWMS | Portfolio and workplace strategy |

The analyst firm Verdantix introduced the CPIP category in 2022. In its 2025 Green Quadrant for CPIP/IWMS it assessed twelve vendors and placed eight, including MRI Software, among those with advanced capability. MRI's G-Cloud 15 service definition describes MRI Evolution as a CAFM/IWMS solution, and its version 7 adds IoT Hub, Energy Management and Footfall integrations and the Agora Assistant.

Labels move quickly, and every tier is adding sensors, energy data and AI. An analyst's quadrant tells you which vendors are capable in general; it cannot tell you which fits your estate, contracts and people. Compare capabilities you can test, not the name on the brochure.

## 2. Size the problems first

**Synthetic organisation:** a charity trust with 140 properties in one region (offices, community centres, care homes; some owned, some leased). Its current maintenance system is near the end of support, and the board wants a decision within six months.

| Problem | Evidence | Impact | Type |
|---|---|---|---|
| Statutory checks tracked in spreadsheets | 9% overdue at last audit | High | Operational |
| Reactive jobs logged by email | 1 in 5 has no location | High | Operational |
| Lease events missed | 2 break dates missed in 3 years | High | Strategic |
| No energy view | Bills only | Medium | Strategic |
| Board pack built by hand | 3 days a month | Medium | Operational |

Most of the pain is operational and felt daily; one problem (leases) is strategic and high impact. Write the question down and get the board to agree it: *which option solves this mix fastest, at a cost and risk the trust can carry?*

## 3. Options and weights, before any demo

| Option | Scope |
|---|---|
| A — CAFM only | Replace the maintenance system; leases stay in spreadsheets |
| B — CAFM plus targeted tools | CAFM, a dedicated lease tool, an energy data feed, one shared Power BI reporting layer |
| C — IWMS | One platform for operations, leases, capital and energy |

The board signs the weights before any vendor presents:

| Criterion | Weight |
|---|---|
| Fit to operational scenarios | 25% |
| Mobile working | 15% |
| Lease and portfolio | 15% |
| Reporting and data access | 15% |
| Integration | 10% |
| Implementation risk and time | 10% |
| Five-year total cost | 10% |

Weights agreed after a demo always drift towards the demo people liked. If something genuinely new appears, change the weights openly, with the board's signature, and re-score every option.

## 4. Scenarios, not demos

Every vendor, MRI Evolution included, demonstrates the same scripted scenarios with the same synthetic data pack (for example: 100 assets, twenty sites, two contracts, a lease schedule and a year of job history, prepared once in one format).

1. An urgent reactive call: log, dispatch, complete on mobile, close, report.
2. A new statutory asset type: schedule it and generate a month of work.
3. Compliance across twenty sites.
4. One client or business unit sees only its own sites.
5. A lease break-date alert.
6. A board pack from live data.

**Mobile** gets its own test: two or three engineers use each app for a day in real buildings, including a basement with no signal, and score it themselves.

**The same evidence checks for every platform:**

| Area | Ask for evidence of |
|---|---|
| Asset and location model | Hierarchy flexibility, classification, alignment with libraries such as SFG20 |
| Reporting | Which management questions built-in reports answer; supported data routes out |
| Integration | Finance, HR, building management and IoT: existing methods, effort and cost |
| Self-service | Client or staff portal capability |

**Scoring.** At least three people score each scenario on the day, on a 1–5 scale with a written meaning for each point, before comparing notes. Keep the sheets: they are your evidence that every product was treated alike. Never let a vendor run its own script; every product looks complete in its best ninety minutes.

## 5. Assurance and five-year cost

### Read the current listing, precisely

| Item | G-Cloud 15 service definition document (January 2026), paraphrased | G-Cloud 15 marketplace listing, same service, paraphrased |
|---|---|---|
| Cyber Essentials | Certified with Cyber Essentials | Cyber Essentials and Cyber Essentials Plus listed |
| ISO 27001 | Information security management following ISO 27001 best practice | ISO/IEC 27001 certified (accreditation dated 4 December 2025); notes that not all MRI solutions are covered |
| Penetration testing | Annual, by CREST-certified third parties | At least annually, by an external organisation |
| Encryption | TLS 1.2/1.3 in transit; AES-256 Transparent Data Encryption at rest | TLS 1.2 or above in transit |

Two documents in the same framework use different wording. For every vendor, MRI included, read both, then ask for the current certificates and their scope, covering the exact service you will buy.

Then speak to two current customers of each shortlisted product, of similar size, chosen by you rather than the vendor, and ask what the first year after Go-Live was really like.

### Five-year cost

Price five years, not year one: licences per module and per mobile user, implementation, migration, training, integrations, upgrades and internal team time.

| Option | Five-year cost index (synthetic) | Months to value |
|---|---|---|
| A | 100 | ~6 |
| B | 125 | ~8 |
| C | 170 | ~14 |

Licences are often the smallest line. Watch per-module licensing: a platform that looks cheap for maintenance alone can cost far more once the portal, mobile apps, energy module and year-three users are added. Ask for the price of the full scope you will realistically use.

## 6. Plan the move, and the exit

Migration belongs inside each option's time, cost and risk. MRI describes its method as: the client extracts and cleanses data, loads it into MRI's import templates, and MRI uploads and validates it. Every vendor has an equivalent; ask who does which step and how many rehearsals are included.

Ask about the exit while you still have leverage:

| Exit question | Why |
|---|---|
| Can we export all our data, with history? | The next decision, in ten years |
| In what format, and at what cost? | Exit budgets are rarely planned |
| Who owns configuration and documents? | Avoid lock-in by contract |

The cheapest time to negotiate an exit is before you sign.

### Ten years of upgrades

Add upgrades to the scorecard: releases per year, how long a customer may stay on one, whether configuration, reports and workflows survive an upgrade untouched, and what customers had to retest at the last three upgrades. A release that redesigns navigation (as MRI Evolution v7 did) helps users but costs training; price one retest and one refresher round per major release into the five-year view.

## 7. The result, and the slider

### Criterion scores (synthetic, 1–5)

| Criterion (weight) | A | B | C |
|---|---|---|---|
| Fit to operational scenarios (25%) | 4 | 4 | 4 |
| Mobile working (15%) | 4 | 4 | 3 |
| Lease and portfolio (15%) | 1 | 4 | 5 |
| Reporting and data access (15%) | 3 | 4 | 4 |
| Integration (10%) | 2 | 4 | 5 |
| Implementation risk and time (10%) | 5 | 4 | 2 |
| Five-year total cost (10%) | 5 | 4 | 3 |
| **Weighted total** | **3.40** | **4.00** | **3.80** |

Check for A: 0.25×4 + 0.15×4 + 0.15×1 + 0.15×3 + 0.10×2 + 0.10×5 + 0.10×5 = 1.00 + 0.60 + 0.15 + 0.45 + 0.20 + 0.50 + 0.50 = 3.40.

### Sensitivity

| Test | Weights changed | A | B | C | Leader |
|---|---|---|---|---|---|
| Baseline | As signed | 3.40 | 4.00 | 3.80 | B |
| Slider 1 | 10 points from operational fit to lease (25→15, 15→25) | 3.10 | 4.00 | 3.90 | B (narrowly) |
| Slider 2 | From the signed weights: 5 points from risk and 5 from cost to lease (10→5, 10→5, 15→25) | 3.00 | 4.00 | **4.05** | **C** |

Ten points of weight change the winner. That is why the weights are the real decision and are signed before the demos.

### Recommendation in the synthetic case

Option B: the biggest problems are operational and a CAFM platform fixes them fastest; the strategic lease problem is solved by a dedicated tool at lower cost and risk; a shared reporting layer with agreed definitions gives the board one view; the decision is reviewed in three years.

Present all three options, both slider tests, five-year cost and risks on one page for the board. A board that sees how fragile a ranking is makes a better decision than one shown a single winner. With a larger portfolio, heavier lease complexity or a strong sustainability mandate, the same method could select the IWMS. Record the reasons with the decision so the next team knows why, not just what.

## A scenario scoring sheet

Each scorer completes one sheet per vendor per scenario, during the demonstration.

| Score | Meaning (written in advance) |
|---|---|
| 5 | Completed with our data, as scripted, no workarounds, by a user-level login |
| 4 | Completed with one minor workaround or configuration change |
| 3 | Completed, but needed the vendor's specialist or a configuration not yet built |
| 2 | Partly completed; the rest described rather than shown |
| 1 | Not shown, or shown only on slides |

Add one free-text box: "What would worry you if this went live next month?" Those comments are often more useful than the scores.

## Six months, start to finish

| Month | Work |
|---|---|
| 1 | Problem sizing with evidence; board agrees the question and the options |
| 2 | Weights signed; scenario script and synthetic data pack prepared; market engagement |
| 3 | Scripted demonstrations; engineer mobile trials |
| 4 | Evidence checks, assurance documents, customer references, itemised five-year costs |
| 5 | Scoring consolidated; sensitivity tests; migration and exit terms clarified |
| 6 | One-page board paper; decision; reasons recorded; three-year review date set |

## Five traps

1. **The demo sets the weights.** Prevent it by signing weights first.
2. **The analyst quadrant becomes the shortlist.** Use it for context; shortlist from your problems.
3. **Year-one price as the cost.** Compare five-year, full-scope, itemised costs including internal time.
4. **Assurance copied from an old listing.** Read the current framework wording and request current certificates.
5. **Migration left for later.** Price it into every option, with rehearsals, and agree how you would leave.

## Questions to ask every vendor

Ask every shortlisted vendor the same questions, in writing, and score the answers alongside the scenarios.

**Product**
- Which modules are needed for our six scenarios, and which are licensed separately?
- What is the release cadence, and how are customers told about interface changes?
- What can mobile users do offline, and how are offline times recorded?

**Data**
- What supported routes exist to get our data out for reporting (exports, reporting copy, APIs)?
- What is the documented migration method, who does each step, and how many rehearsals are included?
- On exit, in what format do we receive all our data, including history and documents, and at what cost?

**Assurance**
- Which certifications are current today, for which scope, and when do they expire?
- Where is our data hosted, and how are test and production separated?
- When was the last independent penetration test, and can we see a summary?

**Commercial**
- What is the five-year price for the full realistic scope, itemised, including user growth?
- Which customers of similar size, chosen by us, can we speak to?

## After the decision

The method does not end at the board meeting. Keep the scoring sheets, the signed weights, the sensitivity tests and the reasons in one file. At the three-year review, re-score only the problems that remain: if the lease tool and the shared reporting layer are working, the review is short; if new problems have appeared, the same method shows whether the original choice still fits.

## Selection checklist

- [ ] Problems sized with evidence; question agreed by the board
- [ ] Options defined; weights signed before any demo
- [ ] Synthetic data pack prepared; six scripted scenarios
- [ ] Three scorers per scenario; written 1–5 scale; sheets kept
- [ ] Mobile tested by engineers in real buildings
- [ ] Current assurance wording read; certificates and scope requested
- [ ] Two customer references per vendor, chosen by you
- [ ] Five-year cost itemised for the realistic full scope, including internal time
- [ ] Migration steps and rehearsals priced; exit terms agreed
- [ ] Sensitivity tested; one-page board paper; reasons recorded

## Copy-ready: the weighted score and the slider in a spreadsheet

Put the weights in `B2:B8` (as decimals that add up to 1) and each option's scores in the next columns (`C2:C8` for A, `D2:D8` for B, `E2:E8` for C). Then:

```text
Weighted total for A:   =SUMPRODUCT($B$2:$B$8, C2:C8)
Weights add up to 1:    =ROUND(SUM($B$2:$B$8),2)=1
Slider column:          copy B2:B8 to G2:G8, move the points, and use
                        =SUMPRODUCT($G$2:$G$8, C2:C8)
```

Keep the signed weights in column B and never edit them. Every "what if" happens in a copy, so the board can always see the signed version next to the test.

## Template you can build in ten minutes: the selection workbook

| Tab | Columns |
|---|---|
| Problems | Problem, evidence, number, operational or strategic, impact |
| Weights | Criterion, weight, signed by, date |
| Scores | Scorer, vendor, scenario, score 1–5, "what would worry you" comment |
| Totals and sliders | As above |
| Five-year cost | Line (licences per module and user, implementation, migration, training, integrations, upgrades, internal time), year 1–5, total |
| Assurance | Vendor, document, certificate, scope, date checked |

## Related guides in this series

- Before this: *Client Portals With MRI Evolution Reach: Design for Trust*
- Next: *Moving Data Into MRI Evolution: Load Order Is the Migration*

## Diagrams for the illustrator

1. **Nested circles.** CMMS inside CAFM inside IWMS inside CPIP, with three example capabilities per ring.
2. **Problem table.** Five sized problems with impact chips, sorted into operational and strategic columns.
3. **Signed weights.** The weight table with a signature and a padlock.
4. **Scorecard with slider.** Three bars (3.40, 4.00, 3.80) and a slider; at slider 2, C overtakes B (4.05 vs 4.00).
5. **Five-year cost stack.** Stacked bars for A, B and C indexed to 100, 125, 170.

## Sources

- FMLink, Verdantix report on connected CPIP/IWMS platforms (2025 Green Quadrant), 29 January 2025: https://www.fmlink.com/verdantix-report-reveals-surging-demand-for-connected-cpip-iwms-platforms-to-optimize-real-estate-see-which-platforms-are-harnessing-ai/
- MRI Evolution G-Cloud 15 service definition (January 2026): https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf
- MRI Evolution G-Cloud 15 marketplace listing (service 231765895062207), checked 22 December 2026: https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/231765895062207
- MRI Software, "MRI Evolution v7 – Your key to a connected ecosystem", 31 March 2026: https://www.mrisoftware.com/ae/blog/mri-evolution-v7-your-key-to-a-connected-ecosystem/

- Verdantix press release on the 2025 CPIP/IWMS Green Quadrant (12 vendors, 8 leaders; category introduced May 2022): https://www.verdantix.com/insights/press-release/new-report-reveals-surging-demand-for-connected-portfolio-intelligence-platforms-cpips-in-drive-for-real-estate-optimization

## Disclaimer

This article is general information, not procurement or legal advice. All organisations, scores and costs are synthetic; other vendors are anonymised. Check current vendor listings and certificates before relying on them. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent and not affiliated with MRI Software or any vendor mentioned.
