---
title: "Secure data exchange: scene cues v4 (Visual Standard v3 engine format)"
episode_key: a2_int_ep03
series: "Maximo Application Suite 9 Integration"
presenter: Mark (AI-generated presenter, labelled on screen)
challenger: "Challenger" (placeholder voice and card, no name, no face)
clearance: public
author: Flavio Negri
identity: "opening = key-age counter ticking to 1,461 days over an audit sheet; hero diagram = key lifecycle ring; chapter card = violet keyhole iris; motif = key teeth pattern"
narration_parts: 5
---

# Secure data exchange for Maximo Application Suite 9

**Accent colour:** violet #6A4FC8 and amber #F2A900 on deep navy #0B1726; red #C62828 for exposed secrets. Fonts Inter / JetBrains Mono. No episode numbers on screen. All keys, users, addresses and certificates shown are synthetic and visibly fake. Every scenario tagged "Synthetic example".

## How to read this file
- Visual families (brief addendum, 22 Dec): every scene carries `family=drawn | photo | slide`. Never more than two scenes of one family in a row; photo scenes are real stock photos with slow Ken Burns (`query=` is the stock search, `fallback=` the drawn illustration if no photo fits; no faces, no logos); `slide` scenes (`V1 slide`, layout `v1_boxes`) are version-1-style multi-box slides, animated: boxes enter one by one, the highlight moves, boxes slide or scale. Engine note: renderer/v3 has no `slide` class yet; until one is added, `director.classify` falls back to Kinetic for these scenes.
- Cue lines `[[...]]` are stripped before narration; `[[+ ...]]` is a build step aligned to the next spoken words.
- `#part N` marks the narration part boundaries.
- Speakers: NARRATION and MARK are Mark's voice; CHALLENGER is the placeholder viewer voice.

---

## 0. Cold open

#part 1
[[T01 hook_burst | id=S01 | family=drawn | text="1,461 days. No owner." | broll="Drawn audit sheet; one row highlighted; a key-age counter ticks up to 1,461 days; the owner cell reads 'unknown'" | kw="audit spreadsheet close up; key on desk" | src="drawn plate" | motion="counter spins from 0 to 1,461 in 2 s; owner cell flashes red; words punch in" | beats=0.5;1.5;2.5;3.5 | sfx=tick | est="0:00-0:07"]]
**NARRATION:** One API key. Created four years ago. Never expires. Used every night at two in the morning. And nobody in the building can say who holds it.
[[TS title_slide | id=S02 | family=drawn | layout=title_roadmap | text="Secure data exchange" | series="Maximo Application Suite 9 Integration" | subtitle="Keys, certificates, users, secrets, and the new AI door" | motion="five roadmap chips slide in on the key-teeth motif" | beats=0.8;1.6;2.4;3.2]]
Today: how keys should live and die, why certificates fail on Monday mornings, what an integration user may see, where secrets hide, and the new door AI agents use.

---

## 1. The key nobody owns

