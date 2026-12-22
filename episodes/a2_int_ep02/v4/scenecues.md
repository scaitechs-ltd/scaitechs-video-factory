---
title: "Integration patterns that hold up: scene cues v4 (Visual Standard v3 engine format)"
episode_key: a2_int_ep02
series: "Maximo Application Suite 9 Integration"
presenter: Mark (AI-generated presenter, labelled on screen)
challenger: "Challenger" (placeholder voice and card, no name, no face)
clearance: public
author: Flavio Negri
identity: "opening = side-by-side health strips of two interfaces over three years; hero diagram = failure-injection rig (four switches); chapter card = green split bar; motif = heartbeat line"
narration_parts: 6
---

# Integration patterns that hold up in Maximo Application Suite 9

**Accent colour:** signal green #2E7D32 and amber #F2A900 on deep navy #0B1726; interface A always teal-green, interface B always amber. Fonts Inter / JetBrains Mono. No episode numbers on screen. All scenarios synthetic, tagged "Synthetic example".

## How to read this file
- Visual families (brief addendum, 22 Dec): every scene carries `family=drawn | photo | slide`. Never more than two scenes of one family in a row; photo scenes are real stock photos with slow Ken Burns (`query=` is the stock search, `fallback=` the drawn illustration if no photo fits; no faces, no logos); `slide` scenes (`V1 slide`, layout `v1_boxes`) are version-1-style multi-box slides, animated: boxes enter one by one, the highlight moves, boxes slide or scale. Engine note: renderer/v3 has no `slide` class yet; until one is added, `director.classify` falls back to Kinetic for these scenes.
- Cue lines `[[...]]` are stripped before narration; `[[+ ...]]` is a build step aligned to the next spoken words.
- `#part N` marks the narration part boundaries.
- Speakers: NARRATION and MARK are Mark's voice; CHALLENGER is the placeholder viewer voice.

---

## 0. Cold open

#part 1
[[T01 hook_burst | id=S01 | family=drawn | text="Silent for three years. A ticket every week." | broll="Two horizontal health strips over three years: top strip almost all green; bottom strip peppered with amber and red ticks every week" | kw="heartbeat monitor line; status lights row" | src="drawn plate" | motion="both strips draw left to right in 2 s; the bottom strip's ticks pop with clicks; words punch in at 2.5 s" | beats=0.6;1.4;2.5;3.6 | sfx=tick | est="0:00-0:06"]]
**NARRATION:** Two interfaces. Same platform, same team, same tools. One has been silent for three years. The other raises a ticket every week.
[[TS title_slide | id=S02 | family=drawn | layout=title_roadmap | text="Integration patterns that hold up" | series="Maximo Application Suite 9 Integration" | subtitle="Four failures, injected on purpose" | motion="four switch icons slide in: partner down, bad message, duplicate, order flip" | beats=0.8;1.6;2.4;3.2]]
Today we break both of them on purpose, four ways, and watch what each one does.

---

## 1. Meet the two interfaces

