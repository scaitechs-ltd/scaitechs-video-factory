---
title: "Maximo Integration series trailer: scene cues v4 (Visual Standard v3 engine format)"
episode_key: a2_int_ep00
series: "Maximo Application Suite 9 Integration"
presenter: Mark (AI-generated presenter, labelled on screen)
challenger: "Challenger" (placeholder voice and card, no name, no face)
clearance: public
author: Flavio Negri
format: "series trailer, about 4 minutes (short-format rules: runtime 3-5 min, challenger cards >= 1)"
identity: "opening = 'green dashboard, rising queue' split screen; hero diagram = five doors into Manage; chapter card = slate-amber; motif = queue ticks"
narration_parts: 3
---

# Maximo Application Suite 9 Integration: the series in four minutes

**Accent colour:** amber #F2A900 on deep navy #0B1726 (this series), alert red #C62828, healthy green #2E7D32. Fonts Inter / JetBrains Mono. No episode numbers on screen. Product names in full on screen. All scenarios are synthetic and carry the tag "Synthetic example".

## How to read this file
- Visual families (brief addendum, 22 Dec): every scene carries `family=drawn | photo | slide`. Never more than two scenes of one family in a row; photo scenes are real stock photos with slow Ken Burns (`query=` is the stock search, `fallback=` the drawn illustration if no photo fits; no faces, no logos); `slide` scenes (`V1 slide`, layout `v1_boxes`) are version-1-style multi-box slides, animated: boxes enter one by one, the highlight moves, boxes slide or scale. Engine note: renderer/v3 has no `slide` class yet; until one is added, `director.classify` falls back to Kinetic for these scenes.
- Cue lines `[[...]]` are stripped before narration. `[[+ ...]]` is a build step aligned to the first word after it.
- `#part N` lines mark the narration part boundaries (one recorded audio part each).
- Speakers: NARRATION and MARK are Mark's voice; CHALLENGER is the placeholder viewer voice.

---

## 0. Cold open

#part 1
[[T01 hook_burst | id=S01 | family=drawn | text="All green. Nothing arrives." | broll="Split screen drawn plate: left, an operations dashboard with every tile green; right, a queue-depth counter climbing in amber" | kw="dashboard monitor night office; server status lights" | src="Pexels or Pixabay" | motion="frame 1: split screen; left tiles pulse green; right counter climbs 0 to 1,400 with ticks; words punch in at 1.2 s; at 3.6 s the left half desaturates" | beats=0.6;1.2;2.4;3.6 | sfx=tick | est="0:00-0:06"]]
**NARRATION:** Every pod is green. The smoke tests passed. And since Saturday night, not one order has reached finance.
[[TS title_slide | id=S02 | family=drawn | text="Maximo Integration, after the move" | series="Maximo Application Suite 9 Integration" | subtitle="Five episodes. The problems in the order they arrive." | motion="title slides up over the frozen split screen; amber underline draws; 4:00 chip" | beats=0.8;1.8 | est="0:06-0:09"]]
Here's how that happens, and how this series stops it.

---

## 1. The quiet weekend

