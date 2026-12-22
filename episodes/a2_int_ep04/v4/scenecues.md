---
title: "Lightweight integration governance: scene cues v4 (Visual Standard v3 engine format)"
episode_key: a2_int_ep04
series: "Maximo Application Suite 9 Integration"
presenter: Mark (AI-generated presenter, labelled on screen)
challenger: "Challenger" (placeholder voice and card, no name, no face)
clearance: public
author: Flavio Negri
identity: "opening = odometer counter 20 → 34 over a whiteboard list; hero diagram = 34-interface risk heat map; chapter card = teal index-card flip; motif = index-card grid"
structure_note: "Deliberately NOT version 1's order (catalogue → field blocks → spec → naming → versioning → monitoring → owners → board → start). New order is story-led: discovery → triage → a removal notice as the test → fields derived from incident questions → one row built → a meaning change → owners → the timed board → conventions on one screen → first 30 days."
narration_parts: 5
---

# Lightweight integration governance for Maximo Application Suite 9

**Accent colour:** teal #00897B and amber #F2A900 on deep navy #0B1726. Fonts Inter / JetBrains Mono. No episode numbers on screen. All organisations and figures synthetic, tagged "Synthetic example".

## How to read this file
- Visual families (brief addendum, 22 Dec): every scene carries `family=drawn | photo | slide`. Never more than two scenes of one family in a row; photo scenes are real stock photos with slow Ken Burns (`query=` is the stock search, `fallback=` the drawn illustration if no photo fits; no faces, no logos); `slide` scenes (`V1 slide`, layout `v1_boxes`) are version-1-style multi-box slides, animated: boxes enter one by one, the highlight moves, boxes slide or scale. Engine note: renderer/v3 has no `slide` class yet; until one is added, `director.classify` falls back to Kinetic for these scenes.
- Cue lines `[[...]]` are stripped before narration; `[[+ ...]]` is a build step aligned to the next spoken words.
- `#part N` marks the narration part boundaries.
- Speakers: NARRATION and MARK are Mark's voice; CHALLENGER is the placeholder viewer voice.

---

## 0. Cold open

#part 1
[[T01 hook_burst | id=S01 | family=drawn | text="We thought we had 20. We had 34." | broll="Drawn whiteboard with a hand-written list of twenty interfaces; an odometer counter in the corner rolls from 20 to 34; new sticky notes appear one by one" | kw="whiteboard sticky notes office; odometer counter" | src="drawn plate" | motion="counter ticks 20 → 34 with a click per step; sticky notes slap on in amber; words punch in at 3 s" | beats=0.5;1.5;3.0;4.0 | sfx=tick | est="0:00-0:07"]]
**NARRATION:** The whiteboard said twenty interfaces. Everyone agreed. Two weeks later the count was thirty-four, and three of the new ones moved money.
[[TS title_slide | id=S02 | family=drawn | layout=title_roadmap | text="Lightweight integration governance" | series="Maximo Application Suite 9 Integration" | subtitle="Find them, rank them, own them, in thirty days" | motion="roadmap chips: discover, triage, the removal test, one row, owners, the 30-minute board" | beats=0.8;1.6;2.4;3.2]]
This is how they found the other fourteen, and the smallest amount of governance that stopped it happening again.

---

## 1. Three places to look

