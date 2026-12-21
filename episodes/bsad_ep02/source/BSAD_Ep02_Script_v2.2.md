---
clearance: public
title: BSAD_Ep02 long-video script v2.2
episode: BSAD_Ep02
source_article: BSAD_Ep02_Article_v2.0 (A Standalone Building Safety Regulator: What It Means for Your Maintenance Records)
author: Flavio Negri
review: R12 rebuild in R01 format from the canonical topic-folder v2.0; narration deepened from content already in the episode and article. Gemini, check regulatory lines (as at December 2026, England), the eAudit description and that every example is synthetic.
version: v2.2
supersedes: BSAD_Ep02_Script_v2.1.md | 16mqNp0E-ZwazVdTAt2h4YW6YE5mOUMuR
date: 2026-12-21
changes_p2: "spoken episode number removed (episode two) - house rule, no episode numbers in public content"
---
# A Standalone Building Safety Regulator: What It Means for Maintenance Records in IBM Maximo, Maximo Application Suite and MRI Evolution

WORDS: 1765

## 01 A headline that disappeared
BAR: A headline that disappeared
NARRATION:
I'm Ada, an AI-generated presenter, and you are watching Building Safety and Asset Data. In January twenty twenty-six the Building Safety Regulator left the Health and Safety Executive and became a body of its own. For many FM teams it was a headline for a day, and then it disappeared, because nothing changed overnight in the way buildings are maintained.

Today we separate what changed from what did not, and look at why this is still a good moment to check your maintenance records, your audit trails and the CAFM data underneath them. A change of regulator is a natural point to ask a simple question: if someone asked for our evidence tomorrow, how long would it take us to produce it, and would we be comfortable with what we sent?
SCREEN: cards
HEADING: Why look now
- The headline | Regulator became its own body in January 2026 | became a body of its own
- The real question | How long to produce our evidence tomorrow? | how long would it take us

## 02 What changed, what did not
BAR: What changed, what did not
NARRATION:
On the twenty-seventh of January twenty twenty-six, the Building Safety Regulator became an executive non-departmental public body, sponsored by the Ministry of Housing, Communities and Local Government. It has its own board and a mandate that points towards a single construction regulator. It remains the building control authority for higher-risk buildings, and it still regulates those who manage safety risks in occupied ones.

What did not change were the duties. They still come from the Building Safety Act and its regulations: on managing safety risks, on keeping and providing information, and on design and construction. And they still apply to higher-risk buildings in England, not to every building on a mixed estate of offices, schools and housing.
QUESTION: So is there nothing for us to do?
There is nothing new by law on that date. But there is plenty worth checking, because the duties that were already there depend entirely on the quality of your records.
SCREEN: code2
HEADING: Changed versus not changed
- Changed | Own body, own board, ministry sponsor, single-regulator path | an executive non-departmental public body
- Not changed | Duties under the Act and its regulations | What did not change were the duties
- Scope | Higher-risk buildings in England only | not to every building on a mixed estate

## 03 The road to a single regulator
BAR: Road to a single regulator
NARRATION:
In December twenty twenty-five the government published a prospectus for a single construction regulator. It said the future regulator would take on the Building Safety Regulator's responsibilities as part of a carefully phased transition. The consultation outcome page was updated in July twenty twenty-six, and the government's December twenty twenty-six progress report lists the single regulator as in progress, accepted in principle, with legislation planned later in this Parliament.

Our view, and it is only a view, is that a regulator built for coherence is more likely, not less, to ask for records that are consistent and quick to produce. We do not try to predict its priorities or its timetable. We plan for good records, because good records serve any regulator, any insurer and any resident who asks.
SCREEN: flow
HEADING: Timeline as at December 2026
- December 2025 | Prospectus for a single construction regulator | a carefully phased transition
- January 2026 | Building Safety Regulator becomes standalone | The consultation outcome page
- December 2026 | Progress report: in progress, legislation planned | accepted in principle
- Our stance | Plan for good records, not predictions | We plan for good records

