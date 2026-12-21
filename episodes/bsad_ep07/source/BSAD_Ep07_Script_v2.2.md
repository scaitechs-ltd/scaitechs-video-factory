---
clearance: public
title: BSAD_Ep07 long-video script v2.2
episode: BSAD_Ep07
source_article: BSAD_Ep07_Article_v2.0 (Worked Example: Asset Register Verification During an FM Mobilisation)
author: Flavio Negri
review: R12 rebuild in R01 format from the canonical topic-folder v2.0 (not the worker B copy); numbered items checked for consecutive numbering. Gemini, check the sampling arithmetic (88.2 per cent, n 1,770, about plus or minus 1.5 points), the accuracy versus completeness figures, the MRI Evolution mobile line and that Corvel Facilities, Tamsin Quay Estates and all figures read as synthetic.
version: v2.2
supersedes: BSAD_Ep07_Script_v2.1.md | 1XUZD6Y8oNotanxpAzPBHbYy72BXWeROX
date: 2026-12-21
changes_p2: "spoken episode number removed (episode seven) - house rule, no episode numbers in public content | Go-Live capitalised where used as a noun"
---
# Worked Example: Asset Register Verification During an FM Mobilisation in MRI Evolution

WORDS: 1796

## 01 Twelve weeks, seventeen spreadsheets
BAR: 12 weeks, 17 spreadsheets
NARRATION:
I'm Ada, an AI-generated presenter, and you are watching Building Safety and Asset Data, with a worked example. Imagine you have just won a five-year FM contract. The champagne is still cold, and someone hands you the outgoing provider's asset register, delivered as seventeen separate spreadsheets.

Our fictional provider, Corvel Facilities, has won a hard FM contract for a fictional property owner, Tamsin Quay Estates. There are seventy-two buildings: forty-one offices, twenty-six retail units, a logistics shed, two ancillary buildings, and two mixed-use towers with flats above commercial floors. Corvel runs MRI Evolution as its CAFM system. It has twelve weeks to be ready, with planned maintenance running from day one.

The handover spreadsheets are inconsistent, partly out of date, and classified in a different way from Corvel's standard. Some columns are blank, colours mean different things on different tabs, and some cells simply say see notes, with no notes anywhere. Nobody at the outgoing provider is available to explain any of it.
QUESTION: Can't we just load it and tidy up after Go-Live?
You could do that, and many providers do. But on day one you would own every duplicate, every missing asset and every wrong date as if they were your own mistakes, because from day one, contractually, they are.
SCREEN: cards
HEADING: Tamsin Quay Estates, synthetic
- Portfolio | 72 buildings including two mixed-use towers | seventy-two buildings
- Timescale | Twelve weeks; maintenance from day one | twelve weeks to be ready
- Handover | Seventeen inconsistent spreadsheets | seventeen separate spreadsheets
- Risk | Day one, every error is yours | from day one, contractually, they are

## 02 Who is responsible for what
BAR: Who is responsible for what
NARRATION:
First, the roles, because they shape everything else. Both towers are over eighteen metres with flats inside, so they are higher-risk buildings. In this synthetic scenario, the owner is the principal accountable person for each tower. Corvel is a contractor, not an accountable person. But the owner will rely on Corvel's records for its golden thread information, which must be kept digitally, securely, and be available on request. The Building Safety Regulator, a standalone body since January twenty twenty-six, can ask for it.

So the two towers set the standard of evidence for the whole mobilisation. And the contract should say exactly what the owner receives from Corvel, in what format, and how often, so that nobody discovers the gap on the day the regulator asks. In this example the contract schedule names the extract, the fields in it, the frequency, and the format of the final export at the end of the contract.
QUESTION: And what about the other seventy buildings?
Those buildings are outside that regime, but fire safety law still applies to every one of them. They get the same data standard as the towers, with the verification effort scaled to the risk, and that distinction is written into the mobilisation plan so it is a decision, not an accident.
SCREEN: cards
HEADING: As at December 2026, England
- Towers | Higher-risk: 18 m or 7 storeys, with homes | Both towers are over eighteen metres
- Owner | Principal accountable person for each tower | the owner is the principal accountable person
- Corvel | Contractor whose records support the thread | Corvel is a contractor
- Other buildings | Same standard, effort scaled to risk | scaled to the risk