[[CW chapter_wipe | id=S03 | family=drawn | chapter=1 | text="The key nobody owns" | hold=0.6 | sfx=whoosh | motion="0.6 s violet keyhole iris"]]
[[PH photo | id=S04 | family=photo | layout=photo_band | text="Mark, AI-generated presenter" | lower_third="Mark · AI-generated presenter · SCAITECHS Academy" | photo="Single brass key lying on a printed spreadsheet, shallow focus, numbers unreadable" | query="key on printed spreadsheet desk" | kw="key on documents; audit papers key" | src="Pexels or Unsplash" | fallback="drawn plate: a key on an audit sheet" | motion="Ken Burns 100 to 106%; AI label and lower third slide in"]]
**MARK:** I'm Mark, an AI-generated presenter.
[[PH photo | id=S05 | family=photo | layout=photo_full | text="02:00, every night" | photo="Dark office corridor at night with a single lit doorway, no people" | kw="dark corridor lit doorway; office night corridor" | src="Pexels or Unsplash" | tag="Synthetic example" | motion="Ken Burns 100 to 107%; timestamp caption" | query="dark corridor lit doorway" | fallback="drawn plate: Dark office corridor at night with a single lit doorway, no people"]]
Here's how it happened in a synthetic case. A reporting project, years ago, needed data out of Maximo. Someone created a key for an administrator account, with no expiry, and pasted it into a script on a shared server. The project ended. The person moved on. The script kept running.
[[T09 chart | id=S06 | family=drawn | layout=chart_duo | text="Calls with the key, by source" | motion="bars per month for four years; one bar colour for the known server, a second colour appears in year three from an unknown address; the unknown bars glow red" | illustrative=true | tag="Synthetic example" | beats=1.0;2.5;4.0]]
When the security review finally looked, the key had been used from two addresses. One was the old reporting server. The other nobody could identify.
[[V1 slide | id=V01 | family=slide | layout=v1_boxes | text="Two addresses, one administrator key" | boxes="Known: old reporting server; Unknown: never identified; Key owner: administrator; Rights: read and change anything" | highlight="Unknown: never identified" | motion="two source boxes slide in from the left; both arrows run to one key box; the unknown box flashes red; the rights box scales up" | beats=0.5;1.4;2.3;3.2]]
And because the key belonged to an administrator, it could read and change anything.
[[KT kinetic | id=S07 | family=drawn | layout=kt_stack | text="A key that never expires is a password you forgot." | motion="two lines stamp in; the word 'forgot' fades as it lands"]]
A key that never expires is just a password nobody remembers issuing.
[[T13 checklist | id=S07b | family=drawn | text="The first forty-eight hours" | items="List every key: user, created, expiry, last use; Block the unknown address at the edge; Issue a new, narrow key to the reporting server; Revoke the old key, and watch what breaks; Write down who owns each survivor" | motion="items tick as spoken; a stopwatch ring fills to 48 h" | sfx=tick]]
What they did in the first forty-eight hours is a good template. List every key, with its user, creation date, expiry and last use. Block the unknown address at the edge. Give the reporting server a new key on a narrow integration user. Revoke the old key, and watch what breaks, because whatever breaks was using it. Then write down an owner for every key that survives.
[[PH photo | id=P01 | family=photo | layout=photo_split | text="Three more keys, no owner" | photo="Wall-mounted monitor in an office showing a dark blank screen, no logos" | query="blank wall monitor office" | kw="blank screen office wall; dashboard screen off" | src="Pexels or Pixabay" | fallback="drawn: a wall dashboard going blank, a phone icon ringing" | tag="Synthetic example" | motion="slow push-in; the screen flickers off; caption"]]
In this case, three more keys turned up with no owner at all. Two were dead. One fed a dashboard on the facilities manager's wall, which went blank on the Thursday and told them exactly who to call.

---

## 2. Base64 is not encryption

[[CW chapter_wipe | id=S08 | family=drawn | chapter=2 | text="Base64 is not encryption" | hold=0.6 | sfx=whoosh | motion="0.6 s violet keyhole iris"]]
[[T12 code | id=S09 | family=drawn | layout=code_editor | lang=bash | text="Decode it in one line" | motion="terminal: echo of a MAXAUTH value piped to base64 -d types in; output 'intuser:Summer2021' appears in red" | label="Synthetic credentials" | beats=1.0;2.5]]
**NARRATION:** Start with what the new platform refuses. Older clients sent a header called max auth, carrying a user name and password in Base64. That's an encoding, not encryption. One command turns it back into the password.
[[T07 comparison | id=S10 | family=drawn | text="Old header, new header" | cols="Maximo 7.6.1.x; Maximo Application Suite 9" | rows="Header: MAXAUTH (user:password) / apikey; What it proves: a person's password / a key bound to one integration user; Revoke: change the password everywhere / revoke one key; Expiry: password policy / a date on the key" | motion="two columns slide in row by row; the 'revoke' row lights violet" | beats=1.0;2.5;4.0]]
Maximo Application Suite 9 doesn't accept it for API calls. Callers send an API key in a header instead. A key belongs to exactly one user, can carry an expiry date, and can be revoked without touching anyone's password.
[[V1 slide | id=V02 | family=slide | layout=v1_boxes | text="Finding the old password callers" | boxes="Access logs: usually no headers; Header logging at the proxy; Short, approved window; Or ask every partner in writing" | highlight="Or ask every partner in writing" | motion="four boxes enter one by one in a column; a highlight bar slides down them; the last box gets an envelope icon" | beats=0.5;1.3;2.1;2.9]]
Finding the old callers takes some work, because most access logs don't record request headers. Turn on header logging at the proxy for a short, approved window, or ask every partner in writing how they authenticate today.

