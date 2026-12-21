---
clearance: public
title: BSAD_Ep08 long-video script v2.2
episode: BSAD_Ep08
source_article: BSAD_Ep08_Article_v2.0 (Worked Example: Handing Over a New Hospital Block into Maximo Application Suite 9.2)
author: Flavio Negri
review: R12 rebuild in R01 format from the canonical topic-folder v2.0, with the Gemini Ep08 eAudit spelling point applied. Gemini, check the hospital building safety framing (higher-risk during design and construction only), the HTM summary in our own words, the integration framework lines and that Hollowfern General Hospital, the Larch Wing and Quillfield Build read as invented.
version: v2.2
supersedes: BSAD_Ep08_Script_v2.1.md | 1rKCCiAEQnlIDZ5XW66aKkG8Trtf4NXJq
date: 2026-12-21
changes_p2: "spoken episode number removed (episode eight) - house rule, no episode numbers in public content"
---
# Worked Example: Handing Over a New Hospital Block into Maximo Application Suite 9.2

WORDS: 1781

## 01 Not another folder of PDFs
BAR: Not another folder of PDFs
NARRATION:
I'm Ada, an AI-generated presenter, and you are watching Building Safety and Asset Data, with a worked example. Picture opening day of a brand-new ward block. There are shiny floors and new beds, and somewhere there is a hard drive with eleven thousand PDFs, called things like O and M final, final, version three.

Our fictional estates team at Hollowfern General Hospital runs Maximo Application Suite 9.2 for the whole site. A new nine-storey ward block, the Larch Wing, is being built by a principal contractor called Quillfield Build. It will hold about seven and a half thousand maintainable assets, and the handover date is fixed to the day the new wards open to patients.

The estates team's goal is simple to say. On day one, the information it needs to maintain the building safely should be in Maximo, linked to the right assets and spaces, and not sitting in a folder that nobody opens.
QUESTION: Isn't that the contractor's job at handover?
It is only the contractor's job if you told them, precisely, years before handover. That is what this episode is about: how to ask early, check every delivery, and load the result cleanly.
SCREEN: cards
HEADING: The Larch Wing, synthetic
- Site | Hollowfern General Hospital on Maximo Application Suite 9.2 | Hollowfern General Hospital
- Block | Nine storeys, about 7,500 assets | about seven and a half thousand maintainable assets
- Goal | Day-one information in Maximo, not a folder | not sitting in a folder

## 02 Which rules apply
BAR: Which rules apply
NARRATION:
First, be precise about the rules, because hospitals are where they are most often misunderstood. Government guidance says that during design and construction, a hospital that meets the height threshold is treated as a higher-risk building. So the Larch Wing goes through the Building Safety Regulator's building control route, with approval before work starts and a completion certificate at the end, and the project keeps golden thread information about the work.

Once it is occupied, the position is different. The accountable person regime, with registration and safety case reports, is for occupied residential buildings, and a hospital without homes is not in it. So Hollowfern makes a deliberate choice. It applies golden thread principles in operation as good practice, and it writes that choice down. That is not law, it is a decision, and recording it avoids both false assurance and wasted effort.

Then there is NHS estates guidance. Health Technical Memoranda cover the engineering services in healthcare buildings: management and roles, medical gases, ventilation, water, fire safety, electrical services and lifts. For asset data, they mean one thing. Every critical service needs assets you can identify by location, zone or compartment, with a clear owner and records you can find.
QUESTION: So which maintenance frequencies does the guidance set for us?
We are not setting any frequencies in this video. They come from your task standard and the current guidance, confirmed by your authorising engineers. Our job is to make sure the data can carry them, with every task linked to the right asset, the right space and the right compartment, so that whatever frequency your engineers confirm can be scheduled, evidenced and reported.
SCREEN: cards
HEADING: As at December 2026, England
- Construction | Higher-risk during design and construction | treated as a higher-risk building
- Occupation | Not in the accountable person regime | a hospital without homes is not in it
- Choice | Golden thread principles as written good practice | it writes that choice down
- HTMs | Assets by location, zone or compartment | identify by location, zone or compartment

## 03 Requirements, eighteen months early
BAR: Requirements, 18 months
NARRATION:
Eighteen months before handover, the estates team publishes its asset information requirements, and they go into the contract. In ISO 19650 terms, they define what the asset information handed over at completion must contain. There are sixty-four maintainable classes, each mapped to the task standard, with mandatory fields for each class. For a fire damper, that means the location, the compartment reference, the damper type, the actuator, the access panel and a test certificate.

