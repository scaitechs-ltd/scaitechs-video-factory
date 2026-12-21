---
clearance: public
title: NT24 long-video script v1.0 (NT24 is a provisional working number)
episode: NT24 (provisional)
version: v1.0
supersedes: none (new topic)
source_article: NT24_Contract_Mobilisation_First_90_Days_Article_v1.0.md | 1XLztPoPvZbe175OjTPYcfEnfVqotCUMb (sections 1 to 13)
area: "Area 1: CAFM / EAM"
presenter: Ada (AI-generated presenter)
challenger: [FRENCH CHALLENGER] placeholder (questions are read by the narrator; a question card is shown)
author: Flavio Negri
date: 2026-12-20
review: "R01 format, written only from the article v1.0. Generic method only: please check that no wording reads as a real contract, client, sector engagement, site or date; the UK GDPR controller-processor contract summary against the ICO page cited in the article; the empty-string note for ORACLE, DB2 and SQL SERVER in chapter 06. All organisations, portfolios and figures are synthetic."
---
# Contract Mobilisation and Data Gathering for CAFM and EAM: The First 90 Days

WORDS: 2015

## 01 From award to steady state
BAR: From award to steady state
NARRATION:
A contract has been awarded. A service provider, or an in-house team taking work back, must deliver maintenance and facilities services from a fixed service commencement date, with a CAFM or EAM system that knows the assets, the locations, the planned maintenance, the people and the suppliers. The time between award and full steady state is usually about ninety days, sometimes less.

This video is a practical plan for those ninety days, with data gathering at its centre. It is deliberately generic, and it does not describe any real contract, organisation or date. We count days from contract award as Day 0, and we show service commencement as Day 30, which is common but not universal, so adjust every number to your own contract.

It complements three other Academy topics: From First Meetings to Feasibility, Gathering Maximo Master Data and Metadata, and The Mobilisation Toolkit.
SCREEN: flow
HEADING: Where this plan sits
- Before award | First meetings, discovery and feasibility | From First Meetings to Feasibility
- Day 0 | Contract award starts the count | contract award as Day 0
- Day 30 | Service commencement, adjusted to your contract | service commencement as Day 30
- About Day 90 | Full steady state | usually about ninety days

## 02 Why the first ninety days matter
BAR: Why the first 90 days matter
NARRATION:
Most of the pain in a maintenance contract can be traced back to mobilisation, and three patterns repeat. First, the asset register is accepted as received. The outgoing provider's export is loaded, nobody checks it against the buildings, and for the next three years planned maintenance visits assets that no longer exist and misses ones that do.

Second, planned maintenance is generated before the asset data is trusted. Hundreds of work orders appear in the first week, many for the wrong assets or the wrong frequencies, and engineers stop trusting the system. Third, statutory compliance is assumed rather than evidenced. Certificates for inspections due in the first months are in a box, an email, or the outgoing provider's portal that closes on the last day of their contract.
QUESTION: Are these really software problems?
None of them is a software problem. All three are mobilisation discipline: who asks for which data, by when, how it is checked, and who signs it off before it is used.
SCREEN: cards
HEADING: Three patterns that repeat
- Register as received | Loaded without checking against the buildings | the asset register is accepted as received
- Maintenance too early | Work orders generated before data is trusted | planned maintenance is generated before the asset data is trusted
- Compliance assumed | Certificates missing when inspections fall due | statutory compliance is assumed rather than evidenced

## 03 Four phases, four gates
BAR: Four phases, four gates
NARRATION:
The ninety days fall into four phases, each ending at a gate. Phase 0, from Day 0 to Day 7, is set-up. It ends at Gate A, when data requests are issued and data terms are signed. Phase 1, from Day 8 to Day 30, is gather and baseline, and it ends at Gate B, service commencement readiness. Phase 2, from Day 31 to Day 60, is verify and correct, and it ends at Gate C, when the asset register baseline is signed. Phase 3, from Day 61 to Day 90, is stabilise and hand over, and it ends at Gate D, when mobilisation is closed.

The important idea is the minimum viable configuration for commencement. On Day 30 you need enough in the system to take calls, raise reactive work, track statutory inspections that fall due, and record what engineers do. You do not need the perfect asset hierarchy. Trying to load everything perfectly before commencement is the most common reason mobilisations slip.
SCREEN: flow
HEADING: The ninety days
- Gate A | Requests issued, data terms signed | It ends at Gate A
- Gate B | Ready for service commencement | service commencement readiness
- Gate C | Asset register baseline signed | the asset register baseline is signed
- Gate D | Mobilisation closed | when mobilisation is closed

