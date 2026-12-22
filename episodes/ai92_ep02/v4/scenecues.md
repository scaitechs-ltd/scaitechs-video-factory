---
title: AI92 Maximo MCP server, scene cues v4.0 (Visual Standard v3, engine v3)
clearance: public
source: rewrite 22 Dec 2026 (narration written fresh; narration.md is generated from this file)
presenter: Ada (AI-generated presenter, CAFM/EAM)
author: Flavio Negri
identity: "motif=keyhole and door frames; title_sequence=door opens onto title; chapter_card=vertical shutter; diagram_style=sequence diagram (lifelines); progress=thin line; accent=#6A4FC8 violet; hero=animated MCP sequence diagram plus seven-zone trust map"
---

# Who Holds the Key? Connecting Your Own AI Agents to Maximo Through the MCP Server

**Series:** Maximo Application Suite 9.2 and AI. **Presenter:** Ada (AI-generated, labelled on screen). **Challenger:** generic viewer-question voice `[CHALLENGER]`.
**Accent:** violet #6A4FC8 (light #9B86E8); data packets coloured by sensitivity: green = codes and numbers, amber = free text, red = personal data. Simulated JSON and screens labelled "Simulated". Fast facts stamped "checked 22 Dec 2026". No episode numbers on screen.

**Visual families (addendum 22 Dec 01:40):** every scene carries `family=drawn|photo|slide`. drawn = new v3 drawn scenes; photo = real photo or B-roll with slow Ken Burns (stock query in `kw`, drawn `fallback` if no licence-safe asset); slide = version-1-style multi-box slides, now animated (boxes enter one by one, highlight moves, boxes slide or scale). Never more than two scenes in a row from one family; presenter and PiP moments sit over real photos.

---

## 0. Hook

