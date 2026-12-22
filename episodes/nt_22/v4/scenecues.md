---
title: NT_22 scene cues v4.0 (Visual Standard v3 engine, rewrite of 22 Dec 2026)
clearance: public
source: narration.md in this folder (narration below is identical, word for word)
author: Flavio Negri
presenter: Ada (AI-generated presenter, labelled as AI on screen)
method: "Written from the compact source with tools/build.py; est times at 150 wpm; checked with the pre-gate in this folder's review.md. Engine gate tools/gate_v3.py runs only after narration is recorded and rendered."
---

# SFG20 in CAFM and EAM Systems: Five Bids, One Standard, Forty Percent Apart

**Series:** Standards and Compliance. No episode numbers on screen. **Presenter:** Ada (AI-generated, labelled on screen; no face). **Challenger:** placeholder voice `[CHALLENGER]`, name not approved.
**Accent colour:** SCAITECHS navy #1B2A41 with the four criticality colours (red #C62828, pink #D81B60, amber #F9A825, green #2E7D32). **Episode identity (must differ from siblings):** "criticality traffic-light donut; hero diagram = a tender bar race where five bids split into four colour bands". **Opening:** "cold open on a myth: a version-1-style slide states 'Same standard, same price' and a MYTH stamp lands as five bars race apart"
**Structure (own to this episode, see ../VARIETY.md):** opening type Myth; hero visual: the tender bar race where five bids split into four colour bands; chapter card: colour sweep: a band sweeps red to green and stops on the chapter number; intro presenter PiP first, title on 'N stops', roadmap; chapter openers AQPQPKP (P photo, K kinetic then photo, Q presenter PiP over photo, A presenter then photo), close: pip recap slide, then presenter, then end card (classic); running device: the four-colour band returns as a thin bar; the segment for this chapter fills.
**Format:** 16:9 master 1920x1080, long format. Product names in full; DB2, ORACLE, SQL SERVER in capitals on screen; Microsoft product names as Microsoft writes them ("SQL Server Reporting Services": open house-style decision).

## How to read this file

- Same conventions as MAS92_Ep00_SceneCues_v3.1: cues in `[[...]]` on their own line, stripped before TTS; a scene lasts until the next scene cue; `[[+ ...]]` is a build step aligned to the next word; data payloads in the YAML block at the end, keyed by scene id.
- Asset policy: Pexels, Pixabay or Unsplash only, logged in assets/manifest.csv; no logos, no recognisable people, no real client sites, no AI images imitating product screens. Simulated product screens are drawn by the engine and labelled "Simulated screen". Every scenario number carries the tag "Synthetic example".
- Every scene carries `family=drawn|photo|slide` (addendum 22 Dec 01:40): drawn = new v3 engine scenes; photo = real stock photo or B-roll with slow Ken Burns, with a `stock` search query and a drawn `fallback`; slide = version-1-style multi-box slide, animated (boxes enter one by one, highlight moves, boxes slide or scale). Never more than two scenes in a row from one family; chapter wipes are furniture and not counted.
- `est` is an estimate at 150 words a minute; the engine re-times every scene against the recorded narration.

## Notes for the illustrator and the render

- Corrections applied: SFG20's creation date is attributed to the publisher ("created in 1990 by BESA", sfg20.co.uk what-is-sfg20 page); the schedule count is given as the publisher's range (1,500+ on one page, 2,000+ in the FAQ); "700+ updates a year" is attributed and dated; the MRI integration tier is confirmed on SFG20's MRI integration page ("Facilities-iQ Professional subscription", checked 22 Dec 2026).
- Mobiliser match rates are not quoted as fact in the video (vendor figures; recheck before any use).
- Hero diagram: tender bar race with colour bands (hook, chapter 3).
- 40% check: index A = 100, E = 140.

---

## 0. Hook

