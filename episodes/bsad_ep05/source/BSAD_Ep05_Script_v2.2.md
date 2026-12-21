---
clearance: public
title: BSAD_Ep05 long-video script v2.2
episode: BSAD_Ep05
source_article: BSAD_Ep05_Article_v2.0 (Keeping Asset Data Accurate Through Migrations and Business as Usual)
author: Flavio Negri
review: R12 rebuild in R01 format from the canonical topic-folder v2.0 (not the worker B copy); numbered lists checked for consecutive numbering. Gemini, check the regulatory lines (as at December 2026, England), product feature lines and that every example is synthetic.
version: v2.2
supersedes: BSAD_Ep05_Script_v2.1.md | 1IBhD2_6p4hGt5-Ym8odPrjAAZ6OetbPg
date: 2026-12-21
changes_p2: "spoken episode number removed (episode five) - house rule, no episode numbers in public content | Go-Live capitalised where used as a noun"
---
# Keeping Asset Data Accurate Through Migrations and Business as Usual in IBM Maximo, Maximo Application Suite and MRI Evolution

WORDS: 1772

## 01 Two ways data goes wrong
BAR: Two ways data goes wrong
NARRATION:
I'm Ada, an AI-generated presenter, and you are watching Building Safety and Asset Data. Asset registers rarely fail in one dramatic moment. They fail in two quite different ways, and most organisations only guard against one of them.

The first way is sudden. A migration, an upgrade or a contract mobilisation moves thousands of records in a weekend, and the errors arrive all at once: duplicates, orphans and lost history. The second way is slow. An engineer replaces a pump and the register is not updated. A unit is removed and nobody closes the record. Year by year, the register drifts away from the building it describes, and nobody notices until a survey or an incident exposes it.

Migrations get a project team and a cutover checklist, but often nobody is left to look after the data afterwards. Business as usual teams can be diligent, but when a migration arrives with a fixed date, the data work gets squeezed into the last few weeks before Go-Live.
QUESTION: So which of the two problems should we fix first?
Fix both of them, with the same tools, and that is the point of this episode. The checks that prove a migration are the same checks that keep the register honest afterwards.
SCREEN: code2
HEADING: Sudden versus slow
- Sudden | Migration, upgrade or mobilisation in a weekend | The first way is sudden
- Slow | Replacements and removals never recorded | The second way is slow
- Missing piece | An owner and a routine afterwards | nobody is left to look after the data

## 02 Why it matters now
BAR: Why it matters now
NARRATION:
In England, building safety reform has raised the stakes. Under the Building Safety Act twenty twenty-two and its regulations, the people responsible for a higher-risk building must keep and share specified information about it, and that information is the golden thread. Government guidance describes a higher-risk building in occupation as at least eighteen metres high, or at least seven storeys, with at least two residential units. During design and construction, hospitals and care homes of that height are included too.

The guidance says the information must be digital, secure, available when needed, usable, a single source of truth, accessible in plain English, and compliant with data protection law. And since the twenty-seventh of January twenty twenty-six, the Building Safety Regulator has been a standalone body, no longer part of the Health and Safety Executive.
QUESTION: But the golden thread doesn't cover all our buildings, does it?
That is correct, because it is a legal duty for in-scope buildings only. But the evidence that a fire door or a damper was inspected usually lives in your CAFM or EAM system. Lose that history in a migration, and you can break the thread without noticing. Always confirm your own duties with your compliance lead.
SCREEN: cards
HEADING: As at December 2026, England
- Golden thread | Keep and share specified information digitally | keep and share specified information
- Scope | 18 m or 7 storeys, two or more homes | at least seven storeys
- Regulator | Standalone since 27 January 2026 | no longer part of the Health and Safety Executive
- Risk | Migration can silently break the thread | break the thread without noticing

## 03 Data is a workstream
BAR: Data is a workstream
NARRATION:
The most common mistake is to treat data as something you load at the end. Data is its own workstream, with design, build, test and acceptance stages, just like the software. It needs a lead, a plan and a place on the risk register from the first week of the project. The stages are easy to list: profile the source, agree the standard, decide on history, cleanse, load, accept, and then a period of hypercare after Go-Live.

