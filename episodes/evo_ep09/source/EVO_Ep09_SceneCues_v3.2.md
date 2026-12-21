---
peer_review: PeerReview_EVO_Ep09_v1.0 (21 Dec 2026, Team account peer-review worker P1): script v2.0 unchanged; scene plan v3.2 supersedes EVO_Ep09_SceneCues_v3.1.md
clearance: public
title: EVO_Ep09 scene-cue script v3.2 (Visual Standard v3)
source: EVO_Ep09_Script_v2.0.md (Drive 1B_i5rV9NL17CtKF2z7x5WarWpsnKRPGq, unchanged in peer review), narration identical word for word (validated)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
---

# Client Portals With MRI Evolution Reach: Visibility for FM Clients Without Extra Workload

**Episode:** EVO_Ep09. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** MRI Evolution dark green #1B5E3A (light #3E8E63). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. **Code panels:** code_na=true (the source has 0 code/SQL visual(s); none invented, as the topic is not code-centred).

## How to read this file

- Spoken text is unchanged from the source. Labels: `NARRATION` = presenter voice-over; `ADA` lines keep the label `ADA`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph or sentence may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step on the next word (for R01 sources, steps fire on the SCREEN anchor phrases). `brief` keeps the source's ON SCREEN / SCREEN content (its labels are the on-screen text); "Derived from narration" marks scenes added because the source had no visual there. `est` = estimated time at 145 words a minute plus reading holds.
- **v3.1:** scenes with `upgraded_v3.1=yes` replace the v3.0 placeholder scenes that were marked "Derived from narration". Their fields (nodes, edges, columns, rows, payload, code, milestones, items) are the on-screen content. Figures in them are either spoken in the script or labelled synthetic or illustrative on screen; names in payloads are fictional.
- Numbers on counters and charts are only figures spoken in the script or its synthetic scenarios, labelled "illustrative" on screen. No new figures are invented.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card.

---

## 1. The phone call nobody needs

[[T01 hook_burst | id=S01 | text="The call nobody needs" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | broll="Full-bleed B-roll: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:03.3 (3 s)"]]

