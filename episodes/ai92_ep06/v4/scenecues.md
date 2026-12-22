---
title: AI92 Reliability Strategies 9.2, scene cues v4.0 (Visual Standard v3, engine v3)
clearance: public
source: rewrite 22 Dec 2026 (narration written fresh; narration.md is generated from this file)
presenter: Ada (AI-generated presenter, CAFM/EAM)
author: Flavio Negri
identity: "motif=exploded mechanical drawing lines; title_sequence=exploded-view assembly; chapter_card=blueprint unroll; diagram_style=exploded component view + RPN heatmap; progress=bolt-tightening ring; accent=#2E7D32 engineering green; hero=one pump exploding into 119 failure-mode tiles that sort into an RPN heatmap, four survive"
---

# 119 Failure Modes for One Pump: Reliability Strategies in Maximo Application Suite 9.2, End to End

**Series:** Maximo Application Suite 9.2 and AI. **Presenter:** Ada (AI-generated, labelled on screen). **Challenger:** generic viewer-question voice `[CHALLENGER]`.
**Facts:** library counts, RPN bands and error codes come from a practitioner lab on IBM Community (Nov 2026; Manage 9.2 with Reliability Strategies 9.2), labelled "practitioner lab" on screen. Simulated screens labelled "Simulated". No episode numbers on screen.
**Accent:** engineering green #2E7D32; RPN colours Low #2E7D32, Medium #E0A100, High #C62828; blueprint blue #0B3D66 background.

**Visual families (addendum 22 Dec 01:40):** every scene carries `family=drawn|photo|slide`. drawn = new v3 drawn scenes; photo = real photo or B-roll with slow Ken Burns (stock query in `kw`, drawn `fallback` if no licence-safe asset); slide = version-1-style multi-box slides, now animated (boxes enter one by one, highlight moves, boxes slide or scale). Never more than two scenes in a row from one family; presenter and PiP moments sit over real photos.

---

## 0. Hook

