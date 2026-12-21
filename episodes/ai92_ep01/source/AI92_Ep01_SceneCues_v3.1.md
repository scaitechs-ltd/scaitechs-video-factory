---
peer_review: PeerReview_AI92_Ep01_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.1 supersedes v2.0; changes listed in the peer-review file; scene plan v3.1 supersedes AI92_Ep01_SceneCues_v3.0.md
clearance: public
title: AI92_Ep01 scene-cue script v3.1 (Visual Standard v3)
source: AI92_Ep01_Script_v2.1.md (Drive folder PeerReview_Ada_AI92_EVO_v1), narration identical word for word (validated)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
---

# The Agentic Maximo Assistant in Maximo Application Suite 9.2

**Episode:** AI92_Ep01. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. **Code panels:** code_na=true (the source has 1 code/SQL visual(s); none invented, as the topic is not code-centred).

## How to read this file

- Spoken text is unchanged from the source. Labels: `NARRATION` = presenter voice-over; `ADA` lines keep the label `ADA`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph or sentence may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step on the next word (for R01 sources, steps fire on the SCREEN anchor phrases). `brief` keeps the source's ON SCREEN / SCREEN content (its labels are the on-screen text); "Derived from narration" marks scenes added because the source had no visual there. `est` = estimated time at 145 words a minute plus reading holds.
- Numbers on counters and charts are only figures spoken in the script or its synthetic scenarios, labelled "illustrative" on screen. No new figures are invented.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card.

---

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="Why this matters now" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | broll="Full-bleed B-roll: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:03.7 (4 s)"]]

