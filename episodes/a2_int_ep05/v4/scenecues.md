---
title: "What breaks in integrations from Maximo 7.6.1.x to Maximo Application Suite 9: scene cues v4 (Visual Standard v3 engine format)"
episode_key: a2_int_ep05
series: "Maximo Application Suite 9 Integration"
presenter: Mark (AI-generated presenter, labelled on screen)
challenger: "Challenger" (placeholder voice and card, no name, no face)
clearance: public
author: Flavio Negri
identity: "opening = terminal grep over access logs revealing a twelfth caller; hero diagram = the break list board stamping BROKEN then FIXED; chapter card = red-to-green stamp; motif = log lines"
narration_parts: 5
---

# What breaks in integrations from Maximo 7.6.1.x to Maximo Application Suite 9

**Accent colour:** stamp red #C62828 turning to green #2E7D32 on deep navy #0B1726; terminal green #7CFC9A for log text. Fonts Inter / JetBrains Mono. No episode numbers on screen. All addresses, users and logs synthetic. Every scenario tagged "Synthetic example".

## How to read this file
- Visual families (brief addendum, 22 Dec): every scene carries `family=drawn | photo | slide`. Never more than two scenes of one family in a row; photo scenes are real stock photos with slow Ken Burns (`query=` is the stock search, `fallback=` the drawn illustration if no photo fits; no faces, no logos); `slide` scenes (`V1 slide`, layout `v1_boxes`) are version-1-style multi-box slides, animated: boxes enter one by one, the highlight moves, boxes slide or scale. Engine note: renderer/v3 has no `slide` class yet; until one is added, `director.classify` falls back to Kinetic for these scenes.
- Cue lines `[[...]]` are stripped before narration; `[[+ ...]]` is a build step aligned to the next spoken words.
- `#part N` marks the narration part boundaries.
- Speakers: NARRATION and MARK are Mark's voice; CHALLENGER is the placeholder viewer voice.

---

## 0. Cold open

#part 1
[[T01 hook_burst | id=S01 | family=drawn | text="Eleven on the plan. Twelve in the logs." | broll="Recreated terminal: a grep command over access logs; source addresses count up line by line; the twelfth line appears in red with an unknown address" | kw="terminal green text dark; server log screen" | src="drawn plate" | motion="command types in 0.8 s; eleven lines scroll in grey; the twelfth lands red with a thud at 3 s; zoom to it" | beats=0.8;1.8;3.0;4.0 | sfx=tick | est="0:00-0:07"]]
**NARRATION:** The migration plan listed eleven interfaces. One search through last year's access logs found twelve. The twelfth logged in with a password in the web address, every fifteen minutes, from a handheld scanner nobody had mentioned.
[[TS title_slide | id=S02 | family=drawn | layout=title_roadmap | text="What breaks in the move" | series="Maximo Application Suite 9 Integration" | subtitle="The break list, the partner calendar, the drain plan" | motion="three roadmap chips slide in over scrolling log lines" | beats=0.8;1.6;2.4]]
Today: everything that breaks in integrations on the way from Maximo seven point six to Maximo Application Suite 9, a test for each, and the plan that gets every partner across.

---

## 1. Start with the logs