## 04 Duties that make records matter
BAR: Duties that need records
NARRATION:
Four existing duties already depend on maintenance records. The first is mandatory occurrence reporting. Government guidance says a notice should be given as soon as you can, and a report within ten calendar days of the occurrence being identified. You cannot report quickly if you cannot find the asset's history quickly.

The second is the safety case report and the building assessment certificate. They rely on showing how risks are managed: the inspection regimes, the results and the remedial actions. The third is information for residents. Accountable persons must give specified information to residents aged sixteen or over.

The fourth is the golden thread itself. The information regulations list what stays in the thread, with limits of seven years for several items and five years for contravention notices. Your retention settings, in the CAFM system and in the document store, should follow those rules, confirmed by your compliance lead.
QUESTION: Does any of this apply to our offices and schools?
Not as a legal duty, because these duties apply to higher-risk buildings. Many teams still apply the same discipline everywhere, so that they run one way of working across the estate. That is a sensible choice, but describe it as a choice, not as a legal requirement.
SCREEN: cards
HEADING: Four duties, one dependency
- Occurrence reporting | Report within ten calendar days of identification | within ten calendar days
- Safety case | Regimes, results and remedial actions shown | how risks are managed
- Residents | Specified information for residents aged sixteen plus | residents aged sixteen or over
- Golden thread | Seven-year and five-year limits on retention | limits of seven years

## 05 The six-question record
BAR: The six-question record
NARRATION:
Here is a simple test. A safety record is good evidence when it answers six questions without anyone phoning a contractor. The six questions are which asset, uniquely; where, down to the floor or space; when it was due and when it was done; who did it; what was found; and what happened next.

Each question maps to a field you can check in the data. The asset is a unique asset number, not a description. The location is a floor or space code, not a building. The dates are the due date and the actual finish. The person is the operative and the contractor. The finding is a structured result and a failure code. And the next step is a linked follow-up job, closed or open.

Score some synthetic records against those six. A smoke vent test with a unique asset, a floor-level location, due and done dates, a named contractor, a structured result and a closed follow-up scores six out of six. A single record for fourteen doors on a floor, with the words two failed in the text and no linked repair, scores two. A dry riser test with everything except the certificate and the linked repair scores four.

Now make it a routine. Score thirty records per building each quarter, pick them at random, and track the average over time, by building and by asset class. The trend tells you whether your process is improving, and the low scores tell you exactly which question your records cannot answer.
SCREEN: check
HEADING: Six questions per record
- The questions | What, where, when, who, found, next | answers six questions
- Smoke vent test | All six answered | scores six out of six
- Floor of doors | One record, fourteen doors, no repair | scores two
- Routine | Thirty random records per building per quarter | Score thirty records per building

## 06 Audit trails
BAR: Audit trails
NARRATION:
The golden thread principles include accountability, and a record of who changed what. In IBM Maximo 7.6.1.2 and Maximo Application Suite, eAudit records changes to selected fields, with the user and the time. It is switched on per object and per attribute in Database Configuration, which is why it is so often never switched on at all. Work order status history is kept as standard. In MRI Evolution, change history depends on configuration, so confirm it for your release.

There is one more thing to understand about audit. It cannot reconstruct the past. If audit was switched on last month, you have one month of change history, and earlier changes are simply not recorded. So write down the date audit was switched on for each object, and make sure that date travels with the evidence when you produce it.

Ask four questions about your own system. Which fields are audited today? How long is the audit kept? Can a closed result be changed, and if so, is the change recorded? And what happens to the audit history in a migration?
QUESTION: Why not audit every field?
Auditing every field creates noise and uses storage. Audit the fields that change the meaning of the evidence: status, location, completion dates, results and failure codes. Then make sure nobody is purging them.

One synthetic university found a nightly job deleting audit records older than two years, set up long ago to save space. Safety-critical audit now has its own retention rule, agreed with the compliance lead and written down.
SCREEN: window
HEADING: Audit what changes the evidence
- eAudit | Per object and per attribute, user and time | per object and per attribute
- Four questions | Fields, retention, closed changes, migration | Which fields are audited today
- Purge trap | Nightly job deleted audit older than two years | a nightly job deleting audit records