Be clear about who decides. The future data owner is accountable for the data standard. The compliance lead signs off history decisions and acceptance for safety-critical assets. The technical team builds and loads the data, but it does not decide what good looks like. Site teams provide the knowledge of what is actually installed. Writing those roles into a simple responsibility grid at the start saves weeks of argument at the end.
SCREEN: flow
HEADING: A workstream, not a task
- Stages | Profile, standard, history, cleanse, load, accept, hypercare | profile the source, agree the standard
- Data owner | Accountable for the standard | accountable for the data standard
- Compliance lead | Signs off history and safety-critical acceptance | signs off history decisions
- Technical team | Builds and loads; does not define good | does not decide what good looks like

## 04 Profile before you map
BAR: Profile before you map
NARRATION:
Before you write a single mapping rule, profile the source. Count records by status, site and class. Measure how many mandatory fields are actually filled. Look for duplicates, and for orphans, such as assets with no location and work orders with no asset. Compare the value lists actually in use with the ones that should be in use. And check for planned maintenance with no last-done date, because those records will generate the wrong first visit in the new system.

Profiling takes days, not weeks, and it changes the conversation. Instead of saying we will migrate the asset register, you can say that there are thirty-eight thousand six hundred assets, nearly three thousand probable duplicates, fourteen hundred with no valid location, and six thousand two hundred unclassified, and then explain what you propose to do with each group. Always profile a staging copy, never production.
QUESTION: And the duplicates, do we just delete them?
You should never delete them straight away, because four identical pumps in one plant room may really exist. A duplicate query gives you a list to review with someone who knows the site, not a list to delete.
SCREEN: window
HEADING: Synthetic profile result
- Volume | 38,600 assets in scope | thirty-eight thousand six hundred assets
- Duplicates | Nearly 3,000 probable, for review | nearly three thousand probable duplicates
- Orphans | 1,400 with no valid location | fourteen hundred with no valid location
- Rule | Profile a staging copy only | Always profile a staging copy

## 05 Standard and history
BAR: Standard and history
NARRATION:
A migration is your best chance to fix the data standard, so agree it with the people who will own the data afterwards. The standard covers classification, mandatory fields by class, naming, hierarchy levels, the condition scale, criticality, the status model and granularity, such as one record per fire door, never one record for all the doors on a floor.

When upgrading from IBM Maximo 7.6.1.2 to Maximo Application Suite 9.2, the core objects carry across, which makes it tempting to lift and shift everything. Resist that for the standard. An upgrade is a good moment to retire unused classes and statuses, as long as the changes are planned and tested. Between different products, map at field level and keep the source key on every target record, so anything can be traced back.

Then decide what happens to history: full history, a recent window, safety-critical history only, or a read-only archive. The most common practical answer is a combination. Carry the last-done dates so planned maintenance works on day one, and archive the rest where it can be searched. For higher-risk buildings, take that decision deliberately, write it down and get the compliance lead's agreement. And do not forget audit history, because who changed what, and when, deserves the same decision.
SCREEN: cards
HEADING: Decide the standard and the history
- Standard | Classes, fields, hierarchy, statuses, granularity | one record per fire door
- Upgrade | Retire unused classes; do not lift and shift | retire unused classes and statuses
- Source key | Kept on every target record | keep the source key on every target record
- History | Last-done dates migrated, the rest archived | Carry the last-done dates

## 06 Reconcile and accept
BAR: Reconcile and accept
NARRATION:
Every trial load ends with a reconciliation, and every reconciliation must be repeatable. Think of the reconciliation in three layers. The first layer is counts: extracted, transformed, rejected and loaded, by object, site and status. The second layer is sums and keys: totals of numeric fields, and a key-by-key comparison in both directions. The third layer is business checks that a manager would recognise. Every in-scope block has its fire doors. Every statutory task has a next due date. Every open work order points to an active asset.

Write the balance as one line: extracted in scope equals loaded plus rejected plus excluded. Store it for every trial load, and check it with one query, where an empty result is the only acceptable answer. Rejected records go back to a named owner, with a reason, and the list should shrink every time.
QUESTION: Who decides when it's good enough to go live?
You decide, before the first trial load. Agree measurable thresholds and sign them, such as every safety-critical asset with a valid location, no duplicate serial numbers, and no unexplained differences in the ledger. Then nobody argues about good enough at two in the morning on cutover weekend.

