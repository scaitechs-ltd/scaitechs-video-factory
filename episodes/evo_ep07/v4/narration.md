# Mobile Working With MRI Evo GO: The Field Basics

Spoken script. Presenter: Ada (AI-generated presenter). Challenger lines are read by a second voice, placeholder name "Challenger" (voices not chosen). Words are word for word the narration in scenecues.md; spoken forms (Sky Tecks, CAF-M, D B two) are as the voice should read them. Timings at 150 words a minute.


## Part 1 (699 words, about 4:39, starts 0:00)


### Cold open

**ADA:** Twenty to one. A morning's photos are uploading from a van: two hundred and fifty-two megabytes.

**ADA:** Behind them in the queue, an emergency job is waiting to reach the same phone.

**ADA:** I'm Ada, an AI-generated presenter.

**ADA:** Response times, fix times, compliance percentages: in the end, each one is a moment when somebody pressed a button on a phone in a plant room or a car park. That makes the mobile set-up a question of data quality before it's a question of gadgets. Today: the field basics that decide whether those taps can be trusted.


### The route

**ADA:** Here's what we'll test. What the app actually is, today. Offline working and the two clocks. Photos and bandwidth. Measuring sync properly. The field budget. A test for real-time status. And readings and evidence that stand up to an audit. Along the way, a hospital building whose response figures fell twenty-five points in a month, while nobody worked any slower.


### What the app is

**ADA:** First, the name. In the app stores it's MRI Evo GO, and the listing still names the original developer, F S I.

**ADA:** The store history shows steady change. Version six point two, in February twenty twenty-six, added Face ID and Touch ID login and attachments in survey forms. Version six point three, in April, improved login and the quality of annotated photos. It needs iOS thirteen or later, and MRI's service listing describes native apps for both Apple and Android. Behind it sits the hub MRI calls its digital workforce: the configuration that decides which job types, forms and fields reach which users.

**ADA:** MRI's own page describes a family of mobile apps rather than one screen: task management, audits, asset management, cleaning, ad hoc tasks, and a supervisor view that can accept, reject and reassign work. Plus QR and barcode scanning, and risk assessments. The supervisor view matters more than it sounds: if a supervisor can pull a job back from one phone and push it to another in the field, the helpdesk stops being the bottleneck for every change of plan.

**ADA:** The design principle follows: decide which tasks belong on a phone.

**ADA:** MRI's older public listing said the same thing plainly: the apps aren't meant to copy the desktop.

**ADA:** Then design them for a phone, starting from what the engineer must record on site, not from the desktop form. Confirm with MRI which app version your Evolution release supports before you plan any device roll-out.

**ADA:** And decide how devices are managed before the first one is handed out. Company phones or personal ones, who installs updates, who can wipe a lost device, and which version everyone runs. Two engineers on different app versions will see different screens, and they'll report different bugs.


### Offline, and the two clocks

**ADA:** Test where the work is. The places that matter are under the ground, on the roof, behind the lift doors and at the far end of the estate. The project office, with perfect wifi, tells you nothing.

**ADA:** MRI's material describes offline working with the date and time stamped on the device and sent when the signal returns. Prove it. Complete a planned task offline with six readings and two photos, tap arrival at two minutes past nine, then walk to signal at quarter to ten. Which time lands in the job: the tap, or the sync? Repeat it with the phone switched off and on halfway, and with the battery saver on, because both happen in real life.

**ADA:** Here's why it matters. A synthetic hospital saw one building's response performance collapse from ninety-six per cent to seventy-one in a month, while the wards reported no change at all. That building's plant was all underground, with no coverage. The phones were recording the moment they reconnected, not the moment the engineer pressed arrived.

**ADA:** One configuration check fixed it. Nothing about the engineers' work changed; only the clock that was written down. The building went back to ninety-five per cent the next month.

**CHALLENGER:** And the shared tablet on the night shift?

**ADA:** Test it with two engineers signing in and out in turn, offline and online. No job and no photo may land against the wrong name. And signing out should clear the previous user's cached photos and readings from the device, so nothing travels to the next person's jobs. Biometric login on recent versions helps, but only if each person has their own sign-in.


## Part 2 (933 words, about 6:13, starts 4:39)


### Photos and bandwidth

**ADA:** Back to the van. Eighty-four photos from a morning of inspections, at around three megabytes each. Two hundred and fifty-two megabytes.

**ADA:** On a weak mobile uplink of two megabits a second, that's about seventeen minutes of uploading. Compress each photo to around four hundred kilobytes, still sharp enough to read a label, and the same batch takes about two and a quarter minutes.

**ADA:** Then cut the number of photos, not just their size. Ask for a photo only where it answers a question someone will actually ask: the defect, the label, the completed repair. Recent versions improved annotated photos, so one marked-up picture can replace three plain ones.

**ADA:** Fewer photos, smaller files, always inside the job.

**ADA:** Check whether compression happens on the phone or on the server, because only compression on the phone saves the upload.

**ADA:** And keep them inside the job, not in someone's personal gallery. A synthetic halls-of-residence team found pictures of students' rooms being shared in a group chat. A photo of a defect in someone's bedroom is personal data, and it needs handling like it.


### Measure sync, not anecdotes

**ADA:** Jobs arrive late is an anecdote. Measure it.