## 07 History through upgrades
BAR: History through upgrades
NARRATION:
An upgrade from IBM Maximo 7.6.1.2 to Maximo Application Suite, or a move to another CAFM product, is exactly when history disappears. Think of four options as a ladder. Carry recent safety-critical history across into the new system. Archive older history where a compliance manager can query it, for example through Microsoft Power BI. A backup that only a technical team can read is a last resort. And losing it is never acceptable for safety-critical assets.

Keep a cross-reference from old asset and work order numbers to new ones, because certificates and reports will keep pointing to the old numbers for years. And test the retrieval of an old record before Go-Live, not after.

A synthetic local authority planned to migrate only open work orders. A late review added five years of closed safety-critical jobs to a read-only archive, with a reporting view on top. Closed work is the evidence, and open work is only the to-do list.
SCREEN: flow
HEADING: Four options for history
- Carry across | Recent safety-critical history in the new system | Carry recent safety-critical history across
- Readable archive | Queryable by a compliance manager | where a compliance manager can query it
- Last resort | Backup only technical teams can read | A backup that only a technical team
- Cross-reference | Old numbers mapped to new ones | Keep a cross-reference

## 08 The ten-day test
BAR: The ten-day test
NARRATION:
A synthetic housing provider picked a smoke control damper at random and tried to produce its full record. Finding the asset took four minutes. Three years of planned maintenance took twenty-five minutes. Certificates took two days, chased from the contractor, and two of the six were missing. The repair for a failed test took a day to find, because it was not linked. And nobody could show that the completion dates were unchanged. The total was about three and a half days: inside ten, but only just, and with gaps.

They fixed locations to floor level, made contractors upload certificates at job closure, created repairs from the inspection that found the fault, and switched on audit for the key fields. Three months later, the same test on another damper took forty minutes, with no gaps.

Notice that none of the fixes needed new software. Every one of them was a rule or a setting in the system they already had, plus a clear instruction to the contractor. The ten-day figure is not a legal target for this test; it simply borrows the occurrence reporting window as a practical benchmark for how quickly evidence should be found.
SCREEN: window
HEADING: One damper, two attempts
- First attempt | About three and a half days, with gaps | about three and a half days
- Four fixes | Floors, certificates at closure, linked repairs, audit | made contractors upload certificates
- Re-test | Forty minutes, no gaps | took forty minutes

## 09 Evidence pack and checklist
BAR: Evidence pack, checklist
NARRATION:
When someone asks, do not scramble, have a playbook. Log the request, with the date and the deadline. Identify the assets and locations it covers. Extract the history, attach the documents and extract the audit trail. Check the result against the six questions, and note any gaps honestly rather than hiding them. Review with your compliance lead before anything is sent, and keep a copy of exactly what was sent.

For the next quarter, the checklist is short. Confirm scope with your compliance lead. Record safety-critical assets individually, not as sets. Audit the key fields, and check retention and purge rules. Link repairs to the inspections that found them. Run a ten-day test on a random asset. And if an upgrade is planned, put history retention in its scope now.
QUESTION: And what should we watch next year?
Watch for a consultation on the higher-risk regime, decisions on Approved Document B, and the single regulator's legislation. None of them changes your records duty today, so confirm each one with your legal adviser when it lands.
SCREEN: check
HEADING: Eight-step evidence pack
- Log and identify | Request, deadline, assets and locations | Log the request
- Extract | History, documents and audit trail | extract the audit trail
- Check and review | Six questions, compliance review, keep a copy | keep a copy of exactly what was sent
- Next quarter | Scope, individual assets, audit, links, test | Run a ten-day test

## 10 Close
BAR: Close
NARRATION:
A new body, with the same duties. Six questions for every safety record. And protect history before you migrate. The article on the topic page at scaitechs.com has the full detail, including the duty-to-evidence map and the audit scope table. Next in the series: task standards, audit trails and maintenance evidence in CAFM.

Thank you for watching this episode. The presenter and voice are AI-generated. This video is general information only, not professional or legal advice, and reflects the position in England as at December twenty twenty-six. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice, and all companies, people, sites and figures are synthetic.
SCREEN: cards
HEADING: Three takeaways
- Same duties | New body, duties unchanged | A new body, with the same duties
- Six questions | Score every safety record | Six questions for every safety record
- Protect history | Decide before you migrate | protect history before you migrate

