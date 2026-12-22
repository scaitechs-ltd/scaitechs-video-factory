---
title: "MIF, REST API or MxLoader: who waits? Scene cues v4 (Visual Standard v3 engine format)"
episode_key: a2_int_video01
series: "Maximo Application Suite 9 Integration"
presenter: Mark (AI-generated presenter, labelled on screen)
challenger: "Challenger" (placeholder voice and card, no name, no face)
clearance: public
author: Flavio Negri
identity: "opening = API client response panel zooming into item errors; hero diagram = three doors into one object structure funnel; chapter card = blue bracket; motif = JSON braces"
narration_parts: 5
---

# MIF, REST API or MxLoader in Maximo Application Suite 9: who waits?

**Accent colour:** API blue #1F5FBF on deep navy #0B1726; error red #C62828; success green #2E7D32. Fonts Inter / JetBrains Mono. No episode numbers on screen. All scenarios synthetic, tagged "Synthetic example". Request and response panels are recreated, not screenshots, and labelled "Illustrative, confirm for your release".

## How to read this file
- Visual families (brief addendum, 22 Dec): every scene carries `family=drawn | photo | slide`. Never more than two scenes of one family in a row; photo scenes are real stock photos with slow Ken Burns (`query=` is the stock search, `fallback=` the drawn illustration if no photo fits; no faces, no logos); `slide` scenes (`V1 slide`, layout `v1_boxes`) are version-1-style multi-box slides, animated: boxes enter one by one, the highlight moves, boxes slide or scale. Engine note: renderer/v3 has no `slide` class yet; until one is added, `director.classify` falls back to Kinetic for these scenes.
- Cue lines `[[...]]` are stripped before narration; `[[+ ...]]` is a build step aligned to the next spoken words.
- `#part N` marks the narration part boundaries.
- Speakers: NARRATION and MARK are Mark's voice; CHALLENGER is the placeholder viewer voice.

---

## 0. Cold open

#part 1
[[T01 hook_burst | id=S01 | family=drawn | text="200 OK. Three records missing." | broll="Recreated API client window: a POST returns a green 200 badge; camera dives into the response body where three items carry red error blocks" | kw="code on screen dark; developer monitor close up" | src="Pexels (background plate only)" | motion="frame 1 green badge pulses; at 1.5 s camera zooms into the JSON; three red blocks light one by one; counter '297 of 300 saved'" | beats=0.5;1.5;2.5;3.5 | sfx=tick | est="0:00-0:07"]]
**NARRATION:** The call came back green. Two hundred, OK. Three hundred meter readings sent, two hundred and ninety-seven saved, and for a month nobody noticed the three.
[[TS title_slide | id=S02 | family=drawn | layout=title_roadmap | text="MIF, REST API or MxLoader: who waits?" | series="Maximo Application Suite 9 Integration" | subtitle="What you'll get: four questions, three doors, six traps" | motion="roadmap list: four questions, three doors, the 200 trap, duplicates, child records, MxLoader; items slide in staggered" | beats=0.8;1.6;2.4;3.2]]
Today: four questions that pick the route, three doors into Manage, and the six traps that make a working interface lose data.

---

## 1. Three doors, one object structure

