---
clearance: public
title: BSAD_Ep01 long-video script v2.2
episode: BSAD_Ep01
source_article: BSAD_Ep01_Article_v2.0 (The Golden Thread and Your CAFM Data)
author: Flavio Negri
review: R12 rebuild in R01 format from the canonical topic-folder v2.0; narration deepened to about 1,900 words from content already in the episode and article. Gemini, check regulatory lines (as at December 2026, England), house style and that every example is synthetic.
version: v2.2
supersedes: BSAD_Ep01_Script_v2.1.md | 18PssBT8GcS4jruW4qfhsPDSP_EHCGtki
date: 2026-12-21
changes_p2: "spoken episode number removed (first episode / episode two) - house rule, no episode numbers in public content | 'the subject of episode two' now 'the subject of the next video'"
---
# The Golden Thread and Your CAFM Data: What IBM Maximo, Maximo Application Suite and MRI Evolution Teams Need to Know

WORDS: 1840

## 01 The question at short notice
BAR: The question at short notice
NARRATION:
I'm Ada, an AI-generated presenter, and you are watching Building Safety and Asset Data. Imagine someone asks you, this afternoon, to prove that one particular fire door on the twelfth floor was inspected last quarter, that the fault found during that inspection was fixed, and that nobody changed the record afterwards.

The people who answer that question are rarely lawyers or fire engineers. They are the people who run the CAFM or EAM system and own the asset register. And in most organisations the software is rarely the problem. The data was set up for contracts and costs, for counting visits and paying invoices, not for a precise question about one door, on one floor, on one date.

In this episode we look at what the golden thread asks for, which buildings it covers, who keeps what, and how the data you already hold in IBM Maximo 7.6.1.2, Maximo Application Suite or MRI Evolution can answer that question in minutes rather than days.
SCREEN: cards
HEADING: One door, one afternoon
- The request | Inspected last quarter, fault fixed, record unchanged? | prove that one particular fire door
- Who answers | System owners, not lawyers or fire engineers | own the asset register
- Real gap | Data built for contracts and costs, not evidence | set up for contracts and costs

## 02 What the golden thread is
BAR: What the golden thread is
NARRATION:
Government guidance describes the information about a building, and the way it is kept, as the golden thread. The guidance sets out principles. The information must be kept digitally, secure from unauthorised access, available when someone needs it, usable, a single source of truth, written in plain English where possible, and compliant with data protection law.

Two of those principles matter most to anyone who runs systems. The Building Safety Regulator's own explainer says the thread must be digital, but it can sit on multiple systems. So the golden thread is not a product you buy. It is a property of the information you already hold, spread across a CAFM system, a document store and perhaps a design model.

And single source of truth means consistency and control. If the asset register says a door is on floor four and the maintenance history says floor five, the thread is broken, whatever software it lives in. If a certificate names a door that the register does not know, the thread is broken again.
QUESTION: So we don't need one big new system?
No, you need the systems you already have to agree with each other, and to share keys. A shared key is simply the asset number or location code that appears, unchanged, in every system and on every document that talks about the same thing.
SCREEN: cards
HEADING: Seven principles, many systems
- Seven principles | Digital, secure, available, usable, single truth, plain, lawful | must be kept digitally
- Many systems | The thread can sit on multiple systems | it can sit on multiple systems
- Shared keys | Same asset number in every system and document | to share keys

## 03 Which buildings: two tests
BAR: Which buildings: two tests
NARRATION:
This is where confusion is most common. In England, a building is a higher-risk building in occupation if it is at least eighteen metres high or has at least seven storeys, and it contains at least two residential units. Buildings used entirely as a hospital, care home, hotel, secure residential institution or military barracks are excluded from the occupation regime.

During design and construction the test is wider. Tall hospitals and care homes are in scope too, with the Building Safety Regulator acting as the building control authority. Once they are in use, though, they are not under the occupation regime. So the same building can be in scope on one date and out of scope on another, and your data needs to record which regime applied when.

