---
clearance: public
title: EVO_Ep12 long-video script v2.0
episode: EVO_Ep12
version: v2.0
supersedes: v1.3 factory text (no v2 in Drive)
source_article: C_SCN02_300_Site_Asset_Register_Onboarding_v1.1.md (scenario v1.1)
author: Flavio Negri
date: 2026-12-20
review: New v2.0 script in R01 format from scenario v1.1, adding site-name lookup, balanced reconciliation arithmetic, PPM test root causes, weekend gap handling and lessons; Gemini to check that all figures match the scenario tables and that both organisations are clearly fictional.
---
# Case Study: Onboarding a 300-Site Asset Register Into MRI Evolution

WORDS: 2,001

## 01 Twelve weeks, three hundred sites
BAR: Twelve weeks, 300 sites
NARRATION:
I'm Ada, an AI-generated presenter. In the last episode we set out a general method for moving data into MRI Evolution. Today we watch it work under pressure, in a synthetic case study.

DEMO FM Services is a fictional facilities provider. It has just won a contract to maintain three hundred sites for DEMO Retail Group, a fictional retailer with stores, two distribution centres and a head office. The contract starts in twelve weeks.

DEMO FM Services already runs MRI Evolution. What it needs is the new estate's locations and assets loaded, verified, and generating planned preventive maintenance, PPM, from day one. What it inherits from the outgoing arrangements is a pile of spreadsheets, PDF surveys and photographs.

We will follow the project week by week: scope, profiling, classification, surveys, two rehearsals, go-live, and the first ninety days.

Everything in this story is synthetic. The organisations, sites, figures and outcomes are invented to illustrate the method, and they are not a benchmark.
SCREEN: cards
HEADING: The synthetic setting
- Provider | DEMO FM Services, fictional, already runs MRI Evolution | DEMO FM Services is a fictional
- Client | DEMO Retail Group: stores, two distribution centres, head office | DEMO Retail Group
- Deadline | Twelve weeks to a working register and PPM | The contract starts in twelve weeks

## 02 What arrives
BAR: What arrives
NARRATION:
Here is what lands on the project team's desk in week one.

One site list with three hundred and twelve rows. That is already twelve too many: some sites appear twice, and some stores have closed.

Eleven asset spreadsheets, split by trade and by region, with about forty-one thousand rows in total. The columns are inconsistent between them. Some have serial numbers, some have install dates, and most have neither.

Descriptions are free text. The same kind of unit appears as "AC unit", as "A slash C", and as "Split unit cassette 2".

And PDF statutory certificates covering about sixty per cent of sites. Useful evidence, but not data you can load directly.
QUESTION: Isn't this just a bad handover from the outgoing provider?
Partly, but it is also completely normal. Inherited registers are built by many people over many years, for many purposes. Treat the handover as raw material, not as a register. The rest of this project is about turning raw material into something the business can trust, and being honest about how far it gets by day one.
SCREEN: cards
HEADING: The inherited pack
- Site list | 312 rows, duplicates and closed stores | three hundred and twelve rows
- Asset spreadsheets | Eleven files, about 41,000 rows | Eleven asset spreadsheets
- Free text | Same unit described many different ways | Descriptions are free text
- Certificates | PDF evidence for about 60% of sites | PDF statutory certificates

## 03 Scope and target, weeks one to two
BAR: Weeks 1-2: scope, target
NARRATION:
Weeks one and two set scope and study the target. The team agrees three categories with the client.

Must load by day one: every live site with its address, the asset register for maintainable items, and PPM schedules for statutory and contractual tasks.

Load within the first ninety days: the remaining non-critical assets and historical certificates.

Not loaded at all: closed sites, decommissioned assets, and the outgoing provider's job history, which is kept as a read-only archive.

The scope statement is signed by both sides.

In parallel, the team builds a target data dictionary for the configured MRI Evolution system. It lists each entity in load order: reference lists, then the location hierarchy, then the asset register, then task content, then schedules. For each one it records the mandatory fields and the controlled lists, confirmed against the configuration itself rather than assumed from another installation. Where an import template or route depends on version, edition or hosting, the team confirms it for their release with MRI Software.
SCREEN: check
HEADING: Scope agreed with the client
- Day one | Live sites, maintainable assets, statutory and contractual PPM | Must load by day one
- First ninety days | Non-critical assets and historical certificates | Load within the first ninety days
- Not loaded | Closed sites, decommissioned assets, old job history | Not loaded at all
- Target dictionary | Entities in load order, mandatory fields, lists | target data dictionary