[[T01 hook_burst | id=S01 | family=slide | text="Five bids. All SFG20. 40% apart." | broll="Version-1-style animated slide (no stock): five tender envelopes open; five price bars race upward to different heights; a '40%' bracket snaps between the shortest and tallest" | kw="tender envelopes desk; price comparison bars" | motion="drawn plate push-in from frame 1; words punch in" | beats=0.8;1.8;2.8;3.8 | sfx=whoosh | opening_style="myth: 'Same standard, same price?' slide; five price bars race; MYTH stamp" | est="0:00.0-0:07.6 (8 s)"]]
**ADA:** Five contractors bid for the same building. Every bid said "maintained to SFG20". The prices were forty percent apart.
[[KT kinetic | id=S02 | family=photo | text="None of them was lying." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="tender documents desk" | fallback="v3 drawn tender envelopes" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="0:07.6-0:09.6 (2 s)"]]
None of them was lying.
[[T03 pip | id=S03 | family=photo | pip=Ada | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | text="Ada, AI-generated presenter" | kw="office window city dusk" | main="the cold-open plate freezes and slides into the main panel" | motion="presenter picture-in-picture lower right; main panel animates" | beats=0.5;2.0 | stock="office window city dusk" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP over the frozen cold-open plate" | est="0:09.6-0:20.4 (11 s)"]]
Today, what this widely used UK maintenance standard actually specifies, and how to put it into MRI Evolution or Maximo Application Suite without the usual mistakes.

---

## 0B. What you'll get

**ADA:** I'm Ada, an AI-generated presenter. We're independent of SFG20 and of MRI Software, and SFG20 is licensed content, so we'll describe it from public material and show none of its schedules.
[[TS title_slide | id=S04 | family=drawn | text="Five bids, one standard, forty percent apart" | motion="title elements slide in staggered 0.1 s" | beats=1.0;2.0 | series="Standards and Compliance" | subtitle="SFG20 in CAFM and EAM systems" | est="0:32.8-0:33.6 (1 s)"]]
Seven stops.
[[T14 timeline | id=S05 | family=slide | layout="a colour-band bar: seven stops are segments that fill red, pink, amber, green" | text="Seven stops" | steps="Specification, not system; Four colours; The five bids; Facilities-iQ and updates; Into your system; Governing it; Reporting by colour" | motion="roadmap as a colour-band bar: seven stops are segments that fill red, pink, amber, green" | beats=0.5;1.5;2.5;3.5;4.5;5.5;6.5 | est="0:33.6-0:55.6 (22 s)"]]
What SFG20 is and isn't. The four colours that turn budget cuts into risk decisions. Why the five bids differed. The publisher's platform and its update stream. How the content gets into MRI Evolution and Maximo Application Suite. How to govern it once it's live. And how reporting by colour connects to the golden thread.

---

## 1. A specification, not a system

[[CW chapter_wipe | id=S06 | chapter=1 | text="A specification, not a system" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: colour sweep: a band sweeps red to green and stops on the chapter number; chapter bar updates"]]
[[T02 presenter | id=S07 | family=drawn | slot=[ADA ON SCREEN] | text="Which assets? What work? How often?" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | layout_hint="presenter opens the chapter to camera; chapter question as a side caption" | est="0:56.2-0:59.0 (3 s)"]]
**ADA:** Every planned maintenance programme answers three questions.
[[PH photo | id=S08 | family=photo | text="Which assets? What work? How often?" | photo="Full-bleed: an engineer's open toolbox beside a plant room door, clipboard on top, no readable text" | kw="toolbox plant room; maintenance clipboard tools" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.5;3.5 | stock="toolbox plant room" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="0:59.0-1:18.2 (19 s)"]]
Which assets? What work? How often? The asset register answers the first. The other two are where the arguments start, because without a shared reference, every contractor and every in-house team writes its own answers, tenders can't be compared, and audits become debates about what good looks like.
[[T04 architecture | id=S09 | family=drawn | text="Where SFG20 sits" | motion="three blocks build: SFG20 specification (what and how often); CAFM or EAM system (plan, issue, record); asset register (which assets); integration arrows join them" | beats=1.0;2.0;3.0;4.0 | est="1:18.2-1:38.6 (20 s)"]]
SFG20 is a library of maintenance schedules. Each one covers a type of asset or system and sets out the tasks, the frequencies and the typical timings. It isn't a CAFM system. It says what work is needed. Your system plans it, issues it, and records the evidence that it happened.
[[KT kinetic | id=S10 | family=photo | text="The standard specifies. The system proves." | kw="toolbox plant room; maintenance clipboard tools" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="toolbox plant room" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="1:38.6-1:41.0 (2 s)"]]
The standard specifies. The system proves.
[[T03 pip | id=S11 | family=drawn | pip=Ada | text="What it isn't" | main="three crossed-out cards: 'the law', 'a CAFM system', 'a contract'; one ticked card: 'a shared specification'" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="1:41.0-2:03.4 (22 s)"]]
It's also not the law. Some of its tasks exist because the law requires them, and those carry the red rating, but the standard itself is a reference that a contract or a policy adopts. That's why the words "to SFG20" mean nothing on their own until somebody says which schedules, which version and which colours.
[[T08 metric | id=S12 | family=slide | text="The publisher's own figures" | motion="counters roll with a source chip 'publisher, checked 22 Dec 2026': created 1990; schedules 1,500 to 2,000+; updates 700+ a year" | beats=1.0;2.0;3.0 | est="2:03.4-2:27.8 (24 s)"]]
According to the publisher, SFG20 was created in nineteen ninety by BESA, the Building Engineering Services Association, which is still its parent organisation. Its own pages quote the size in different ways, from over fifteen hundred schedules on one page to over two thousand on another, so quote the figure that matches your own licence, with the date you checked it.
[[T09 chart | id=S13 | family=drawn | text="Tracker: A specification, not a system" | motion="running device: the four-colour band returns as a thin bar; the segment for this chapter fills" | beats=0.5;1.5;2.5 | est="2:27.8-2:33.0 (5 s)"]]
And it says the library gets more than seven hundred updates a year.

---

## 2. Four colours of criticality

[[CW chapter_wipe | id=S14 | chapter=2 | text="Four colours of criticality" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: colour sweep: a band sweeps red to green and stops on the chapter number; chapter bar updates"]]
[[T03 pip | id=S15 | family=photo | pip=Ada | text="Red, pink, amber, green" | kw="coloured cable ties; colour coded tags" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: four coloured cable ties laid in a row on a steel bench" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="coloured cable ties" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="2:33.6-2:40.4 (7 s)"]]
**ADA:** The idea that makes SFG20 more than a checklist is criticality. The publisher's FAQ describes four ratings.
[[T11 risk_heatmap | id=S16 | family=drawn | text="Four ratings" | motion="donut builds one slice at a time as named: red statutory, pink mandatory, amber optimal, green discretionary" | beats=1.0;2.0;3.0;4.0 | est="2:40.4-2:52.8 (12 s)"]]
Red is statutory or legal. Pink is mandatory and business critical, for your sector or your own organisation. Amber is optimal: function critical and good practice. Green is discretionary, non-critical work.
[[KT kinetic | id=S17 | family=photo | text="Budget talk becomes risk talk." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="Budget talk becomes risk talk." | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="2:52.8-2:56.4 (4 s)"]]
That turns a budget conversation into a risk conversation.
[[T09 chart | id=S18 | family=drawn | text="Synthetic example: a cut that only touches green" | motion="donut of 12,400 planned hours; only the green slice shrinks by 1,550 hours; red, pink and amber stay locked" | beats=1.0;2.5;4.0 | illustrative=true | tag="Synthetic example" | est="2:56.4-3:33.2 (37 s)"]]
Instead of asking how much maintenance you can afford to stop, you ask which risks you're willing to carry, and you write the answer down. In a synthetic estate with twelve thousand four hundred planned hours a year, the finance team asked for a cut. The maintenance manager reduced only green work, saving about fifteen hundred and fifty hours, roughly twelve and a half percent. Red, pink and amber were untouched, and the decision was recorded. The alternative is a flat cut across everything, where nobody knows which legal test quietly slipped.
[[T03 pip | id=S19 | family=drawn | pip=Ada | text="Statutory needs a competent person" | main="a statutory task card with three stamps: competent person, written scheme interval, evidence held" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="3:33.2-4:06.4 (33 s)"]]
A word on red. Whether a duty applies depends on the building, its use and the people exposed, so a competent person confirms it. Some intervals come from a written scheme of examination rather than a fixed frequency. And statutory work needs evidence: who, when and what result. In the system, that means compulsory steps, compulsory documents and retained history, with statutory work as its own stream, its own escalation, and no deferral without a documented decision by someone entitled to make it.

---

## 3. The five bids

[[CW chapter_wipe | id=S20 | chapter=3 | text="The five bids" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: colour sweep: a band sweeps red to green and stops on the chapter number; chapter bar updates"]]
[[PH photo | id=S21 | family=photo | text="Synthetic example: one building, five bids" | photo="Full-bleed: an office tower at dusk with lit floors, no signage or recognisable landmarks" | kw="office building dusk; commercial tower evening" | src="Pexels or Pixabay" | motion="slow tilt up the facade; 'Synthetic example' tag" | beats=1.5;3.5 | stock="office building dusk" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="4:07.0-4:15.0 (8 s)"]]
**ADA:** Back to the opening. "Maintain to SFG20" is a start, not a scope. Here's what was inside the five bids.
[[T09 chart | id=S22 | family=drawn | text="Synthetic example: what each bid priced" | motion="bar race: five bars split into colour bands; bids A and B red and pink only; C and D add amber; E prices all four colours; the 40 percent bracket appears" | beats=1.0;2.0;3.0;4.0 | illustrative=true | tag="Synthetic example" | est="4:15.0-4:37.0 (22 s)"]]
Two bidders priced statutory and mandatory work only, red and pink. Two added the optimal work, amber. One priced everything, green included. Same words on the cover, three different scopes inside, and the cheapest bid would have left more than a quarter of the building's planned work undone without breaking a single promise in its own text.
[[T15 challenger | id=S23 | family=drawn | who=[CHALLENGER] | text="So which bid was compliant?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="4:37.0-4:39.8 (3 s)"]]
**[CHALLENGER]:** So which one was the compliant bid?
[[KT kinetic | id=S24 | family=photo | text="All five, by their own reading." | kw="office building dusk; commercial tower evening" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="office building dusk" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="4:39.8-4:42.2 (2 s)"]]
**ADA:** All five, by their own reading.
[[T05 migration_path | id=S25 | family=drawn | text="Reissue with the regime attached" | steps="Tailor the regime per building; Attach it to the tender; State the version and colours in scope; Bidders price the same list" | motion="path draws; at the last stage the five bars realign within a 10 percent band" | beats=1.0;2.0;3.0;4.0 | est="4:42.2-5:13.8 (32 s)"]]
The client reissued the tender with the tailored regime attached: the schedules for each building, the version, and which colours were in scope. It took the client's engineer about a week per building type, and it was the best week of the whole procurement. The spread fell below ten percent, and the comparison finally meant something. The lesson for the client was simple: if you don't define the scope, every bidder defines it for you, in whatever way wins.
[[T06 matrix | id=S26 | family=slide | text="Synthetic example: the return table every bidder filled" | cols="Colour; Visits a year; Hours a visit; Hours a year" | rows="Schedule 1, building A; Schedule 2, building A; Schedule 1, building B" | motion="grid fills row by row; one bidder's red rows show half the hours of the others and flash amber" | beats=1.0;2.0;3.0;4.0 | illustrative=true | tag="Synthetic example" | est="5:13.8-5:39.8 (26 s)"]]
The reissued tender also changed what bidders sent back. Instead of one price, each returned the same table: one row per schedule and building, with the colour, the visits a year and the hours per visit. That let the client compare hours by colour, not just bottom lines. One bid had priced the red work at half the hours of the others. It wasn't cheaper.
[[T09 chart | id=S27 | family=drawn | text="Tracker: The five bids" | motion="running device: the four-colour band returns as a thin bar; the segment for this chapter fills" | beats=0.5;1.5;2.5 | est="5:39.8-5:49.0 (9 s)"]]
It had misread the scope, and the table showed it in a single review meeting, before award, rather than in the first audit.

---

## 4. Facilities-iQ, updates and licences

[[CW chapter_wipe | id=S28 | chapter=4 | text="Facilities-iQ, updates and licences" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: colour sweep: a band sweeps red to green and stops on the chapter number; chapter bar updates"]]
[[T03 pip | id=S29 | family=photo | pip=Ada | text="Where the standard lives" | kw="laptop library interface abstract; browsing cards screen" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: a laptop on a desk with an abstract library interface of cards, no product branding" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="laptop library interface abstract" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="5:49.6-6:16.0 (26 s)"]]
**ADA:** You don't buy SFG20 as a book any more. You use it through the publisher's web platform, Facilities-iQ, where you browse the library, tailor regimes to a building, an asset or a level of risk, and receive each update as a notification you can compare with the old version and accept when you're ready. The publisher also offers an API, which is how CAFM systems connect.
[[T04 architecture | id=S30 | family=drawn | text="Matching your register to schedules" | motion="asset register rows flow into a matcher; three output lanes fill: high confidence, medium, low; a sample-check stamp lands on the high lane" | beats=1.0;2.0;3.0;4.0 | est="6:16.0-6:46.0 (30 s)"]]
There's also a newer AI module, Mobiliser, that matches your asset register to schedules with confidence scores. Treat its output like any automated match: sample the high-confidence results, review the medium ones, and fix the asset record before you trust a low one. The vendor publishes impressive match rates. Check them on your own data, and always sample high-risk classes by hand, such as fire, gas, lifts and water hygiene, whatever the confidence score says.
[[T12 code | id=S31 | family=slide | text="Licence questions to settle" | motion="checklist lines type in; 'integration tier' and 'content at contract end' highlight" | beats=1.0;2.5;4.0 | label="Illustrative contract checklist" | lang="text" | est="6:46.0-7:23.6 (38 s)"]]
Licensing is by subscription, priced by organisation size and product level, with discounts for BESA members. Two practical points. SFG20's own MRI integration page says that integrating through its API needs the Facilities-iQ Professional subscription, so check the tier before you plan the interface. And decide in the contract who holds the licence, client or contractor, and what happens to content already loaded when the contract ends. Don't copy schedules into spreadsheets, tender packs or training material outside your licence terms. It's the most common licence breach, and it usually happens with good intentions.
[[T15 challenger | id=S32 | family=drawn | who=[CHALLENGER] | text="Is it worth it for a small organisation?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="7:23.6-7:26.8 (3 s)"]]
**[CHALLENGER]:** Is it worth it for a small organisation?
[[KT kinetic | id=S33 | family=photo | text="Not automatically." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="Not automatically." | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="7:26.8-7:27.6 (1 s)"]]
**ADA:** Not automatically.
[[T03 pip | id=S34 | family=drawn | pip=Ada | text="It depends on the estate" | main="two estate cards: a single site with simple plant; a multi-site estate going to tender" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="7:27.6-7:34.4 (7 s)"]]
A single site with simple plant and strong in-house engineers may do well with its own regime.
[[T09 chart | id=S35 | family=drawn | text="Tracker: Facilities-iQ, updates and licences" | motion="running device: the four-colour band returns as a thin bar; the segment for this chapter fills" | beats=0.5;1.5;2.5 | est="7:34.4-7:39.6 (5 s)"]]
A multi-site estate, or anyone tendering maintenance, usually gains from a shared standard.

---

## 5. Into MRI Evolution and Maximo Application Suite

[[CW chapter_wipe | id=S36 | chapter=5 | text="Into MRI Evolution and Maximo Application Suite" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: colour sweep: a band sweeps red to green and stops on the chapter number; chapter bar updates"]]
[[PH photo | id=S37 | family=photo | text="Templates, then schedules" | photo="Full-bleed: stacked transparent template sheets over a building plan, light table glow" | kw="light table drawings; tracing paper plans" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.5;3.5 | stock="light table drawings" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="7:40.2-7:51.4 (11 s)"]]
**ADA:** Whichever system you run, the mapping has two halves. SFG20's schedules land as reusable work templates, and your own schedules decide which assets get which template, and when.
[[T07 comparison | id=S38 | family=slide | text="Same idea, two systems" | motion="left: MRI Evolution, instruction sets and PPMs, SFG20 module via Facilities-iQ; right: Maximo Application Suite, job plans and PM records, official partner integration via the Facilities-iQ API" | beats=1.0;2.5;4.0 | est="7:51.4-8:17.4 (26 s)"]]
In MRI Evolution, that's instruction sets and P P Ms, and MRI's integration takes regimes from Facilities-iQ, with updates reviewed and approved before they're applied. In Maximo Application Suite, it's job plans and preventive maintenance records. SFG20 also lists an official partner integration for IBM Maximo, which uses the Facilities-iQ API. Confirm the scope and your release with the publisher and the partner.
[[T04 architecture | id=S39 | family=drawn | text="Multi-frequency work, both ways" | motion="two stacks build: MRI PPM family with annual absorbing monthly; Maximo PM with a job plan sequence; both show 'longest interval contains the shorter tasks'" | beats=1.0;2.0;3.0;4.0 | est="8:17.4-8:36.2 (19 s)"]]
Both systems handle schedules with tasks at several frequencies. MRI Evolution uses PPM families. Maximo uses a job plan sequence on the preventive maintenance record. The same rule applies in both: the longer-interval visit must contain the shorter-interval tasks, or the monthly evidence disappears when they coincide.
[[T13 checklist | id=S40 | family=slide | text="Carry criticality across" | items="Map the colour to a reportable field; Apply it through the integration, never by hand; Test ten templates of each colour; Decide what to do with mixed-colour schedules" | motion="items tick on the spoken word; progress ring fills" | beats=1.0;2.0;3.0;4.0 | sfx=tick | est="8:36.2-8:57.8 (22 s)"]]
And carry criticality across. Map the colour into a field you can report on. Apply it through the integration, never by hand. Test it by picking ten templates of each colour and checking the value that arrived. Forty checks take an afternoon, and they catch the mapping error before it reaches a compliance report.
[[T09 chart | id=S41 | family=drawn | text="Tracker: Into MRI Evolution and Maximo Application Suite" | motion="running device: the four-colour band returns as a thin bar; the segment for this chapter fills" | beats=0.5;1.5;2.5 | est="8:57.8-9:04.6 (7 s)"]]
If one schedule mixes colours, decide whether to split the template or hold criticality at step level.

---

## 6. Adopting and governing it

[[CW chapter_wipe | id=S42 | chapter=6 | text="Adopting and governing it" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: colour sweep: a band sweeps red to green and stops on the chapter number; chapter bar updates"]]
[[KT kinetic | id=S43 | family=drawn | text="The effort is the register" | motion="chapter question punches in word by word; accent underline draws" | sfx=tick | est="9:05.2-9:08.0 (3 s)"]]
**ADA:** Where does the adoption effort really go?
[[PH photo | id=S44 | family=photo | text="The effort is the register" | photo="Full-bleed: a surveyor's tablet and torch on a ceiling void hatch, cables visible, no faces" | kw="surveyor tablet ceiling; building survey torch" | src="Pexels or Pixabay" | motion="Ken Burns pan" | beats=1.5;3.5 | stock="surveyor tablet ceiling" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="9:08.0-9:10.4 (2 s)"]]
Not the licence. The asset register.
[[T08 metric | id=S45 | family=drawn | text="Synthetic example: six thousand assets" | motion="counters: high confidence 3,600 sample only; medium 1,600 review; low 800 fix the record first; total about five working weeks" | beats=1.0;2.0;3.0;4.0 | tag="Synthetic example" | est="9:10.4-9:42.0 (32 s)"]]
In a synthetic register of six thousand assets, sixty percent matched with high confidence and needed only a sample check. A quarter needed review. The last eight hundred needed their asset records fixed first. About five working weeks in all, and most of it went on those last two groups. Budget for it, and keep the clean register as a lasting benefit. It outlives the integration project, and it makes every later decision, from tenders to lifecycle planning, cheaper.
[[T10 pitfall | id=S46 | family=slide | text="Updates applied automatically" | motion="card: 'auto-apply all updates'; engineers' workload chart spikes; card shakes; flips to 'owner per discipline: assess, approve, brief, then apply'" | beats=1.5;3.5 | est="9:42.0-10:12.0 (30 s)"]]
Then govern the updates, because seven hundred changes a year is more than one a day. A synthetic food manufacturer applied every update automatically, and engineers were overloaded for weeks before anyone knew why. Name an owner per discipline. Assess the impact, approve, brief the supervisors, then apply. A frequency that changes from monthly to quarterly is good news for the budget, and an unpleasant surprise for an engineer who still has last month's paperwork.
[[KT kinetic | id=S47 | family=drawn | text="Keep a decision log." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="10:12.0-10:14.0 (2 s)"]]
And keep a decision log.
[[T12 code | id=S48 | family=slide | text="The only reliable answer" | motion="decision log rows type in: schedule, old and new frequency, date, reason, approver" | beats=1.0;2.5 | label="Illustrative decision log" | lang="text" | est="10:14.0-10:26.4 (12 s)"]]
When an auditor asks why a frequency changed two years ago, it's the only reliable answer. And never type local changes straight into integrated templates. The next update may overwrite them.
[[T09 chart | id=S49 | family=drawn | text="Tracker: Adopting and governing it" | motion="running device: the four-colour band returns as a thin bar; the segment for this chapter fills" | beats=0.5;1.5;2.5 | est="10:26.4-10:29.2 (3 s)"]]
Keep local content separate from standard content.

---

## 7. Reporting by colour, and the golden thread

[[CW chapter_wipe | id=S50 | chapter=7 | text="Reporting by colour, and the golden thread" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: colour sweep: a band sweeps red to green and stops on the chapter number; chapter bar updates"]]
[[PH photo | id=S51 | family=photo | text="Compliance by colour" | photo="Full-bleed: a meeting room wall screen with four coloured blocks, people's backs only, no faces" | kw="meeting room screen dashboard; office presentation wall" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.5;3.5 | stock="meeting room screen dashboard" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="10:29.8-10:35.4 (6 s)"]]
**ADA:** Once criticality is in your system as a field, the monthly report changes shape.
[[T09 chart | id=S52 | family=drawn | text="Synthetic example: compliance by colour" | motion="four bars grow: red 99 percent, pink 96, amber 91, green 78; the red bar gets its own line and a named owner" | beats=1.0;2.0;3.0;4.0 | illustrative=true | tag="Synthetic example" | est="10:35.4-11:00.6 (25 s)"]]
Report compliance by colour. Red on its own line, with a named owner, and never averaged with anything else. In a synthetic month, overall compliance was about ninety-one percent, which tells a board very little. By colour, red was ninety-nine, pink ninety-six, amber ninety-one, and green seventy-eight. That green figure is a choice, made in budget meetings. The red one is a legal exposure.
[[KT kinetic | id=S53 | family=photo | text="Red never gets averaged." | kw="meeting room screen dashboard; office presentation wall" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="meeting room screen dashboard" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="11:00.6-11:02.6 (2 s)"]]
Red never gets averaged away.
[[T04 architecture | id=S54 | family=drawn | text="From schedule to golden thread" | motion="chain builds: SFG20 red task, work order, completed evidence, asset record, building record; a thread line draws through all of them" | beats=1.0;2.0;3.0;4.0;5.0 | est="11:02.6-11:31.0 (28 s)"]]
And there's a reason this matters more each year. For higher-risk residential buildings, the Building Safety Act's golden thread expects information about the building, including how it's maintained, to be kept accurate, accessible and usable. A red task that points at a real asset, with completed evidence attached and kept, is exactly the kind of record that thread is made of. SFG20 itself now positions its content around the golden thread.
[[T09 chart | id=S55 | family=drawn | text="Tracker: Reporting by colour, and the golden thread" | motion="running device: the four-colour band returns as a thin bar; the segment for this chapter fills" | beats=0.5;1.5;2.5 | est="11:31.0-11:38.6 (8 s)"]]
Our guide to an asset register you can prove shows how to build the records that thread depends on.

---

## 8. Close

[[CW chapter_wipe | id=S56 | chapter=8 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: colour sweep: a band sweeps red to green and stops on the chapter number; chapter bar updates"]]
[[T03 pip | id=S57 | family=slide | pip=Ada | text="Recap" | main="version-1-style recap slide: four boxes enter one by one, the highlight moves down as each is spoken" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="11:39.2-11:55.2 (16 s)"]]
**ADA:** Four things to take away. SFG20 is the specification, and your system is the proof. Report and budget by colour. Tender with the tailored regime attached, not just the name. And give every update an owner and a log entry.
[[T02 presenter | id=S58 | family=drawn | slot=[ADA ON SCREEN] | text="Article: mapping tables, tender checklist, update governance" | motion="gentle push-in; AI-presenter label in the corner" | beats=1.0;2.5;4.0 | est="11:55.2-12:11.6 (16 s)"]]
The article on the Sky Tecks website has the mapping tables, the tender checklist and the update routine. Next, the first ninety days of a new contract, when all of this has to be loaded, checked and trusted before day one.
[[EC end_card | id=S59 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.5 | disclaimer="General information only. Examples are synthetic. SCAITECHS LTD is not affiliated with SFG20, BESA or MRI Software. A competent person confirms statutory duties. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | next="Contract Mobilisation and Data Gathering for CAFM and EAM: The First 90 Days" | style="end card in this episode's motif: colour sweep" | est="12:11.6-12:19.6 (8 s)"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated. Always validate with the publisher, your vendor and your own testing.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S09: {layers: ["SFG20: what work, how often (specification)", "Asset register: which assets", "CAFM / EAM: plan, issue, record evidence", "Integration (API)"]}
  S12: {counters: [{label: "Created (publisher)", value: "1990, by BESA"}, {label: "Schedules (publisher pages differ)", value: "1,500 to 2,000+"}, {label: "Updates a year (publisher claim)", value: "700+"}], note: "sfg20.co.uk, checked 22 Dec 2026"}
  S16: {risks: [{colour: red, meaning: "Statutory / legal"}, {colour: pink, meaning: "Mandatory, business critical"}, {colour: amber, meaning: "Optimal: function critical, best practice"}, {colour: green, meaning: "Discretionary, non-critical"}]}
  S18: {bars: [{label: "Red", value: "3,100 h"}, {label: "Pink", value: "2,600 h"}, {label: "Amber", value: "3,600 h"}, {label: "Green (before)", value: "3,100 h"}, {label: "Green (after cut)", value: "1,550 h", colour: green}], note: "12,400 h total; saving 1,550 h = 12.5%; synthetic"}
  S22: {groups: ["Bid A", "Bid B", "Bid C", "Bid D", "Bid E"], series: [{name: "Red + pink", values: [100, 100, 100, 100, 100]}, {name: "Amber", values: [0, 0, 28, 30, 28]}, {name: "Green", values: [0, 0, 0, 0, 12]}], note: "index: A = 100; E = 140 (40% above A); synthetic"}
  S25: {stages: ["Tailor the regime per building", "Attach it to the tender", "State version and colours in scope", "Bidders price the same list"]}
  S30: {layers: ["Asset register rows", "Matcher with confidence scores", "High: sample check", "Medium: review", "Low: fix the asset record first"]}
  S31:
    code: |
      [ ] Subscription tier includes API integration (MRI and Maximo partner pages: Facilities-iQ Professional)
      [ ] Licence holder named in the contract: client / contractor / both
      [ ] Content already loaded: rights at contract end
      [ ] No schedules copied into spreadsheets, tenders or training outside licence terms
  S48:
    code: |
      schedule  task            old freq  new freq  date        reason                         approver
      AHU-xx    filter change   monthly   quarterly 2026-09-12  SFG20 update accepted; risk ok  mech. lead
  S39: {layers: ["MRI Evolution: PPM family (annual absorbs monthly)", "Maximo Application Suite: PM with job plan sequence", "Rule: longer interval contains shorter-interval tasks"]}
  S40: {items: ["Colour mapped to a reportable field", "Applied through the integration, never by hand", "Ten templates of each colour tested", "Mixed-colour schedules: split or step-level"]}
  S52: {bars: [{label: "Red", value: "99%", colour: red}, {label: "Pink", value: "96%"}, {label: "Amber", value: "91%", colour: amber}, {label: "Green", value: "78%", colour: green}], note: "overall about 91% (hours-weighted); synthetic"}
  S54: {layers: ["SFG20 red task", "Work order", "Completed evidence", "Asset record", "Building record (golden thread)"]}
  S45: {counters: [{label: "High confidence (sample only)", value: "3,600"}, {label: "Medium (review)", value: "1,600"}, {label: "Low (fix record first)", value: "800"}, {label: "Effort", value: "about 5 working weeks"}]}
```

## Pre-gate self-check (tools/build.py, before recording)

| Rule | Need | This file | Result |
|---|---|---|---|
| Runtime incl. wipes and 20 s end card | 12:00-14:30 (cap 15:00) | 12:39.6 | PASS |
| Hook scene first, speech in 5 s | hook_burst first | hook_burst | PASS |
| Title slide in intro | >= 1 | 1 | PASS |
| Roadmap (timeline in chapter 0/0B) | True | True | PASS |
| Numbered chapters | >= 3 | 7 | PASS |
| Photo / B-roll with Ken Burns (+hook) | >= 6 | 6 | PASS |
| Building diagrams (architecture / migration_path, >= 3 events) | >= 4 | 5 | PASS |
| Animated charts or counters (chart, metric, checklist, heatmap) | >= 3 | 13 | PASS |
| Kinetic typography | >= 6 | 8 | PASS |
| Challenger cards | >= 2 | 2 | PASS |
| Presenter / PiP moments | >= 2 | 9 | PASS |
| Distinct layout templates | >= 8 | 19 | PASS |
| Same template twice in a row | 0 | 0 | PASS |
| Illustration scenes with motion (photo/B-roll, hook, drawn diagrams) | >= 6 | 11 | PASS |
| Recap (presenter/pip in Close) | True | True | PASS |
| End card with teaser | True | True | PASS |
| Lower thirds | >= 1 | 1 | PASS |
| Longest gap between visual events (est.) | <= 12 s (target 6) | 10.0 s (S46) | PASS |
| Mean time between visual changes (est.) | <= 6 s | 3.9 s | PASS |
| Kinetic scenes <= 6 words and <= 6 s | 0 over | 0 | PASS |
| YAML payload parses | True | True | PASS |
| Addendum: photo/B-roll scenes (family photo) | >= 8 | 14 | PASS |
| Addendum: version-1-style animated slides (family slide) | >= 6 | 10 | PASS |
| Addendum: never more than 2 scenes in a row from one family | 0 runs of 3 | 0 | PASS |

The engine gate (tools/gate_v3.py) can only run on shots.json after narration is recorded and rendered; this table predicts it from the cues.