## 03 Profile in week one
BAR: Profile in week one
NARRATION:
In week one, every spreadsheet goes into one staging table, and it gets profiled before anyone designs a load. The results are sobering for everyone involved. There are twenty-one thousand six hundred rows. Nearly a thousand have no building at all. There are seventeen hundred and twenty different ways of describing asset types. Almost three thousand rows look identical, with the same description, building and floor. And more than five thousand have a last service date over two years old.

The profile also finds two hundred and twelve rows with a resident's name or flat number typed into a description, such as a note that a named resident's door sticks. Those are cleansed in staging, before anything goes near the target system. Personal data has no place in an asset register. Locations stay at floor or space level, and nobody's name travels into the new system.
QUESTION: How long does all that profiling take?
It takes a couple of days, with a few queries on a staging copy. It is the cheapest week of the whole mobilisation, and it shapes every decision that comes after it, from the class mapping to the survey plan.

The profile also tells you where to send people first. The buildings with the most missing locations and the oldest service dates go to the top of the survey list, and the towers go there regardless.
SCREEN: window
HEADING: Week-one profile, synthetic
- Volume | 21,600 rows; nearly 1,000 with no building | twenty-one thousand six hundred rows
- Types | 1,720 different descriptions | seventeen hundred and twenty different ways
- Duplicates and age | About 3,000 identical; 5,000 stale | Almost three thousand rows look identical
- Personal data | 212 rows cleansed in staging | two hundred and twelve rows

## 04 Map to the standard, build locations first
BAR: Map, then locations first
NARRATION:
Next, the seventeen hundred and twenty descriptions are mapped to Corvel's standard classes. Four different spellings of fire door become one class, with the fire rating held as an attribute. Taps and basins are not assets at all, because they are covered by tasks at space level. Every class carries a task standard reference and a criticality code. Anything that cannot be mapped goes to an engineer for review, with a target of zero unmapped rows by week four.
QUESTION: Why not keep the old provider's classes, since it would be faster?
It would be faster this week, but slower for five years. Your task standard, your reports and your pricing all hang off your own classes. Keep the old type text as a reference attribute, so you can always trace a record back to the spreadsheet it came from.

Then comes the location structure, built before a single asset is loaded. Sites, buildings and floors come first, and for the towers, individual spaces as well. The common parts are kept separable from the commercial floors, so the owner can see exactly the parts it is accountable for. Assets hang from locations, so if the locations go in first and reconcile cleanly, half your asset problems never happen.
SCREEN: flow
HEADING: Classes, then locations
- Mapping | Four fire door spellings become one class | Four different spellings of fire door
- Not assets | Taps and basins as space-level tasks | Taps and basins are not assets
- Trace back | Old type text kept as attribute | Keep the old type text
- Locations first | Common parts separable in the towers | The common parts are kept separable

## 05 Verify by risk
BAR: Verify by risk
NARRATION:
Now the site work begins. Every safety-critical asset in the two towers is checked on site for existence, location, identity and condition. MRI Software's public product listing mentions native mobile apps, including one for asset verification, so confirm what your own licence and release include. Everywhere else, the team checks a ten per cent random sample of register rows.

In the towers, eleven hundred records were checked. Nine hundred and thirty-eight were exactly as recorded. A hundred and two were in the wrong place, sixty-four could not be found, and seventy-six assets were on site but missing from the register altogether.

That gives two different numbers, and both matter. Record accuracy asks, of the records we checked, how many were right, and the answer is eighty-five per cent. Register completeness asks, of the assets actually there, how many the register knew about, and the answer is ninety-three point two per cent.
QUESTION: Why not just report one accuracy figure?
Because one number hides the assets you have never heard of. An accurate list that is missing seventy-six fire safety assets is not a list you want to defend in front of an owner or a regulator.
SCREEN: code2
HEADING: Two numbers, not one
- Record accuracy | 938 of about 1,100 checked: 85% | Record accuracy asks
- Register completeness | Assets on site the register knew: 93.2% | Register completeness asks
- Missing assets | 76 found on site, not on register | seventy-six assets were on site

## 06 How sure is the sample?
BAR: How sure is the sample?
NARRATION:
For the other buildings, the sample says eighty-eight point two per cent of records are accurate. But how sure can we be of that figure? With a simple random sample of seventeen hundred and seventy records, the ninety-five per cent margin is about plus or minus one and a half points. So the true figure is somewhere between about eighty-seven and ninety per cent. That is good enough to plan the corrections, and to tell the owner honestly how far to trust the rest of the register.

There is one important warning. The formula only works if the sample is genuinely random, drawn by row from the register. If the surveyors only visit the buildings near the car park, the maths still produces a number, but it is the wrong number, and it will look just as convincing as the right one.