---

## 3. How a key should live and die

#part 2
[[CW chapter_wipe | id=S11 | family=drawn | chapter=3 | text="How a key should live and die" | hold=0.6 | sfx=whoosh | motion="0.6 s violet keyhole iris"]]
[[T04 architecture | id=S12 | family=drawn | layout=arch_iso | text="The key lifecycle" | motion="hero diagram: a ring with five stations lighting in turn, request, create, bind, rotate, revoke; a key token travels round the ring" | beats=1.0;2.5;4.0;5.5;7.0]]
**NARRATION:** So treat every key as something with a life cycle.
[[+ step=2 | text="Request: owner, purpose, expiry"]]
It starts with a request that names an owner on both sides, the purpose, and an expiry date.
[[+ step=3 | text="Create for an integration user, never a person"]]
It's created for an integration user, never for a person, and never for an administrator.
[[+ step=4 | text="Bind: expiry date, optional certificate"]]
Since Manage nine point one, a key can carry an expiry as a date and time, and you can attach a certificate to it, so the key only works when the caller also presents that certificate.
[[+ step=5 | text="Rotate before expiry"]]
It's rotated before it expires.
[[+ step=6 | text="Revoke when the purpose ends"]]
And it's revoked the day its purpose ends.
[[T12 code_diff | id=S13 | family=drawn | layout=code_swap | lang=http | text="Create a key with an expiry" | motion="left: a key-creation request with expiration minus one, struck through in red; right: the same request with a real expiry, in green" | label="Illustrative, confirm for your release" | beats=1.0;3.0]]
Keys can be created through the API as well as the screens, and community examples often show an expiry of minus one, meaning never.
[[PH photo | id=P02 | family=photo | layout=photo_frame | text="Put a date in it" | photo="Rubber date stamp pressed on a sheet of paper, close up, ink fresh" | query="rubber date stamp paper close up" | kw="date stamp office; ink stamp paper" | src="Pexels or Pixabay" | fallback="drawn: minus one struck through, a date stamp lands" | motion="Ken Burns 100 to 107%; caption"]]
Don't copy that line. Put a date in it.
[[T15 challenger | id=S14 | family=drawn | who=CHALLENGER | text="If one user can only have one key, how do you rotate without an outage?" | motion="question card slides in from the right; words appear with the voice"]]
**CHALLENGER:** But if each user can only have one key, how do you rotate it without an outage?
[[T14 timeline | id=S15 | family=drawn | text="Rotation with two users, A and B" | steps="Week 0: partner on user A; Week 1: create user B and its key; Week 2: partner switches to B, both work; Week 3: revoke A's key; Next cycle: back to A" | motion="two lanes, A and B; the partner token hops from A to B at week 2; A's key fades at week 3" | beats=1.0;2.5;4.0;5.5;7.0]]
**MARK:** With two integration users for the same partner, A and B, with identical rights.
[[+ step=2 | text="Create B"]]
Create a key for B while the partner still runs on A.
[[+ step=3 | text="Switch"]]
The partner switches in its own change window. Both keys work, so there's no outage.
[[+ step=4 | text="Revoke A"]]
Then revoke A.
[[+ step=5 | text="Next time, back to A"]]
Next cycle, go back the other way.
[[V1 slide | id=V03 | family=slide | layout=v1_boxes | text="Prove the revocation" | boxes="Revoke the old key; Send one request with it; Response: 401 Unauthorized; Log entry kept as evidence" | highlight="Response: 401 Unauthorized" | motion="boxes chain left to right with arrows; the third box turns red with a 401 badge; the fourth ticks green" | beats=0.5;1.4;2.3;3.2]]
And prove the revocation worked. Send one request with the old key after you revoke it.
[[KT kinetic | id=S15b | family=drawn | layout=kt_block | text="Revoked means 401. Prove it." | motion="a request fires; a red 401 stamp lands"]]
You want a four oh one, unauthorised, in the response and in the logs. If it still works, something is caching it, or you revoked the wrong key.