[[CW chapter_wipe | id=S03 | family=drawn | chapter=1 | text="Meet the two interfaces" | hold=0.6 | sfx=whoosh | motion="0.6 s green split-bar wipe"]]
[[PH photo | id=S04 | family=photo | layout=photo_split | text="Mark, AI-generated presenter" | lower_third="Mark · AI-generated presenter · SCAITECHS Academy" | photo="Operations room at dusk: two wall monitors, one calm green dashboard, one with amber alerts; no people, no logos" | query="operations control room monitors dark" | kw="control room monitors; network operations centre" | src="Pexels or Pixabay" | fallback="drawn plate: two monitors, one green, one amber" | motion="Ken Burns 100 to 106%; AI label and lower third slide in"]]
**MARK:** I'm Mark, an AI-generated presenter.
[[T07 comparison | id=S05 | family=drawn | text="A and B" | cols="Interface A: orders to finance; Interface B: work to a contractor" | rows="Shape: publish channel → queue → endpoint / contractor polls REST every minute; Payload: one order per message / full list of open work orders; Retries: Manage, with a pause between attempts / none; Owner: named / 'the integration team'" | motion="two columns build row by row; the owner row lights last" | tag="Synthetic example" | beats=1.0;2.5;4.0;5.5]]
Interface A sends approved purchase orders to finance. A publish channel puts each order on a queue, and an endpoint delivers it. Interface B feeds a maintenance contractor. Their system calls the REST API every minute and downloads the full list of open work orders, then writes status updates back.
[[KT kinetic | id=S06 | family=drawn | layout=kt_center | text="Same tools. Different design." | motion="two wrench icons, identical; words punch in between them"]]
B was built in a week, and in testing it was fine: fifty open work orders, a download in under a second.
[[V1 slide | id=V01 | family=slide | layout=v1_boxes | text="Interface B: test versus production" | boxes="Test: 50 open work orders; Download under 1 s; Production: 4,000 open work orders; 40 s per download, every minute" | highlight="40 s per download, every minute" | motion="v1-style boxes enter left to right one by one; the last box scales up and turns amber; a clock icon spins on it" | beats=0.5;1.5;2.5;3.5]]
In production there are four thousand, each download takes forty seconds, and it runs every minute. Both use standard, supported tools. Neither is exotic. The difference is what each one assumes about failure.
[[T04 architecture | id=S07 | family=drawn | layout=arch_iso | text="The failure rig" | motion="hero diagram: both interfaces drawn in isometric; four switches appear on a rig beneath them, labelled partner down, bad message, duplicate, order flip; each switch wired to both interfaces" | beats=1.0;2.5;4.0;5.5;7.0]]
So let's build a rig.
[[+ step=2 | text="Switch 1: partner down"]]
Switch one takes the partner offline.
[[+ step=3 | text="Switch 2: bad message"]]
Switch two injects one malformed record.
[[+ step=4 | text="Switch 3: duplicate"]]
Switch three sends the same thing twice.
[[+ step=5 | text="Switch 4: order flip"]]
And switch four delivers two updates in the wrong order.

---

## 2. Switch one: the partner goes down

#part 2
[[CW chapter_wipe | id=S08 | family=drawn | chapter=2 | text="Switch one: partner down" | hold=0.6 | sfx=whoosh | motion="0.6 s green split-bar wipe"]]
[[PH photo | id=S09 | family=photo | layout=photo_full | text="Four hours offline" | photo="Server rack with one unit's lights dark, the rest lit, no logos" | kw="server rack lights off; data centre outage" | src="Pexels or Pixabay" | tag="Synthetic example" | motion="Ken Burns 100 to 107%; a 4:00:00 countdown overlay" | query="server rack lights off" | fallback="drawn plate: Server rack with one unit's lights dark, the rest lit, no logos"]]
**NARRATION:** The finance system and the contractor's system both go offline for four hours on a Tuesday morning.
[[T09 chart | id=S10 | family=drawn | layout=chart_duo | text="Backlog during a four-hour outage" | motion="two lines draw over a time axis: A's queue depth rises to 120 then drains to zero in eight minutes after recovery; B's line is a gap with zero data, then a spike of manual re-runs" | illustrative=true | tag="Synthetic example" | beats=1.0;3.0;5.0]]
Interface A doesn't notice in any way that matters. Orders keep arriving on the queue. The endpoint fails, Manage retries with a pause between attempts, and when finance comes back, a hundred and twenty orders drain in eight minutes. Interface B's contractor misses four hours of polls. When it returns, it downloads the full list again, but status updates made offline by its own engineers collide with changes made in Manage. Someone spends the afternoon reconciling by hand.
[[T11 pitfall | id=S11 | family=drawn | text="Pitfall: no one holds the retry" | fix="Fix: queue it, retry, and alert on depth" | motion="card shakes; flips to blue fix with a small queue icon and a retry loop"]]
Behind the scenes, A's outbound queue tried the endpoint, waited, and tried again. Had the outage lasted past the retry limit, the orders would have moved to Message Reprocessing, still safe, waiting for one click to resubmit.
[[V1 slide | id=V02 | family=slide | layout=v1_boxes | text="The pattern that held" | boxes="Durable store: outbound queue; Patient retry: endpoint retries; Safety net: Message Reprocessing; Early warning: queue-depth alert" | highlight="Early warning: queue-depth alert" | motion="four boxes drop in as a 2x2 grid; a highlight frame moves box to box with the narration; arrows draw store to retry to safety net" | beats=0.8;2.0;3.2;4.4]]
The pattern that held: something durable holds the message, and something patient retries it. In Manage, that's a queue plus endpoint retries, with an alert on depth so a long outage is a known event, not a surprise.

---

## 3. Switch two: one bad message