[[CW chapter_wipe | id=S03 | family=drawn | chapter=1 | text="Start with the logs" | hold=0.6 | sfx=whoosh | motion="0.6 s red-to-green stamp"]]
[[PH photo | id=S04 | family=photo | layout=photo_split | text="Mark, AI-generated presenter" | lower_third="Mark · AI-generated presenter · SCAITECHS Academy" | photo="Monitor with green log lines scrolling in a dark room, text unreadable" | query="green log text monitor dark room" | kw="terminal screen dark; server logs monitor" | src="Pexels or Pixabay" | fallback="drawn plate: terminal with grey log lines and one red line" | motion="Ken Burns 100 to 106%; AI label and lower third slide in"]]
**MARK:** I'm Mark, an AI-generated presenter.
[[T12 code | id=S05 | family=drawn | layout=code_editor | lang=bash | text="Three searches, one afternoon" | motion="three commands type in one after another; each prints a short count table; the scanner's address is highlighted in all three" | label="Illustrative, run on copies of the logs" | beats=1.0;3.0;5.0]]
Before any design, search a year of web server access logs on the old system. Three searches. Who calls the legacy REST path, max rest. Who passes a user and password in the web address. And who calls the newer JSON API. Group each by source address and count. Remember that headers, including the old password header, usually aren't in access logs, so pair the search with a written question to every partner.
[[PH photo | id=S06 | family=photo | layout=photo_full | text="A scanner in the stores" | photo="Warehouse shelving with a handheld barcode scanner resting on a shelf, no brand marks" | kw="warehouse handheld scanner shelf; barcode scanner warehouse" | src="Pexels or Pixabay" | tag="Synthetic example" | motion="Ken Burns 100 to 107%; caption" | query="warehouse handheld scanner shelf" | fallback="drawn plate: Warehouse shelving with a handheld barcode scanner resting on a shelf, no brand marks"]]
The twelfth caller was a stores application on handheld scanners, bought years ago, configured once, and forgotten. It used the legacy path, and its login sat in plain text in the address. On the new platform it would have failed on the first morning, with a warehouse full of people unable to issue parts.
[[KT kinetic | id=S07 | family=drawn | layout=kt_stack | text="Documents list intentions. Logs list callers." | motion="two lines stamp in; log lines scroll behind"]]
Documents tell you what people intended. Logs tell you who actually calls. The scanner story ended well, by the way. The vendor still existed, supported A P I keys in a newer release, and upgraded the handhelds in week nine. But only because someone asked in week one.

---

## 2. The break list

[[CW chapter_wipe | id=S08 | family=drawn | chapter=2 | text="The break list" | hold=0.6 | sfx=whoosh | motion="0.6 s red-to-green stamp"]]
[[T04 architecture | id=S09 | family=drawn | layout=arch_map | text="The break list" | motion="hero diagram: a board of eight cards, each stamped BROKEN in red as named; each card shows its test underneath" | beats=1.0;2.5;4.0;5.5;7.0;8.5;10.0;11.5]]
**NARRATION:** Here's the break list. Eight things, each with a test.
[[+ step=2 | text="1. Password headers refused"]]
One: password headers. The max auth header and basic authentication are refused for A P I calls. Every caller needs an A P I key. Test: the same request, with a key, returns data.
[[+ step=3 | text="2. Legacy REST path"]]
Two: the legacy max rest path. Community reports say it doesn't accept A P I keys, and it's a legacy context anyway. Move callers to the JSON A P I. Test: the partner's main query, rewritten, returns the same rows.
[[+ step=4 | text="3. Object structure authorisation"]]
Three: object structure security is on by default. Structures used for integration need an authorisation, or calls fail with a not-authorised error. Test: each integration user runs its calls with no such errors.
[[+ step=5 | text="4. Custom Java"]]
Four: custom Java, such as integration exits and handlers. It must be rebuilt for the Java level of your release, which IBM states is Java twenty-five only from the April twenty twenty-six release, and deployed in a customisation archive. Test: every custom class loads and runs.
[[V1 slide | id=V01 | family=slide | layout=v1_boxes | text="The break list, five to eight" | boxes="5. Queues; 6. Certificates; 7. Outbound addresses; 8. Files" | highlight="5. Queues" | motion="v1-style 2x2 grid; each box slides in stamped BROKEN in red as named, its test line appearing beneath; the highlight frame moves box to box" | beats=0.5;1.5;2.5;3.5]]
[[+ step=6 | text="5. Queues"]]
Five: queues. The external J M S set-up on the old application server is gone. Use the built-in provider, register an external one, or move to Kafka. Test: a message goes in and comes out, and an error lands in Message Reprocessing.
[[+ step=7 | text="6. Certificates"]]
Six: certificates. Partner chains move into the Manage workspace. Test: every outbound H T T P S call completes a handshake.
[[+ step=8 | text="7. Outbound addresses"]]
Seven: outbound addresses. Calls now leave from the cluster's egress addresses. Test: each partner's firewall accepts them.
[[+ step=9 | text="8. Files"]]
And eight: files. Folders on a server become shared storage or object storage. Test: an import and an export round-trip through the new location.
[[T13 checklist | id=S10 | family=drawn | text="Also on the list, if they apply" | items="RMI clients: not supported, replace; Direct database access from partners: review; Removed user-management APIs in 9.2: rewrite provisioning; Encrypted endpoint passwords: re-enter or carry the keys" | motion="four extra cards tick in beneath the board" | sfx=tick]]
And four more if they apply to you. Old remote method calls from Java clients aren't supported, so those clients need replacing. Partners reading the database directly need a review, because the database now sits behind the cluster. In nine point two, the deprecated user-management interfaces are reported as removed, so provisioning scripts need rewriting. And encrypted endpoint passwords only survive if the encryption keys come with the database.
[[KT kinetic | id=S10b | family=drawn | layout=kt_block | text="Recompile is not the same as works." | motion="a green 'build passed' badge, then a red runtime error ticks beneath it"]]
A word on Java, because it hides the most work. A clean recompile isn't proof.
[[PH photo | id=P01 | family=photo | layout=photo_frame | text="A clean build is not proof" | photo="Laptop screen with blurred code and a build log, coffee mug beside, no logos" | query="laptop code build screen blurred" | kw="developer laptop code; programming screen blurred" | src="Pexels or Unsplash" | fallback="drawn: a green build-passed badge with a red runtime error beneath" | motion="slow push-in; caption"]]
Practitioners report the usual breaks at this jump: packages that moved names, older libraries that need upgrading, stricter defaults for secure connections, and APIs removed from Java itself. So the test for item four is running every custom class against real messages, not just building it.