## 04 Set-up: roles and data terms
BAR: Set-up: roles and data terms
NARRATION:
Phase 0 starts with governance. By Day 3, name seven roles in writing: the mobilisation lead, who owns the plan, the gates and the RAID log of risks, assumptions, issues and dependencies; the client contract manager; the data lead; the system lead; the compliance lead; the operations lead; and the outgoing provider contact. Then hold a short weekly mobilisation board from Week 1 to Week 13, with one page of status.

Before any data moves, the data terms must be clear, because asset data usually contains some personal data, such as occupants in room schedules, contact names and engineer names on history records. In the UK, the Information Commissioner's Office lists what a controller-processor contract must cover, including documented instructions, confidentiality, security measures, sub-processors, deletion or return at the end, and audits. This is not legal advice, so check the position with the data protection officers involved.

Two more habits save time. Ask for the minimum data needed for each purpose, and request accounts, VPN access, building passes and system roles on Day 1, because they often take longer than the whole of Phase 0.
SCREEN: check
HEADING: Phase 0, Days 0 to 7
- Seven roles | Named in writing by Day 3 | name seven roles in writing
- Data terms | Agreed before any data moves | Before any data moves, the data terms must be clear
- Minimum data | Only what each purpose needs | Ask for the minimum data needed for each purpose
- Access on Day 1 | Accounts, VPN, passes and roles | request accounts, VPN access, building passes and system roles on Day 1

## 05 The data request list
BAR: The data request list
NARRATION:
Issue one structured data request per data area, each with an owner on the receiving side, a format, a due date and a definition of complete. The standard list has fourteen areas: locations, the asset register, asset classification and attributes, planned maintenance schedules, the statutory inspection register, open work orders, work order history, contract scope and service levels, people, the supply chain, spare parts, documents, access and site rules, and existing integrations.

The request must be specific. Ask for the asset register, and you will get whatever is easiest to export. Ask for one row per maintainable asset, with eighteen named columns, in your template, by Day 10, including assets decommissioned in the last twelve months marked as such, and you will get something you can profile.

Two rules make the list work. The compliance register for items due in the first ninety days comes before everything else, due on Day 7, because that is the risk that cannot wait. And open work orders are requested twice: once on Day 28 for rehearsal, and once for real at handover.
SCREEN: cards
HEADING: Fourteen data areas, two rules
- Specific requests | Columns, template, due date, definition of complete | The request must be specific
- Compliance first | Items due in ninety days, by Day 7 | comes before everything else
- Open work twice | Once to rehearse, once for real | open work orders are requested twice

## 06 Profile on arrival
BAR: Profile on arrival
NARRATION:
Do not load a file because it arrived. Load it into a staging area first and profile it. A staging area is simply a set of tables, in any database you have, that hold the data exactly as received, with a load timestamp and a source file name.

The profiling questions are always the same. How many rows are there, and how many are complete for each mandatory column? How many duplicate references, and how many orphans, meaning assets pointing at locations that do not exist? How many values fall outside the agreed lists, such as asset classes? And how many statutory inspections are due in the next ninety days? Simple read-only queries answer each one, and they run on DB2, ORACLE and SQL SERVER with only the date arithmetic changing.

One detail matters when you count missing values. On ORACLE, an empty string is stored as NULL, so testing for an empty string is redundant but harmless. On DB2 and SQL SERVER, empty strings and NULLs are different, and both must be counted. Run the same queries on every new version of a file, and keep the results, because the trend is your best evidence that quality is improving.
SCREEN: code2
HEADING: Five profiling questions
- Completeness | Mandatory columns counted for NULL and empty | complete for each mandatory column
- Duplicates and orphans | Repeated references and unknown locations | How many duplicate references
- Empty strings | ORACLE stores them as NULL; DB2 and SQL SERVER do not | an empty string is stored as NULL
- Keep the trend | Same queries on every file version | keep the results

## 07 The gate and the Day 30 minimum
BAR: The gate and Day 30 minimum
NARRATION:
For each data area, agree a simple quality gate before loading into the live system. As an example, for the Day 30 load: mandatory columns at least ninety-five per cent complete, no unexplained duplicates, orphans under two per cent and each one listed, values outside the agreed lists mapped or listed, and every statutory item due in ninety days backed by last-done evidence. For the Day 60 baseline the thresholds tighten. Set your own numbers, but the statutory line is the only one that should never be relaxed.