[[CW chapter_wipe | id=S03 | family=drawn | chapter=1 | text="Three places to look" | hold=0.6 | sfx=whoosh | motion="0.6 s teal index-card flip"]]
[[PH photo | id=S04 | family=photo | layout=photo_frame | text="Mark, AI-generated presenter" | lower_third="Mark · AI-generated presenter · SCAITECHS Academy" | photo="Office whiteboard covered in sticky notes and a hand-drawn list, writing unreadable, no people" | query="whiteboard sticky notes office" | kw="whiteboard sticky notes; planning wall office" | src="Pexels or Unsplash" | fallback="drawn plate: a whiteboard list of twenty with new sticky notes" | motion="Ken Burns 100 to 106%; AI label and lower third slide in"]]
**MARK:** I'm Mark, an AI-generated presenter.
[[T09 chart | id=S05 | family=drawn | layout=chart_stack | text="Where the 34 were found" | motion="three stacked segments grow in sequence: configuration 20, traffic 11, people 3; total line at 34" | illustrative=true | tag="Synthetic example" | beats=1.0;2.5;4.0]]
The organisation in this synthetic case looked in three places. First, Manage's own configuration: external systems, enterprise services, publish channels, endpoints and the cron tasks that consume queues. A handful of read-only queries against the integration tables lists them in minutes, and the guide has them. That gave the twenty everyone knew. Second, traffic: gateway and proxy logs, grouped by caller. That added eleven, none of which used the integration framework at all. Third, people: one question to every department head. What would break for you if Maximo stopped answering for a day? That found the last three.
[[PH photo | id=S06 | family=photo | layout=photo_full | text="Callers nobody registered" | photo="Desk with a laptop showing a spreadsheet chart, a mobile phone and a tablet, screens blurred" | kw="laptop spreadsheet phone tablet desk; office devices desk" | src="Pexels or Unsplash" | tag="Synthetic example" | motion="Ken Burns 100 to 107%; three small labels pop on the devices" | query="laptop spreadsheet phone tablet desk" | fallback="drawn plate: Desk with a laptop showing a spreadsheet chart, a mobile phone and a tablet, screens blurred"]]
The fourteen were ordinary. Reports pulling data through the API. A mobile add-on. Two scripts on a shared server. A spreadsheet a planner refreshed every morning. Nobody hid them. Nobody registered them either.
[[KT kinetic | id=S07 | family=drawn | layout=kt_stack | text="Configuration lists what you built. Traffic lists what you run." | motion="two lines stamp in; the second in amber"]]
Configuration tells you what someone built. Traffic tells you what actually runs. Use both, and then ask the people, because some callers only run at month-end.

---

## 2. Triage: thirty-four on one page

[[CW chapter_wipe | id=S08 | family=drawn | chapter=2 | text="Triage: thirty-four on one page" | hold=0.6 | sfx=whoosh | motion="0.6 s teal index-card flip"]]
[[T10 risk_heatmap | id=S09 | family=drawn | text="34 interfaces: impact × health" | motion="hero diagram: a five by five grid; thirty-four dots drop into cells as impact and health are scored; three dots land top right and pulse red; a cluster of grey dots sits bottom left" | illustrative=true | tag="Synthetic example" | beats=1.0;2.5;4.0;5.5]]
**NARRATION:** Thirty-four rows in a spreadsheet tell you nothing. So they scored each one on two axes. Impact: what happens to the business if it stops for a day. Health: does it have an owner, a known authentication method, monitoring, and a test. Keep the scoring crude on purpose: one to five on each axis, agreed in a single meeting, because a debate about whether something is a three or a four is time not spent fixing the fives.
[[PH photo | id=P01 | family=photo | layout=photo_band | text="Two of them sent invoices" | photo="Stack of printed invoices on a desk with a calculator, figures unreadable" | query="invoices stack desk calculator" | kw="invoices desk; accounts paperwork calculator" | src="Pexels or Pixabay" | fallback="drawn: three red dots in the top-right cell, two tagged with an invoice icon" | tag="Synthetic example" | motion="slow push-in; band caption"]]
Three interfaces landed in the worst corner: high impact, no owner, no monitoring. Two of them sent invoices.
[[T06 matrix | id=S10 | family=drawn | text="Adopt, replace or retire" | cols="Decision; Applies when; Count" | rows="Adopt: works, needed, fixable / 22; Replace: needed, but built on something going away / 7; Retire: nobody could name a user / 5" | motion="grid builds; the count column ticks up; the retire row gets a calendar icon with a switch-off date" | tag="Synthetic example" | beats=1.0;2.5;4.0]]
Then each interface got one of three decisions. Adopt it, give it an owner, and bring it up to standard. Replace it, because it's needed but built on something the new platform won't support. Or retire it, with a switch-off date, because nobody could name a single user. Five were retired. Nobody complained, and four keys that had never expired went with them.
[[V1 slide | id=V01 | family=slide | layout=v1_boxes | text="Seven replacements, seven calendars" | boxes="Partner contact named; Earliest change window; Into the migration plan; The partner calendar decides" | highlight="The partner calendar decides" | motion="four boxes enter left to right joined by arrows; a calendar icon drops onto the last box and it scales up" | beats=0.5;1.3;2.1;2.9]]
The seven replacements went straight into the migration plan, each with a partner contact and an earliest change window, because the partner's calendar, not yours, decides when a replacement can happen.
[[T15 challenger | id=S11 | family=drawn | who=CHALLENGER | text="Why not just switch off anything unregistered and see who shouts?" | motion="question card slides in from the right; words appear with the voice"]]
**CHALLENGER:** Why not just switch off everything unregistered and see who shouts?
[[T03 pip | id=S12 | family=drawn | pip=Mark | main="a switch labelled 'unregistered' with a warning: two of the three red dots are invoice flows" | text="Scream tests break invoices" | motion="Mark PiP lower right; the switch hovers; the two invoice dots pulse" | beats=1.0;2.5]]
**MARK:** Because two of the unregistered ones sent invoices. A scream test is fine for a dashboard. For anything that moves money, find the owner first, then decide. Use the switch only on the ones that nobody claims after a fair search, and announce the date.

