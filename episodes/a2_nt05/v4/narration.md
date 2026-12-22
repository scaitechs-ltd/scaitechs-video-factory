# Java or Automation Scripts? Customising Maximo and Maximo Application Suite 9.2: narration

Presenter: Mark (AI-generated presenter; the AI-disclosure line follows the hook). Read at about 150 words a minute.
Spoken words: 1839. Estimated runtime with chapter wipes, holds and the 20-second end card: 12:46.
Generated from scenecues.md (single source of truth: the narration there is word for word the same). Speaker labels: MARK = on camera or picture-in-picture; NARRATION = Mark's voice-over; CHALLENGER = viewer-question voice (placeholder name).
Written house style (DB2, ORACLE, SQL SERVER) is spoken through the engine's SSML substitutions.

## Part 1 (340 words, about 2.3 min)

### 0. Hook

**NARRATION:** One business rule: priority one jobs need a failure code. Written in Java, it's about forty lines, a new customisation archive, an image rebuild and a rolling restart. Written as an automation script, it's six lines, live in under a minute. So why does anyone still write Java?

### 0B. Roadmap

**MARK:** I'm Mark, an AI-generated presenter. There are good reasons to keep some Java, and bad reasons people give for keeping all of it. In this video: how each model actually runs, the same rule written both ways, what Java 25 means for your classes, which performance worries are real, seven questions for a design review, how to make scripts as safe as Java, and how to convert old classes without a gap.

### 1. Two models

**NARRATION:** Model one: Java. You extend a Maximo class, a business object, a field, a cron task or an action, and register your class in the metadata so Maximo uses it instead of the standard one. In Maximo 7.6 you copied the classes and rebuilt the enterprise archive. In Maximo Application Suite you package them in a customisation archive, a zip that mirrors the Maximo folders, and the operator rebuilds the Manage images and rolls the pods. Every change to a class, however small, means a new archive version, a new deployment and a restart of the server bundles that carry it. Version the archives, and make sure the archive in production matches what's in version control. Drift between the two is the classic suite-era failure. Model two: automation scripts. The script lives in the database. A launch point says when it runs: on an object event like save, on an attribute event like validate, on an action, on an integration message, or as a custom condition. There are also scripts with no launch point at all, called from other scripts as a library, or exposed as small web endpoints. You write it in Python syntax or JavaScript, Maximo compiles and caches it, and activating it needs no restart. So one lives in your build pipeline, the other in your database.

## Part 2 (387 words, about 2.6 min)

### 2. Same rule, two ways

**NARRATION:** Here's the Java. A field class on work order priority, overriding the action method. When priority changes, it reads the value and sets the failure code field to required or not. Add imports, exception handling, logging, the metadata registration and the build files, and you're near forty lines before testing. Then compile it against the right Java version, package the archive, and wait for the rebuild. Now the script version. An attribute launch point on work order priority, on the run action event. Six lines: if priority is one, set the failure code required, otherwise not. Save, activate, test. No archive, no image, no restart. On one synthetic team's numbers, the Java change took ninety minutes from commit to production, and the script about one. Multiply that by the twenty small changes a busy system gets each quarter.

**CHALLENGER:** But a script edited in a browser, straight in production? That's terrifying.

**MARK:** It would be. That's why nobody should do it. Edit rights in production belong to a tiny group, and scripts arrive by package from version control, never by typing. We'll build that in the governance chapter.

### 3. Java 25

**NARRATION:** Now the clock that changed this debate. IBM's published timeline for Maximo Manage: Java 11 running in Java 8 compatibility mode up to February twenty twenty-five, Java 17 from March twenty twenty-five, and from the April twenty twenty-six feature release, Java 25 only, with no compatibility mode. IBM's guidance is clear: recompile Java customisations with Java 25, upgrade libraries that conflict, upgrade industry solutions and add-ons to their Java 25 builds, and test scripts, reports and web services. Every custom class you own becomes a rebuild and a retest. And every future runtime change will do the same again. Scripts aren't exempt: they run on the same Java, so library calls inside them must be tested too. But a script is retested; a class is rebuilt, repackaged, redeployed and retested. That's the real cost difference, and it recurs with every runtime change. One more warning for older estates: JavaScript scripts have been bitten before. When Maximo moved to Java 8, IBM warned that the JavaScript engine changed underneath, and some scripts behaved differently. So if your library is mostly old JavaScript, test those scripts first, and consider Python syntax for new work, which is what most of the community writes today.

## Part 3 (361 words, about 2.4 min)

### 4. Where Java still wins

**NARRATION:** Now let's be fair to Java, because there are honest reasons to keep it. One: there's no launch point for the behaviour you need, for example some user interface bean logic or framework methods with no script hook. Two: you're overriding deep framework behaviour, not adding a rule on top of it. Three: you need a heavy third-party library, say for document generation or specialised cryptography, which you'd rather compile against than call from a script. Four: very high-volume processing in tight loops, where every microsecond is multiplied by millions. Those four are real. Write the reason down next to the class. What isn't a reason: "we've always done it in Java", "our developers don't know Python", or "scripts aren't real code". Those are habits. And remember that in the suite, any library your Java needs also travels in the archive, and must itself be built for Java 25.