[[CW chapter_wipe | id=S03 | family=drawn | chapter=1 | text="Three doors, one object structure" | hold=0.6 | sfx=whoosh | motion="0.6 s blue bracket wipe"]]
[[PH photo | id=S04 | family=photo | layout=photo_frame | text="Mark, AI-generated presenter" | lower_third="Mark · AI-generated presenter · SCAITECHS Academy" | photo="Laptop on a desk showing an API client with a green status badge, screen content blurred, no logos" | query="laptop code screen desk blurred" | kw="developer laptop screen; api code laptop" | src="Pexels or Unsplash" | fallback="drawn plate: laptop with a green 200 badge" | motion="Ken Burns 100 to 106%; AI label and lower third slide in"]]
**MARK:** I'm Mark, an AI-generated presenter.
[[T04 architecture | id=S05 | family=drawn | layout=arch_map | text="Three doors. One funnel." | motion="hero diagram: three doors on the left, REST, integration framework queue, file import; arrows converge into one object structure funnel; the funnel feeds business objects with their rules" | beats=1.0;2.5;4.0;5.5;7.0]]
Whatever tool sits outside, data enters Manage through one of three doors.
[[+ step=2 | text="REST API: answers now"]]
The REST API, which answers while the caller waits.
[[+ step=3 | text="Integration framework queue: later, in turn"]]
An integration framework queue, which accepts now and processes later.
[[+ step=4 | text="File import: rows in bulk"]]
And a file import, which takes rows in bulk.
[[+ step=5 | text="Same object structure. Same rules."]]
All three pour into the same funnel: an object structure, and behind it the same business rules, the same validation and the same security. IBM ships ready-made API structures, the ones whose names start with M X A P I, for REST callers. Queued enterprise services usually have their own. Either way, a record that breaks a rule is refused at every door.
[[KT kinetic | id=S06 | family=drawn | layout=kt_center | text="The door is a timing decision." | motion="words punch in; a clock icon replaces the door icon"]]
So the choice of door is not about data. It's about timing.
[[PH photo | id=S07 | family=photo | layout=photo_split | text="MxLoader is a client, not a door" | photo="Spreadsheet open on a laptop beside a notebook, numbers unreadable" | kw="spreadsheet laptop desk; excel workbook blurred" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption slides in" | query="spreadsheet laptop desk" | fallback="drawn plate: Spreadsheet open on a laptop beside a notebook, numbers unreadable"]]
And MxLoader, the free spreadsheet tool by Bruno Portaluri? It's a client that knocks on the REST door. We'll come back to it.

---

## 2. Who waits? Four questions

[[CW chapter_wipe | id=S08 | family=drawn | chapter=2 | text="Who waits? Four questions" | hold=0.6 | sfx=whoosh | motion="0.6 s blue bracket wipe"]]
[[T05 migration_path | id=S09 | family=drawn | layout=lanes | text="Four questions, in order" | steps="Does someone wait for the answer?; How many, and how fast?; Does order matter?; Who fixes a failure?" | motion="decision tree grows top to bottom; each answer lights a branch towards REST, queue, Kafka or file" | beats=1.0;3.0;5.0;7.0]]
**NARRATION:** Four questions, always in this order.
[[+ step=2 | text="1. Does someone wait?"]]
One: is a person or a system waiting for the answer? A mobile user creating a request needs the number back now. That's synchronous: the REST API.
[[+ step=3 | text="2. How many, how fast?"]]
Two: how many records, and in what window? Fifty a day is nothing. Two hundred thousand overnight wants a file import or a queue.
[[+ step=4 | text="3. Does order matter?"]]
Three: does the order matter? A status change that arrives before the create is a failure. Ordered work wants a sequential queue, or Kafka keyed by record, so each record's messages stay in order.
[[+ step=5 | text="4. Who fixes a failure?"]]
Four: when one record fails, who fixes it, and where do they look?
[[V1 slide | id=V01 | family=slide | layout=v1_boxes | text="Question four decides the rest" | boxes="One record fails; Who sees it?; Where do they look?; Who may fix it?" | highlight="Who may fix it?" | motion="v1-style boxes chain left to right with arrows; each box lights as the next enters; the last box pulses amber" | beats=0.5;1.3;2.1;2.9]]
If the answer is nobody, you're not ready to choose a tool.
[[T15 challenger | id=S10 | family=drawn | who=CHALLENGER | text="Isn't REST always the modern choice?" | motion="question card slides in from the right; words appear with the voice"]]
**CHALLENGER:** Isn't REST always the modern choice, though?
[[T03 pip | id=S11 | family=drawn | pip=Mark | main="two-column card: 'synchronous: caller waits, caller retries' vs 'queued: Manage waits, Manage retries'" | text="Who holds the retry?" | motion="Mark PiP lower right; columns slide in; a retry arrow moves from caller to Manage" | beats=1.0;2.5]]
**MARK:** Modern, yes. Always right, no. With a synchronous call the caller holds the retry.
[[PH photo | id=P01 | family=photo | layout=photo_band | text="A queue holds the retry for you" | photo="Rows of pigeonhole mail slots in a sorting room, letters waiting, soft light" | query="mail sorting pigeonholes letters" | kw="mail sorting room; pigeonhole letters" | src="Pexels or Pixabay" | fallback="drawn: a queue of envelopes waiting in a tray marked Manage" | motion="Ken Burns pan right; band caption"]]
With a queue, Manage holds it, and you get Message Reprocessing for free. Choose who you want holding the retry.
[[T06 matrix | id=S11b | family=drawn | text="Five interfaces, four questions" | cols="Waits?; Volume; Order?; Route" | rows="Mobile service request: yes / low / no / REST; Nightly meter readings: no / medium / no / bulk REST or file; Purchase orders to finance: no / medium / yes / sequential queue; Asset refresh from survey: no / high / no / async file import; Sensor events: no / very high / per asset / Kafka" | motion="rows build one by one; the route column fills last, each cell in its door colour" | illustrative=true | tag="Synthetic example" | beats=1.0;2.5;4.0;5.5;7.0]]
**NARRATION:** Run five common interfaces through the questions and the routes fall out. A mobile service request waits, so it's REST. Nightly meter readings don't wait and don't care about order, so a bulk call or a file. Purchase orders to finance must arrive in order, so a sequential queue. A survey refresh of forty thousand assets is a file import. And sensor events by the million belong on Kafka, keyed by asset so each asset's events stay in order.

---

## 3. The 200 that lied

#part 2
[[CW chapter_wipe | id=S12 | family=drawn | chapter=3 | text="The 200 that lied" | hold=0.6 | sfx=whoosh | motion="0.6 s blue bracket wipe"]]
[[PH photo | id=S13 | family=photo | layout=photo_full | text="Night run, 02:00" | photo="Utility meters on a wall in a plant room, soft light, no labels readable" | kw="utility meters wall; plant room meters" | src="Pexels or Pixabay" | tag="Synthetic example" | motion="Ken Burns 100 to 108%; timestamp caption 02:00" | query="utility meters wall" | fallback="drawn plate: Utility meters on a wall in a plant room, soft light, no labels readable"]]
**NARRATION:** Here's the case from the opening, told properly. A building-management platform sends meter readings to Manage every night at two, as one bulk request of three hundred readings.
[[T12 code | id=S14 | family=drawn | layout=code_editor | lang=http | text="One request, three hundred items" | motion="request types in: POST to the asset meter object structure, header x-method-override BULK, body array; header line highlights blue" | label="Illustrative, confirm for your release" | beats=1.0;2.5;4.0]]
It uses the bulk feature of the REST API: one post, an override header that says bulk, and an array of items, each with its own action.
[[PH photo | id=S15 | family=photo | layout=photo_full | text="HTTP 200 ≠ success" | photo="Green traffic light at night against a dark street, shallow focus" | query="green traffic light night" | kw="green traffic light; green signal night" | src="Pexels or Pixabay" | fallback="drawn: a green 200 stamp with a red not-equal sign slamming beside it" | motion="Ken Burns 100 to 108%; 200 stamps green, then the red not-equal slams in"]]
The response is always two hundred.
[[T12 code_diff | id=S16 | family=drawn | layout=code_swap | lang=json | text="The answer is inside each item" | motion="response scrolls; item 41 opens: _responsedata with an Error block, reason code BMXAA4153E-style, attribute named; items 112 and 260 open the same way" | label="Illustrative, confirm for your release" | beats=1.0;2.5;4.0]]
Not because everything worked, but because the request as a whole was valid.
[[V1 slide | id=V02 | family=slide | layout=v1_boxes | text="One response, three hundred results" | boxes="Request valid: HTTP 200; Item 1: created (201); Item 41: error, field and reason; Item 300: created (201)" | highlight="Item 41: error, field and reason" | motion="a header box drops in, then three item boxes slide up beneath it; item 41 scales up and turns red" | beats=0.5;1.4;2.3;3.2]]
Each item carries its own result. Successful items report a created status. Failed items carry an error block naming the field and the reason. Here, three meters had been moved to a new location the night before.
[[T09 chart | id=S17 | family=drawn | layout=chart_stack | text="Thirty nights, 297 of 300" | motion="thirty stacked bars draw quickly; a thin red sliver on top of each; a counter totals the red: 90 readings missing; ceiling line labelled 'billing threshold'" | illustrative=true | tag="Synthetic example" | beats=1.0;2.5;4.0]]
The caller only checked the status code. Thirty nights later, ninety readings were missing, and a service charge was billed on estimates.
[[T11 pitfall | id=S18 | family=drawn | text="Pitfall: checking the status code only" | fix="Fix: read every item; route failures to a retry list" | motion="card shakes; flips to the fix with a small flow: response → item loop → retry list → alert"]]
The fix is cheap. Loop through every item in the response, write the failures to a retry list, and alert when the list isn't empty.
[[PH photo | id=P02 | family=photo | layout=photo_split | text="Position, key, reason" | photo="Hands writing a short three-line list in a notebook beside a laptop, text unreadable" | query="hands writing notebook beside laptop" | kw="writing notes laptop; notebook list desk" | src="Pexels or Unsplash" | fallback="drawn: a retry-list card with three fields filling in" | motion="slow push-in; caption slides from the left"]]
Log three things per failure: the item's position, its business key, and the reason code. Those three let a support analyst fix the record without opening the original request. You'll still see four hundreds and five hundreds, but only when the whole request fails: a bad key, malformed JSON, or Manage unavailable.
[[T07 comparison | id=S19 | family=drawn | text="Per item, or all or nothing" | cols="Default; With the all-or-nothing header" | rows="Item fails: others commit / nothing commits; Good for: independent records / a batch that must land together; Retry: only the failures / the whole batch" | motion="two columns slide in; an 'all or nothing: 1' header chip drops onto the right column" | beats=1.0;2.5]]
And if a batch must land together or not at all, the API has an all-or-nothing header. Then one failure cancels the whole request. Pick that deliberately, per interface.

---

## 4. Queries that survive the next release

[[CW chapter_wipe | id=S19a | family=drawn | chapter=4 | text="Queries that survive the next release" | hold=0.6 | sfx=whoosh | motion="0.6 s blue bracket wipe"]]
[[T12 code | id=S19b | family=drawn | layout=code_editor | lang=http | text="Ask for fields by name. Filter on every synonym." | motion="query types in; oslc.select highlights; the where clause on status highlights amber, then swaps to an internal-value list; page size and a changed-since filter appear" | label="Illustrative, confirm for your release" | beats=1.0;2.5;4.0;5.5]]
**NARRATION:** Reads deserve the same care. Name the fields you want in the select clause, never everything, so a new field in a later release can't break the partner's parser. Page the results, a few hundred at a time. Pull only what changed since the last successful run, using the change date, and store that watermark on the caller's side.
[[V1 slide | id=V03 | family=slide | layout=v1_boxes | text="Status synonyms" | boxes="Built-in status: APPR; Your site adds: APPR-L1, APPR-L2; The record stores the synonym; Filter on all three" | highlight="Filter on all three" | motion="one root box with two child boxes branching beneath it; a filter funnel catches only APPR, then widens to catch all three" | beats=0.6;1.6;2.6;3.6]]
And watch status filters: the record stores the value your site uses, which can be a synonym of the built-in status. Filter on every synonym your site maps to that status, or one renamed status will quietly drop records from the extract.
[[KT kinetic | id=S19c | family=drawn | layout=kt_stack | text="Name the fields. Page. Pull the delta." | motion="three words stack in blue, one per beat"]]
Name the fields, page the results, pull only the delta.

---

## 5. The duplicate after a timeout

[[CW chapter_wipe | id=S20 | family=drawn | chapter=5 | text="The duplicate after a timeout" | hold=0.6 | sfx=whoosh | motion="0.6 s blue bracket wipe"]]
[[T14 timeline | id=S21 | family=drawn | text="Thirty seconds that made two requests" | steps="Caller sends create; Manage commits at 31 s; Caller times out at 30 s; Caller retries; Second request created" | motion="horizontal timeline; two lanes, caller and Manage; the timeout marker lands one second before the commit; a second ticket drops in red" | beats=1.0;2.5;4.0;5.5;7.0]]
**NARRATION:** Synchronous calls have their own trap. A help-desk portal creates a service request.
[[+ step=2 | text="Manage commits at 31 s"]]
Manage is busy, and commits after thirty-one seconds.
[[+ step=3 | text="Caller gave up at 30 s"]]
But the portal gave up at thirty seconds.
[[+ step=4 | text="Retry"]]
So it retries.
[[+ step=5 | text="Two service requests"]]
Now there are two service requests,
[[PH photo | id=P03 | family=photo | layout=photo_full | text="Two requests, two visits" | photo="Two maintenance technicians seen from behind at a building entrance with tool bags, faces not visible" | query="two technicians tool bags building entrance back view" | kw="technicians building entrance; maintenance workers back view" | src="Pexels or Pixabay" | fallback="drawn: two identical job cards dispatching two van icons" | tag="Synthetic example" | motion="Ken Burns 100 to 107%; caption"]]
two technicians, and one confused tenant.
[[KT kinetic | id=S22 | family=drawn | layout=kt_plate | text="A retry needs a key." | motion="key stamp lands on an envelope"]]
A retry without an idempotency key is just duplication.
[[T13 checklist | id=S23 | family=drawn | text="Make the create safe to repeat" | items="Caller sends its own reference with every create; Store it in a unique field on the record; Before creating, look it up; Or use a create-or-update call keyed on it; Set the caller's timeout above Manage's worst case" | motion="items tick as spoken; progress ring fills blue" | sfx=tick]]
So the caller sends its own reference with every create. Manage stores it in a field that must be unique. A retry first looks it up, or uses a create-or-update call keyed on that reference, so the second attempt changes nothing. And set the caller's timeout above Manage's worst measured response, not its average. If the object has no suitable reference field, add one, with a unique index, before Go-Live rather than after the first duplicate.

---

## 6. When PATCH deletes children

#part 3
[[CW chapter_wipe | id=S24 | family=drawn | chapter=6 | text="When PATCH deletes children" | hold=0.6 | sfx=whoosh | motion="0.6 s blue bracket wipe"]]
[[PH photo | id=S25 | family=photo | layout=photo_frame | text="Add one task" | photo="Technician's hands holding a tablet with a checklist, screen blurred, no logos" | kw="technician tablet checklist; maintenance tablet hands" | src="Pexels or Unsplash" | tag="Synthetic example" | motion="framed photo tilts in; Ken Burns" | query="technician tablet checklist" | fallback="drawn plate: Technician's hands holding a tablet with a checklist, screen blurred, no logos"]]
**NARRATION:** The third trap hides in updates. A field app adds one safety task to a work order that already has four.
[[T12 code_diff | id=S26 | family=drawn | layout=code_swap | lang=http | text="Four tasks, then one" | motion="left: PATCH with a tasks array of one item; right: the work order afterwards with one task; the other four fade out in red; then a 'patchtype: MERGE' header drops in and the four return" | label="Illustrative, confirm for your release" | beats=1.0;3.0;5.0]]
It sends a patch with a tasks array containing just the new one. By default, the API treats that array as the complete list.
[[V1 slide | id=V04 | family=slide | layout=v1_boxes | text="Plain PATCH, child array" | boxes="Before: tasks 10, 20, 30, 40; Sent: task 50 only; After: task 50; Tasks 10 to 40: deleted" | highlight="Tasks 10 to 40: deleted" | motion="four task boxes sit in a row; one new box slides in; the four old boxes fall away one by one with a red flash" | beats=0.6;1.6;2.6;3.6]]
Afterwards the work order has one task. The other four are gone.
[[KT kinetic | id=S27 | family=drawn | layout=kt_block | text="Send the patch type. Every time." | motion="header chip 'patchtype: MERGE' snaps under the words"]]
Add the patch type header set to merge, and the new task joins the four.
[[T06 matrix | id=S28 | family=drawn | text="Child arrays: what each call does" | cols="Plain PATCH; PATCH + MERGE" | rows="Child in payload: updated / updated; Child not in payload: deleted / kept; New child: added / added" | motion="grid builds row by row; the red 'deleted' cell pulses once" | beats=1.0;2.0;3.0]]
Nothing in the response warns you; the call succeeds, because deleting the missing children is exactly what a plain patch is defined to do.
[[V1 slide | id=V05 | family=slide | layout=v1_boxes | text="Make MERGE stick" | boxes="Interface specification; Regression test fails without it; Code review checklist; Partner example code updated" | highlight="Regression test fails without it" | motion="four boxes enter as a staircase; a highlight bar climbs step by step" | beats=0.5;1.3;2.1;2.9]]
Put the merge header in the interface specification, and in a test that fails if anyone removes it. Partners copy code from old examples, and old examples rarely carry the header.

---

## 7. Big loads: the asynchronous file import

[[CW chapter_wipe | id=S29 | family=drawn | chapter=7 | text="Big loads, without waiting" | hold=0.6 | sfx=whoosh | motion="0.6 s blue bracket wipe"]]
[[T04 architecture | id=S30 | family=drawn | layout=arch_iso | text="Upload, poll, read the error file" | motion="file drops into a tray; a cron gear labelled API_FILE turns; a status link pulses while polled; output splits into 'loaded' and a small red 'error file'" | beats=1.0;2.5;4.0;5.5]]
**NARRATION:** For volume, the REST API can import a file. Post a flat or XML file to an object structure with the import action.
[[+ step=2 | text="Preview first"]]
Send a preview header first, and Manage validates without saving.
[[+ step=3 | text="Then load asynchronously"]]
The file's header row names the object structure fields, so the same mapping serves every load. Then load it asynchronously, with a name you can search for later: the call returns at once with a location to poll, and a background cron task does the work.
[[+ step=4 | text="Error file: failed rows only"]]
When it finishes, you get an error file that holds only the rows that failed, ready to fix and send again.
[[T08 metric | id=S31 | family=drawn | layout=metric_cards | text="Ten thousand rows, one evening" | motion="three counters tick: rows sent 10,000; loaded 9,962; error file 38; the 38 card turns amber, then green after the re-send" | illustrative=true | tag="Synthetic example" | sfx=tick | beats=1.0;2.5;4.0]]
In a synthetic asset refresh, ten thousand rows went in, thirty-eight came back in the error file, all with a missing location, and the corrected thirty-eight loaded on the second pass.
[[PH photo | id=P04 | family=photo | layout=photo_band | text="Nobody watching a spinner" | photo="Empty office in the evening, city lights through the window, desks tidy, no people" | query="empty office evening city lights" | kw="empty office night; office after hours" | src="Pexels or Unsplash" | fallback="drawn: a cron gear turning alone beside a sleeping laptop" | motion="Ken Burns slow pan; band caption"]]
No one sat watching a spinner, and because the load had a name, finding that run a week later took one search.

---

## 8. Queues and Kafka, in one minute

#part 4
[[CW chapter_wipe | id=S32 | family=drawn | chapter=8 | text="Queues and Kafka, in one minute" | hold=0.6 | sfx=whoosh | motion="0.6 s blue bracket wipe"]]
[[T07 comparison | id=S33 | family=drawn | text="Sequential, continuous, Kafka" | cols="Sequential queue; Continuous queue; Kafka topic" | rows="Order: kept / not kept / per partition; On error: stops / carries on / skip in Message Reprocessing; After processing: removed / removed / kept until retention" | motion="three columns slide in; the 'kept until retention' cell glows amber" | beats=1.0;2.5;4.0]]
**NARRATION:** Queued routes come in three flavours. A sequential queue keeps order and stops on the first error. A continuous queue carries on past errors, in parallel, and gives up order. IBM has supported continuous queues for outbound work since Manage eight point seven.
[[KT kinetic | id=S34 | family=drawn | layout=kt_center | text="Kafka keeps it. Then forgets it." | motion="message icon stays on a conveyor; a retention clock sweeps; the icon fades"]]
And Kafka keeps every message after it's processed, until the topic's retention time runs out, read or not.
[[PH photo | id=S35 | family=photo | layout=photo_band | text="Retention is a deadline" | photo="Hourglass on a desk beside a keyboard, shallow focus" | kw="hourglass desk keyboard; sand timer office" | src="Pexels or Unsplash" | motion="slow push-in; band caption" | query="hourglass desk keyboard" | fallback="drawn plate: Hourglass on a desk beside a keyboard, shallow focus"]]
So if a consumer stops for longer than the retention, messages vanish without an error. The next episode puts that clock on screen, and races a stalled consumer against it.

---

## 9. Going out: publish or invoke

[[CW chapter_wipe | id=S35a | family=drawn | chapter=9 | text="Going out: publish or invoke" | hold=0.6 | sfx=whoosh | motion="0.6 s blue bracket wipe"]]
[[T05 migration_path | id=S35b | family=drawn | layout=lanes | text="Two ways out of Manage" | steps="Event in Manage; Publish channel → queue → endpoint; Invocation channel → call → response back" | motion="two lanes draw from one event: the top lane goes through a queue icon to an endpoint; the bottom lane calls out and a response arrow returns into the record" | beats=1.0;2.5;4.0]]
**NARRATION:** Outbound has two shapes. A publish channel fires on an event, say a work order approved, and drops a message on a queue for an endpoint to deliver. Nobody waits.
[[+ step=3 | text="Invocation: Manage waits for the answer"]]
An invocation channel calls a partner and waits for the reply, for example a tax or address check, and can write the answer back into the record. Use it sparingly: while it waits, so does the user.
[[PH photo | id=S35c | family=photo | layout=photo_split | text="New addresses, new certificates" | photo="Network cables patched into a switch, blue light, no brand marks" | kw="network switch cables blue; patch panel close up" | src="Pexels or Pixabay" | motion="slow pan; caption slides in" | query="network switch cables blue" | fallback="drawn plate: Network cables patched into a switch, blue light, no brand marks"]]
On Maximo Application Suite 9, both leave from new cluster addresses and need the partner's certificate in the workspace. Ask partners to allow-list early. The security episode covers the certificate chain.

---

## 10. MxLoader on Maximo Application Suite 9

[[CW chapter_wipe | id=S36 | family=drawn | chapter=10 | text="MxLoader on Maximo Application Suite 9" | hold=0.6 | sfx=whoosh | motion="0.6 s blue bracket wipe"]]
[[T02 presenter | id=S37 | family=drawn | slot=[MARK ON SCREEN] | layout=full frame, Mark at the desk, spreadsheet plate behind | lower_third="MxLoader: free tool by Bruno Portaluri (bportaluri.com)" | text="Credit: Bruno Portaluri" | motion="gentle push-in; credit lower third holds 5 s" | beats=1.0;3.0]]
**MARK:** MxLoader is Bruno Portaluri's free spreadsheet tool, and it has saved more Maximo projects than most of us will admit. It still works on Maximo Application Suite 9. Three settings decide whether it does.
[[T13 checklist | id=S38 | family=drawn | text="MxLoader on Maximo Application Suite 9" | items="REST protocol with an API key (default in recent releases); Object structure authorised for the user's security group; Copy MXAPI structures, never edit them; Give the copy its own authorisation name" | motion="items tick as spoken; an error chip 'BMXAA9301E' appears on item 2, then clears" | sfx=tick]]
**NARRATION:** First, connect over REST with an API key; old password logins are refused. Second, integration object structure security is switched on by default, so the structure you load through must be authorised for the user's security group. Miss that, and you get a not-authorised error that names the object structure. In nine point two those permissions sit on the suite's security group pages, so ask whoever runs suite administration, not only the Manage administrator.
[[V1 slide | id=V06 | family=slide | layout=v1_boxes | text="Copy it, never edit it" | boxes="IBM structure: MXAPIASSET; Your copy: own name; Own authorisation name; Authorised for the load group" | highlight="Own authorisation name" | motion="a box duplicates and slides right; its label rewrites; a padlock box snaps beneath the copy" | beats=0.6;1.6;2.6;3.6]]
Third, don't edit IBM's own API structures. Copy them, and give the copy its own authorisation name.
[[PH photo | id=S38b | family=photo | layout=photo_band | text="Its own user. Its own key. Its own group." | photo="ID badge on a lanyard with a single key lying on a desk, no text readable" | query="id badge lanyard key desk" | kw="access badge desk; lanyard badge key" | src="Pexels or Unsplash" | fallback="drawn: three chips (user, key, group) snapping onto a plate" | motion="slow push-in; three caption chips snap in one by one"]]
Set it up once, properly. Create an integration user for the loads, give it a security group with only the structures it needs, generate an API key for that user with an expiry, and point MxLoader at the Manage address. Then the person running the sheet never uses their own login.
[[T15 challenger | id=S39 | family=drawn | who=CHALLENGER | text="If MxLoader works, why not use it for everything?" | motion="question card slides in from the left; words appear with the voice"]]
**CHALLENGER:** So if MxLoader works, why not use it for every load?
[[T03 pip | id=S40 | family=drawn | pip=Mark | main="a weekly spreadsheet icon turning into a catalogue row: owner, schedule, key, test" | text="A weekly sheet is an interface" | motion="Mark PiP lower left; spreadsheet icon morphs into a catalogue card" | beats=1.0;2.5]]
**MARK:** For one-off loads and fixes, use it.
[[PH photo | id=P05 | family=photo | layout=photo_frame | text="Every Monday is a schedule" | photo="Paper wall calendar with Mondays circled in red pen, close up" | query="wall calendar mondays circled red pen" | kw="calendar circled dates; planner calendar" | src="Pexels or Pixabay" | fallback="drawn: a calendar whose Mondays tick, each with a spreadsheet icon" | motion="slow push-in; caption"]]
But a spreadsheet someone runs every Monday is an interface. It has no scheduler, no retry and often a person's key. Give it a catalogue row and an owner, or replace it with a file import that runs on its own.

---

## 11. Six tests before Go-Live

[[CW chapter_wipe | id=S40a | family=drawn | chapter=11 | text="Six tests before Go-Live" | hold=0.6 | sfx=whoosh | motion="0.6 s blue bracket wipe"]]
[[T13 checklist | id=S40b | family=drawn | text="One test per trap" | items="Bulk with one bad item: the failure reaches the retry list; Create, kill the caller at the timeout, retry: one record; Patch one child: the others survive; Import with three bad rows: error file holds three; Stop the consumer past retention in test: the alert fires first; MxLoader with a fresh key: loads, and a revoked key is refused" | motion="items tick as spoken; each tick turns a red trap icon green" | sfx=tick]]
**NARRATION:** Every trap in this episode becomes a test you can run in a day. Send a bulk request with one bad item, and prove the failure reaches the retry list. Kill the caller at its timeout, retry, and prove there's one record, not two. Patch one child, and prove the others survive. Import a file with three bad rows, and prove the error file holds three.
[[PH photo | id=P06 | family=photo | layout=photo_split | text="Prove the alert fires" | photo="Hand on a server rack in a test lab, status lights on, face not visible" | query="hand on server rack lab lights" | kw="server rack hand; data centre technician hand" | src="Pexels or Unsplash" | fallback="drawn: consumer icon paused, lag gauge rising to an alert bell" | motion="Ken Burns 100 to 106%; caption slides in"]]
Stop a Kafka consumer in test, and prove the alert fires before retention runs out. And load with MxLoader on a fresh key, then revoke it, and prove the next load is refused.
[[KT kinetic | id=S40c | family=drawn | layout=kt_center | text="Run them after every update." | motion="a calendar icon repeats the six ticks monthly"]]
Then run all six again after every Manage update.

---

## 12. Recap

#part 5
[[CW chapter_wipe | id=S41 | family=drawn | chapter=12 | text="Recap" | hold=0.6 | sfx=whoosh | motion="0.6 s blue bracket wipe"]]
[[T02 presenter | id=S42 | family=drawn | slot=[MARK ON SCREEN] | layout=recap, Mark left, tiles right | main="recap tiles: who waits?; read every item; idempotency key; patch type merge; preview, then async; MxLoader: key and authorisation" | text="Six things to keep" | motion="Mark PiP lower right; six tiles flip in on the spoken word" | beats=1.0;2.0;3.0;4.0;5.0;6.0]]
**MARK:** Six things to keep. Pick the door by who waits. Read every item of a bulk response. Give every create a reference so a retry is safe. Send the patch type when you touch child records. Preview big files, then load them asynchronously. And run MxLoader with a key and an authorised structure.
[[PH photo | id=S43 | family=photo | layout=photo_full | text="Next: the message Kafka forgot" | photo="Long conveyor belt in a warehouse, motion blur, no people" | kw="warehouse conveyor motion blur; conveyor belt boxes" | src="Pexels or Pixabay" | motion="teaser: Ken Burns; a retention clock overlay sweeps; caption 'Next: integration patterns that hold up'" | query="warehouse conveyor motion blur" | fallback="drawn plate: Long conveyor belt in a warehouse, motion blur, no people"]]
Next time: two interfaces on the same platform. One has been silent for years. The other raises a ticket every week. We'll break both on purpose and see why.
[[EC end_card | id=S44 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | pointers="Next: Integration patterns that hold up; Full guide with requests and responses on scaitechs.com; MxLoader by Bruno Portaluri: bportaluri.com" | disclaimer="Indicative information only. Examples are synthetic. Validate with IBM documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="elements slide in staggered; music rises"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated, and every example is synthetic. Always test against your own release.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S11b:
    columns: ["Waits?", "Volume", "Order?", "Route"]
    rows:
      - ["Mobile service request", "yes", "low", "no", "REST"]
      - ["Nightly meter readings", "no", "medium", "no", "bulk REST or file"]
      - ["Purchase orders to finance", "no", "medium", "yes", "sequential queue"]
      - ["Asset refresh from survey", "no", "high", "no", "async file import"]
      - ["Sensor events", "no", "very high", "per asset", "Kafka"]
  S19b:
    code: |
      GET /maximo/api/os/mxapiwodetail?lean=1
          &oslc.select=wonum,siteid,status,changedate
          &oslc.where=siteid="S1" and status in ["APPR","INPRG"] and changedate>"2026-12-21T02:00:00"
          &oslc.pageSize=200
      apikey: <integration user key>
      # status: list every synonym your site maps to APPR and INPRG (check SYNONYMDOMAIN)
  S14:
    code: |
      POST /maximo/api/os/mxapimeterdata?lean=1      # illustrative object structure name
      apikey: <integration user key>
      x-method-override: BULK
      Content-Type: application/json

      [ {"_data": {"assetnum": "AHU-0101", "siteid": "S1", "metername": "KWH", "newreading": 48211}, "_action": "Add"},
        {"_data": {"assetnum": "AHU-0102", "siteid": "S1", "metername": "KWH", "newreading": 39702}, "_action": "Add"},
        ... 298 more ]
  S16:
    code: |
      HTTP/1.1 200 OK
      [ {"_responsemeta": {"status": "201"}},
        ...
        {"_responsedata": {"Error": {"message": "BMXAA....E - asset AHU-0141 is not at the location given",
                                     "reasonCode": "BMXAA....E", "statusCode": "400"}}},
        ... ]
      # three items like this one; 297 items with status 201
  S17:
    groups: ["Night 1", "Night 10", "Night 20", "Night 30"]
    series:
      - {name: "Saved", values: [297, 297, 297, 297]}
      - {name: "Failed, unnoticed", values: [3, 3, 3, 3]}
    note: "synthetic; total failed over 30 nights = 90"
  S26:
    code: |
      PATCH /maximo/api/os/mxapiwodetail/<id>?lean=1
      x-method-override: PATCH
      {"woactivity": [ {"taskid": 50, "description": "Isolate supply before access"} ]}
      # result: 1 task (tasks 10-40 removed)
      ---
      + patchtype: MERGE
      # result: 5 tasks
  S28:
    columns: ["Plain PATCH", "PATCH + MERGE"]
    rows:
      - {row: "Child in payload", "Plain PATCH": "updated", "PATCH + MERGE": "updated"}
      - {row: "Child not in payload", "Plain PATCH": "deleted", "PATCH + MERGE": "kept"}
      - {row: "New child", "Plain PATCH": "added", "PATCH + MERGE": "added"}
  S31:
    counters:
      - {label: "Rows sent", value: 10000, colour: slate}
      - {label: "Loaded first pass", value: 9962, colour: blue}
      - {label: "Rows in the error file", value: 38, colour: amber}
```