---

## 3. The test every catalogue must pass

#part 2
[[CW chapter_wipe | id=S13 | family=drawn | chapter=3 | text="The test every catalogue must pass" | hold=0.6 | sfx=whoosh | motion="0.6 s teal index-card flip"]]
[[PH photo | id=S14 | family=photo | layout=photo_split | text="A notice arrives" | photo="Open laptop with an email inbox blurred and a printed notice beside it, hands not shown" | kw="laptop inbox notice paper; email notice desk" | src="Pexels or Unsplash" | motion="slow push-in; caption" | query="laptop inbox notice paper" | fallback="drawn plate: Open laptop with an email inbox blurred and a printed notice beside it, hands not shown"]]
**NARRATION:** Here's how to know whether a catalogue is worth keeping. Give it a real change notice and time how long it takes to answer. The organisation used one from the vendor: in version nine point two, according to practitioner reports, the deprecated programming interfaces for creating users and assigning them to workspaces and roles are removed, and the old user synchronisation task is gone.
[[T08 metric | id=S15 | family=drawn | layout=metric_cards | text="Who calls the removed interfaces?" | motion="two timers: 'without a catalogue: 6 working days' counts up slowly; 'with the catalogue: 4 minutes' snaps in; a third card shows '2 interfaces affected'" | illustrative=true | tag="Synthetic example" | sfx=tick | beats=1.0;2.5;4.0]]
The question is simple. Which of our interfaces call those? Before the catalogue, answering it took six working days of emails. After it, four minutes: filter on the calls each interface makes, and two rows came back. One was the identity provisioning script. The other was a contractor onboarding portal that nobody in IT had heard of until week one.
[[V1 slide | id=V02 | family=slide | layout=v1_boxes | text="Two rows, two dated actions" | boxes="Provisioning script: rewrite; Onboarding portal: supplier change; A date on each row; Done months before the upgrade" | highlight="Onboarding portal: supplier change" | motion="two row boxes slide in from the right; date tags stamp onto each; a final box ticks green" | beats=0.5;1.4;2.3;3.2]]
Both got a dated action on their row. The script was rewritten against the supported way of managing users in the new version. The portal's owner, found through the row's business owner field, booked the change with their supplier the same week, months before the upgrade date.
[[KT kinetic | id=S16 | family=drawn | layout=kt_center | text="A catalogue answers questions. Fast." | motion="words punch in; a stopwatch stops at 4:00"]]
That's the whole point of a catalogue. It isn't a document. It's the fastest way to answer a question during a change,
[[PH photo | id=P07 | family=photo | layout=photo_full | text="Or at two in the morning" | photo="Smartphone lighting up on a bedside table in a dark room, screen blurred" | query="phone bedside table night dark" | kw="phone night bedside; mobile ringing dark room" | src="Pexels or Pixabay" | fallback="drawn: a clock at 02:00 and a catalogue row answering in seconds" | motion="Ken Burns 100 to 106%; screen glow pulses; caption"]]
or at two in the morning.

---

## 4. Fields come from questions