The contractor must use the estate's own location references. Maximo assigns asset numbers on load, and the contractor's tag is kept as an attribute for traceability. Each class lists the documents to be linked to it. And there is a firm exclusion: no personal or patient data, anywhere in the delivery.

Asking for this at practical completion almost never works, because by then the data is already in the contractor's shape. So put it in the contract, early, and tie it to payment milestones, so that good data is something the contractor is paid for.

The requirements also say how data will be delivered: one workbook template per drop, with fixed column names and the estate's value lists built in, so that every subcontractor fills in the same structure. Without a template, each subcontractor sends its own format, and the estates team spends weeks reshaping files before it can even check them.
SCREEN: check
HEADING: Asset information requirements
- Classes | Sixty-four, each mapped to the task standard | sixty-four maintainable classes
- Fire damper | Location, compartment, type, actuator, panel, certificate | the compartment reference
- Keys | Estate locations; contractor tag as attribute | the contractor's tag is kept
- Contract | Early, and tied to payment milestones | tie it to payment milestones

## 04 Locations first
BAR: Locations first
NARRATION:
Next, the estates team creates the Larch Wing's floors and spaces in Maximo Application Suite 9.2, in advance, under the hospital site. Fire compartments and ventilation zones are added too, so that any asset can be found by room, and also by compartment or zone. When a fire engineer asks for every damper in compartment four, the answer is a query, not a walk round the building with a torch.

The location list is then shared with the contractor as part of the requirements, with a clear rule: every asset in every drop must point to one of these locations, and nothing else.
QUESTION: Why create locations before the contractor sends anything?
Because a contractor will invent its own codes if you do not give it yours. Then you spend handover month translating level five, near the lifts, into a real space, one asset at a time, while the wards are waiting to open. Giving the contractor your codes on day one of the contract costs almost nothing and saves that whole month.
SCREEN: flow
HEADING: Locations before assets
- Spaces | Floors and rooms created in advance | creates the Larch Wing's floors and spaces
- Compartments | Fire compartments and ventilation zones | Fire compartments and ventilation zones
- Rule | Every asset points to an estate location | every asset in every drop

## 05 Score every drop
BAR: Score every drop
NARRATION:
The contractor delivers data at three milestones. Each drop is staged, scored with the same asset data quality scorecard used across this series, and sent back within ten working days with an exception list.

Drop one held just over four thousand assets, with sixty-one per cent of mandatory fields complete, seventy per cent with a valid location, and fifteen per cent of certificates linked. Drop two was much better. Drop three, two months before handover, reached ninety-eight point seven per cent complete, with every location valid and ninety-six per cent of certificates linked.

The exception lists did the teaching. Drop one failed on locations, with assets placed on level five rather than in a room. Drop two failed on damper compartment references, and on duplicate tags from two subcontractors who had used the same numbering. By drop three, the only exceptions left were serial numbers for items still to be delivered.

Fast, objective feedback beats a stern letter every time. Quality rose drop by drop because the contractor could see exactly what to fix, line by line, rather than being told the data was poor.

The scorecard also gave both sides a shared language. Instead of arguing about whether the data was good enough, the progress meetings discussed three numbers per drop and the exception list behind them, and the payment milestones were linked to those same numbers.
SCREEN: cards
HEADING: Three drops, synthetic
- Drop one | 61% complete, 70% located, 15% certificates | sixty-one per cent of mandatory fields
- Drop three | 98.7% complete, all located, 96% certificates | ninety-eight point seven per cent complete
- Exceptions | Locations, then compartments and duplicate tags | The exception lists did the teaching
- Feedback | Within ten working days | within ten working days

## 06 Verify before the wards open
BAR: Verify before opening
NARRATION:
Two months before opening, the safety-critical assets are verified on site against drop three, while it is still a construction site and access is easy. The list covers fire dampers, fire doors, detection, emergency lighting, medical gas zone valves and alarms, and lifts. That is three thousand seven hundred and forty-one assets. Ninety-eight point six per cent were exactly as recorded. Fifty-three were corrected, most of them dampers with the wrong compartment or access panel reference.
QUESTION: Couldn't that verification wait until after opening?
Try opening a ceiling above a critical care bed to read a damper label. After opening, every check competes with patient care, infection control and clinical access. Before opening, it is a corridor and a ladder.