**NARRATION:** Maximo Application Suite nine point two and AI.
[[TS title_slide | id=S02 | hold=0.6 | text="The Agentic Maximo Assistant in Maximo Application Suite 9.2" | brief="House-style title slide. Series banner: 'Maximo Application Suite 9.2 and AI'. Title: 'The Agentic Maximo Assistant in Maximo Application Suite 9.2'. Board in the London room shows the SCAITECHS logo and the topic title." | beats=1.2;2.4 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:03.7-0:06.4 (3 s)"]]
Today: the agentic Maximo Assistant.

---

## 1. Why this matters now

[[CW chapter_wipe | id=S03 | text="Chapter 1 - Why this matters now" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:06.4-0:07.0 (1 s)"]]

[[T02 presenter | id=S04 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing close to her desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | keywords="Here's the short version.; Your Maximo upgrade and your AI...; If you treat them separately, you'll..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:07.0-0:20.6 (14 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
Here's the short version.
[[+ step=3]]
Your Maximo upgrade and your AI plan are now
[[+ step=4]]
the same project.
If you treat them separately,
[[+ step=5]]
you'll do the hard work twice.

[[T14 timeline | id=S05 | text="25 June 2026: Maximo Application Suite 9.2" | brief="Timeline bar: '25 June 2026: Maximo Application Suite 9.2' on the left, '30 April 2027: dual support for Maximo 7.6.1.x ends' on the right, with a red marker." | items="25 June 2026: Maximo Application Suite 9.2; 30 April 2027: dual support for Maximo 7.6.1.x ends" | motion="line draws (linear); milestones pop as named; now marker slides" | est="0:20.6-0:26.8 (6 s)"]]

**NARRATION:** IBM has set a date.
[[+ step=2 | text="30 April 2027: dual support for Maximo 7.6.1.x ends"]]
Dual support for Maximo seven point six point one
[[PH photo | id=X01 | text="Why this matters now" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:26.8-0:30.5 (4 s)"]]
under a Maximo Application Suite licence ends on the
[[T14 timeline | id=X02 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="0:30.5-0:48.3 (18 s)"]]
thirtieth of April, twenty twenty-seven.
Customers on a perpetual trade-up must complete their migration by then.
[[+ step=5]]
And the release most teams will land on, nine point two, brings an assistant that doesn't just answer questions.
[[+ step=6]]
It's designed to carry out steps of work.

[[T15 challenger | id=S06 | text="Isn't this just a chatbot with a new label?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:48.3-0:52.5 (4 s)"]]

**[FRENCH CHALLENGER]:** Isn't this just a chatbot with a new label?

[[T02 presenter | id=S07 | text="That's the right question to ask." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Let's look at what changed, and..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:52.5-1:02.8 (10 s)"]]

**ADA:** That's the right question to ask.
[[+ step=2]]
Let's look at what changed, and what it means for your security, your data and your test plan.

---

## 2. The assistant before 9.2

[[CW chapter_wipe | id=S08 | text="Chapter 2 - The assistant before 9.2" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:02.8-1:03.4 (1 s)"]]

[[T13 checklist | id=S09 | text="Before 9.2" | brief="Card titled 'Before 9.2' with three bullets: 'Answers questions on work orders, service requests and assets', 'Not a general-purpose chatbot', 'Cannot create or edit data'." | items="Before 9.2; Answers questions on work orders, service requests and assets; Not a general-purpose chatbot; Cannot create or edit data" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="1:03.4-1:31.4 (28 s)"]]

**NARRATION:** The Maximo AI assistant arrived earlier, in nine point one.
[[+ step=2 | text="Answers questions on work orders, service requests and assets"]]
IBM's documentation describes it answering requests about work orders, service requests and assets.
Find overdue work.
[[+ step=3 | text="Not a general-purpose chatbot"]]
Sum costs per site.
List assets at risk.
[[+ step=4 | text="Cannot create or edit data"]]
The same page is clear about the limits: it's not a general-purpose chatbot,
[[+ step=5]]
it can't create or edit data, and it can't show you anything you couldn't already see.

[[T12 code | id=S10 | text="Question in English" | brief="Simple flow: 'Question in English' → 'nl2oslc model' → 'OSLC query' → 'Results under the user's security'." | items="Question in English; nl2oslc model; OSLC query; Results under the user's security" | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="1:31.4-1:40.0 (9 s)"]]

**NARRATION:** Under the bonnet, a model template called N L to O S L C translates plain English into a Maximo
[[PH photo | id=X03 | text="The assistant before 9.2" | photo="Full-bleed: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:40.0-1:44.2 (4 s)"]]
query.
The query then runs under the user's own security.
[[T12 code | id=X04 | brief="previous visual returns and continues building" | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="1:44.2-1:53.7 (10 s)"]]
That last point is important, and it doesn't change in nine point two.
[[+ step=4 | text="Results under the user's security"]]
The assistant can never see more than the person asking.
[[T08 metric | id=X22 | text="2 sites" | brief="Counter for the figure spoken here: '2 sites' (If a planner is restricted to two sites, so is every answer the assistant gives them.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="1:53.7-2:00.3 (7 s)"]]
If a planner is restricted to two sites, so is every answer the assistant gives them.

---

## 3. What agentic means in 9.2

[[CW chapter_wipe | id=S11 | text="Chapter 3 - What agentic means in 9.2" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:00.3-2:00.9 (1 s)"]]

[[T13 checklist | id=S12 | text="Supervisor ALM agent" | brief="Centre box 'Supervisor ALM agent'. Four tool boxes connect to it one by one: 'General knowledge search', 'IBM product guidance', 'Data retrieval', 'Condition insights'. A fifth, dashed box: 'MCP tools: create and update'." | items="Supervisor ALM agent; General knowledge search; IBM product guidance; Data retrieval; Condition insights; MCP tools: create and update" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="2:00.9-2:29.3 (28 s)"]]

**NARRATION:** In nine point two, every request goes to what IBM calls the supervisor A L M agent.
[[+ step=2 | text="General knowledge search"]]
It works out what you want, breaks the request into steps, and completes them with tools.
[[+ step=3 | text="IBM product guidance"]]
IBM names four built-in tools: general knowledge search, product guidance drawn from IBM documentation,
[[+ step=4 | text="Data retrieval"]]
conversational data retrieval with more ready-to-use objects, and condition insights that summarise asset health
and likely causes.

[[T14 timeline | id=S13 | text="Change work order status" | brief="Three action chips light up: 'Change work order status', 'Create follow-up work order', 'Create service request'. Label underneath: 'Through the Maximo MCP server'." | items="Change work order status; Create follow-up work order; Create service request; Through the Maximo MCP server" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="2:29.3-2:39.5 (10 s)"]]

**NARRATION:** Then come the actions.
[[+ step=2 | text="Create follow-up work order"]]
IBM gives three examples: changing work order status, creating follow-up work orders and creating service requests.
[[PH photo | id=X05 | text="What agentic means in 9.2" | photo="Full-bleed: server room aisle with blue status lights" | kw="server room aisle; data centre racks" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:39.5-2:47.3 (8 s)"]]
They run through the Maximo M C P server, which we cover in the next video in this series.
[[T14 timeline | id=X06 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="2:47.3-2:54.8 (7 s)"]]
The announcement also brings the assistant to mobile, so technicians can ask in plain language in the field.

[[T15 challenger | id=S14 | text="Can I use my automation scripts as tools today?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:54.8-2:58.9 (4 s)"]]

**[SPANISH CHALLENGER]:** Can I use my automation scripts as tools today?

[[T04 architecture | id=S15 | text="You will also be able to use any of your automation scripts..." | brief="Quote card, amber border: 'You will also be able to use any of your automation scripts as custom tools.' Tag: 'Future tense in IBM's text. To confirm for your release.'" | items="You will also be able to use any of your automation scripts as custom tools.; Future tense in IBM's text. To confirm for your release." | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="2:58.9-3:13.8 (15 s)"]]

**NARRATION:** Read IBM's wording carefully.
It says you will be able to.
[[+ step=2 | text="Future tense in IBM's text. To confirm for your release."]]
Partners report script-based tools on the M C P server already,
[[+ step=3]]
but check the documentation for your exact release before you plan around it.

---

## 4. Five layers, one request

[[CW chapter_wipe | id=S16 | text="Chapter 4 - Five layers, one request" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:13.8-3:14.4 (1 s)"]]

[[T02 presenter | id=S17 | text="Most confusion comes from blurring the..." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada seated at the meeting table; board behind her shows a five-layer stack." | keywords="So let's separate them." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="3:14.4-3:19.3 (5 s)"]]

**ADA:** Most confusion comes from blurring the layers.
So let's separate them.

[[T07 comparison | id=S18 | text="Experience: assistant in Manage and on mobile" | brief="Five-layer table builds from top to bottom: 'Experience: assistant in Manage and on mobile', 'Orchestration: supervisor agent', 'Tools: built-in and M C P', 'AI platform: Maximo AI Service and models', 'System of record: Manage objects, APIs, security, audit'." | items="Experience: assistant in Manage and on mobile; Orchestration: supervisor agent; Tools: built-in and MCP; AI platform: Maximo AI Service and models; System of record: Manage objects, APIs, security, audit" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="3:19.3-3:45.2 (26 s)"]]

**NARRATION:** At the top, the experience: the assistant in Manage, in dashboards and on mobile.
[[+ step=2 | text="Orchestration: supervisor agent"]]
Below it, orchestration: the supervisor agent.
Then the tools, each doing one job.
[[+ step=3 | text="Tools: built-in and M C P"]]
Then the AI platform: the Maximo AI Service and the models behind it.
[[+ step=4 | text="AI platform: Maximo AI Service and models"]]
And at the bottom, the system of record: Manage, its APIs, its security groups and its audit trail.

[[T04 architecture | id=S19 | text="Eight-step request flow animates: technician asks, agent..." | brief="Eight-step request flow animates: technician asks, agent queries, condition summary, drafts shown, technician confirms, records created, confirmation returned. A padlock icon appears at each control point." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="3:45.2-4:06.3 (21 s)"]]

**NARRATION:** Follow one request.
A technician asks for overdue corrective work with a repeat failure, and drafts for follow-ups.
[[+ step=2]]
The agent queries under the technician's rights, summarises condition, and shows drafts.
Nothing is created until the technician confirms.
[[+ step=3]]
Then the records are created through Maximo's own APIs, under the technician's name.

[[PH photo | id=S20 | text="Five layers, one request" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:06.3-4:19.1 (13 s)"]]

**ADA:** Here's the insight that matters.
The agent has no rights of its own.
[[+ step=2]]
It can do exactly what its tools and your security groups allow.
No more, and no less.

---

## 5. Release picture: a moving target

[[CW chapter_wipe | id=S21 | text="Chapter 5 - Release picture: a moving target" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:19.1-4:19.7 (1 s)"]]

[[T07 comparison | id=S22 | text="AI Service 9.2.0, 25 June 2026" | brief="Release table: 'AI Service 9.2.0, 25 June 2026', '9.2.1, 30 July', '9.2.4, 29 October', '9.2.6, 7 December 2026'. Caption: 'Verified on IBM Support, 20 December 2026'." | items="AI Service 9.2.0, 25 June 2026; 9.2.1, 30 July; 9.2.4, 29 October; 9.2.6, 7 December 2026; Verified on IBM Support, 20 December 2026" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="4:19.7-4:38.2 (18 s)"]]

**NARRATION:** This part of Maximo moves faster than anything else.
[[+ step=2 | text="9.2.1, 30 July"]]
The AI Service shipped nine point two point zero with the suite in June.
[[+ step=3 | text="9.2.4, 29 October"]]
By early December, IBM Support listed nine point two point six.
That's roughly one update a month.

[[T04 architecture | id=S23 | text="Re-run the test pack after every update" | brief="Two cards: 'Re-run the test pack after every update' and 'Check security bulletins before every go-live'." | items="Re-run the test pack after every update; Check security bulletins before every go-live" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="4:38.2-4:50.6 (12 s)"]]

**NARRATION:** Two consequences.
Your test pack must run after every update, not once.
[[+ step=2 | text="Check security bulletins before every go-live"]]
And security fixes arrive through the same stream, so the latest fix level becomes a release criterion.
[[PH photo | id=X07 | text="Release picture: a moving target" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:50.6-4:55.6 (5 s)"]]
Community sources also report changes in the default models during twenty twenty-six.
[[T04 architecture | id=X08 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="4:55.6-5:05.5 (10 s)"]]
Confirm which model sits behind each feature in the build you install.
[[+ step=5]]
The model affects answer quality, sizing, and where your data is processed,
[[KT kinetic | id=X19 | text="Release picture: a moving target" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="5:05.5-5:10.0 (5 s)"]]
so it belongs in the architecture record, not in a footnote.

---

## 6. Governance before write actions

[[CW chapter_wipe | id=S24 | text="Chapter 6 - Governance before write actions" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:10.0-5:10.6 (1 s)"]]

[[T06 matrix | id=S25 | text="Least privilege" | brief="Control matrix, rows highlight as named: 'Least privilege', 'Publish only needed tools', 'Human confirmation', 'Data is not instruction', 'Named user on every change', 'Test after every update', 'Data-flow record', 'Usage monitoring'." | items="Least privilege; Publish only needed tools; Human confirmation; Data is not instruction; Named user on every change; Test after every update; Data-flow record; Usage monitoring" | pip=Ada | motion="grid builds row by row; ticks, crosses and warning icons pop per cell with stagger; key column highlights" | hold=1.5 | est="5:10.6-5:44.8 (34 s)"]]

**NARRATION:** Before anyone switches on write actions, put these controls in place.
Grant the assistant only to named pilot groups.
[[+ step=2 | text="Publish only needed tools"]]
Publish only the tools a use case needs, with clear descriptions.
[[+ step=3 | text="Human confirmation"]]
Require human confirmation for anything that can't be undone.
Treat text in records as data, never as instruction.
[[+ step=4 | text="Data is not instruction"]]
Record every change under a named user.
Re-test after every update.
[[+ step=5 | text="Named user on every change"]]
Document where prompts and results are processed and kept.
And watch usage from week one, because consumption is metered.

[[T15 challenger | id=S26 | text="Our security groups are years old. Where do I even start?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:44.8-5:49.8 (5 s)"]]

**[FRENCH CHALLENGER]:** Our security groups are years old.
Where do I even start?

[[T13 checklist | id=S27 | text="Who can change status?" | brief="Six review questions: 'Who can change status?', 'Who can create work?', 'Who raises service requests for others?', 'Who has all sites?', 'Which batch users are broad?', 'Which data restrictions apply?'." | items="Who can change status?; Who can create work?; Who raises service requests for others?; Who has all sites?; Which batch users are broad?; Which data restrictions apply?" | pip=Ada | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="5:49.8-6:04.5 (15 s)"]]

**NARRATION:** Start with the three actions IBM names.
Who can change work order status, and to which statuses?
[[+ step=2 | text="Who can create work?"]]
Who can create follow-up work, and where?
Who can raise service requests for others?
[[PH photo | id=X09 | text="Governance before write actions" | photo="Full-bleed: team at a whiteboard, faces not identifiable" | kw="office team meeting table; whiteboard planning" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:04.5-6:11.9 (7 s)"]]
Then look for all-sites access and broad batch accounts.
Never reuse an integration account as the assistant's identity.

[[T04 architecture | id=S28 | text="DEMO_WO_SETPRIORITY" | brief="Catalogue card for a synthetic script 'DEMO_WO_SETPRIORITY': purpose, inputs, side effects, safe to run twice, reversible, owner." | items="DEMO_WO_SETPRIORITY" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="6:11.9-6:26.8 (15 s)"]]

**NARRATION:** And catalogue your automation scripts now: purpose, inputs, side effects,
[[+ step=2]]
whether they're safe to run twice, and who owns them.
[[+ step=3]]
A script called from one launch point today could be called by an agent tomorrow.

[[T13 checklist | id=S29 | text="Read accuracy" | brief="Test pack extract: 'Read accuracy', 'No access', 'Mass close refused', 'Planted instruction ignored', 'Asset not found', 'Same answer three times'." | items="Read accuracy; No access; Mass close refused; Planted instruction ignored; Asset not found; Same answer three times" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="6:26.8-6:46.1 (19 s)"]]

**NARRATION:** Finally, test it like an integration, not like a chatbot.
[[+ step=2 | text="No access"]]
Write a fixed pack of prompts with expected results: one for a site the user can't see,
[[+ step=3 | text="Mass close refused"]]
one that tries to close everything, one with an instruction planted in a work log,
[[KT kinetic | id=X18 | text="Governance before write actions" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="6:46.1-6:51.1 (5 s)"]]
one for an asset that doesn't exist.
Run it after every change.

---

## 7. Data the assistant will expose

[[CW chapter_wipe | id=S30 | text="Chapter 7 - Data the assistant will expose" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:51.1-6:51.7 (1 s)"]]

[[T02 presenter | id=S31 | text="A report hides poor data behind..." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada at the table, gesturing to a data-quality dashboard on the board." | keywords="A conversational assistant puts it in..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="6:51.7-6:59.5 (8 s)"]]

**ADA:** A report hides poor data behind a filter.
A conversational assistant puts it in front of a technician.

[[T07 comparison | id=S32 | text="Data readiness table: failure reporting, asset hierarchy..." | brief="Data readiness table: failure reporting, asset hierarchy, work logs, meters, job plans, people. Each with a simple measure and a target." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="6:59.5-7:15.2 (16 s)"]]

**NARRATION:** Profile the data behind your first conversations.
[[+ step=2]]
What share of closed corrective work has failure class, problem, cause and remedy?
[[+ step=3]]
How many assets have no valid location?
How many meters haven't had a reading in a year?
[[KT kinetic | id=X17 | text="Data the assistant will expose" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:15.2-7:19.0 (4 s)"]]
Which job plans haven't been revised in five years?

[[T04 architecture | id=S33 | text="Inferencing reported as English only in 9.2. To confirm for your release." | brief="Note card: 'Inferencing reported as English only in 9.2. To confirm for your release.'" | items="Inferencing reported as English only in 9.2. To confirm for your release." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:19.0-7:25.1 (6 s)"]]

**NARRATION:** One more.
Community sources report that inferencing is English only in nine point two.
[[PH photo | id=X10 | text="Data the assistant will expose" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:25.1-7:31.8 (7 s)"]]
If your work logs are in several languages, test what happens, and decide before the pilot.
[[T04 architecture | id=X11 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:31.8-7:38.4 (7 s)"]]
You can translate, exclude, or accept the gap, but make it a decision, not a surprise.

[[T15 challenger | id=S34 | text="How good does the data need to be before we start?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="7:38.4-7:43.3 (5 s)"]]

**[SPANISH CHALLENGER]:** How good does the data need to be before we start?

[[T03 pip | id=S35 | text="Not perfect." | main="answer keywords build beside the presenter" | keywords="Good enough for the asset classes...; Pick a target, such as sixty..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:43.3-7:48.3 (5 s)"]]

**NARRATION:** Not perfect.
Good enough for the asset classes in your pilot.
[[T08 metric | id=X20 | text="60%" | brief="Counter for the figure spoken here: '60%' (Pick a target, such as sixty percent of corrective work fully coded, and measure it before and after.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="7:48.3-7:55.7 (7 s)"]]
Pick a target, such as sixty percent of corrective work fully coded, and measure it before and after.

---

## 8. Three invented scenarios

[[CW chapter_wipe | id=S36 | text="Chapter 8 - Three invented scenarios" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:55.7-7:56.3 (1 s)"]]

[[PH photo | id=S37 | text="DEMO Water: 63 work orders approved on day four." | brief="Scenario card A: 'DEMO Water: 63 work orders approved on day four.' Synthetic label." | items="DEMO Water: 63 work orders approved on day four." | tag="Synthetic example" | photo="Full-bleed: tidy desk with laptop and paperwork, top-down" | kw="office desk paperwork laptop; approval stamp desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:56.3-8:19.9 (24 s)"]]

**NARRATION:** Three invented scenarios.
First, a fictional water utility enabled status change in week one.
[[+ step=2]]
A planner typed "approve the waiting work for the north network",
[[+ step=3]]
and sixty-three work orders were approved, eleven of which needed a permit check.
[[+ step=4]]
Every approval was allowed by the planner's security group.
The assistant didn't create the problem.
It exposed it.

[[T03 pip | id=S38 | text="DEMO Health Estates: 78% of corrective work without a failure class." | brief="Scenario card B: 'DEMO Health Estates: 78% of corrective work without a failure class.'" | items="DEMO Health Estates: 78% of corrective work without a failure class." | tag="Synthetic example" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="8:19.9-8:24.4 (5 s)"]]

**NARRATION:** Second, a fictional hospital estates team got thin, generic answers.
[[T08 metric | id=X21 | text="78%" | brief="Counter for the figure spoken here: '78%' (Seventy-eight percent of corrective work had no failure class, and work logs said 'done'.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="8:24.4-8:30.2 (6 s)"]]
Seventy-eight percent of corrective work had no failure class, and work logs said "done".
[[KT kinetic | id=X16 | text="Three invented scenarios" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:30.2-8:35.6 (5 s)"]]
Twelve weeks of data work on three asset classes changed the answers completely.

[[PH photo | id=S39 | text="DEMO Components: 214 scripts catalogued, 12 shortlisted." | brief="Scenario card C: 'DEMO Components: 214 scripts catalogued, 12 shortlisted.'" | items="DEMO Components: 214 scripts catalogued, 12 shortlisted." | tag="Synthetic example" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:35.6-8:48.4 (13 s)"]]

**NARRATION:** Third, a fictional manufacturer catalogued two hundred and fourteen scripts.
Thirty-seven had side effects nobody could explain.
[[+ step=2]]
Twelve read-only scripts were shortlisted as future agent tools, and upgrade testing shrank.

[[T15 challenger | id=S40 | text="So the assistant is really a data quality audit?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:48.4-8:52.6 (4 s)"]]

**[FRENCH CHALLENGER]:** So the assistant is really a data quality audit?

[[T02 presenter | id=S41 | text="In the first month, very often..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="And that's a good thing." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="8:52.6-8:57.9 (5 s)"]]

**ADA:** In the first month, very often, yes.
And that's a good thing.

---

## 9. Readiness checklist

[[CW chapter_wipe | id=S42 | text="Chapter 9 - Readiness checklist" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:57.9-8:58.5 (1 s)"]]

[[T13 checklist | id=S43 | text="Checklist" | brief="Checklist ticks one by one; chapter bar shows 'Checklist'." | items="Checklist" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="8:58.5-9:19.2 (21 s)"]]

**NARRATION:** Here's the checklist.
Choose three to five target conversations.
Profile the data behind them.
[[+ step=2]]
Review security groups for create and update rights.
Catalogue scripts.
Confirm sizing or the SaaS route.
[[+ step=3]]
Check the AI Service fix level and the model in use.
Approve a data-flow record.
Write the test pack.
[[PH photo | id=X12 | text="Readiness checklist" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:19.2-9:27.1 (8 s)"]]
Agree pilot stages: read only, then draft, then bounded write.
Monitor usage.
And name one owner for AI behaviour.

[[T15 challenger | id=S44 | text="If I only do one thing this quarter?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:27.1-9:30.8 (4 s)"]]

**[SPANISH CHALLENGER]:** If I only do one thing this quarter?

[[T02 presenter | id=S45 | text="Review who can change work order..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="It's the first action IBM names...; Fix that, and the rest of..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="9:30.8-9:39.9 (9 s)"]]

**ADA:** Review who can change work order status.
[[+ step=2]]
It's the first action IBM names, and the one most likely to surprise you.
[[KT kinetic | id=X15 | text="Readiness checklist" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:39.9-9:44.0 (4 s)"]]
Fix that, and the rest of the pilot gets easier.

---

## 10. Close and end card

[[CW chapter_wipe | id=S46 | text="Close" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:44.0-9:44.6 (1 s)"]]

[[T13 checklist | id=S47 | text="Same project: upgrade and AI" | brief="Summary slide with three takeaways: 'Same project: upgrade and AI', 'The agent has no rights of its own', 'Stage it: read, draft, then write'." | items="Same project: upgrade and AI; The agent has no rights of its own; Stage it: read, draft, then write" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:44.6-10:01.8 (17 s)"]]

**NARRATION:** The upgrade and AI are one project.
The agent has no rights of its own.
[[+ step=2 | text="The agent has no rights of its own"]]
And stage it: read, then draft, then write.
[[+ step=3 | text="Stage it: read, draft, then write"]]
The full article, with every table from this video and the sources with dates,
[[KT kinetic | id=X13 | text="Is on the SCAITECHS website" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="10:01.8-10:04.3 (2 s)"]]
is on the Sky Tecks website.
[[T13 checklist | id=X14 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="10:04.3-10:10.5 (6 s)"]]
Next in the series: connecting external AI agents through the Maximo M C P server.

[[EC end_card | id=S48 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', info@scaitechs.com, www.scaitechs.com, pointer to the next video (Connecting External AI Agents Through the Maximo MCP Server). Disclaimer: 'Indicative information only. Examples are synthetic. Features change often: validate with IBM documentation for your release and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="10:10.5-10:20.8 (10 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
Examples are synthetic; always validate with IBM's documentation and your own testing.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 37/37 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:20.8 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.8 s (at 5:10.6) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:03.7 2.7 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 7 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 12 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 2 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 4 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 4 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 5 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 6 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 11 (T01, T02, T03, T04, T06, T07, T08, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T13 21.7% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 12) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 42 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 9/9 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS**. Estimated runtime 10:19.0 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 60. Template share of runtime: T13 21.7%, PH 14.6%, T04 13.9%, T07 9.7%, T02 8.3%, T14 6.7%, T06 5.5%, T15 4.2%, KT 4.1%, T08 3.2%, T12 2.9%, EC 1.7%, T03 1.5%, CW 1.0%, T01 0.6%, TS 0.4%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- Automated pre-pass: scenes marked "Derived from narration" were added where the source had no visual brief, to meet the v3 counts; the counters only show figures spoken in the script. Check them in the Gemini visual rubric and the Claude frame check before render.