[[CW chapter_wipe | id=S17 | family=drawn | chapter=4 | text="Fields come from questions" | hold=0.6 | sfx=whoosh | motion="0.6 s teal index-card flip"]]
[[T04 architecture | id=S18 | family=drawn | layout=arch_map | text="Questions → fields" | motion="five question bubbles on the left; each draws an arrow to the field it creates on a catalogue card on the right; the card fills slot by slot" | beats=1.0;2.5;4.0;5.5;7.0]]
**NARRATION:** So don't design the catalogue from a template. Design it from the questions people ask when something goes wrong.
[[+ step=2 | text="Who do I call? → owners"]]
Who do I call? That's a business owner and a technical owner, on both sides.
[[+ step=3 | text="What does it touch? → object structures, channels, users"]]
What does it touch? That's the object structures, the channels or services, and the integration user.
[[+ step=4 | text="How does it get in? → route, authentication, key expiry"]]
How does it get in? The route, the authentication method, and the date its key or certificate expires.
[[+ step=5 | text="How would we know it failed? → alert and its owner"]]
How would we know it had failed? The alert, and who receives it.
[[+ step=6 | text="What breaks if it stops? → impact"]]
And what breaks if it stops for a day? The impact score from the triage.
[[T12 code | id=S19 | family=drawn | layout=code_editor | lang=yaml | text="One row, built in front of you" | motion="a catalogue row types in field by field as YAML; each field glows briefly in the colour of the question that created it" | label="Synthetic example" | tag="Synthetic example" | beats=1.0;2.5;4.0;5.5]]
Here's one row, for the purchase order flow to finance. An identifier, a plain name and a status. Two owners, with deputies. The route and the Manage parts it uses. The integration user, with its key expiry date. The alert and who gets it. Impact: high. And a link to its test.
[[PH photo | id=P02 | family=photo | layout=photo_split | text="Fifteen fields, every row filled" | photo="Printed spreadsheet with a yellow highlighter resting on it, rows unreadable" | query="printed spreadsheet highlighter desk" | kw="spreadsheet printout highlighter; paper table highlighter" | src="Pexels or Unsplash" | fallback="drawn: a compact catalogue card with fifteen filled slots" | motion="Ken Burns slow pan; caption"]]
About fifteen fields. A spreadsheet holds it, and a wiki table works too. What matters is that it's one list, and that it's kept current.
[[T11 pitfall | id=S20 | family=drawn | text="Pitfall: the eighty-column catalogue" | fix="Fix: fifteen fields, filled for every row" | motion="a spreadsheet scrolls sideways endlessly, mostly empty; card shakes; flips to a compact fifteen-column card, fully filled"]]
The common failure is the opposite. This organisation's first draft had sixty-two columns. A month later, nine were filled for every row, and nobody trusted the rest. They cut it to fifteen, and filled every one. A field nobody fills is worse than no field, because it suggests the answer is known.

---

## 5. When a word changes meaning

#part 3
[[CW chapter_wipe | id=S21 | family=drawn | chapter=5 | text="When a word changes meaning" | hold=0.6 | sfx=whoosh | motion="0.6 s teal index-card flip"]]
[[T09 chart | id=S22 | family=drawn | layout=chart_duo | text="Completed work orders reaching finance by month-end" | motion="paired bars per month: before and after the change; after the change the month-end bar drops by about a fifth; a label 'status mapping changed' marks the month" | illustrative=true | tag="Synthetic example" | beats=1.0;2.5;4.0]]
**NARRATION:** The catalogue also catches the change nobody thinks of as a change. In the same organisation, the Manage team added a new status between completed and closed, to hold jobs awaiting a quality check. A sensible decision. But the finance interface sent work orders when they reached closed.
[[PH photo | id=P03 | family=photo | layout=photo_full | text="Month-end, a fifth short" | photo="Finance office desk at night with a desk lamp, ledgers and a laptop, no people" | query="finance desk night lamp ledgers" | kw="accounts office night; finance desk lamp" | src="Pexels or Pixabay" | fallback="drawn: a month-end bar dropping by a fifth" | tag="Synthetic example" | motion="Ken Burns 100 to 107%; caption"]]
Overnight, about a fifth of the month's completed work, roughly two hundred and twenty-five jobs, stopped reaching finance before month-end, and accruals came out wrong.
[[KT kinetic | id=S23 | family=drawn | layout=kt_block | text="Changed meaning = breaking change." | motion="an equals sign slams between the two phrases"]]
It surfaced only because the daily count between Manage and finance stopped matching, and that check existed only because the catalogue row said it should. No field was added or removed. No message failed. A meaning changed, and that's a breaking change.
[[T07 comparison | id=S24 | family=drawn | text="Minor or major?" | cols="Minor: tell the board; Major: run both versions" | rows="New optional field / removed or renamed field; New value consumers may ignore / changed meaning of a status or code; Same object structure / new object structure or topic, with a retirement date" | motion="two columns slide in; the 'changed meaning' cell glows amber" | beats=1.0;2.5;4.0]]
So the versioning rule fits on one card. Adding an optional field is minor: consumers must ignore what they don't recognise.
[[V1 slide | id=V03 | family=slide | layout=v1_boxes | text="A major change runs side by side" | boxes="Version 1 keeps running; Version 2 runs alongside; Consumers move one by one; Retirement date on the row" | highlight="Retirement date on the row" | motion="two parallel lanes of boxes build; consumer icons hop from lane 1 to lane 2; lane 1 greys out at the retirement box" | beats=0.5;1.4;2.3;3.2]]
Removing or renaming a field, or changing what a status or code means, is major: it gets a new version, run alongside the old one until every consumer has moved, with a retirement date in the catalogue.