---

## 4. Certificates fail on Monday mornings

[[CW chapter_wipe | id=S16 | family=drawn | chapter=4 | text="Certificates fail on Monday mornings" | hold=0.6 | sfx=whoosh | motion="0.6 s violet keyhole iris"]]
[[PH photo | id=S17 | family=photo | layout=photo_split | text="Renewed on Friday" | photo="Coffee cup next to a laptop with an error dialog blurred, Monday morning light" | kw="monday morning laptop coffee; error screen blurred" | src="Pexels or Unsplash" | tag="Synthetic example" | motion="slow push-in; caption" | query="monday morning laptop coffee" | fallback="drawn plate: Coffee cup next to a laptop with an error dialog blurred, Monday morning light"]]
**NARRATION:** Outbound calls have their own trust problem. A partner renews its server certificate on a Friday. On Monday, every call from Manage to that partner fails with a handshake error.
[[T12 code | id=S18 | family=drawn | layout=code_editor | lang=bash | text="What the partner really presents" | motion="terminal: openssl s_client with showcerts types in; output lists the server certificate, then stops; a missing intermediate slot pulses red" | label="Illustrative, run from an approved admin host" | beats=1.0;2.5;4.0]]
One command shows why. Open a connection with open S S L, ask for the full chain, and read what comes back. Here, the partner sends its own certificate but not the intermediate that signed it. Browsers often fill that gap for you. Manage doesn't.
[[T13 checklist | id=S19 | family=drawn | text="Certificate hygiene" | items="Ask the partner to serve the full chain; Import the issuing chain into the Manage workspace, not just the leaf; Record every partner certificate's expiry in the catalogue; Alert thirty days before each expiry; Test the renewed certificate in test first" | motion="items tick as spoken; a calendar badge on item four" | sfx=tick]]
The fix is to ask the partner to serve the full chain, and to import the issuing chain into the Manage workspace, not just the partner's own certificate.
[[V1 slide | id=V04 | family=slide | layout=v1_boxes | text="Expiry dates live in the catalogue" | boxes="Partner certificate; Expiry date on the catalogue row; Alert thirty days ahead; Renewal tested in test first" | highlight="Alert thirty days ahead" | motion="a certificate box drops in; a catalogue row box slides under it; a bell box and a test box pop in; the highlight moves along the row" | beats=0.5;1.4;2.3;3.2]]
Then put every partner certificate's expiry date in the interface catalogue, with an alert thirty days ahead, and test each renewal in your test environment before the partner switches.
[[T04 architecture | id=S19b | family=drawn | layout=arch_morph | text="A key bound to a certificate" | motion="a key token and a certificate card fuse into one badge; the route icon switches to passthrough; a workspace trust store lights; two expiry dates appear, the earlier one circled" | beats=1.0;2.5;4.0;5.5]]
Certificates also work the other way, to make inbound keys stronger.
[[+ step=2 | text="Attach the caller's certificate to its key"]]
Since nine point one, you can attach the caller's certificate to its API key. A stolen key alone is then useless.
[[+ step=3 | text="Trust it in the workspace; pass it through the route"]]
For that to work, the certificate's chain must be trusted in the Manage workspace, and the route must pass the client certificate through to Manage, which is a setting in the workspace's configuration.
[[+ step=4 | text="The earlier expiry wins"]]
The key then stops working at whichever comes first: its own expiry or the certificate's.
[[KT kinetic | id=S19c | family=drawn | layout=kt_stack | text="Something it has. Something it holds." | motion="key icon and certificate icon stack; a lock snaps shut"]]
It's two-factor authentication for machines. Use it first for the partners that carry money or personal data, and for any caller outside your own network.
[[PH photo | id=P03 | family=photo | layout=photo_full | text="Two dates can stop an interface" | photo="Open ledger book with a pen on a wooden desk, handwriting unreadable" | query="open ledger book pen wooden desk" | kw="ledger notebook pen; register book desk" | src="Pexels or Unsplash" | fallback="drawn: a register with key and certificate expiry columns" | motion="Ken Burns slow pan; caption"]]
Keep a simple register of which keys are bound, which certificates they use, and when each expires, because now two dates can stop an interface instead of one.