---

## 3. The 200 that was a login page

#part 2
[[CW chapter_wipe | id=S11 | family=drawn | chapter=3 | text="The 200 that was a login page" | hold=0.6 | sfx=whoosh | motion="0.6 s red-to-green stamp"]]
[[T12 code_diff | id=S12 | family=drawn | layout=code_swap | lang=http | text="Expected JSON. Got HTML." | motion="left: the request with a session cookie; right: the response, status 200 in green, body begins with an HTML login form; the content type highlights red" | label="Illustrative" | beats=1.0;2.5;4.0]]
**NARRATION:** One break doesn't look like a break at all. A partner's test call comes back two hundred, OK. The partner marks it green. But the body isn't data. It's the single sign-on login page, because the call was sent with a browser session instead of a key, and the identity provider politely redirected it.
[[T11 pitfall | id=S13 | family=drawn | text="Pitfall: trusting the status code" | fix="Fix: check the content type and parse the body" | motion="green 200 badge cracks; card flips to the fix: content type must be JSON, body must parse"]]
It passed three rounds of partner testing like that, and failed on the first real day, when the session expired overnight. So every test in the break list checks two more things than the status code: the content type is J S O N, and the body actually parses.
[[V1 slide | id=V02 | family=slide | layout=v1_boxes | text="Three checks, every test" | boxes="Status: 200; Content type: JSON; Body parses; Any miss: fail" | highlight="Content type: JSON" | motion="three check boxes enter left to right, each ticking; the fourth box flashes red, then settles" | beats=0.5;1.3;2.1;2.9]]
It's the same lesson as bulk calls. Two hundred tells you the conversation happened, not that it went well.

---

## 4. Before and after, side by side

[[CW chapter_wipe | id=S14 | family=drawn | chapter=4 | text="Before and after" | hold=0.6 | sfx=whoosh | motion="0.6 s red-to-green stamp"]]
[[T07 comparison | id=S15 | family=drawn | text="One query, two platforms" | cols="Maximo 7.6.1.x; Maximo Application Suite 9" | rows="Address: server name, legacy path / the Manage route, JSON API; Login: password header or URL / API key header; Fields: everything / named in the select; Result: XML or JSON / JSON, lean" | motion="two request cards slide in; each changed element highlights as the row is read" | beats=1.0;2.5;4.0;5.5]]
**NARRATION:** Here's the same query on both sides. The old call goes to the server's own name, on the legacy path, with a password in a header or in the address. The new call goes to the Manage route, on the JSON A P I, with a key in a header, and names the fields it wants. Four changes in one line. Most partners can make them in a day, and test them in another.
[[PH photo | id=P02 | family=photo | layout=photo_band | text="Two days in someone else's calendar" | photo="Open-plan office seen from above, desks and screens, people too small to identify" | query="open plan office from above" | kw="office overhead view; open plan office desks" | src="Pexels or Pixabay" | fallback="drawn: a partner calendar with two days highlighted far ahead" | motion="Ken Burns slow pan; band caption"]]
Getting those two days into their calendar is the hard part.
[[T15 challenger | id=S16 | family=drawn | who=CHALLENGER | text="Can't we keep the old address and translate behind it?" | motion="question card slides in from the right; words appear with the voice"]]
**CHALLENGER:** Can't we just keep the old address, and translate requests behind it?
[[T03 pip | id=S17 | family=drawn | pip=Mark | main="a shim box between partner and Manage, labelled 'temporary', with an expiry date and an owner tag" | text="A shim needs an end date" | motion="Mark PiP lower left; the shim draws; an expiry tag clips on" | beats=1.0;2.5]]
**MARK:** Sometimes, for a partner who truly can't change in time. A gateway can map an old path to the new one and swap a stored key for the old login.
[[V1 slide | id=V03 | family=slide | layout=v1_boxes | text="A shim is temporary" | boxes="Old path mapped to new; Stored key swapped in; Owner and end date; Row in the catalogue" | highlight="Owner and end date" | motion="boxes chain left to right; an expiry tag clips onto the third box; the fourth box ticks" | beats=0.5;1.3;2.1;2.9]]
But it keeps an insecure pattern alive, so treat it as temporary: an owner, an end date, and a row in the catalogue.

