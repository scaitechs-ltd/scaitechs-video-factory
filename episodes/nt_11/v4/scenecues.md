---
title: NT_11 scene cues v4.0 (Visual Standard v3 engine, rewrite of 22 Dec 2026)
clearance: public
source: narration.md in this folder (narration below is identical, word for word)
author: Flavio Negri
presenter: Ada (AI-generated presenter, labelled as AI on screen)
method: "Written from the compact source with tools/build.py; est times at 150 wpm; checked with the pre-gate in this folder's review.md. Engine gate tools/gate_v3.py runs only after narration is recorded and rendered."
---

# Workflow Automation in MRI Evolution: Rules, Escalations and Notifications That People Still Read

**Series:** MRI Evolution and MRI Concept. No episode numbers on screen. **Presenter:** Ada (AI-generated, labelled on screen; no face until Flavio decides on faces). **Challenger:** placeholder voice `[CHALLENGER]`, name not approved.
**Accent colour:** MRI teal #00857C, alert magenta #C2185B. **Episode identity (must differ from siblings):** "notification storm: envelopes pile into an inbox counter; hero diagram = the five-part rule card that every automation is written on". **Opening:** "cold open on a storm: B-roll of envelopes streaming into a tray while a counter races to 520; Ada's dare lands on a kinetic plate"
**Structure (own to this episode, see ../VARIETY.md):** opening type Storm (counter + dare); hero visual: the five-part rule card that every automation is written on; chapter card: envelope flap: an envelope opens and the chapter card slides out; intro title with the AI label, roadmap (no presenter shot); chapter openers PQKQQAP (P photo, K kinetic then photo, Q presenter PiP over photo, A presenter then photo), close: kinetic line, then checklist recap, then presenter, then end card; running device: the inbox counter returns in the corner and ticks down as this chapter's rule takes effect.
**Format:** 16:9 master 1920x1080, long format. Product names in full; DB2, ORACLE, SQL SERVER in capitals on screen; Microsoft product names as Microsoft writes them ("SQL Server Reporting Services": open house-style decision for Flavio).

## How to read this file

- Same conventions as MAS92_Ep00_SceneCues_v3.1: cues in `[[...]]` on their own line, stripped before TTS; a scene lasts until the next scene cue; `[[+ ...]]` is a build step aligned to the next word; data payloads in the YAML block at the end, keyed by scene id.
- Asset policy: Pexels, Pixabay or Unsplash only, logged in assets/manifest.csv; no logos, no recognisable people, no real client sites, no AI images imitating product screens. Simulated product screens are drawn by the engine and labelled "Simulated screen". Every scenario number carries the tag "Synthetic example".
- Every scene carries `family=drawn|photo|slide` (addendum 22 Dec 01:40): drawn = new v3 engine scenes; photo = real stock photo or B-roll with slow Ken Burns, with a `stock` search query and a drawn `fallback`; slide = version-1-style multi-box slide, animated (boxes enter one by one, highlight moves, boxes slide or scale). Never more than two scenes in a row from one family; chapter wipes are furniture and not counted.
- `est` is an estimate at 150 words a minute; the engine re-times every scene against the recorded narration.

## Notes for the illustrator and the render

- Differentiation: this episode owns the runtime automation (rule card, assignment, escalation, notifications, out-of-hours, live optimisation). Configuration foundations (layers, service level definitions, roles, fields) belong to the configuration episode; quotes, authorisation thresholds, permits and supplier status rights belong to the MRI Concept workflow episode.
- Hero diagram: the five-part rule card; reused for the escalation ladder and the inbox waterfall.
- Inbox arithmetic: 520 - 380 - 80 = 60. MRI non-affiliation spoken in 0B and on the end card.

---

## 0. Hook

