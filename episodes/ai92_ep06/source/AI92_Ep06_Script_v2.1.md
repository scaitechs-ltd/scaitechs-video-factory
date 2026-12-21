---
peer_review: PeerReview_AI92_Ep06_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.1 supersedes v2.0; changes listed in the peer-review file
clearance: public
title: AI92 Ep06 long-video script v2.1
review: "Narration accuracy against article AI92_Ep06_Article_v2.0 and its IBM sources (accessed 20 December 2026), especially the 'to confirm for your release' point on job plans and PMs from mitigation activities; pronunciation table; timing (spoken words within 1,350 to 1,600); confidentiality (all examples synthetic)."
---

# Reliability Strategies 9.2: Location Strategies and Job Plans

**Series:** Maximo Application Suite 9.2 and AI (internal order 6, never shown or spoken; remake v2.0; peer review v2.1)
**Source:** Article AI92_Ep06_Article_v2.0, "Reliability Strategies 9.2: Location Strategies and Job Plans" (sections 2 to 10)
**Target length:** 13 min 00 s (hard cap 15 min). Spoken words about 1,400 at about 125 words a minute, with visual pauses on code and tables.
**Voice:** Ada's slide-narration voice is an OPEN DECISION for Flavio (Gemini Flash TTS free tier only); Ada's on-camera HeyGen voice is never cloned. No background noise.
**Theme:** IBM Maximo blue. Chapter bar at the bottom of every frame.
**Presenter:** Ada (AI-generated presenter, labelled as AI on screen). Challenger avatar asks the questions marked CHALLENGER.
**Presenter slots** are marked [ADA ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2). Every ADA line also works as voice-over if the clip is not used.

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| DB2 | "D B two" | Always capitals on screen; never "Db2". |
| ORACLE | "Oracle" | Capitals on screen. |
| SQL SERVER | "sequel server" | Capitals on screen. |
| Maximo 7.6.1.2 | "Maximo seven point six point one point two" | Never bare "7.6" in titles. |
| Maximo Application Suite 9.2 | "Maximo Application Suite nine point two" | Never "MAS". |
| PM, PMs | "P M", "P Ms" | |
| FMEA | "F M E A" | |
| RPN | "R P N" | |
| STRATEGYBUILDER | "strategy builder" | |
| STRATEGYIMPLEMENTER | "strategy implementer" | |
| Go-Live | "go live" | Never "go leave". |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | Maintenance by accumulation | 0:12 | 1:05 |
| 2 | What Reliability Strategies is | 1:17 | 1:30 |
| 3 | What changed on 25 June 2026 | 2:47 | 1:35 |
| 4 | Asset or location? | 4:22 | 1:25 |
| 5 | Profiling the PM programme | 5:47 | 1:50 |
| 6 | Keep, replace or retire | 7:37 | 1:20 |
| 7 | Three invented cases | 8:57 | 1:25 |
| 8 | The checklist | 10:22 | 1:20 |
| 9 | Close and end card | 11:42 | 1:18 |
| | **Total** | | **13:00** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "Maximo Application Suite 9.2 and AI". Title: "Reliability Strategies 9.2: Location Strategies and Job Plans". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** Maximo Application Suite nine point two and A I. Today: Reliability Strategies in nine point two, location strategies and job plans.

---

## 1. Maintenance by accumulation (0:12 to 1:17)

**[ADA ON SCREEN]** Ada standing close to her desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner.

**ADA:** I'm Ada, an AI-generated presenter. Let's talk about how preventive maintenance really grows. A job plan written for one site is copied to the next. A P M is added after a failure. And nobody ever retires the P M that stopped making sense.

**ON SCREEN:** Timeline from year 1 to year 10; PM icons multiply and overlap; three near-identical job plan cards stack up.

**NARRATION:** After ten years on Maximo seven point six point one point two, the programme reflects history more than reliability analysis. Reliability Strategies is I B M's answer inside Maximo Application Suite. And the nine point two release added two things that change how you should plan the upgrade.

**CHALLENGER:** Why does that matter before the upgrade? Can't we just move everything and look later?

**ADA:** You can, and it's often the right first step. But if you don't decide what you'll do with each P M before you move, you carry the waste across, and the decisions get harder after go-live.

---

## 2. What Reliability Strategies is (1:17 to 2:47)

**ON SCREEN:** IBM documentation card: "Library: hundreds of assets, tens of thousands of possible failures." Then a licence badge: "Separately licensed library data."

**NARRATION:** I B M's documentation describes a library containing hundreds of assets and tens of thousands of possible failures, across operating contexts. For each asset type you see failure modes, mitigation activities and boundaries. You can also build custom strategies from your own studies. Two practical points. The library data is separately licensed. And from Maximo Manage nine point zero, no extra integration set-up is needed.

**ON SCREEN:** Vocabulary ladder builds bottom to top: "Failure mode" → "Action" → "Mitigation activity" → "Job plan and PM".