The minimum viable configuration for Day 30 is then clear. Load sites, buildings and floors, plus spaces where the help desk needs them. Load every asset with statutory inspections, every critical asset and every asset with open work, but not yet the full register. Load the statutory and mandatory schedules due in the first ninety days, the priorities and response times, all engineers and subcontractors, and all open work at handover. Missing integrations get documented manual workarounds.
SCREEN: check
HEADING: Ready for Day 30
- Quality gate | Thresholds agreed per data area before loading | agree a simple quality gate
- Never relaxed | Statutory items need last-done evidence | the statutory line is the only one that should never be relaxed
- Minimum assets | Statutory, critical and open-work assets first | every asset with statutory inspections
- Workarounds | Manual steps for missing integrations, documented | documented manual workarounds

## 08 Gate B and the open work handover
BAR: Gate B and open work
NARRATION:
Rehearse the open work load on Day 28 with a test extract. Then load the real extract after the outgoing provider stops raising work on the last day of their service. Reconcile by count and by reference: every open work order in the outgoing list is either loaded, closed by agreement, or listed as an exception, and the reconciliation is published to the client on Day 31.

Gate B is a short meeting on Day 27 or 28 with a yes or no decision, based on evidence. Can the help desk log a call against every building, with the right priorities and clocks? Are all statutory items due in the first ninety days in the system, with last-done evidence? Can every engineer and subcontractor receive work? Has the open work load been rehearsed? Are the manual workarounds documented and staffed?
QUESTION: What if one of those answers is no on Day 28?
Then the gate records a contingency, such as a temporary spreadsheet for one building, owned by a named person, with a removal date. A no with a plan is still a decision.
SCREEN: check
HEADING: Gate B, Day 27 or 28
- Rehearse on Day 28 | Test extract before the real handover | Rehearse the open work load on Day 28
- Reconcile by reference | Loaded, closed by agreement, or an exception | Reconcile by count and by reference
- Contingency | Named owner and a removal date | owned by a named person, with a removal date

## 09 Verify and correct
BAR: Verify and correct
NARRATION:
Phase 2 runs from Day 31 to Day 60. The received asset register describes what someone believed was there, and a verification survey checks what is actually there. Plan surveys building by building, prioritised by risk, so buildings with critical plant and statutory items come first and low-risk offices last. Surveys produce a delta file that goes through the same staging, profiling and gate as any other file.

From Day 45, extend planned maintenance from the statutory minimum to the full schedule, but only for buildings whose survey is complete. Check frequencies against the contract, and if a licensed task library is used, make sure the licence covers the new provider. Avoid the first Monday spike: if every schedule starts on the same date, hundreds of work orders appear on one day, so stagger the start dates.

On Day 60, the client signs the asset register for surveyed buildings as the baseline. That signature is the reference for every later discussion about scope, cost and compliance.
SCREEN: flow
HEADING: Phase 2, Days 31 to 60
- Survey by risk | Critical plant and statutory items first | prioritised by risk
- Same gate | Survey deltas go through staging and profiling | the same staging, profiling and gate
- Stagger schedules | Avoid hundreds of work orders on one day | stagger the start dates
- Gate C | Client signs the baseline register | the client signs the asset register

## 10 Stabilise and hand over
BAR: Stabilise and hand over
NARRATION:
Phase 3 runs from Day 61 to Day 90, and it needs a clear idea of stable. Example targets by Day 90 are statutory inspections completed on time at one hundred per cent, planned maintenance generated from the baseline register for all surveyed buildings, reactive work within the agreed response times, more than ninety per cent of calls logged against an asset or location rather than a general entry, and the monthly contract report produced from the system without manual rework.

Then close mobilisation formally at Gate D. Hand the steady-state contract team the RAID log with every open item, the data quality history, the baseline register, the list of manual workarounds, the integration plan and a short lessons note. Run the lessons session while people still remember what took longest, which data arrived late and which assumptions were wrong.

Two weeks carry most of the risk: Week 2, when compliance gaps first become visible, and Week 4, when the commencement decision is taken. Put your most experienced people there.
SCREEN: cards
HEADING: Phase 3, Days 61 to 90
- What stable means | Compliance on time, reports from the system | statutory inspections completed on time
- Gate D | Formal close and handover pack | close mobilisation formally at Gate D
- Risk weeks | Week 2 and Week 4 need your best people | Put your most experienced people there

## 11 A synthetic mobilisation
BAR: A synthetic mobilisation
NARRATION:
Here is a synthetic example. Westerley Facilities Partners, an invented provider, is mobilising a service for an invented portfolio of 46 buildings, starting on Day 30. The asset register arrives on Day 9 with 11,480 rows. First profiling finds 88 per cent completeness, 212 duplicate rows, 640 orphan assets, and 1,134 statutory items due in ninety days, of which 61 have no last-done evidence.

Those 61 go straight to the mobilisation board as the top risk. The client compliance team finds certificates for 44, and the remaining 17 are inspected early, as a precaution. Version three of the register, on Day 24, passes the gate at 96 per cent completeness.