[[CW chapter_wipe | id=S12 | family=drawn | chapter=3 | text="Switch two: one bad message" | hold=0.6 | sfx=whoosh | motion="0.6 s green split-bar wipe"]]
[[T12 code | id=S13 | family=drawn | layout=code_editor | lang=json | text="One record, one odd character" | motion="a work order description types in; a stray control character highlights red at position 41" | label="Illustrative" | beats=1.0;2.5]]
**NARRATION:** Now the bad record. A work order description contains a control character pasted from an email.
[[T05 migration_path | id=S14 | family=drawn | layout=lanes | text="Where the bad record goes" | steps="Arrives; Validated; Set aside; Everyone else flows" | motion="two lanes: A's record is set aside into an error tray while the stream continues; B's record jams the page and every minute the same page fails again" | beats=1.0;2.5;4.0;5.5]]
Interface B's contractor parser chokes on it. Because B downloads the full list each time, the same record breaks every poll, every minute, until someone edits the description. That's the weekly ticket.
[[+ step=3 | text="A: set aside, alert, carry on"]]
Interface A sends finance-relevant fields only, so the description never leaves Manage. And when a genuinely bad order does arrive, the rule is written down: the alert fires within five minutes, the on-call analyst moves the message aside in Message Reprocessing, and the queue carries on.
[[PH photo | id=P01 | family=photo | layout=photo_frame | text="Set aside within five minutes" | photo="Over-the-shoulder view of an analyst at a desk reading an error list on a monitor, face not visible, night office" | query="over the shoulder analyst monitor night office" | kw="analyst monitor night; support desk screen" | src="Pexels or Unsplash" | fallback="drawn: a desk lamp, monitor with one red row moved to a tray" | tag="Synthetic example" | motion="slow push-in 100 to 105%; caption fades in"]]
In practice that means opening the failed message, reading the error, and then either correcting the data and resubmitting, or removing it with a note to the partner. Five minutes, by someone who's allowed to do it, at any hour the interface matters.
[[KT kinetic | id=S15 | family=drawn | layout=kt_stack | text="Send less. Set aside fast." | motion="two lines stamp in; scissors icon trims a payload"]]
Two lessons. Send only the fields the partner needs. And decide in advance who may set a message aside, and how fast.
[[V1 slide | id=V03 | family=slide | layout=v1_boxes | text="Skip and report, not fail the page" | boxes="Page of 200 records; Record 41: control character; Skip and report record 41; 199 records processed" | highlight="Skip and report record 41" | motion="a row of four boxes enters one by one; record 41 box flashes red then slides down into a report tray; the last box ticks green" | beats=0.6;1.6;2.6;3.6]]
And for the contractor's side, a parser that rejects one record should skip it and report it, not fail the whole page.
[[T15 challenger | id=S16 | family=drawn | who=CHALLENGER | text="Why not just use a continuous queue and never stop?" | motion="question card slides in from the right; words appear with the voice"]]
**CHALLENGER:** Why not just use a continuous queue everywhere, so nothing ever stops?
[[T03 pip | id=S17 | family=drawn | pip=Mark | main="two cards: 'continuous: never stops, no order' and 'sequential: keeps order, stops on error'; an order-dependent flow highlighted under 'sequential'" | text="Order is a business decision" | motion="Mark PiP lower right; cards flip; the finance flow slides under sequential" | beats=1.0;2.5]]
**MARK:** Because some flows need order. A credit note that reaches finance before its order is a real error. Use continuous queues where records are independent, and sequential where order is a business rule. Then make the stop short, not impossible.

---

## 4. Switch three: the same thing twice