**NARRATION:** The vocabulary is worth thirty seconds. A failure mode is a component, a mechanism and an influence. An action is a task with a time-based or meter-based frequency. A mitigation activity groups actions you'd schedule together. And that's where job plans and P Ms come from.

**ON SCREEN:** Four security group badges: RELIABILITYSTRATEGIES, STRATEGYBUILDER, STRATEGYIMPLEMENTER, STRATEGYVIEWER. Status strip: Draft → Ready for review → Complete (padlock).

**NARRATION:** Access uses security groups. Builders create strategies; implementers can't edit them. Strategies move from draft to ready for review to complete, and a complete strategy is locked. Your normal site security still applies. So if a central reliability team will build strategies for every site, check now that it can actually see every site.

---

## 3. What changed on 25 June 2026 (2:47 to 4:22)

**ON SCREEN:** Date card: "Reliability Strategies 9.2 released 25 June 2026." Two feature cards slide in: "Locations support" and "Job plan and PM support".

**NARRATION:** I B M released Reliability Strategies nine point two on the twenty-fifth of June twenty twenty-six. Its product overview lists two changes that matter here. First, you can apply strategies to Maximo locations, and track implementation against them. Second, you can create, manage and link job plans, P Ms and master P Ms directly from mitigation activities.

**ON SCREEN:** Implementation Dashboard mock-up with coverage bars and gaps, labelled "Illustrative".

**NARRATION:** An implementation dashboard shows coverage and gaps. And the overview adds A I to generate mitigation activities and maintenance actions, with the Maximo A I Service listing boundary and failure list recommendations on an I B M Granite model.

**ON SCREEN:** Amber label: "To confirm for your release: which Manage release, and which strategy status, generates job plans and PMs."

**NARRATION:** One honest caveat. A practitioner's lab published in November reports that I B M's documentation places job plan and P M generation in Manage nine point three, on a complete strategy, while the author ran it on nine point two with a draft. Confirm the behaviour for your release before you plan around a button.

**CHALLENGER:** So which matters more, locations or job plans?

**ADA:** Job plans close the gap between analysis and scheduled work. Locations decide whether the strategy survives the next equipment swap. You need both.

---

## 4. Asset or location? (4:22 to 5:47)

**ON SCREEN:** Split screen. Left: plant room position "AHU-01" with three different units replacing each other over time. Right: a circuit breaker travelling to a repair shop and back to a different bay.

**NARRATION:** Here's the decision in one picture. On the left, an air handling position in a plant room. Units are replaced like for like, and what carries the risk is the function at that position. That's a location strategy. On the right, a breaker that travels through a repair shop. The risk travels with the unit. That's an asset strategy.

**ON SCREEN:** Decision table: what carries the risk; how units are replaced; where history is read; where PMs are planned today; who owns the decision.

**NARRATION:** Five questions settle most cases. What carries the risk? How are units replaced? Where do you read history? Where are P Ms planned today? And who owns the decision?

**ON SCREEN:** Rule of thumb card: "Put the strategy where the work order would be raised if it failed tomorrow."

**NARRATION:** Our rule of thumb: put the strategy where the work order would be raised if the equipment failed tomorrow. If the answer changes from site to site, fix the hierarchy before you build the strategy.

---

## 5. Profiling the PM programme (5:47 to 7:37)

**ON SCREEN:** Code panel: Q1, active PMs by class and target type (asset, location, route).

**NARRATION:** Before deciding anything, profile what you have, with read-only queries on a replica. First: active P Ms by class, and whether each sits on an asset, a location, or a route.

**ON SCREEN:** Code panel: Q2, distinct job plans per class. Bar chart: one class with 46 job plans highlighted. Caption: "Synthetic".

**NARRATION:** Store the results with the date, because they become your baseline. Second: how many distinct job plans each class uses. More than five for one plant type usually means copies made site by site. Third: job plans with the same description and different numbers.

**ON SCREEN:** Code panel: Q4, PMs with no work in 24 months. Three-column date table: DB2 `CURRENT TIMESTAMP - 24 MONTHS`; ORACLE `ADD_MONTHS(SYSDATE, -24)`; SQL SERVER `DATEADD(month, -24, GETDATE())`.

**NARRATION:** Fourth: active P Ms that generated no work at all in two years. Fifth: intervals normalised to days, so you can compare them with library frequencies. The date logic differs between D B two, Oracle and sequel server; the article has all three forms.

**ON SCREEN:** Location tree; many locations float with no parent. Caption: "Orphan operating locations in the primary system."

**NARRATION:** Then the foundations. Operating locations with no parent in the primary hierarchy. Assets and locations with no classification. And how much corrective work carries failure codes, because without that you can't check a failure mode against your own history.

**CHALLENGER:** We don't flag statutory P Ms at all. How do we find them?

**ADA:** Most organisations don't, in base Maximo. Find the rule they actually use, a work type, a specification or a naming convention, and test it on a sample with your compliance lead before anything else.

---

## 6. Keep, replace or retire (7:37 to 8:57)

**ON SCREEN:** Three columns build: "Keep" (statutory, contractual, already aligned), "Replace" (by strategy-driven job plans and PMs after Go-Live), "Retire" (no credible failure mode).

