---
title: a2_nt05 scene-cue script v4.0 (Visual Standard v3 engine format)
episode_key: a2_nt05
clearance: public
author: Flavio Negri
presenter: Mark (AI-generated presenter)
next: "The Upgrade Didn't Break Maximo. It Broke What You Added: Customisations From Maximo 7.6.1.x to Maximo Application Suite 9.2"
identity: "hero diagram = SPLIT-SCREEN RACE (Java pipeline vs script editor with a stopwatch per lane); opening = stopwatch race; accent Java orange #E76F00 vs script teal #0F8B8D"
---

# Java or Automation Scripts? Customising Maximo and Maximo Application Suite 9.2

**Series:** Customisation and Upgrades. **Presenter:** Mark, AI-generated, labelled on screen. **Challenger:** placeholder "Challenger".
**Look:** navy #0B1726, Java lane orange #E76F00, script lane teal #0F8B8D, Maximo blue #1F5FBF. JetBrains Mono for all code. Code panels carry "Illustrative, confirm for your release". Scenario figures carry "Synthetic example".
**Own identity:** the split-screen race. Left lane: Java (edit, compile, package archive, operator rebuild, rolling restart). Right lane: script (edit, save, activate). Each lane has its own stopwatch. It opens the episode and returns in chapters 2, 4 and the close.
**Visual families (addendum 22 Dec 01:40):** every scene cue carries `family=drawn|photo|slide`. Never more than two scenes in a row from one family (chapter wipes, title and end card excluded); at least 8 photo and 6 slide scenes. Photo scenes carry a stock search query (`kw=` or `photo_kw=`, Pexels or Pixabay only (owner decision 22 Dec), no identifiable faces, no third-party logos) and a drawn fallback; slide scenes are version-1-style multi-box slides, animated (boxes enter one by one, highlight moves, boxes slide or scale).

---

## 0. Hook