#part 3
[[CW chapter_wipe | id=S18 | family=drawn | chapter=4 | text="Switch three: the same thing twice" | hold=0.6 | sfx=whoosh | motion="0.6 s green split-bar wipe"]]
[[PH photo | id=S19 | family=photo | layout=photo_split | text="Sent twice" | photo="Two identical paper envelopes side by side on a desk, top-down view" | kw="two envelopes desk top view; duplicate letters" | src="Pexels or Unsplash" | motion="slow push-in; caption slides in" | query="two envelopes desk top view" | fallback="drawn plate: Two identical paper envelopes side by side on a desk, top-down view"]]
**NARRATION:** Duplicates are normal. Networks retry, people press buttons twice, and a recovering system may resend its last batch. The question is only what the receiver does with the second copy.
[[T14 timeline | id=S20 | family=drawn | text="The second copy arrives" | steps="Copy one processed; Copy two arrives; Key looked up; Already done: acknowledged, ignored" | motion="timeline draws; copy two hits a key stamp and bounces into a grey 'ignored' tray on A; on B a second status update overwrites a newer one" | beats=1.0;2.5;4.0;5.5]]
Every message from interface A carries the order number plus its revision.
[[+ step=3 | text="Key looked up"]]
Finance checks that key before posting.
[[+ step=4 | text="Acknowledged, ignored"]]
The second copy is acknowledged and ignored. No double payment.
[[KT kinetic | id=S21 | family=drawn | layout=kt_block | text="Acknowledge the copy. Don't repeat the act." | motion="a second envelope bounces off a tick stamp; words block in"]]
Interface B has no key. Its contractor resends a batch of status updates after a restart, and one of them reopens a job that had already been closed.
[[PH photo | id=P02 | family=photo | layout=photo_band | text="A closed job, reopened" | photo="Maintenance engineer seen from behind walking down a plant-room corridor with a tool bag, no logos" | query="maintenance engineer walking corridor back view" | kw="engineer corridor back view; plant room technician" | src="Pexels or Pixabay" | fallback="drawn: a job card stamped CLOSED flipping back to OPEN" | tag="Synthetic example" | motion="Ken Burns pan left to right; band caption"]]
The receiver did exactly what it was told, twice.
[[T13 checklist | id=S22 | family=drawn | text="Idempotency in Maximo terms" | items="Inbound: caller's reference in a unique field; Outbound: business key plus revision or change date; Receiver checks before acting; Duplicates acknowledged, not rejected" | motion="items tick as spoken; progress ring fills green" | sfx=tick]]
In Maximo terms: inbound, store the caller's reference in a field that must be unique. Outbound, send a business key plus a revision or change date, so the partner can tell a repeat from a change. The receiver checks before acting, and acknowledges a duplicate rather than rejecting it, so the sender stops resending. Remember that your own recovery creates duplicates too: an analyst who resubmits a batch from Message Reprocessing after a partial success is sending some messages for the second time.

---

## 5. Switch four: the order flips

[[CW chapter_wipe | id=S23 | family=drawn | chapter=5 | text="Switch four: the order flips" | hold=0.6 | sfx=whoosh | motion="0.6 s green split-bar wipe"]]
[[T12 code_diff | id=S24 | family=drawn | layout=code_swap | lang=json | text="Completed, then in progress" | motion="left: two updates arrive, COMP at 10:02:07 then INPRG stamped 10:01:55; right: the receiver compares change dates and drops the older update" | label="Illustrative" | beats=1.0;3.0;5.0]]
**NARRATION:** Last switch. Two status updates for the same work order leave in one order and arrive in the other: completed, then in progress. Interface B applies both, in arrival order, and a finished job is back on an engineer's list.
[[V1 slide | id=V04 | family=slide | layout=v1_boxes | text="Newer wins" | boxes="Arrives first: COMP, 10:02:07; Arrives second: INPRG, 10:01:55; Receiver holds 10:02:07; INPRG is older: dropped" | highlight="INPRG is older: dropped" | motion="two message boxes slide in out of order; a comparison box scales in between them; the older box greys out and slides away" | beats=0.6;1.8;3.0;4.2]]
Interface A carries the change date of each update, and the receiver applies an update only if it's newer than what it already holds.
[[T06 matrix | id=S25 | family=drawn | text="Three ways to keep order" | cols="How; Cost; Use when" | rows="Sequential queue: one at a time / throughput / few, order-critical flows; Kafka partition key per record: order per key / design effort / high volume; Change-date check at the receiver: stale updates dropped / one comparison / always, as a safety net" | motion="grid builds row by row; the last row glows green" | beats=1.0;2.5;4.0]]
There are three ways to keep order. A sequential queue, which costs throughput. Kafka keyed by record, so each record's events stay in sequence. And a change-date check at the receiver, which costs one comparison and works whatever the transport. Use the third always, as a safety net. One detail matters: compare dates stamped by the same clock. Use the change date Manage records, not the time on the sender's laptop. And where two updates can land in the same second, carry a revision number as well, so the tie has a winner.

---

## 6. Patterns, in Maximo parts