---

## 5. What an integration user may see

#part 3
[[CW chapter_wipe | id=S20 | family=drawn | chapter=5 | text="What an integration user may see" | hold=0.6 | sfx=whoosh | motion="0.6 s violet keyhole iris"]]
[[T05 migration_path | id=S21 | family=drawn | layout=lanes | text="The copied administrator" | steps="Copy an admin user; Use it for a stock interface; It can read labour rates; It can change anything" | motion="a user card copies itself; lines draw from it to every application icon; the labour-rate icon glows red" | tag="Synthetic example" | beats=1.0;2.5;4.0;5.5]]
**NARRATION:** The second most common finding is the copied administrator.
[[+ step=2 | text="For a stock interface"]]
A stock interface needs to read inventory balances. The quickest way to make it work was to copy an administrator's user.
[[+ step=3 | text="Reads labour rates"]]
So the stock partner's key can also read every labour rate in the system,
[[+ step=4 | text="Changes anything"]]
and change anything it likes.
[[T06 matrix | id=S22 | family=drawn | text="Least privilege, three layers" | cols="Layer; What you restrict" | rows="Security group: which object structures, read or write; Object structure: which fields leave Manage at all; Site and organisation: which data the user can reach" | motion="grid builds row by row; each row narrows a funnel icon" | beats=1.0;2.5;4.0]]
Least privilege for integrations works in three layers. The security group decides which object structures the user may use, and whether to read or write.
[[PH photo | id=P04 | family=photo | layout=photo_band | text="Pay rates never leave Manage" | photo="Locked metal filing drawer with a small padlock, office, no labels readable" | query="locked filing cabinet drawer padlock" | kw="locked drawer office; filing cabinet lock" | src="Pexels or Pixabay" | fallback="drawn: an object structure with pay-rate fields greyed out and locked" | motion="slow push-in; band caption"]]
The object structure itself decides which fields can leave Manage at all, so pay rates never reach a stock partner even by mistake. And site and organisation access limits whose data it can touch.
[[KT kinetic | id=S23 | family=drawn | layout=kt_center | text="One partner. One user. One group." | motion="three chips snap in a row"]]
One partner, one integration user, one narrow security group.
[[V1 slide | id=V05 | family=slide | layout=v1_boxes | text="Build the group from zero" | boxes="Empty group, in test; Run the partner regression test; Grant only what fails; Read-only unless proven" | highlight="Grant only what fails" | motion="a staircase of four boxes builds upward; each step lights as spoken; a small red fail tick turns green on step three" | beats=0.5;1.4;2.3;3.2]]
Build that group the boring way. Start from nothing in a test environment. Run the partner's own regression test. Grant only what fails, one object structure at a time, and read-only unless the test proves it must write. It takes an afternoon per partner, and it's the afternoon auditors ask about.
[[T08 metric | id=S24 | family=drawn | layout=metric_cards | text="After the clean-up (synthetic estate)" | motion="three counters: integration users with administrator rights 7 → 0; shared integration users 3 → 0; keys without expiry 19 → 0" | illustrative=true | tag="Synthetic example" | sfx=tick | beats=1.0;2.5;4.0]]
In the synthetic estate behind these examples, the clean-up took seven administrator-level integration users to none, three shared users to none, and nineteen keys without an expiry to none, in six weeks, without a single outage.