**ADA:** Take twenty urgent jobs. Note two times per job: when the helpdesk assigned it, and when the phone actually had it. Sort the gaps. The one in the middle is about thirty-six seconds, which is fine. Eighteen of the twenty arrive within two and a half minutes. One took a quarter of an hour. Average them and you get a hundred and five seconds, a number that matches no job anyone actually experienced.

**ADA:** Two numbers: the middle, and the tail.

**ADA:** So the monthly figure is two numbers: the middle value and the ninetieth percentile, plus a name for every job in the long tail. Here, the two slowest both went to people working in one basement. When the attend target is two hours, losing a quarter of an hour before the engineer even knows is not trivial.

**ADA:** Repeat the measurement every month, and after every app or Evolution release, because the store history shows that sync behaviour does change between versions. Keep the twenty-job sample method identical each time, so a change in the number means a change in the system, not in the method.

**ADA:** That raises a practical question: who decides when phones update? If store updates install themselves, two hundred phones can change overnight, the night before a compliance week. On managed devices, hold updates back and release them in rings. Five engineers, chosen from the hardest sites, run the new version for a week. They repeat the offline and photo tests, and the twenty-job sync sample runs on their jobs.

**ADA:** If the numbers hold, everyone else follows in two waves, a few days apart. If they don't, you've found the problem on five phones instead of two hundred. Keep a one-line log per release: version, date, ring, and what changed in the numbers. The background sync fixes in version six point one point two are exactly the kind of change you want to measure, not assume.


### The field budget

**ADA:** Every field on a phone costs attention. So count them, like money. On a routine job, the phone should display the priority and its deadline, where to go with any access or safety warnings, and what happened on that asset the last three times. And it should ask for six things only: arrived, asset scanned, cause, completion code, a line of text, and is another visit needed.

**ADA:** The test: one hand, wearing gloves, under two minutes of screen time.

**ADA:** Ask for fifteen inputs, and expect nine of them to come back on their default value.

**ADA:** If the helpdesk already captured it, or the system can derive it, like the contract or a cost code, it has no business on the engineer's screen. Review the budget every quarter with two engineers and a supervisor: every new field has to replace an old one, or prove it's worth the extra seconds on every job.

**ADA:** The same goes for survey and audit forms. Version six point two added attachments to SurveyJS forms, which makes it easy to build a new form in an afternoon. Give forms an owner and a short review, or every supervisor will publish their own, and none of the answers will line up.


### Real time or fiction

**ADA:** Reports assume arrival and completion were tapped when they happened. You can check. The tell-tale sign is a cluster: one engineer, three or more status changes inside five minutes. This one has six in four minutes, right before clocking off. Whatever really happened that afternoon, the system will never know when. And every response time on those three jobs is now a guess.

**ADA:** Turn that into one team number: of all status changes, how many were not in a cluster? Here, sixteen hundred and forty of two thousand, so eighty-two per cent.

**ADA:** Watch that figure, and you'll see reporting quality slipping a month before the service levels do. Publish it per team, never per person, and set a floor, say eighty per cent, below which a team's service level figures carry a warning.

**ADA:** The check is one query over the status history: for each event, count the same engineer's events in the five minutes around it.

**CHALLENGER:** So we just tell engineers to tap in real time?

**ADA:** Ask why first. In a synthetic team at fifty-four per cent, the cause wasn't attitude. It was a login that timed out between jobs, and buttons too small to hit with gloves on. Fix those, and the rate climbs on its own.

**ADA:** Fix the friction, not the people. That team reached eighty-five per cent in two months.


## Part 3 (324 words, about 2:09, starts 10:52)


### Readings, evidence, verification

**ADA:** Capture readings as numbers, and check them as they're typed, with two limits. The first is a plausibility band, which stops a slipped decimal point: five point two where fifty-two was meant. The second is the point where something must be done. For water systems, H S E guidance looks for hot outlets reaching fifty degrees or more inside a minute, and cold outlets dropping under twenty inside two.

**ADA:** Cross that line and the form asks for a remedial job on the spot, tied to the reading that triggered it.

**ADA:** Asset verification works the same way. Scanning the label proves the engineer stood at that asset, and a short check confirms it's still what the register says.

**ADA:** In a synthetic quarter, engineers verified thirteen hundred and fifty assets during normal visits. Four point two per cent didn't match the register: fifty-seven records corrected, with no survey team and no extra visits. That's the register episode's rolling verification, done as a by-product of normal work.

**ADA:** Most of the fifty-seven were small: a wrong room after a move, a replaced unit with the old serial number, a label that had fallen off. Each one would have become a wasted visit or a wrong report later.


### Close

**ADA:** So: use the app's real name, and confirm the version your release supports. Test offline where the work is, and make sure the tap time lands. Shrink photos and ask for fewer. Report sync as a middle value and a ninetieth percentile. Budget every field. And track the real-time status rate before you trust any service level.

**ADA:** Next time: an engineer asks what's overdue on my list, and the app can't answer across jobs. So Mei builds a Power BI dashboard that can.

**ADA:** MRI Evolution is a product of MRI Software, and MRI Evo GO is its mobile app. Sky Tecks is independent and not affiliated with MRI Software. Examples are synthetic, and nothing here is professional advice.

**ADA:** Thanks for watching.


---
Total: 1956 words, about 13:02 at 150 wpm, plus about 0:10 of end-card music and holds (cap 15:00).