[[CW chapter_wipe | id=S03 | family=drawn | chapter=1 | text="The quiet weekend" | hold=0.6 | sfx=whoosh | motion="0.6 s slate-amber diagonal wipe; chapter bar updates"]]
[[PH photo | id=S04 | family=photo | layout=photo_split | text="Mark, AI-generated presenter" | lower_third="Mark · AI-generated presenter · SCAITECHS Academy" | photo="Wall of monitors in an operations room showing green status tiles, screens blurred, no people" | query="operations room wall monitors green status" | kw="network operations centre screens; monitoring wall" | src="Pexels or Pixabay" | fallback="drawn plate: a wall of green tiles beside an amber queue icon" | motion="Ken Burns 100 to 106%; AI label and lower third slide in"]]
**MARK:** I'm Mark, an AI-generated presenter.
[[PH photo | id=S05 | family=photo | layout=photo_full | text="Cutover weekend" | photo="Empty open-plan office at night, chairs pushed in, one monitor glowing" | kw="empty office night monitor; office after hours" | src="Pexels or Unsplash" | tag="Synthetic example" | motion="Ken Burns 100 to 107%; lower-left caption 'Saturday 18:00: everyone goes home'" | query="empty office night monitor" | fallback="drawn plate: Empty open-plan office at night, chairs pushed in, one monitor glowing"]]
Picture a cutover weekend. Manage is live on Maximo Application Suite 9, every check has passed, and the team goes home on Saturday evening.
[[KT kinetic | id=S05b | family=drawn | layout=kt_center | text="Monday, 08:00." | motion="clock digits roll from Sat 18:00 to Mon 08:00; amber"]]
Monday, eight in the morning.
[[T08 metric | id=S06 | family=drawn | layout=metric_cards | text="One bad message. One stopped queue." | motion="clock card shows Sat 21:12; message counter ticks from 0 to 1,400; a single red envelope sits at the front of the queue" | illustrative=true | tag="Synthetic example" | sfx=tick | beats=1.0;2.5;4.0]]
Finance has nothing. One malformed message stopped a sequential queue at twelve minutes past nine on Saturday night,
[[V1 slide | id=V01 | family=slide | layout=v1_boxes | text="One message at the front" | boxes="Sat 21:12: one bad message; Sequential queue stops; 1,400 orders behind it; Mon 08:00: finance has nothing" | highlight="Sequential queue stops" | motion="a red message box lands at the front; a queue of grey boxes piles up behind it, scaling as the counter rises; the last box turns amber" | beats=0.5;1.4;2.3;3.2]]
and fourteen hundred orders have been waiting behind it ever since.
[[KT kinetic | id=S07 | family=drawn | layout=kt_stack | text="Nothing crashed. Nothing alerted." | motion="two lines stamp in; second line in amber" | sfx=tick]]
Nothing crashed. Nothing alerted.
[[T11 pitfall | id=S08 | family=drawn | text="Pitfall: watching pods, not queues" | fix="Fix: alert on queue depth and error count" | motion="pod tiles stay green; card shakes once and flips to the blue fix"]]
The dashboards watched the pods, and nobody watched the queue.

---

## 2. What changes underneath

[[CW chapter_wipe | id=S09 | family=drawn | chapter=2 | text="What changes underneath" | hold=0.6 | sfx=whoosh | motion="0.6 s slate-amber diagonal wipe"]]
[[PH photo | id=P01 | family=photo | layout=photo_full | text="Same framework. New surroundings." | photo="Long data-centre aisle with server racks and blue status lights, no logos" | query="server racks blue light data centre aisle" | kw="data centre aisle; server racks blue" | src="Pexels or Pixabay" | fallback="drawn: an application server block morphing into a cluster outline" | motion="Ken Burns slow dolly forward; caption"]]
**NARRATION:** The integration framework you know survives the move: object structures, enterprise services, publish channels. What changes is everything around it.
[[T04 architecture | id=S10 | family=drawn | layout=arch_morph | text="Same framework. New surroundings." | motion="old picture: application server, external queue, password header; blocks morph one by one into the new picture as each is named" | beats=1.0;3.0;5.0;7.0;9.0]]
[[+ step=2 | text="Password header → API key"]]
Passwords in request headers give way to API keys.
[[+ step=3 | text="Trust store → workspace certificates"]]
Partner certificates move into the workspace trust store.
[[+ step=4 | text="New outbound addresses"]]
Outbound calls leave from new cluster addresses that no partner has allow-listed.
[[+ step=5 | text="Custom Java rebuilt for Java 25"]]
And custom Java has to be rebuilt for the new Java level: Java twenty-five in the latest releases.
[[T12 code | id=S11 | family=drawn | layout=code_editor | lang=http | text="It looks like a secret. It isn't." | motion="a legacy request types in; the MAXAUTH value highlights amber, then decodes letter by letter to 'intuser:Winter2019'; a red 'refused' stamp lands" | label="Illustrative, synthetic credentials" | beats=1.5;3.5;5.0]]
Here's a header many older clients still send. It looks like a secret.
[[V1 slide | id=V02 | family=slide | layout=v1_boxes | text="Base64 is not a secret" | boxes="MAXAUTH: aW50dXNlcjpXaW50ZXIyMDE5; base64 -d; intuser:Winter2019; Refused by the new platform" | highlight="intuser:Winter2019" | motion="boxes chain left to right; the encoded box unscrambles letter by letter into the third box; a red refused stamp lands on the fourth" | beats=0.5;1.3;2.1;2.9]]
It's only Base64, anyone can decode it, and the new platform refuses it.
[[KT kinetic | id=S12 | family=drawn | layout=kt_plate | text="Every partner moves on its own timetable." | motion="words on a plate; five small calendars flip at different speeds"]]
And every partner moves on its own timetable, not yours.
[[PH photo | id=S12b | family=photo | layout=photo_band | text="Some partners need a quarter" | photo="Wall planner calendar with coloured sticky notes, shallow focus, no names readable" | kw="wall planner sticky notes; office calendar wall" | src="Pexels or Unsplash" | motion="slow pan left; band caption" | query="wall planner sticky notes" | fallback="drawn plate: Wall planner calendar with coloured sticky notes, shallow focus, no names readable"]]
Some can change in a week. Others need a quarter, a contract variation and their own change board.