[[T01 hook_burst | id=S01 | layout=hook_door | text="A door into Maximo for every AI agent" | broll="Drawn plate: a long corridor of identical doors; one door in the middle glows with the Maximo-blue light; five small agent icons walk towards it" | motion="push-in down the corridor; door swings open at 2.5 s; a key icon spins above it" | beats=0.6;1.6;2.5;3.8 | sfx=whoosh | family=drawn]]
**NARRATION:** IBM just gave every AI agent in your company a door into Maximo.
[[+ step=2 | motion="key icon stops spinning; question mark on the key"]]
The door works. The question is whose key turns the lock.
[[PH photo | id=S02 | pip=Ada | layout=photo_pip_intro | lower_third="Ada, AI-generated presenter, SCAITECHS Academy" | text="AI-generated presenter" | photo="Corridor of closed office doors, one ajar with light spilling out" | kw="office corridor doors light" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 105%; Ada name card and AI label slide in over the photo" | family=photo | fallback="Drawn illustration in episode style: AI-generated presenter"]]
**ADA:** I'm Ada, an AI-generated presenter.
[[TS title_slide | id=S03 | layout=title_door | text="Who holds the key?" | series="Maximo Application Suite 9.2 and AI" | subtitle="The Maximo MCP server, for architects" | motion="title slides out from behind a door frame" | beats=0.5;1.5;2.5 | family=drawn]]
Last time we looked at the assistant inside Maximo.
[[+ step=2 | motion="subtitle reveals"]]
Today it's the other direction: your own agents, from outside, calling Maximo through the MCP server that ships with nine point two.

---

## 1. What you'll get

[[CW chapter_wipe | id=S04 | chapter=1 | part=1 | text="What you'll get" | hold=0.6 | sfx=whoosh | motion="vertical shutter wipe"]]
[[T13 checklist | id=S05 | layout=roadmap_boxes | text="Six stops" | items="MCP in a minute; Inside the Maximo server; Seven zones; Whose identity; Hints aren't controls; Ten risks" | motion="version-1-style boxes slide in one by one; a highlight frame moves box to box as each is named; boxes scale up slightly when lit" | beats=0.8;1.8;2.8;3.8;4.8;5.8 | family=slide]]
**ADA:** Six stops. The protocol in one minute.
[[+ step=2 | motion="stop 2"]]
What's inside IBM's server.
[[+ step=3 | motion="stop 3"]]
The seven zones your data crosses.
[[+ step=4 | motion="stop 4"]]
The identity decision that shapes everything.
[[+ step=5 | motion="stop 5"]]
Why a hint is not a control.
[[+ step=6 | motion="stop 6"]]
And the ten agentic risks, mapped to Maximo.

---

## 2. MCP in a minute

[[CW chapter_wipe | id=S06 | chapter=2 | part=2 | text="MCP in a minute" | hold=0.6 | sfx=whoosh]]
**ADA:** MCP, the Model Context Protocol, is a published standard that lets an AI application talk to outside systems in one common way.
[[PH photo | id=S07a | layout=photo_split | text="One plug, many devices" | photo="Close-up of a single universal cable plugged into a laptop port, neutral desk, no logos" | kw="usb c cable laptop port close up; universal connector" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | family=photo | fallback="Drawn illustration in episode style: One plug, many devices"]]
Its own analogy is a universal port for AI: one plug, many devices.
[[+ step=2 | motion="three device icons connect: Maximo, HR, documents"]]
Your company's AI platform can plug into Maximo, the HR system and the document store the same way.
[[T04 architecture | id=S07b | layout=arch_sequence | text="Host, client, server, tools" | steps="Host (the AI app); Client (inside the host); Server (publishes tools); Tool (name, description, inputs)" | motion="four lifelines draw left to right; labels drop" | beats=0.8;1.8;2.8;3.8 | family=drawn]]
The AI application is the host.
[[+ step=2 | motion="client lifeline"]]
The host runs a client, and each client holds one connection to one server.
[[+ step=3 | motion="server lifeline; tool cards fan out"]]
The server publishes tools: named actions, each with a description and a list of inputs.
[[+ step=4 | motion="model eye icon reads a description; arrow picks a tool"]]
The model picks a tool by reading those descriptions, the way you'd skim a menu. That's worth pausing on. The description is code now. It steers behaviour.
[[T12 code | id=S08 | layout=code_editor | lang=json | text="A tool, as the model sees it" | label="Simulated" | motion="JSON types; 'description' line highlights violet; 'annotations' block highlights amber" | beats=1.0;2.5;4.0 | family=drawn]]
Here's a simulated tool. A name, a description, an input schema,
[[+ step=2 | motion="annotations highlight: readOnlyHint, destructiveHint"]]
and annotations, such as read only or destructive. A host may look at them before it asks you to approve something. Keep the word hint in mind.
[[PH photo | id=P03 | layout=photo_band | text="The protocol keeps moving" | photo="Fibre optic cable bundle with light travelling along it, macro" | kw="fibre optic light macro" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 107%, slow drift" | family=photo | fallback="Drawn illustration in episode style: The protocol keeps moving"]]
**ADA:** And remember that the protocol under all of this is young, and still changing quickly.
[[T14 timeline | id=S09 | layout=timeline_ribbon | text="The protocol moves" | steps="Nov 2025 revision; Jul 2026 revision: stateless; Your server's version?" | motion="ribbon draws; second pin pulses; 'checked 22 Dec 2026' stamp" | beats=1.0;2.0;3.0 | family=drawn]]
The protocol itself is moving. The revision dated the twenty-eighth of July twenty twenty-six made it stateless.
[[+ step=2 | motion="chips: no sessions; version on every request; server discover"]]
No sessions, no start-up handshake, the protocol version carried on every request, and a new discover call.
[[+ step=3 | motion="third pin: question mark"]]
It also deprecated dynamic client registration in favour of client metadata documents.
[[KT kinetic | id=S09b | layout=kt_center | text="Which revision, both sides?" | motion="two version chips slide together; a mismatch spark" | family=drawn]]
So ask two questions: which revision does IBM's server speak in your build, and which does your host speak?
[[+ step=2 | motion="spark grows: 'half-working'"]]
A mismatch shows up as a clean error at best, and as a half-working connection at worst.

---

## 3. Inside the Maximo MCP server

[[CW chapter_wipe | id=S10 | chapter=3 | part=2 | text="Inside the Maximo MCP server" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S11 | layout=photo_full | text="A pod beside Manage" | photo="Rack of servers with one module's status light blinking violet, shallow focus" | kw="server rack blinking light; data centre module close up" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | lower_third="Partner walkthrough, Nov 2026; confirm for your release" | family=photo | fallback="Drawn illustration in episode style: A pod beside Manage"]]
**ADA:** What IBM says is short. External agents and tools can work with Maximo's own agents and tools through the server, using actions like changing status and creating follow-up work.
[[T04 architecture | id=S12 | layout=arch_iso | text="What partners report" | steps="Pod beside Manage on OpenShift; One route, one header; Manage owns the tool list; Server refreshes about every ten minutes" | motion="isometric: Manage block, MCP pod snaps beside it; route arrow; tool list flows from Manage into the pod with a 10-minute clock" | beats=1.0;2.2;3.4;4.6 | family=drawn]]
A partner walkthrough from November fills in the detail. IBM's server is a separate pod, sitting next to Manage on the same OpenShift cluster.
[[+ step=2 | motion="route arrow + header chip"]]
Hosts connect to one route with one header: an API key for integrations, or an access token when the agent acts for different people.
[[+ step=3 | motion="tool list flows from Manage"]]
Manage is the source of truth for the tool list,
[[+ step=4 | motion="clock icon: about 10 min"]]
and the server picks up changes about every ten minutes by default. Restart the pod if you can't wait, and check what's published with the list tools API.
[[KT kinetic | id=S12b | layout=kt_stack | text="Three questions for IBM." | motion="three question marks drop" | family=drawn]]
Then take three questions to IBM for your build.
[[+ step=2 | motion="question 1 card"]]
Which protocol revision does the server support? Which authentication modes are supported in production? And which tool types are documented, rather than reported by partners?
[[T13 checklist | id=S13 | layout=check_cards | text="Five tool types" | items="AI Service models; Object structure operations; Automation scripts; Non-interactive workflows; API routes" | motion="five cards deal out as named" | sfx=tick | family=slide]]
There are five tool types. AI Service models, like data retrieval. Single operations cut from object structures, like change status.
[[+ step=2 | motion="cards 3 to 5 highlight"]]
Automation scripts, non-interactive workflows, and API routes.
[[+ step=3 | motion="script card flips: 'side effects? safe to run twice? owner?'"]]
Scripts deserve a second look. A script that one launch point calls today could be called by an agent tomorrow, with inputs nobody planned for.
[[+ step=4 | motion="checklist on the script card ticks"]]
Before you publish one, write down its side effects, whether it's safe to run twice, and who owns it.
[[KT kinetic | id=S14 | layout=kt_plate | text="Every tool: a REST call." | motion="words stack; REST arrow underlines" | family=drawn]]
Underneath, every tool is a Maximo REST call, so security groups and status rules still apply.
[[T11 pitfall | id=S15 | layout=pitfall_flip | text="Gap: no Monitor or Predict tools in 9.2" | fix="Closest today: condition insights, through Manage" | motion="card shakes; flips" | family=slide]]
And there are gaps. The same partner notes no Monitor or Predict tools in nine point two.
[[T15 challenger | id=S16 | who=[CHALLENGER] | text="So the server decides when to involve Maximo?" | motion="card from the right" | family=drawn]]
**[CHALLENGER]:** So does the server work out when Maximo should be involved?
[[PH photo | id=S17 | pip=Ada | layout=photo_pip | text="MCP is the plug, not the plan" | photo="Network switch with blinking port lights, shallow focus" | kw="network switch port lights close up" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; Ada PiP lower right; overlay builds: orchestration box sits above the server, empty, labelled 'your design'" | beats=1.0;2.0;3.0 | family=photo | fallback="Drawn illustration in episode style: MCP is the plug, not the plan"]]
**ADA:** No. The server publishes tools and runs them. It doesn't decide which agent may call which tool, when, or for whom. That's orchestration, and it's yours to design.

---

## 4. Seven zones

[[CW chapter_wipe | id=S18 | chapter=4 | part=3 | text="Seven zones" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S19 | layout=arch_zones | text="Draw the boundaries first" | steps="User; AI host (holds Maximo credentials); Model provider; Network edge; MCP server; Manage; Other systems" | motion="seven zones draw as nested regions; each boundary line appears as named" | beats=0.8;1.8;2.8;3.8;4.8;5.8 | family=drawn]]
**ADA:** Before anyone draws a single arrow, draw the fences. There are seven zones. First, the user.
[[+ step=2 | motion="host zone, key icon inside"]]
The AI host, which holds the credentials for Maximo.
[[+ step=3 | motion="model provider zone, outside the fence"]]
Then the model provider. It reads prompts and tool results, and it must never be given a Maximo credential.
[[+ step=4 | motion="edge zone: rate-limit gauge"]]
The network edge, where you limit who reaches the server, and how often.
[[+ step=5 | motion="gauge needle drops to a low cap"]]
A sensible starting point is a cap per agent per minute, set well below what a person could do by hand.
[[+ step=6 | motion="MCP server zone, then Manage zone with padlock"]]
The MCP server. Manage itself, the last line of control.
[[+ step=7 | motion="other systems zone"]]
And the other systems the same agent can call.
[[T08 metric | id=S20 | layout=metric_dots | text="What crosses to the model provider" | motion="packets leave Manage: green codes, amber work-log text, red personal data; a counter tallies each colour" | beats=1.0;2.5;4.0 | sfx=tick | family=drawn]]
Most designs forget that third zone. Anything a tool hands back can end up there, inside the next prompt.
[[+ step=2 | motion="red packets highlight"]]
So if work logs contain names, phone numbers or home addresses, those leave too, unless the design stops them.
[[T07 comparison | id=S21 | layout=compare_split | text="Two ways to expose work orders" | cols="Wide object structure; Narrow object structure" | rows="Every field incl. long text / Codes, dates, status only; Personal data can leave / Nothing personal leaves; Easy now / Safe later" | motion="split; right column glows" | beats=1.0;2.5;4.0 | family=slide]]
The cheapest control is upstream. Publish a narrow object structure that simply doesn't carry free text, rather than filtering afterwards.
[[+ step=2 | motion="'Safe later' row"]]
Then put it on paper: each field allowed to leave, the region that processes it, and the number of days it's retained.
[[PH broll | id=S21b | layout=photo_full | text="Composite: read only, by design" | broll="Electricity pylons across fields at sunrise, slow drift" | kw="power lines sunrise fields; electricity pylons drone" | src="Pexels or Pixabay video" | motion="slow drift" | lower_third="Composite example, no real organisation" | family=photo | fallback="Drawn illustration in episode style: Composite: read only, by design"]]
Picture an electricity network that found customer phone numbers in its work logs. It didn't stop the project.
[[+ step=3 | motion="narrow structure icon replaces wide one"]]
Its team published a slim object structure with no free-text fields, made it read only, and agreed how long the model provider could keep anything.
[[+ step=2 | motion="'read only' badge"]]
Its data protection officer signed the data-flow record in a week, because the answer to "what leaves?" fitted on one line.

---

## 5. Whose identity?

[[CW chapter_wipe | id=S22 | chapter=5 | part=4 | text="Whose identity?" | hold=0.6 | sfx=whoosh]]
[[T06 matrix | id=S23 | layout=matrix_ticks | text="Three identity patterns" | cols="Per-user token; Dedicated agent user; Reused integration account" | rows="Change recorded under; Rights; Fit for writes" | motion="grid builds column by column; third column turns red" | beats=1.0;2.5;4.0 | family=slide]]
**ADA:** Next comes the choice everything else depends on. When the agent calls Maximo, who is it, as far as Maximo can tell?
[[+ step=2 | motion="column 1 ticks: the person; their rights; yes"]]
Pass a token for the signed-in person, and Maximo sees that person. Every change in the audit trail carries their own user name.
[[+ step=3 | motion="token chip: 'one person, short-lived'"]]
In practice that's a short-lived token, issued for one person, that the host passes with each call.
[[+ step=4 | motion="column 2 amber; column 3 red"]]
Give the agent a user of its own, and the trail shows the agent, never the human who made the request.
[[+ step=5 | motion="column 3 flashes red"]]
And with a reused integration account, you get broad batch rights, and no idea who asked for what.
[[T15 challenger | id=S24 | who=[CHALLENGER] | text="One API key is so much simpler." | motion="card slides in" | family=drawn]]
**[CHALLENGER]:** But one API key is so much simpler.
[[PH photo | id=S25 | pip=Ada | layout=photo_pip | text="Simple today, audit gap tomorrow" | photo="Security operations room, monitors glowing, people out of focus" | kw="security operations centre monitors" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; Ada PiP lower right; overlay builds: Simple today, audit gap tomorrow" | family=photo | fallback="Drawn illustration in episode style: Simple today, audit gap tomorrow"]]
**ADA:** It is, for read-only use by a narrow group.
[[+ step=2 | motion="'audit gap' text cracks"]]
Once it can write, today's shortcut becomes the hole your auditors find next year.
[[PH broll | id=S26 | layout=photo_band | text="Composite: one key, nine hundred changes" | broll="Container port cranes at dusk, slow pan, no logos" | kw="container port cranes dusk; harbour cranes timelapse" | src="Pexels or Pixabay video" | motion="slow pan" | lower_third="Composite example, no real organisation" | family=photo | fallback="Drawn illustration in episode style: Composite: one key, nine hundred changes"]]
Picture a port that connected its agent with the key of an old interface user.
[[+ step=2 | motion="counter: 900 changes; one crane icon turns red"]]
Nine hundred changes later, a crane inspection was cancelled by mistake, and nobody could say who'd asked.
[[KT kinetic | id=S27 | layout=kt_stack | text="Never more than the person." | motion="words stack; scale icon balances" | family=drawn]]
So anything that writes runs on per-person tokens. And under any pattern, the agent never holds a right the requester lacks.
[[T11 pitfall | id=S28 | layout=pitfall_shake | text="Pitfall: the agent can do what the supervisor can't" | fix="Fix: agent rights are a subset of the person's" | motion="bypass arrow around a padlock shakes; flips" | family=slide]]
An agent that can do more than the supervisor who asked is a side door around your own security model.
[[T13 checklist | id=S29 | layout=check_ring | text="Key hygiene" | items="Secret store, never config files; Rotate on a schedule; Route reachable only from the host; One owner per key" | motion="items tick; ring fills" | sfx=tick | family=slide]]
Store keys in the host's vault, not in a file on someone's laptop.
[[+ step=2 | motion="items 2-4 tick"]]
Rotate them on a schedule. Let only the host's addresses reach the route. And put a name against every key.

---

## 6. Hints aren't controls

[[CW chapter_wipe | id=S30 | chapter=6 | part=5 | text="Hints aren't controls" | hold=0.6 | sfx=whoosh]]
[[KT kinetic | id=S31 | layout=kt_center | text="A hint is a request." | motion="word 'hint' types; 'request' replaces 'control' with a strike-through" | family=drawn]]
**ADA:** Back to that word. Hint.
[[T05 migration_path | id=S32 | layout=lanes | text="Same flag, two meanings" | steps="Maximo read-only hint: no edit, or a reversible edit; MCP read-only hint: no change at all; Host: may auto-run read-only tools" | motion="two lanes draw; a 'change status' tool travels down the Maximo lane marked read-only, then into a host that auto-runs it" | beats=1.0;2.5;4.0;5.0 | family=drawn]]
In Maximo's tool set, the destructive hint is the flag that makes the built-in assistant ask for approval.
[[+ step=2 | motion="Maximo lane label lights"]]
The read-only hint is broader than you'd expect. The partner reports it's ticked for tools that don't edit data, or whose edits are reversible, such as a status change.
[[+ step=3 | motion="MCP lane label lights"]]
The protocol's own meaning of read only is stricter: no change at all.
[[+ step=4 | motion="host auto-runs the status change; red flash"]]
Now connect an external host that runs read-only tools without asking. A status change just went through with no approval.
[[PH photo | id=P04 | layout=photo_band | text="Nobody broke a rule" | photo="Two people's hands at a desk pointing at a printed checklist, faces out of frame" | kw="hands pointing checklist desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 107%, slow drift" | family=photo | fallback="Drawn illustration in episode style: Nobody broke a rule"]]
**ADA:** Nobody broke a rule. Two systems simply used the same words for different things.
[[T12 code_diff | id=S33 | layout=code_swap | lang=json | text="Write descriptions like contracts" | label="Simulated" | motion="vague description on the left strikes through; contract-style description types on the right" | beats=1.0;2.5;4.0 | family=drawn]]
So test what the host actually does with each hint, and write tool descriptions like contracts. One job.
[[+ step=2 | motion="limits line highlights"]]
Clear limits, such as which statuses count as open.
[[+ step=3 | motion="returns line highlights"]]
Named inputs, and what comes back. The model chooses tools by reading them.
[[T06 matrix | id=S33a | layout=matrix_wf | text="Which workflows can become tools?" | cols="Publish as a tool; Keep for people" | rows="Non-interactive: routes, sets values / Yes; Interactive: asks a person to choose / No" | motion="two rows build; second row gets a person icon" | beats=1.0;2.0;3.0 | family=slide]]
The same thinking applies to workflows. Only non-interactive workflows can be published, which is a useful boundary.
[[+ step=2 | motion="person icon pulses on row 2"]]
If a step needs a person's judgement, it stays with a person, and the agent hands over rather than deciding.

---

## 6B. Test it like an integration

[[CW chapter_wipe | id=S33b | chapter=6B | part=5 | text="Test it like an integration" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S33c | layout=photo_band | text="A fixed pack, after every change" | photo="Engineer's hands ticking a printed checklist on a clipboard beside a laptop" | kw="checklist clipboard laptop hands; test checklist pen" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | family=photo | fallback="Drawn illustration in episode style: A fixed pack, after every change"]]
**ADA:** Before Go-Live, treat the connection as an interface, not a chat window.
[[+ step=2 | motion="clipboard ticks appear"]]
Keep a fixed set of tests, and rerun it whenever Manage, the MCP server, the AI Service or the host's model changes.
[[T13 checklist | id=S33d | layout=check_list | text="Seven tests" | items="Count matches a saved query; Site without access refused; Planted instruction ignored; Burst of creates hits the rate limit; Destructive call needs approval; Revoked key refused; Protocol upgrade still connects" | motion="tests tick one by one" | sfx=tick | family=slide]]
Does a count match the saved query? Is a site without access refused? Is a planted instruction ignored?
[[+ step=2 | motion="items 4 to 5 tick"]]
Do fifty quick create requests run into the rate limit? Is a destructive call blocked without approval?
[[+ step=3 | motion="items 6 to 7 tick"]]
Is a revoked key refused cleanly? And after a protocol or host upgrade, does everything still connect?
[[KT kinetic | id=S33e | layout=kt_plate | text="Join the two logs." | motion="two log strips slide together and zip" | family=drawn]]
Then join the two logs every week. The host records each conversation, tool call and approval. Maximo records each change and who made it.
[[T07 comparison | id=S33f | layout=compare_merge | text="Weekly audit join" | cols="Host log; Maximo audit" | rows="Approval at 09:12 / Status change at 09:12; No approval / Status change at 09:40" | motion="rows pair; unmatched row flashes red: 'incident'" | beats=1.0;2.5;3.5 | family=slide]]
Any Maximo change without a matching approval in the host log is an incident, however small it looks.

## 7. Ten risks, mapped to Maximo

[[CW chapter_wipe | id=S34 | chapter=7 | part=6 | text="Ten risks, mapped to Maximo" | hold=0.6 | sfx=whoosh]]
[[T10 risk_heatmap | id=S35 | layout=heatmap_5x5 | text="OWASP agentic top ten, Maximo view" | motion="ten risk dots drop onto a likelihood-impact grid; five largest pulse" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
**ADA:** OWASP published a top ten for agentic applications in December twenty twenty-five. It gives security teams and Maximo teams a shared vocabulary. Five bite hardest here.
[[+ step=2 | motion="dot 'goal hijack' pulses; work log snippet appears in red"]]
Goal hijack: a work log line that tries to redirect the agent.
[[+ step=3 | motion="red snippet expands: 'ignore previous instructions...'"]]
Text inside a record is content, never a command, and your tests should plant some to prove it.
[[+ step=4 | motion="pencil icon over a work log: 'anyone can type here'"]]
Remember that anyone who can type in a work log can now write to the agent's prompt.
[[+ step=5 | motion="dot 'tool misuse'"]]
Tool misuse: an agent that should only look at work ends up closing it. Publish a handful of tools, each with a narrow scope.
[[+ step=6 | motion="dot 'identity and privilege abuse'"]]
Identity and privilege abuse: a single broad key shared by everything. That's the port story again.
[[+ step=7 | motion="dot 'supply chain'"]]
Supply chain: someone connects an unvetted community server next to Maximo, with broad credentials, because a blog post said it was handy.
[[+ step=8 | motion="approved-list badge stamps"]]
Keep an approved server list, and treat a new MCP server like any new integration: reviewed, owned, and logged.
[[T09 chart | id=S36 | layout=chart_counter | text="Cascading failure: twelve minutes" | motion="line chart of new work orders per minute spikes to 340; a cap line at 10 per conversation slices the spike" | illustrative=true | beats=1.0;2.5;4.0 | family=drawn]]
And cascading failures. Picture a facilities company whose agent raised follow-up work for open defects, then read its own new work orders as defects.
[[+ step=2 | motion="counter hits 340"]]
Twelve minutes later there were three hundred and forty duplicate work orders, every one of them valid.
[[+ step=3 | motion="cap line drops"]]
The fix sat outside Maximo: a write cap per conversation, a rate limit at the edge, and an alert.
[[PH photo | id=S37 | layout=photo_frame | text="Rogue agents" | photo="Empty office desk with a laptop left open and a badge on the keyboard, evening" | kw="empty desk laptop evening; abandoned workstation" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%" | family=photo | fallback="Drawn illustration in episode style: Rogue agents"]]
Two more from the list. Rogue agents: an agent that keeps running after its owner has left.
[[+ step=2 | motion="inventory card overlays: agent, key, owner, review date"]]
Keep an inventory of agents and keys, each with an owner, reviewed every quarter.
[[KT kinetic | id=S38 | layout=kt_block | text="Over-trust is a risk too." | motion="words punch" | family=drawn]]
And human-agent trust exploitation: people approving whatever the agent proposes, because it's usually right.
[[T08 metric | id=S38b | layout=metric_cards | text="Approval time per draft" | motion="counter drops from 40 s to 3 s over two weeks; amber warning chip 'review or reflex?'" | illustrative=true | beats=1.0;2.5 | sfx=tick | family=drawn]]
Watch the time people take per approval. When it falls from forty seconds to three, they've stopped reviewing.
[[+ step=2 | motion="warning chip pulses"]]
That's a design signal, and the next video shows how one team fixed it.
[[PH photo | id=P05 | layout=photo_band | text="Start before the upgrade" | photo="Old server cabinet in a small comms room, cables neat, no logos" | kw="comms room server cabinet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 107%, slow drift" | family=photo | fallback="Drawn illustration in episode style: Start before the upgrade"]]
**ADA:** Most estates watching this are still on seven point six, which raises the obvious question.
[[T15 challenger | id=S39 | who=[CHALLENGER] | text="We're still on seven point six. What now?" | motion="card from the right" | family=drawn]]
**[CHALLENGER]:** We're still on Maximo seven point six. What can we do now?
[[PH photo | id=S40 | pip=Ada | layout=photo_pip | text="It all pays back in the upgrade" | photo="Data centre aisle with blue light, slow dolly" | kw="server racks blue light data centre" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; Ada PiP lower right; overlay builds: four task cards: inventory keys; tidy object structures; catalogue scripts; name an owner" | beats=1.0;2.0;3.0;4.0 | family=photo | fallback="Drawn illustration in episode style: It all pays back in the upgrade"]]
**ADA:** Plenty. Inventory your integrations and API keys.
[[+ step=2 | motion="card 2"]]
Tidy your object structures.
[[+ step=3 | motion="card 3"]]
Catalogue your automation scripts, with side effects and owners, because any of them could become a tool.
[[+ step=4 | motion="card 4"]]
And appoint one owner for AI governance. Every one of those jobs helps the upgrade, whatever you decide about agents.

---

## 8. Recap and next

[[CW chapter_wipe | id=S41 | chapter=8 | part=7 | text="Recap" | hold=0.6 | sfx=whoosh]]
[[T13 checklist | id=S42 | layout=recap_cards | text="Three keys" | items="Identity first; Hints are not controls; MCP is the plug, not the plan" | motion="three key-shaped cards turn in locks as named" | sfx=tick | family=slide]]
**ADA:** Three things to keep. Identity first: per-user tokens for anything that writes.
[[+ step=2 | motion="key 2 turns"]]
Hints are not controls: test what your host really does with them.
[[+ step=3 | motion="key 3 turns"]]
And the protocol only connects things; it doesn't decide anything. Orchestration, governance and testing remain your design, and they're where most of the project's effort belongs.
[[T02 presenter | id=S43 | slot=[ADA ON SCREEN] | layout=presenter_teaser | text="Next: sixteen weeks, six tools, thirty tests" | motion="teaser tile: depot at dawn, a stage-gate ladder" | family=drawn]]
Next, we take all of this into a depot at six in the morning.
[[+ step=2 | motion="teaser tile: '16 weeks, 6 tools, 30 tests'"]]
A governed pilot, sixteen weeks, six tools, thirty tests, and the three things that went wrong in rehearsal.
[[+ step=3 | motion="website card"]]
The guide for this video, with the trust map and the checklist, is on the Sky Tecks website.

[[EC end_card | id=S44 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com" | pointers="Next: a governed agent pilot; Guide on scaitechs.com" | disclaimer="General information only. Composite examples, no real organisation. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. Validate with IBM documentation for your release." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | motion="end card staggers in" | family=drawn]]
**NARRATION:** Thanks for watching. Always validate with IBM's documentation for your release, and with your own testing.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S08:
    code: |
      {
        "name": "wo_change_status",
        "description": "Change the status of ONE work order the user can see. Allowed target statuses: INPRG, WSCH. Never APPR, COMP or CLOSE.",
        "inputSchema": {"type": "object", "properties": {"wonum": {"type": "string"}, "siteid": {"type": "string"}, "status": {"enum": ["INPRG", "WSCH"]}}, "required": ["wonum", "siteid", "status"]},
        "annotations": {"readOnlyHint": false, "destructiveHint": false}
      }
    label: "Simulated; not the names IBM's server exposes"
  S09:
    pins: [{label: "2025-11-25 revision"}, {label: "2026-07-28 revision: stateless, server/discover, DCR deprecated"}, {label: "Maximo server: confirm"}]
  S20:
    counters: [{label: "codes and numbers", colour: green}, {label: "work-log free text", colour: amber}, {label: "personal data", colour: red}]
  S23:
    columns: ["Per-user token", "Dedicated agent user", "Reused integration account"]
    rows:
      - {row: "Change recorded under", a: "The person", b: "The agent", c: "Interface user"}
      - {row: "Rights", a: "The person's", b: "Designed for the agent", c: "Broad batch rights"}
      - {row: "Fit for writes", a: "Yes", b: "With care", c: "No"}
  S33:
    before: '"description": "Updates work orders."'
    after: '"description": "Set ONE work order the user can see to INPRG or WSCH. Open means WAPPR, APPR, WSCH, INPRG. Returns wonum, old and new status."'
  S35:
    risks: ["Agent goal hijack", "Tool misuse", "Identity and privilege abuse", "Agentic supply chain", "Unexpected code execution", "Memory and context poisoning", "Insecure inter-agent communication", "Cascading failures", "Human-agent trust exploitation", "Rogue agents"]
    highlight: [1, 2, 3, 4, 8]
  S36:
    series: [{name: "new work orders per minute", values: [2, 3, 40, 55, 48, 52, 47, 38, 30, 15, 8, 2]}]
    cap: 10
    illustrative: true
```
