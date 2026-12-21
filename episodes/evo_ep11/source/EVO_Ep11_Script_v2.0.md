---
clearance: public
title: EVO_Ep11 long-video script v2.0
episode: EVO_Ep11
version: v2.0
supersedes: v1.3 factory text (no v2 in Drive)
source_article: C08_Article_Moving_Data_Into_MRI_Evolution_v1.2.md (article v1.2)
author: Flavio Negri
date: 2026-12-20
review: New v2.0 script in R01 format from article v1.2, adding a reconciliation equation, a synthetic worked example, cut-over fallback and a checklist; Gemini to check that no version-specific MRI Evolution import facts are stated beyond the public G-Cloud listing, and that all names are synthetic.
---
# Moving Data Into MRI Evolution From Any Source System

WORDS: 2,020

## 01 Same method, any source
BAR: Same method, any source
NARRATION:
I'm Ada, an AI-generated presenter. Today's question: how do you move data into MRI Evolution when it lives somewhere else? Perhaps it sits in a set of spreadsheets. Perhaps it is in an older CAFM product. Or perhaps it comes from an enterprise asset management platform built for engineering assets rather than buildings.

The tools differ from source to source. The risks do not. Data that looks complete but is not. Structures that do not line up. And a cut-over weekend that runs out of time on Sunday afternoon.

So this episode sets out one platform-neutral method, in eight steps: agree scope, understand the target, profile the source, map and transform, cleanse in the right place, load in dependency order, reconcile, and rehearse the cut-over. We will finish with a synthetic worked example, the common pitfalls and a checklist.

One caution before we start. Import formats, templates and supported routes vary by version, edition and hosting. We stay at the level of method, and wherever a product detail matters, confirm it for your release.
SCREEN: flow
HEADING: Eight steps, any source system
- Scope and target | Decide what moves, then learn the target model | agree scope
- Profile and map | Measure the source, then write business-approved rules | profile the source
- Load and reconcile | Dependency order, three layers of checks | load in dependency order
- Cut-over | Rehearse first, with a fallback agreed | rehearse the cut-over

## 02 Decide what to leave behind
BAR: Scope: what moves
NARRATION:
Step one is deciding what to move and, just as important, what to leave behind. Not everything in a source system deserves a place in the new one. Agree scope with the business early, using three categories.

Must migrate: the location hierarchy, the active asset register, live PPM schedules and their task content, open reactive jobs, the contacts and suppliers needed for live work, and compliance evidence that must stay accessible.

Migrate as history, if feasible: closed jobs for a defined period, often two to five years, so that failure history survives.

Archive, do not migrate: very old history, obsolete assets, and data nobody uses. Keep it in a read-only archive or export, so it can still be found when an auditor asks.
QUESTION: Why not just move everything and sort it out later?
Because rubbish loaded is rubbish reported. Inactive assets and dead schedules clutter the new system, distort compliance figures and generate work nobody needs. Write the scope down, get it signed off by a named business owner, and treat every later addition as a change request.
SCREEN: cards
HEADING: Three scope categories
- Must migrate | Locations, live assets, PPM, open jobs, compliance evidence | Must migrate
- History if feasible | Closed jobs for two to five years | Migrate as history, if feasible
- Archive | Old history and obsolete assets, read-only export | Archive, do not migrate

## 03 Understand the target model
BAR: Know the target model
NARRATION:
Step two: understand how MRI Evolution models the data before you map a single field. Work from MRI Software's documentation for your version and from the configured system itself, because two installations of the same product can be configured very differently.

Ask four questions. How is the location hierarchy structured in this configuration, and how many levels deep does it go? Which asset types and classifications exist, and which fields are mandatory? How are PPM schedules and their task instructions represented? And which reference lists, such as problem types, priorities, trades and statuses, must exist before any transactional data can load?

Then confirm the load routes. MRI Software's public G-Cloud listing, for example, describes CSV and XML import, CSV and Excel export from grids, and documented web services. Which of those you can use, and with which templates, depends on your version, edition and hosting, so agree the route with MRI Software before you design anything.

The output of this step is a target data dictionary: one row per entity you will load, with its mandatory fields, its reference lists, and its position in the load order.
SCREEN: check
HEADING: Target data dictionary
- Hierarchy | Levels and structure in this configuration | location hierarchy structured
- Mandatory fields | Per entity, confirmed in the configured system | which fields are mandatory
- Reference lists | Problem types, priorities, trades, statuses first | problem types, priorities, trades and statuses
- Load route | Agreed with the vendor for your release | agree the route with MRI Software