[[CW chapter_wipe | id=S25a | family=drawn | chapter=6 | text="Patterns, in Maximo parts" | hold=0.6 | sfx=whoosh | motion="0.6 s green split-bar wipe"]]
[[T04 architecture | id=S25b | family=drawn | layout=arch_morph | text="Pattern → Maximo artefact" | motion="five generic pattern icons on the left morph, one by one, into the Maximo artefact that implements each on the right" | beats=1.0;2.5;4.0;5.5;7.0]]
**NARRATION:** Generic pattern talks stop here. Let's map each pattern to the part of Manage that implements it.
[[+ step=2 | text="Event notification → publish channel"]]
Tell a partner something happened: a publish channel, with an event filter.
[[+ step=3 | text="Command in → enterprise service on a queue"]]
Ask Manage to do something, later: an enterprise service on an inbound queue.
[[+ step=4 | text="Question and answer → REST, or invocation channel outbound"]]
Ask and wait for an answer: the REST API inbound, an invocation channel outbound.
[[+ step=5 | text="Batch → file import"]]
Move a batch: a file import, with preview and an error file.
[[+ step=6 | text="Stream → Kafka, keyed"]]
And stream high volumes: Kafka, keyed by record.
[[PH photo | id=S25c | family=photo | layout=photo_full | text="Interface tables: legacy, not forbidden" | photo="Old filing cabinet drawers half open, warm light" | kw="filing cabinet drawers; archive drawers" | src="Pexels or Unsplash" | motion="Ken Burns; caption slides in" | query="filing cabinet drawers" | fallback="drawn plate: Old filing cabinet drawers half open, warm light"]]
Interface tables still exist in the framework, for partners that can only read and write database tables. On Maximo Application Suite 9 the database sits behind the cluster, so outside access becomes a security design question. Keep them where they already work, and don't start new ones.

---

## 7. Kafka: two jobs, two diagrams

#part 4
[[CW chapter_wipe | id=S26 | family=drawn | chapter=7 | text="Kafka: two jobs, two diagrams" | hold=0.6 | sfx=whoosh | motion="0.6 s green split-bar wipe"]]
[[T04 architecture | id=S27 | family=drawn | layout=arch_map | text="Two jobs for Kafka" | motion="left diagram in green: Kafka as Manage's message provider, inside the integration framework; right diagram in violet: Kafka as a company event backbone with many producers and consumers; a red line between them labelled 'separate topics, owners, retention'" | beats=1.0;3.0;5.0]]
**NARRATION:** Kafka turns up in Maximo projects in two different jobs, and mixing them causes most of the trouble.
[[+ step=2 | text="Job 1: Manage's message provider"]]
In the first job, Kafka is simply the provider behind the integration framework's queues: Manage's own messages, consumed by Manage's own cron tasks.
[[+ step=3 | text="Job 2: the company event backbone"]]
In the second, it's a company-wide event backbone, where many systems publish and subscribe.
[[V1 slide | id=V05 | family=slide | layout=v1_boxes | text="Two jobs, kept apart" | boxes="Separate topics; Separate owners; Separate retention; One cluster is fine" | highlight="Separate retention" | motion="four boxes stack in from the bottom; a dividing line draws between the green and violet halves; highlight settles on retention" | beats=0.5;1.3;2.1;2.9]]
Give the two jobs separate topics, separate owners and separate retention settings, even if they share a cluster.
[[PH photo | id=P03 | family=photo | layout=photo_full | text="Retention is a clock" | photo="Analogue wall clock in a dim server room, racks blurred behind" | query="wall clock server room" | kw="clock data centre; server room clock" | src="Pexels or Pixabay" | fallback="drawn: a clock face sweeping over a conveyor of message icons" | motion="Ken Burns 100 to 108%; second hand overlay ticks"]]
Now the clock. IBM's documentation is clear that Manage doesn't delete Kafka messages after processing. They leave when the topic's retention runs out, read or not.
[[T09 chart | id=S28 | family=drawn | layout=chart_stack | text="The race: consumer lag against retention" | motion="a retention band sits at 72 hours; consumer lag bars grow during a weekend outage: 20 h, 44 h, 70 h, then cross the band; messages past the line fade out" | illustrative=true | tag="Synthetic example" | beats=1.0;2.5;4.0;5.5]]
So picture a consumer stopped on Friday evening, with a seventy-two hour retention. By Monday night the oldest unread messages start to disappear. No error, no dead-letter queue, nothing to reprocess.
[[KT kinetic | id=S29 | family=drawn | layout=kt_center | text="Kafka doesn't delete. It forgets." | motion="message icon fades from a conveyor as a clock sweeps past"]]
Kafka doesn't delete your message. It forgets it.
[[V1 slide | id=V06 | family=slide | layout=v1_boxes | text="Watch the lag" | boxes="kafka-consumer-groups --describe; LAG per partition; Provider metric; Alert at half the retention" | highlight="Alert at half the retention" | motion="v1 boxes linked by arrows build left to right; a lag gauge needle inside the third box climbs to the half mark and turns amber" | beats=0.6;1.6;2.6;3.6]]
Watch the race. By Saturday afternoon the lag is twenty hours. By Sunday afternoon, forty-four. By Monday evening, seventy, with two hours left on the clock. An alert at half the retention, thirty-six hours, would have fired on Sunday morning, a day and a half before the first message vanished. The Kafka consumer-groups command, with describe, shows the lag for every partition, and most providers publish it as a metric you can alert on.
[[T13 checklist | id=S30 | family=drawn | text="Retention rules" | items="Retention longer than your longest credible outage, plus margin; Alert on lag at half the retention; Message size property matches the broker limit; Provider compatible with the documented client level; Know where the data lives in a regional failure" | motion="items tick as spoken" | sfx=tick]]
So set retention longer than your longest credible outage, with margin. Alert on lag when it reaches half the retention. Match Manage's message size property to the broker's limit. Use a provider compatible with the client level IBM documents. And know where the data lives in a disaster: Microsoft's guidance for Azure notes that Event Hubs isn't a supported Kafka endpoint for the suite, and that data in the default in-cluster Kafka is likely lost in a disaster recovery.

