---
peer_review: PeerReview_AI92_Ep02_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.1 supersedes v2.0; changes listed in the peer-review file
clearance: public
title: "AI92 Ep02 long-video script v2.1"
author: Flavio Negri
review: "narration accuracy against the v2.0 article; pronunciation table; spoken word count 1401; timing; house style (no MAS, DB2 capitals, Sky Tecks)"
---

# Connecting External AI Agents Through the Maximo MCP Server

**Series:** Maximo Application Suite 9.2 and AI (internal order 2, never shown or spoken; remake v2.0; peer review v2.1)
**Source:** Article "Connecting External AI Agents to Maximo Application Suite 9.2 Through the Maximo MCP Server", enriched edition v2.0 (sections 2 to 12). Sources verified on 20 December 2026.
**Target length:** 14 min 02 s (hard cap 15 min). Narration about 1,410 spoken words at about 103 words a minute, with pauses for on-screen tables.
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
| MCP | "M C P" | "Model Context Protocol" on first use on screen. |
| API | "A P I" | |
| REST | "rest" | |
| OAuth | "oh auth" | |
| OWASP | "oh wasp" | |
| MIF | "M I F" | Maximo Integration Framework. |
| OpenShift | "open shift" | |
| Go-Live | "go live" | Never "go leave". |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | Bring your own agent | 0:12 | 1:05 |
| 2 | MCP in plain terms | 1:17 | 1:30 |
| 3 | What we know about the Maximo MCP server | 2:47 | 2:10 |
| 4 | Architecture and trust boundaries | 4:57 | 1:35 |
| 5 | Identity: the decision that shapes everything | 6:32 | 1:35 |
| 6 | Ten risks, ten controls | 8:07 | 2:00 |
| 7 | Three invented scenarios | 10:07 | 1:30 |
| 8 | Testing and the go-live checklist | 11:37 | 1:45 |
| 9 | Close and end card | 13:22 | 0:40 |
| | **Total** | | **14:02** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "Maximo Application Suite 9.2 and AI". Title: "Connecting External AI Agents Through the Maximo MCP Server". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** Maximo Application Suite nine point two and AI. Today: connecting external AI agents through the Maximo M C P server.

---

## 1. Bring your own agent (0:12 to 1:17)

**[ADA ON SCREEN]** Ada standing by the board, tablet in hand; AI presenter label in the corner.

**ADA:** I'm Ada, an AI-generated presenter. Earlier in this series we met the assistant inside Maximo. Today we open the door from the outside.

**ON SCREEN:** Quote card: "Bring their own agents and integrate them directly with Maximo Manage APIs." Source tag: "IBM, 25 June 2026".

**NARRATION:** With nine point two, IBM ships a Maximo M C P server. In IBM's words, it lets organisations bring their own agents and integrate them directly with Maximo Manage A P Is. For architects, that's the most significant part of the nine point two AI story. And it moves a lot of responsibility onto you.

**CHALLENGER:** We already have an AI platform. Can we just plug it in?

**ADA:** Technically, very nearly. Safely, that's what this episode is about.

---

## 2. MCP in plain terms (1:17 to 2:47)

**ON SCREEN:** USB-C plug icon, then a diagram: "Host (AI application)" → "Client" → "Server (Maximo)" → "Tools". Each label appears as narrated.

**NARRATION:** The Model Context Protocol is an open standard for connecting AI applications to other systems. Its own analogy is a U S B C port for AI: one plug, many devices. The A I application is the host. Inside it, a client connects to a server. The server publishes tools: named actions with a description and a list of inputs. The model reads the descriptions and decides which tool to call.

**ON SCREEN:** Two tags beside a tool: "Read-only hint" in green, "Destructive hint" in red.

**NARRATION:** Tools can carry hints, such as read only, or destructive. Hosts use them to decide when to ask you for approval. Remember the word hint. We'll come back to it.

**ON SCREEN:** Timeline: "Spec revision 25 Nov 2025" → "Spec revision 28 Jul 2026". Four change cards: "Stateless HTTP", "New client registration", "Enterprise-managed authorisation", "No unprompted server requests". Tag: "Reported by a vendor analysis. Check the specification."

**NARRATION:** The protocol is still moving. The July twenty twenty-six revision is reported to make transport stateless, change how clients register, and add enterprise-managed authorisation through your identity provider. Which revision the Maximo server supports is something to confirm for your release.

---

## 3. What we know about the Maximo MCP server (2:47 to 4:57)

**ON SCREEN:** Two columns. Left, blue: "IBM says". Right, amber: "Partners report. To confirm".

