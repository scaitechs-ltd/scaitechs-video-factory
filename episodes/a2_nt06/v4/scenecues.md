---
title: a2_nt06 scene-cue script v4.0 (Visual Standard v3 engine format)
episode_key: a2_nt06
clearance: public
author: Flavio Negri
presenter: Mark (AI-generated presenter)
next: "Workflows Don't Migrate: Moving From IBM Maximo 7.6.1.x to MRI Evolution by Intent"
identity: "hero diagram = THE ICEBERG (one visible Java tip, eleven customisation types below the waterline) plus a SORTING BELT into keep / convert / replace / retire; opening = a validation that silently stopped firing; accent amber #E0A100 on navy"
---

# The Upgrade Didn't Break Maximo. It Broke What You Added: Customisations From Maximo 7.6.1.x to Maximo Application Suite 9.2

**Series:** Customisation and Upgrades. **Presenter:** Mark, AI-generated, labelled on screen. **Challenger:** placeholder "Challenger".
**Look:** navy #0B1726, amber #E0A100 for "at risk", green #2E9E5B for "proven", Maximo blue #1F5FBF. Code panels carry "Illustrative, confirm for your release". Scenario figures carry "Synthetic example".
**Own identity:** the iceberg (chapter 1) and the four-lane sorting belt (chapter 4). The smoke-alarm motif marks every "make it loud" test in chapter 7.
**Visual families (addendum 22 Dec 01:40):** every scene cue carries `family=drawn|photo|slide`. Never more than two scenes in a row from one family (chapter wipes, title and end card excluded); at least 8 photo and 6 slide scenes. Photo scenes carry a stock search query (`kw=` or `photo_kw=`, Pexels or Pixabay only (owner decision 22 Dec), no identifiable faces, no third-party logos) and a drawn fallback; slide scenes are version-1-style multi-box slides, animated (boxes enter one by one, highlight moves, boxes slide or scale).

---

## 0. Hook