[[T01 hook_burst | id=S01 | layout=hook_exploded | text="119 failure modes. One pump." | broll="Drawn plate: a centrifugal pump in blueprint style that explodes into 119 small tiles" | motion="pump bursts into tiles at 1.0 s; tiles swirl; counter 119; at 4.0 s all but four tiles fade" | beats=0.6;1.6;3.0;4.2 | sfx=whoosh | lower_third="Practitioner lab, IBM Community, Nov 2026" | family=drawn]]
**NARRATION:** IBM's reliability library gives one water pump a hundred and nineteen failure modes.
[[+ step=2 | motion="four tiles remain lit"]]
The finished strategy kept four. Choosing those four is the whole job.
[[PH photo | id=S02 | pip=Ada | layout=photo_pip_intro | lower_third="Ada, AI-generated presenter, SCAITECHS Academy" | text="AI-generated presenter" | photo="Workshop bench with a disassembled pump" | kw="disassembled pump workshop bench" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 105%; Ada name card and AI label slide in over the photo" | family=photo | fallback="Drawn illustration in episode style: AI-generated presenter"]]
**ADA:** I'm Ada, an AI-generated presenter.
[[TS title_slide | id=S03 | layout=title_exploded | text="Reliability Strategies in nine point two, end to end" | series="Maximo Application Suite 9.2 and AI" | motion="title assembles from exploded letter parts" | beats=0.5;1.5;2.5 | family=drawn]]
Today we take one pump through Reliability Strategies in Maximo Application Suite nine point two, from the library to draft PMs, including the button IBM's documentation says isn't there yet.

---

## 1. What you'll get

[[CW chapter_wipe | id=S04 | chapter=1 | part=1 | text="What you'll get" | hold=0.6 | sfx=whoosh | motion="blueprint unroll wipe"]]
[[T13 checklist | id=S05 | layout=roadmap_boxes | text="Six parts" | items="Library and words; What 9.2 added; From 119 to 4; Duty and standby; Asset or location; Traps from the lab" | motion="version-1-style boxes slide in one by one; a highlight frame moves box to box as each is named; boxes scale up slightly when lit" | beats=0.8;1.8;2.8;3.8;4.8;5.8 | family=slide]]
**ADA:** Six parts. The library and its vocabulary. What nine point two added.
[[+ step=3 | motion="bolts 3-4"]]
A worked cut from a hundred and nineteen failure modes to four. The duty and standby trap.
[[+ step=5 | motion="bolts 5-6"]]
Asset or location. And the traps a practitioner found when they ran it end to end.

---

## 2. The library and its words

[[CW chapter_wipe | id=S06 | chapter=2 | part=2 | text="The library and its words" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S07 | layout=photo_full | text="A library of failures" | photo="Long shelves of technical binders in an engineering office, shallow depth of field" | kw="technical binders shelves; engineering manuals library" | src="Pexels or Unsplash" | motion="slow dolly along the shelves" | family=photo | fallback="Drawn illustration in episode style: A library of failures"]]
**ADA:** Reliability Strategies starts from an IBM library of asset types, each with failure modes, mitigation activities and boundaries, across operating contexts.
[[+ step=2 | motion="counter overlay: 10,000+ failure-mode rows in the picker"]]
In the lab we'll follow, the failure-mode picker showed more than ten thousand rows, and the pump configuration alone carried a hundred and nineteen failure modes and ten mitigation activities.
[[T04 architecture | id=S08 | layout=arch_exploded | text="The vocabulary" | steps="Failure mode = component + mechanism + influence; Action = task + time or meter frequency; Mitigation activity = actions scheduled together; Job plan and PM come from the activity" | motion="exploded view: component, mechanism and influence parts fly together into one failure-mode block; actions group into an activity; arrow to job plan and PM" | beats=0.8;2.0;3.2;4.4 | family=drawn]]
Thirty seconds of vocabulary saves hours of confusion. A failure mode is a component, a mechanism and an influence. Bearing, wear, lack of lubrication.
[[+ step=2 | motion="action blocks"]]
An action is a task with a frequency, by time or by meter.
[[+ step=3 | motion="actions group"]]
A mitigation activity groups the actions you'd schedule together.
[[+ step=4 | motion="arrow to job plan and PM"]]
And the mitigation activity is where job plans and PMs come from.
[[T11 pitfall | id=S09 | layout=pitfall_flip | text="Trap: the library lives in IBM's cloud" | fix="Plan network access, even on premises" | motion="cloud icon above an on-prem server rack; dotted link shakes; flips to an approved firewall rule" | family=slide]]
One architecture point before you start. The library is read-only content from an IBM cloud service. Even if Maximo runs on your own servers, it needs to reach that service.
[[+ step=2 | motion="firewall rule card"]]
Raise the firewall request early. On a locked-down network it can take longer than the whole pilot.

---

## 3. What nine point two added, and one honest caveat

[[CW chapter_wipe | id=S10 | chapter=3 | part=2 | text="What nine point two added" | hold=0.6 | sfx=whoosh]]
[[T07 comparison | id=S11 | layout=compare_split | text="Before and with 9.2" | cols="Before; Reliability Strategies 9.2" | rows="Strategies on assets / Also on locations, with implementation tracking; Job plans built by hand / Job plans, PMs and master PMs from mitigation activities; No overview / Implementation dashboard: coverage and gaps" | motion="right column slides in row by row" | beats=1.0;2.5;4.0 | family=slide]]
**ADA:** Reliability Strategies nine point two was released on the twenty-fifth of June. First, you can apply strategies to locations, and track implementation against them.
[[+ step=2 | motion="row 2"]]
Second, you can create, manage and link job plans, PMs and master PMs directly from mitigation activities.
[[+ step=3 | motion="row 3"]]
And an implementation dashboard shows coverage and gaps.
[[+ step=4 | motion="dashboard thumbnail: coverage 34%, gaps highlighted"]]
That dashboard is the first thing your reliability lead will open every Monday,
[[+ step=5 | motion="'define coverage' chip"]]
so decide now what coverage means for you: every critical location with a complete strategy, or every class with at least one.
[[T12 code | id=S12 | layout=code_editor | lang=text | text="AI in the loop: the fmea template" | label="IBM Docs, checked 22 Dec 2026" | motion="template card: fmea -> gpt-oss-120b; suggestion chips for boundary and failure list appear, each with 'review' button" | beats=1.0;2.5;4.0 | family=drawn]]
There's AI here too. The AI Service's F M E A template suggests boundaries and failure lists, and IBM's documentation now points that template to gpt-oss one-twenty-b.
[[+ step=2 | motion="'review' buttons pulse"]]
Treat the suggestions like a junior engineer's first draft: useful, fast, and checked before anyone relies on them.
[[T15 challenger | id=S13 | who=[CHALLENGER] | text="So I can generate PMs on nine point two today?" | motion="card from the right" | family=drawn]]
**[CHALLENGER]:** So I can generate PMs from a strategy on nine point two today?
[[PH photo | id=S14 | pip=Ada | layout=photo_pip | text="Docs and behaviour disagree" | photo="Engineering drawing of a pump on a workbench, pencil" | kw="engineering drawing workbench pencil" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; Ada PiP lower right; overlay builds: two cards: 'IBM Docs: Manage 9.3, completed strategy' and 'Practitioner lab: Manage 9.2, draft strategy, it worked'; a 'confirm for your build' stamp lands between" | beats=1.0;2.5;4.0;5.5;7.0 | family=photo | fallback="Drawn illustration in episode style: Docs and behaviour disagree"]]
**ADA:** Here's the honest caveat. According to the practitioner's write-up, IBM's documentation places job plan and PM generation from a mitigation activity in Manage nine point three, on a completed strategy.
[[+ step=2 | motion="first card: 'IBM Docs, as reported'; 'not independently confirmed' chip"]]
We couldn't confirm that page ourselves, so treat it as reported.
[[+ step=3 | motion="second card"]]
The practitioner lab did it on nine point two, in a draft strategy, and it worked.
[[+ step=4 | motion="stamp"]]
Even the final status name differs: the documentation says active, the lab screens say complete.
[[+ step=5 | motion="'test in your build' banner"]]
So test it in your own build, on a copy of real data, before you plan a whole programme around one button.

---

## 3B. Profile one class first

[[CW chapter_wipe | id=S14b | chapter=3B | part=3 | text="Profile one class first" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S14c | layout=arch_pipeline | text="One class, one baseline" | steps="Replica, not production; Read-only queries; Four counts; Stored with the date" | motion="four blocks connect left to right along a pipe; a padlock marks read-only; a date stamp lands on the last block" | beats=1.0;2.0;3.0;4.0 | family=drawn]]
**ADA:** Before you open the library, profile the class you'll pilot, with read-only queries on a replica. Four counts are enough.
[[T13 checklist | id=S14d | layout=check_list | text="Four baseline counts" | items="Active PMs, and whether each sits on an asset, a location or a route; Distinct job plans used by the class; PMs that generated no work in two years; Closed corrective work with failure codes" | motion="items tick; each shows a simulated number" | sfx=tick | family=slide]]
Active PMs on the class, and whether each sits on an asset, a location or a route.
[[+ step=2 | motion="item 2: 14 job plans"]]
How many distinct job plans the class uses. More than five for one plant type usually means copies made site by site.
[[+ step=3 | motion="item 3"]]
PMs that generated no work at all in two years.
[[+ step=4 | motion="item 4"]]
And the share of closed corrective work with failure codes, because that's the evidence you'll score occurrence against.
[[KT kinetic | id=S14e | layout=kt_block | text="Store it with the date." | motion="calendar stamp lands on a results sheet" | family=drawn]]
Store the results with the date. They're your baseline, and in a year they're the only proof the strategy changed anything.

## 4. From 119 to 4

[[CW chapter_wipe | id=S15 | chapter=4 | part=3 | text="From 119 to 4" | hold=0.6 | sfx=whoosh]]
[[T12 code | id=S16 | layout=code_formula | lang=text | text="RPN = S x O x D" | label="Each score 1 to 10" | motion="three number dials spin and multiply into one RPN counter" | beats=1.0;2.0;3.0 | family=drawn]]
**ADA:** Now the cut. Each failure mode gets three scores from one to ten: severity, occurrence and detectability.
[[+ step=2 | motion="numbers multiply"]]
Multiply them, and you get a risk priority number between one and a thousand.
[[PH photo | id=P15 | layout=photo_band | text="Scoring in the room" | photo="Workshop table with printed failure lists and coloured pens, hands only" | kw="workshop table printed lists pens hands" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 107%, slow drift" | family=photo | fallback="Drawn illustration in episode style: Scoring in the room"]]
**ADA:** In the workshop, that means three people agreeing three numbers, one failure mode at a time.
[[T10 risk_heatmap | id=S17 | layout=heatmap_bands | text="RPN bands used in the lab" | motion="119 tiles drop into three bands: Low 1-99 green, Medium 100-199 amber, High 200-1000 red; most land in Low" | beats=1.0;2.0;3.0;4.0 | family=drawn]]
The lab used three bands. Low, from one to ninety-nine. Medium, a hundred to a hundred and ninety-nine.
[[+ step=2 | motion="High band fills"]]
And high, from two hundred up.
[[+ step=3 | motion="most tiles in Low fade back"]]
Most library modes simply don't apply to your duty, your environment or your design. Those go first, with a reason.
[[+ step=4 | motion="four tiles stay: oil, bearings, seal, impeller"]]
The lab kept four: oil degradation, bearings, the mechanical seal, and the impeller.
[[T09 chart | id=S18 | layout=chart_duo | text="Initial vs final RPN, lab pump" | motion="paired bars: oil 336 to 84; bearings 168 to 84; seal 162 to 54; impeller 75 to 45" | beats=1.0;2.0;3.0;4.0 | family=drawn]]
Then each mitigation activity brings the number down. The final number is the risk you expect once the activity is in place. Oil, from three hundred and thirty-six to eighty-four.
[[+ step=2 | motion="bearings bar"]]
Bearings, a hundred and sixty-eight to eighty-four.
[[+ step=3 | motion="seal and impeller bars"]]
The seal, a hundred and sixty-two to fifty-four. The impeller, seventy-five to forty-five.
[[T11 pitfall | id=S19 | layout=pitfall_shake | text="Trap: the final RPN is your forecast" | fix="Review every severity 9 or 10 on its own, whatever its RPN" | motion="calculator icon shakes; flips to a red 'S=9' card held apart" | family=slide]]
Two warnings from the lab. Maximo multiplies the scores, but it doesn't check them. The final number is your forecast, not something Maximo derived from the actions.
[[+ step=2 | motion="S=9 card glows"]]
And look at every severity of nine or ten on its own, whatever its RPN. A rare catastrophic failure can hide in the low band.
[[T08 metric | id=S20 | layout=metric_cards | text="Four modes, four activities" | motion="counters: 4 failure modes; 4 mitigation activities; 3 draft PMs" | beats=0.8;2.0;3.2 | sfx=tick | family=drawn]]
The result: four failure modes, and four mitigation activities.
[[+ step=2 | motion="activity chips: monthly CM, 2-yearly oil, annual performance test, seal modification"]]
Monthly condition monitoring, a two-yearly oil change, an annual performance test, and a seal modification. And draft PMs, created from a master PM.

---

## 4B. Your own studies, and the duplicate trap

[[CW chapter_wipe | id=S20b | chapter=4B | part=3 | text="Your own studies, and the duplicate trap" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S20c | layout=photo_split | text="The spreadsheet study" | photo="Laptop showing a large spreadsheet grid, numbers blurred, beside a pump manual" | kw="spreadsheet laptop manual desk; engineering spreadsheet blurred" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%" | family=photo | fallback="Drawn illustration in episode style: The spreadsheet study"]]
**ADA:** Many teams already have failure mode studies, usually in spreadsheets owned by two engineers. Reliability Strategies lets you build custom strategies from them.
[[+ step=2 | motion="spreadsheet columns map to strategy fields"]]
The natural move is to duplicate the closest library strategy and adjust it. Here's the catch the lab found.
[[KT kinetic | id=S20d | layout=kt_center | text="Duplicate copies all 119." | motion="one strategy card clones into a stack of 119 tiles" | family=drawn]]
Duplicating a library strategy copies all hundred and nineteen failure modes with it. You then delete a hundred and fifteen of them, one by one, with a reason each.
[[+ step=2 | motion="delete counter runs"]]
That's still the right move when there's no exact match, like a reversible tunnel fan the library doesn't know.
[[+ step=3 | motion="time estimate chip: 'half a day per strategy'"]]
Just plan the time for the cut, and keep the reasons. An auditor will ask why a mode was removed, and "it was the default" isn't an answer.

[[PH photo | id=S20e | layout=photo_frame | text="Who does the cut" | photo="Two engineers' hands over a printed drawing with coloured sticky notes, faces out of frame" | kw="engineers hands drawing sticky notes; workshop planning table" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | family=photo | fallback="Drawn illustration in episode style: Who does the cut"]]
Who does the cut matters more than the tool.
[[+ step=2 | motion="three chairs at the table"]]
Put a reliability engineer, an experienced technician for that plant, and the person who owns the budget in one room for half a day per class.
[[KT kinetic | id=S20f | layout=kt_stack | text="Technician. Engineer. Budget." | motion="three role words stack, each with an icon" | family=drawn]]
The technician knows which failures actually happen. The engineer scores them. The budget owner hears the trade-offs first-hand, so nobody re-opens them later.

## 5. Duty and standby

[[CW chapter_wipe | id=S21 | chapter=5 | part=4 | text="Duty and standby" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S22 | layout=photo_split | text="Same pump, different life" | photo="Two identical pumps on a plinth, one running with a gauge needle up, one idle" | kw="two pumps plinth industrial; duty standby pumps plant room" | src="Pexels or Pixabay" | motion="pan from the running pump to the idle one" | family=photo | fallback="Drawn illustration in episode style: Same pump, different life"]]
**ADA:** Here's the trap that will cost you money. The lab's station has duty pumps running about twenty hours a day, and a standby running about two.
[[T05 migration_path | id=S23 | layout=lanes | text="One master PM, two duties" | steps="Master PM: monthly; Duty pumps: monthly, right; Standby pump: monthly, ten times too often; Library suggests 1-2 years for standby" | motion="master PM lane splits into three pump lanes; standby lane fills with too many visit markers, then thins out" | beats=1.0;2.5;4.0;5.0 | family=drawn]]
One master PM gives every pump the same interval.
[[+ step=2 | motion="duty lanes green"]]
Monthly is right for the duty pumps.
[[+ step=3 | motion="standby lane crowded, amber; counter 144 visits a year vs 6 to 12"]]
For the standby, it's roughly ten times too often by running hours. Across a dozen standby pumps, monthly visits add up to about a hundred and forty a year. The library's interval would need fewer than a dozen.
[[+ step=4 | motion="standby lane thins: 1-2 years"]]
The library itself suggests one to two years for that standby duty.
[[KT kinetic | id=S24 | layout=kt_plate | text="Same pump. Different duty." | motion="two pump icons; one label changes" | family=drawn]]
So give standby units their own PM, or their own strategy,
[[+ step=2 | motion="standby label in hierarchy"]]
and keep the duty and standby roles visible in the location hierarchy so the next engineer can see why.
[[+ step=3 | motion="map: hundreds of stations, each with one standby pump flashing"]]
Multiply that across a few hundred stations and it's a real number of wasted visits.
[[PH photo | id=P16 | layout=photo_band | text="Silent meters" | photo="Analogue hour meter on a motor control panel, close-up" | kw="hour meter motor panel close up" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 107%, slow drift" | family=photo | fallback="Drawn illustration in episode style: Silent meters"]]
**ADA:** Some teams reach for a smarter trigger instead.
[[T15 challenger | id=S25 | who=[CHALLENGER] | text="Couldn't we just use a meter-based PM?" | motion="card slides in" | family=drawn]]
**[CHALLENGER]:** Wouldn't a meter-based PM on run hours solve that automatically?
[[PH photo | id=S26 | pip=Ada | layout=photo_pip | text="Only if the meter is real" | photo="Mechanical seal and bearing parts laid on a cloth" | kw="pump bearing parts workshop" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; Ada PiP lower right; overlay builds: Only if the meter is real" | family=photo | fallback="Drawn illustration in episode style: Only if the meter is real"]]
**ADA:** It would, if the run-hour meter is read reliably.
[[+ step=2 | motion="silent meter icon"]]
On many estates it isn't, and a meter-based PM on a silent meter never fires at all. Check the meter before you trust the trigger.

---

## 6. Asset or location?

[[CW chapter_wipe | id=S27 | chapter=6 | part=5 | text="Asset or location?" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S28 | layout=arch_split | text="Where does the risk live?" | steps="Left: air handling position, units replaced like for like; Right: breaker that travels through a repair shop; Location strategy on the left; Asset strategy on the right" | motion="split diagram: a fixed plant-room position on the left, a moving breaker on the right; labels drop as named" | beats=1.0;2.5;4.0;5.0 | family=drawn]]
**ADA:** Nine point two lets you put a strategy on a location, so now you have to choose. On the left, an air handling position in a plant room.
[[+ step=2 | motion="right side: breaker moves through a workshop"]]
On the right, a circuit breaker that travels through a repair shop between sites.
[[+ step=3 | motion="left label: location strategy"]]
The air handler's risk is the function at that position. Units come and go. That's a location strategy.
[[+ step=4 | motion="right label: asset strategy"]]
The breaker's risk travels with the unit. That's an asset strategy.
[[KT kinetic | id=S29 | layout=kt_stack | text="Where would the work order go?" | motion="work order icon drops onto the location or the asset" | family=drawn]]
Here's our rule of thumb. Put the strategy where the work order would be raised if the equipment failed tomorrow.
[[T13 checklist | id=S30 | layout=check_cards | text="Five questions per class" | items="What carries the risk?; How are units replaced?; Where is history read?; Where are PMs planned today?; Who owns the decision?" | motion="cards deal" | sfx=tick | family=slide]]
Five questions settle most classes. What carries the risk? How are units replaced? Where do you read history? Where are PMs planned today? And who owns the decision?
[[+ step=2 | motion="'answer differs by site' chip, amber"]]
If the answer changes from site to site, fix the hierarchy before you build the strategy, not after.
[[+ step=3 | motion="hierarchy tree straightens"]]
A location strategy on a messy hierarchy just spreads the mess faster.
[[+ step=4 | motion="air handler under plant room under building"]]
Check that each air handler sits under its plant room, and each plant room under its building, before the first strategy is applied.

---

## 7. Traps from the lab

[[CW chapter_wipe | id=S31 | chapter=7 | part=6 | text="Traps from the lab" | hold=0.6 | sfx=whoosh]]
[[T06 matrix | id=S32 | layout=matrix_traps | text="Six traps, six fixes" | cols="Trap; Fix" | rows="Influence arrives as 'Copy of Normal wear' / Rename it at once; No RPN categories set / No colours: set bands first; Apply mitigation greyed out / Link a job plan first; BMXAA5609I / Item pending or obsolete at organisation level; BMXAA1477E / AI Service unreachable; PMs created as Draft / Activate deliberately, same day as old ones retire" | motion="rows build one per beat; each fix chip turns green" | beats=0.8;1.8;2.8;3.8;4.8;5.8 | family=slide]]
**ADA:** The lab found traps worth a table. Library failure modes arrive with the influence named "Copy of Normal wear". Rename them at once, or every report says copy of.
[[+ step=2 | motion="row 2"]]
Without RPN categories set up, there are no colours, so set your bands first.
[[+ step=3 | motion="row 3"]]
The apply mitigation activity action stays greyed out until a job plan is linked.
[[+ step=4 | motion="row 4"]]
Error B M X A A fifty-six-oh-nine means an item is pending or obsolete at organisation level.
[[+ step=5 | motion="row 5"]]
B M X A A fourteen-seventy-seven means the AI Service can't be reached.
[[+ step=6 | motion="row 6"]]
And job plans and PMs arrive as drafts, so activation is a decision, not a side effect.
[[KT kinetic | id=S32b | layout=kt_plate | text="'High protection' proves nothing." | motion="green badge cracks" | family=drawn]]
Two subtler ones.
[[+ step=1 | motion="wear-out curve flattens to 'random'"]]
The wear-out pattern showed random for all four modes,
[[+ step=2 | motion="five-year oil life marker"]]
even where the library gave a five-year life for oil. Check it by hand.
[[+ step=3 | motion="badge reads HIGH"]]
And a protection rating of high on the strategy tab doesn't confirm the interval,
[[+ step=4 | motion="checklist: interval? actions in place? work done?"]]
that the actions are in place, or that the work was ever done. It's a label, not evidence.
[[+ step=5 | motion="evidence folder replaces the badge; work order card with a green reading"]]
Evidence is a completed work order with a reading in range.
[[PH photo | id=S33 | layout=photo_band | text="Four security groups" | photo="Office door with four coloured access badges hanging on hooks beside it" | kw="access badges hooks; security badge office door" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | family=photo | fallback="Drawn illustration in episode style: Four security groups"]]
Security comes in four groups: reliability strategies, strategy builder, strategy implementer, and strategy viewer. Builders create; implementers apply but can't edit.
[[+ step=2 | motion="site map overlay"]]
And normal site security still applies. If a central reliability team will build strategies for every site, check now that it can actually see every site.
[[T15 challenger | id=S34 | who=[CHALLENGER] | text="Does Maximo check our scores against history?" | motion="card from the right" | family=drawn]]
**[CHALLENGER]:** Does Maximo at least check our scores against our failure history?
[[PH photo | id=S35 | pip=Ada | layout=photo_pip | text="That's the engineer's job" | photo="Reliability engineer at a whiteboard, back to camera" | kw="engineer whiteboard back view" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; Ada PiP lower right; overlay builds: failure history bars beside a strategy card; a dotted line labelled 'engineer' connects them" | beats=1.0;2.5;3.5 | family=photo | fallback="Drawn illustration in episode style: That's the engineer's job"]]
**ADA:** No. That's the engineer's job, and it's why failure codes on closed work matter so much.
[[+ step=2 | motion="'replaced seal' rows with empty code column"]]
If two years of pump repairs say "replaced seal" with no failure code, your occurrence score for seal failure is a guess,
[[+ step=3 | motion="score field blinks '?'"]]
however carefully it was typed.
[[+ step=4 | motion="quarterly calendar"]]
Review coverage and corrective trends every quarter, and change a strategy whenever history shows a failure it didn't predict.

---

## 8. Recap and next

[[CW chapter_wipe | id=S36 | chapter=8 | part=7 | text="Recap" | hold=0.6 | sfx=whoosh]]
[[T13 checklist | id=S37 | layout=recap_cards | text="Four bolts tightened" | items="Cut with reasons, not habit; Separate duty from standby; Strategy where the work order goes; Test generation in your own build" | motion="bolts tighten as each card ticks" | sfx=tick | family=slide]]
**ADA:** Four things to take away. Cut the library with reasons, and look at high severities on their own.
[[+ step=2 | motion="card 2"]]
Separate duty from standby, or you'll pay for visits nobody needs.
[[+ step=3 | motion="card 3"]]
Put each strategy where the work order would be raised.
[[+ step=4 | motion="card 4"]]
And test PM generation in your own build, because the documentation and real behaviour don't yet agree. 
[[+ step=5 | motion="single pump icon runs through a test track"]]
One pump, end to end, in a test environment, before any programme plan mentions dates. If it works, you've lost a day. If it doesn't, you've saved a programme.
[[T02 presenter | id=S38 | slot=[ADA ON SCREEN] | layout=presenter_teaser | text="Next: 6,500 PMs. Why do 2,000 exist?" | motion="teaser tile: a waterfall chart of PMs splitting into keep, replace, retire" | family=drawn]]
Next, we scale this up to a whole estate. Six and a half thousand PMs, and nobody can say why two thousand of them exist.
[[+ step=2 | motion="waterfall splits"]]
The keep, replace or retire programme, and a same-day switch-over.
[[+ step=3 | motion="website card"]]
The guide for this video, with the lab numbers and the trap table, is on the Sky Tecks website.

[[EC end_card | id=S39 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com" | pointers="Next: PM rationalisation for a whole estate; Guide on scaitechs.com" | disclaimer="General information only. Lab figures are from a public practitioner write-up. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. Validate with IBM documentation for your release." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | motion="end card staggers in" | family=drawn]]
**NARRATION:** Thanks for watching. Always validate with IBM's documentation for your release, and with your own engineers.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S17:
    bands: [{name: Low, from: 1, to: 99, colour: green}, {name: Medium, from: 100, to: 199, colour: amber}, {name: High, from: 200, to: 1000, colour: red}]
    tiles: 119
    kept: ["Oil degradation", "Bearings", "Mechanical seal", "Impeller"]
    source: "IBM Community practitioner lab, Nov 2026"
  S18:
    pairs:
      - {label: "Oil", initial: 336, final: 84}
      - {label: "Bearings", initial: 168, final: 84}
      - {label: "Seal", initial: 162, final: 54}
      - {label: "Impeller", initial: 75, final: 45}
  S20:
    counters: [{label: "failure modes kept", value: 4}, {label: "mitigation activities", value: 4}, {label: "draft PMs", value: 3}]
    activities: ["Monthly condition monitoring", "Two-yearly oil change", "Annual performance test", "Seal modification"]
  S23:
    duty_hours_per_day: 20
    standby_hours_per_day: 2
    master_pm: "monthly"
    library_standby: "1 to 2 years"
  S32:
    rows:
      - ["Influence named 'Copy of Normal wear'", "Rename"]
      - ["No RPN categories", "Set bands first"]
      - ["Apply mitigation activity greyed out", "Link a job plan"]
      - ["BMXAA5609I", "Item pending or obsolete at organisation level"]
      - ["BMXAA1477E", "AI Service endpoint unreachable"]
      - ["Job plans and PMs created as Draft", "Activate deliberately"]
```
