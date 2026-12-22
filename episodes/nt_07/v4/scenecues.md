---
title: NT_07 scene cues v4.0 (Visual Standard v3 engine, rewrite of 22 Dec 2026)
clearance: public
source: narration.md in this folder (narration below is identical, word for word)
author: Flavio Negri
presenter: Ada (AI-generated presenter, labelled as AI on screen)
method: "Written from the compact source with tools/build.py; est times at 150 wpm; checked with the pre-gate in this folder's review.md. Engine gate tools/gate_v3.py runs only after narration is recorded and rendered."
---

# Workflow Design in Maximo 7.6 and Maximo Application Suite 9: Find the Node That Holds Everything Up

**Series:** Workflows and Automation. No episode numbers on screen. **Presenter:** Ada (AI-generated, labelled on screen; no face). **Challenger:** placeholder voice `[CHALLENGER]`, name not approved.
**Accent colour:** Maximo blue #1F5FBF, stuck-record amber #F2A900. **Episode identity (must differ from siblings):** "stopwatch + workflow graph; hero diagram = the approval graph where a pile of records grows at one node, then drains". **Opening:** "cold open on one number: a drawn stopwatch counts up to 6 d 12 h over the approval graph; a second beat states the fix"
**Structure (own to this episode, see ../VARIETY.md):** opening type Number reveal; hero visual: the thirteen-node approval graph where a pile of records grows at one node, then drains; chapter card: stopwatch lap card: the chapter number drops in as a lap split, hand ticks once; intro title, presenter, kinetic 'N stops', roadmap; chapter openers AAPPPAP (P photo, K kinetic then photo, Q presenter PiP over photo, A presenter then photo), close: hero diagram reprise as the recap, then PiP with the article, then end card.
**Format:** 16:9 master 1920x1080, long format. Product names in full; DB2, ORACLE, SQL SERVER in capitals on screen; Microsoft product names as Microsoft writes them ("SQL Server Reporting Services": open house-style decision).

## How to read this file

- Same conventions as MAS92_Ep00_SceneCues_v3.1: cues in `[[...]]` on their own line, stripped before TTS; a scene lasts until the next scene cue; `[[+ ...]]` is a build step aligned to the next word; data payloads in the YAML block at the end, keyed by scene id.
- Asset policy: Pexels, Pixabay or Unsplash only, logged in assets/manifest.csv; no logos, no recognisable people, no real client sites, no AI images imitating product screens. Simulated product screens are drawn by the engine and labelled "Simulated screen". Every scenario number carries the tag "Synthetic example".
- Every scene carries `family=drawn|photo|slide` (addendum 22 Dec 01:40): drawn = new v3 engine scenes; photo = real stock photo or B-roll with slow Ken Burns, with a `stock` search query and a drawn `fallback`; slide = version-1-style multi-box slide, animated (boxes enter one by one, highlight moves, boxes slide or scale). Never more than two scenes in a row from one family; chapter wipes are furniture and not counted.
- `est` is an estimate at 150 words a minute; the engine re-times every scene against the recorded narration.

## Notes for the illustrator and the render

- Hero diagram (unique to this episode): the approval graph with a growing pile of record cards at one node, draining after the fix (hook, waiting-time chart, heat map and after-counters reuse it).
- Simulated screens only (Workflow Designer canvas drawn by the engine, labelled "Simulated screen"). No IBM logos.
- The MCP scenes carry a source chip: "Partner write-up, 6 Nov 2026; checked 22 Dec 2026".
- The nine-node status workflow (S12) and the "parts received" wait node (S32) are synthetic or composite examples and are labelled as such.

---

## 0. Hook

[[T01 hook_burst | id=S01 | family=drawn | text="Six and a half days. One node." | broll="Drawn v3 plate (no stock): a workflow graph on a dark canvas, one node pulsing amber while small record cards stack up beside it; a stopwatch in the corner runs to 6 d 12 h" | kw="stopwatch close up; queue of papers" | motion="drawn plate push-in from frame 1; words punch in" | beats=0.8;1.8;2.8;3.8 | sfx=whoosh | opening_style="number reveal: one huge counter (6 d 12 h) fills the frame, then shrinks into the node where records pile up" | est="0:00.0-0:06.4 (6 s)"]]
**ADA:** Six and a half days. That's how long a work order waited for approval, on average.
[[KT kinetic | id=S02 | family=slide | text="Two nodes. One afternoon." | motion="v1 slide: two node boxes and a clock face enter one by one; accent underline draws" | sfx=tick | est="0:06.4-0:09.6 (3 s)"]]
The fix took two nodes and one afternoon.
[[TS title_slide | id=S03 | family=drawn | text="Find the node that holds everything up" | motion="title elements slide in staggered 0.1 s" | beats=1.0;2.0 | series="Workflows and Automation" | subtitle="Workflow design in Maximo 7.6 and Maximo Application Suite 9" | est="0:09.6-0:17.2 (8 s)"]]
Today, how to find that node in your own Maximo, and how to design workflows that never grow one.