Here is a synthetic estate with five buildings: Kelmore Tower, Ashvale Medical Centre, Riverside Care Home, Brook Street Offices and Linden Court. Linden Court is the trap. It is seventeen metres, so below the height line, but it has seven storeys, so it is in scope. If your CAFM system holds only a height flag, it will under-count, and the building that gets missed is exactly the one nobody is watching.
QUESTION: Should the CAFM system decide which buildings are in scope?
That should never happen, because scope is a legal question for your compliance lead. The CAFM system records the answer, with the date it was confirmed and who confirmed it. Wales and Scotland have their own arrangements, so check where each part of your estate sits.
SCREEN: check
HEADING: Two tests, one trap
- In occupation | 18 m or 7 storeys, and 2 residential units | at least two residential units
- Design and construction | Wider test: tall hospitals and care homes included | Tall hospitals and care homes
- Linden Court trap | 17 m but 7 storeys: in scope | below the height line
- CAFM role | Records the confirmed answer, never decides it | The CAFM system records the answer

## 04 Who keeps what
BAR: Who keeps what
NARRATION:
Now to the people involved. During design and construction, the client provides a record-keeping system with version control, and the principal designer and principal contractor keep it up to date as the building takes shape. At completion, the information passes to the accountable person. In occupation, the accountable person is responsible for the thread for their part of the building, and where there are several accountable persons, the principal accountable person leads.

For the systems team, that handover moment is critical. Whatever format the information arrives in at completion becomes your starting point, so the asset numbers, location codes and document references agreed during construction should match the ones your CAFM system will use.

The 2024 information regulations list what must be kept: key building information and registration details, fire safety management, structural risks, risk assessments, design and plans, mandatory occurrence reports, resident engagement and complaints, and certificates and notices. They also set time limits on what is kept. Several items are kept only where no more than seven years have passed, and contravention notices no more than five. So retention in your CAFM system and document store should follow the actual rules, confirmed by your compliance lead, rather than a blanket keep-everything or a purge job someone set up years ago.
SCREEN: flow
HEADING: From design to occupation
- Construction | Client provides version-controlled record keeping | a record-keeping system with version control
- Handover | Information passes to the accountable person | passes to the accountable person
- Occupation | Principal accountable person leads where several exist | the principal accountable person leads
- Retention | Follow actual limits, confirmed by compliance lead | follow the actual rules

## 05 The regulator, December 2026
BAR: The regulator, Dec 2026
NARRATION:
The Building Safety Regulator started life inside the Health and Safety Executive. On the twenty-seventh of January twenty twenty-six it became a standalone body, sponsored by the Ministry of Housing, Communities and Local Government. The government's December twenty twenty-six progress report lists a single construction regulator as in progress, with legislation planned later in this Parliament.

For your records, the important point is what did not change. The duties we have just described did not change on that date. The buildings in scope, the information to keep and the people responsible are the same. What the change does mean for maintenance records is the subject of the next video, so for now treat it as a reason to check your data, not a reason to wait.
SCREEN: cards
HEADING: As at December 2026
- Standalone body | Since 27 January 2026, sponsored by the housing ministry | it became a standalone body
- Single regulator | Listed as in progress; legislation planned | a single construction regulator
- Duties unchanged | Scope, information and roles stay the same | did not change on that date

## 06 Where CAFM data fits
BAR: Where CAFM data fits
NARRATION:
Much of what the thread needs already sits in systems you run. The location hierarchy says where. The asset register says what. Planned maintenance says what should happen. Work order history says what did happen. Linked remedial work shows that defects were dealt with. Documents hold the formal record, such as certificates and test reports. And audit history shows who changed what, and when.

In IBM Maximo 7.6.1.2 and Maximo Application Suite, that means locations, assets, job plans, preventive maintenance records, work orders, attachments and eAudit. In MRI Evolution, it means the location structure, the asset register, planned maintenance schedules, job history and document storage. Field names and options vary by release, so confirm the detail for your release.

The pattern we see again and again is that the gaps are in the data, not the product. Both product families can hold an individual fire door, a structured inspection result and a linked repair. What is often missing is the rule that says they must.
SCREEN: window
HEADING: Seven layers you already hold
- Where and what | Location hierarchy and asset register | The location hierarchy says where
- Should and did | Planned maintenance against work order history | Work order history says what did happen
- Proof and change | Documents, linked repairs and audit history | audit history shows who changed what
- The real gap | Data rules missing, not product features | the gaps are in the data

## 07 Tracing one fire door
BAR: Tracing one fire door
NARRATION:
Let's follow one door from the register to the evidence. We call it a thread trace, and it has eight questions about one synthetic door. Is the door an individual asset? It is, with its own number, K T, F D, zero four one two. Is it in the right place? It sits on floor four, flat four twelve, exactly where the register says.