**NARRATION:** Now the decision that protects go-live. Every P M in the pilot class is marked keep, replace or retire, with a reason. Keep what's statutory, contractual or already aligned. Replace what strategy-driven job plans will cover. Retire what no longer addresses a credible failure mode.

**ON SCREEN:** Register spreadsheet; a red cross over "custom field".

**NARRATION:** Record the decisions in a programme register, not a new custom field. Migrate everything unchanged, then replace in waves after go-live.

**ON SCREEN:** Job plan standard card: naming, task structure, crafts and durations, materials, safety and permits.

**NARRATION:** And before anyone generates a single job plan, agree the standard: naming, task structure, crafts, durations, materials and safety content. Generating job plans quickly only helps if they all look the same.

**CHALLENGER:** Who should make the keep, replace or retire call? Planners or engineers?

**ADA:** The reliability engineer is responsible, the planner and site engineer are consulted, and the compliance lead is accountable for anything statutory. Write that down before the first workshop, so nobody argues about it in the third.

---

## 7. Three invented cases (8:57 to 10:22)

**ON SCREEN:** Three scenario cards, each labelled "Fictional". Card one: "DEMO Rail: 48 tunnel fans, no library match".

**NARRATION:** Three invented cases. A metro operator maintains forty-eight reversible tunnel fans by position, and the library has no exact match. It duplicates the closest strategy as a custom one, adds the reversing duty, and applies it to the fan locations. No match is a starting point, not a blocker.

**ON SCREEN:** Card two: "DEMO Grid: breakers travel, bays don't".

**NARRATION:** An electricity distributor rotates breakers through a repair shop. Breaker strategies stay on assets, with master P Ms, while transformer bays, which never move, get location strategies. One organisation, both answers. Decide per class, never once for the whole company.

**ON SCREEN:** Card three: "DEMO Ports: 11% silent PMs".

**NARRATION:** And a ports authority finds that eleven percent of its active P Ms generated no work in two years. Many were route P Ms, but a hundred and forty belonged to cranes that no longer exist. Retire those before the migration, or they'll distort every coverage figure on the dashboard after go-live.

---

## 8. The checklist (10:22 to 11:42)

**[ADA ON SCREEN]** Ada at the table, tablet raised, presenting the list; slides return full screen after two lines.

**ADA:** Let's bring it together. Here's what we'd want ticked before you build your first strategy.

**ON SCREEN:** Checklist ticks one by one, chapter bar shows "Checklist".

**NARRATION:** Library licence confirmed. Release behaviour for job plans and P Ms confirmed. A pilot class chosen, and its baseline stored. The statutory rule agreed with compliance. Keep, replace or retire decided for every pilot P M. Classifications mapped to library asset types. Asset or location decided per class. The hierarchy fixed where locations will carry strategies. Job plan standards approved. Security designed, including cross-site access. And a same-day switch-over, so old and new P Ms never run together.

**CHALLENGER:** Does Maximo check the risk scores and intervals we enter?

**ADA:** Not against your history, according to that same lab. That's the engineer's job, and it's why failure codes matter. Review coverage and corrective work trends every quarter, and adjust a strategy whenever failure history shows a gap it didn't predict.

---

## 9. Close and end card (11:42 to 13:00)

**ON SCREEN:** Summary slide with three takeaways: "Decide before you migrate", "Put strategies where the work is raised", "Standards before generation".

**NARRATION:** Three things to take away. Decide before you migrate, and change after you migrate. Put each strategy where the work order would be raised. And agree standards before you generate anything. Nine point two closes a long gap between reliability analysis and the work that actually gets scheduled. The upgrade is the moment to clean up the programme, not just move it.

**ON SCREEN:** Article pointer: "Full article with eight profiling queries, DB2, ORACLE and SQL SERVER date forms, classification mapping template and checklist: scaitechs.com, Insights."

**NARRATION:** The full article, with every query, the mapping template and the checklist, is on the Sky Tecks website, in Insights. Next in the series: a healthcare estate puts all of this into practice.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, pointer to the next video "Scenario: Location Strategies and PM Rationalisation for a Healthcare Estate". Disclaimer: "Indicative information only. Examples are synthetic. Validate with IBM documentation for your release and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content." AI presenter notice: "Ada is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are A I generated. Examples are synthetic; always validate with I B M's documentation for your release.

---

## Short (2 to 3 minutes) cut plan

Chapter 1 (Ada's opening line on accumulation), chapter 3 (the two 9.2 features and the "to confirm" caveat), chapter 4 (the split-screen asset or location picture and the rule of thumb), and the three takeaways from chapter 9. Presenter only in the opening line.

## Reel (40 to 60 seconds) cut plan

Ada on screen throughout: "Preventive maintenance grows by accumulation." Then the split-screen card: "Plant room position: location strategy. Travelling breaker: asset strategy." Then "Put the strategy where the work order would be raised if it failed tomorrow." End card with the article link and the AI presenter label.