---

## 5. Scoring the impact

[[CW chapter_wipe | id=S18 | family=drawn | chapter=5 | text="Scoring the impact" | hold=0.6 | sfx=whoosh | motion="0.6 s red-to-green stamp"]]
[[T10 risk_heatmap | id=S19 | family=drawn | text="Twelve interfaces × eight break areas" | motion="a grid: interfaces as rows, break areas as columns; cells fill as each interface is assessed; the scanner row fills almost entirely red" | illustrative=true | tag="Synthetic example" | beats=1.0;2.5;4.0;5.5]]
**NARRATION:** Now cross the two lists: twelve interfaces down the side, eight break areas across the top. For each cell, ask one thing: does this break apply to this interface? Most rows have two or three hits. The scanner had six.
[[T09 chart | id=S20 | family=drawn | layout=chart_stack | text="Where the rework lands" | motion="stacked bars per break area, coloured by who does the work: partner or your team; authentication and addresses are mostly partner; Java and queues mostly yours" | illustrative=true | tag="Synthetic example" | beats=1.0;2.5;4.0]]
Then colour each hit by who does the work. That picture is the plan. In this synthetic estate, most of the work sat with partners: about forty-three person-days against your thirty-five, in keys, paths, addresses and certificates. Your own team carried the Java rebuild, the queues and the storage. Which means your project's end date is mostly in other people's hands.
[[V1 slide | id=V04 | family=slide | layout=v1_boxes | text="Fix in this order" | boxes="1. Highest business impact; 2. Longest partner lead time; 3. Everything else; Reviewed weekly" | highlight="2. Longest partner lead time" | motion="three numbered boxes drop in as a podium; a highlight bar moves 1, 2, 3; a small loop box marks the weekly review" | beats=0.5;1.4;2.3;3.2]]
Fix in this order: the rows with the highest business impact first, then the rows where the partner's lead time is longest, then everything else.

---

## 6. The architecture, before and after