---

## 8. Publish channels without the noise

#part 5
[[CW chapter_wipe | id=S31 | family=drawn | chapter=8 | text="Publish channels without the noise" | hold=0.6 | sfx=whoosh | motion="0.6 s green split-bar wipe"]]
[[PH photo | id=S32 | family=photo | layout=photo_band | text="Every save, or every change that matters?" | photo="Crowded mailbox slot overflowing with envelopes, close up" | kw="overflowing mailbox letters; mail pile" | src="Pexels or Unsplash" | motion="Ken Burns; band caption" | query="overflowing mailbox letters" | fallback="drawn plate: Crowded mailbox slot overflowing with envelopes, close up"]]
**NARRATION:** One more pattern, because it turns quiet interfaces into noisy ones. A publish channel fires on every save of the record, unless you tell it otherwise.
[[T08 metric | id=S33 | family=drawn | layout=metric_cards | text="Messages a day, before and after a filter" | motion="counter one ticks to 48,000; a filter icon drops; counter two ticks to 3,100; a third card shows 'partner CPU: -80%'" | illustrative=true | tag="Synthetic example" | sfx=tick | beats=1.0;2.5;4.0]]
In a synthetic estate, a work order channel sent forty-eight thousand messages a day, because every edit of a description or a log entry counted as a change. The partner only needed status changes. An event filter cut it to about three thousand, one message in sixteen, and the partner's overnight backlog disappeared with it.
[[T12 code | id=S34 | family=drawn | layout=code_editor | lang=python | text="Publish only what the partner needs" | motion="a short automation-script filter types in; the status comparison line highlights green" | label="Illustrative, confirm for your release" | beats=1.0;2.5]]
Filter at the source. Use a processing rule or a small automation script on the channel that skips the message unless the fields the partner cares about have changed. It's cheaper than any amount of tuning downstream.
[[PH photo | id=P04 | family=photo | layout=photo_split | text="Smaller messages move faster" | photo="Small parcels moving on a warehouse conveyor belt, shallow depth of field, no logos" | query="small parcels conveyor belt warehouse" | kw="parcel conveyor; packages conveyor belt" | src="Pexels or Pixabay" | fallback="drawn: a fat message envelope trimmed to a slim one by scissors" | motion="Ken Burns slow push; caption slides from the right"]]
Trim the payload while you're there. A partner that needs a status and a finish date doesn't need the long description, every log entry and the full task list in each message. Smaller messages queue faster, and they stay under the broker's size limit.
[[T15 challenger | id=S35 | family=drawn | who=CHALLENGER | text="Isn't a nightly full extract simpler than all this?" | motion="question card slides in from the left; words appear with the voice"]]
**CHALLENGER:** Wouldn't a nightly full extract be simpler than all of this?
[[T03 pip | id=S36 | family=drawn | pip=Mark | main="a nightly extract icon labelled 'fine for reporting'; an arrow towards an operational dispatch icon crossed out" | text="Fine for reporting. Not for operations." | motion="Mark PiP lower left; icons slide; cross draws on the operational arrow" | beats=1.0;2.5]]
**MARK:** For reporting, often yes. For operations, no. A contractor working from last night's list dispatches engineers to jobs that closed this morning. Match the pattern to how fresh the partner's decisions need to be.