## SHORT
HOOK: A new regulator, the same duties, and your records in the middle.
NARRATION:
In January twenty twenty-six the Building Safety Regulator left the Health and Safety Executive and became a standalone body, sponsored by the housing ministry. For many FM teams it was a headline, and then it disappeared, because nothing changed overnight.

That reaction is only half right. The duties did not change. They still come from the Building Safety Act and its regulations, and they still apply to higher-risk buildings in England. But those duties depend on your maintenance records. Mandatory occurrence reports are due within ten calendar days. Safety case reports need regimes, results and remedial actions. Residents can ask for specified information. And golden thread information must be kept, and kept for the right length of time, in a form you can actually find.

So test your records with six questions. Which asset, uniquely, and where, down to the floor; when it was due and when it was done; who did it, what was found, and what happened next. A smoke vent test that answers all six is good evidence. A single record for fourteen fire doors, with the words two failed in the text and no linked repair, answers only two.

Then time yourself on a real request. A synthetic housing provider picked one smoke control damper at random and tried to produce its full record. It took about three and a half days, two certificates were missing, and nobody could prove the dates were unchanged. They fixed locations to floor level, made contractors upload certificates at closure, linked repairs to inspections and switched on audit. Three months later, the same test took forty minutes.

A new body, the same duties, and six questions for every record. The article on the topic page at scaitechs.com has the full detail. This is general information, not legal advice, and every example is synthetic.
SCREEN: check
HEADING: Records under a new regulator
- Duties unchanged | Same Act, same regulations, same buildings | The duties did not change
- Six questions | What, where, when, who, found, next | test your records with six questions
- Ten-day test | Three and a half days became forty minutes | the same test took forty minutes

## REEL
HOOK: Three and a half days, or forty minutes?
NARRATION:
A synthetic housing provider picked one smoke control damper at random and tried to produce its full record. It took about three and a half days, two certificates were missing, and nobody could prove the dates were unchanged. Then they fixed locations to floor level, made contractors upload certificates at closure, linked every repair to its inspection and switched on audit. Three months later, the same test took forty minutes. The regulator is new, but the duties are the same, and they depend on your records. The full article is on the topic page at scaitechs.com, and this is general information, not legal advice.
SCREEN: cards
HEADING: The ten-day test
- Before | About three and a half days, with gaps | about three and a half days
- After | Forty minutes, four fixes later | the same test took forty minutes

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
CAFM | CAF M
FM | F M
MRI Evolution | M R I Evolution
IBM Maximo 7.6.1.2 | I B M Maximo seven point six point one point two
eAudit | E audit
Microsoft Power BI | Microsoft Power B I
scaitechs.com | Sky Tecks dot com

## CHANGES
- R12: canonical topic-folder text 1LlhrmWH1ssKRpDpTTBJ_Kn4r1k5dCaDT (BSAD Ep02 Standalone Building Safety Regulator/v2); READY copy 1X-iNP5mX3RHShnN_BdXoe4HoogkEavYd superseded and not used.
- Converted to R01: ten chapters 01-10, one SCREEN each, challenger lines as QUESTION lines, Ada lines folded into narration; title card 00 left to the factory.
- Narration lengthened to about 1,900 spoken words from content already in the episode: the "how long would it take" framing, the July 2026 consultation update, fuller six-question scoring (dry riser 4 of 6), four audit questions, cross-reference rationale, evidence-pack detail.
- eAudit wording made precise: switched on per object and per attribute in Database Configuration (IBM docs); spelt eAudit in text, spoken via PRONUNCIATION.
- No 1-4 word stand-alone sentences ("So, nothing to do?", "Noise and storage.", "Have a playbook." merged into full sentences).
- Close carries the full R01 disclaimer; website line now points to the topic page at scaitechs.com.
- Rejected for the series: "BSR not standalone". Evidence: the Building Safety Regulator became a standalone body on 27 January 2026 (GOV.UK); this episode's premise stands.
- Ep05/Ep07 step-numbering defect does not apply to this episode.