---

## 3. Five doors into Manage

#part 2
[[CW chapter_wipe | id=S13 | family=drawn | chapter=3 | text="Five doors into Manage" | hold=0.6 | sfx=whoosh | motion="0.6 s slate-amber diagonal wipe"]]
[[T04 architecture | id=S14 | family=drawn | layout=arch_map | text="Five doors into Manage" | motion="hero diagram: Manage in the centre; five doors open one by one as named, each with its own colour and a moving packet" | beats=1.0;2.5;4.0;5.5;7.0]]
**NARRATION:** Data now reaches Manage through five doors.
[[+ step=2 | text="REST API"]]
The REST API, for calls that need an answer now.
[[+ step=3 | text="MIF queues"]]
Integration framework queues, for work that can wait its turn.
[[+ step=4 | text="Kafka topics"]]
Kafka topics, for high volume and replay.
[[+ step=5 | text="File imports"]]
File imports, for loads and spreadsheets.
[[+ step=6 | text="MCP server (new in 9.2)"]]
And new in nine point two, a model context protocol server that lets AI agents read and act in Manage.
[[PH photo | id=S15 | family=photo | layout=photo_split | text="A new kind of caller" | photo="Hands on a laptop keyboard with a chat interface blurred on screen, no logos" | kw="laptop chat interface blurred; ai assistant screen" | src="Pexels or Unsplash" | motion="slow pan right; caption slides in" | query="laptop chat interface blurred" | fallback="drawn plate: Hands on a laptop keyboard with a chat interface blurred on screen, no logos"]]
That last door matters. An AI agent with a key is an integration user, and it needs the same owner, limits and audit trail as any other.
[[KT kinetic | id=S15b | family=drawn | layout=kt_block | text="Its own key. Never a person's." | motion="key icon splits from a user badge; words stack"]]
Give it its own key, never a person's.
[[T09 chart | id=S16 | family=drawn | layout=chart_duo | text="Who calls Manage? (synthetic estate)" | motion="paired bars grow per door: callers listed in the old inventory versus callers found in logs and by asking people; the gap glows amber" | illustrative=true | tag="Synthetic example" | beats=1.0;2.5;4.0]]
In our synthetic inventory, the list said twenty. Logs and a few conversations brought it to thirty-four.
[[V1 slide | id=V03 | family=slide | layout=v1_boxes | text="Listed versus found" | boxes="On the list: 20; Found in the logs: +11; Found by asking people: +3; Real total: 34" | highlight="Real total: 34" | motion="three boxes stack upward like bricks; a total box slides in and the number rolls to 34" | beats=0.5;1.3;2.1;2.9 | tag="Synthetic example"]]
That gap is where Go-Live goes wrong.

---

## 4. The route through the series