## 04 Profiling, weeks two to four
BAR: Weeks 2-4: profiling
NARRATION:
Weeks two to four are for profiling every spreadsheet, and the picture is clear. About three thousand nine hundred rows carry a site name that does not match the site list. Seven thousand two hundred have a blank or free-text asset type. Four thousand six hundred are probable duplicates. One thousand one hundred and fifty belong to closed sites. And eighty-five sites have postcodes that fail a format check.
QUESTION: With all of that, where do you start?
With the site list, because everything else hangs off it. An asset that cannot be placed on a site cannot be loaded, scheduled or visited.

The team removes the twelve duplicate and closed sites, leaving exactly three hundred. Each site gets one agreed name and a unique site code. Addresses are validated against a postcode pattern, and test and placeholder records use ZZ postcodes such as ZZ9 9ZZ, so they can never be confused with a real address.

Then a lookup table maps every variant site name in the asset spreadsheets to its agreed code. "Store 142", "DEMO 0142" and "Riverside store" all resolve to one site. Rows that still match nothing go back to regional managers with a deadline, not into the load.
SCREEN: window
HEADING: Profiling results (illustrative)
- Site mismatch | About 3,900 rows not matching the site list | site name that does not match
- Asset type | 7,200 blank or free text only | blank or free-text asset type
- Duplicates | About 4,600 probable duplicates | probable duplicates
- Closed sites | 1,150 rows for closed stores | belong to closed sites

## 05 From free text to asset types
BAR: Weeks 3-6: classification
NARRATION:
The biggest single task is turning free-text descriptions into controlled asset types. The team works through it in four moves.

First, extract every distinct description with its count. There are about two thousand seven hundred distinct values.

Second, map the head of the distribution. The top three hundred descriptions cover about eighty-five per cent of rows, so they are mapped in workshops with engineering leads, one trade at a time.

Third, apply simple keyword rules to the next tranche. Descriptions containing "split", "cassette" or "VRF" map to air conditioning types, subject to review of a sample.

Fourth, send the long tail to site surveys rather than guessing.

Every rule goes into the mapping specification in plain English, with an approver. For example: descriptions containing "EL", "emerg light" or "emergency lighting" map to the Emergency Lighting asset type, grouped by floor unless the site has individually tested fittings.

That last clause matters. It means the register matches how the work is actually done and evidenced, not just what the spreadsheet said.
SCREEN: flow
HEADING: Head, rules, tail
- Count | About 2,700 distinct descriptions | extract every distinct description
- Head | Top 300 cover about 85% of rows | map the head of the distribution
- Rules | Keyword rules for the next tranche | simple keyword rules
- Tail | Send rare descriptions to site surveys | send the long tail

## 06 Survey where it matters
BAR: Weeks 5-9: surveys
NARRATION:
Three hundred sites cannot all be surveyed in four weeks, so the team prioritises in three tiers.

At every site: statutory and critical assets. That means fire, water, gas, electrical distribution, lifts, and refrigeration in food stores. These are the assets that carry legal and safety obligations from day one.

At a sample of thirty sites: a full survey of everything. The sample is chosen to cover each region and each store format, because its job is to estimate the accuracy of the rest.

At the remaining sites: verification on the first PPM visit, using whatever mobile asset verification your licence and release provide. Confirm that for your release.

The sample survey produces two useful numbers. About twelve per cent of non-critical assets in the spreadsheets no longer exist. And about eight per cent of the assets actually found on site are missing from the spreadsheets altogether.
QUESTION: Why tell the client those numbers before go-live?
Because they set honest expectations. The register on day one will be compliant for statutory assets, but not complete. Saying so in week nine is a conversation. Discovering it in month three is a complaint.
SCREEN: cards
HEADING: Three survey tiers
- Every site | Statutory and critical assets first | statutory and critical assets
- Sample of thirty | Full survey to estimate accuracy | a full survey of everything
- Remaining sites | Verify on first PPM visit | verification on the first PPM visit
- Accuracy estimate | About 12% gone, about 8% missing | twelve per cent

## 07 Two rehearsals
BAR: Weeks 8-11: rehearsals
NARRATION:
Weeks eight to eleven run two full rehearsal loads in a test environment, each with a reconciliation report. Here is the first rehearsal.

Sites first. Three hundred and twelve extracted, twelve excluded by rule, three hundred loaded, none rejected.

Assets next. Forty-one thousand rows extracted. Nine thousand eight hundred excluded by agreed rules: duplicates, closed sites and decommissioned items. Thirty thousand nine hundred and fifty loaded. Two hundred and fifty rejected. Check the arithmetic: excluded plus loaded plus rejected comes to exactly forty-one thousand, so every row is accounted for.

PPM schedules are generated from the loaded assets and task content rather than extracted, and forty-eight thousand two hundred load, with one hundred and forty rejected.

Every rejected row is investigated, not just counted. In the first rehearsal most rejections come from asset types that were missing in the target configuration. Those types are added through change control, and by the second rehearsal rejections fall below a tenth of one per cent.