---

## 6. Where secrets hide

[[CW chapter_wipe | id=S25 | family=drawn | chapter=6 | text="Where secrets hide" | hold=0.6 | sfx=whoosh | motion="0.6 s violet keyhole iris"]]
[[T11 pitfall | id=S26 | family=drawn | text="Pitfall: a password in an automation script" | fix="Fix: endpoint properties, encrypted; or a secret store" | motion="script panel shows a password literal glowing red; card shakes; flips to an endpoint property panel with a masked value"]]
**NARRATION:** Secrets hide in three places. In automation scripts, as a password typed into the code. In partner code, as a max auth header nobody has touched in years. And in URLs, as a user and password in the query string, which then sits in every proxy log.
[[PH photo | id=S27 | family=photo | layout=photo_band | text="Crypto keys travel with the database" | photo="Two physical keys on a ring resting on a server lid, shallow focus" | kw="keys on server; key ring metal desk" | src="Pexels or Unsplash" | motion="Ken Burns; band caption" | query="keys on server" | fallback="drawn plate: Two physical keys on a ring resting on a server lid, shallow focus"]]
One more, specific to the move. Endpoint passwords and other encrypted values in Manage depend on the encryption keys the database was created with. If the new environment doesn't carry the same keys, those values can't be decrypted, and every endpoint password has to be entered again. Check this in the first rehearsal, not on cutover night. On your side, keep partner passwords in endpoint properties, where Manage stores them encrypted, or in the platform's secret store. And ask each partner, politely but in writing, where they keep your key.
[[T15 challenger | id=S28 | family=drawn | who=CHALLENGER | text="Isn't TLS enough? The traffic is encrypted anyway." | motion="question card slides in from the left; words appear with the voice"]]
**CHALLENGER:** Isn't T L S enough, though? The traffic's encrypted anyway.
[[T03 pip | id=S29 | family=drawn | pip=Mark | main="an envelope inside a padlocked tube: the tube is TLS; the envelope's contents labelled 'fields you chose to send'" | text="TLS protects the pipe, not the choice" | motion="Mark PiP lower right; tube draws; envelope slides through and opens at the far end" | beats=1.0;2.5]]
**MARK:** T L S protects the pipe. It doesn't decide what goes into it, or who holds the key at each end. Encrypt in transit, always. Then minimise the payload, and control the identities. Minimising matters more than it sounds.
[[PH photo | id=P05 | family=photo | layout=photo_split | text="Names, numbers, health notes" | photo="Help-desk headset resting on a desk beside a notepad, no people" | query="headset on desk help desk notepad" | kw="help desk headset; call centre desk" | src="Pexels or Unsplash" | fallback="drawn: a service request card with personal fields fading out" | motion="Ken Burns 100 to 106%; caption"]]
Service requests carry names, phone numbers and sometimes health notes about the people who reported them. A contractor who needs the job location and the fault doesn't need the caller's mobile number. Remove personal fields in the object structure, and the question of what the partner does with them never arises. That's also the cheapest data-protection control you'll ever implement.

---

## 7. Paths, files and the audit trail