Is the regime defined, with the task standard and a criticality code? Both are recorded on the planned maintenance. Was the last inspection on time, within its tolerance? It was done four days after the due date, inside the agreed window. Is the result recorded in a structured way? It is recorded as a fail, with a failure code and a photo, not buried in free text.

Was the defect fixed under a follow-up job linked to the inspection? The repair was raised from the inspection and closed nine days later. Is the report attached, and does it carry the asset number? The certificate is on the asset and names it. And does the audit show the completion date unchanged since closure? The audit trail shows no change after the job closed.
QUESTION: And in a real register, which steps usually fail?
Usually three of them fail first: doors held as one set per floor, repairs not linked to the inspection that found the fault, and audit never switched on for the fields that matter.
SCREEN: check
HEADING: Thread trace: eight questions
- Asset and place | Individual record, right floor and flat | Is the door an individual asset
- Regime and timing | Task standard, criticality, inside tolerance | inside the agreed window
- Result and repair | Structured fail, linked follow-up job | raised from the inspection
- Evidence and audit | Certificate names asset; no change after closure | no change after the job closed

## 08 Six common gaps and three stories
BAR: Six gaps, three stories
NARRATION:
Those failures belong to six common gaps: the wrong asset level, locations that don't match between systems, jobs closed without evidence, repairs not linked to findings, no change history, and no shared keys with the document store. None of them is exotic. They build up quietly through contract changes, mobilisations, upgrades and local workarounds that made sense at the time.

Here are three synthetic stories. A housing association built its compliance list from a height flag and missed three seven-storey blocks, all just below eighteen metres. An FM provider inherited fire doors held one record per floor, and could prove the floor was inspected, but not the door a resident asked about.

And a landlord kept riser certificates in folders named by contractor and month. Linking them to assets took three weeks of manual work. Now every file carries the CAFM asset number in its name and metadata, and every CAFM record holds the document reference, so the link works in both directions.
SCREEN: cards
HEADING: Gaps that build up quietly
- Height-flag scope | Three seven-storey blocks missed | missed three seven-storey blocks
- Doors per floor | Floor proven, individual door not proven | held one record per floor
- Unkeyed certificates | Three weeks to link riser certificates | Linking them to assets took three weeks
- The rule | Asset number on every file, both directions | carries the CAFM asset number

## 09 The retrieval test and checklist
BAR: Retrieval test, checklist
NARRATION:
Here is a test you can run on Monday. Pick a building and a date, and ask someone who did not set up the data to produce three complete door traces. Our suggested target is under thirty minutes, eight out of eight steps, no calls to contractors, and no documents without a key. If the test fails, the failures tell you exactly where to start.

Then work through the checklist. Scope is confirmed by your compliance lead, with storeys as well as height, and the date recorded. Safety-critical classes are agreed with the people who own them. Those assets are recorded individually, not as sets. Results are mandatory before a statutory job can close. Repairs are linked to the findings that caused them. Audit is on for status, location, dates and results. Retention follows the actual rules. And the retrieval test is repeated every quarter, with the time and the score written down, so you can show the trend.
SCREEN: check
HEADING: Run it on Monday
- Retrieval test | Three door traces by someone new | three complete door traces
- Target | Under thirty minutes, eight of eight steps | under thirty minutes
- Checklist | Scope, classes, results, links, audit, retention | Repairs are linked to the findings
- Rhythm | Repeat quarterly and record the trend | repeated every quarter

## 10 Close
BAR: Close
NARRATION:
Here are the three takeaways from this episode. Scope is a legal question, and your CAFM system records the answer. The golden thread can span many systems, as long as they share keys. And trace one door before anyone else asks you to. The article on the topic page at scaitechs.com has the full detail, including the minimum data set and a ninety-day plan. Next in the series: what a standalone Building Safety Regulator means for your maintenance records.

Thank you for watching this episode. The presenter and voice are AI-generated. This video is general information only, not professional or legal advice, and reflects the position in England as at December twenty twenty-six. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice, and all companies, people, sites and figures are synthetic.
SCREEN: cards
HEADING: Three takeaways
- Scope is legal | Your CAFM system records the answer | Scope is a legal question
- Shared keys | Many systems, one thread | as long as they share keys
- Act first | Trace one door before anyone asks | trace one door before anyone else asks

