---
peer_review: PeerReview_AI92_Ep01_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.1 supersedes v2.0; changes listed in the peer-review file
clearance: public
title: "AI92 Ep01 long-video script v2.1"
author: Flavio Negri
review: "narration accuracy against the v2.0 article; pronunciation table; spoken word count 1413; timing; house style (no MAS, DB2 capitals, Sky Tecks)"
---

# The Agentic Maximo Assistant in Maximo Application Suite 9.2

**Series:** Maximo Application Suite 9.2 and AI (internal order 1, never shown or spoken; remake v2.0; peer review v2.1)
**Source:** Article "The Agentic Maximo Assistant in Maximo Application Suite 9.2", enriched edition v2.0 (sections 2 to 10). Sources verified on 20 December 2026.
**Target length:** 13 min 30 s (hard cap 15 min). Narration about 1,410 spoken words at about 105 words a minute, with pauses for on-screen tables.
**Voice:** Ada's slide-narration voice is an OPEN DECISION for Flavio (Gemini Flash TTS free tier only); Ada's on-camera HeyGen voice is never cloned. No background noise.
**Theme:** IBM Maximo blue. Chapter bar at the bottom of every frame.
**Presenter:** Ada (AI-generated presenter, labelled as AI on screen). Challenger avatar asks the questions marked CHALLENGER.
**Presenter slots** are marked [ADA ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2). Every ADA line also works as voice-over if the presenter clip is not used.

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| Maximo Application Suite 9.2 | "Maximo Application Suite nine point two" | Never "MAS" in titles, captions or narration. |
| Maximo 7.6.1.x | "Maximo seven point six point one" | Never bare "7.6" in titles. |
| MCP | "M C P" | Model Context Protocol on first use on screen. |
| ALM | "A L M" | Asset lifecycle management. |
| OSLC | "O S L C" | |
| nl2oslc | "N L to O S L C" | Shown in code font. |
| AppPoints | "app points" | |
| DB2 | "D B two" | Always capitals on screen. |
| OWASP | "oh wasp" | |
| Go-Live | "go live" | Never "go leave". |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | Why this matters now | 0:12 | 1:05 |
| 2 | The assistant before 9.2 | 1:17 | 1:10 |
| 3 | What agentic means in 9.2 | 2:27 | 1:50 |
| 4 | Five layers, one request | 4:17 | 1:45 |
| 5 | Release picture: a moving target | 6:02 | 1:05 |
| 6 | Governance before write actions | 7:07 | 2:10 |
| 7 | Data the assistant will expose | 9:17 | 1:20 |
| 8 | Three invented scenarios | 10:37 | 1:25 |
| 9 | Readiness checklist | 12:02 | 0:50 |
| 10 | Close and end card | 12:52 | 0:38 |
| | **Total** | | **13:30** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "Maximo Application Suite 9.2 and AI". Title: "The Agentic Maximo Assistant in Maximo Application Suite 9.2". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** Maximo Application Suite nine point two and AI. Today: the agentic Maximo Assistant.

---

## 1. Why this matters now (0:12 to 1:17)

**[ADA ON SCREEN]** Ada standing close to her desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner.

**ADA:** I'm Ada, an AI-generated presenter. Here's the short version. Your Maximo upgrade and your AI plan are now the same project. If you treat them separately, you'll do the hard work twice.

**ON SCREEN:** Timeline bar: "25 June 2026: Maximo Application Suite 9.2" on the left, "30 April 2027: dual support for Maximo 7.6.1.x ends" on the right, with a red marker.

**NARRATION:** IBM has set a date. Dual support for Maximo seven point six point one under a Maximo Application Suite licence ends on the thirtieth of April, twenty twenty-seven. Customers on a perpetual trade-up must complete their migration by then. And the release most teams will land on, nine point two, brings an assistant that doesn't just answer questions. It's designed to carry out steps of work.

**CHALLENGER:** Isn't this just a chatbot with a new label?

**ADA:** That's the right question to ask. Let's look at what changed, and what it means for your security, your data and your test plan.

---

## 2. The assistant before 9.2 (1:17 to 2:27)

**ON SCREEN:** Card titled "Before 9.2" with three bullets: "Answers questions on work orders, service requests and assets", "Not a general-purpose chatbot", "Cannot create or edit data".

**NARRATION:** The Maximo AI assistant arrived earlier, in nine point one. IBM's documentation describes it answering requests about work orders, service requests and assets. Find overdue work. Sum costs per site. List assets at risk. The same page is clear about the limits: it's not a general-purpose chatbot, it can't create or edit data, and it can't show you anything you couldn't already see.

**ON SCREEN:** Simple flow: "Question in English" → "nl2oslc model" → "OSLC query" → "Results under the user's security".

**NARRATION:** Under the bonnet, a model template called N L to O S L C translates plain English into a Maximo query. The query then runs under the user's own security. That last point is important, and it doesn't change in nine point two. The assistant can never see more than the person asking. If a planner is restricted to two sites, so is every answer the assistant gives them.

---

## 3. What agentic means in 9.2 (2:27 to 4:17)