**NARRATION:** It's ten past four on a Thursday.
[[TS title_slide | id=S02 | text="Client Portals With MRI Evolution Reach: Visibility for FM Clients Without Extra Workload" | brief="House-style title slide (made by the factory): series banner, episode title, SCAITECHS logo" | beats=1.2;2.4 | motion="house-style title slide; elements slide in staggered 0.1 s" | hold=3.5 | est="0:03.3-0:06.8 (4 s)"]]
[[CW chapter_wipe | id=S03 | text="Chapter 1 - The call nobody needs" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:06.8-0:07.4 (1 s)"]]
[[T02 presenter | id=S04 | text="A site contact rings the helpdesk..." | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | keywords="The question is always the same..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:07.4-0:16.9 (10 s)"]]
A site contact rings the helpdesk for the third
[[+ step=2]]
time this week.
[[+ step=3]]
The question is always the same:
[[+ step=4]]
has anyone been out yet?

[[T04 architecture | id=S05 | text="Why a portal at all" | brief="cards screen, heading 'Why a portal at all': Status chasing: Repeated calls asking whether anyone has attended; Helpdesk time: Four minutes per call with nothing new learned; A promise: Everything the client sees becomes a commitment" | items="Status chasing: Repeated calls asking whether anyone has attended; Helpdesk time: Four minutes per call with nothing new learned; A promise: Everything the client sees becomes a commitment" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="0:16.9-0:45.9 (29 s)"]]

**NARRATION:** The helpdesk operator opens the job,
[[+ step=2]]
reads the notes, and says an engineer attended this
[[+ step=3]]
morning and parts are on order.
[[+ step=4 | text="Helpdesk time"]]
The call takes four minutes.
[[+ step=5]]
Nobody learns anything new, and the operator is not
[[+ step=6]]
answering the next caller, who might have a real
[[+ step=7]]
problem.

[[+ step=8]]
**NARRATION:** Multiply that by every site and every client, and you have one of the largest sources of avoidable helpdesk traffic
[[+ step=9]]
in facilities management.

[[PH photo | id=S06 | text="The call nobody needs" | photo="Full-bleed: small office meeting around a laptop, faces not identifiable" | kw="office meeting laptop; facilities manager laptop" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:45.9-1:14.4 (29 s)"]]

**NARRATION:** A client portal sits between the client and the provider.
[[+ step=2]]
Clients see what is happening at their buildings without phoning.
[[+ step=3]]
Providers show their performance without spending days assembling a monthly pack.

[[+ step=4]]
**NARRATION:** In this episode we look at MRI Evolution Reach, using only what MRI Software says about it publicly,
[[+ step=5]]
and then at the design work that decides whether a portal builds trust
or simply generates new questions.

[[T15 challenger | id=S07 | text="Isn't a portal just a website with a login?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="1:14.4-1:18.5 (4 s)"]]

**[FRENCH CHALLENGER]:** Isn't a portal just a website with a login?

[[T03 pip | id=S08 | text="Technically, yes." | main="answer keywords build beside the presenter" | keywords="Practically, it's a promise.; Everything the client sees becomes a..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="1:18.5-1:27.6 (9 s)"]]

**NARRATION:** Technically, yes.
Practically, it's a promise.
[[+ step=2]]
Everything the client sees becomes a commitment, so the preparation matters more than the screens.

---

## 2. What MRI says about Reach

[[CW chapter_wipe | id=S09 | text="Chapter 2 - What MRI says about Reach" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:27.6-1:28.2 (1 s)"]]

[[PH photo | id=S10 | text="What MRI says about Reach" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:28.2-1:38.1 (10 s)"]]

**NARRATION:** Let's be precise about the product.
[[+ step=2]]
MRI Software's public resource page describes MRI Evolution Reach as a client engagement portal for facilities management.

[[T13 checklist | id=S11 | text="Publicly described capabilities" | brief="check screen, heading 'Publicly described capabilities': Log requests: Clients log maintenance requests themselves; Track progress: Clients review the progress of their requests; Reports and documents: Access to authorised reports and documentation; Everything else: Dashboards, configuration, licensing: confirm for your release" | items="Log requests: Clients log maintenance requests themselves; Track progress: Clients review the progress of their requests; Reports and documents: Access to authorised reports and documentation; Everything else: Dashboards, configuration, licensing: confirm for your release" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="1:38.1-2:06.1 (28 s)"]]

**NARRATION:** According to that page, clients can
[[+ step=2 | text="Log requests"]]
log maintenance requests themselves,
[[+ step=3 | text="Track progress"]]
review the progress of their requests, and access
[[+ step=4 | text="Reports and documents"]]
authorised reports and documentation.
[[+ step=5]]
MRI frames the aim as driving efficiencies and customer satisfaction, while freeing the helpdesk to focus on client experience.

[[+ step=6]]
**NARRATION:** MRI's public blog on MRI Evolution version seven also lists a Reach Dashboard among the modules it highlights,
[[+ step=7]]
without giving detail.

[[T04 architecture | id=S12 | text="What is public, what to confirm" | brief="Upgraded v3.1 (built from the script facts): three-zone diagram separating MRI Software's public description of Reach, the points to confirm, and this episode's scope" | nodes="Public description: MRI Evolution Reach, client engagement portal; Log maintenance requests; Review request progress; Authorised reports and documentation; Reach Dashboard (named in the version seven blog, no detail); Confirm with MRI Software: dashboards, configuration, licensing, editions; This episode: client-portal good practice, any platform" | edges="Public description -> Log maintenance requests; Public description -> Review request progress; Public description -> Authorised reports and documentation; Public description -> Reach Dashboard; Reach Dashboard -> Confirm with MRI Software; Confirm with MRI Software -> This episode" | highlight="the 'Confirm' node draws with an amber badge on 'should all be confirmed'; the scope node glows on 'whichever platform holds the data'" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="2:06.1-2:28.4 (22 s)"]]

**NARRATION:** That's the extent of the public description.
[[+ step=2]]
Specific dashboards, configuration options, licensing and editions should all be confirmed with MRI Software for your release.
[[+ step=3]]
When we talk about design in the rest of this episode,
[[+ step=4]]
we are describing good practice for client portals in general,
and it applies whichever platform holds the data.

---

## 3. Three jobs a portal must do

[[CW chapter_wipe | id=S13 | text="Chapter 3 - Three jobs of a portal" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:28.4-2:29.0 (1 s)"]]

[[PH photo | id=S14 | text="Three jobs of a portal" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:29.0-2:33.5 (5 s)"]]

**NARRATION:** A portal earns its place if it does three jobs.

[[T04 architecture | id=S15 | text="What a portal is for" | brief="cards screen, heading 'What a portal is for': Fewer calls: Status visible, so status-chasing calls disappear; Transparency: Clients see statutory and reactive performance; One document source: Certificates and reports in one place" | items="Fewer calls: Status visible, so status-chasing calls disappear; Transparency: Clients see statutory and reactive performance; One document source: Certificates and reports in one place" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="2:33.5-3:02.1 (29 s)"]]

**NARRATION:** First, it
[[+ step=2 | text="Fewer calls"]]
reduces avoidable contact.
[[+ step=3]]
If clients can see the status of their request, a large share of status-chasing calls simply disappear.

[[+ step=4]]
**NARRATION:** Second, it
[[+ step=5 | text="Transparency"]]
builds confidence through transparency.
A client who can see that statutory tasks are done,
[[+ step=6]]
and that reactive jobs are attended on time, is far more likely to trust the provider during a difficult conversation,
[[+ step=7]]
such as a missed target or a budget overrun.

[[T07 comparison | id=S16 | text="One place for documents" | brief="Upgraded v3.1 (built from the script facts): comparison of scattered documents and a single portal source, with the verdict strip underneath" | columns="Scattered today; Single source in the portal" | rows="Certificates: a dozen email threads / one library, by site and asset; Inspection reports: a shared drive only one person understands / same library, same naming; Contract reports: attachments to monthly emails / published once, always current" | verdict="strip under the table: does none of the three jobs = decoration; does one badly, such as stale statuses = damages trust; decide the job that matters most per client, design for it first" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="3:02.1-3:36.0 (34 s)"]]

**NARRATION:** Third, it becomes a single source for documents.
Certificates, inspection reports and contract reports sit in one place,
[[+ step=2]]
instead of being scattered across a dozen email threads and a shared drive that only one person understands.

[[+ step=3]]
**NARRATION:** If a portal does none of these, it is decoration.
[[+ step=4]]
If it does one badly, for example showing stale statuses, it actively damages trust.
[[+ step=5]]
So before configuring anything, decide which of the three jobs matters most to each client,
[[+ step=6]]
and design for that first.

---

## 4. Start with the client's questions

[[CW chapter_wipe | id=S17 | text="Chapter 4 - The client's questions" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:36.0-3:36.6 (1 s)"]]

[[PH photo | id=S18 | text="The client's questions" | photo="Full-bleed: close-up of a fire door closer on a plain fire door" | kw="fire door closer detail; fire extinguisher on wall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:36.6-3:46.5 (10 s)"]]

**NARRATION:** The best portal projects start with a list of questions, not a list of screens.
[[+ step=2]]
Write down what each client audience actually asks.

[[T04 architecture | id=S19 | text="Three audiences, three depths" | brief="flow screen, heading 'Three audiences, three depths': Site contacts: Report a problem, see status, know attendance; Client FM managers: Open work, overdue, compliance, certificates; Senior stakeholders: Service levels, trends and risks" | items="Site contacts: Report a problem, see status, know attendance; Client FM managers: Open work, overdue, compliance, certificates; Senior stakeholders: Service levels, trends and risks" | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="3:46.5-4:10.0 (24 s)"]]

**NARRATION:** Building users and site contacts ask:
[[+ step=2 | text="Site contacts"]]
how do I report a problem, what is happening with the issue I reported, and when will someone attend?

[[+ step=3]]
**NARRATION:** Client facilities managers ask: what is open at my sites and what is overdue,
[[+ step=4 | text="Client FM managers"]]
are we compliant on statutory maintenance, and where is the latest certificate for a given asset?

[[T07 comparison | id=S20 | text="Same portal, three depths" | brief="Upgraded v3.1 (built from the script facts): three-column audience table built from the questions each audience asks" | columns="Building user or site contact; Client facilities manager; Senior stakeholder" | rows="Asks: how do I report it, what is happening, when will someone attend / what is open and overdue, are we compliant, where is the latest certificate / are service levels met, what are the reactive volume and cost trends, where are the risks; Needs: a simple form and a status / site lists and a compliance view / a handful of trend lines, not a job list" | highlight="Senior stakeholder column reveals on 'Senior stakeholders ask'; the 'Needs' row highlights each column as its depth is named" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="4:10.0-4:33.2 (23 s)"]]

**NARRATION:** Senior stakeholders ask: is the contract performing against its service levels,
[[+ step=2]]
what are the trends in reactive volumes and costs, and where are the risks?

[[+ step=3]]
**NARRATION:** Each audience needs a different depth.
A site contact wants a simple form and a status.
[[+ step=4]]
A senior stakeholder wants a handful of trend lines, not a job list.

[[T15 challenger | id=S21 | text="Can one portal really serve all three audiences?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:33.2-4:36.9 (4 s)"]]

**[SPANISH CHALLENGER]:** Can one portal really serve all three audiences?

[[T03 pip | id=S22 | text="It can, if access and content are..." | main="answer keywords build beside the presenter" | keywords="Map each question to a page..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="4:36.9-4:50.9 (14 s)"]]

**NARRATION:** It can, if access and content are designed by audience from day one.
[[+ step=2]]
Map each question to a page, a report or a document,
[[+ step=3]]
and anything without an owner waits for phase two.

---

## 5. Designing the request form

[[CW chapter_wipe | id=S23 | text="Chapter 5 - Designing the request form" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:50.9-4:51.5 (1 s)"]]

[[PH photo | id=S24 | text="Designing the request form" | photo="Full-bleed: industrial pump and pipework, slow pan" | kw="industrial water pump; pump station pipes" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:51.5-5:04.4 (13 s)"]]

**NARRATION:** Self-service requests only help if they arrive in good shape.
[[+ step=2]]
A badly logged request costs the helpdesk more than a phone call,
[[+ step=3]]
because someone has to chase the missing detail.

[[T13 checklist | id=S25 | text="A request that arrives ready" | brief="check screen, heading 'A request that arrives ready': Plain language: Client-friendly problem types mapped to internal codes; Own locations: Only the client's sites, rooms where relevant; Photographs: A picture often saves a wasted visit; Emergencies by phone: Number on every page, never queued" | items="Plain language: Client-friendly problem types mapped to internal codes; Own locations: Only the client's sites, rooms where relevant; Photographs: A picture often saves a wasted visit; Emergencies by phone: Number on every page, never queued" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="5:04.4-5:31.9 (28 s)"]]

**NARRATION:** Use plain-language problem types.
A client should pick "toilet not flushing", not an internal trade code.
[[+ step=2]]
Map the plain-language list to your internal problem types behind the scenes.
[[+ step=3]]
Keep the list short, because a list of sixty options ends with everyone choosing "other".

[[+ step=4]]
**NARRATION:** Make location selection easy,
[[+ step=5 | text="Own locations"]]
limited to the client's own sites and buildings, with rooms only where they matter.

[[T11 pitfall | id=S26 | text="Emergencies need a phone call" | brief="Upgraded v3.1 (built from the script facts): pitfall card about emergencies logged on a portal, with the form-design fixes on the back" | pitfall="A leak logged on the portal at six on a Friday evening waits in a queue" | fix="Emergency number on every page; safety-critical issues phoned in; photo upload on the form, so a dripping valve gets the right parts first time" | motion="warning icon shakes once; card flips from red-tinted Pitfall to area-colour Fix" | upgraded_v3.1=yes | est="5:31.9-5:56.3 (24 s)"]]

**NARRATION:** Let requesters attach a photograph.
[[+ step=2]]
A picture of a dripping valve often saves a wasted visit with the wrong parts.

**NARRATION:** Route emergencies clearly.
[[+ step=3]]
Safety-critical issues must be phoned in, and the emergency number should be on every page.
[[+ step=4]]
A leak logged on a portal at six on a Friday evening needs a phone call, not a queue.

[[T14 timeline | id=S27 | text="Every request gets a reference" | brief="Upgraded v3.1 (built from the script facts): request lifecycle line; a reference chip pops at submission and travels with the request through the simplified statuses" | milestones="Submitted on the portal; Reference returned: REQ-104562; Logged; Assigned; Attended; Completed; Closed" | highlight="on 'a reference the client can quote' the chip pops and rides the now marker" | illustrative="Synthetic reference number" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="5:56.3-6:01.2 (5 s)"]]

**NARRATION:** Finally, every request should return a reference the client can quote.

---

## 6. Status clients can trust

[[CW chapter_wipe | id=S28 | text="Chapter 6 - Status clients can trust" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:01.2-6:01.8 (1 s)"]]

[[PH photo | id=S29 | text="Status clients can trust" | photo="Full-bleed: railway tracks at dusk, no logos" | kw="railway tracks at dusk; bus depot" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:01.8-6:13.8 (12 s)"]]

**NARRATION:** Status is where portals most often disappoint.
If internal statuses are technical, or updated late, the client sees confusing
[[+ step=2]]
or stale information, and the phone starts ringing again.

[[T04 architecture | id=S30 | text="A client-facing status set" | brief="flow screen, heading 'A client-facing status set': Logged: Request received and referenced; Simplified: Internal sub-statuses stay internal or grouped; Current: Updated when work happens, not hours later; Client notes: Written for a client audience" | items="Logged: Request received and referenced; Simplified: Internal sub-statuses stay internal or grouped; Current: Updated when work happens, not hours later; Client notes: Written for a client audience" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="6:13.8-6:42.3 (29 s)"]]

**NARRATION:** Show a simplified status set.
[[+ step=2 | text="Logged"]]
Logged, assigned, attended, completed and closed is usually enough.
Internal sub-statuses, such as awaiting quote approval or awaiting parts,
[[+ step=3 | text="Simplified"]]
can stay internal or be grouped under a single client-friendly label.

**NARRATION:** Keep statuses current.
[[+ step=4]]
The portal is only as good as the discipline of engineers and planners in updating jobs.
[[+ step=5]]
If an engineer completes a job at ten and updates it at four,
[[T08 metric | id=X12 | text="6 hours" | brief="Counter for the figure spoken here: '6 hours' (the client spends six hours believing nothing happened.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="6:42.3-6:45.7 (3 s)"]]
the client spends six hours believing nothing happened.

[[T03 pip | id=S31 | text="Notes written for the client" | brief="Upgraded v3.1 (built from the script facts): beside the presenter, a two-panel comparison of client-visible notes" | main="Left panel, green tick, 'Helps': 'Isolated, parts ordered, return Tuesday.' Right panel, red cross, 'Stays internal': internal shorthand such as 'iso, awt pts, rtn tue'; a frustrated comment such as 'access refused again, chase site'. Footer toggle: client-visible ON / OFF per note type" | illustrative="Synthetic notes" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | upgraded_v3.1=yes | est="6:45.7-6:59.3 (14 s)"]]

**NARRATION:** Decide which notes are client-visible, and train staff to write those notes for a client audience.
[[+ step=2]]
"Isolated, parts ordered, return Tuesday" helps.
Internal shorthand, or a frustrated comment about access, does not.

[[T15 challenger | id=S32 | text="Should we fix status discipline before launch or after?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="6:59.3-7:03.4 (4 s)"]]

**[FRENCH CHALLENGER]:** Should we fix status discipline before launch or after?

[[T03 pip | id=S33 | text="Before." | main="answer keywords build beside the presenter" | keywords="Measure how quickly jobs are updated...; If the answer is days rather..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:03.4-7:11.7 (8 s)"]]

**NARRATION:** Before.
Measure how quickly jobs are updated today.
If the answer is days rather than hours, fix that first,
[[KT kinetic | id=X09 | text="Status clients can trust" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:11.7-7:15.8 (4 s)"]]
or the portal will publish the problem to your client.

---

## 7. Reports, documents and boundaries

[[CW chapter_wipe | id=S34 | text="Chapter 7 - Documents and boundaries" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:15.8-7:16.4 (1 s)"]]

[[PH photo | id=S35 | text="Documents and boundaries" | photo="Full-bleed: tidy desk with laptop and paperwork, top-down" | kw="office desk paperwork laptop; approval stamp desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:16.4-7:22.2 (6 s)"]]

**NARRATION:** MRI's public description mentions access to authorised reports and documentation.
Three practical points.

[[T04 architecture | id=S36 | text="Documents clients can find" | brief="cards screen, heading 'Documents clients can find': Segregation: Each client sees only their own sites and data; Test logins: One real test login per client before launch; Naming: Type, site, asset and date in every file name; Routine: Who uploads, who checks, by when" | items="Segregation: Each client sees only their own sites and data; Test logins: One real test login per client before launch; Naming: Type, site, asset and date in every file name; Routine: Who uploads, who checks, by when" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:22.2-7:45.4 (23 s)"]]

**NARRATION:** Control what each client sees.
Clients must
[[+ step=2 | text="Segregation"]]
only see their own sites and their own data, with no exceptions.
[[+ step=3]]
MRI's product page describes data segregation by facility, contract or region.
[[+ step=4]]
Confirm with MRI Software how that applies to the portal in your configuration, and
[[+ step=5 | text="Test logins"]]
test it with a real login for each client before launch.

[[T13 checklist | id=S37 | text="Naming and publishing routine" | brief="Upgraded v3.1 (built from the script facts): checklist with the naming pattern and the three publishing-routine questions" | items="Name pattern: document type, site, asset, month and year; Example: Gas Safety Certificate, DEMO Riverside House, Boiler 2, November 2026; Not: Scan_0042; Who uploads the document; Who checks it; Working days after the visit by which it must appear" | highlight="the 'Scan_0042' item appears struck through; a library thumbnail fills and then greys out on 'quietly decays'" | illustrative="Fictional site name" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | upgraded_v3.1=yes | est="7:45.4-8:14.3 (29 s)"]]

**NARRATION:** Name documents consistently.
[[+ step=2]]
A certificate called "Gas Safety Certificate, DEMO Riverside House, Boiler 2, November 2026" can be found in seconds.
[[+ step=3]]
A file called "Scan underscore zero zero four two" cannot.

**NARRATION:** Agree a publishing routine.
[[+ step=4]]
Who uploads the document, who checks it, and how many working days after the visit it must appear.
[[+ step=5]]
Without a routine, the document library is complete for a month and then quietly decays.

[[T05 migration_path | id=S38 | text="When a client leaves" | brief="Upgraded v3.1 (built from the script facts): from-to path for a client exit or a site moving provider, with the three decisions agreed in advance" | from="Client leaves, or a site moves to another provider" | to="Access removed cleanly, documents handed over" | steps="Which documents stay available; For how long; Who removes access" | risk_flag="on the last step: agree at the start, not during the exit" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | upgraded_v3.1=yes | est="8:14.3-8:27.9 (14 s)"]]

**NARRATION:** One more boundary to agree: what happens when a client leaves, or a site moves to another provider.
[[+ step=2]]
Decide in advance which documents stay available, for how long, and who removes access.
[[KT kinetic | id=X08 | text="Documents and boundaries" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:27.9-8:33.3 (5 s)"]]
It's much easier to agree that at the start than during an exit.

---

## 8. When to add Microsoft Power BI

[[CW chapter_wipe | id=S39 | text="Chapter 8 - When to add Power BI" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:33.3-8:33.9 (1 s)"]]

[[PH photo | id=S40 | text="When to add Power BI" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:33.9-8:47.6 (14 s)"]]

**NARRATION:** Some clients want richer analysis than a portal provides, for example combining facilities data with their own property,
[[+ step=2]]
energy or finance data.
Microsoft Power BI is commonly used for that.
Two cautions.

[[T04 architecture | id=S41 | text="Portal plus external reporting" | brief="window screen, heading 'Portal plus external reporting': One definition: Same calculation in portal and report; Row-level security: Each client restricted to their own data; Mixed platforms: Align statuses, definitions and naming" | items="One definition: Same calculation in portal and report; Row-level security: Each client restricted to their own data; Mixed platforms: Align statuses, definitions and naming" | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="8:47.6-8:50.0 (2 s)"]]

**NARRATION:** Keep one set of definitions.
[[T08 metric | id=X10 | text="96%" | brief="Counter for the figure spoken here: '96%' (If the portal says ninety-six per cent compliance and the Microsoft Power BI report says ninety-four)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="8:50.0-8:56.7 (7 s)"]]
If the portal says ninety-six per cent compliance and the Microsoft Power BI report says ninety-four,
[[T04 architecture | id=X11 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="8:56.7-9:08.2 (12 s)"]]
trust erodes immediately, and the next meeting is about arithmetic instead of buildings.
[[+ step=4]]
Agree one calculation for each measure, write it down, and use it in both places.

[[T07 comparison | id=S42 | text="Portal first, external layer when it pays" | brief="Upgraded v3.1 (built from the script facts): comparison of a well-run portal with an added Microsoft Power BI layer" | columns="Portal plus concise monthly report; Plus Microsoft Power BI layer" | rows="Best for: most clients / large or multi-provider clients; Data boundaries: segregation by facility, contract or region, confirm for the portal / row-level security, designed and tested for every role before sharing; Definitions: one calculation per measure / the same written calculation" | highlight="row-level security cell shows a test checklist with one tick per role" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="9:08.2-9:36.3 (28 s)"]]

**NARRATION:** Respect data boundaries.
Row-level security in Microsoft Power BI can restrict each client to their own data,
[[+ step=2]]
but only if it is designed and tested properly.
Test every role before sharing anything.

[[+ step=3]]
**NARRATION:** Our view: for most clients, a well-run portal covering requests,
[[+ step=4]]
status and documents, plus a concise monthly performance report, meets the need.
[[+ step=5]]
An external reporting layer adds most value for large or multi-provider clients.

[[T15 challenger | id=S43 | text="What if we run more than one platform across our contracts?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:36.3-9:41.3 (5 s)"]]

**[SPANISH CHALLENGER]:** What if we run more than one platform across our contracts?

[[T03 pip | id=S44 | text="Then align status sets, service-level definitions and..." | main="answer keywords build beside the presenter" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="9:41.3-9:46.3 (5 s)"]]

**NARRATION:** Then align status sets, service-level definitions and document naming across platforms,
[[KT kinetic | id=X07 | text="When to add Power BI" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:46.3-9:50.8 (5 s)"]]
so every client gets comparable visibility whichever system holds their data.

---

## 9. A synthetic launch, measured

[[CW chapter_wipe | id=S45 | text="Chapter 9 - A synthetic launch" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:50.8-9:51.4 (1 s)"]]

[[T13 checklist | id=S46 | text="Baseline before launch" | brief="Upgraded v3.1 (built from the script facts): baseline checklist for the fictional launch; each measure ticks in with its synthetic value" | items="Provider: DEMO Brightfield Services (fictional); Client: DEMO Larkspur Estates (fictional), 24 office buildings; Portal requests: 0 (no portal yet); Status-chasing calls: about 300 a month; Document requests by email: about 40 a month" | illustrative="Synthetic example" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | upgraded_v3.1=yes | est="9:51.4-10:17.4 (26 s)"]]

**NARRATION:** Here's a synthetic example.
[[+ step=2]]
DEMO Brightfield Services, a fictional provider, launches a portal for its fictional client DEMO Larkspur Estates,
[[+ step=3]]
with twenty-four office buildings.

**NARRATION:** Before launch, the team takes a baseline.
[[+ step=4]]
No requests arrive through a portal, because there isn't one.
[[+ step=5]]
The helpdesk takes about three hundred status-chasing calls a month.
[[+ step=6]]
Document requests arrive by email around forty times a month.

[[T08 metric | id=S47 | text="2 contracts" | brief="Counter for the figure spoken in the narration: '2 contracts' (They prepare first.)" | keywords="Sixty internal problem types become twenty-two...; Status updates are measured, and engineers..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="10:17.4-10:22.4 (5 s)"]]

**NARRATION:** They prepare first.
Sixty internal problem types become twenty-two plain-language options.
[[PH photo | id=X01 | text="A synthetic launch" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="10:22.4-10:29.4 (7 s)"]]
Status updates are measured, and engineers on two contracts move from end-of-day updates to updating on completion.

[[T14 timeline | id=S48 | text="Synthetic results after 12 weeks" | brief="cards screen, heading 'Synthetic results after 12 weeks': Portal share: 46 per cent of requests logged through the portal; Status calls: Down from about 300 to 170 a month; Re-triage: From 18 to 7 per cent after trimming; Baseline first: Measure before launch, then the same after" | items="Portal share: 46 per cent of requests logged through the portal; Status calls: Down from about 300 to 170 a month; Re-triage: From 18 to 7 per cent after trimming; Baseline first: Measure before launch, then the same after" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="10:29.4-10:50.0 (21 s)"]]

**NARRATION:** Twelve weeks after launch, in this synthetic example,
[[+ step=2 | text="Portal share"]]
forty-six per cent of requests arrive through the portal.
Status-chasing calls fall to
[[+ step=3 | text="Status calls"]]
about one hundred and seventy a month.
Re-triage of portal requests
[[+ step=4 | text="Re-triage"]]
drops from eighteen per cent in the first fortnight to seven per cent,
[[KT kinetic | id=X06 | text="A synthetic launch" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="10:50.0-10:55.3 (5 s)"]]
after the problem list is trimmed again.
Document emails fall to under ten.

[[T07 comparison | id=S49 | text="Same measures, before and after" | brief="Upgraded v3.1 (built from the script facts): before/after table of the synthetic launch, showing the method of measuring the same things" | columns="Baseline; Twelve weeks after launch" | rows="Requests through the portal: 0 / 46%; Status-chasing calls a month: about 300 / about 170; Document emails a month: about 40 / under 10; Re-triage of portal requests: 18% in the first fortnight / 7%" | highlight="footer: synthetic, describes no real product or client; method chip pulses on 'baseline first'" | illustrative="Synthetic example" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="10:55.3-11:05.7 (10 s)"]]

**NARRATION:** None of these figures describes a real product or client.
[[+ step=2]]
The point is the method: baseline first, then measure the same things after launch.

---

## 10. Pitfalls and checklist

[[CW chapter_wipe | id=S50 | text="Chapter 10 - Pitfalls and checklist" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:05.7-11:06.3 (1 s)"]]

[[T11 pitfall | id=S51 | text="Four pitfalls" | brief="Upgraded v3.1 (built from the script facts): pitfall card that flips four times, one per pitfall, each with its fix" | pitfall="1 Launch before status discipline: stale jobs in week one; 2 Too many problem types: everyone picks 'other'; 3 Unclear emergency routing: a safety issue waits in a queue; 4 No owner: content, training and feedback drift" | fix="1 Measure update speed first; 2 A short plain-language list; 3 Emergency number on every page; 4 A named portal owner" | motion="warning icon shakes once; card flips from red-tinted Pitfall to area-colour Fix" | upgraded_v3.1=yes | est="11:06.3-11:32.7 (26 s)"]]

**NARRATION:** Four pitfalls appear again and again.

[[+ step=2]]
**NARRATION:** Launching before status discipline is in place, so clients see stale jobs and lose confidence in week one.
[[+ step=3]]
Too many problem types, so clients give up and pick "other".
[[+ step=4]]
Unclear emergency routing, so a safety issue waits in a queue.
[[+ step=5]]
And no owner, because someone must own portal content, training and feedback, or the portal drifts.

[[T13 checklist | id=S52 | text="Portal launch checklist" | brief="check screen, heading 'Portal launch checklist': Questions by audience: Site contacts, FM managers, senior stakeholders; Status discipline: Simplified set, update speed measured; Segregation tested: One test login per client; Owner and baseline: Named owner, metrics taken before launch" | items="Questions by audience: Site contacts, FM managers, senior stakeholders; Status discipline: Simplified set, update speed measured; Segregation tested: One test login per client; Owner and baseline: Named owner, metrics taken before launch" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="11:32.7-11:43.7 (11 s)"]]

**NARRATION:** Now the checklist.
[[+ step=2 | text="Questions by audience"]]
Client questions listed by audience.
Plain-language problem types mapped to internal codes.
Locations limited to each client's own sites.
[[PH photo | id=X02 | text="Pitfalls and checklist" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="11:43.7-11:47.9 (4 s)"]]
Emergency number on every page.
A simplified status set, with
[[T13 checklist | id=X03 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="11:47.9-12:03.2 (15 s)"]]
update discipline measured.
Client-visible notes defined and staff trained.
Segregation tested with
[[+ step=5 | text="Segregation tested"]]
one login per client.
Document naming and a publishing routine agreed.
One definitions sheet shared with any external report.
[[+ step=6]]
A baseline taken before launch, and
[[KT kinetic | id=X05 | text="A named portal owner" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:03.2-12:04.8 (2 s)"]]
a named portal owner.

[[T14 timeline | id=S53 | text="One friendly client first" | brief="Upgraded v3.1 (built from the script facts): roll-out timeline after the checklist is complete" | milestones="Every checklist line ticked; Launch with one friendly client; Month one: collect their feedback; Roll out to the rest" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="12:04.8-12:16.0 (11 s)"]]

**NARRATION:** If you can tick every line, launch with one friendly client first,
[[+ step=2]]
collect their feedback for a month, and only then roll out to the rest.

---

## 11. Close

[[CW chapter_wipe | id=S54 | text="Close" | chapter=11 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="12:16.0-12:16.6 (1 s)"]]

[[T07 comparison | id=S55 | text="Three takeaways" | brief="cards screen, heading 'Three takeaways': Prepare first: Forms, statuses and segregation before launch; One definition: Portal and reports must agree; Next episode: CAFM versus IWMS: choosing the right platform" | items="Prepare first: Forms, statuses and segregation before launch; One definition: Portal and reports must agree; Next episode: CAFM versus IWMS: choosing the right platform" | pip=Ada | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="12:16.6-12:37.1 (21 s)"]]

**NARRATION:** To sum up.
MRI Evolution Reach is publicly described as a client engagement portal for logging requests,
[[+ step=2]]
tracking progress and accessing authorised reports and documents.
[[+ step=3 | text="Prepare first"]]
Its value depends on preparation: plain-language request forms, a simplified
[[+ step=4]]
and current status set, strict data segregation, well-named documents, and
[[KT kinetic | id=X04 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:37.1-12:40.8 (4 s)"]]
one set of definitions shared with any external report.

[[PH photo | id=S56 | text="Close" | photo="Full-bleed: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="12:40.8-13:14.3 (33 s)"]]

**NARRATION:** The article on the topic page at scaitechs.com has the full detail and the source links.
[[+ step=2]]
Next in the series: CAFM versus IWMS, and how to choose the right platform.

[[+ step=3]]
**NARRATION:** This video is general information only, not professional advice.
[[+ step=4]]
SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice.
All companies, people, sites and figures are synthetic.
[[+ step=5 | text="MRI Evolution is a product of MRI Software. SCAITECHS LTD is independent and not affiliated with MRI Software."]]
MRI Evolution is a product of MRI Software, and Sky Tecks is independent of it.
[[+ step=6]]
The presenter and voice are AI-generated.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 58/58 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 13:14.3 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.9 s (at 12:16.6) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:03.3 3.5 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 9 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 13 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 5 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 3 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 8 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 4 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 11 (T01, T02, T03, T04, T05, T07, T08, T11, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T04 21.3% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 11 (average 13) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 72 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 10/10 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 13:14.3 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 68. Template share of runtime: T04 21.3%, PH 17.8%, T13 17.2%, T07 14.6%, T11 6.4%, T03 6.3%, T14 4.6%, KT 3.1%, T15 2.1%, T08 1.9%, T05 1.7%, T02 1.2%, CW 0.8%, T01 0.4%, TS 0.4%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 13 of 13 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.