Surveys confirm 79 per cent of assets as recorded, correct 13 per cent, cannot find three per cent and find five per cent unrecorded. By Day 90 statutory compliance is one hundred per cent, and Gate D closes with 14 open exceptions, each with an owner.
SCREEN: cards
HEADING: Westerley, an invented mobilisation
- First profile | 88 per cent complete, 640 orphans | 88 per cent completeness
- Top risk | 61 statutory items without evidence | 61 have no last-done evidence
- Day 90 | Full compliance, 14 owned exceptions | 14 open exceptions, each with an owner

## 12 Close
BAR: Close
NARRATION:
To sum up, plan the ninety days as four phases with four gates: set-up, gather, verify and stabilise. Put statutory and mandatory compliance first, with evidence, before any other data. Profile every file in staging before it reaches the live system, and keep the results. Go live on Day 30 with a minimum viable configuration, not a perfect one. Verify assets on site before you switch on the full planned maintenance schedule. And get the baseline register signed, then close mobilisation formally.

The full article on the topic page at scaitechs.com has the data request list, the profiling queries, the week-by-week plan and the checklist.

The presenter and voice in this video are AI-generated. This is a generic method and general information only, not legal or contractual advice, and every organisation and figure in it is synthetic.
SCREEN: cards
HEADING: Three things to remember
- Compliance first | Evidence before any other data | Put statutory and mandatory compliance first
- Minimum for Day 30 | Viable, not perfect | minimum viable configuration, not a perfect one
- Sign and close | Baseline signed, mobilisation closed | get the baseline register signed

## SHORT
HOOK: Most contract pain starts in the first ninety days.
NARRATION:
When a maintenance or facilities contract is awarded, the CAFM or EAM system has about ninety days to get from nothing to steady state, and the first thirty of them end at service commencement. Most of the pain in a contract traces back to this window: an asset register accepted as received, planned maintenance generated before the data is trusted, and statutory compliance assumed rather than evidenced.

So plan it as four phases with four gates. Set-up runs to Day 7, with seven roles named, data terms agreed before any data moves, and access requested on Day 1. Gather and baseline runs to Day 30, verify and correct to Day 60, and stabilise and hand over to Day 90.

Make every data request specific: columns, template, due date and a definition of complete. Ask for the statutory inspection register first, because anything due in the first ninety days must not be missed. Load every file into staging and profile it before it touches the live system: completeness, duplicates, orphans and values outside the agreed lists.

On Day 30, go live with a minimum viable configuration, not a perfect one: every building, every asset with statutory, critical or open work, and the statutory schedules due in the first ninety days. Rehearse the open work load on Day 28, then reconcile the real one by reference, so every open job is loaded, closed by agreement or listed as an exception.

After commencement, survey buildings by risk, switch on the full planned maintenance schedule building by building with staggered start dates, and get the baseline register signed on Day 60. Then close mobilisation formally at Gate D on Day 90, with a handover pack and a lessons session. The full article on the topic page at scaitechs.com has the plan and the checklist. This is a generic method, and every example is synthetic.
SCREEN: flow
HEADING: The first ninety days
- Compliance first | Statutory register before any other data | Ask for the statutory inspection register first
- Profile in staging | Before anything touches the live system | profile it before it touches the live system
- Day 30 | Minimum viable, not perfect | a minimum viable configuration, not a perfect one

## REEL
HOOK: Do not load a file just because it arrived.
NARRATION:
Mobilising a new maintenance contract? You have about ninety days to reach steady state. Ask for the statutory inspection register first, because anything due in the first ninety days must not be missed. Load every file into staging and profile it before it touches the live system, and keep the results. Go live on Day 30 with a minimum viable configuration, not a perfect one. Then survey by risk and get the baseline register signed on Day 60. The full plan is on the topic page at scaitechs.com, and every example is synthetic.
SCREEN: check
HEADING: Ninety days, in order
- First | Statutory inspection register | Ask for the statutory inspection register first
- Day 30 | Minimum viable configuration | Go live on Day 30

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
scaitechs.com | Sky Tecks dot com
CAFM | caff-em
EAM | E A M
RAID | raid
VPN | V P N
DB2 | D B two
ORACLE | or-uh-kul
SQL SERVER | sequel server
NULL | null
UK GDPR | U K G D P R
Day 0 | day zero
Phase 0 | phase zero

## CHANGES
- v1.0 (20 Dec 2026): first R01 script for this topic, written only from the article v1.0. Generic method; no real contract, organisation, sector engagement, site or date. Other Academy topics named by title only. The topic number is provisional and does not appear in any public text.