The corrections went back into the staging data, not straight into Maximo, so the production load would carry the verified values and the reconciliation would still balance.
SCREEN: check
HEADING: Site verification before opening
- Scope | Dampers, doors, detection, lighting, gases, lifts | medical gas zone valves and alarms
- Result | 3,741 assets; 98.6% as recorded | Ninety-eight point six per cent
- Corrections | Fifty-three, mostly damper references | Fifty-three were corrected
- Timing | A corridor and a ladder, not a ward | it is a corridor and a ladder

## 07 Load through the integration framework
BAR: Load via the framework
NARRATION:
The load goes through the standard Maximo Manage integration framework: object structures, exposed as enterprise services, with file import or the REST API. Typical installations include object structures for locations and assets, but confirm the names in your own environment and release. Many teams also use MxLoader, Bruno Portaluri's free Excel-based tool built on the same framework, for test loads and smaller corrections.

The order of the load steps matters. Classifications and attributes go first, then any location changes, then assets, then specifications, and then documents. Each step is reconciled before the next. Three months before handover, a full dry run into a test environment proves the route, the timing and the checks, and the production load repeats exactly the same steps.
QUESTION: Why not just key the last few hundred assets in by hand?
Because a manual load leaves no evidence. A framework load gives you counts, errors and a reconciliation you can show anyone who asks, and the same route can be used again for the next building.

Each load step produces a small reconciliation: records sent, records accepted, records rejected with the reason, and a count check in Maximo afterwards. Those reconciliations are kept with the project records, so the handover itself has an audit trail.
SCREEN: flow
HEADING: Framework load, in order
- Framework | Object structures, enterprise services, REST API | object structures, exposed as enterprise services
- MxLoader | Bruno Portaluri's free Excel-based tool | Bruno Portaluri's free Excel-based tool
- Order | Classes, locations, assets, specs, documents | The order of the load steps matters
- Dry run | Full rehearsal three months before handover | a full dry run into a test environment

## 08 Maintenance, documents, audit
BAR: Maintenance, docs, audit
NARRATION:
Planned maintenance is built per class from the task standard, with the version recorded and a criticality code on each. Statutory and safety-critical tasks are flagged. First due dates come from the commissioning dates in drop three, so the new block does not open with every task overdue on its first morning.

Every commissioning certificate and test report is attached to its asset, with a controlled document type. Bulky manuals are linked at system level instead of being copied onto every asset. As a result, finding the commissioning certificate for any damper now takes about a minute.

And before any operational data is created, eAudit is switched on for the key objects and attributes, so the building's history is complete from its very first day. This is the one moment you can get a perfectly clean audit trail, with no gap before it, so do not waste it.
SCREEN: window
HEADING: Ready on day one
- Planned maintenance | From the task standard, first due from commissioning | First due dates come from the commissioning dates
- Documents | Certificates on assets, manuals at system level | Bulky manuals are linked at system level
- eAudit | On before any operational data | eAudit is switched on

## 09 Close
BAR: Close
NARRATION:
Opening day at the Larch Wing looked rather different from that hard drive full of PDFs. Every asset had a valid location. Mandatory fields were at ninety-eight point seven per cent. Every safety-critical asset was verified on site. Ninety-six per cent of certificates were linked. Every statutory task was active on day one. And the reconciliation showed no unexplained differences.

So put your asset information requirements in the contract, early. Score every drop and send it back. And verify on site, and switch on audit, before the doors open. The article on the topic page at scaitechs.com has the full worked example, including the requirements table, the scoring query and the guidance summary. That completes this run of worked examples in the series.

Thank you for watching this episode. The presenter and voice are AI-generated, and Hollowfern General Hospital, the Larch Wing and Quillfield Build are invented. This video is general information only, not professional or legal advice, as at December twenty twenty-six. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice, and all companies, people, sites and figures are synthetic.
SCREEN: cards
HEADING: Three takeaways
- Contract | Requirements in the contract, early | put your asset information requirements
- Score | Every drop scored and returned | Score every drop and send it back
- Before opening | Verify on site and switch on audit | before the doors open

## SHORT
HOOK: Eleven thousand PDFs, or a hospital block ready in Maximo on day one?
NARRATION:
Picture opening day of a brand-new hospital ward block, with a hard drive of eleven thousand PDFs called O and M final, final, version three. A fictional estates team at Hollowfern General Hospital wanted something better: on day one, everything needed to maintain the building safely should be in Maximo Application Suite 9.2, linked to the right assets and spaces.