The rehearsals are also timed, stage by stage. Those timings become the backbone of the go-live weekend plan, and they prove the load fits inside it with room to spare.
SCREEN: window
HEADING: First rehearsal reconciliation (illustrative)
- Sites | 312 extracted, 12 excluded, 300 loaded, 0 rejected | Sites first
- Assets | 41,000 extracted, 9,800 excluded, 30,950 loaded, 250 rejected | Assets next
- PPM schedules | 48,200 loaded, 140 rejected | forty-eight thousand two hundred load
- Root cause | Missing asset types fixed through change control | through change control

## 08 Test PPM against the contract
BAR: Test PPM against contract
NARRATION:
Loaded data can be correct and still produce the wrong workload. So after each rehearsal the team runs a PPM generation test for the first month of the contract, and compares the result with the contract's service schedule, line by line.

Two problems surface.

First, refrigeration checks are missing for twelve food stores. The assets are there, but the refrigeration schedules were attached to a store format code that those twelve stores did not carry. The fix is a mapping rule, not twelve manual edits, so it survives the next rehearsal.

Second, quarterly tasks are bunched into the first week. Every schedule started on the contract start date, so three months of quarterly work would land on engineers in five days, and then nothing for weeks. The fix is to spread the start dates across the quarter, by region and by trade, so the workload is level.
QUESTION: Who should sign off that test?
The operations lead who will run the contract, not the migration team. They know what a normal week looks like. Both problems are fixed before go-live, and the test is repeated to prove it.
SCREEN: check
HEADING: PPM generation test
- Compare | First month against the contract's service schedule | compares the result with the contract
- Gap found | Refrigeration checks missing in twelve food stores | refrigeration checks are missing
- Bunching | Quarterly tasks spread across the quarter | spread the start dates
- Sign-off | Operations lead, not the migration team | The operations lead

## 09 Go-live weekend
BAR: Week 12: go-live
NARRATION:
Week twelve is go-live. The final load runs over a weekend, against a written cut-over plan with a named owner on every line and a decision deadline after which the team would fall back rather than keep fixing.

The plan follows the rehearsed order: reference lists, sites, assets, task content, schedules. After each stage, the reconciliation counts are checked against the rehearsal before the next stage starts. On Sunday afternoon, the go or no-go decision is taken with the final reconciliation report on the table.

On Monday morning, each regional manager receives a list of their own sites and confirms that the statutory assets are there and that the first week's PPM looks right. Engineers receive their first jobs on mobile devices.

Because this is a new contract rather than a replacement system, there is no old system to freeze. But there is still a gap to manage: reactive calls raised during the weekend are logged on a simple shared list with a named owner, and entered on Monday morning.
SCREEN: flow
HEADING: Go-live weekend
- Final load | Rehearsed order, counts checked after each stage | The final load runs over a weekend
- Go or no-go | Decision with the reconciliation report | go or no-go decision
- Monday checks | Regional managers confirm their own sites | each regional manager receives
- Weekend calls | Logged on a shared list, entered Monday | a simple shared list

## 10 The first ninety days
BAR: The first 90 days
NARRATION:
Go-live is the start of the register's life, not the end of the project. For the first ninety days three things run in parallel.

Engineers verify assets on their first visits, capturing additions and removals at the point of work.

A weekly exception report lists three things: assets with no schedule, schedules on inactive assets, and sites with no statutory assets. Each exception has an owner and a target week.

And historical certificates are attached site by site, named to a convention such as Fire Alarm Service Certificate, DEMO Store 0142, October 2026.

Here is the illustrative outcome. On day one, all three hundred sites have verified statutory assets, and thirty have a fully verified register: the survey sample. By day ninety, two hundred and ten sites are fully verified. Open register exceptions fall from one thousand nine hundred to two hundred and sixty. And statutory PPM completed on time reaches ninety-three per cent.

Again, these figures are synthetic, chosen to show the direction of travel. They are not a benchmark, and your own numbers will depend on the estate and the inheritance.
SCREEN: window
HEADING: Day 1 to day 90 (illustrative)
- Verified registers | 30 sites on day one, 210 by day ninety | two hundred and ten sites
- Exceptions | 1,900 open falling to 260 | Open register exceptions fall
- Statutory PPM | 93% completed on time by day ninety | ninety-three per cent
- Weekly report | No schedule, inactive assets, no statutory assets | weekly exception report

## 11 Six lessons and close
BAR: Six lessons
NARRATION:
Six lessons travel well from this synthetic case to real projects.

One, clean the site list first, because everything hangs off it. Two, map the head of the distribution and survey the tail; do not guess at thousands of rare descriptions. Three, prioritise statutory and critical assets, because day-one compliance matters more than day-one completeness. Four, rehearse twice, since the first rehearsal always finds configuration gaps. Five, test PPM generation against the contract, because correct data can still produce the wrong workload. And six, set expectations honestly, sharing the estimated accuracy of inherited data with the client early.