## 04 Profile the source
BAR: Profile before deciding
NARRATION:
Step three is profiling: measuring the source before deciding anything. For every source entity, record five things. Row counts, overall and by site. Completeness of the key fields, such as location, asset type, description and status. Distinct values in every coded field, with counts. Duplicates, like the same boiler listed twice with two descriptions. And orphans, such as assets pointing at locations that do not exist.

Each kind of source has its own character. Spreadsheets need the most profiling. Expect merged cells, mixed date formats, free-text categories, hidden rows and several versions of the same list. Consolidate into one controlled workbook per entity before going any further.

Legacy CAFM products usually have a reasonable structure but years of accumulated inconsistency: retired codes still in use, closed sites never deactivated, and PPM schedules nobody remembers creating.

Enterprise asset management platforms are usually well structured, but modelled for engineering. Locations and assets often sit in separate hierarchies, planned maintenance lives in job plans and maintenance schedules, and work orders carry the history. The real effort is translating those concepts into a facilities model, especially classifications and hierarchy depth.
SCREEN: cards
HEADING: Five profiling measures
- Counts | Rows overall and by site | Row counts, overall and by site
- Completeness | Location, asset type, description, status populated | Completeness of the key fields
- Duplicates and orphans | Same asset twice; assets without valid locations | And orphans
- Source character | Spreadsheets, legacy CAFM, engineering platforms differ | Each kind of source

## 05 Map and transform
BAR: Map and transform
NARRATION:
Step four: mapping turns source structures into target structures. Keep it in one version-controlled mapping specification that the business can actually read. For every target field, record five columns: the source field or fields, the transformation rule in plain English, the default when the source is blank, the validation rule, and the business owner who approved it.

Typical transformations include standardising names, splitting combined fields, converting dates, mapping source categories to target reference lists, and deriving values such as criticality.
QUESTION: Surely mapping codes is a technical job for the migration team?
Not for reference data. Mapping two hundred legacy problem codes to forty new ones is a business decision, because it changes how jobs are reported, prioritised and paid. So run short workshops with the people who use the codes every day: help desk staff, planners and engineering leads. A code used eleven thousand times deserves a debate; a code used twice rarely does.

And version the specification. When a rule changes between rehearsals, the version number tells everyone which load used which rule.
SCREEN: window
HEADING: One row of the mapping specification
- Source and rule | Source fields plus a plain-English transformation | transformation rule in plain English
- Default and validation | What happens when blank, and how it is checked | the default when the source is blank
- Approver | A named business owner for every rule | business owner who approved it

## 06 Cleanse in the right place
BAR: Where to cleanse
NARRATION:
Step five: for each data quality issue, decide where to fix it. There are three places, and a simple rule for each.

Fix in the source when the source will stay in use for a while and the fix benefits it too.

Fix in staging when the fix is a rule that can be applied consistently, every time you extract. Here are some synthetic examples. "GF", "Ground" and "Level 0" all become "Ground Floor". Postcodes are validated against a pattern, and test records use ZZ postcodes such as ZZ1 1AA. Contact emails that fail a format check are flagged, and test data uses addresses like demo dot contact at example dot invalid.

Fix after load only for small numbers of records that need human judgement, and only with a plan, an owner and a date.

Staging rules matter because of repeatability. A rule held in staging runs identically on every rehearsal and on the final weekend. A fix done by hand has to be remembered, and usually is not.
SCREEN: cards
HEADING: Three places to fix data
- Source | When the old system stays in use | Fix in the source
- Staging | Repeatable rules run on every load | Fix in staging
- After load | Small numbers, human judgement, owner and date | Fix after load only

## 07 Load in dependency order
BAR: Load in dependency order
NARRATION:
Step six: load in the right order, because entities depend on each other. A job cannot point at an asset that does not exist yet, and an asset cannot sit in a location that has not been created. A typical order has nine stages.

One, reference data and lists. Two, the location hierarchy, top level first. Three, suppliers, contacts and teams. Four, the asset register. Five, task content for planned maintenance. Six, PPM schedules. Seven, open reactive and planned jobs. Eight, history, if it is in scope. And nine, documents and attachments.
QUESTION: Can we load some of those in parallel to save time on the weekend?
Sometimes, where there is no dependency between them, for example documents for sites already loaded. But prove it in rehearsal first, and confirm with MRI Software what your release and hosting support for concurrent loads.

Run every stage in a test environment first. Then repeat the whole sequence, with fresh data, in at least one full rehearsal before cut-over. Time each stage. Those timings become the backbone of the cut-over plan, and they tell you honestly whether the weekend is long enough.
SCREEN: flow
HEADING: Typical load order
- Foundations | Reference data, then locations top level first | reference data and lists
- Parties and assets | Suppliers, contacts, teams, then the asset register | the asset register
- Planned work | Task content before PPM schedules | task content for planned maintenance
- Live and history | Open jobs, history, then documents | documents and attachments