---

## 6. Two owners nobody names

[[CW chapter_wipe | id=S25 | family=drawn | chapter=6 | text="Two owners nobody names" | hold=0.6 | sfx=whoosh | motion="0.6 s teal index-card flip"]]
[[T06 matrix | id=S26 | family=drawn | layout=raci | text="Who does what" | cols="Business owner; Technical owner; Reprocessing owner; Platform team" | rows="Decide data rules: A / C / I / I; Fix a failed message: I / C / R / I; Rotate keys and certificates: I / R / I / C; Approve a breaking change: A / R / C / C" | motion="RACI grid fills cell by cell; the reprocessing owner column lights teal" | beats=1.0;2.5;4.0;5.5]]
**NARRATION:** Every interface had a technical owner. Two other roles were missing almost everywhere. A business owner, who decides the data rules and accepts the risk when a workaround is needed.
[[V1 slide | id=V04 | family=slide | layout=v1_boxes | text="The two missing roles" | boxes="Business owner: decides data rules; Accepts workaround risk; Reprocessing owner: fix, resubmit or drop; Both named, with deputies" | highlight="Reprocessing owner: fix, resubmit or drop" | motion="two person boxes slide in; their duty boxes drop beneath; a highlight ring moves to the reprocessing owner" | beats=0.5;1.4;2.3;3.2]]
And a reprocessing owner: the person who decides, when a message fails, whether it's fixed, resubmitted or dropped.
[[PH photo | id=S27 | family=photo | layout=photo_band | text="Errors wait for a decision" | photo="Stack of unopened letters on a doormat, morning light" | kw="unopened letters doormat; mail pile floor" | src="Pexels or Unsplash" | motion="Ken Burns; band caption" | query="unopened letters doormat" | fallback="drawn plate: Stack of unopened letters on a doormat, morning light"]]
Without that second person, failed messages wait, because nobody feels entitled to decide. They sit in Message Reprocessing until a user complains, and by then they're a month-end problem.
[[T13 checklist | id=S28 | family=drawn | text="An owner is real when" | items="A named person, not a mailbox; A deputy for holidays; On the alert route; Agreed by their manager" | motion="items tick as spoken; a person icon fills in" | sfx=tick]]
An owner counts when it's a named person, not a mailbox, with a deputy for holidays, on the alert route, and agreed with their manager. Anything less is a guess written in a cell.
[[PH photo | id=P04 | family=photo | layout=photo_band | text="Eight days to agree ten owners" | photo="Two people shaking hands across a meeting table, cropped at the wrists, no faces" | query="handshake meeting table close up" | kw="handshake office close up; business handshake hands" | src="Pexels or Unsplash" | fallback="drawn: ten owner badges filling in on a catalogue column" | motion="slow push-in; band caption"]]
In this case, finding real owners for the top ten took eight days, most of it waiting for managers to agree. It was still the cheapest week of the whole programme.

---

## 7. Promises you can measure