[[CW chapter_wipe | id=S17 | family=drawn | chapter=4 | text="The route through the series" | hold=0.6 | sfx=whoosh | motion="0.6 s slate-amber diagonal wipe"]]
[[T14 timeline | id=S18 | family=drawn | text="Five episodes, in the order the problems arrive" | steps="MIF, REST or MxLoader; Patterns that hold up; Secure data exchange; Lightweight governance; What breaks in the move" | motion="line draws left to right; each stop opens a two-second teaser frame from that episode as it is named" | beats=0.8;2.5;5.0;7.5;10.0]]
**NARRATION:** Five episodes, in the order the problems arrive.
[[+ step=2 | text="An HTTP 200 hiding three failed records"]]
Choosing between MIF, REST and MxLoader, and the HTTP two hundred that hides three failed records.
[[+ step=3 | text="Kafka doesn't delete. It forgets."]]
Patterns that hold up, and why Kafka never deletes your message: it forgets it.
[[+ step=4 | text="The key nobody owns"]]
Secure exchange, and the four-year-old key nobody can find the owner of.
[[+ step=5 | text="20 interfaces became 34"]]
Governance, and the morning twenty interfaces became thirty-four.
[[+ step=6 | text="The caller nobody listed"]]
And what breaks in the move,
[[PH photo | id=P03 | family=photo | layout=photo_frame | text="The caller nobody listed" | photo="Handheld barcode scanner resting on warehouse shelving, no brand marks" | query="handheld barcode scanner warehouse shelf" | kw="warehouse scanner; barcode scanner shelf" | src="Pexels or Pixabay" | fallback="drawn: a log line turning red with an unknown address" | motion="slow push-in; caption"]]
starting with the caller nobody listed.
[[T15 challenger | id=S19 | family=drawn | who=CHALLENGER | text="Can't we just test it all at the end?" | motion="question card slides in from the right; words appear with the voice; music dips"]]
**CHALLENGER:** Can't we just test all of it at the end?
[[T03 pip | id=S20 | family=drawn | pip=Mark | main="partner calendar: three partners with change windows six, eight and eleven weeks out; today's date marker far to the left" | text="Test at the end. Fix early." | motion="Mark PiP lower right; calendar bars draw; a red line marks Go-Live inside the longest window" | beats=1.0;2.5]]
**MARK:** You can test at the end. You can't fix at the end.
[[PH photo | id=P02 | family=photo | layout=photo_band | text="Weeks, not days" | photo="Stack of printed change-request forms with a pen on a meeting table, text unreadable" | query="paperwork stack pen meeting table" | kw="forms stack desk; change request paperwork" | src="Pexels or Unsplash" | fallback="drawn: three partner calendars with change windows weeks apart" | motion="slow push-in; band caption"]]
Partners need weeks to change a key, a URL or a certificate.
[[T05 migration_path | id=S20b | family=drawn | layout=lanes | text="Each partner is a small migration" | steps="Old route; Test route; New route; Switch date" | motion="three partner lanes draw; tokens move through four stations at different speeds; the slowest lane glows amber" | beats=1.0;2.5;4.0;5.5]]
So plan each partner as its own small migration: old route, test route, new route, and a date to switch.
[[KT kinetic | id=S20c | family=drawn | layout=kt_stack | text="The inventory starts now." | motion="words stamp in; a clipboard icon ticks"]]
Which means the inventory starts now, not in testing.

---

## 5. What good looks like