[[T01 hook_burst | id=S01 | text="Same rule. Two stopwatches." | broll="Full-bleed: athletics track lanes from above, two lanes highlighted, early light" | kw="running track lanes aerial; athletics lanes" | src="Pexels or Pixabay" | motion="push-in; two stopwatches start; left lane labelled Java, right lane labelled script; right stopwatch stops at 0:58" | beats=0.8;1.6;2.6;3.6 | sfx=whoosh | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** One business rule: priority one jobs need a failure code. Written in Java, it's about forty lines, a new customisation archive, an image rebuild and a rolling restart. Written as an automation script, it's six lines, live in under a minute.
[[TS title_slide | id=S02 | text="Java or Automation Scripts?" | subtitle="Customising Maximo and Maximo Application Suite 9.2" | motion="title slides in between the two lanes"]]
So why does anyone still write Java?

---

## 0B. Roadmap

[[T02 presenter | id=S03 | slot=[MARK ON SCREEN] | layout=split, Mark left, split-screen race paused right | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="Default to scripts. Justify Java." | motion="push-in; AI label" | beats=1.0;2.5 | family=drawn]]
**MARK:** I'm Mark, an AI-generated presenter. There are good reasons to keep some Java, and bad reasons people give for keeping all of it. In this video:
[[T14 timeline | id=S04 | text="What you'll get" | steps="Two models; Same rule, two ways; Java 25; Speed: folklore and facts; Seven questions; Governance; Converting Java" | motion="line draws; seven milestones pop" | beats=0.6;1.2;1.8;2.4;3.0;3.6 | family=drawn]]
how each model actually runs, the same rule written both ways, what Java 25 means for your classes, which performance worries are real, seven questions for a design review, how to make scripts as safe as Java, and how to convert old classes without a gap.

---

## 1. Two models

[[CW chapter_wipe | id=S05 | chapter=1 | text="Two models" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S06 | text="How Java customisation runs" | motion="Maximo business object box; a custom class box slides underneath and 'extends' arrow draws; then the archive box wraps it; then an operator gear rebuilds an image" | beats=5.1;10.1;15.2;20.3;25.3 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Model one: Java. You extend a Maximo class, a business object, a field, a cron task or an action, and register your class in the metadata so Maximo uses it instead of the standard one.
[[+ step=2 | text="Maximo Application Suite: a customisation archive"]]
In Maximo 7.6 you copied the classes and rebuilt the enterprise archive. In Maximo Application Suite you package them in a customisation archive, a zip that mirrors the Maximo folders, and the operator rebuilds the Manage images and rolls the pods.
[[PH photo | id=S06b | text="Every change: a new archive" | photo="Full-bleed: stacked shipping boxes being sealed with tape, hands only" | kw="packing boxes tape hands; sealing parcel" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.9;9.8;14.7 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Every change to a class, however small, means a new archive version, a new deployment and a restart of the server bundles that carry it. Version the archives, and make sure the archive in production matches what's in version control. Drift between the two is the classic suite-era failure.
[[T04 architecture | id=S07 | text="How automation scripts run" | motion="same business object box; a launch point plug attaches on the side labelled 'event'; script text flows in; a green 'active' switch flips" | beats=5.5;11.1;16.6;22.1;27.7 | family=drawn]]
Model two: automation scripts. The script lives in the database. A launch point says when it runs: on an object event like save, on an attribute event like validate, on an action, on an integration message, or as a custom condition. There are also scripts with no launch point at all, called from other scripts as a library, or exposed as small web endpoints.
[[+ step=2 | text="Jython or JavaScript, cached, no restart"]]
You write it in Python syntax or JavaScript, Maximo compiles and caches it, and activating it needs no restart.
[[KT kinetic | id=S08 | text="Code pipeline, or database row." | motion="code icon vs database icon; words punch" | sfx=tick | family=photo | photo_kw="developer writing code laptop close up" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
So one lives in your build pipeline, the other in your database.

---

## 2. Same rule, two ways

[[CW chapter_wipe | id=S09 | chapter=2 | text="Same rule, two ways" | hold=0.6 | sfx=whoosh]]
[[T12 code | id=S10 | text="The Java version" | lang=java | motion="editor scrolls a field class: extends MboValueAdapter, action(), setFieldFlag; line counter ticks to 41; build steps light below: compile, archive, rebuild, restart" | label="Illustrative, confirm for your release" | beats=4.4;8.8;13.2;17.6;22 | family=drawn]]
**NARRATION:** Here's the Java. A field class on work order priority, overriding the action method. When priority changes, it reads the value and sets the failure code field to required or not. Add imports, exception handling, logging, the metadata registration and the build files, and you're near forty lines before testing. Then compile it against the right Java version, package the archive, and wait for the rebuild.
[[KT kinetic | id=S10b | text="Now: six lines." | motion="the Java editor slides away left; a blank script editor slides in" | sfx=tick | family=photo | photo_kw="stopwatch on desk" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Now the script version.
[[T12 code | id=S11 | text="The script version" | lang=python | motion="script editor; six lines type in; launch point card above: WORKORDER.WOPRIORITY, Run action; switch flips to active; stopwatch stops" | label="Illustrative, confirm for your release" | beats=1.5;3.0;4.5 | family=drawn]]
An attribute launch point on work order priority, on the run action event. Six lines: if priority is one, set the failure code required, otherwise not. Save, activate, test.
[[KT kinetic | id=S11b | text="Six lines. No restart." | motion="line counter stops at 6; restart icon crossed out" | sfx=tick | family=photo | photo_kw="workshop tools organised bench" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
No archive, no image, no restart.
[[T09 chart | id=S12 | text="Effort per change (synthetic)" | motion="paired bars: lines of code 41 vs 6; deploy steps 5 vs 2; minutes to live 90 vs 1; Java orange, script teal" | illustrative=true | beats=1.5;3.0;4.5 | family=drawn]]
On one synthetic team's numbers, the Java change took ninety minutes from commit to production, and the script about one. Multiply that by the twenty small changes a busy system gets each quarter.
[[T15 challenger | id=S13 | who=Challenger | text="Scripts in production, edited in a browser? That's terrifying." | motion="question card slides in; music dips" | family=drawn]]
**CHALLENGER:** But a script edited in a browser, straight in production? That's terrifying.
[[T03 pip | id=S14 | pip=Mark | main="a padlock closes over the script editor; a pipeline arrow from version control to production draws" | text="That's a governance problem, not a language problem" | motion="Mark picture-in-picture; padlock closes" | beats=1.0;2.5 | family=photo | photo_kw="software engineer hands keyboard night" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**MARK:** It would be. That's why nobody should do it. Edit rights in production belong to a tiny group, and scripts arrive by package from version control, never by typing. We'll build that in the governance chapter.

---

## 3. Java 25

[[CW chapter_wipe | id=S15 | chapter=3 | text="Java 25" | hold=0.6 | sfx=whoosh]]
[[T14 timeline | id=S16 | text="Manage Java runtime, per IBM" | steps="Up to Feb 2025: Java 11 in Java 8 compatibility mode; Mar 2025 to Mar 2026: Java 17; Apr 2026 onwards: Java 25 only" | motion="timeline draws; three bands colour in; the last band pulses with 'no compatibility mode'" | beats=1.0;2.5;4.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Now the clock that changed this debate. IBM's published timeline for Maximo Manage: Java 11 running in Java 8 compatibility mode up to February twenty twenty-five, Java 17 from March twenty twenty-five, and from the April twenty twenty-six feature release, Java 25 only, with no compatibility mode.
[[T13 checklist | id=S17 | text="IBM's actions for Java 25" | items="Recompile Java customisations; Upgrade conflicting JARs; Upgrade add-ons and industry solutions; Test scripts, reports and web services" | motion="items tick as spoken" | sfx=tick | beats=1.5;3.0;4.5;6.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
IBM's guidance is clear: recompile Java customisations with Java 25, upgrade libraries that conflict, upgrade industry solutions and add-ons to their Java 25 builds, and test scripts, reports and web services.
[[KT kinetic | id=S18 | text="Every class: rebuild and retest." | motion="class icons flip one by one to a 'rebuild' badge" | sfx=tick | family=drawn]]
Every custom class you own becomes a rebuild and a retest.
[[PH photo | id=S19 | text="Scripts get tested. Classes get rebuilt." | photo="Full-bleed: workshop bench with tools laid out in order, warm light" | kw="workshop tools bench; organised tools" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.5;9.1;13.6;18.1;22.7;27.2;31.7;36.3 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
And every future runtime change will do the same again. Scripts aren't exempt: they run on the same Java, so library calls inside them must be tested too. But a script is retested; a class is rebuilt, repackaged, redeployed and retested. That's the real cost difference, and it recurs with every runtime change. One more warning for older estates: JavaScript scripts have been bitten before. When Maximo moved to Java 8, IBM warned that the JavaScript engine changed underneath, and some scripts behaved differently. So if your library is mostly old JavaScript, test those scripts first, and consider Python syntax for new work, which is what most of the community writes today.

---

## 4. Where Java still wins

[[CW chapter_wipe | id=S19b | chapter=4 | text="Where Java still wins" | hold=0.6 | sfx=whoosh]]
[[T13 checklist | id=S19c | text="Honest reasons to keep Java" | items="No launch point for the behaviour; Deep framework override; Heavy third-party library; Very high-volume processing" | motion="items tick; each gets an orange Java badge" | sfx=tick | beats=4.5;9;13.5;18;22.5;27;31.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Now let's be fair to Java, because there are honest reasons to keep it. One: there's no launch point for the behaviour you need, for example some user interface bean logic or framework methods with no script hook. Two: you're overriding deep framework behaviour, not adding a rule on top of it. Three: you need a heavy third-party library, say for document generation or specialised cryptography, which you'd rather compile against than call from a script. Four: very high-volume processing in tight loops, where every microsecond is multiplied by millions.
[[KT kinetic | id=S19d | text="Four reasons. Written down." | motion="four orange badges stack into a signed note" | sfx=tick | family=drawn]]
Those four are real. Write the reason down next to the class.
[[PH photo | id=S19e | text="'We've always done it in Java'" | photo="Full-bleed: old dusty server rack in a back room, single light, no logos" | kw="old server rack dusty; legacy hardware room" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=4.7;9.4;14.1 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
What isn't a reason: "we've always done it in Java", "our developers don't know Python", or "scripts aren't real code". Those are habits. And remember that in the suite, any library your Java needs also travels in the archive, and must itself be built for Java 25.

---

## 5. Speed: folklore and facts

[[CW chapter_wipe | id=S20 | chapter=5 | text="Speed: folklore and facts" | hold=0.6 | sfx=whoosh]]
[[KT kinetic | id=S21 | text="'Scripts are slow.' Partly true." | motion="stamp 'PARTLY' lands over the quote" | sfx=tick | family=drawn]]
**NARRATION:** "Scripts are slow." That's the classic argument, and it's only partly true.
[[T07 comparison | id=S22 | text="Where the time really goes" | cols="Folklore; Fact" | rows="Every call re-parses the script / compiled and cached; Java is always faster / only in tight loops; Rewrite in Java fixes slowness / not if the SQL is slow" | motion="split screen; folklore cards crumble one by one; fact cards land" | beats=1.5;3.0;4.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
A script call has a small fixed cost, but Maximo caches compiled scripts, so it doesn't parse them every time. For record-level logic, a validation or a save check, that cost disappears next to the database round trips the logic makes.
[[T11 pitfall | id=S23 | text="Pitfall: initialise script on a list" | fix="Fix: move the lookup to the event that needs it; reuse the set" | motion="a list tab of 500 rows; a counter of script calls spins to 500 and SQL calls to 1,500; flips to fix" | beats=4.5;9;13.5;18.1;22.6;27.1 | family=drawn]]
Where scripts do hurt: an initialise script on an object runs for every record loaded. On a list showing five hundred rows, a harmless lookup becomes fifteen hundred SQL calls. The same happens inside loops that fetch a related set on every pass: each call to get a related set inside the loop builds a new set and runs new SQL. Fetch it once, outside the loop, or use a single query that does the work as a set.
[[T09 chart | id=S24 | text="Before and after one fix (synthetic)" | motion="bars: list tab load 7.8 s before, 0.9 s after; SQL calls 1,500 before, 3 after" | illustrative=true | beats=1.5;3.0 | family=drawn]]
Move the lookup to the event that needs it, reuse the set, and the list loads in under a second.
[[PH photo | id=S25 | text="Measure before you rewrite" | photo="Full-bleed: stopwatch and a notebook with handwritten timings, shallow focus" | kw="stopwatch notebook timing; measuring time desk" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.8;9.6;14.4;19.2 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
And if logic is slow because of its SQL, rewriting it in Java changes nothing. Measure first: switch on the script logger and the SQL logger with a time threshold in a test system, and look where the time actually goes. Then turn the logging back down. A script left at debug in production costs more than the script itself.

---

## 6. Seven questions

[[CW chapter_wipe | id=S26 | chapter=6 | text="Seven questions" | hold=0.6 | sfx=whoosh]]
[[T06 matrix | id=S27 | text="Design review: script or Java?" | cols="Points to script; Points to Java" | rows="Is there a launch point for it?; Runs a few thousand times an hour or less?; Needs a third-party library?; Overrides deep framework behaviour?; Changes often?; Team skills?; Must survive every runtime change cheaply?" | motion="rows build; each answer drops a teal or orange chip; tally at the bottom: 5 teal, 2 orange" | beats=4.7;9.4;14.1;18.8;23.5;28.2;33;37.7;42.4;47.1;51.8;56.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** In design reviews I ask seven questions. Is there a launch point for this event? If not, Java may be the only way in. How often does it run? A few thousand times an hour, each touching a handful of records, is fine for a script. Does it need a heavy third-party library? That points to Java. Does it override deep framework behaviour, not just add to it? Java. Will it change often? Script. Who will maintain it in three years? And will it survive the next runtime change cheaply? Take a real example: blocking the save of an emergency job without a contact phone number. There's a launch point, validate application on the work order. It runs on save only. No library. No framework override. It may change when the business changes its rules. Five answers point to script, none to Java. Decision made in two minutes, and written in the register.
[[KT kinetic | id=S28 | text="Default to scripts. Justify Java." | motion="the two words swap sizes; teal grows" | sfx=tick | family=drawn]]
My rule: default to scripts, and make Java justify itself in writing.
[[T03 pip | id=S29 | pip=Mark | main="three hybrid patterns as cards: thin Java plus script hook; script calling a shared library script; configuration first" | text="Hybrids that work" | motion="Mark picture-in-picture; cards deal in" | beats=4.4;8.8;13.2;17.6 | family=photo | photo_kw="code on screen dark editor" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**MARK:** And hybrids are fine. Keep a thin Java class where you truly need one, and put the business rule in a script it calls. Share common logic in library scripts instead of copying it. And before either, check whether plain configuration, a conditional expression or a domain, does the job with no code at all.

---

## 7. Governance

[[CW chapter_wipe | id=S30 | chapter=7 | text="Governance" | hold=0.6 | sfx=whoosh]]
[[T05 migration_path | id=S31 | text="How a script reaches production" | from="Developer laptop" | to="Production" | steps="Version control and review; Development; Test with regression pack; Package; Production, read-only for most" | motion="pipeline draws; a script token travels; a padlock clicks at production" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
**NARRATION:** Here's how scripts become as safe as Java. The source of truth is version control, not the database. Every change is reviewed like code. Scripts move between environments as packages, through Migration Manager or your own promotion tooling. Nobody retypes a script in production. And in production, the Automation Scripts application belongs to a very small admin group.
[[T13 checklist | id=S32 | text="House rules" | items="Naming: CUST_OBJECT_EVENT_PURPOSE; One logger per script; INFO for business events, DEBUG for diagnostics; A regression test per script" | motion="items tick; a register row appears for each" | sfx=tick | beats=1.5;3.0;4.5;6.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Add four house rules: a naming convention, so an inventory reads like a table of contents; one logger per script; agreed production log levels; and a regression test for every script, run on every upgrade and every runtime change.
[[T08 metric | id=S33 | text="The register" | motion="register table builds: ID, requirement, type, objects, events, owner, test case, last tested; counter: 64 rows" | sfx=tick | beats=4.6;9.2;13.8 | family=drawn]]
Then keep a customisation register: one row per customisation, with its requirement, type, objects, events, owner and test case. When the next upgrade comes, your assessment is a filter on a table, not an archaeology project. Start it today from the metadata: it takes one afternoon. And add three questions to every script review. Does it read only the records it needs? Does it log what it changes? Does it fail with a clear message for the user, instead of a stack trace? A script can run any SQL and call any class on the server, so those three questions are the guard rails.

---

## 8. Converting Java

[[CW chapter_wipe | id=S34 | chapter=8 | text="Converting Java" | hold=0.6 | sfx=whoosh]]
[[T12 code | id=S34b | text="Find every custom class" | lang=sql | motion="query types; result grid fills: object classes 9, field classes 17, cron tasks 6, actions 8" | label="Illustrative, confirm for your release" | beats=4.2;8.3;12.5;16.6 | family=drawn]]
**NARRATION:** Before converting anything, find every class that's registered. Custom object classes, field classes, cron task classes and custom actions are all recorded in Maximo's metadata. Anything whose package name isn't IBM's is yours. Compare that list with the class files actually in your custom folders, because orphans in both directions are common.
[[T07 comparison | id=S34c | text="Java override to script event" | cols="Java override; Script launch point and event" | rows="appValidate(); object, validate application; save(); object, save; field validate(); attribute, validate; field action(); attribute, run action; cronAction(); script cron task" | motion="rows pair off with connecting arrows" | beats=1.0;2.0;3.0;4.0;5.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Converting old Java is then mostly mapping. An object's validate becomes an object launch point on validate application. A save override becomes a save event. A field's validate and action become attribute launch points. A cron task becomes the script cron task with your script as a parameter.
[[T15 challenger | id=S36 | who=Challenger | text="Can't we convert everything over one weekend?" | motion="question card slides in from the left" | family=drawn]]
**CHALLENGER:** So can't we convert the lot in one weekend?
[[T03 pip | id=S37 | pip=Mark | main="forty class tiles; they move one at a time into a script column; each move shows 'Java off, script on, same release'" | text="One class at a time, never both, never neither" | motion="Mark picture-in-picture; tiles move one by one" | beats=1.0;2.5;4.0 | family=drawn]]
**MARK:** Please don't. Convert one class at a time. Remove the Java registration and activate the script in the same release, so there's never a moment with both rules running, or with neither. Test behaviour, not syntax: reuse the business test cases.
[[PH photo | id=S38 | text="Synthetic example: forty classes" | photo="Full-bleed: filing boxes on shelves in an archive room, soft light" | kw="archive boxes shelves; storage room files" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%; tag Synthetic example" | beats=4 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** A synthetic example. An invented utility arrives at its upgrade with forty custom classes and six people who remember them.
[[T09 chart | id=S39 | text="Forty classes, four verdicts (synthetic)" | motion="waterfall: 40 classes; minus 11 retired (product does it now); minus 22 converted to scripts; minus 3 replaced by configuration; 4 kept in Java" | illustrative=true | beats=1.0;2.0;3.0;4.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Eleven are retired, because the product now does what they did. Twenty-two become scripts. Three become plain configuration. Four stay in Java, each with a written reason. Their Java 25 rebuild is now four classes, not forty, and the conversion ran over three monthly releases, eleven or twelve classes at a time, with no gap in behaviour that any user noticed.

---

## 9. Close

[[CW chapter_wipe | id=S40 | chapter=9 | text="Close" | hold=0.6 | sfx=whoosh]]
[[T03 pip | id=S41 | pip=Mark | main="the split-screen race returns; both stopwatches reset; the Java lane now shows only 4 classes; the script lane shows a padlock and a pipeline" | text="Recap: scripts by default, Java by exception, governance for both" | motion="Mark picture-in-picture; lanes rebuild" | beats=4.3;8.7;13;17.3;21.7 | family=drawn]]
**MARK:** So. Scripts by default, Java by written exception. Java 25 makes every class a recurring rebuild. Most "slow script" stories are loops, list initialise events or slow SQL. Governance, not language, makes production safe. And convert one class at a time, never both, never neither. If you do one thing this week, run the class inventory query from the article and count what you own.
[[T02 presenter | id=S42 | slot=[MARK ON SCREEN] | layout=full frame, Mark at desk | text="Next: what upgrades really break" | motion="push-in; next card slides in" | beats=1.0;2.5 | family=drawn]]
Next time: the upgrade itself. It rarely breaks the product. It breaks what you added, and often silently. The full article, with both versions of the code, is on our website.
[[EC end_card | id=S43 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="The Upgrade Didn't Break Maximo. It Broke What You Added: Customisations From Maximo 7.6.1.x to Maximo Application Suite 9.2" | disclaimer="General information only. Code is illustrative. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in; music rises"]]
**NARRATION:** Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S10:
    code: |
      public class CustFldWOPriority extends MboValueAdapter {
        public CustFldWOPriority(MboValue mbv) { super(mbv); }
        @Override
        public void action() throws MXException, RemoteException {
          super.action();
          MboRemote wo = getMboValue().getMbo();
          boolean p1 = !getMboValue().isNull() && getMboValue().getInt() == 1;
          wo.setFieldFlag("FAILURECODE", MboConstants.REQUIRED, p1);
        }
      }
      // + imports, logging, metadata registration, build, archive
  S11:
    code: |
      # Attribute launch point: WORKORDER.WOPRIORITY, event: Run action (Jython)
      from psdi.mbo import MboConstants
      p1 = (not mbo.isNull("WOPRIORITY")) and mbo.getInt("WOPRIORITY") == 1
      mbo.setFieldFlag("FAILURECODE", MboConstants.REQUIRED, p1)
  S12:
    groups: ["Lines of code", "Deploy steps", "Minutes to live"]
    series:
      - {name: "Java", values: [41, 5, 90]}
      - {name: "Script", values: [6, 2, 1]}
  S16:
    bands: ["to Feb 2025: Java 11 (Java 8 compatibility mode)", "Mar 2025 - Mar 2026: Java 17", "Apr 2026 onwards: Java 25 only"]
  S24:
    groups: ["List tab load (s)", "SQL calls"]
    series:
      - {name: "Before", values: [7.8, 1500]}
      - {name: "After", values: [0.9, 3]}
  S27:
    columns: ["Points to script", "Points to Java"]
    rows:
      - ["Launch point exists for the event?", "yes", "no"]
      - ["Runs a few thousand times an hour or less?", "yes", "much more, in tight loops"]
      - ["Needs a heavy third-party library?", "no", "yes"]
      - ["Overrides deep framework behaviour?", "no", "yes"]
      - ["Changes often?", "yes", "rarely"]
  S33:
    columns: ["ID", "Requirement", "Type", "Objects", "Events", "Owner", "Test case"]
    rows:
      - ["CUST-WO-007", "P1 needs failure code", "Script", "WORKORDER.WOPRIORITY", "Run action", "Systems team", "TC-WO-007"]
  S34c:
    columns: ["Java override", "Script launch point and event"]
    rows:
      - ["MBO appValidate()", "Object: Validate application"]
      - ["MBO save()", "Object: Save (before / after / after commit)"]
      - ["Field validate()", "Attribute: Validate"]
      - ["Field action()", "Attribute: Run action"]
      - ["Cron cronAction()", "Script cron task with SCRIPTNAME parameter"]
  S34b:
    code: |
      SELECT 'OBJECT' kind, objectname, classname FROM maxobjectcfg
       WHERE classname NOT LIKE 'psdi.%' AND classname NOT LIKE 'com.ibm.%'
      UNION ALL
      SELECT 'FIELD', objectname || '.' || attributename, classname FROM maxattributecfg
       WHERE classname IS NOT NULL AND classname NOT LIKE 'psdi.%' AND classname NOT LIKE 'com.ibm.%'
      UNION ALL
      SELECT 'CRON', crontaskname, classname FROM crontaskdef
       WHERE classname NOT LIKE 'psdi.%' AND classname NOT LIKE 'com.ibm.%'
      UNION ALL
      SELECT 'ACTION', action, value FROM action
       WHERE type = 'CUSTOM' AND value NOT LIKE 'psdi.%' AND value NOT LIKE 'com.ibm.%';
  S39:
    steps: [["Custom classes", 40], ["Retired", -11], ["Converted to scripts", -22], ["Replaced by configuration", -3], ["Kept in Java", 4]]
```