Then plan the first ninety days. Run daily checks for two weeks, then twice a week, then weekly, with a formal handover to the business as usual data owner at day ninety.
SCREEN: check
HEADING: Three layers and a threshold
- Counts | Extracted, transformed, rejected, loaded | The first layer is counts
- Sums and keys | Totals and key comparison both ways | a key-by-key comparison in both directions
- Business checks | Fire doors, due dates, active assets | Every in-scope block has its fire doors
- Thresholds | Agreed and signed before the first load | Agree measurable thresholds and sign them

## 07 Stop bad data at the door
BAR: Stop bad data at the door
NARRATION:
Now to the slow problem. Every bad record you stop at entry is one you never have to find later. Standard product features help here. In IBM Maximo 7.6.1.2 and Maximo Application Suite, required fields, domains, classifications with attributes and status rules can be configured without custom code, and eAudit records who changed which field and when. In MRI Evolution, mandatory fields, controlled lists and asset types with data fields do the same job. Confirm the exact options for your release.

But use them with restraint. Put twenty mandatory fields on a job card, and engineers will type whatever lets them close the job, which gives you junk data that looks complete. Make a field mandatory only if somebody actually uses it, and tell people why it matters.
QUESTION: So does a short briefing matter as much as the configuration?
It often matters more, because people fill in fields properly when they understand who relies on them. Ten minutes explaining that a damper's compartment reference is what the fire engineer searches by will do more than another red asterisk.
SCREEN: code2
HEADING: Entry rules in both products
- IBM Maximo | Required fields, domains, classifications, eAudit | required fields, domains, classifications
- MRI Evolution | Mandatory fields, controlled lists, data fields | mandatory fields, controlled lists
- Restraint | Too many mandatory fields means junk | Make a field mandatory only if somebody

## 08 Let the work update the register
BAR: Let work update the register
NARRATION:
The most reliable source of asset changes is the work itself. When an engineer replaces a pump, removes a redundant unit or finds an asset that is not on the register, the job should capture it in a structured form, and a defined process should update the register. In IBM Maximo, the move and modify functions keep the history of where an asset has been. In any product, the principle is the same: the register changes because the work changed it, and the change can be traced.

Then measure it every month. Run the same desk checks and publish the scores by site and asset class. But remember that desk checks prove a record is complete, while only a site visit proves it is true. A rolling sample survey, with every safety-critical asset in higher-risk buildings checked each year, gives you a defensible accuracy figure.

In a synthetic example, a heritage trust finished a clean migration and stopped measuring. Two years later, a sample survey found that fourteen per cent of plant in two buildings had been replaced without a register update. The fix was not another clean-up. It was a monthly routine and a named owner. So name a register owner and class owners, and give them the scores, the authority to change the standard, and thirty minutes a month.
SCREEN: cards
HEADING: Changes captured by the work
- Work-driven | Replace, remove, find: captured on the job | the job should capture it
- Measure | Desk checks monthly, site samples yearly | only a site visit proves it is true
- Heritage trust | Fourteen per cent replaced, unrecorded | fourteen per cent of plant
- Ownership | Scores, authority and thirty minutes a month | thirty minutes a month

## 09 Where it all meets, and close
BAR: Where it all meets
NARRATION:
Here is where the two problems meet. The best migrations leave behind more than clean data. They leave the profiling queries, the reconciliation ledger, the business checks and the thresholds, and every one of them can run each month afterwards. The profiling queries become monthly checks. The ledger becomes the interface reconciliation. The business checks become a safety-critical exception report. And the thresholds become scorecard targets.

So treat data as a workstream with an owner. Reconcile every load at three layers, against thresholds agreed in advance. And keep the checks running after Go-Live. The article on the topic page at scaitechs.com has the full detail, including the profiling checklist, the decision record and the acceptance table. Next in the series is a worked example on building golden thread data for twelve high-rise blocks.

Thank you for watching this episode. The presenter and voice are AI-generated. This video is general information only, not professional or legal advice, as at December twenty twenty-six. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice, and all companies, people, sites and figures are synthetic.
SCREEN: cards
HEADING: Built once, reused monthly
- Profiling queries | Become monthly checks | The profiling queries become monthly checks
- Ledger | Becomes interface reconciliation | The ledger becomes the interface reconciliation
- Thresholds | Become scorecard targets | the thresholds become scorecard targets