#part 3
[[CW chapter_wipe | id=S21 | family=drawn | chapter=5 | text="What good looks like" | hold=0.6 | sfx=whoosh | motion="0.6 s slate-amber diagonal wipe"]]
[[PH photo | id=S21b | family=photo | layout=photo_frame | text="Same weekend, second take" | photo="Operations desk at night with one person checking a phone alert, face not visible" | kw="phone alert desk night; on call engineer phone" | src="Pexels or Unsplash" | tag="Synthetic example" | motion="Ken Burns 100 to 106%; framed photo tilts in" | query="phone alert desk night" | fallback="drawn plate: Operations desk at night with one person checking a phone alert, face not visible"]]
**NARRATION:** Now run the same weekend again, with the work done. Same partner, same bad message, same Saturday night.
[[T13 checklist | id=S22 | family=drawn | text="Every interface, five answers" | items="A route, with a reason; A named owner; An alert on the queue, not the pod; A key with an expiry; A regression test after every update" | motion="items tick on the spoken word; progress ring fills amber to green" | sfx=tick]]
By the end of the series, every interface should have five answers. A route, with a reason. A named owner. An alert on the queue, not just the pod. A key with an expiry date. And a regression test that runs after every update.
[[T07 comparison | id=S23 | family=drawn | text="Monday morning, two ways" | cols="Without the five answers; With them" | rows="Who noticed: a supplier / an alert at 21:15; Time to fix: three days / twenty minutes; Orders delayed: 1,400 / 3" | motion="two columns slide in; right column numbers count down; merge arrow under both" | illustrative=true | tag="Synthetic example" | beats=1.0;2.5;4.0]]
Then the same Saturday night looks different. The alert fires three minutes after the bad message,
[[V1 slide | id=V04 | family=slide | layout=v1_boxes | text="Second take" | boxes="21:12: bad message; 21:15: alert fires; Message moved aside; 3 orders wait, not 1,400" | highlight="21:15: alert fires" | motion="four boxes enter on a timeline; a bell icon rings on the second; the fourth box counts down from 1,400 to 3" | beats=0.5;1.3;2.1;2.9 | tag="Synthetic example"]]
someone moves it aside, and three orders wait instead of fourteen hundred.

---

## 6. Close

[[CW chapter_wipe | id=S24 | family=drawn | chapter=6 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s slate-amber diagonal wipe"]]
[[T03 pip | id=S25 | family=drawn | pip=Mark | main="recap: five doors, five answers, the route bar with 'start here' on the first episode" | text="Start with: who waits?" | motion="Mark PiP lower left; recap tiles flip in; pin drops on the first stop" | beats=1.0;2.5]]
**MARK:** Start with the first episode. It begins with one question that decides almost every integration route: who is waiting for the answer?
[[KT kinetic | id=S26 | family=drawn | layout=kt_center | text="Who is waiting?" | motion="three words punch in, amber question mark lingers"]]
Keep the guide open beside your own interface list as you watch.
[[PH photo | id=S26b | family=photo | layout=photo_full | text="Your list. Your logs. One hour a week." | photo="Notebook, coffee and laptop on a desk in morning light, screen blurred" | kw="notebook laptop coffee morning desk" | src="Pexels or Unsplash" | motion="slow push-in" | query="notebook laptop coffee morning desk" | fallback="drawn plate: Notebook, coffee and laptop on a desk in morning light, screen blurred"]]
Bring the list, your access logs, and one hour a week.
[[EC end_card | id=S27 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | pointers="Next: MIF, REST API or MxLoader in Maximo Application Suite 9: Choosing the Route by Who Waits; Guide on scaitechs.com" | disclaimer="Indicative information only. Examples are synthetic. Validate with IBM documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="elements slide in staggered; music rises after the last word"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated, and every example is synthetic. Check IBM's documentation and test in your own environment.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S06:
    counters:
      - {label: "Queue stopped at (synthetic)", value: "Sat 21:12", colour: red}
      - {label: "Orders waiting by Monday 08:00", value: 1400, colour: amber}
  S11:
    code: |
      POST /maxrest/rest/os/MXPO HTTP/1.1
      MAXAUTH: aW50dXNlcjpXaW50ZXIyMDE5
      # base64 decode  ->  intuser:Winter2019   (synthetic)
      # Maximo Application Suite 9: refused. Use an API key header.
  S16:
    groups: ["REST", "MIF queues", "Files", "Other"]
    series:
      - {name: "On the inventory", values: [9, 6, 4, 1]}
      - {name: "Found in logs and by asking", values: [16, 6, 8, 4]}
    note: "synthetic estate, illustrative only"
  S23:
    columns: ["Without", "With"]
    rows:
      - {row: "Who noticed", Without: "a supplier", With: "an alert at 21:15"}
      - {row: "Time to fix", Without: "3 days", With: "20 minutes"}
      - {row: "Orders delayed", Without: 1400, With: 3}
```