[[T01 hook_burst | id=S01 | family=photo | text="520 emails a week. 60 mattered." | broll="Real B-roll (stock clip) with drawn overlay: envelopes stream into an inbox tray; a counter races to 520; most envelopes fade to grey, 60 keep a red action flag" | kw="email envelopes stream; inbox tray papers" | motion="drawn plate push-in from frame 1; words punch in" | beats=0.8;1.8;2.8;3.8 | sfx=whoosh | stock="email envelopes stream" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | opening_style="storm: envelopes stream in, counter races, then freeze-frame" | est="0:00.0-0:06.8 (7 s)"]]
**ADA:** Five hundred and twenty workflow emails a week, to one contract manager. Sixty of them needed action.
[[KT kinetic | id=S02 | family=drawn | text="Guess which sixty?" | motion="sixty red-flagged envelopes lift out of the grey pile; question mark draws" | sfx=tick | est="0:06.8-0:08.8 (2 s)"]]
Guess which sixty got missed.
[[TS title_slide | id=S03 | family=slide | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | text="Rules, escalations and notifications that people still read" | motion="title elements slide in staggered 0.1 s" | beats=1.0;2.0 | series="MRI Evolution and MRI Concept" | subtitle="Workflow automation in MRI Evolution" | layout_hint="title holds while the presenter introduces herself; AI-presenter label under the title" | est="0:08.8-0:18.0 (9 s)"]]
Today, how to design automation in MRI Evolution so the helpdesk trusts it, and the people it notifies still read what it sends.

---

## 0B. What you'll get

**ADA:** I'm Ada, an AI-generated presenter. We're independent of MRI Software, and the editor screens differ by release, so we'll focus on design, which doesn't.
[[T14 timeline | id=S04 | family=drawn | layout="envelope conveyor: seven envelopes travel along a belt and open as each stop is named" | text="Seven stops" | steps="Three kinds of workflow; The rule card; Assignment that sticks; The escalation ladder; The inbox diet; Nights and live systems; The register" | motion="roadmap as envelope conveyor: seven envelopes travel along a belt and open as each stop is named" | beats=0.5;1.5;2.5;3.5;4.5;5.5;6.5 | est="0:27.6-0:50.4 (23 s)"]]
Seven stops. Three things people mean by workflow. A five-part rule card you fill in before building anything. Assignment rules the helpdesk doesn't override. An escalation ladder that prevents failures instead of reporting them. An inbox diet. What happens at night, and in systems that are already live. And the register that lets someone else take over.

---

## 1. Three things people call workflow