### 5. Speed: folklore and facts

**NARRATION:** "Scripts are slow." That's the classic argument, and it's only partly true. A script call has a small fixed cost, but Maximo caches compiled scripts, so it doesn't parse them every time. For record-level logic, a validation or a save check, that cost disappears next to the database round trips the logic makes. Where scripts do hurt: an initialise script on an object runs for every record loaded. On a list showing five hundred rows, a harmless lookup becomes fifteen hundred SQL calls. The same happens inside loops that fetch a related set on every pass: each call to get a related set inside the loop builds a new set and runs new SQL. Fetch it once, outside the loop, or use a single query that does the work as a set. Move the lookup to the event that needs it, reuse the set, and the list loads in under a second. And if logic is slow because of its SQL, rewriting it in Java changes nothing. Measure first: switch on the script logger and the SQL logger with a time threshold in a test system, and look where the time actually goes. Then turn the logging back down. A script left at debug in production costs more than the script itself.

## Part 4 (421 words, about 2.8 min)

### 6. Seven questions

**NARRATION:** In design reviews I ask seven questions. Is there a launch point for this event? If not, Java may be the only way in. How often does it run? A few thousand times an hour, each touching a handful of records, is fine for a script. Does it need a heavy third-party library? That points to Java. Does it override deep framework behaviour, not just add to it? Java. Will it change often? Script. Who will maintain it in three years? And will it survive the next runtime change cheaply? Take a real example: blocking the save of an emergency job without a contact phone number. There's a launch point, validate application on the work order. It runs on save only. No library. No framework override. It may change when the business changes its rules. Five answers point to script, none to Java. Decision made in two minutes, and written in the register. My rule: default to scripts, and make Java justify itself in writing.

**MARK:** And hybrids are fine. Keep a thin Java class where you truly need one, and put the business rule in a script it calls. Share common logic in library scripts instead of copying it. And before either, check whether plain configuration, a conditional expression or a domain, does the job with no code at all.

### 7. Governance

**NARRATION:** Here's how scripts become as safe as Java. The source of truth is version control, not the database. Every change is reviewed like code. Scripts move between environments as packages, through Migration Manager or your own promotion tooling. Nobody retypes a script in production. And in production, the Automation Scripts application belongs to a very small admin group. Add four house rules: a naming convention, so an inventory reads like a table of contents; one logger per script; agreed production log levels; and a regression test for every script, run on every upgrade and every runtime change. Then keep a customisation register: one row per customisation, with its requirement, type, objects, events, owner and test case. When the next upgrade comes, your assessment is a filter on a table, not an archaeology project. Start it today from the metadata: it takes one afternoon. And add three questions to every script review. Does it read only the records it needs? Does it log what it changes? Does it fail with a clear message for the user, instead of a stack trace? A script can run any SQL and call any class on the server, so those three questions are the guard rails.

## Part 5 (330 words, about 2.2 min)

### 8. Converting Java

**NARRATION:** Before converting anything, find every class that's registered. Custom object classes, field classes, cron task classes and custom actions are all recorded in Maximo's metadata. Anything whose package name isn't IBM's is yours. Compare that list with the class files actually in your custom folders, because orphans in both directions are common. Converting old Java is then mostly mapping. An object's validate becomes an object launch point on validate application. A save override becomes a save event. A field's validate and action become attribute launch points. A cron task becomes the script cron task with your script as a parameter.

**CHALLENGER:** So can't we convert the lot in one weekend?

**MARK:** Please don't. Convert one class at a time. Remove the Java registration and activate the script in the same release, so there's never a moment with both rules running, or with neither. Test behaviour, not syntax: reuse the business test cases.

**NARRATION:** A synthetic example. An invented utility arrives at its upgrade with forty custom classes and six people who remember them. Eleven are retired, because the product now does what they did. Twenty-two become scripts. Three become plain configuration. Four stay in Java, each with a written reason. Their Java 25 rebuild is now four classes, not forty, and the conversion ran over three monthly releases, eleven or twelve classes at a time, with no gap in behaviour that any user noticed.

### 9. Close

**MARK:** So. Scripts by default, Java by written exception. Java 25 makes every class a recurring rebuild. Most "slow script" stories are loops, list initialise events or slow SQL. Governance, not language, makes production safe. And convert one class at a time, never both, never neither. If you do one thing this week, run the class inventory query from the article and count what you own. Next time: the upgrade itself. It rarely breaks the product. It breaks what you added, and often silently. The full article, with both versions of the code, is on our website.

**NARRATION:** Thanks for watching.