---

## 9. Run the rig every month

[[CW chapter_wipe | id=S36a | family=drawn | chapter=9 | text="Run the rig every month" | hold=0.6 | sfx=whoosh | motion="0.6 s green split-bar wipe"]]
[[PH photo | id=P05 | family=photo | layout=photo_band | text="One hour, in test" | photo="Test bench with a network switch, patch cables and a laptop, no logos" | query="network test lab bench equipment" | kw="network lab bench; test equipment switch" | src="Pexels or Unsplash" | fallback="drawn: a rig board with four toggle switches" | motion="Ken Burns 100 to 106%; band caption"]]
**NARRATION:** The rig isn't a metaphor. You can run it in a test environment in one hour.
[[T14 timeline | id=S36b | family=drawn | text="A one-hour failure drill, in test" | steps="00:00 point the endpoint at a closed port; 00:15 send one record with a control character; 00:30 resubmit a processed message; 00:45 send two updates with swapped change dates; 01:00 read the results" | motion="timeline draws; each stop flips a switch on the rig; results appear as green or red chips" | beats=1.0;2.5;4.0;5.5;7.0]]
[[+ step=2 | text="Partner down"]]
Point the endpoint at a closed port for fifteen minutes, and check that the queue holds and the depth alert fires.
[[+ step=3 | text="Bad message"]]
Send one record with a control character, and check it's set aside while the rest flow.
[[+ step=4 | text="Duplicate"]]
Resubmit a message that was already processed, and check the partner ignores it.
[[+ step=5 | text="Order flip"]]
Send two updates with swapped change dates, and check the older one is dropped.
[[KT kinetic | id=S36c | family=drawn | layout=kt_stack | text="Four switches. One hour. Every month." | motion="three lines stack; calendar icon"]]
Four switches, one hour, every month, and after every Manage update.

---

## 10. Fixing interface B

[[CW chapter_wipe | id=S36d | family=drawn | chapter=10 | text="Fixing interface B" | hold=0.6 | sfx=whoosh | motion="0.6 s green split-bar wipe"]]
[[PH photo | id=P06 | family=photo | layout=photo_frame | text="Interface B, rebuilt" | photo="Contractor van parked outside a modern office building at morning, no logos or plates" | query="maintenance van outside office building morning" | kw="service van building; facilities contractor van" | src="Pexels or Pixabay" | fallback="drawn: contractor building icon with a fresh green connection line to Manage" | tag="Synthetic example" | motion="slow push-in; caption"]]
**NARRATION:** So what does interface B look like after the fix? Four changes, none of them heroic.
[[T04 architecture | id=S36e | family=drawn | layout=arch_morph | text="B, redesigned" | motion="B's 'poll everything every minute' loop morphs into: publish channel for status changes → contractor; delta pull every fifteen minutes as a backstop; contractor updates in through a queued enterprise service with a change-date check; an owner badge pins on" | beats=1.0;2.5;4.0;5.5]]
[[+ step=2 | text="Push status changes"]]
Manage pushes status changes to the contractor through a filtered publish channel, so news arrives in seconds, not on the next poll.
[[+ step=3 | text="Delta pull as backstop"]]
The contractor still pulls, every fifteen minutes, but only what changed since its last successful run, as a safety net.
[[+ step=4 | text="Updates in through a queue, with a date check"]]
Its updates come back through a queued enterprise service, each with a reference and a change date, so duplicates and stale updates are dropped.
[[+ step=5 | text="A named owner"]]
And the interface gets a named owner on both sides.
[[PH photo | id=S36f | family=photo | layout=photo_split | text="Forty seconds a minute, down to none" | photo="Calm office desk with a closed laptop and a plant, daylight" | kw="calm office desk plant; tidy desk daylight" | src="Pexels or Unsplash" | tag="Synthetic example" | motion="slow push-in; caption" | query="calm office desk plant" | fallback="drawn plate: Calm office desk with a closed laptop and a plant, daylight"]]
In the synthetic version of this story, the weekly ticket stopped, and so did the forty seconds of load Manage carried every minute of every day.