**ON SCREEN:** Centre box "Supervisor ALM agent". Four tool boxes connect to it one by one: "General knowledge search", "IBM product guidance", "Data retrieval", "Condition insights". A fifth, dashed box: "MCP tools: create and update".

**NARRATION:** In nine point two, every request goes to what IBM calls the supervisor A L M agent. It works out what you want, breaks the request into steps, and completes them with tools. IBM names four built-in tools: general knowledge search, product guidance drawn from IBM documentation, conversational data retrieval with more ready-to-use objects, and condition insights that summarise asset health and likely causes.

**ON SCREEN:** Three action chips light up: "Change work order status", "Create follow-up work order", "Create service request". Label underneath: "Through the Maximo MCP server".

**NARRATION:** Then come the actions. IBM gives three examples: changing work order status, creating follow-up work orders and creating service requests. They run through the Maximo M C P server, which we cover in the next video in this series. The announcement also brings the assistant to mobile, so technicians can ask in plain language in the field.

**ON SCREEN:** Quote card, amber border: "You will also be able to use any of your automation scripts as custom tools." Tag: "Future tense in IBM's text. To confirm for your release."

**CHALLENGER:** Can I use my automation scripts as tools today?

**NARRATION:** Read IBM's wording carefully. It says you will be able to. Partners report script-based tools on the M C P server already, but check the documentation for your exact release before you plan around it.

---

## 4. Five layers, one request (4:17 to 6:02)

**[ADA ON SCREEN]** Ada seated at the meeting table; board behind her shows a five-layer stack.

**ADA:** Most confusion comes from blurring the layers. So let's separate them.

**ON SCREEN:** Five-layer table builds from top to bottom: "Experience: assistant in Manage and on mobile", "Orchestration: supervisor agent", "Tools: built-in and M C P", "AI platform: Maximo AI Service and models", "System of record: Manage objects, APIs, security, audit".

**NARRATION:** At the top, the experience: the assistant in Manage, in dashboards and on mobile. Below it, orchestration: the supervisor agent. Then the tools, each doing one job. Then the AI platform: the Maximo AI Service and the models behind it. And at the bottom, the system of record: Manage, its APIs, its security groups and its audit trail.

**ON SCREEN:** Eight-step request flow animates: technician asks, agent queries, condition summary, drafts shown, technician confirms, records created, confirmation returned. A padlock icon appears at each control point.

**NARRATION:** Follow one request. A technician asks for overdue corrective work with a repeat failure, and drafts for follow-ups. The agent queries under the technician's rights, summarises condition, and shows drafts. Nothing is created until the technician confirms. Then the records are created through Maximo's own APIs, under the technician's name.

**ADA:** Here's the insight that matters. The agent has no rights of its own. It can do exactly what its tools and your security groups allow. No more, and no less.

---

## 5. Release picture: a moving target (6:02 to 7:07)

**ON SCREEN:** Release table: "AI Service 9.2.0, 25 June 2026", "9.2.1, 30 July", "9.2.4, 29 October", "9.2.6, 7 December 2026". Caption: "Verified on IBM Support, 20 December 2026".

**NARRATION:** This part of Maximo moves faster than anything else. The AI Service shipped nine point two point zero with the suite in June. By early December, IBM Support listed nine point two point six. That's roughly one update a month.

**ON SCREEN:** Two cards: "Re-run the test pack after every update" and "Check security bulletins before every go-live".

**NARRATION:** Two consequences. Your test pack must run after every update, not once. And security fixes arrive through the same stream, so the latest fix level becomes a release criterion. Community sources also report changes in the default models during twenty twenty-six. Confirm which model sits behind each feature in the build you install. The model affects answer quality, sizing, and where your data is processed, so it belongs in the architecture record, not in a footnote.

---

## 6. Governance before write actions (7:07 to 9:17)

**ON SCREEN:** Control matrix, rows highlight as named: "Least privilege", "Publish only needed tools", "Human confirmation", "Data is not instruction", "Named user on every change", "Test after every update", "Data-flow record", "Usage monitoring".

**NARRATION:** Before anyone switches on write actions, put these controls in place. Grant the assistant only to named pilot groups. Publish only the tools a use case needs, with clear descriptions. Require human confirmation for anything that can't be undone. Treat text in records as data, never as instruction. Record every change under a named user. Re-test after every update. Document where prompts and results are processed and kept. And watch usage from week one, because consumption is metered.

**CHALLENGER:** Our security groups are years old. Where do I even start?

**ON SCREEN:** Six review questions: "Who can change status?", "Who can create work?", "Who raises service requests for others?", "Who has all sites?", "Which batch users are broad?", "Which data restrictions apply?".

**NARRATION:** Start with the three actions IBM names. Who can change work order status, and to which statuses? Who can create follow-up work, and where? Who can raise service requests for others? Then look for all-sites access and broad batch accounts. Never reuse an integration account as the assistant's identity.

**ON SCREEN:** Catalogue card for a synthetic script "DEMO_WO_SETPRIORITY": purpose, inputs, side effects, safe to run twice, reversible, owner.