In the towers, no interval is needed, because every safety-critical record was checked. That is the point of risk-based verification: certainty where the stakes are highest, and an honest estimate everywhere else.
SCREEN: window
HEADING: Sampling the rest
- Estimate | 88.2% accurate from 1,770 records | eighty-eight point two per cent
- Margin | About plus or minus 1.5 points | plus or minus one and a half points
- Warning | Random by row, not by convenience | genuinely random, drawn by row
- Towers | Full check, no interval needed | no interval is needed

## 07 Load in waves, generate the maintenance
BAR: Load in waves
NARRATION:
Loading runs in five waves, numbered consecutively. Wave one is the locations. Wave two is the verified tower assets. Waves three, four and five cover the rest of the estate: offices, then retail and logistics, then late finds. Each wave is reconciled before the next one starts, with counts, keys, and business checks such as every tower having its dry riser inlets and outlets.

Planned maintenance is generated per class from the task standard, not copied from the outgoing provider's schedules. Last-done dates are carried across only where they were verified. Otherwise, the first visit is a baseline inspection, which records the condition and confirms the asset before the regular cycle begins.

Then the team ran a dry run of the first month's work. The first run put eleven hundred and forty tasks into week one, because so many dates were stale. Spreading the baseline inspections over eight weeks brought the peak down to three hundred and ten.
QUESTION: Isn't spreading them out a compliance risk?
It is a decision, and it should be agreed with the owner and the engineering lead, with the safety-critical baselines scheduled first. A wall of overdue tasks that nobody can deliver is the bigger risk, because it hides the work that really matters.
SCREEN: flow
HEADING: Five waves and a dry run
- Waves | 1 locations, 2 towers, 3 to 5 the rest | Wave one is the locations
- Reconcile | Counts, keys and business checks per wave | Each wave is reconciled
- Generated PM | From the task standard, not copied | generated per class from the task standard
- Peak | 1,140 tasks in week one became 310 | eleven hundred and forty tasks

## 08 Day one and the owner's pack
BAR: Day one, owner's pack
NARRATION:
Day-one rules keep the register clean from the start. Statutory and safety-critical tasks need a result: pass, fail or no access. Every failed inspection creates a linked follow-on task. Certificates are attached to the task or the asset. And there is no free-text asset creation on site, because new finds go through a found-asset request that is reviewed every week.

Finally, there is the owner's pack. Every month, Corvel sends a CSV extract and a Microsoft Power BI summary for the towers, covering statutory task status, failures and remedial work, and data quality measures, with no personal data. At the end of the contract there is a full export, in an open format. The owner stays responsible for its own duties, and Corvel makes sure the evidence is there.
QUESTION: What if the owner asks for something that isn't in the pack?
Then you agree it with the owner, and add it. The pack is a living schedule in the contract, not a one-off report, and it should be reviewed at every contract meeting. That way, the evidence the owner needs grows with the questions it is asked.
SCREEN: check
HEADING: Day-one rules
- Results | Pass, fail or no access required | pass, fail or no access
- Follow-on | Every failure creates a linked task | creates a linked follow-on task
- Found assets | Weekly reviewed request, no free text | found-asset request
- Owner's pack | Monthly extract and summary, no personal data | the owner's pack

## 09 Close
BAR: Close
NARRATION:
Twelve weeks later, Corvel went live with a register it could stand behind. Every asset had a valid location. Every safety-critical asset in the towers was verified on site. Seventeen hundred and twenty descriptions were reduced to a hundred and ninety-six standard classes. Duplicates were down to fourteen still open for review. And there was no personal data in the register.

So profile in week one. Verify by risk, and sample at random. And report accuracy and completeness separately. The article on the topic page at scaitechs.com has the full worked example, including the survey tables and the sampling maths. Next in the series: handing over a new hospital block into Maximo Application Suite 9.2.

Thank you for watching this episode. The presenter and voice are AI-generated, and Corvel Facilities and Tamsin Quay Estates are invented. This video is general information only, not professional or legal advice, as at December twenty twenty-six. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice, and all companies, people, sites and figures are synthetic.
SCREEN: cards
HEADING: Go-Live, synthetic
- Locations | Every asset with a valid location | Every asset had a valid location
- Classes | 1,720 descriptions to 196 classes | a hundred and ninety-six standard classes
- Takeaways | Profile early, verify by risk, two numbers | report accuracy and completeness separately