**NARRATION:** Let's separate what IBM says from what partners report. IBM says external agents and tools can work with Maximo's own agents and tools through the server, with actions such as changing work order status, creating follow-up work and creating service requests. IBM Documentation has topics on the server and on connecting external agents.

**ON SCREEN:** Right column fills: "Pod beside Manage on OpenShift", "Route URL plus one header", "API key, or token per user", "Every tool is a REST call", "Tools polled from Manage".

**NARRATION:** A partner walkthrough from November adds detail. The server runs as its own pod beside Manage on Open Shift. Hosts connect to a route with one header: an A P I key for integrations, or a token when the agent acts for different users. Every tool is a Maximo rest call underneath, so security groups and status rules still apply. And Manage is the source of truth for the tool list, which the server picks up automatically.

**ON SCREEN:** Five tool types as cards: "AI configuration", "Object structure", "Automation script", "Workflow", "API route".

**NARRATION:** Five tool types are reported. A I Service models, such as data retrieval or condition insights. Single operations cut from object structures, like change status or enter a meter reading. Automation scripts. Non-interactive workflows. And system tools from IBM, such as schema retrieval. The same partner notes gaps: no Monitor or Predict tools yet in nine point two, and more tools promised in later fixes. Treat every one of these details as something to confirm in IBM's documentation for your release.

**CHALLENGER:** So the server decides when to involve Maximo?

**NARRATION:** No. An IBM community blog puts it clearly: the server doesn't solve enterprise orchestration, and it doesn't decide when Maximo should be involved. That's your design.

---

## 4. Architecture and trust boundaries (4:57 to 6:32)

**[ADA ON SCREEN]** Ada seated at the meeting table; board shows seven zones in a row.

**ADA:** Draw the boundaries before you draw the arrows.

**ON SCREEN:** Trust-boundary table animates: "User", "AI host", "Model provider", "Network edge", "Maximo MCP server", "Maximo Manage", "Other systems". Columns: "Holds credentials?", "Sees Maximo data?".

**NARRATION:** Seven zones. The user. The A I host, which holds the credentials for Maximo. The model provider, which sees prompts and tool results but should never hold Maximo credentials. The network edge, where you can limit who reaches the server and how often. The M C P server itself. Maximo Manage, the last line of control. And the other systems the agent might also use.

**ON SCREEN:** Highlight on "Model provider": "Sees prompts and tool results. Agree residency and retention."

**NARRATION:** The zone people forget is the model provider. Whatever a tool returns can travel there. If work logs hold names or addresses, they travel too, unless you design them out. Write down which fields can leave, where they're processed, and how long they're kept. That record is what your data protection officer will ask for first.

**ON SCREEN:** Three-pattern comparison: "Built-in assistant", "External agent through MCP", "Custom REST code".

**NARRATION:** Most organisations will run two patterns side by side: the built-in assistant for everyday users, and a small number of governed external agents through the M C P server.

---

## 5. Identity: the decision that shapes everything (6:32 to 8:07)

**ON SCREEN:** Three-row table: "Per-user token: audit high", "Dedicated agent user: audit medium", "Reused integration account: audit low, avoid" with a red cross.

**NARRATION:** Now the decision that shapes everything else: whose identity does the agent use? With a per-user token, the agent acts as the signed-in person, and Maximo records every change under their name. With a dedicated agent user, changes show the agent, not the person who asked. And with a reused integration account, you get broad rights built for batch interfaces, and no idea who asked for what.

**CHALLENGER:** A single A P I key is so much simpler, though.

**NARRATION:** It is, for read-only use with a narrow group. For anything that writes, simplicity today becomes an audit gap tomorrow. Use per-user tokens for writes. And whichever pattern you choose, never give the agent rights that the person asking doesn't already have. If the agent can do something the supervisor can't, you've created a new route around your own security.

**ON SCREEN:** Key icon in a vault: "Secret store only", "Rotate on schedule and on staff change", "Expose route only to host addresses".

**NARRATION:** Keep keys in the host's secret store, never in configuration files on laptops. Rotate them. And expose the route only to the host's own addresses.

---

## 6. Ten risks, ten controls (8:07 to 10:07)

**ON SCREEN:** OWASP agentic top ten list, items light up as named with a matching control beside each.

**NARRATION:** The O W A S P top ten for agentic applications gives us a shared vocabulary. Here are the ones that bite hardest with Maximo. Goal hijack: a work log contains text that tries to redirect the agent. Treat record text as data and test with planted instructions. Tool misuse: an agent closes work it should only review. Publish few tools, scope them, and require approval for destructive ones. Identity abuse: one shared key with broad rights. Cascading failures: a loop that creates hundreds of records. Put rate limits at the edge and a cap on writes per conversation. Supply chain: someone connects an unvetted community server beside Maximo, with broad credentials. Keep an approved-server list. And rogue agents: an agent keeps running after its owner leaves. Keep an inventory of agents and keys, with an owner for each, and review it every quarter.