[[CW chapter_wipe | id=S20a | family=drawn | chapter=6 | text="The architecture, before and after" | hold=0.6 | sfx=whoosh | motion="0.6 s red-to-green stamp"]]
[[T04 architecture | id=S20b | family=drawn | layout=arch_morph | text="From server to cluster" | motion="old picture: application server, external queue manager, a file share, partners calling a server name; each block morphs as named into the new picture: route, in-cluster queue or Kafka, shared storage, egress gate" | beats=1.0;2.5;4.0;5.5;7.0]]
**NARRATION:** It helps to see the whole picture move once.
[[+ step=2 | text="Server name → route"]]
Partners used to call a server by name. Now they call a route into the cluster.
[[+ step=3 | text="External queue manager → built-in provider or Kafka"]]
Queues used to live in an external queue manager. Now they're the built-in provider, an external one you register, or Kafka.
[[+ step=4 | text="File share → shared or object storage"]]
Files used to sit on a server's disk. Now they're on shared storage or object storage, mounted into Manage.
[[+ step=5 | text="Fixed server address → egress addresses"]]
And outbound calls used to leave from one fixed server. Now they leave through the cluster's egress addresses.
[[PH photo | id=S20c | family=photo | layout=photo_full | text="The letter every partner gets" | photo="Desk with a printed one-page letter and a pen, a laptop closed beside it" | kw="printed letter pen desk; one page letter office" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption" | query="printed letter pen desk" | fallback="drawn plate: Desk with a printed one-page letter and a pen, a laptop closed beside it"]]
Every one of those changes lands in one letter to each partner. The new address. The header and how the key will reach them, never by email in plain text. Your new outbound addresses to allow-list. The certificate chain you'll present. The test window, the deadline, and a named contact. One page. If it takes more, the partner will read none of it.
[[KT kinetic | id=S20d | family=drawn | layout=kt_center | text="One page. Sent in week one." | motion="a single page folds into an envelope; week-one stamp"]]
One page, sent in week one.

---

## 7. The partner calendar is the critical path

#part 3
[[CW chapter_wipe | id=S21 | family=drawn | chapter=7 | text="The partner calendar is the critical path" | hold=0.6 | sfx=whoosh | motion="0.6 s red-to-green stamp"]]
[[T14 timeline | id=S22 | family=drawn | text="Twelve partners, one cutover date" | steps="Week 1: letters out; Week 3: test environment open; Weeks 4-10: partner change windows; Week 11: last partner proven; Week 12: cutover" | motion="a Gantt-style strip per partner; each partner bar sits at a different place; the scanner vendor's bar ends in week 11 and glows amber; the cutover flag snaps to the end of the longest bar" | beats=1.0;2.5;4.0;5.5;7.0]]
**NARRATION:** So build the plan around partners, not around your own tasks.
[[+ step=2 | text="Letters out in week one"]]
In week one, every partner gets a letter: what changes for them, what you need, and by when.
[[+ step=3 | text="A test environment they can reach"]]
By week three, they need a test environment they can reach, with their own key.
[[+ step=4 | text="Change windows: theirs, not yours"]]
Then each partner changes in its own window, and proves it in your test environment before the window closes. Some take a week. A packaged product's vendor may need two months and a paid change.
[[+ step=5 | text="Cutover follows the last partner"]]
The cutover date falls after the last partner is proven, not before. Here, that was the scanner vendor, in week eleven.
[[PH photo | id=S23 | family=photo | layout=photo_split | text="Ask in week one" | photo="Envelope with a printed letter half out, on a desk next to a calendar, no names readable" | kw="letter envelope calendar desk; business letter desk" | src="Pexels or Unsplash" | motion="slow push-in; caption" | query="letter envelope calendar desk" | fallback="drawn plate: Envelope with a printed letter half out, on a desk next to a calendar, no names readable"]]
If you ask in week ten, the answer is next quarter, and your Go-Live moves with it.

---

## 8. The drain plan

[[CW chapter_wipe | id=S24 | family=drawn | chapter=8 | text="The drain plan" | hold=0.6 | sfx=whoosh | motion="0.6 s red-to-green stamp"]]
[[T08 metric | id=S25 | family=drawn | layout=metric_cards | text="Cutover night: queues to zero" | motion="three counters run down in sync with a timer: inbound queue 214 → 0; outbound queue 96 → 0; Message Reprocessing 3 → 0 (decided); timer stops at 00:47" | illustrative=true | tag="Synthetic example" | sfx=tick | beats=1.0;2.5;4.0;5.5]]
**NARRATION:** Cutover night has one integration question: what's still in the queues? Anything left in the old system's queues when you switch is either lost or sent twice. So drain them on a timetable.
[[T05 migration_path | id=S26 | family=drawn | layout=lanes | text="Drain, count, switch, reopen" | steps="Stop partners sending; Drain inbound to zero; Drain outbound to zero; Decide every error; Count both sides; Switch; Reopen one partner at a time" | motion="steps light in sequence on a timer; counters beside each step reach zero; the switch step flips green" | beats=1.0;2.0;3.0;4.0;5.0;6.0;7.0]]
Ask partners to stop sending at an agreed minute. Let inbound queues drain to zero. Let outbound queues deliver everything. Decide every message left in Message Reprocessing: fix, resubmit or drop, and write the decision down.
[[PH photo | id=P03 | family=photo | layout=photo_full | text="Count both sides, then switch" | photo="Empty loading bay at night under floodlights, shutters half open, no people" | query="empty loading bay night floodlights" | kw="loading dock night; warehouse bay floodlight" | src="Pexels or Pixabay" | fallback="drawn: two counters, sent and received, matching at zero" | motion="Ken Burns 100 to 107%; caption"]]
Count what each side sent and received. Only then switch, and reopen partners one at a time, starting with the one you trust most.
[[KT kinetic | id=S27 | family=drawn | layout=kt_center | text="Zero, counted, written down." | motion="three words stamp in, each with a tick"]]
Zero, counted, and written down. And rehearse it. Run the drain twice in a full dress rehearsal, with real partners on their test systems, and time every step.
[[PH photo | id=P04 | family=photo | layout=photo_split | text="Rehearse it twice" | photo="Empty theatre stage under work lights, seats in the dark" | query="empty theatre stage work lights" | kw="empty stage rehearsal; theatre stage lights" | src="Pexels or Unsplash" | fallback="drawn: a timeline run twice, the first with three red flags, the second clean" | motion="slow push-in; caption"]]
The first rehearsal always finds something: a partner who can't pause, a queue nobody can see, a count that doesn't match. The second proves the fixes. In the synthetic rehearsal, the first drain took ninety minutes against a plan of fifty. The second took forty-eight. On the night itself, nothing should happen for the first time.
[[T15 challenger | id=S28 | family=drawn | who=CHALLENGER | text="What if a partner can't stop sending?" | motion="question card slides in from the left; words appear with the voice"]]
**CHALLENGER:** And if a partner can't stop sending?
[[T03 pip | id=S29 | family=drawn | pip=Mark | main="a partner arrow redirected into a holding queue during the switch, then replayed into the new system with idempotency keys" | text="Hold, then replay" | motion="Mark PiP lower right; arrow bends into a holding tray; tray empties into the new system" | beats=1.0;2.5]]
**MARK:** Then hold its messages outside both systems, on a gateway or a holding queue, and replay them into the new one after the switch.
[[V1 slide | id=V05 | family=slide | layout=v1_boxes | text="Hold, then replay" | boxes="Partner keeps sending; Holding queue outside both systems; Replay after the switch; Keys stop duplicates" | highlight="Keys stop duplicates" | motion="message boxes stack into a holding box, then stream out into the new system box; a key icon stamps each" | beats=0.5;1.4;2.3;3.2]]
That only works if the messages carry keys, so the replay can't create duplicates. Which is one more reason the patterns episode insisted on them.

---

## 9. Hypercare: the first two weeks

#part 4
[[CW chapter_wipe | id=S30 | family=drawn | chapter=9 | text="Hypercare: the first two weeks" | hold=0.6 | sfx=whoosh | motion="0.6 s red-to-green stamp"]]
[[T06 matrix | id=S31 | family=drawn | text="Hypercare service levels" | cols="Normal; Hypercare" | rows="Error alert to response: 30 minutes / 10 minutes; Message Reprocessing reviewed: daily / every two hours; Daily counts compared: critical interfaces / all interfaces; Partner check-in: on request / daily, ten minutes" | motion="grid builds; the hypercare column fills amber" | beats=1.0;2.5;4.0;5.5]]
**NARRATION:** For two weeks after cutover, tighten everything. Respond to integration alerts in ten minutes, not thirty. Review Message Reprocessing every two hours. Compare daily counts for every interface, not just the critical ones. And hold a ten-minute call with partners each morning. Most problems in hypercare aren't failures. They're differences: a field that's now empty, a date in a new time zone, a status that arrives a few minutes later than before.
[[PH photo | id=S32 | family=photo | layout=photo_band | text="Differences, not failures" | photo="Two printed reports side by side on a desk with a highlighter, numbers unreadable" | kw="two reports side by side highlighter; comparing documents desk" | src="Pexels or Unsplash" | motion="Ken Burns; band caption" | query="two reports side by side highlighter" | fallback="drawn plate: Two printed reports side by side on a desk with a highlighter, numbers unreadable"]]
Keep the old system readable, not writable, for those two weeks, so anyone can compare a record before and after in seconds.
[[KT kinetic | id=S33 | family=drawn | layout=kt_block | text="Read-only old. Watched new." | motion="old system icon gets a padlock; new system icon gets an eye"]]
Old system read-only. New system watched closely.
[[V1 slide | id=V06 | family=slide | layout=v1_boxes | text="Close hypercare formally" | boxes="Every difference explained; Every shim dated; Old keys and users revoked; Catalogue updated" | highlight="Old keys and users revoked" | motion="four boxes tick in one by one; a final switch-off box slides in and turns grey" | beats=0.5;1.4;2.3;3.2]]
At the end of the two weeks, close hypercare formally: every difference explained or fixed, every temporary shim with its end date confirmed, every old key and integration user revoked on the old system, and the catalogue updated with the new routes, users and expiry dates. Then, and only then, switch the old system off.

---

## 10. Recap

#part 5
[[CW chapter_wipe | id=S34 | family=drawn | chapter=10 | text="Recap" | hold=0.6 | sfx=whoosh | motion="0.6 s red-to-green stamp"]]
[[T02 presenter | id=S35 | family=drawn | slot=[MARK ON SCREEN] | layout=recap, Mark left, the break board right with every card restamped FIXED | text="Five things to keep" | motion="cards restamp green one by one as each point is named" | beats=1.0;2.0;3.0;4.0;5.0]]
**MARK:** Five things to keep. Search the logs before you trust the list. Work through the break list, one test per item, and check the body, not just the status code. Score every interface against every break, and colour the work by who does it. Plan around partner calendars, and ask in week one. And drain every queue to zero, counted and written down, before you switch.
[[KT kinetic | id=S36 | family=drawn | layout=kt_plate | text="Logs. Tests. Partners. Zero." | motion="four words stamp in sequence on a plate"]]
That's the series. Logs, tests, partners, zero.
[[PH photo | id=S37 | family=photo | layout=photo_frame | text="Start with the inventory" | photo="Notebook open to a hand-drawn table, pen resting on it, morning light" | kw="notebook table pen morning; handwritten list desk" | src="Pexels or Unsplash" | motion="teaser: slow push-in; caption 'Back to the start: the series guide and the day-one inventory'" | query="notebook table pen morning" | fallback="drawn plate: Notebook open to a hand-drawn table, pen resting on it, morning light"]]
If you're starting now, go back to the series guide and run the day-one inventory this week. It takes an afternoon, and it's the afternoon the rest of the plan depends on.
[[EC end_card | id=S38 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | pointers="Playlist: Maximo Application Suite 9 Integration; Break list, impact sheet and drain plan on scaitechs.com" | disclaimer="Indicative information only. Examples are synthetic. Validate with IBM documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="elements slide in staggered; music rises"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated, and every example is synthetic. Test every change against your own release.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S05:
    code: |
      # run on copies of the old front-end access logs (illustrative)
      $ grep -h "/maxrest/" access*.log | awk '{print $1}' | sort | uniq -c | sort -rn
          8812 10.20.4.15
          2930 10.20.4.22
           ...
          35040 10.31.8.77      <- 12th caller (every 15 min, all year)
      $ grep -hE "_lid=|_lpwd=" access*.log | awk '{print $1}' | sort | uniq -c
          35040 10.31.8.77
      $ grep -hE "/maximo/(oslc|api)/" access*.log | awk '{print $1}' | sort | uniq -c | sort -rn
  S12:
    code: |
      GET /maximo/api/os/mxapiinventory?lean=1
      Cookie: <browser session>
      ---
      HTTP/1.1 200 OK
      Content-Type: text/html
      <!DOCTYPE html><html><head><title>Sign in</title> ...
  S19:
    axes: {rows: "12 interfaces", cols: "auth; legacy path; object structure auth; custom Java; queues; certificates; egress; files"}
    points: "synthetic; most rows 2-3 hits; scanner row 6 hits"
  S20:
    groups: ["Auth", "Legacy path", "OS auth", "Java", "Queues", "Certificates", "Egress", "Files"]
    series:
      - {name: "Partner work (days)", values: [16, 12, 0, 0, 2, 5, 7, 1]}
      - {name: "Your team (days)", values: [3, 2, 4, 10, 8, 2, 1, 5]}
    note: "synthetic"
  S25:
    counters:
      - {label: "Inbound queue", from: 214, to: 0, colour: green}
      - {label: "Outbound queue", from: 96, to: 0, colour: green}
      - {label: "Message Reprocessing (decided)", from: 3, to: 0, colour: amber}
      - {label: "Elapsed", value: "00:47", colour: slate}
  S31:
    columns: ["Normal", "Hypercare"]
    rows:
      - ["Error alert to response", "30 minutes", "10 minutes"]
      - ["Message Reprocessing reviewed", "daily", "every two hours"]
      - ["Daily counts compared", "critical interfaces", "all interfaces"]
      - ["Partner check-in", "on request", "daily, ten minutes"]
```