## SHORT
HOOK: You've won the contract, and the register arrives as seventeen spreadsheets.
NARRATION:
A fictional FM provider, Corvel Facilities, has twelve weeks to mobilise a contract for seventy-two buildings, including two high-rise towers with flats. It runs MRI Evolution as its CAFM system. The outgoing provider's asset register arrives as seventeen inconsistent spreadsheets.

In week one, everything goes into one staging table and gets profiled. Twenty-one thousand six hundred rows. Seventeen hundred and twenty different ways of describing asset types. Almost three thousand rows that look identical. And two hundred and twelve rows with a resident's name or flat number in a description, which are cleansed before anything reaches the new system.

Then verification is planned by risk. In the two towers, every safety-critical asset is checked on site. Everywhere else, a ten per cent random sample. In the towers, eighty-five per cent of the records checked were right, but seventy-six assets were on site and missing from the register altogether. That gives two numbers: record accuracy of eighty-five per cent, and register completeness of ninety-three point two per cent. Report only one of those numbers, and you hide the assets that nobody knew about.

For the other buildings, a random sample of seventeen hundred and seventy gives eighty-eight point two per cent, plus or minus about one and a half points, but only if the sample is truly random, not just the buildings near the car park.

Planned maintenance is then generated from Corvel's own task standard, not copied from the old schedules, and the baseline inspections are spread over eight weeks so week one is not a wall of overdue tasks.

Twelve weeks later, every asset had a valid location, and the towers were fully verified. The article on the topic page at scaitechs.com has the full worked example. This is general information, not legal advice, and every organisation and number is invented.
SCREEN: cards
HEADING: Mobilisation, synthetic
- Profile | Week one, staging table only | everything goes into one staging table
- Verify by risk | Towers in full, sample elsewhere | every safety-critical asset is checked on site
- Two numbers | Accuracy 85%, completeness 93.2% | register completeness of ninety-three point two

## REEL
HOOK: Eighty-five per cent accurate, and seventy-six fire safety assets missing.
NARRATION:
A fictional FM provider checked every safety-critical asset in two high-rise towers during a contract mobilisation. Eighty-five per cent of the records checked were right. But seventy-six assets were found on site that the register did not know about at all. That is why you report two numbers: record accuracy, and register completeness. One accuracy figure hides the assets you have never heard of. Verify by risk, sample the rest at random, and report both numbers. The full worked example is on the topic page at scaitechs.com, and this is general information, not legal advice.
SCREEN: code2
HEADING: Accuracy is not completeness
- Accuracy | 85% of checked records right | Eighty-five per cent of the records
- Completeness | 76 assets missing from the register | seventy-six assets were found on site

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
FM | F M
MRI Evolution | M R I Evolution
MRI Software | M R I Software
CSV | C S V
PM | P M
Microsoft Power BI | Microsoft Power B I
Corvel | Cor-vel
Tamsin Quay | Tamsin Key
scaitechs.com | Sky Tecks dot com

## CHANGES
- R12: canonical topic-folder text 1Y5RPe7hlzMAiAzzMDd4yhPUMBmBOKKZx (BSAD Ep07 FM Mobilisation Verification/v2); READY copy 1dG50DiVUj-IHSs77bcz77fJb35c6Foi- superseded and not used. "v2 alt (worker B)" folder and duplicate folder 17OubP4bWZx8Rdzk_MypJ2SGZRx64ERzq ignored.
- Step numbering fixed: v2.0 load waves were labelled wave 0, wave 1 and waves 2 to 4 (and the R12 brief reports a one, two, three, five skip in the superseded copy). v2.1 numbers the five waves consecutively, wave one to wave five, in narration and on screen; chapters run 01-09 with no gaps.
- Converted to R01: nine chapters 01-09, one SCREEN each, challenger lines as QUESTION lines, Ada lines folded into narration.
- Narration lengthened to about 1,900 spoken words from content already in the episode: full portfolio breakdown, contract-pack rationale, personal-data example, trace-back attribute, convenience-sample warning, wave contents, owner's pack review.
- MRI Evolution mobile app line hedged: "MRI Software's public product listing mentions..., confirm what your own licence and release include".
- No Gemini review supplied for Ep07. Series rejection held: the Building Safety Regulator has been standalone since 27 January 2026 (GOV.UK).
- No 1-4 word stand-alone sentences ("As seventeen spreadsheets.", "You could." merged); full R01 disclaimer at close; website line points to the topic page at scaitechs.com.