---

## 0B. What you'll get

[[T02 presenter | id=S04 | family=drawn | slot=[ADA ON SCREEN] | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | text="Ada, AI-generated presenter" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | est="0:17.2-0:19.2 (2 s)"]]
**ADA:** I'm Ada, an AI-generated presenter.
[[KT kinetic | id=S05 | family=slide | text="We'll go in five stops." | motion="the number punches in, then breaks into its stops as small chips" | sfx=tick | est="0:19.2-0:21.2 (2 s)"]]
We'll go in five stops.
[[T14 timeline | id=S06 | family=drawn | layout="the approval graph itself: five nodes light in route order" | text="Five stops" | steps="Is it a decision?; Design the approval; Roles and time; Measure the live flow; Maximo Application Suite 9 and agents" | motion="roadmap as the approval graph itself: five nodes light in route order" | beats=0.5;1.5;2.5;3.5;4.5 | est="0:21.2-0:46.4 (25 s)"]]
First, a test that removes workflows you don't need, before you draw anything. Then we'll design a cost approval from scratch. Then roles and time limits, where most records get lost, and the story of one lost record. Then four read-only queries that measure a live workflow. And last, what Maximo Application Suite nine changes, including AI agents that can now start a workflow.

---

## 1. Is it really a decision?

[[CW chapter_wipe | id=S07 | chapter=1 | text="Is it really a decision?" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: stopwatch lap card: the chapter number drops in as a lap split, hand ticks once; chapter bar updates"]]
[[T02 presenter | id=S08 | family=drawn | slot=[ADA ON SCREEN] | text="Does a person decide?" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | layout_hint="presenter opens the chapter to camera; chapter question as a side caption" | est="0:47.0-0:51.4 (4 s)"]]
**ADA:** Every workflow should pass one test before anyone opens the designer.
[[PH photo | id=S09 | family=photo | text="Does a person decide?" | photo="Full-bleed: an engineer's hand hovering over a tablet with two abstract buttons, approve and reject" | kw="hand tablet decision; approve button" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; question mark draws over the tablet" | beats=1.5;3.5 | stock="hand tablet decision" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="0:51.4-0:55.0 (4 s)"]]
Does a person have to make a decision here?
[[T04 architecture | id=S10 | family=drawn | text="Where does this rule belong?" | motion="sorter: four cards fly into four lanes as named (escalation, automation script, integration, workflow)" | beats=1.0;2.5;4.0;5.5 | est="0:55.0-1:21.0 (26 s)"]]
[[+ step=2 | text="Close old work orders: escalation"]]
If not, it belongs somewhere else. Closing completed work orders every night is an escalation.
[[+ step=3 | text="Copy a field: automation script"]]
Copying a value from the asset to the work order is an automation script.
[[+ step=4 | text="Send to finance: integration"]]
Sending an approved purchase order to finance is integration, with its own retries and error queue.
[[+ step=5 | text="Approve, reject, sign off: workflow"]]
Workflow is for approve, reject and sign off, where the order matters and the audit trail must show who decided.
[[KT kinetic | id=S11 | family=drawn | text="Workflow is for decisions." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="1:21.0-1:23.4 (2 s)"]]
Workflow is for decisions. Nothing else.
[[T10 pitfall | id=S12 | family=slide | tag="Synthetic example" | text="The status-change workflow" | motion="card shows a 9-node workflow whose only job is to set status COMP; card shakes, flips to one escalation line" | beats=1.5;3.5 | est="1:23.4-1:39.8 (16 s)"]]
Take a synthetic example: nine nodes whose only job was to set a status. No person ever chose anything. One escalation replaced the lot, and the inbox lost four hundred items a month that nobody had ever opened.
[[T12 code | id=S13 | family=slide | text="Which processes actually run?" | motion="query types; result grid lists processes with instance counts; three rows with zero go grey" | beats=1.0;2.0;3.0;4.0 | label="Illustrative, read-only, confirm for your release" | lang="sql" | est="1:39.8-1:58.2 (18 s)"]]
If you inherit a system, sort it before you redesign it. Count workflow instances per process over the last twelve months. Processes that never started are candidates to retire. Processes that start thousands of times but never route to a person are candidates to become escalations.
[[T15 challenger | id=S14 | family=drawn | who=[CHALLENGER] | text="Isn't workflow safer than a script, though?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="1:58.2-2:03.4 (5 s)"]]
**[CHALLENGER]:** Isn't workflow safer than a script, though? At least you can see it.
[[T03 pip | id=S15 | family=slide | pip=Ada | text="Visible is not the same as safe" | main="two panels: a workflow canvas with 9 nodes, an escalation record with one condition; an eye icon on both" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="2:03.4-2:17.0 (14 s)"]]
**ADA:** You can see an escalation too. It has a condition, a schedule and an action, all on one screen. What isn't safe is a workflow that waits for a person who will never come.

---

## 2. Design the approval from the status model

[[CW chapter_wipe | id=S16 | chapter=2 | text="Design the approval from the status model" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: stopwatch lap card: the chapter number drops in as a lap split, hand ticks once; chapter bar updates"]]
[[T02 presenter | id=S17 | family=drawn | slot=[ADA ON SCREEN] | text="Start with statuses, not people" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | layout_hint="presenter opens the chapter to camera; chapter question as a side caption" | est="2:17.6-2:19.2 (2 s)"]]
**ADA:** Here's a synthetic requirement.
[[PH photo | id=S18 | family=photo | text="Start with statuses, not people" | photo="Full-bleed: whiteboard with hand-drawn boxes and arrows, out-of-focus office behind, no faces" | kw="whiteboard process diagram; flowchart sketch" | src="Pexels or Pixabay" | motion="Ken Burns pan left to right" | beats=1.5;3.5 | stock="whiteboard process diagram" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="2:19.2-2:33.2 (14 s)"]]
Work orders above five thousand pounds need a supervisor. Above twenty-five thousand, a cost-centre manager as well. Emergencies go straight through and are reviewed the next day. Rejections go back to planning with a reason.
[[T05 migration_path | id=S19 | family=drawn | text="Status model first" | steps="WAPPR; Supervisor approves; Manager approves; APPR; INPRG" | motion="status chips draw on a line; two approval gates drop between WAPPR and APPR; an emergency bypass arc draws above" | beats=1.0;2.0;3.0;4.0 | est="2:33.2-2:50.0 (17 s)"]]
Don't start with the org chart. Start with the status model. Which statuses exist, and who may move a record between them? The workflow only enforces that model, so if the status model is wrong, no amount of nodes will fix it.
[[KT kinetic | id=S20 | family=drawn | text="Thresholds live in data." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="2:50.0-2:54.0 (4 s)"]]
And the thresholds live in data, not in the nodes.
[[T07 comparison | id=S21 | family=slide | text="Thirty nodes against thirteen" | motion="left: messy 30-node canvas with crossing lines; right: clean 13-node canvas; lines collapse into place" | beats=1.0;2.5;4.0 | est="2:54.0-3:06.0 (12 s)"]]
The first draft we see on most projects has thirty nodes: one condition per site, and a copy of the same approval for each department. The clean version has thirteen.
[[T04 architecture | id=S22 | family=drawn | text="The thirteen nodes" | motion="nodes draw in route order: start, emergency check, threshold check, supervisor task, second threshold, manager task, reject interactions, stops; approve action sits on the positive lines; positive lines solid, negative dashed red" | beats=1.0;2.0;3.0;4.0;5.0 | est="3:06.0-3:46.4 (40 s)"]]
Walk it from the start. A condition asks: is it an emergency? If yes, approve and flag it for next-day review. If not, a second condition compares the estimated cost with the supervisor limit. Below it, approve. Above it, a task node asks the supervisor one question: approve or reject. Then a third condition checks the manager limit, and a second task asks the manager. Every positive line carries the action that sets the status, so nobody changes it by hand afterwards. Every negative line goes through one interaction that captures the rejection reason, then sends the record back to planning.
[[T12 code | id=S23 | family=slide | text="One condition, read from data" | motion="condition node expands into an editor; the limit lookup highlights" | beats=1.0;2.5 | label="Illustrative, confirm for your release" | lang="sql" | est="3:46.4-3:59.6 (13 s)"]]
The threshold condition never says five thousand. It reads the limit from a small table or domain that finance owns, so next year's change is a data change, not a new workflow revision.
[[T08 metric | id=S24 | family=drawn | text="Synthetic example: one approval, before and after" | motion="two counters roll: nodes 30 to 13, revisions per year 6 to 1" | beats=1.0;2.0;3.0 | tag="Synthetic example" | est="3:59.6-4:08.4 (9 s)"]]
In this synthetic example, the redesign cut the process from thirty nodes to thirteen, and from six revisions a year to one.

---

## 3. Roles, fallbacks and time limits

[[CW chapter_wipe | id=S25 | chapter=3 | text="Roles, fallbacks and time limits" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: stopwatch lap card: the chapter number drops in as a lap split, hand ticks once; chapter bar updates"]]
[[PH photo | id=S26 | family=photo | text="The record nobody can see" | photo="Full-bleed: an empty office chair beside a desk with a closed laptop and a coat hook, late light" | kw="empty office chair; empty desk evening" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%; a small amber record card fades in on the empty chair" | beats=1.5;3.5 | stock="empty office chair" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="4:09.0-4:23.8 (15 s)"]]
**ADA:** Now the most common way a record disappears. A task node assigns to a role. The role resolves to a person. That person has left, or is on leave, or the group behind the role is empty.
[[KT kinetic | id=S27 | family=drawn | text="Nobody complains. Nobody can." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="4:23.8-4:29.4 (6 s)"]]
The record waits where no approver is looking. Nobody complains, because nobody can see it.
[[T04 architecture | id=S28 | family=drawn | text="Role, fallback, escalation" | motion="role block resolves to a person; person greys out; fallback block lights; escalation clock attaches to the assignment" | beats=1.0;2.0;3.0;4.5 | est="4:29.4-4:59.0 (30 s)"]]
So assign to roles, never to named people. A role can resolve from a field on the record, such as the supervisor, from a person group, or from a short script. Whichever you use, design the fallback: if the role finds nobody, route to a named deputy role, never to nothing. Then attach a time limit to every assignment. A reminder before the deadline, a wider message at the deadline, and reassignment after it.
[[T12 code | id=S29 | family=slide | text="Assignment description with substitution" | motion="generic text 'Please approve' strikes through; the substituted description types in" | beats=1.0;2.5 | label="Illustrative" | lang="text" | est="4:59.0-5:15.4 (16 s)"]]
One small change that users notice straight away: write the assignment description with substitution variables. Not "please approve", but the work order number, the location and the cost. People act faster on an inbox item they can read without opening it.
[[T15 challenger | id=S30 | family=drawn | who=[CHALLENGER] | text="Can a wait node hold records forever?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="5:15.4-5:18.6 (3 s)"]]
**[CHALLENGER]:** And wait nodes? Can they hold records forever?
[[KT kinetic | id=S31 | family=drawn | text="Every wait needs an exit." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="5:18.6-5:24.6 (6 s)"]]
**ADA:** They can, and they do. Every wait node needs an exit and a time limit.
[[T10 pitfall | id=S32 | family=slide | tag="Synthetic example" | text="The quiet storage area" | motion="wait node card shows 58 records aged over 90 days; card shakes, flips to 'timeout path to planning, 14 days'" | beats=1.5;3.5 | est="5:24.6-5:39.0 (14 s)"]]
Otherwise it becomes a quiet storage area. In one composite example, a wait node for "parts received" held fifty-eight records older than three months, because the parts were cancelled and the event it waited for never happened.
[[T13 checklist | id=S33 | family=slide | text="Planned absence: the delegate" | items="People record: workflow delegate; From and to dates; Role fallback still needed; Monthly check before leave" | motion="items tick on the spoken word; progress ring fills" | beats=1.0;2.0;3.0;4.0 | sfx=tick | est="5:39.0-6:18.6 (40 s)"]]
[[+ step=2 | text="Delegate and dates"]]
[[+ step=3 | text="Fallback still needed"]]
One built-in feature helps with planned absence, and few teams use it. In the People application, each person's workflow settings include a delegate, with a from date and a to date. Someone going on leave names a deputy for those dates, and new assignments go to the deputy instead. It doesn't replace the role fallback, because it only works if someone remembers to set it before the holiday. So use both. The fallback catches the empty group. The delegate covers planned leave. And once a month, check that every approver booked on leave next month has a delegate set.

---

## 4. Follow one work order

[[CW chapter_wipe | id=S34 | chapter=4 | text="Follow one work order" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: stopwatch lap card: the chapter number drops in as a lap split, hand ticks once; chapter bar updates"]]
[[PH photo | id=S35 | family=photo | text="Synthetic example: one work order" | photo="Full-bleed: a single paper work order pinned to a cork board, slight breeze, numbers unreadable" | kw="paper on cork board; pinned document" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 108%; a 'Synthetic example' tag slides in" | beats=1.5;3.5 | stock="paper on cork board" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="6:19.2-6:29.6 (10 s)"]]
**ADA:** Before we measure anything, let's follow one record through a wait like that, because the numbers only make sense once you've seen the story.
[[T14 timeline | id=S36 | family=drawn | text="One record, day by day" | steps="Mon 09:10 raised, 7,800; Mon 09:11 routed to supervisor role; Mon 09:11 role resolves to one person, on leave; Wed planner phones round; Thu work starts on a paper permit; Next Mon bulk approval, about 7 days" | motion="line draws left to right; each milestone pops with a clock stamp; the last one flashes red" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | est="6:29.6-6:52.0 (22 s)"]]
A planner raises a work order on a Monday morning for seven thousand eight hundred pounds. A minute later, the condition routes it to the supervisor role. The role resolves to a person group with one active member, who's on leave for three weeks. The reminder email lands in that person's inbox, so nobody reads it.
[[KT kinetic | id=S37 | family=drawn | text="The system saw nothing wrong." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="6:52.0-6:55.6 (4 s)"]]
From the system's point of view, nothing is wrong.
[[T07 comparison | id=S38 | family=slide | text="What the system saw, what the site saw" | motion="left: a calm status WAPPR with a green tick; right: a phone ringing, a paper permit, an engineer on site; the gap between them flashes amber" | beats=1.0;2.5;4.0 | est="6:55.6-7:13.2 (18 s)"]]
On Wednesday the planner starts phoning round. On Thursday the job goes ahead on a paper permit, because the plant can't wait. The record is still waiting for approval. The next Monday, someone with authority approves a whole batch at once, without reading them.
[[T10 pitfall | id=S39 | family=slide | text="The audit trail now lies" | motion="card shows approval date after the work date; card shakes, flips to 'approval before work, or a recorded emergency route'" | beats=1.5;3.5 | est="7:13.2-7:31.2 (18 s)"]]
And now the audit trail says the work was approved after it was done. That's the real cost of a stuck node: not the delay, but a record that tells the wrong story. The fix is in the design, so let's measure where it happens.

---

## 5. Measure the live workflow

[[CW chapter_wipe | id=S40 | chapter=5 | text="Measure the live workflow" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: stopwatch lap card: the chapter number drops in as a lap split, hand ticks once; chapter bar updates"]]
[[PH photo | id=S41 | family=photo | text="Numbers, not opinions" | photo="Full-bleed: a laptop on a desk showing an abstract table of numbers, cup of coffee, no brand" | kw="laptop data table; analyst desk" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.5;3.5 | stock="laptop data table" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="7:31.8-7:41.4 (10 s)"]]
**ADA:** Optimisation starts with numbers. Four read-only queries tell you most of what you need, and you can run them today on a reporting copy.
[[T12 code | id=S42 | family=slide | text="Active assignments by node and age (DB2)" | motion="query types in; result grid appears; one row flashes amber" | beats=1.0;2.5;4.0 | label="Illustrative, read-only, confirm for your release" | lang="sql" | est="7:41.4-7:55.4 (14 s)"]]
First, active assignments per node, with their age. Join the assignment table to the node table, keep only active assignments, and group by process and node title. One node usually holds most of the backlog.
[[T09 chart | id=S43 | family=drawn | text="Synthetic example: where the waiting time goes" | motion="horizontal bars grow per node; supervisor approval bar grows to 74 percent and turns amber" | beats=1.0;2.0;3.0 | illustrative=true | tag="Synthetic example" | est="7:55.4-8:01.8 (6 s)"]]
In our synthetic example, the supervisor approval node held almost three quarters of all waiting time.
[[T13 checklist | id=S44 | family=slide | text="Three more queries" | items="Active instances with no active assignment; Assignments held by inactive people; Oldest assignment per role" | motion="items tick on the spoken word; progress ring fills" | beats=1.0;2.0;3.0 | sfx=tick | est="8:01.8-8:24.2 (22 s)"]]
Second, instances that are active but have no active assignment. They're sitting in a wait node, or were orphaned by a failed action. Third, assignments held by people who are no longer active. Every row is a record nobody will ever approve. Fourth, the oldest assignment per role, which tells you who to talk to first.
[[T11 risk_heatmap | id=S45 | family=drawn | text="Assignment age by role" | motion="heat map of roles by age band fills; one role glows red in the over-five-days band" | beats=1.0;2.0;3.0 | illustrative=true | tag="Synthetic example" | est="8:24.2-8:39.4 (15 s)"]]
Put the results on a simple heat map of role against age. The cause in our example was plain. The supervisor role resolved to a person group with one active member, who was on leave for three weeks.
[[T08 metric | id=S46 | family=drawn | text="Synthetic example: after two changes" | motion="counter rolls from 6.5 days to 1.2 days; second counter from 212 to 0 stranded records" | beats=1.0;2.5 | tag="Synthetic example" | est="8:39.4-8:57.0 (18 s)"]]
Two changes fixed it: a fallback to the deputy, and a forty-eight hour escalation on that node. The average wait fell from six and a half days to just over one day, and two hundred and twelve stranded records came back into real inboxes.
[[KT kinetic | id=S47 | family=photo | text="Then measure again." | kw="laptop data table; analyst desk" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="laptop data table" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="8:57.0-8:59.8 (3 s)"]]
Run the same queries a month later.
[[T03 pip | id=S48 | family=drawn | pip=Ada | text="Keep the evidence" | main="two result grids side by side, 'before' and 'after', dated" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="8:59.8-9:08.2 (8 s)"]]
Keep both result sets with their dates, so you can prove the change worked and show it at the next review.

---

## 6. Changing a workflow that is live

[[CW chapter_wipe | id=S49 | chapter=6 | text="Changing a workflow that is live" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: stopwatch lap card: the chapter number drops in as a lap split, hand ticks once; chapter bar updates"]]
[[T02 presenter | id=S50 | family=drawn | slot=[ADA ON SCREEN] | text="Records in flight" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | layout_hint="presenter opens the chapter to camera; chapter question as a side caption" | est="9:08.8-9:13.6 (5 s)"]]
**ADA:** Changing a live workflow has one rule everyone learns the hard way.
[[PH photo | id=S51 | family=photo | text="Records in flight" | photo="Full-bleed: aircraft light trails over a night city, long exposure, no logos" | kw="airplane light trails night; long exposure flight paths" | src="Pexels or Pixabay" | motion="slow push-in" | beats=1.5;3.5 | stock="airplane light trails night" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="9:13.6-9:18.0 (4 s)"]]
Records already in flight stay on the revision they started on.
[[T04 architecture | id=S52 | family=drawn | text="Two revisions, one estate" | motion="revision 3 block holds 140 active records; revision 4 activates; new records flow into 4 while 140 stay on 3 and drain" | beats=1.0;2.0;3.0;4.0 | est="9:18.0-9:44.4 (26 s)"]]
When you activate a new revision, new records take the new path, and the old ones finish on the old one. So before activation, count active instances per revision. After activation, count again, and keep counting until the old revision is empty. Test the new revision on a recent copy of production with real cases: an emergency, a reject, and a cost exactly on the threshold.
[[T15 challenger | id=S53 | family=drawn | who=[CHALLENGER] | text="Can't we just stop the old ones and restart them?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="9:44.4-9:48.4 (4 s)"]]
**[CHALLENGER]:** Can't we just stop the old ones and restart them?
[[KT kinetic | id=S54 | family=photo | text="Stopping loses the place." | kw="airplane light trails night; long exposure flight paths" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="airplane light trails night" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="9:48.4-9:53.6 (5 s)"]]
**ADA:** You can, but stopping an instance loses the place each record had reached.
[[T03 pip | id=S55 | family=drawn | pip=Ada | text="Stop only an agreed list" | main="a short list of 12 work orders with reasons, signed by the process owner" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="9:53.6-10:02.8 (9 s)"]]
Do it only for a short list agreed with the process owner, and record why each one was stopped. An auditor will ask.

---

## 7. Maximo Application Suite 9 and AI agents

[[CW chapter_wipe | id=S56 | chapter=7 | text="Maximo Application Suite 9 and AI agents" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: stopwatch lap card: the chapter number drops in as a lap split, hand ticks once; chapter bar updates"]]
[[PH photo | id=S57 | family=photo | text="Same engine, new platform" | photo="Full-bleed: modern server room, glowing blue racks, no logos" | kw="data centre modern; server racks blue" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.5;3.5 | stock="data centre modern" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="10:03.4-10:20.2 (17 s)"]]
**ADA:** Moving to Maximo Application Suite nine doesn't change the workflow engine. Processes, roles, actions and escalations come across with the database, and the designer has run in the browser without a Java applet since Maximo seven point six point zero point six.
[[T05 migration_path | id=S58 | family=drawn | text="What changes around the engine" | steps="Maximo 7.6 with custom Java; Automation scripts; Maximo Application Suite 9 image" | motion="Java class blocks travel along the path and turn into script blocks before the last stage" | beats=1.0;2.0;3.0;4.0 | est="10:20.2-10:37.0 (17 s)"]]
What changes is the platform. Custom Java classes used in roles, actions or conditions must be built into the application image. Most of them are a dozen lines of logic, so rewrite them as automation scripts before the upgrade, not during it.
[[KT kinetic | id=S59 | family=photo | text="Agents can start workflows now." | kw="data centre modern; server racks blue" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="data centre modern" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="10:37.0-10:40.2 (3 s)"]]
And in nine point two there's something new.
[[T04 architecture | id=S60 | family=drawn | text="Workflow as an agent tool" | motion="agent block calls the MCP server; server lists tools; a non-interactive workflow tool lights green; an approval workflow stays grey with a person icon" | beats=1.0;2.0;3.0;4.5 | est="10:40.2-10:59.8 (20 s)"]]
The new MCP server lets you publish tools that an AI agent can call, and one tool type runs a non-interactive workflow against a record. That's useful for routing, classification or a status change. An approval, by design, needs a person, so it stays out of the tool list.
[[T10 pitfall | id=S61 | family=slide | text="The flag is only a hint" | motion="card reads 'Destructive hint: on'; card shakes; flips to 'Approval enforced by the client, not by Maximo'" | beats=1.5;3.5 | est="10:59.8-11:19.4 (20 s)"]]
One caution from the partner write-ups. The destructive hint flag asks the agent's client to confirm before it acts, but the enforcement sits with the client, not with Maximo. So give every agent its own user, its own key and its own security group, and keep approvals with people.
[[T13 checklist | id=S62 | family=drawn | text="Before an agent touches a workflow" | items="Own user and key per agent; Security group with only the tools it needs; Non-interactive workflows only; Test on a copy, then watch the audit trail" | motion="items tick on the spoken word; progress ring fills" | beats=1.0;2.0;3.0;4.0 | sfx=tick | est="11:19.4-11:43.0 (24 s)"]]
A short list before any agent touches a workflow. Its own user and key. A security group that grants only the tools it needs. Non-interactive workflows only. And a test on a copy of production, where you read the audit trail line by line and check that every change carries the agent's own name, not a shared administrator account.

---

## 8. Close

[[CW chapter_wipe | id=S63 | chapter=8 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: stopwatch lap card: the chapter number drops in as a lap split, hand ticks once; chapter bar updates"]]
[[T04 architecture | id=S64 | family=drawn | text="Recap on the thirteen-node graph" | motion="the thirteen-node graph from chapter 2 returns; four nodes glow in turn as each takeaway is said" | beats=1.0;2.0;3.0;4.0 | est="11:43.6-12:01.6 (18 s)"]]
**ADA:** If you remember four things from this one, make them these. Workflow only where a person decides. Status model first, thresholds in data. Roles with fallbacks, and a time limit on every assignment and every wait. And measure time in node before you redesign anything.
[[T03 pip | id=S65 | family=slide | pip=Ada | text="Article: the four queries for DB2, ORACLE and SQL SERVER" | main="article page preview scrolls; the items named appear as cards" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | est="12:01.6-12:16.4 (15 s)"]]
The article on the Sky Tecks website has all four queries for D B two, Oracle and sequel server, and the thirteen-node design. Next, we take a Maximo workflow somewhere it can't simply be copied: MRI Evolution.
[[EC end_card | id=S66 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.5 | disclaimer="General information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | next="Workflows Don't Migrate: Moving From IBM Maximo 7.6.1.x to MRI Evolution by Intent" | style="end card in this episode's motif: stopwatch lap card" | est="12:16.4-12:22.4 (6 s)"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated. Always test against your own release.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S13:
    code: |
      -- read-only: workflow instances started per process, last 12 months (DB2)
      SELECT processname, COUNT(*) AS started
      FROM wfinstance
      WHERE starttime > CURRENT TIMESTAMP - 12 MONTHS
      GROUP BY processname ORDER BY started DESC
  S19: {stages: ["WAPPR", "Supervisor approval (> 5,000)", "Manager approval (> 25,000)", "APPR", "INPRG"], note: "emergency bypass WAPPR -> APPR with next-day review"}
  S23:
    code: |
      -- condition node: limit read from data, not typed into the node (illustrative)
      :estcost > (SELECT limitvalue FROM approval_limit WHERE role = 'SUPERVISOR' AND orgid = :orgid)
  S24: {counters: [{label: "Nodes", value: "30 -> 13"}, {label: "Revisions per year", value: "6 -> 1"}]}
  S29:
    code: |
      Approve WO :wonum at :location, estimated :estcost (raised by :reportedby)
  S42:
    code: |
      -- DB2, read-only: active assignments per node and average age in days
      SELECT a.processname, n.title, COUNT(*) AS open_assignments,
             AVG(DAYS(CURRENT DATE) - DAYS(a.startdate)) AS avg_age_days
      FROM wfassignment a
      JOIN wfnode n ON n.processname = a.processname
                   AND n.processrev = a.processrev AND n.nodeid = a.nodeid
      WHERE a.assignstatus = 'ACTIVE'
      GROUP BY a.processname, n.title
      ORDER BY avg_age_days DESC
  S43: {bars: [{label: "Supervisor approval", value: "74%", colour: amber}, {label: "Manager approval", value: "15%"}, {label: "Planning review", value: "8%"}, {label: "Other", value: "3%"}], note: "share of waiting time, synthetic"}
  S44: {items: ["Active instances with no active assignment", "Assignments held by inactive people", "Oldest assignment per role"]}
  S45: {risks: [{role: "SUPERVISOR", band: "> 5 days", level: 5}, {role: "COSTMGR", band: "2-5 days", level: 3}, {role: "PLANNER", band: "< 2 days", level: 1}]}
  S62: {items: ["Own user and key per agent", "Security group with only the tools it needs", "Non-interactive workflows only", "Test on a copy; read the audit trail"]}
  S46: {counters: [{label: "Average wait (days)", value: "6.5 -> 1.2"}, {label: "Stranded records", value: "212 -> 0"}]}
```

## Pre-gate self-check (tools/build.py, before recording)

| Rule | Need | This file | Result |
|---|---|---|---|
| Runtime incl. wipes and 20 s end card | 12:00-14:30 (cap 15:00) | 12:42.4 | PASS |
| Hook scene first, speech in 5 s | hook_burst first | hook_burst | PASS |
| Title slide in intro | >= 1 | 1 | PASS |
| Roadmap (timeline in chapter 0/0B) | True | True | PASS |
| Numbered chapters | >= 3 | 7 | PASS |
| Photo / B-roll with Ken Burns (+hook) | >= 6 | 8 | PASS |
| Building diagrams (architecture / migration_path, >= 3 events) | >= 4 | 8 | PASS |
| Animated charts or counters (chart, metric, checklist, heatmap) | >= 3 | 7 | PASS |
| Kinetic typography | >= 6 | 10 | PASS |
| Challenger cards | >= 2 | 3 | PASS |
| Presenter / PiP moments | >= 2 | 8 | PASS |
| Distinct layout templates | >= 8 | 18 | PASS |
| Same template twice in a row | 0 | 0 | PASS |
| Illustration scenes with motion (photo/B-roll, hook, drawn diagrams) | >= 6 | 16 | PASS |
| Recap (presenter/pip in Close) | True | True | PASS |
| End card with teaser | True | True | PASS |
| Lower thirds | >= 1 | 1 | PASS |
| Longest gap between visual events (est.) | <= 12 s (target 6) | 6.7 s (S22) | PASS |
| Mean time between visual changes (est.) | <= 6 s | 3.6 s | PASS |
| Kinetic scenes <= 6 words and <= 6 s | 0 over | 0 | PASS |
| YAML payload parses | True | True | PASS |
| Addendum: photo/B-roll scenes (family photo) | >= 8 | 10 | PASS |
| Addendum: version-1-style animated slides (family slide) | >= 6 | 16 | PASS |
| Addendum: never more than 2 scenes in a row from one family | 0 runs of 3 | 0 | PASS |

The engine gate (tools/gate_v3.py) can only run on shots.json after narration is recorded and rendered; this table predicts it from the cues.