[[CW chapter_wipe | id=S29a | family=drawn | chapter=7 | text="Paths, files and the audit trail" | hold=0.6 | sfx=whoosh | motion="0.6 s violet keyhole iris"]]
[[T05 migration_path | id=S29b | family=drawn | layout=lanes | text="Three paths to lock down" | steps="Inbound: one route, allow-listed at the edge; Outbound: fixed egress addresses partners can allow-list; Database: never reachable from partners" | motion="three lanes draw; each gets a gate icon as it is named; the database lane ends in a solid wall" | beats=1.0;2.5;4.0]]
**NARRATION:** Lock down three paths. Inbound traffic arrives through one route, with partner addresses allow-listed at the edge. Outbound calls leave from fixed egress addresses, so partners can allow-list you in return. And the database is never reachable from a partner network, whatever an old interface table design assumed.
[[PH photo | id=S29c | family=photo | layout=photo_split | text="Files at rest are data at rest" | photo="Stack of document folders on a shelf with a padlock resting on top" | kw="folders padlock shelf; document security lock" | src="Pexels or Unsplash" | motion="slow pan; caption" | query="folders padlock shelf" | fallback="drawn plate: Stack of document folders on a shelf with a padlock resting on top"]]
Files need the same care. Move them with secure file transfer and key-based logins, not plain F T P. Delete import files once they're processed, because a forgotten export folder is a data breach waiting for a date. And if attachments carry sensitive documents, Manage has a secured attachment setting that checks access before serving them.
[[T09 chart | id=S29d | family=drawn | layout=chart_stack | text="Keys by last use (weekly report)" | motion="stacked bars by key age band; a 'not used in 90 days' segment glows amber; a revoke icon drops on it" | illustrative=true | tag="Synthetic example" | beats=1.0;2.5;4.0]]
Finally, make the audit trail answer one question in minutes: who did what, with which key? Every change made through an integration is stamped with the integration user, which is another reason never to share one. Add message tracking on the interfaces that matter, keep gateway logs for as long as your policy requires, and run a weekly report of keys by last use.
[[V1 slide | id=V06 | family=slide | layout=v1_boxes | text="Ninety days unused: revoke" | boxes="22 used this week; 6 used 8 to 30 days ago; 3 used 31 to 90 days ago; 4 unused over 90 days: revoke" | highlight="4 unused over 90 days: revoke" | motion="four boxes slide in as a row of bins; the last box turns amber and a revoke stamp drops on it" | beats=0.5;1.3;2.1;2.9]]
A key unused for ninety days is a key to revoke. In the synthetic estate, the first report showed twenty-two keys used that week, and four untouched for more than ninety days. All four were revoked after a call to their owners. Nothing broke.
[[KT kinetic | id=S29e | family=drawn | layout=kt_center | text="Who did what, with which key?" | motion="three words punch in, the question mark lingers violet"]]
If you can't answer that in minutes, the audit will answer it for you.

---

## 8. Gateways, and the new door for AI agents

#part 4
[[CW chapter_wipe | id=S30 | family=drawn | chapter=8 | text="Gateways and the new door" | hold=0.6 | sfx=whoosh | motion="0.6 s violet keyhole iris"]]
[[T04 architecture | id=S31 | family=drawn | layout=arch_map | text="A gateway in front" | motion="partners on the left authenticate to a gateway with their own tokens; the gateway holds one Manage key per partner; quotas and logs appear as badges on the gateway" | beats=1.0;2.5;4.0;5.5]]
**NARRATION:** Larger estates put an A P I gateway in front of Manage.
[[+ step=2 | text="Partners use the gateway's tokens"]]
Partners authenticate to the gateway, often with OAuth tokens that expire in minutes, so a leaked token is worth little by the time anyone finds it.
[[+ step=3 | text="Gateway holds one Manage key per partner"]]
The gateway holds one Manage key per partner, so Manage still knows who is calling.
[[+ step=4 | text="Quotas, logs, allow-lists"]]
And it adds the things Manage doesn't do on its own: request quotas, central logs and address allow-lists.
[[PH photo | id=S32 | family=photo | layout=photo_frame | text="AI agents are integration users" | photo="Robot arm toy beside a laptop, playful, no logos" | kw="robot toy laptop desk; small robot desk" | src="Pexels or Unsplash" | motion="framed photo tilts in; Ken Burns" | query="robot toy laptop desk" | fallback="drawn plate: Robot arm toy beside a laptop, playful, no logos"]]
Then there's the new door. Version nine point two adds a model context protocol server, so AI agents can read from Manage and act in it, authenticated with a key or an access token.
[[KT kinetic | id=S33 | family=drawn | layout=kt_plate | text="Your AI agent is an integration user." | motion="an agent icon receives a user badge and a key with a date"]]
Treat every agent exactly like a partner. Its own integration user, its own key with an expiry, the narrowest object structures that do the job, read-only until there's a reason, and logs that someone reads. Start agents read-only. When an agent needs to write, say to raise a service request, give it exactly that structure, and keep a person approving anything that closes, cancels or pays.