## SHORT
HOOK: Seventeen metres high, seven storeys: is it in scope?
NARRATION:
Imagine someone asks you, this afternoon, to prove that one fire door on the twelfth floor was inspected last quarter, that the fault was fixed, and that nobody changed the record afterwards. The people who answer are rarely lawyers. They are the people who run the CAFM system and own the asset register.

Government guidance calls this information the golden thread. It must be digital, secure, available, usable and a single source of truth. But the regulator's own explainer says it can sit on multiple systems. So it is not a product you buy. Your systems need to agree with each other, and share keys, such as the same asset number on every record and every certificate.

Which buildings does it cover? In England, a building in occupation is higher-risk if it is at least eighteen metres high or has at least seven storeys, and has at least two residential units. That second test is the trap. A synthetic block called Linden Court is seventeen metres, so below the height line, but it has seven storeys, so it is in scope. A CAFM system that holds only a height flag will under-count. And remember that scope is a legal question for your compliance lead, while the CAFM system records the answer.

Then trace one door from register to evidence. Is it an individual asset, in the right place, with a defined regime? Was the last inspection on time, with a structured result? Was the defect fixed under a linked job? Is the certificate attached, and is the completion date unchanged since closure? In real registers, three steps usually fail first: doors held as sets, repairs not linked, and audit never switched on.

So try the test on Monday: three door traces, under thirty minutes, by someone who did not set up the data. The article on the topic page at scaitechs.com has the full detail. This is general information, not legal advice, and every example is synthetic.
SCREEN: check
HEADING: The golden thread in brief
- Many systems | Systems agree and share keys | it can sit on multiple systems
- Storeys count | Seventeen metres, seven storeys: in scope | Linden Court is seventeen metres
- Common failures | Door sets, unlinked repairs, audit off | doors held as sets

## REEL
HOOK: Seventeen metres. Seven storeys. In scope?
NARRATION:
Picture a block that is seventeen metres high, with seven storeys and flats inside. In England, that building counts as higher-risk in occupation, because the test is eighteen metres or seven storeys, not height alone. If your CAFM system only holds a height flag, it will under-count, and the block nobody is watching gets missed. Scope is a legal question for your compliance lead, and your CAFM system records the answer, with the date. Then trace one fire door from the register to the certificate before anyone asks you to. The full article is on the topic page at scaitechs.com, and this is general information, not legal advice.
SCREEN: cards
HEADING: Height is not enough
- The test | Eighteen metres or seven storeys | eighteen metres or seven storeys
- The risk | A height flag alone will under-count | it will under-count

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
CAFM | CAF M
EAM | E A M
MRI Evolution | M R I Evolution
IBM Maximo 7.6.1.2 | I B M Maximo seven point six point one point two
eAudit | E audit
FM | F M
K T, F D, zero four one two | as written (synthetic asset KT-FD-0412)
scaitechs.com | Sky Tecks dot com

## CHANGES
- R12: canonical topic-folder text 1GqIkCymFgu2EDFk4kpyNbFO74t9YOCwz (BSAD Ep01 Golden Thread/v2); READY copy 1etcpqwb9C1w9OB9zgYpY7epp1PqZ4zQh superseded and not used.
- Converted to R01: ten chapters 01-10, one SCREEN each, challenger lines as QUESTION lines, Ada lines folded into narration; title card 00 left to the factory.
- Narration lengthened from about 1,150 to about 1,900 spoken words using content already in the episode and article: handover alignment of keys, scope dated per regime, retention versus purge jobs, a fuller eight-step trace, two-way document keys, quarterly trend.
- Stand-alone "Yes." answers in the trace rewritten as full sentences; no 1-4 word sentences remain.
- Spoken spellings replaced by written forms with a PRONUNCIATION table (CAFM, MRI Evolution, IBM Maximo 7.6.1.2, eAudit) to meet house style.
- Close now carries the full R01 disclaimer; "Sky Tecks website" replaced by the topic page at scaitechs.com.
- No Gemini review supplied for Ep01. Pre-emptive rejection noted for the series: the Building Safety Regulator has been a standalone body since 27 January 2026 (GOV.UK), so that line stays.
- Ep05/Ep07 step-numbering defect does not apply to this episode.