[[CW chapter_wipe | id=S05 | chapter=1 | text="Three things people call workflow" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: envelope flap: an envelope opens and the chapter card slides out; chapter bar updates"]]
[[PH photo | id=S06 | family=photo | text="One word, three jobs" | photo="Full-bleed: three different tools laid side by side on a workbench (a spanner, a timer, a bell), soft light" | kw="tools on workbench; flat lay tools" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; each tool gets a label as named" | beats=1.5;3.5 | stock="tools on workbench" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="0:51.0-0:56.2 (5 s)"]]
**ADA:** People use one word for three different things, and most confusion starts there.
[[T04 architecture | id=S07 | family=drawn | text="Three kinds, three risks" | motion="three columns build as named: process flow, automation, notification; under each a risk card drops: workarounds, hidden behaviour, noise" | beats=1.0;2.0;3.0;4.0;5.0 | est="0:56.2-1:36.6 (40 s)"]]
The first is the life of a record: a reactive job going from logged to closed, or a quote going from requested to approved. When those steps don't match how the site really works, people invent workarounds, and the system records a fiction. The second is the system acting by itself, with no person involved: picking an engineer, raising a priority, creating a follow-on job. The danger there is behaviour nobody remembers switching on. The third is telling people things. Its danger is volume. An alert that nobody reads is worse than no alert, because everyone believes someone else saw it.
[[T10 pitfall | id=S08 | family=slide | text="The rule nobody remembered" | motion="card: 'Priority raised to P1 for all jobs in Block A'; card shakes; flips to 'built for a 2-week shutdown, never switched off'" | beats=1.5;3.5 | est="1:36.6-1:53.4 (17 s)"]]
A synthetic example of the second danger. A rule raised every job in one block to emergency priority. It was built for a two-week shutdown three years earlier, and never switched off. The block's emergency figures looked terrible, and nobody knew why.
[[KT kinetic | id=S09 | family=drawn | text="Every rule needs an owner." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="1:53.4-1:58.6 (5 s)"]]
A good design uses all three, sparingly, and every rule has an owner.
[[T03 pip | id=S10 | family=drawn | pip=Ada | text="Two owners, two jobs" | main="two role cards: administrator builds and documents; process owner decides and reviews monthly" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="1:58.6-2:20.6 (22 s)"]]
The administrator builds and documents the rules. The process owner, usually the helpdesk or service manager, decides what they should do, and chairs a short monthly review of the measures. When those two roles are the same person, nobody challenges the rules, and the rules slowly start to serve the system instead of the service.
[[T08 metric | id=S11 | family=slide | text="Tracker: Three things people call workflow" | motion="running device: the inbox counter returns in the corner and ticks down as this chapter's rule takes effect" | beats=0.5;1.5;2.5 | est="2:20.6-2:28.2 (8 s)"]]
Put both names on every rule, from day one, and review them every month in under half an hour.

---

## 2. The rule card

[[CW chapter_wipe | id=S12 | chapter=2 | text="The rule card" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: envelope flap: an envelope opens and the chapter card slides out; chapter bar updates"]]
[[T03 pip | id=S13 | family=photo | pip=Ada | text="Write it before you build it" | kw="index card pencil desk; blank card desk" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: an index card and a pencil on a desk, the card blank, morning light" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="index card pencil desk" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="2:28.8-2:37.2 (8 s)"]]
**ADA:** Whatever your editor looks like, almost every rule has five parts. Write them on a card before anyone opens the editor.
[[T12 code | id=S14 | family=slide | text="The five-part rule card" | motion="card fills line by line as named: trigger, condition, action, recipient, exit" | beats=1.0;2.0;3.0;4.0;5.0 | label="Illustrative design card" | lang="text" | est="2:37.2-2:51.6 (14 s)"]]
A trigger: when does it wake up? A condition: does it apply to this record? An action: what happens? A recipient: who or what is affected? And an exit: does it run once, repeat, or stop?
[[T07 comparison | id=S15 | family=slide | text="Synthetic clause, written as a rule" | motion="left: contract clause text; right: the rule card filled in; three red question marks pop beside the card" | beats=1.0;2.5;4.0 | est="2:51.6-3:26.8 (35 s)"]]
Here's a synthetic clause. Water leaks must be accepted within twenty minutes, and the duty manager is told if nobody is on site within an hour. As a rule card: trigger at twenty minutes after logging. Condition: problem code water leak, and status not accepted. Action: send the job to the on-call plumber's phone. Exit: once. A second card handles the hour: trigger at sixty minutes, condition not on site, action a text message to the duty manager, exit once. Two small cards, each testable on its own.
[[KT kinetic | id=S16 | family=drawn | text="Three hidden questions." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="3:26.8-3:29.2 (2 s)"]]
Written down, three questions jump out.
[[T13 checklist | id=S17 | family=slide | text="Questions the card exposes" | items="Who is on call tonight, and where is the rota?; What if the job is downgraded at minute 19?; What if it's logged at ten to midnight?" | motion="items tick on the spoken word; progress ring fills" | beats=1.0;2.5;4.0 | sfx=tick | est="3:29.2-3:54.8 (26 s)"]]
Where does the system find tonight's on-call plumber? What if the job is downgraded at minute nineteen? And what if it's logged at ten to midnight, when the duty manager's email goes to an empty office? Each one needs an answer before anyone builds anything. Usually the answer is a data fix, like a rota the system can read, rather than a cleverer rule.
[[T15 challenger | id=S18 | family=drawn | who=[CHALLENGER] | text="Isn't that slower than just building it?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="3:54.8-4:00.0 (5 s)"]]
**[CHALLENGER]:** Isn't writing cards slower than just building the rule?
**ADA:** By about ten minutes.
[[T08 metric | id=S19 | family=slide | text="Tracker: The rule card" | motion="running device: the inbox counter returns in the corner and ticks down as this chapter's rule takes effect" | beats=0.5;1.5;2.5 | est="4:00.0-4:06.4 (6 s)"]]
And it saves the week you'd spend explaining why the rule woke up the wrong person.

---

## 3. Assignment that sticks

[[CW chapter_wipe | id=S20 | chapter=3 | text="Assignment that sticks" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: envelope flap: an envelope opens and the chapter card slides out; chapter bar updates"]]
[[KT kinetic | id=S21 | family=slide | text="The right engineer, first time" | motion="chapter question punches in word by word; accent underline draws" | sfx=tick | est="4:07.0-4:10.2 (3 s)"]]
**ADA:** The rule people notice most is automatic assignment.
[[PH photo | id=S22 | family=photo | text="The right engineer, first time" | photo="Full-bleed: an engineer's tool bag and hard hat by a van door, early morning, no faces or logos" | kw="tool bag van door; engineer equipment morning" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.5;3.5 | stock="tool bag van door" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="4:10.2-4:13.0 (3 s)"]]
Done well, the helpdesk barely touches it.
[[T04 architecture | id=S23 | family=drawn | text="Assignment by derivation" | motion="chain builds: problem code gives trade; location gives team; time gives in hours or on call; no one available gives approved supplier; a manual override lane with a 'reason' chip runs alongside" | beats=1.0;2.0;3.0;4.0;5.0 | est="4:13.0-4:53.8 (41 s)"]]
Build it as a chain of lookups. The problem code tells you the trade. The location tells you which team covers it. The clock and the calendar tell you whether that's the day team or the on-call rota. If the chain finds nobody, the job goes to the approved supplier for that trade and area. Beside the chain, keep a manual lane: the helpdesk can always reassign, but must pick a reason. And the chain ends at a team, a rota or a role, never at a named engineer, because named engineers take holidays and their jobs sit unseen until they're back.
[[T09 chart | id=S24 | family=drawn | text="Synthetic example: override rate by trade" | motion="bars grow per trade; heating and ventilation bar climbs to 64 percent and turns magenta; then drops to 11 percent after the fix" | beats=1.0;2.5;4.0 | illustrative=true | tag="Synthetic example" | est="4:53.8-5:15.8 (22 s)"]]
Then measure the override rate by trade, every month, because overrides are the helpdesk telling you the rule is wrong, politely. In a synthetic team, the helpdesk overrode almost two in three heating and ventilation assignments. The team had quietly split into refrigeration specialists and general heating engineers, but the rule still knew one trade.
[[KT kinetic | id=S25 | family=photo | text="One code split. Overrides fell." | kw="tool bag van door; engineer equipment morning" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="tool bag van door" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="5:15.8-5:19.8 (4 s)"]]
One problem code split, and overrides fell to eleven percent.
[[T10 pitfall | id=S26 | family=slide | text="The rule that fights the helpdesk" | motion="card: auto-assign rule re-fires on save and undoes a manual reassignment; card shakes; flips to 'run on logging only; never after an override'" | beats=1.5;3.5 | est="5:19.8-5:32.6 (13 s)"]]
A related trap: an assignment rule that fires again whenever the job is saved, and quietly undoes the helpdesk's manual reassignment. Make assignment run once, at logging, and never after an override.
[[T08 metric | id=S27 | family=slide | text="Tracker: Assignment that sticks" | motion="running device: the inbox counter returns in the corner and ticks down as this chapter's rule takes effect" | beats=0.5;1.5;2.5 | est="5:32.6-5:39.8 (7 s)"]]
Then test it the way the helpdesk works: reassign, save twice, and check the engineer hasn't changed back.

---

## 4. The escalation ladder

[[CW chapter_wipe | id=S28 | chapter=4 | text="The escalation ladder" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: envelope flap: an envelope opens and the chapter card slides out; chapter bar updates"]]
[[T03 pip | id=S29 | family=photo | pip=Ada | text="Prevent, don't report" | kw="ladder against wall light; ladder shadow" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: a ladder against a wall with three rungs lit in different colours by sunlight through blinds" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="ladder against wall light" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="5:40.4-5:45.2 (5 s)"]]
**ADA:** Most escalations are designed to report failures. The good ones prevent them.
[[T05 migration_path | id=S30 | family=drawn | text="Escalate before failure" | steps="50% of target: team leader sees it on screen; 75%: duty supervisor by text; 100%: contract manager in a daily digest" | motion="a job token climbs the ladder as the clock fills; first two rungs glow green 'prevent', last rung grey 'report'" | beats=1.0;2.0;3.0;4.0 | est="5:45.2-6:20.8 (36 s)"]]
At half the target time with no engineer accepted, the team leader sees it on a screen. At three quarters, the duty supervisor gets a text message. Only at failure does the contract manager hear about it, ideally in one daily digest rather than one email per breach. The first two steps prevent failures. The third only reports one. In a synthetic month, the first rung alone recovered most jobs that would have breached, because a team leader seeing a job at half time can still move an engineer.
[[KT kinetic | id=S31 | family=photo | text="Limits in one table." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="Limits in one table." | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="6:20.8-6:24.8 (4 s)"]]
And for quotes, keep the approval limits in one table.
[[T03 pip | id=S32 | family=drawn | pip=Ada | text="Quotes: remind, then escalate" | main="quote ladder: reminder at 48 hours, escalation at 5 working days; one limits table beside it" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="6:24.8-6:36.8 (12 s)"]]
A reminder to the approver at forty-eight hours, an escalation at five working days, and the limits for every approver in one table, not in a separate rule per person.
[[T08 metric | id=S33 | family=slide | text="Tracker: The escalation ladder" | motion="running device: the inbox counter returns in the corner and ticks down as this chapter's rule takes effect" | beats=0.5;1.5;2.5 | est="6:36.8-6:41.2 (4 s)"]]
When an approver changes, you edit a row, not a rule.

---

## 5. The inbox diet

[[CW chapter_wipe | id=S34 | chapter=5 | text="The inbox diet" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: envelope flap: an envelope opens and the chapter card slides out; chapter bar updates"]]
[[T03 pip | id=S35 | family=photo | pip=Ada | text="The so-what test" | kw="phone face down desk; sticky note desk" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: a desk with a phone face down and a closed laptop, a sticky note reading 'so what?' in handwriting" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="phone face down desk" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="6:41.8-6:58.6 (17 s)"]]
**ADA:** Back to the inbox from the opening. Apply one test to every message: what does the reader do when it arrives? If the honest answer is nothing, it's information, and information belongs on a dashboard they can look at when they choose.
[[T09 chart | id=S36 | family=drawn | text="Synthetic example: one manager's week" | motion="waterfall: 520 emails; minus 380 logged and completed notices to a dashboard; minus 80 single breach emails into one daily digest; 60 actionable remain in magenta" | beats=1.0;2.0;3.0;4.0 | illustrative=true | tag="Synthetic example" | est="6:58.6-7:24.2 (26 s)"]]
In our synthetic week, three hundred and eighty of the five hundred and twenty emails were job logged and job completed notices. No action needed, so they moved to a dashboard. Eighty individual breach emails became one daily digest, sent at half past seven, before the morning call. About sixty remained, and every one of them needed action. The manager started reading them again.
[[T12 code | id=S37 | family=slide | text="A subject line that does the work" | motion="vague subject strikes through; the specific one types in" | beats=1.0;2.5 | label="Illustrative" | lang="text" | est="7:24.2-7:49.0 (25 s)"]]
Write subject lines that say what, where, how late, and what to do, so the reader can act from the preview on a phone without opening anything. Send to roles, not names. And count notifications per recipient every month. When someone crosses the agreed limit, review the rules that feed them, before they set up an inbox filter and stop seeing everything.
[[T15 challenger | id=S38 | family=drawn | who=[CHALLENGER] | text="How do we test rules without spamming people?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="7:49.0-7:53.0 (4 s)"]]
**[CHALLENGER]:** How do we test new rules without spamming real people?
[[KT kinetic | id=S39 | family=drawn | text="Never test on real people." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="7:53.0-7:55.0 (2 s)"]]
**ADA:** Never test on real people.
[[T10 pitfall | id=S40 | family=slide | text="Forty emails to the client" | motion="card: test escalation fires 40 emails to a client's head of estates; card shakes; flips to 'test recipients = test mailbox; switch on in production only after sign-off'" | beats=1.5;3.5 | est="7:55.0-7:58.2 (3 s)"]]
Point every test recipient at a test mailbox.
[[T08 metric | id=S41 | family=slide | text="Tracker: The inbox diet" | motion="running device: the inbox counter returns in the corner and ticks down as this chapter's rule takes effect" | beats=0.5;1.5;2.5 | est="7:58.2-8:05.4 (7 s)"]]
Forty test escalation emails to a client's head of estates is a story that gets told for years.

---

## 6. Nights, mobiles and live systems

[[CW chapter_wipe | id=S42 | chapter=6 | text="Nights, mobiles and live systems" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: envelope flap: an envelope opens and the chapter card slides out; chapter bar updates"]]
[[T02 presenter | id=S43 | family=drawn | slot=[ADA ON SCREEN] | text="Out of hours is the real test" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | layout_hint="presenter opens the chapter to camera; chapter question as a side caption" | est="8:06.0-8:09.6 (4 s)"]]
**ADA:** Daytime rules get tested by the helpdesk every hour.
[[PH photo | id=S44 | family=photo | text="Out of hours is the real test" | photo="Full-bleed: a city street at night with one lit office window, rain on the pavement" | kw="city street night rain; lit window night" | src="Pexels or Pixabay" | motion="slow push-in on the lit window" | beats=1.5;3.5 | stock="city street night rain" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="8:09.6-8:16.0 (6 s)"]]
Night-time rules get tested by a real leak at two in the morning, with nobody watching.
[[T05 migration_path | id=S45 | family=drawn | text="A night-time water leak, minute by minute" | steps="02:04 logged by the security guard; 02:04 contract calendar says out of hours; 02:05 app task and text to first on-call; 02:20 no acceptance, second on-call; 02:34 phone call to duty manager; 07:00 overnight list on the helpdesk screen" | motion="a clock face advances; the job token moves stage to stage; the 02:20 stage flashes magenta" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | est="8:16.0-8:51.6 (36 s)"]]
Follow one synthetic job. The guard logs a leak at four minutes past two. The calendar knows it's out of hours, so the job goes to the first on-call engineer as an app task and a text message. Fifteen minutes pass with no acceptance, so it goes to the second on-call. At half past, the duty manager gets a phone call, not an email. And at seven, the helpdesk opens a list of everything that happened overnight, so nobody starts the day by discovering it from an angry occupier.
[[KT kinetic | id=S46 | family=drawn | text="The rota failed, not the rule." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="8:51.6-8:56.8 (5 s)"]]
In our example, the weak link wasn't the rule. It was the rota.
[[PH photo | id=S47 | family=photo | text="A rule is only as good as its data" | photo="Full-bleed: a printed staff rota pinned to a noticeboard, dates crossed out, slightly curled, names unreadable" | kw="rota noticeboard; schedule pinned board" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%; a '41 days old' stamp lands" | beats=1.5;3.5 | stock="rota noticeboard" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="8:56.8-9:16.4 (20 s)"]]
The first on-call had changed jobs a month earlier, and the rota still listed them. A perfect rule pointing at stale data is worse than no rule, because everyone assumes the system has it covered. So give the rota an owner and a weekly check, exactly like a rule.
[[T08 metric | id=S48 | family=drawn | text="Synthetic example: check before you automate" | motion="counters roll: jobs with an on-site status 78 percent; target 90 percent; rota last updated 41 days ago" | beats=1.0;2.0;3.0 | tag="Synthetic example" | est="9:16.4-9:35.2 (19 s)"]]
The same applies to the mobile app. Many rules depend on engineers setting on site. If fewer than about nine in ten jobs carry that status, escalations fire on jobs that are actually progressing, and the helpdesk learns to ignore them. Fix adoption first, then add rules.
[[T11 risk_heatmap | id=S49 | family=drawn | text="Optimising a live rule set" | motion="grid of rules against signals fills: last fired over a year ago, two rules set the same field, rule re-fires after override, old and new escalation both live" | beats=1.0;2.0;3.0;4.0 | est="9:35.2-10:08.0 (33 s)"]]
Most of you inherit automation rather than design it. So list every active rule with its owner and the date it last fired. Rules silent for a year are candidates to retire. Look for conflicts: two rules setting the same field, an assignment that re-fires, an old escalation still live beside its replacement. And for alarms from a building management system, make sure the same alarm arriving twice can't create two jobs, and that failed messages land somewhere visible, with an owner.
[[T09 chart | id=S50 | family=slide | text="Change one thing at a time" | motion="line chart of override rate over 12 weeks; a marker for one change at week 4; the line settles by week 7; rendered as a version-1-style multi-box slide, animated: boxes enter one by one, the highlight moves to the item being spoken" | beats=1.0;2.5;4.0 | illustrative=true | tag="Synthetic example" | est="10:08.0-10:20.8 (13 s)"]]
Then measure time to assign, override rate, escalation rate and quote approval time. Change one thing, wait two to four weeks, and measure again, so you know which change made the difference.
[[T14 timeline | id=S51 | family=drawn | text="Test the two clock changes" | motion="two Sunday nights draw side by side: March, the hour after 01:00 vanishes and the 01:30 reminder never fires; October, 01:00 to 02:00 repeats and the reminder fires twice" | beats=1.0;2.0;3.0;4.0 | est="10:20.8-10:46.0 (25 s)"]]
[[+ step=2 | text="March: the missing hour"]]
[[+ step=3 | text="October: the double hour"]]
Add two dates to every test set: the Sundays when the clocks change. In spring, the hour after one in the morning doesn't exist. In autumn, it happens twice. A synthetic escalation timed for half past one fired twice on the last Sunday in October, and not at all on the last Sunday in March, so a night shift went without its reminder.
[[T08 metric | id=S52 | family=slide | text="Tracker: Nights, mobiles and live systems" | motion="running device: the inbox counter returns in the corner and ticks down as this chapter's rule takes effect" | beats=0.5;1.5;2.5 | est="10:46.0-10:58.0 (12 s)"]]
Wherever your release allows it, time rules from the working calendar and elapsed minutes, not from a fixed clock time, and keep both Sundays in the test set for good.

---

## 7. A register you can hand over

[[CW chapter_wipe | id=S53 | chapter=7 | text="A register you can hand over" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: envelope flap: an envelope opens and the chapter card slides out; chapter bar updates"]]
[[PH photo | id=S54 | family=photo | text="Who knows what the rules do?" | photo="Full-bleed: a handover meeting table with two coffee cups and a closed folder, chairs empty" | kw="meeting table folder coffee; handover meeting empty" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.5;3.5 | stock="meeting table folder coffee" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="10:58.6-11:05.8 (7 s)"]]
**ADA:** One last piece, and it's the one that survives staff changes. Keep a rule register outside the system.
[[T04 architecture | id=S55 | family=drawn | text="The rule register" | motion="register columns build left to right as named: rule ID, card, owner, built by, test case, last fired, last reviewed; a drawing of the process links to each rule ID" | beats=1.0;2.0;3.0;4.0;5.0 | est="11:05.8-11:24.2 (18 s)"]]
One row per rule: its ID, the five-part card, the owner, who built it, the test case, the date it last fired and the date it was last reviewed. Then draw the target process on one page and label every automated step with its rule ID.
[[KT kinetic | id=S56 | family=photo | text="The answer is on the drawing." | kw="meeting table folder coffee; handover meeting empty" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="meeting table folder coffee" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="11:24.2-11:30.6 (6 s)"]]
When someone asks why a job was reassigned at midnight, the answer is on the drawing.
[[T02 presenter | id=S57 | family=drawn | slot=[ADA ON SCREEN] | text="Handover in a week, not a quarter" | motion="gentle push-in; AI-presenter label in the corner" | beats=1.0;2.5 | est="11:30.6-11:39.4 (9 s)"]]
Not in somebody's memory. A new administrator with the register, the drawing and a test mailbox can take over in a week.
[[T08 metric | id=S58 | family=slide | text="Tracker: A register you can hand over" | motion="running device: the inbox counter returns in the corner and ticks down as this chapter's rule takes effect" | beats=0.5;1.5;2.5 | est="11:39.4-11:47.0 (8 s)"]]
Without them, it takes a quarter, and the first month is spent switching rules off to see what breaks.

---

## 8. Close

[[CW chapter_wipe | id=S59 | chapter=8 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: envelope flap: an envelope opens and the chapter card slides out; chapter bar updates"]]
[[KT kinetic | id=S60 | family=drawn | text="Four rules for the rule writer." | motion="words punch in; four empty slots draw beneath" | sfx=tick | est="11:47.6-11:50.4 (3 s)"]]
**ADA:** Four rules for whoever writes the rules.
[[T13 checklist | id=S61 | family=slide | text="Four to keep" | motion="version-1-style checklist slide: four boxes tick on the spoken word" | beats=1.0;2.0;3.0;4.0 | sfx=tick | est="11:50.4-12:03.2 (13 s)"]]
Write the rule card before you build. Assign to teams and rotas, and measure overrides. Escalate before failure, and report failure once a day. And put every notification through the so-what test.
[[T02 presenter | id=S62 | family=drawn | slot=[ADA ON SCREEN] | text="Article: the rule register, the ladder and the inbox diet" | motion="gentle push-in; AI-presenter label in the corner" | beats=1.0;2.5;4.0 | est="12:03.2-12:20.0 (17 s)"]]
The article on the Sky Tecks website has the rule register template, the escalation ladder and the monthly measures. Next, the library behind every planned and reactive task: instruction sets, and the one typo that can reach four hundred P P Ms.
[[EC end_card | id=S63 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.5 | disclaimer="General information only. Examples are synthetic. SCAITECHS LTD is not affiliated with MRI Software. Validate with your vendor and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | next="Instruction sets in MRI Evolution: one typo, four hundred PPMs" | style="end card in this episode's motif: envelope flap" | est="12:20.0-12:26.4 (6 s)"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated. Always check behaviour on your own release.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S07: {layers: ["Process flow: risk = workarounds", "Automation: risk = hidden behaviour", "Notification: risk = noise"]}
  S14:
    code: |
      RULE WL-01  Water leak not accepted
      Trigger:   20 min after logging
      Condition: problem code = WATER LEAK and status not in (ACCEPTED, ON SITE, COMPLETE, CANCELLED)
      Action:    push job to on-call plumber (app task + text)
      Recipient: on-call plumber from tonight's rota
      Exit:      run once
      Owner:     helpdesk manager | Built by: administrator | Test: TC-WL-01
  S17: {items: ["Where is tonight's on-call rota?", "What if the job is downgraded at minute 19?", "What if it's logged at 23:50?"]}
  S23: {layers: ["Problem code -> trade", "Location -> team", "Time -> in hours / on call", "Nobody available -> approved supplier", "Manual override with reason (always allowed)"]}
  S24: {bars: [{label: "Heating and ventilation (before)", value: "64%", colour: red}, {label: "Electrical", value: "14%"}, {label: "Plumbing", value: "9%"}, {label: "Heating and ventilation (after split)", value: "11%", colour: green}]}
  S30: {stages: ["50%: team leader on screen", "75%: duty supervisor by text", "100%: contract manager, daily digest"]}
  S36: {bars: [{label: "Sent per week", value: 520}, {label: "Logged/completed notices to dashboard", value: -380}, {label: "Single breach emails into daily digest", value: -80}, {label: "Actionable, still emailed", value: 60, colour: red}]}
  S37:
    code: |
      before: Job update
      after:  ACTION: P2 water leak, Block C level 2, 35 min unaccepted - assign or call on-call plumber
  S48: {counters: [{label: "Jobs with an on-site status", value: "78%"}, {label: "Target before adding rules", value: "90%"}, {label: "Rota last updated", value: "41 days ago"}]}
  S45: {stages: ["02:04 logged (security guard)", "02:04 calendar: out of hours", "02:05 app task + text to first on-call", "02:20 no acceptance: second on-call", "02:34 phone call to duty manager", "07:00 overnight list on helpdesk screen"]}
  S50: {groups: ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8"], series: [{name: "Override rate %", values: [38, 37, 39, 36, 24, 17, 13, 12]}], note: "one change at week 4; synthetic"}
  S55: {layers: ["Rule ID", "Five-part card", "Owner", "Built by", "Test case", "Last fired", "Last reviewed"]}
  S49: {risks: [{signal: "Last fired over 12 months ago", action: "retire candidate"}, {signal: "Two rules set the same field", action: "merge"}, {signal: "Re-fires after override", action: "run at logging only"}, {signal: "Old and new escalation both live", action: "retire old"}]}
```

## Pre-gate self-check (tools/build.py, before recording)

| Rule | Need | This file | Result |
|---|---|---|---|
| Runtime incl. wipes and 20 s end card | 12:00-14:30 (cap 15:00) | 12:46.4 | PASS |
| Hook scene first, speech in 5 s | hook_burst first | hook_burst | PASS |
| Title slide in intro | >= 1 | 1 | PASS |
| Roadmap (timeline in chapter 0/0B) | True | True | PASS |
| Numbered chapters | >= 3 | 7 | PASS |
| Photo / B-roll with Ken Burns (+hook) | >= 6 | 6 | PASS |
| Building diagrams (architecture / migration_path, >= 3 events) | >= 4 | 5 | PASS |
| Animated charts or counters (chart, metric, checklist, heatmap) | >= 3 | 14 | PASS |
| Kinetic typography | >= 6 | 10 | PASS |
| Challenger cards | >= 2 | 2 | PASS |
| Presenter / PiP moments | >= 2 | 8 | PASS |
| Distinct layout templates | >= 8 | 18 | PASS |
| Same template twice in a row | 0 | 0 | PASS |
| Illustration scenes with motion (photo/B-roll, hook, drawn diagrams) | >= 6 | 11 | PASS |
| Recap (presenter/pip in Close) | True | True | PASS |
| End card with teaser | True | True | PASS |
| Lower thirds | >= 1 | 1 | PASS |
| Longest gap between visual events (est.) | <= 12 s (target 6) | 8.8 s (S15) | PASS |
| Mean time between visual changes (est.) | <= 6 s | 3.7 s | PASS |
| Kinetic scenes <= 6 words and <= 6 s | 0 over | 0 | PASS |
| YAML payload parses | True | True | PASS |
| Addendum: photo/B-roll scenes (family photo) | >= 8 | 12 | PASS |
| Addendum: version-1-style animated slides (family slide) | >= 6 | 18 | PASS |
| Addendum: never more than 2 scenes in a row from one family | 0 runs of 3 | 0 | PASS |

The engine gate (tools/gate_v3.py) can only run on shots.json after narration is recorded and rendered; this table predicts it from the cues.