## 08 Reconcile in three layers
BAR: Reconcile in three layers
NARRATION:
Step seven: validate and reconcile. Validation proves the load did what you intended, and it works in three layers.

Layer one is counts. Records extracted, excluded by rule, loaded and rejected, by entity and by site. The equation must balance every time: extracted equals excluded plus loaded plus rejected. If one hundred and twenty thousand asset rows are extracted, eighteen thousand are excluded by agreed rules, one hundred and one thousand six hundred load and four hundred are rejected, every record is accounted for. If the sum comes out one short, you stop and find the missing row.

Layer two is rules. Mandatory fields populated, reference values valid, and no orphans: no asset without a location, no schedule without an asset or location.

Layer three is business checks. Site managers and planners look at their own sites in the new system. Do the assets look right? Does next month's PPM match what they expect to do?

Keep every reconciliation report as evidence. It supports go-live sign-off and, months later, when someone asks where a record came from, you have an answer rather than a debate.
SCREEN: check
HEADING: Three layers of reconciliation
- Counts | Extracted equals excluded plus loaded plus rejected | extracted equals excluded plus loaded
- Rules | Mandatory fields, valid references, no orphans | Mandatory fields populated
- Business checks | Site managers review their own sites | look at their own sites

## 09 A synthetic worked example
BAR: A worked example
NARRATION:
Let's put the method to work on a synthetic case. DEMO Campus Services is a fictional provider looking after forty-five buildings for a fictional university, DEMO Northfield University. The outgoing system is a legacy CAFM product, and there are also four spreadsheets of plant that never made it into that system.

Scope comes first: live sites, active assets, statutory and contractual PPM, open jobs, and three years of closed reactive jobs as history. Everything older goes to a read-only archive.

Profiling finds the usual suspects. One hundred and ten problem codes, of which thirty-eight have not been used in two years. Nine buildings closed but still active. And about six per cent of assets in the spreadsheets duplicated in the CAFM product under different descriptions.

The first rehearsal rejects three per cent of asset rows, almost all because two asset types were missing from the target configuration. The second rehearsal rejects under a quarter of one per cent, and every rejected row has a named owner. A PPM generation test for the first month then shows quarterly tasks bunched into the first week, which is fixed by spreading the start dates before go-live.

All names and figures here are synthetic and illustrative, not a benchmark.
SCREEN: cards
HEADING: DEMO Campus Services (fictional)
- Source | Legacy CAFM product plus four plant spreadsheets | legacy CAFM product
- Profiling | Unused codes, closed buildings, cross-source duplicates | Nine buildings closed but still active
- Rehearsals | Rejections fall from three per cent to near zero | The second rehearsal rejects
- PPM test | Quarterly tasks bunched, start dates spread | quarterly tasks bunched into the first week

## 10 Plan the cut-over
BAR: Plan the cut-over
NARRATION:
Step eight: plan the cut-over hour by hour, with a named person against every line. A typical plan has five phases.

Freeze or restrict changes in the source system. Run the final extract, transform, load and validation, using the timings from your rehearsals. Hold a business verification and a formal go or no-go decision, with the reconciliation report on the table. Switch users, mobile devices and integrations. And handle the work logged during the freeze, so that no reactive job is lost between the two systems.
QUESTION: What happens if validation fails at two in the morning on Sunday?
Then you use the fallback you agreed in advance. Always agree one: the conditions that trigger it, who makes the call, and how users return to the source system for a few more days.

Two practical points. Agree a decision deadline, a time after which you fall back rather than keep fixing. And tell help desk staff exactly how to log work during the freeze, on paper or a simple shared list, with a clear owner for entering it afterwards.
SCREEN: flow
HEADING: Cut-over in five phases
- Freeze | Restrict changes in the source system | Freeze or restrict changes
- Final load | Extract, transform, load, validate to rehearsed timings | Run the final extract
- Go or no-go | Business verification with reconciliation evidence | go or no-go decision
- Switch and catch up | Users, devices, integrations, freeze-period work | Switch users, mobile devices and integrations

## 11 Pitfalls, checklist and close
BAR: Pitfalls and checklist
NARRATION:
Five pitfalls come up again and again. Underestimating spreadsheets: they take longer than system-to-system loads. Leaving reference data to the end, where it blocks everything else. No rehearsal: the first full run should never be the live one. Migrating rubbish, which clutters the new system and distorts reports. And no sign-off evidence, which turns every later question into a debate.

So here is the checklist. Scope signed off in three categories. A target data dictionary with the load order. Profiling counts for every entity. A versioned mapping specification with named approvers. Staging rules for every repeatable fix. Two timed rehearsals. Reconciliation reports that balance. And a cut-over plan with a fallback and a decision deadline.