---

## 11. Recap

#part 6
[[CW chapter_wipe | id=S37 | family=drawn | chapter=11 | text="Recap" | hold=0.6 | sfx=whoosh | motion="0.6 s green split-bar wipe"]]
[[T02 presenter | id=S38 | family=drawn | slot=[MARK ON SCREEN] | layout=recap, Mark right, the rig's four switches left turning green one by one | text="What held, switch by switch" | motion="switches flip green as each is named" | beats=1.0;2.0;3.0;4.0;5.0]]
**MARK:** Back to the rig. Partner down: a queue holds it and something patient retries. Bad message: send less, and set aside fast. Duplicate: every message carries a key, and the receiver checks it. Order flip: compare change dates, always. And with Kafka, retention is a deadline, so alert on lag long before it.
[[KT kinetic | id=S39 | family=drawn | layout=kt_plate | text="Design for the bad day." | motion="words on a plate; heartbeat motif flatlines then recovers"]]
Interface A wasn't lucky. It was designed for the bad day.
[[PH photo | id=S40 | family=photo | layout=photo_frame | text="Next: the key nobody owns" | photo="Single old brass key on a wooden table, dramatic side light" | kw="old key table; brass key close up" | src="Pexels or Unsplash" | motion="teaser: slow push-in; caption 'Next: secure data exchange'" | query="old key table" | fallback="drawn plate: Single old brass key on a wooden table, dramatic side light"]]
Next time: a four-year-old API key, still working, and nobody can say who holds it. Secure data exchange.
[[EC end_card | id=S41 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | pointers="Next: Secure data exchange; Full guide with the failure-injection test plan on scaitechs.com" | disclaimer="Indicative information only. Examples are synthetic. Validate with IBM documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="elements slide in staggered; music rises"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated, and every example is synthetic. Test every pattern in your own environment.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S10:
    groups: ["09:00", "10:00", "11:00", "12:00", "13:00", "13:08"]
    series:
      - {name: "A: queue depth", values: [0, 30, 60, 90, 120, 0]}
      - {name: "B: records received", values: [0, 0, 0, 0, 0, 0]}
    note: "synthetic; A drains 120 orders in 8 minutes after recovery"
  S13:
    code: |
      {"wonum": "WO-48812", "siteid": "S1",
       "description": "Replace door closer\u0007 per tenant email",   <- control character
       "status": "APPR"}
  S24:
    code: |
      arrives 10:02:10  {"wonum": "WO-48812", "status": "COMP",  "changedate": "10:02:07"}
      arrives 10:02:11  {"wonum": "WO-48812", "status": "INPRG", "changedate": "10:01:55"}
      ---
      receiver: if incoming.changedate <= stored.changedate: acknowledge and ignore
  S25:
    columns: ["How", "Cost", "Use when"]
    rows:
      - ["Sequential queue", "one at a time", "throughput", "few, order-critical flows"]
      - ["Kafka partition key per record", "order per key", "design effort", "high volume"]
      - ["Change-date check at receiver", "stale updates dropped", "one comparison", "always, as a safety net"]
  S28:
    groups: ["Fri 20:00", "Sat 16:00", "Sun 16:00", "Mon 18:00", "Mon 22:00"]
    series:
      - {name: "Consumer lag (hours)", values: [0, 20, 44, 70, 74]}
      - {name: "Retention (hours)", values: [72, 72, 72, 72, 72]}
    note: "synthetic; messages older than 72 h expire unread"
  S33:
    counters:
      - {label: "Messages a day, unfiltered", value: 48000, colour: amber}
      - {label: "Messages a day, status changes only", value: 3100, colour: green}
      - {label: "Partner processing load", value: "-80%", colour: blue}
  S34:
    code: |
      # automation script on the publish channel's event filter (illustrative)
      # skip unless status or the scheduled finish has changed
      if not (mbo.isModified("STATUS") or mbo.isModified("SCHEDFINISH")):
          evalresult = True    # True = skip this event
```