## SHORT
HOOK: Asset registers fail in two ways, and most teams guard against one.
NARRATION:
Asset registers rarely fail in one dramatic moment. They fail in two quite different ways, and most organisations only guard against one of them. The first is sudden: a migration, upgrade or mobilisation moves thousands of records in a weekend, and duplicates, orphans and lost history arrive all at once. The second is slow: a pump is replaced, a unit is removed, and nobody updates the register. Year by year, it drifts away from the building.

The good news is that the same tools fix both. Start by profiling the source before you write any mapping rule. In a synthetic example, profiling turned we will migrate the register into a precise statement: thirty-eight thousand six hundred assets, nearly three thousand probable duplicates, and fourteen hundred with no valid location. Do not delete the duplicates straight away, because four identical pumps in one plant room may really exist.

Then reconcile every trial load at three layers: counts, sums and keys, and business checks a manager would recognise, such as every in-scope block having its fire doors. Agree measurable thresholds and sign them before the first load, such as every safety-critical asset having a valid location and no duplicate serial numbers, so nobody argues about good enough at two in the morning on cutover weekend.

And then keep those checks running. The profiling queries become monthly checks, the reconciliation becomes a routine, and the thresholds become scorecard targets. Changes are captured by the work itself, so a replaced pump updates the register when the job closes. A synthetic heritage trust stopped measuring after a clean migration, and two years later found fourteen per cent of plant had been replaced without a register update.

The article on the topic page at scaitechs.com has the full detail. This is general information, not legal advice, and every example is synthetic.
SCREEN: flow
HEADING: One toolkit, two problems
- Profile | Know the numbers before mapping | Start by profiling the source
- Reconcile | Three layers, signed thresholds | reconcile every trial load at three layers
- Keep running | Checks become a monthly routine | keep those checks running

## REEL
HOOK: A clean migration, then fourteen per cent of the plant goes missing.
NARRATION:
A synthetic heritage trust finished a clean migration of its asset register, celebrated, and stopped measuring. Two years later, a sample survey found that fourteen per cent of the plant in two buildings had been replaced without anyone updating the register. The fix was not another clean-up project. It was a monthly routine and a named owner with thirty minutes a month, reusing the same profiling and reconciliation checks the migration had already built. The full article is on the topic page at scaitechs.com, and this is general information, not legal advice.
SCREEN: cards
HEADING: Drift after Go-Live
- The drift | Fourteen per cent replaced, unrecorded | fourteen per cent of the plant
- The fix | A monthly routine and a named owner | a monthly routine and a named owner

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
CAFM | CAF M
EAM | E A M
MRI Evolution | M R I Evolution
IBM Maximo 7.6.1.2 | I B M Maximo seven point six point one point two
Maximo Application Suite 9.2 | Maximo Application Suite nine point two
eAudit | E audit
scaitechs.com | Sky Tecks dot com

## CHANGES
- R12: canonical topic-folder text 13eo5NfJdG76k1LmiSXdZCMm3mg6TNZf8 (BSAD Ep05 Asset Data Accuracy/v2); READY copy 1C2AUQx2qMudNDy2nZMqWJs6I9H6VjdgB superseded and not used. The other v2.0 in "v2 alt (worker B)" (1TFp8LjYXYm3up0-zDGdISq3hH6i6q9LE) ignored per R12.
- Step numbering: the skipped "four" (one, two, three, five) is not present in the canonical text; it belongs to the superseded copy. In v2.1 all numbered items run consecutively (chapters 01-09, three reconciliation layers named first, second, third; workstream stages listed in order).
- Converted to R01: nine chapters 01-09, one SCREEN each, challenger lines as QUESTION lines, Ada lines folded into narration.
- Narration lengthened to about 1,900 spoken words from content already in the episode: workstream stages, site-team role and responsibility grid, unclassified count, contents of the data standard, ledger equation, signed thresholds, MRI Evolution data fields, migration-to-BAU reuse table.
- "Never straight away", "Both, with the same tools" and other short replies rewritten as full sentences.
- Series rejection held: the Building Safety Regulator line stays (standalone since 27 January 2026, GOV.UK).
- No Gemini review supplied for Ep05. Full R01 disclaimer at close; website line points to the topic page at scaitechs.com.