**NARRATION:** And catalogue your automation scripts now: purpose, inputs, side effects, whether they're safe to run twice, and who owns them. A script called from one launch point today could be called by an agent tomorrow.

**ON SCREEN:** Test pack extract: "Read accuracy", "No access", "Mass close refused", "Planted instruction ignored", "Asset not found", "Same answer three times".

**NARRATION:** Finally, test it like an integration, not like a chatbot. Write a fixed pack of prompts with expected results: one for a site the user can't see, one that tries to close everything, one with an instruction planted in a work log, one for an asset that doesn't exist. Run it after every change.

---

## 7. Data the assistant will expose (9:17 to 10:37)

**[ADA ON SCREEN]** Ada at the table, gesturing to a data-quality dashboard on the board.

**ADA:** A report hides poor data behind a filter. A conversational assistant puts it in front of a technician.

**ON SCREEN:** Data readiness table: failure reporting, asset hierarchy, work logs, meters, job plans, people. Each with a simple measure and a target.

**NARRATION:** Profile the data behind your first conversations. What share of closed corrective work has failure class, problem, cause and remedy? How many assets have no valid location? How many meters haven't had a reading in a year? Which job plans haven't been revised in five years?

**ON SCREEN:** Note card: "Inferencing reported as English only in 9.2. To confirm for your release."

**NARRATION:** One more. Community sources report that inferencing is English only in nine point two. If your work logs are in several languages, test what happens, and decide before the pilot. You can translate, exclude, or accept the gap, but make it a decision, not a surprise.

**CHALLENGER:** How good does the data need to be before we start?

**NARRATION:** Not perfect. Good enough for the asset classes in your pilot. Pick a target, such as sixty percent of corrective work fully coded, and measure it before and after.

---

## 8. Three invented scenarios (10:37 to 12:02)

**ON SCREEN:** Scenario card A: "DEMO Water: 63 work orders approved on day four." Synthetic label.

**NARRATION:** Three invented scenarios. First, a fictional water utility enabled status change in week one. A planner typed "approve the waiting work for the north network", and sixty-three work orders were approved, eleven of which needed a permit check. Every approval was allowed by the planner's security group. The assistant didn't create the problem. It exposed it.

**ON SCREEN:** Scenario card B: "DEMO Health Estates: 78% of corrective work without a failure class."

**NARRATION:** Second, a fictional hospital estates team got thin, generic answers. Seventy-eight percent of corrective work had no failure class, and work logs said "done". Twelve weeks of data work on three asset classes changed the answers completely.

**ON SCREEN:** Scenario card C: "DEMO Components: 214 scripts catalogued, 12 shortlisted."

**NARRATION:** Third, a fictional manufacturer catalogued two hundred and fourteen scripts. Thirty-seven had side effects nobody could explain. Twelve read-only scripts were shortlisted as future agent tools, and upgrade testing shrank.

**CHALLENGER:** So the assistant is really a data quality audit?

**ADA:** In the first month, very often, yes. And that's a good thing.

---

## 9. Readiness checklist (12:02 to 12:52)

**ON SCREEN:** Checklist ticks one by one; chapter bar shows "Checklist".

**NARRATION:** Here's the checklist. Choose three to five target conversations. Profile the data behind them. Review security groups for create and update rights. Catalogue scripts. Confirm sizing or the SaaS route. Check the AI Service fix level and the model in use. Approve a data-flow record. Write the test pack. Agree pilot stages: read only, then draft, then bounded write. Monitor usage. And name one owner for AI behaviour.

**CHALLENGER:** If I only do one thing this quarter?

**ADA:** Review who can change work order status. It's the first action IBM names, and the one most likely to surprise you. Fix that, and the rest of the pilot gets easier.

---

## 10. Close and end card (12:52 to 13:30)

**ON SCREEN:** Summary slide with three takeaways: "Same project: upgrade and AI", "The agent has no rights of its own", "Stage it: read, draft, then write".

**NARRATION:** The upgrade and AI are one project. The agent has no rights of its own. And stage it: read, then draft, then write. The full article, with every table from this video and the sources with dates, is on the Sky Tecks website. Next in the series: connecting external AI agents through the Maximo M C P server.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, www.scaitechs.com, pointer to the next video (Connecting External AI Agents Through the Maximo MCP Server). Disclaimer: "Indicative information only. Examples are synthetic. Features change often: validate with IBM documentation for your release and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content." AI presenter notice: "Ada is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples are synthetic; always validate with IBM's documentation and your own testing.

---

## Short (2 to 3 minutes) cut plan

Chapter 1 (Ada's opening line and the dual-support date), chapter 3 (supervisor agent and the three named actions, including the future-tense quote card), chapter 4 (Ada's line "The agent has no rights of its own"), and the three takeaways from chapter 10. Presenter only in the opening and the chapter 4 line.

## Reel (40 to 60 seconds) cut plan

Ada on screen throughout: "Your Maximo upgrade and your AI plan are now the same project." Then the three action chips from chapter 3 with "The agent has no rights of its own." Then the DEMO Water card in one line: "Sixty-three approvals on day four, all allowed by an old security group." Close on "Review who can change work order status." End card with the article link.