[[CW chapter_wipe | id=S28a | family=drawn | chapter=7 | text="Promises you can measure" | hold=0.6 | sfx=whoosh | motion="0.6 s teal index-card flip"]]
[[T04 architecture | id=S28b | family=drawn | layout=arch_iso | text="From signal to person" | motion="a signal (queue depth, error, lag, silence) flows into a rule, the rule into an owner's phone, the phone into a one-page runbook; each stage lights as named" | beats=1.0;2.5;4.0;5.5]]
**NARRATION:** An owner needs something to own. So every important interface makes two promises you can measure, and an alert checks each one.
[[+ step=2 | text="Promise 1: delivered within N minutes"]]
The first is about time: for example, an approved order reaches finance within fifteen minutes, ninety-nine days in a hundred.
[[+ step=3 | text="Promise 2: nothing lost"]]
The second is about completeness: what left Manage today matches what the partner received, checked by a daily count.
[[+ step=4 | text="Alert → owner → runbook"]]
When either is at risk, the alert goes to the reprocessing owner, with a link to a one-page runbook: how to check health, how to reprocess, how to rotate the key, and who to call at the partner.
[[KT kinetic | id=S28c | family=drawn | layout=kt_center | text="Silence is a failure too." | motion="a flat line on a heartbeat monitor turns amber"]]
And add one alert people forget: silence. An interface that normally sends three hundred messages by seven in the morning and has sent none is failing, even if no error exists anywhere.
[[PH photo | id=S28d | family=photo | layout=photo_full | text="One page, one runbook" | photo="Single printed page clipped to a clipboard on a desk beside a phone" | kw="clipboard page desk phone; checklist clipboard" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption" | query="clipboard page desk phone" | fallback="drawn plate: Single printed page clipped to a clipboard on a desk beside a phone"]]
Keep the runbook to one page per interface. If it needs ten, the interface needs redesigning, not more documentation.

---

## 8. A board that takes thirty minutes

#part 4
[[CW chapter_wipe | id=S29 | family=drawn | chapter=8 | text="A board that takes thirty minutes" | hold=0.6 | sfx=whoosh | motion="0.6 s teal index-card flip"]]
[[T14 timeline | id=S30 | family=drawn | text="The 30-minute agenda" | steps="00-05 open conditions from last time; 05-20 new interfaces and breaking changes; 20-25 expiries in the next 60 days; 25-30 retirements and decisions" | motion="a clock face sweeps; the agenda timeline draws segment by segment in sync" | beats=1.0;3.0;5.0;7.0]]
**NARRATION:** Governance needs one meeting. Keep it to thirty minutes, every two weeks, with a fixed agenda.
[[+ step=2 | text="05-20: new and breaking"]]
The first five minutes close the conditions set last time. Then fifteen minutes on new interfaces and breaking changes, each arriving with its catalogue row and a short specification.
[[+ step=3 | text="20-25: expiries"]]
Five minutes on keys and certificates expiring in the next sixty days, straight from the catalogue.
[[+ step=4 | text="25-30: retirements"]]
And five minutes on retirements and decisions.
[[T05 migration_path | id=S31 | family=drawn | layout=lanes | text="What needs the board, and what doesn't" | steps="Minor change: peer review; Breaking change: board; New partner or new authentication: board; Urgent: email against the same checklist" | motion="four lanes draw; minor changes flow past the board on a side track; urgent items route through an email icon" | beats=1.0;2.5;4.0;5.5]]
Minor, additive changes don't need it; a peer review is enough. Breaking changes, new partners and new authentication methods do.
[[PH photo | id=P05 | family=photo | layout=photo_frame | text="Urgent? Email, same checklist" | photo="Smartphone on a desk showing a blurred email notification, no logos" | query="smartphone email notification desk" | kw="phone notification desk; mobile email alert" | src="Pexels or Pixabay" | fallback="drawn: an envelope carrying the same checklist past the board" | motion="Ken Burns 100 to 106%; caption"]]
And urgent items go by email, against the same checklist, so nobody waits a fortnight for a fix.
[[T15 challenger | id=S32 | family=drawn | who=CHALLENGER | text="Won't a board just slow everything down?" | motion="question card slides in from the left; words appear with the voice"]]
**CHALLENGER:** Won't a board just slow everything down?
[[T03 pip | id=S33 | family=drawn | pip=Mark | main="a conditions list on a catalogue row: three conditions, two ticked, one open with a Go-Live date beside it" | text="Conditions are tracked, not trusted" | motion="Mark PiP lower right; conditions tick; the open one blocks a Go-Live flag" | beats=1.0;2.5]]
**MARK:** Only if it has no rules about scope. The real risk is the opposite: approvals with conditions that nobody checks.
[[V1 slide | id=V05 | family=slide | layout=v1_boxes | text="Conditions block Go-Live" | boxes="Approved, with three conditions; Two closed; One still open; Go-Live waits" | highlight="Go-Live waits" | motion="a row of boxes builds; two condition boxes tick green; the third stays amber and a barrier box drops in front of Go-Live" | beats=0.5;1.4;2.3;3.2]]
So every condition goes on the catalogue row as an open item, and Go-Live waits until it's closed. That's what makes thirty minutes enough.

---

## 9. Conventions, on one screen

[[CW chapter_wipe | id=S34 | family=drawn | chapter=9 | text="Conventions, on one screen" | hold=0.6 | sfx=whoosh | motion="0.6 s teal index-card flip"]]
[[T12 code_diff | id=S35 | family=drawn | layout=code_swap | lang=text | text="Names that tell you what they are" | motion="left: a list of inconsistent names; right: the same artefacts renamed to the convention; each pair connects with a line" | label="Synthetic example" | beats=1.0;3.0]]
**NARRATION:** Naming and environments deserve one screen, not a chapter. Use your own short prefix, never the product's. Give each interface one stem, and add the artefact type: enterprise service, publish channel, invocation channel. Keep endpoint names identical in every environment, so only the values differ. And never share a key or a user between test and production. This organisation did, once. A tester loaded five hundred dummy orders, and real finance received them on a Tuesday morning.
[[PH photo | id=P06 | family=photo | layout=photo_split | text="Pair your environments" | photo="Three monitors side by side on a desk showing blurred dashboards, no logos" | query="three monitors desk dashboards blurred" | kw="multiple monitors desk; triple screen workstation" | src="Pexels or Unsplash" | fallback="drawn: your three environments paired by lines to a partner two, with a mock box filling the gap" | motion="slow pan; caption"]]
Partners often have fewer environments than you, so agree early which of theirs pairs with which of yours, and keep a simple mock service for the gaps. A mock that accepts a message and logs it covers most of your side of the testing.
[[KT kinetic | id=S36 | family=drawn | layout=kt_plate | text="Same name everywhere. Different values." | motion="three environment tabs flip; the name stays, the values change"]]
The full table is in the guide. Pause here if you want it.
[[T05 migration_path | id=S36b | family=drawn | layout=morph | text="A row has a life" | steps="Proposed; Build; Live; Changing; Retiring; Retired" | motion="a single catalogue card flips through six status labels; at each stop a small stamp shows who updates it" | beats=1.0;2.0;3.0;4.0;5.0;6.0]]
One last habit keeps the catalogue alive. Every row has a status, and the status changes at the moments work already happens: proposed when someone asks, build when work starts, live at Go-Live, changing when a change request opens, retiring when a date is set, retired when it's switched off.
[[V1 slide | id=V06 | family=slide | layout=v1_boxes | text="Who moves the row" | boxes="Requester: proposed; Technical owner: build and changing; Integration lead: live; Business owner: retiring" | highlight="Technical owner: build and changing" | motion="four role boxes stack in; a status token slides from box to box as each is named" | beats=0.5;1.3;2.1;2.9]]
Nobody audits the catalogue separately. Updating the row is part of finishing the job.
[[KT kinetic | id=S36c | family=drawn | layout=kt_stack | text="Not a document. A working record." | motion="two lines stack; the card icon ticks"]]
It isn't a document you write once. It's the working record of what runs.

---

## 10. The first thirty days

#part 5
[[CW chapter_wipe | id=S37 | family=drawn | chapter=10 | text="The first thirty days" | hold=0.6 | sfx=whoosh | motion="0.6 s teal index-card flip"]]
[[T13 checklist | id=S38 | family=drawn | text="Thirty days, five steps" | items="Week 1: discover from configuration, traffic and people; Week 2: triage impact and health, decide adopt, replace or retire; Week 2: run a real change notice through the catalogue; Week 3: name business and reprocessing owners for the top ten; Week 4: hold the first 30-minute board" | motion="items tick by week; a calendar strip fills" | sfx=tick]]
**NARRATION:** Here's the whole thing as a month. Week one, discover from configuration, traffic and people. Week two, triage, decide adopt, replace or retire, and test the catalogue with a real change notice. Week three, name the business and reprocessing owners for the ten interfaces that matter most.
[[PH photo | id=P08 | family=photo | layout=photo_band | text="Thirty minutes, every two weeks" | photo="Empty small meeting room with a round table, chairs and a wall clock, daylight" | query="small meeting room round table wall clock" | kw="empty meeting room; meeting room clock" | src="Pexels or Unsplash" | fallback="drawn: a 30-minute clock face split into four agenda segments" | motion="slow push-in; band caption"]]
Week four, hold the first thirty-minute board.
[[T02 presenter | id=S39 | family=drawn | slot=[MARK ON SCREEN] | layout=recap, Mark right, heat map left with dots moving from red to green | text="Five things to keep" | motion="heat-map dots drift from the red corner to green as each point is named" | beats=1.0;2.0;3.0;4.0;5.0]]
**MARK:** Five things to keep. Count from traffic, not just configuration. Rank by impact and health. Build fields from the questions incidents ask. Treat a changed meaning as a breaking change. And give every interface a reprocessing owner.
[[PH photo | id=S40 | family=photo | layout=photo_frame | text="Next: the caller nobody listed" | photo="Terminal-style screen with scrolling log lines in green, out of focus" | kw="terminal logs green screen; server logs monitor" | src="Pexels or Unsplash" | motion="teaser: slow push-in; caption 'Next: what breaks in the move'" | query="terminal logs green screen" | fallback="drawn plate: Terminal-style screen with scrolling log lines in green, out of focus"]]
Next time: the move itself. A search through old access logs finds a caller that wasn't in anyone's catalogue, and we build the break list, partner by partner, for the move to Maximo Application Suite 9.
[[EC end_card | id=S41 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | pointers="Next: What breaks in the move to Maximo Application Suite 9; Catalogue template, triage sheet and board terms of reference on scaitechs.com" | disclaimer="Indicative information only. Examples are synthetic. Validate with IBM documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="elements slide in staggered; music rises"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated, and every example is synthetic.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S05:
    groups: ["Found"]
    series:
      - {name: "Manage configuration", values: [20]}
      - {name: "Gateway and proxy traffic", values: [11]}
      - {name: "Department heads", values: [3]}
    note: "synthetic; total 34"
  S09:
    axes: {x: "Health (owner, auth, monitoring, test)", y: "Impact if stopped for a day"}
    points: "34 synthetic interfaces; 3 in the high-impact, poor-health corner (2 send invoices); 9 grey low-impact"
  S10:
    columns: ["Decision", "Applies when", "Count"]
    rows:
      - ["Adopt", "works, needed, fixable", 22]
      - ["Replace", "needed, built on something going away", 7]
      - ["Retire", "nobody could name a user", 5]
  S15:
    counters:
      - {label: "Answer time without a catalogue", value: "6 working days", colour: red}
      - {label: "Answer time with the catalogue", value: "4 minutes", colour: green}
      - {label: "Interfaces affected", value: 2, colour: amber}
  S19:
    code: |
      id: INT-007
      name: Approved purchase orders to finance
      status: live              # proposed | build | live | changing | retiring | retired
      version: 2.1
      owners: {business: "Head of Finance Ops (deputy: AP lead)", technical: "Integration lead (deputy: dev 2)",
               reprocessing: "AP lead", partner_contact: "Finance system support"}
      route: publish channel -> sequential queue -> HTTPS endpoint
      manage_parts: [ACM_FIN_PO_PC, ACM_FIN_PO_OS, ACM_FIN_EP]
      integration_user: INT_FIN_A   # rotation pair INT_FIN_B
      auth: API key; expires 2027-03-31
      partner_cert_expiry: 2027-01-14
      calls_removed_or_deprecated_apis: no
      alert: queue depth > 0 for 15 min, Message Reprocessing entry -> AP lead + integration on-call
      impact: high (invoices)
      test: link to regression collection, last run 2026-12-18
      open_conditions: []
  S22:
    groups: ["Sep", "Oct", "Nov (change)", "Dec (fixed)"]
    series:
      - {name: "Completed WOs reaching finance by month-end", values: [1210, 1185, 960, 1202]}
    note: "synthetic; November drop about 20%"
  S26:
    columns: ["Business owner", "Technical owner", "Reprocessing owner", "Platform team"]
    rows:
      - ["Decide data rules", "A", "C", "I", "I"]
      - ["Fix a failed message", "I", "C", "R", "I"]
      - ["Rotate keys and certificates", "I", "R", "I", "C"]
      - ["Approve a breaking change", "A", "R", "C", "C"]
  S35:
    code: |
      before:  FINPO, PO_OUT_NEW, finance-endpoint-test, svc_maxint, intuser2
      after:   ACM_FIN_PO_OS   (object structure)
               ACM_FIN_PO_PC   (publish channel)
               ACM_FIN_EP      (endpoint, same name in every environment)
               INT_FIN_A / INT_FIN_B   (integration users, rotation pair)
```