They started eighteen months early. Asset information requirements went into the contractor's contract: sixty-four classes, mandatory fields for each, the estate's own location references, and no personal or patient data. They created the floors, rooms, fire compartments and ventilation zones in Maximo in advance, so the contractor could not invent its own codes and every asset had a real room to point to.

Then they scored every data drop and sent it back within ten working days. Drop one had sixty-one per cent of mandatory fields complete and fifteen per cent of certificates linked. Drop three reached ninety-eight point seven per cent complete, with ninety-six per cent of certificates linked. Fast, objective feedback did the teaching, because the contractor could see exactly which lines to fix in each drop.

Two months before opening, they verified three thousand seven hundred and forty-one safety-critical assets on site, while it was still a construction site. After opening, every check competes with patient care. The load went through the standard integration framework, with a full dry run first. And eAudit was switched on before any operational data existed, so the history is complete from day one. On opening day, every statutory task was active, with first due dates taken from the commissioning dates rather than all falling due at once.

The article on the topic page at scaitechs.com has the full worked example. This is general information, not legal advice, and every organisation and number is invented.
SCREEN: flow
HEADING: Handover done early
- Requirements | In the contract eighteen months early | They started eighteen months early
- Scoring | Drop one 61%, drop three 98.7% | Drop three reached ninety-eight point seven
- Before opening | Verify on site, audit on | eAudit was switched on before any operational data

## REEL
HOOK: Read a damper label above a critical care bed? Do it before opening.
NARRATION:
A fictional hospital verified three thousand seven hundred and forty-one safety-critical assets in its new ward block two months before opening, while it was still a construction site. Dampers, fire doors, detection, emergency lighting, medical gas valves and lifts. Fifty-three records were corrected, mostly damper compartment references and access panel details. After opening, every check competes with patient care. Before opening, it is a corridor and a ladder, so do the checks while access is still easy. The full worked example is on the topic page at scaitechs.com, and this is general information, not legal advice.
SCREEN: cards
HEADING: Verify before the wards open
- Scope | 3,741 safety-critical assets | three thousand seven hundred and forty-one
- Why now | Before opening, a corridor and a ladder | it is a corridor and a ladder

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
Maximo Application Suite 9.2 | Maximo Application Suite nine point two
Maximo Manage | Maximo Manage
eAudit | E audit
MxLoader | M X Loader
REST API | rest A P I
ISO 19650 | I S O nineteen six five oh
NHS | N H S
HTM | H T M
O and M | O and M
Hollowfern | Hollow-fern
Quillfield | Quill-field
scaitechs.com | Sky Tecks dot com

## CHANGES
- R12: canonical topic-folder text 1PaEI3EOBHYIPuQ9f_JcHM0q7AFJANme6 (BSAD Ep08 New Hospital Block Handover/v2); READY copy 1xmTxqXt6aKrUwsazSTLD3-jy2fpYI8od superseded and not used. "v2 alt (worker B)" folder ignored.
- Converted to R01: nine chapters 01-09, one SCREEN each, challenger lines as QUESTION lines, Ada lines folded into narration.
- Narration lengthened to about 1,900 spoken words from content already in the episode: compartment query use, location rule for drops, payment-milestone rationale, subcontractor duplicate tags, corrections fed back through staging, reuse of the framework route.
- Gemini Ep08 (1FwSI1S8otbTVMkGvg7_AhTAS2tomoZqW) ACCEPTED: "e-audit" changed to eAudit in all text; spoken form "E audit" in PRONUNCIATION.
- GeminiTech Ep08 (1vZxQX0sUcycOc-WXqZ9x-owsbmuOt91e): GREEN, no points to apply.
- Series rejections held: Building Safety Regulator standalone since 27 January 2026 (GOV.UK); eAudit set per attribute (IBM docs); "2026 is in the future" rejected, the episode is dated December 2026.
- MxLoader credited to Bruno Portaluri; integration object structure names hedged "confirm the names in your own environment and release".
- No 1-4 word stand-alone sentences ("Five things." style replies merged); full R01 disclaimer at close; website line points to the topic page at scaitechs.com.
- Ep05/Ep07 step-numbering defect does not apply to this episode.