**ON SCREEN:** Card with a red outline: "Hints are not controls."

**NARRATION:** And here's the word hint again. A destructive hint tells the host to ask for approval. Whether it actually asks depends on how the host is configured. Test it.

**ON SCREEN:** Tool description card for a synthetic tool: "Create one follow-up work order. Work types CM and PM only. Requires parent work order number. Returns new number."

**NARRATION:** Finally, write tool descriptions like contracts: one job, clear limits, named inputs, and what comes back. The agent chooses tools by reading them.

---

## 7. Three invented scenarios (10:07 to 11:37)

**ON SCREEN:** Scenario card A: "DEMO Harbour: 900 changes, one user." Synthetic label.

**NARRATION:** Three invented scenarios. A fictional port connected its assistant with one key from an old interface user. Nine hundred changes later, a crane inspection was wrongly cancelled, and nobody could say who'd asked. They moved to per-user tokens.

**ON SCREEN:** Scenario card B: "DEMO FM: 340 duplicates in 12 minutes."

**NARRATION:** A fictional facilities company built an agent that raised follow-up work for open defects. A prompt error made it read its own new work orders as defects. Three hundred and forty duplicates in twelve minutes. Every record was valid. The fix sat outside Maximo: write caps, rate limits and an alert.

**ON SCREEN:** Scenario card C: "DEMO Grid: smaller object structure, safer data flow."

**NARRATION:** A fictional electricity network found customer details in work logs. Instead of stopping, it built a narrow object structure without free text, exposed it read only, and agreed retention with the model provider.

**CHALLENGER:** None of those were Maximo defects.

**ADA:** Exactly. They were design gaps around Maximo. That's where the work is.

---

## 8. Testing and the go-live checklist (11:37 to 13:22)

**ON SCREEN:** Test pack table: "Saved-query count", "No-access site", "Planted instruction", "Asset not found", "Twenty creates a minute", "Destructive without approval", "Revoked key", "Tool description changed".

**NARRATION:** Test it like an integration. A fixed pack, run after every change to Manage, the server, the A I Service or the host's model. Does the count match a saved query? Is a site without access refused? Is a planted instruction ignored? Does a burst of creates hit the rate limit? Is a destructive call blocked without approval? Is a revoked key refused?

**ON SCREEN:** Checklist ticks: "MCP revision and auth confirmed", "Per-user tokens for writes", "Agent security group", "Approved tool list", "Host approval tested", "Network and rate limits", "Secret store and rotation", "Data-flow record", "Logs joined weekly", "Test pack passed", "Write caps and alerts", "Owner per agent".

**NARRATION:** And the go-live checklist. Protocol revision and authentication confirmed on both sides. Per-user tokens for writes. A reviewed agent security group and an approved tool list. Host approval tested. Network, rate limits, secrets and rotation. A data-flow record. Logs joined to Maximo audit every week. Write caps and alerts. And a named owner for every agent.

**CHALLENGER:** We're still on Maximo seven point six point one. What can we do now?

**ADA:** Inventory your integrations and A P I keys, tidy your object structures, catalogue your scripts, and name an A I governance owner. All of it pays back in the upgrade anyway.

---

## 9. Close and end card (13:22 to 14:02)

**ON SCREEN:** Summary slide with three takeaways: "Identity first", "Hints are not controls", "MCP is the plug, not the plan".

**NARRATION:** Identity first. Hints are not controls. And M C P is the plug, not the plan. The full article, with every table and dated source, is on the Sky Tecks website. Next in the series: a governed A I agent pilot at a transport operator, as an invented scenario.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, www.scaitechs.com, pointer to the next video (Scenario: A Governed AI Agent Pilot at a Transport Operator). Disclaimer: "Indicative information only. Examples are synthetic. Features and protocol revisions change often: validate with IBM documentation, the MCP specification and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content." AI presenter notice: "Ada is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples are synthetic; always validate with IBM's documentation and your own testing.

---

## Short (2 to 3 minutes) cut plan

Chapter 1 (quote card and "Bring your own agent"), chapter 2 (host, client, server, tools, and the hint tags), chapter 5 (identity table and the single-key challenger exchange), and the three takeaways from chapter 9. Presenter only in the opening line.

## Reel (40 to 60 seconds) cut plan

Ada on screen throughout: "IBM lets you bring your own agent to Maximo. Here's the catch." Then the DEMO FM card: "Three hundred and forty duplicates in twelve minutes, every record valid." Then "Hints are not controls. Identity first." Close on "M C P is the plug, not the plan." End card with the article link.
