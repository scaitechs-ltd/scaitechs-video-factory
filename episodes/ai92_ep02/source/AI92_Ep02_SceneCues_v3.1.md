---
peer_review: PeerReview_AI92_Ep02_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.1 supersedes v2.0; changes listed in the peer-review file; scene plan v3.1 supersedes AI92_Ep02_SceneCues_v3.0.md
clearance: public
title: AI92_Ep02 scene-cue script v3.1 (Visual Standard v3)
source: AI92_Ep02_Script_v2.1.md (Drive folder PeerReview_Ada_AI92_EVO_v1), narration identical word for word (validated)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
---

# Connecting External AI Agents Through the Maximo MCP Server

**Episode:** AI92_Ep02. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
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

[[T01 hook_burst | id=S01 | text="Bring your own agent" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:03.7 (4 s)"]]

**NARRATION:** Maximo Application Suite nine point two and AI.
[[TS title_slide | id=S02 | text="Connecting External AI Agents Through the Maximo MCP Server" | brief="House-style title slide. Series banner: 'Maximo Application Suite 9.2 and AI'. Title: 'Connecting External AI Agents Through the Maximo MCP Server'. Board in the London room shows the SCAITECHS logo and the topic title." | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:03.7-0:06.6 (3 s)"]]
Today: connecting external AI agents through the
[[KT kinetic | id=S03 | text="Maximo MCP server" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:06.6-0:08.7 (2 s)"]]
Maximo M C P server.

---

## 1. Bring your own agent

[[CW chapter_wipe | id=S04 | text="Chapter 1 - Bring your own agent" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:08.7-0:09.3 (1 s)"]]

[[T02 presenter | id=S05 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing by the board, tablet in hand; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | keywords="Earlier in this series we met the...; Today we open the door from..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:09.3-0:19.2 (10 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
Earlier in this series we met the assistant inside Maximo.
[[+ step=3]]
Today we open the door from the outside.

[[T04 architecture | id=S06 | text="Bring their own agents and integrate them directly with Maximo Manage APIs." | brief="Quote card: 'Bring their own agents and integrate them directly with Maximo Manage APIs.' Source tag: 'IBM, 25 June 2026'." | items="Bring their own agents and integrate them directly with Maximo Manage APIs.; IBM, 25 June 2026" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:19.2-0:24.6 (5 s)"]]

**NARRATION:** With nine point two, IBM ships a Maximo M
[[+ step=2 | text="IBM, 25 June 2026"]]
C P server.
[[PH photo | id=X01 | text="Bring your own agent" | photo="Full-bleed: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:24.6-0:28.3 (4 s)"]]
In IBM's words, it lets organisations bring their own
[[T04 architecture | id=X02 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="0:28.3-0:42.4 (14 s)"]]
agents and integrate them directly with Maximo Manage A
[[+ step=5]]
P Is.
For architects, that's the most significant part of the nine point two AI story.
[[+ step=6]]
And it moves a lot of responsibility onto you.

[[T15 challenger | id=S07 | text="We already have an AI platform. Can we just plug it in?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:42.4-0:47.7 (5 s)"]]

**[SPANISH CHALLENGER]:** We already have an AI platform.
Can we just plug it in?

[[T02 presenter | id=S08 | text="Technically, very nearly." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Safely, that's what this episode is..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:47.7-0:52.3 (5 s)"]]

**ADA:** Technically, very nearly.
Safely, that's what this episode is about.

---

## 2. MCP in plain terms

[[CW chapter_wipe | id=S09 | text="Chapter 2 - MCP in plain terms" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:52.3-0:52.9 (1 s)"]]

[[T05 migration_path | id=S10 | text="Host (AI application)" | brief="USB-C plug icon, then a diagram: 'Host (AI application)' → 'Client' → 'Server (Maximo)' → 'Tools'. Each label appears as narrated." | items="Host (AI application); Client; Server (Maximo); Tools" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="0:52.9-1:22.6 (30 s)"]]

**NARRATION:** The Model Context Protocol is an open standard for connecting AI applications to other systems.
[[+ step=2 | text="Client"]]
Its own analogy is a U S B C port for AI: one plug, many devices.
[[+ step=3 | text="Server (Maximo)"]]
The A I application is the host.
Inside it, a client connects to a server.
[[+ step=4 | text="Tools"]]
The server publishes tools: named actions with a description and a list of inputs.
[[+ step=5]]
The model reads the descriptions and decides which tool to call.

[[T04 architecture | id=S11 | text="Read-only hint" | brief="Two tags beside a tool: 'Read-only hint' in green, 'Destructive hint' in red." | items="Read-only hint; Destructive hint" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="1:22.6-1:27.2 (5 s)"]]

**NARRATION:** Tools can carry hints, such as read only, or destructive.
[[PH photo | id=X03 | text="MCP in plain terms" | photo="Full-bleed: tidy desk with laptop and paperwork, top-down" | kw="office desk paperwork laptop; approval stamp desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:27.2-1:33.4 (6 s)"]]
Hosts use them to decide when to ask you for approval.
Remember the word hint.
[[T04 architecture | id=X04 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="1:33.4-1:35.4 (2 s)"]]
We'll come back to it.

[[T14 timeline | id=S12 | text="Spec revision 25 Nov 2025" | brief="Timeline: 'Spec revision 25 Nov 2025' → 'Spec revision 28 Jul 2026'. Four change cards: 'Stateless HTTP', 'New client registration', 'Enterprise-managed authorisation', 'No unprompted server requests'. Tag: 'Reported by a vendor analysis. Check the specification.'" | items="Spec revision 25 Nov 2025; Spec revision 28 Jul 2026; Stateless HTTP; New client registration; Enterprise-managed authorisation; No unprompted server requests; Reported by a vendor analysis. Check the specification." | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="1:35.4-1:54.3 (19 s)"]]

**NARRATION:** The protocol is still moving.
The July twenty twenty-six revision is reported to make transport stateless,
[[+ step=2 | text="Spec revision 28 Jul 2026"]]
change how clients register, and add enterprise-managed authorisation through your identity provider.
[[+ step=3 | text="Stateless HTTP"]]
Which revision the Maximo server supports is something to confirm for your release.

---

## 3. What we know about the Maximo MCP server

[[CW chapter_wipe | id=S13 | text="Chapter 3 - What we know about the Maximo MCP server" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:54.3-1:54.9 (1 s)"]]

[[T07 comparison | id=S14 | text="IBM says" | brief="Two columns. Left, blue: 'IBM says'. Right, amber: 'Partners report. To confirm'." | items="IBM says; Partners report. To confirm" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="1:54.9-2:17.2 (22 s)"]]

**NARRATION:** Let's separate what IBM says from what partners report.
[[+ step=2 | text="Partners report. To confirm"]]
IBM says external agents and tools can work with Maximo's own agents
[[+ step=3]]
and tools through the server, with actions such as changing work order status,
[[+ step=4]]
creating follow-up work and creating service requests.
IBM Documentation has topics on the server and on connecting external agents.

[[T05 migration_path | id=S15 | text="Pod beside Manage on OpenShift" | brief="Right column fills: 'Pod beside Manage on OpenShift', 'Route URL plus one header', 'API key, or token per user', 'Every tool is a REST call', 'Tools polled from Manage'." | items="Pod beside Manage on OpenShift; Route URL plus one header; API key, or token per user; Every tool is a REST call; Tools polled from Manage" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="2:17.2-2:42.5 (25 s)"]]

**NARRATION:** A partner walkthrough from November adds detail.
The server runs as its own pod beside Manage on Open Shift.
[[+ step=2 | text="Route URL plus one header"]]
Hosts connect to a route with one header: an A P I key for integrations,
[[+ step=3 | text="API key, or token per user"]]
or a token when the agent acts for different users.
[[+ step=4 | text="Every tool is a REST call"]]
Every tool is a Maximo rest call underneath, so security groups and status rules still apply.
[[PH photo | id=X05 | text="What we know about the Maximo MCP server" | photo="Full-bleed: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:42.5-2:49.5 (7 s)"]]
And Manage is the source of truth for the tool list, which the server picks up automatically.

[[T08 metric | id=X18 | text="5 tool types" | brief="Counter for the figure spoken here: '5 tool types' (Five tool types are reported.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | hold=1.6 | est="2:49.5-2:51.1 (2 s)"]]
[[T04 architecture | id=S16 | text="AI configuration" | brief="Five tool types as cards: 'AI configuration', 'Object structure', 'Automation script', 'Workflow', 'API route'." | items="AI configuration; Object structure; Automation script; Workflow; API route" | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="2:51.1-3:25.0 (34 s)"]]

**NARRATION:** Five tool types are reported.
A I Service models, such as data retrieval or condition insights.
[[+ step=2 | text="Object structure"]]
Single operations cut from object structures, like change status or enter a meter reading.
Automation scripts.
Non-interactive workflows.
[[+ step=3 | text="Automation script"]]
And system tools from IBM, such as schema retrieval.
[[+ step=4 | text="Workflow"]]
The same partner notes gaps: no Monitor or Predict tools yet in nine point two,
[[+ step=5 | text="API route"]]
and more tools promised in later fixes.
[[+ step=6]]
Treat every one of these details as something to confirm in IBM's documentation for your release.

[[T15 challenger | id=S17 | text="So the server decides when to involve Maximo?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="3:25.0-3:28.7 (4 s)"]]

**[FRENCH CHALLENGER]:** So the server decides when to involve Maximo?

[[T03 pip | id=S18 | text="No." | main="answer keywords build beside the presenter" | keywords="An IBM community blog puts it...; That's your design." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="3:28.7-3:39.9 (11 s)"]]

**NARRATION:** No.
An IBM community blog puts it clearly: the server doesn't solve enterprise orchestration,
[[+ step=2]]
and it doesn't decide when Maximo should be involved.
That's your design.

---

## 4. Architecture and trust boundaries

[[CW chapter_wipe | id=S19 | text="Chapter 4 - Architecture and trust boundaries" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:39.9-3:40.5 (1 s)"]]

[[T02 presenter | id=S20 | text="Draw the boundaries before you draw..." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada seated at the meeting table; board shows seven zones in a row." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="3:40.5-3:44.2 (4 s)"]]

**ADA:** Draw the boundaries before you draw the arrows.

[[T08 metric | id=X20 | text="7 zones" | brief="Counter for the figure spoken here: '7 zones' (Seven zones.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | hold=1.6 | est="3:44.2-3:45.8 (2 s)"]]
[[T07 comparison | id=S21 | text="User" | brief="Trust-boundary table animates: 'User', 'AI host', 'Model provider', 'Network edge', 'Maximo MCP server', 'Maximo Manage', 'Other systems'. Columns: 'Holds credentials?', 'Sees Maximo data?'." | items="User; AI host; Model provider; Network edge; Maximo MCP server; Maximo Manage; Other systems; Holds credentials?; Sees Maximo data?" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="3:45.8-4:14.6 (29 s)"]]

**NARRATION:** Seven zones.
The user.
The A I host, which holds the credentials for Maximo.
[[+ step=2 | text="AI host"]]
The model provider, which sees prompts and tool results but should never hold Maximo credentials.
[[+ step=3 | text="Model provider"]]
The network edge, where you can limit who reaches the server and how often.
[[+ step=4 | text="Network edge"]]
The M C P server itself.
Maximo Manage, the last line of control.
[[+ step=5 | text="Maximo MCP server"]]
And the other systems the agent might also use.

[[T04 architecture | id=S22 | text="Model provider" | brief="Highlight on 'Model provider': 'Sees prompts and tool results. Agree residency and retention.'" | items="Model provider; Sees prompts and tool results. Agree residency and retention." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="4:14.6-4:21.2 (7 s)"]]

**NARRATION:** The zone people forget is the model provider.
Whatever a tool returns can travel there.
[[PH photo | id=X06 | text="Architecture and trust boundaries" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:21.2-4:27.4 (6 s)"]]
If work logs hold names or addresses, they travel too, unless you design them out.
[[T04 architecture | id=X07 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="4:27.4-4:33.2 (6 s)"]]
Write down which fields can leave, where they're processed, and how long they're kept.
[[KT kinetic | id=X16 | text="Architecture and trust boundaries" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="4:33.2-4:38.2 (5 s)"]]
That record is what your data protection officer will ask for first.

[[T07 comparison | id=S23 | text="Built-in assistant" | brief="Three-pattern comparison: 'Built-in assistant', 'External agent through MCP', 'Custom REST code'." | items="Built-in assistant; External agent through MCP; Custom REST code" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="4:38.2-4:52.1 (14 s)"]]

**NARRATION:** Most organisations will run two patterns side by side: the built-in assistant for everyday users,
[[+ step=2 | text="External agent through MCP"]]
and a small number of governed external agents through the M C P server.

---

## 5. Identity: the decision that shapes everything

[[CW chapter_wipe | id=S24 | text="Chapter 5 - Identity: the decision that shapes everything" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:52.1-4:52.7 (1 s)"]]

[[T06 matrix | id=S25 | text="Per-user token: audit high" | brief="Three-row table: 'Per-user token: audit high', 'Dedicated agent user: audit medium', 'Reused integration account: audit low, avoid' with a red cross." | items="Per-user token: audit high; Dedicated agent user: audit medium; Reused integration account: audit low, avoid" | motion="grid builds row by row; ticks, crosses and warning icons pop per cell with stagger; key column highlights" | hold=1.5 | est="4:52.7-5:22.3 (30 s)"]]

**NARRATION:** Now the decision that shapes everything else: whose identity does the agent use?
[[+ step=2 | text="Dedicated agent user: audit medium"]]
With a per-user token, the agent acts as the signed-in person, and Maximo records every change under their name.
[[+ step=3 | text="Reused integration account: audit low, avoid"]]
With a dedicated agent user, changes show the agent, not the person who asked.
[[+ step=4]]
And with a reused integration account, you get broad rights built for batch interfaces,
[[+ step=5]]
and no idea who asked for what.

[[T15 challenger | id=S26 | text="A single API key is so much simpler, though." | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:22.3-5:27.2 (5 s)"]]

**[SPANISH CHALLENGER]:** A single A P I key is so much simpler, though.

[[T03 pip | id=S27 | text="It is, for read-only use with a..." | main="answer keywords build beside the presenter" | keywords="For anything that writes, simplicity today...; Use per-user tokens for writes.; And whichever pattern you choose, never...; If the agent can do something..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:27.2-5:31.4 (4 s)"]]

**NARRATION:** It is, for read-only use with a narrow group.
[[PH photo | id=X08 | text="Identity: the decision that shapes everything" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:31.4-5:38.0 (7 s)"]]
For anything that writes, simplicity today becomes an audit gap tomorrow.
Use per-user tokens for writes.
[[T03 pip | id=X09 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:38.0-5:52.5 (14 s)"]]
And whichever pattern you choose, never give the agent rights that the person asking doesn't already have.
[[+ step=4]]
If the agent can do something the supervisor can't, you've created a new route around your own security.

[[T05 migration_path | id=S28 | text="Secret store only" | brief="Key icon in a vault: 'Secret store only', 'Rotate on schedule and on staff change', 'Expose route only to host addresses'." | items="Secret store only; Rotate on schedule and on staff change; Expose route only to host addresses" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="5:52.5-5:59.1 (7 s)"]]

**NARRATION:** Keep keys in the host's secret store, never in configuration files on laptops.
Rotate them.
[[KT kinetic | id=X15 | text="Identity: the decision that shapes everything" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="5:59.1-6:03.2 (4 s)"]]
And expose the route only to the host's own addresses.

---

## 6. Ten risks, ten controls

[[CW chapter_wipe | id=S29 | text="Chapter 6 - Ten risks, ten controls" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:03.2-6:03.8 (1 s)"]]

[[T13 checklist | id=S30 | text="OWASP agentic top ten list, items light..." | brief="OWASP agentic top ten list, items light up as named with a matching control beside each." | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="6:03.8-6:39.8 (36 s)"]]

**NARRATION:** The O W A S P top ten for agentic applications gives us a shared vocabulary.
[[+ step=2]]
Here are the ones that bite hardest with Maximo.
[[+ step=3]]
Goal hijack: a work log contains text that tries to redirect the agent.
[[+ step=4]]
Treat record text as data and test with planted instructions.
[[+ step=5]]
Tool misuse: an agent closes work it should only review.
[[+ step=6]]
Publish few tools, scope them, and require approval for destructive ones.
Identity abuse: one shared key with broad rights.
[[+ step=7]]
Cascading failures: a loop that creates hundreds of records.
[[PH photo | id=S31 | text="Ten risks, ten controls" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:39.8-7:03.8 (24 s)"]]
Put rate limits at the edge and a cap on writes per conversation.
[[+ step=2]]
Supply chain: someone connects an unvetted community server beside Maximo, with broad credentials.
Keep an approved-server list.
[[+ step=3]]
And rogue agents: an agent keeps running after its owner leaves.
[[+ step=4]]
Keep an inventory of agents and keys, with an owner for each, and review it every quarter.

[[T04 architecture | id=S32 | text="Hints are not controls." | brief="Card with a red outline: 'Hints are not controls.'" | items="Hints are not controls." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:03.8-7:16.2 (12 s)"]]

**NARRATION:** And here's the word hint again.
A destructive hint tells the host to ask for approval.
[[+ step=2]]
Whether it actually asks depends on how the host is configured.
Test it.

[[T05 migration_path | id=S33 | text="Create one follow-up work order. Work types CM and PM only. Requires..." | brief="Tool description card for a synthetic tool: 'Create one follow-up work order. Work types CM and PM only. Requires parent work order number. Returns new number.'" | items="Create one follow-up work order. Work types CM and PM only. Requires parent work order number. Returns new number." | pip=Ada | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="7:16.2-7:23.2 (7 s)"]]

**NARRATION:** Finally, write tool descriptions like contracts: one job, clear limits, named inputs, and what comes back.
[[KT kinetic | id=X14 | text="Ten risks, ten controls" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:23.2-7:26.1 (3 s)"]]
The agent chooses tools by reading them.

---

## 7. Three invented scenarios

[[CW chapter_wipe | id=S34 | text="Chapter 7 - Three invented scenarios" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:26.1-7:26.7 (1 s)"]]

[[PH photo | id=S35 | text="DEMO Harbour: 900 changes, one user." | brief="Scenario card A: 'DEMO Harbour: 900 changes, one user.' Synthetic label." | items="DEMO Harbour: 900 changes, one user." | tag="Synthetic example" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:26.7-7:42.8 (16 s)"]]

**NARRATION:** Three invented scenarios.
A fictional port connected its assistant with one key from an old interface user.
[[+ step=2]]
Nine hundred changes later, a crane inspection was wrongly cancelled, and nobody could say who'd asked.
[[+ step=3]]
They moved to per-user tokens.

[[T03 pip | id=S36 | text="DEMO FM: 340 duplicates in 12 minutes." | brief="Scenario card B: 'DEMO FM: 340 duplicates in 12 minutes.'" | items="DEMO FM: 340 duplicates in 12 minutes." | tag="Synthetic example" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:42.8-7:54.4 (12 s)"]]

**NARRATION:** A fictional facilities company built an agent that raised follow-up work for open defects.
[[+ step=2]]
A prompt error made it read its own new work orders as defects.
[[T08 metric | id=X17 | text="340 duplicates" | brief="Counter for the figure spoken here: '340 duplicates' (Three hundred and forty duplicates in twelve minutes. Every record was valid.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="7:54.4-7:59.4 (5 s)"]]
Three hundred and forty duplicates in twelve minutes.
Every record was valid.
[[KT kinetic | id=X13 | text="Three invented scenarios" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:59.4-8:04.4 (5 s)"]]
The fix sat outside Maximo: write caps, rate limits and an alert.

[[PH photo | id=S37 | text="DEMO Grid: smaller object structure, safer data flow." | brief="Scenario card C: 'DEMO Grid: smaller object structure, safer data flow.'" | items="DEMO Grid: smaller object structure, safer data flow." | tag="Synthetic example" | photo="Full-bleed: small office meeting around a laptop, faces not identifiable" | kw="office meeting laptop; facilities manager laptop" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:04.4-8:18.4 (14 s)"]]

**NARRATION:** A fictional electricity network found customer details in work logs.
[[+ step=2]]
Instead of stopping, it built a narrow object structure without free text,
[[+ step=3]]
exposed it read only, and agreed retention with the model provider.

[[T15 challenger | id=S38 | text="None of those were Maximo defects." | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:18.4-8:21.3 (3 s)"]]

**[FRENCH CHALLENGER]:** None of those were Maximo defects.

[[T02 presenter | id=S39 | text="Exactly." | slot=[ADA ON SCREEN] | layout=full frame | keywords="They were design gaps around Maximo.; That's where the work is." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="8:21.3-8:26.7 (5 s)"]]

**ADA:** Exactly.
They were design gaps around Maximo.
That's where the work is.

---

## 8. Testing and the go-live checklist

[[CW chapter_wipe | id=S40 | text="Chapter 8 - Testing and the go-live checklist" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:26.7-8:27.3 (1 s)"]]

[[T12 code | id=S41 | text="Saved-query count" | brief="Test pack table: 'Saved-query count', 'No-access site', 'Planted instruction', 'Asset not found', 'Twenty creates a minute', 'Destructive without approval', 'Revoked key', 'Tool description changed'." | items="Saved-query count; No-access site; Planted instruction; Asset not found; Twenty creates a minute; Destructive without approval; Revoked key; Tool description changed" | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="8:27.3-8:53.7 (26 s)"]]

**NARRATION:** Test it like an integration.
[[+ step=2 | text="No-access site"]]
A fixed pack, run after every change to Manage, the server, the A I Service or the host's model.
[[+ step=3 | text="Planted instruction"]]
Does the count match a saved query?
Is a site without access refused?
Is a planted instruction ignored?
[[+ step=4 | text="Asset not found"]]
Does a burst of creates hit the rate limit?
Is a destructive call blocked without approval?
[[+ step=5 | text="Twenty creates a minute"]]
Is a revoked key refused?

[[T13 checklist | id=S42 | text="MCP revision and auth confirmed" | brief="Checklist ticks: 'MCP revision and auth confirmed', 'Per-user tokens for writes', 'Agent security group', 'Approved tool list', 'Host approval tested', 'Network and rate limits', 'Secret store and rotation', 'Data-flow record', 'Logs joined weekly', 'Test pack passed', 'Write caps and alerts', 'Owner per agent'." | items="MCP revision and auth confirmed; Per-user tokens for writes; Agent security group; Approved tool list; Host approval tested; Network and rate limits; Secret store and rotation; Data-flow record; Logs joined weekly; Test pack passed" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="8:53.7-9:02.2 (9 s)"]]

**NARRATION:** And the go-live checklist.
Protocol revision and authentication confirmed on both sides.
Per-user tokens for writes.
[[PH photo | id=X10 | text="Testing and the go-live checklist" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:02.2-9:10.1 (8 s)"]]
A reviewed agent security group and an approved tool list.
Host approval tested.
Network, rate limits, secrets and rotation.
[[T13 checklist | id=X11 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:10.1-9:15.9 (6 s)"]]
A data-flow record.
Logs joined to Maximo audit every week.
Write caps and alerts.
[[KT kinetic | id=X12 | text="Testing and the go-live checklist" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:15.9-9:18.8 (3 s)"]]
And a named owner for every agent.

[[T15 challenger | id=S43 | text="We're still on Maximo seven point six point one. What can we..." | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:18.8-9:25.0 (6 s)"]]

**[SPANISH CHALLENGER]:** We're still on Maximo seven point six point one.
What can we do now?

[[T02 presenter | id=S44 | text="Inventory your integrations and AP..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="All of it pays back in..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="9:25.0-9:38.2 (13 s)"]]

**ADA:** Inventory your integrations and A P I keys, tidy your object structures,
[[+ step=2]]
catalogue your scripts, and name an A I governance owner.
All of it pays back in the upgrade anyway.

---

## 9. Close and end card

[[CW chapter_wipe | id=S45 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:38.2-9:38.8 (1 s)"]]

[[T13 checklist | id=S46 | text="Identity first" | brief="Summary slide with three takeaways: 'Identity first', 'Hints are not controls', 'MCP is the plug, not the plan'." | items="Identity first; Hints are not controls; MCP is the plug, not the plan" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:38.8-10:01.0 (22 s)"]]

**NARRATION:** Identity first.
Hints are not controls.
And M C P is the plug, not the plan.
[[+ step=2 | text="Hints are not controls"]]
The full article, with every table and dated source, is on the Sky Tecks website.
[[+ step=3 | text="MCP is the plug, not the plan"]]
Next in the series: a governed A I agent pilot at a transport operator, as an invented scenario.

[[EC end_card | id=S47 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', info@scaitechs.com, www.scaitechs.com, pointer to the next video (Scenario: A Governed AI Agent Pilot at a Transport Operator). Disclaimer: 'Indicative information only. Examples are synthetic. Features and protocol revisions change often: validate with IBM documentation, the MCP specification and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="10:01.0-10:11.3 (10 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
Examples are synthetic; always validate with IBM's documentation and your own testing.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 35/35 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:11.3 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.5 s (at 1:35.5) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:03.7 2.9 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 12 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 11 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 1 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 4 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 1 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 6 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 12 (T01, T02, T03, T04, T05, T06, T07, T08, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 15.0% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 14) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 43 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS**. Estimated runtime 10:11.3 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 57. Template share of runtime: PH 15.0%, T04 13.9%, T13 11.9%, T05 11.2%, T07 10.6%, T03 6.8%, T02 5.9%, T06 4.8%, T12 4.3%, T15 3.8%, KT 3.6%, T14 3.1%, EC 1.7%, T08 1.3%, CW 0.9%, T01 0.6%, TS 0.5%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- Automated pre-pass: scenes marked "Derived from narration" were added where the source had no visual brief, to meet the v3 counts; the counters only show figures spoken in the script. Check them in the Gemini visual rubric and the Claude frame check before render.