The source system changes the detail; the discipline stays the same. The article on the topic page at scaitechs.com has the full detail, and the next episode follows a three-hundred-site asset register through this method, week by week.

This video is general information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures are synthetic. MRI Evolution is a product of MRI Software, and SCAITECHS LTD is independent of it.
SCREEN: check
HEADING: Migration checklist
- Scope and dictionary | Signed-off scope, target data dictionary, load order | Scope signed off in three categories
- Map and stage | Versioned specification, repeatable staging rules | A versioned mapping specification
- Prove it | Two timed rehearsals, balanced reconciliation | Two timed rehearsals
- Go live safely | Cut-over plan, fallback, decision deadline | a fallback and a decision deadline

## SHORT
HOOK: Moving data into MRI Evolution? The source changes, the method does not.
NARRATION:
Moving data into MRI Evolution? Whether it comes from spreadsheets, an older CAFM product or an enterprise asset management platform, the method is the same. Here it is in eight steps.

One. Agree scope in three categories: must migrate, migrate as history, and archive. Get it signed off.

Two. Understand the target model. Build a short data dictionary: each entity, its mandatory fields, its reference lists, and its place in the load order. Confirm the import routes for your release with MRI Software.

Three. Profile the source. Row counts, completeness, distinct values, duplicates and orphans, before you decide anything. Spreadsheets need the most profiling, and they always take longer than you think.

Four. Map and transform in one versioned specification, with a plain-English rule and a named business approver for every field. Mapping legacy problem codes is a business decision, not a technical one.

Five. Cleanse in the right place. In the source if it stays in use, in staging if the fix is a repeatable rule, and after load only for a handful of records with an owner.

Six. Load in dependency order: reference data, locations, suppliers and contacts, assets, task content, PPM schedules, open jobs, history, then documents.

Seven. Reconcile in three layers. Counts that balance, so extracted equals excluded plus loaded plus rejected. Rules, so there are no orphans. And business checks, where site managers look at their own sites.

Eight. Rehearse the cut-over at least once with fresh data, time every stage, and agree a fallback and a decision deadline before the weekend starts.

The biggest pitfalls? Underestimating spreadsheets, leaving reference data to the end, and loading rubbish nobody needs.

The source system changes the detail. The discipline stays the same. The full episode includes a synthetic worked example, and the article on the topic page at scaitechs.com has the full detail. General information only; all examples are synthetic.
SCREEN: flow
HEADING: Eight steps into MRI Evolution
- Scope and target | Three scope categories and a data dictionary | Agree scope in three categories
- Profile and map | Measure first, business-approved rules | Profile the source
- Load and reconcile | Dependency order, counts that balance | Load in dependency order
- Rehearse | Timed rehearsal, fallback, decision deadline | Rehearse the cut-over

## REEL
HOOK: The one equation that proves your data migration worked.
NARRATION:
Moving data into MRI Evolution? Here is the check that ends arguments. For every entity and every site, count four things: extracted, excluded by rule, loaded and rejected. Extracted must equal excluded plus loaded plus rejected. Every time. If it comes out one short, stop and find the row.

Then check the rules: mandatory fields filled, reference values valid, no orphans. Then ask site managers to look at their own sites and at next month's PPM.

Keep every reconciliation report. At sign-off, and months later, it turns a debate into an answer. The full episode covers all eight steps, from scope to cut-over.
SCREEN: check
HEADING: Reconcile in three layers
- Counts | Extracted equals excluded plus loaded plus rejected | Extracted must equal excluded
- Rules | Mandatory fields, valid references, no orphans | no orphans
- Business | Site managers check their own sites | look at their own sites

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
MRI Evolution | M R I Evolution
MRI Software | M R I Software
CAFM | caff-em
PPM | P P M
CSV | C S V
XML | X M L
G-Cloud | G Cloud
ZZ1 1AA | zed zed one, one A A
GF | G F

## CHANGES
- New v2.0 from article v1.2 (C08); supersedes the v1.3 factory text, as no v2 script existed in Drive.
- Rewritten in R01 format: 11 chapters, 4 QUESTION lines, SCREEN blocks with verbatim anchors, SHORT and REEL.
- Added: the reconciliation equation (extracted = excluded + loaded + rejected) with a balanced synthetic example.
- Added: synthetic worked example (DEMO Campus Services, DEMO Northfield University) showing profiling findings and rehearsal rejections.
- Added: cut-over fallback, decision deadline, freeze-period logging, parallel-load caution, and a closing checklist.
- Import routes kept generic (public G-Cloud listing only), with "confirm for your release" where product detail matters; disclaimer and independence line in the close.