[[T01 hook_burst | id=S01 | text="Six weeks. Nobody noticed." | broll="Full-bleed: smoke detector on a white ceiling, red light off, slow push-in" | kw="smoke detector ceiling; smoke alarm close up" | src="Pexels or Pixabay" | motion="push-in; the detector's light stays dark; counter of saved records ticks to 212" | beats=0.8;1.8;2.8;3.6 | sfx=whoosh | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** For six weeks after the upgrade, emergency jobs could be saved without a contact number. The rule that stopped it was still in the register. Its class just wasn't in the new deployment. Two hundred and twelve records later, a supervisor asked why.
[[TS title_slide | id=S02 | text="It Broke What You Added" | subtitle="Customisations from Maximo 7.6.1.x to Maximo Application Suite 9.2" | motion="title slides in; a crack runs through the word 'Added'"]]
No error. No alarm. That's how customisations fail.

---

## 0B. Roadmap

[[T02 presenter | id=S03 | slot=[MARK ON SCREEN] | layout=split, Mark left, iceberg silhouette right | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="Make silent failures loud" | motion="push-in; AI label" | beats=1.0;2.5 | family=drawn]]
**MARK:** I'm Mark, an AI-generated presenter. An upgrade rarely breaks the product. It breaks what you added, and usually quietly. Here's the route:
[[T14 timeline | id=S04 | text="What you'll get" | steps="What counts; Why 9.2 is different; Inventory; Sort; Type by type; The archive; Make it loud; After Go-Live" | motion="line draws; eight milestones pop" | beats=0.6;1.2;1.8;2.4;3.0;3.6;4.2 | family=drawn]]
what counts as a customisation, why this upgrade is different, how to build the inventory in a day, how to sort it, what to do with each type, how the customisation archive works, how to make silent failures loud, and how to make the next update boring.

---

## 1. What counts

[[CW chapter_wipe | id=S05 | chapter=1 | text="What counts as a customisation" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S06 | text="The iceberg" | motion="iceberg draws; tip labelled 'Java classes'; below the waterline eleven layers fade in one by one as named" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Ask a team what they've customised and you'll hear "a few Java classes". That's the tip. Below the waterline sit database configuration, the extra fields and objects; automation scripts; application screens changed in Application Designer; SQL stored in queries, relationships and conditions; integrations; reports; cron tasks; escalations; workflows; security groups and data restrictions; system properties; and add-ons.
[[KT kinetic | id=S07 | text="Twelve kinds. One register." | motion="twelve chips fall into one table" | sfx=tick | family=drawn]]
Twelve kinds. They all belong in one register.
[[T09 chart | id=S07b | text="Above and below the waterline (synthetic)" | motion="two bars: above the waterline 38 classes; below the waterline 450 items; the second bar keeps growing" | illustrative=true | beats=1.5;3.0;4.5 | family=drawn]]
In a typical estate that has run Maximo for ten years, the Java tip is a few dozen classes. The part below the water is hundreds of items, and most of the upgrade risk is down there.
[[PH photo | id=S08 | text="Configured is still yours" | photo="Full-bleed: tailor's workshop, a jacket with chalk marks on a mannequin, no faces" | kw="tailor chalk jacket; tailoring workshop" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.3;8.6;12.9 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
And here's the uncomfortable part: configured isn't the same as safe. A screen built in Application Designer or a relationship with hand-written SQL is as much yours as any Java class. The vendor didn't write it, so the vendor's upgrade won't test it.

---

## 2. Why 9.2 is different

[[CW chapter_wipe | id=S09 | chapter=2 | text="Why this upgrade is different" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S10 | text="Five things move at once" | motion="7.6 stack on the left (application server, Java 8, local users); five arrows morph each block into its suite form as named" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
**NARRATION:** Going from Maximo 7.6.1 to Maximo Application Suite 9.2 isn't a fix pack. Five things move at once.
[[+ step=2 | text="Deployment: customisation archive"]]
Deployment: Java and file changes now travel in a customisation archive that the operator builds into images.
[[+ step=3 | text="Java 25 only, from April 2026"]]
Java: from the April twenty twenty-six feature release, Manage runs on Java 25 only, so every class is recompiled and retested.
[[+ step=4 | text="Identity: suite-level users"]]
Identity: users and groups are administered at suite level, and practitioners report that 9.2 removed some user-management APIs and the old user sync. Any custom code that created users needs a fresh look.
[[+ step=5 | text="Integrations: API keys and new endpoints"]]
[[+ step=6 | text="Product: features you built may now be standard"]]
And the product itself: ten years of releases may now do what your customisation did.
[[T11 pitfall | id=S11 | text="Pitfall: add-ons that no longer exist" | fix="Fix: find them in discovery; deactivate before the upgrade" | motion="an add-on tile greys out and blocks a progress bar at 40%; flips to fix" | beats=4.3;8.7;13;17.4;21.7;26.1 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
One more surprise: add-ons that aren't available for the new release must be deactivated before the upgrade can proceed. Find them in discovery, not on rehearsal night. The same goes for the Integrity Checker: run it in report mode on a copy of production now, and keep running it until it's clean, along with zero pending database configuration changes. Practitioners who skip this meet the same errors later, inside the upgrade, at three in the morning.

---

## 3. Inventory in a day

[[CW chapter_wipe | id=S12 | chapter=3 | text="Inventory in a day" | hold=0.6 | sfx=whoosh]]
[[T12 code | id=S13 | text="Ask the database what you added" | lang=sql | motion="queries type one after another; each result count lands in a tally on the right" | label="Illustrative, confirm for your release" | beats=1.5;3.0;4.5;6.0 | family=drawn]]
**NARRATION:** The good news: most of the inventory is in the database already. Custom classes are registered in the object, attribute, cron task and action metadata. Scripts and their launch points are in their own tables. Custom fields are flagged as user-defined. Active cron tasks, escalations and workflow processes each have a table. Changed system properties can be compared with their defaults.
[[T08 metric | id=S14 | text="One afternoon's tally (synthetic)" | motion="counters tick: classes 38; scripts 74; custom fields 211; screens changed 19; cron tasks 23; escalations 31; workflows 12; integrations 14; reports 66" | sfx=tick | beats=1.0;2.0;3.0;4.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
In a synthetic estate, one afternoon of read-only queries produced this: thirty-eight classes, seventy-four scripts, two hundred and eleven custom fields, nineteen changed screens, and dozens of cron tasks, escalations, workflows, integrations and reports.
[[KT kinetic | id=S15 | text="Then find what's on disk." | motion="a folder icon opens beside the database icon" | sfx=tick | family=drawn]]
Then compare with what's actually on disk.
[[PH photo | id=S16 | text="The class nobody registered" | photo="Full-bleed: dusty filing drawer half open, a single folder sticking out" | kw="old filing drawer; file cabinet open" | src="Pexels or Pixabay" | motion="Ken Burns pan left" | beats=5;9.9;14.9;19.9;24.9;29.8 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Class files in the custom folders that nothing registers, and registrations pointing at classes that don't exist, are both common. So are JSP pages, XML property files and third-party JARs someone dropped in years ago. None of those show up in a metadata query. The reliable method is a file comparison: lay a clean installation of the same release and fix pack beside your deployed one, and list every file that differs or exists only on your side. Each difference goes into the register with an owner.
[[KT kinetic | id=S16b | text="No owner? It's a risk." | motion="an unlabelled file icon flashes amber" | sfx=tick | family=drawn]]
A file with no owner is a risk with no one to fix it.

---

## 4. Sort it

[[CW chapter_wipe | id=S17 | chapter=4 | text="Sort it" | hold=0.6 | sfx=whoosh]]
[[T05 migration_path | id=S18 | text="The sorting belt" | from="Inventory" | to="Four bins" | steps="Retire; Replace with product or configuration; Convert; Keep" | motion="items ride a belt; each drops into one of four bins as named; bin counters tick" | beats=1.0;2.5;4.0;5.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Every item gets one of four verdicts. Retire it, because nobody uses it or the business changed.
[[+ step=2 | text="Replace with product or configuration"]]
Replace it, because the product or plain configuration now does the same job.
[[+ step=3 | text="Convert"]]
Convert it, for example a Java class to an automation script.
[[+ step=4 | text="Keep, and test"]]
Or keep it, and give it a test.
[[T15 challenger | id=S19 | who=Challenger | text="How do I know if anyone still uses it?" | motion="question card slides in; music dips" | family=drawn]]
**CHALLENGER:** How do I prove nobody uses something, before I retire it?
[[T03 pip | id=S20 | pip=Mark | main="three evidence cards: last run time of cron tasks, report usage log, script log hits over 30 days" | text="Evidence, not memory" | motion="Mark picture-in-picture; cards deal in" | beats=1.0;2.0;3.0 | family=photo | photo_kw="smoke detector ceiling" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**MARK:** With evidence, not memory. Cron tasks record when they last ran. Reports have a usage log. For scripts and classes, switch on their logger for thirty days and count the hits. Anything with zero hits and no owner goes on the retire list, and the business owner signs it.
[[T09 chart | id=S21 | text="488 objects, 230 register items: verdicts (synthetic)" | motion="caption '488 objects grouped into 230 register items'; stacked bar of 230 items: retire 61, replace 27, convert 48, keep 94" | illustrative=true | beats=4.3;8.7;13;17.4;21.7;26.1 | family=drawn]]
**NARRATION:** In our synthetic estate, two hundred and thirty items became sixty-one to retire, twenty-seven to replace, forty-eight to convert, and ninety-four to keep. Over a third of the upgrade testing disappeared before anyone wrote a test. And "replace" deserves a second look in every review: a custom field class that defaulted values, a script that hid fields by status, a report that only filtered a list. Plain configuration often does those today, with nothing to rebuild.

---

## 5. Type by type

[[CW chapter_wipe | id=S22 | chapter=5 | text="Type by type" | hold=0.6 | sfx=whoosh]]
[[T06 matrix | id=S23 | text="What to do with each type" | cols="Main risk; Action" | rows="Java classes; Scripts; Screens; Stored SQL; Integrations; Reports" | motion="grid builds row by row; risk cells amber, action cells green" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Java classes: recompile for Java 25 and package in the archive, or convert. Scripts: they move with the database, so the risk is behaviour, not deployment. Test them, especially any that call Java libraries directly. Screens: the upgrade merges product screen changes with yours. Compare the result with the product screen and re-apply anything lost.
[[KT kinetic | id=S24 | text="Integrations: new front door." | motion="a door icon swaps a key for an API-key card" | sfx=tick | family=drawn]]
Integrations get a new front door.
[[PH photo | id=S25 | text="Integrations and reports" | photo="Full-bleed: railway junction with multiple tracks converging, no trains, overcast" | kw="railway junction tracks; rail switches" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=4.8;9.7;14.5;19.4;24.2;29.1;33.9 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
External systems that logged in with a Maximo user and password now authenticate with API keys, and endpoints move. Every interface needs a connection test and a message replay. Reports: Manage ships a newer BIRT engine, so open and run every report you're keeping. And smaller items people forget: customised email templates and communication templates. Partner upgrade notes for 9.2 say some customised templates must be re-applied by hand, so list them and check each one. Stored SQL: if the database engine is unchanged, most of it runs, but test the queries your users run every day.
[[KT kinetic | id=S25b | text="Workflows and escalations: re-prove." | motion="a workflow diagram redraws; a tick lands" | sfx=tick | family=drawn]]
Then the processes that run by themselves.
[[T13 checklist | id=S25c | text="Processes that run unattended" | items="Workflows: every path, including rejections; Escalations: conditions and actions fire; Cron tasks: run as the right user, on schedule; Security groups: conditions still restrict" | motion="items tick as spoken" | sfx=tick | beats=2.0;4.5;7.0;9.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Workflows: walk every path, including rejections and timeouts, not just the happy one. Escalations: check that the conditions select the same records and the actions still fire. Cron tasks: confirm they run as the right user and on schedule in the new platform. And security groups with conditions: prove they still restrict what they used to.

---

## 6. The customisation archive

[[CW chapter_wipe | id=S26 | chapter=6 | text="The customisation archive" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S27 | text="Inside the archive" | motion="zip icon unfolds into a folder tree that mirrors the Maximo install: classes; properties; tools and database scripts; additional files; a version tag snaps on" | beats=4.7;9.5;14.2;18.9;23.7 | family=drawn]]
**NARRATION:** The archive is a zip that mirrors the Maximo folder structure: your classes where the business object classes live, property files, database scripts, and any extra files. You reference it in the Manage configuration, and the operator builds it into the images. The archive must sit somewhere the cluster can reach at build time, with access controlled like any other release artefact. If the build can't fetch it, the update stops.
[[T13 checklist | id=S28 | text="Archive rules" | items="Built from version control, never by hand; One version number per build; Same archive through every environment; Rebuilt for Java 25" | motion="items tick; a version chip increments" | sfx=tick | beats=1.5;3.5;5.5;7.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Four rules. Build it from version control by a script, never by hand. Give every build a version number. Promote the same archive through development, test and production, so what you tested is what goes live. And rebuild it for Java 25.
[[T15 challenger | id=S29 | who=Challenger | text="Our archive works. Why rebuild it from source?" | motion="question card slides in from the left" | family=drawn]]
**CHALLENGER:** Our old classes still work. Why rebuild everything from source?
[[T03 pip | id=S30 | pip=Mark | main="an old class file with a faded date stamp; a 'compiled for Java 8' label flips to red" | text="Old bytecode, new runtime" | motion="Mark picture-in-picture; label flips" | beats=4.8;9.6;14.4 | family=photo | photo_kw="engineer testing equipment checklist hands" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**MARK:** Because "still works" on Java 8 isn't evidence on Java 25. IBM's guidance is to recompile. And if you can't rebuild a class from source because the source is lost, that's your answer: that class is a risk you can't fix, so convert it or retire it now.

---

## 7. Make it loud

[[CW chapter_wipe | id=S31 | chapter=7 | text="Make silent failures loud" | hold=0.6 | sfx=whoosh]]
[[KT kinetic | id=S32 | text="Every customisation needs an alarm." | motion="smoke alarm icon; its light turns red" | sfx=tick | family=drawn]]
**NARRATION:** Back to the opening story. Every customisation needs an alarm.
[[T09 chart | id=S33 | text="The test pyramid for customisations" | motion="pyramid builds bottom up: negative test per customisation (wide), business scenarios, integration replay, reconciliation (narrow top); counts on each layer" | illustrative=true | beats=5;9.9;14.9;19.9;24.9;29.8 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
At the base, one negative test per customisation. Not "can I save a valid job", but "is an invalid job refused". That's the test that would have caught our missing class on day one. Write it in plain words first, then automate it: given an emergency job with no phone number, when I save, then I see the message and nothing is saved. Above it, end-to-end business scenarios. Then integration replay: real messages from production, replayed into the upgraded system. At the top, reconciliation of business totals.
[[T12 code | id=S34 | text="A canary query after every deployment" | lang=sql | motion="query types; one row returns 'CUST-WO-012 FAIL' in red; then the fix deploys and it turns green" | label="Illustrative, confirm for your release" | beats=1.5;3.0;4.5 | family=drawn]]
Then add canaries. After every deployment, an automated test creates a record that should be refused, and a query checks that it was. If the canary got through, the deployment failed, whatever the logs say.
[[T11 pitfall | id=S35 | text="Pitfall: testing only as administrator" | fix="Fix: test as real users from each security group" | motion="an admin badge passes every door; a normal user badge hits a locked one; flips to fix" | beats=4.6;9.2;13.8;18.4;23 | family=drawn]]
And test as real users from each security group. Administrators skip half the conditions your customisations depend on. Finally, make the logs loud too: send the server logs to a monitoring tool and raise an alert on the handful of error codes that mean a custom class or script failed to load. A missing class should page someone within minutes, not be found by a supervisor in six weeks.

---

## 8. After Go-Live

[[CW chapter_wipe | id=S36 | chapter=8 | text="After Go-Live" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S37 | text="Make the next update boring" | photo="Full-bleed: calm control room at night, screens dimmed, empty chairs" | kw="quiet control room night; empty operations room" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=3.5;6.9 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** Here's the real prize. The suite gets updates far more often than Maximo 7.6 ever did. If each one needs a project, you'll never stop upgrading.
[[T05 migration_path | id=S38 | text="The update loop" | from="New update available" | to="Production" | steps="Register filter; Archive rebuild; Automated regression and canaries; Reconcile; Release" | motion="loop draws as a circle; a token runs round; a stopwatch shows days, not months" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
So keep the register alive, rebuild the archive automatically, run the negative tests and canaries on every update, reconcile, release. When that loop takes days instead of months, you've won.
[[KT kinetic | id=S38b | text="One owner. One register." | motion="a name badge pins onto the register" | sfx=tick | family=drawn]]
And give the register one named owner.
[[T06 matrix | id=S38c | text="Who owns what after Go-Live" | cols="Register owner; Technical lead; Test lead; Business owner" | rows="New customisation request; Archive build; Regression and canaries; Release sign-off" | motion="grid builds; one accountable chip per row" | beats=1.0;2.5;4.0;5.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Every new customisation request passes through that owner, who asks the same question every time: can configuration do this instead? The technical lead owns the archive build. The test lead owns the regression pack. The business owner signs each release. Four names, written down. Then measure the loop with three numbers on every update: days from IBM's release to production, customisations that failed a test, and items that left the register because the product caught up. When the first number falls and the third rises, the estate is getting simpler. Report those three numbers to the sponsor every quarter, so the next budget conversation starts from evidence, not from fear of the last upgrade.

---

## 9. A worked example

[[CW chapter_wipe | id=S39 | chapter=9 | text="A worked example" | hold=0.6 | sfx=whoosh]]
[[T14 timeline | id=S40 | text="Synthetic example: a university estates team" | steps="Weeks 1-2 inventory; Weeks 3-6 evidence and verdicts; Weeks 7-14 convert and rebuild; Weeks 15-18 two rehearsals; Week 19 Go-Live" | motion="timeline draws; a counter of open items falls from 230 to 0" | beats=1.0;2.0;3.0;4.0;5.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** A synthetic university estates team. Two weeks of inventory. Four weeks of usage evidence and verdicts. Eight weeks to convert, rebuild and write the negative tests. Two rehearsals. Go-Live in week nineteen.
[[T08 metric | id=S41 | text="What changed (synthetic)" | motion="counters: classes 38 to 6; negative tests 0 to 142; canaries 12; silent failures after Go-Live 0" | sfx=tick | beats=1.0;2.0;3.0 | family=drawn]]
Thirty-eight classes became six. A hundred and forty-two negative tests and twelve canaries ran on every build. After Go-Live, zero silent failures, and their first suite update took eight days.
[[PH photo | id=S41b | text="What they'd do differently" | photo="Full-bleed: whiteboard with sticky notes being rearranged, hands only" | kw="whiteboard sticky notes hands; retrospective board" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.6;9.2;13.8 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
What would they do differently? Start the thirty-day usage logging before the business case, not after it, because the retire list was the biggest saving in the whole project. And write the negative tests while the people who remember the rules are still on the team.

---

## 10. Close

[[CW chapter_wipe | id=S42 | chapter=10 | text="Close" | hold=0.6 | sfx=whoosh]]
[[T03 pip | id=S43 | pip=Mark | main="the iceberg returns; layers turn green one by one; the smoke alarm light blinks red then green" | text="Recap: inventory, sort, rebuild, make it loud" | motion="Mark picture-in-picture; layers turn green on each point" | beats=4.3;8.5;12.8;17.1;21.3 | family=drawn]]
**MARK:** So. Count all twelve kinds, not just Java. Inventory from the database, then from the disk. Sort with evidence: retire, replace, convert, keep. Rebuild the archive from source for Java 25. Give every customisation a negative test and the risky ones a canary. Then make updates boring, with one named owner for the register. Start this week with the inventory queries: one afternoon, read-only.
[[T02 presenter | id=S44 | slot=[MARK ON SCREEN] | layout=full frame, Mark at desk | text="Next: workflows that don't migrate" | motion="push-in; next card slides in" | beats=1.0;2.5 | family=drawn]]
Next time: moving from Maximo to a different product altogether, MRI Evolution. We're independent, and not affiliated with MRI Software or IBM. And the bad news first: workflows don't migrate. The inventory queries are in the article on our website.
[[EC end_card | id=S45 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="Workflows Don't Migrate: Moving From IBM Maximo 7.6.1.x to MRI Evolution by Intent" | disclaimer="General information only. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in; music rises"]]
**NARRATION:** Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S06:
    tip: "Java classes"
    layers: ["Database configuration", "Automation scripts", "Application Designer screens", "Stored SQL", "Integrations", "Reports", "Cron tasks", "Escalations", "Workflows", "Security groups and data restrictions", "System properties and add-ons"]
  S13:
    code: |
      SELECT 'SCRIPT' kind, COUNT(*) n FROM autoscript
      UNION ALL SELECT 'LAUNCHPOINT', COUNT(*) FROM scriptlaunchpoint WHERE active = 1
      UNION ALL SELECT 'CUSTOM FIELD', COUNT(*) FROM maxattribute WHERE userdefined = 1
      UNION ALL SELECT 'CRON ACTIVE', COUNT(*) FROM crontaskinstance WHERE active = 1
      UNION ALL SELECT 'ESCALATION ACTIVE', COUNT(*) FROM escalation WHERE active = 1
      UNION ALL SELECT 'WORKFLOW ACTIVE', COUNT(*) FROM wfprocess WHERE active = 1;
  S14:
    counters:
      - {label: "Custom classes", value: 38}
      - {label: "Scripts", value: 74}
      - {label: "Custom fields", value: 211}
      - {label: "Changed screens", value: 19}
      - {label: "Active cron tasks", value: 23}
      - {label: "Active escalations", value: 31}
      - {label: "Active workflows", value: 12}
      - {label: "Integrations", value: 14}
      - {label: "Reports", value: 66}
  S21:
    stack: [["Retire", 61], ["Replace", 27], ["Convert", 48], ["Keep", 94]]
  S23:
    columns: ["Main risk", "Action"]
    rows:
      - ["Java classes", "Not rebuilt / not packaged", "Recompile for Java 25, archive, or convert"]
      - ["Scripts", "Behaviour change", "Negative test each; check Java library calls"]
      - ["Screens", "Merge loses your change", "Compare with product screen; re-apply"]
      - ["Stored SQL", "Dialect or new columns", "Run daily-use queries"]
      - ["Integrations", "Authentication, endpoints", "API keys; replay real messages"]
      - ["Reports", "Newer BIRT engine", "Open and run each kept report"]
  S33:
    layers: [["Negative test per customisation", 142], ["Business scenarios", 36], ["Integration replay", 14], ["Reconciliation", 8]]
  S34:
    code: |
      -- canary: an emergency WO without phone must have been refused
      SELECT CASE WHEN COUNT(*) = 0 THEN 'CUST-WO-012 PASS'
                  ELSE 'CUST-WO-012 FAIL' END AS canary
        FROM workorder
       WHERE description = 'CANARY-EM-NOPHONE' AND worktype = 'EM' AND phone IS NULL;
  S41:
    counters:
      - {label: "Custom classes", value: 6}
      - {label: "Negative tests", value: 142}
      - {label: "Canaries", value: 12}
      - {label: "Silent failures after Go-Live", value: 0}
```