---

## 9. Recap

#part 5
[[CW chapter_wipe | id=S34 | family=drawn | chapter=9 | text="Recap" | hold=0.6 | sfx=whoosh | motion="0.6 s violet keyhole iris"]]
[[T02 presenter | id=S35 | family=drawn | slot=[MARK ON SCREEN] | layout=recap, Mark left, lifecycle ring right lighting station by station | text="Six rules" | motion="ring stations light as each rule is named" | beats=1.0;2.0;3.0;4.0;5.0;6.0]]
**MARK:** Six rules. Every key has an owner, a purpose and a date. Integration users, never people, never administrators. Two users per partner, so rotation never means an outage. Full certificate chains, with expiries in the catalogue. No secrets in scripts, partner code or URLs, and the encryption keys carried with the database. And AI agents get the same treatment as every other partner.
[[PH photo | id=S36 | family=photo | layout=photo_full | text="Next: twenty became thirty-four" | photo="Wall of labelled cables in a comms room, colour coded, no logos" | kw="labelled cables comms room; network cables labels" | src="Pexels or Pixabay" | motion="teaser: a counter overlay ticks from 20 to 34; caption 'Next: lightweight integration governance'" | query="labelled cables comms room" | fallback="drawn plate: Wall of labelled cables in a comms room, colour coded, no logos"]]
Next time: an organisation that was sure it ran twenty interfaces finds thirty-four, and builds a catalogue that people actually keep up to date.
[[EC end_card | id=S37 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | pointers="Next: Lightweight integration governance; Full guide with the security review checklist on scaitechs.com" | disclaimer="Indicative information only. Examples are synthetic. Validate with IBM documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="elements slide in staggered; music rises"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated, and every example is synthetic. Test security changes in your own environment first.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S06:
    groups: ["Year 1", "Year 2", "Year 3", "Year 4"]
    series:
      - {name: "Calls from the old reporting server", values: [365, 365, 365, 365]}
      - {name: "Calls from an unknown address", values: [0, 0, 41, 212]}
    note: "synthetic"
  S09:
    code: |
      $ echo 'aW50dXNlcjpTdW1tZXIyMDIx' | base64 -d
      intuser:Summer2021          # synthetic
  S13:
    code: |
      POST /maximo/api/os/mxapiapikey?lean=1
      x-method-override: SYNC
      {"userid": "INT_STOCK_A", "expiration": -1}            <- never expires: don't
      ---
      {"userid": "INT_STOCK_A", "expiration": <date-time or duration per your release>}
  S18:
    code: |
      $ openssl s_client -connect partner.example.net:443 -servername partner.example.net -showcerts </dev/null
      Certificate chain
       0 s:CN = partner.example.net
         i:CN = Example Issuing CA 2
      ---
      Verify return code: 21 (unable to verify the first certificate)
      # the intermediate 'Example Issuing CA 2' was not sent
  S29d:
    groups: ["Used this week", "8-30 days", "31-90 days", "Over 90 days"]
    series:
      - {name: "Keys", values: [22, 6, 3, 4]}
    note: "synthetic; the 4 keys over 90 days are revoked after owner check"
  S22:
    columns: ["Layer", "What you restrict"]
    rows:
      - ["Security group", "which object structures; read or write"]
      - ["Object structure", "which fields leave Manage at all"]
      - ["Site and organisation", "which data the user can reach"]
  S24:
    counters:
      - {label: "Integration users with administrator rights", from: 7, to: 0, colour: green}
      - {label: "Shared integration users", from: 3, to: 0, colour: green}
      - {label: "Keys without an expiry", from: 19, to: 0, colour: green}
```