Three questions to take to your own project. Which asset groups would you insist on surveying before day one? How would you agree with a client what accurate enough means for an inherited register? And what would your weekly exception report contain?

The article on the topic page at scaitechs.com has the full detail, including the reconciliation tables.

This video is general information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures are synthetic. MRI Evolution is a product of MRI Software, and SCAITECHS LTD is independent of it.
SCREEN: check
HEADING: Six lessons
- Site list first | Everything else hangs off it | clean the site list first
- Head and tail | Map common descriptions, survey the rare ones | survey the tail
- Compliance first | Statutory and critical assets before completeness | prioritise statutory and critical assets
- Prove it | Rehearse twice, test PPM against the contract | rehearse twice

## SHORT
HOOK: Three hundred sites, forty-one thousand spreadsheet rows, twelve weeks.
NARRATION:
Three hundred sites. Forty-one thousand rows of inherited spreadsheets. Twelve weeks until the contract starts. This is a synthetic case study, and here is how the asset register gets into MRI Evolution in time.

Start with the site list. It arrives with three hundred and twelve rows, including duplicates and closed stores. Clean it to exactly three hundred, give every site one agreed name and code, and map every variant name in the asset files to it. Everything else hangs off the site list.

Next, classification. There are about two thousand seven hundred distinct free-text descriptions. The top three hundred cover about eighty-five per cent of rows, so map those in workshops with engineering leads. Use keyword rules for the next tranche. And send the long tail to site surveys instead of guessing.

You cannot survey three hundred sites in a month, so prioritise. Statutory and critical assets at every site. A full survey at a sample of thirty sites, to estimate the accuracy of the rest. Everything else verified on the first PPM visit.

Then rehearse, twice. The first rehearsal finds missing asset types in the target configuration. By the second, rejections fall below a tenth of one per cent, and every row is reconciled: extracted equals excluded plus loaded plus rejected.

Finally, test the first month of PPM against the contract, and have the operations lead sign it off. In this case it exposes missing refrigeration checks in twelve food stores, caused by one mapping rule, and quarterly tasks bunched into week one, because every schedule started on the contract start date. Both are fixed before go-live, and the test is repeated to prove it.

After go-live, a weekly exception report keeps the register honest: assets with no schedule, schedules on inactive assets, and sites with no statutory assets.

The lesson? Day-one compliance matters more than day-one completeness, and honest accuracy estimates beat optimistic ones. All names and figures are synthetic. The full episode follows the project week by week.
SCREEN: flow
HEADING: Twelve weeks to go-live
- Site list | 312 rows cleaned to exactly 300 | Start with the site list
- Classify | Map the head, rules, survey the tail | send the long tail to site surveys
- Rehearse | Twice, with counts that balance | Then rehearse, twice
- Test PPM | First month against the contract | test the first month of PPM

## REEL
HOOK: Your asset data can be correct and still give engineers the wrong week.
NARRATION:
Your asset data can be perfectly loaded and still produce the wrong workload. In this synthetic case, a provider loads three hundred retail sites into MRI Evolution. Every count reconciles. Then it generates the first month of PPM and compares it with the contract.

Two problems appear. Refrigeration checks are missing for twelve food stores, because of one mapping rule. And every quarterly task lands in the first week, because every schedule started on the contract start date.

The fixes: correct the rule, and spread start dates across the quarter. So before go-live, test PPM generation against the contract, and have the operations lead sign it off.
SCREEN: check
HEADING: Test PPM before go-live
- Missing checks | Refrigeration absent in twelve food stores | Refrigeration checks are missing
- Bunching | Quarterly tasks spread across the quarter | spread start dates across the quarter
- Sign-off | Operations lead approves the test | have the operations lead sign it off

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
MRI Evolution | M R I Evolution
MRI Software | M R I Software
PPM | P P M
PDF | P D F
VRF | V R F
ZZ9 9ZZ | zed zed nine, nine zed zed
DEMO | demo

## CHANGES
- New v2.0 from scenario article v1.1 (C_SCN02); supersedes the v1.3 factory text, as no v2 script existed in Drive.
- Rewritten in R01 format: 11 chapters, 4 QUESTION lines, SCREEN blocks with verbatim anchors, SHORT and REEL.
- Added: site-name lookup table step, survey sample design, and root causes for both PPM test failures.
- Added: explicit reconciliation arithmetic (41,000 = 9,800 + 30,950 + 250), labelled as the first rehearsal.
- Added: go-live weekend detail (decision deadline, per-stage count checks, weekend reactive call log) and operations-lead sign-off.
- Kept all figures from scenario v1.1; organisations remain fictional (DEMO FM Services, DEMO Retail Group); mobile verification capability marked "confirm for your release".
