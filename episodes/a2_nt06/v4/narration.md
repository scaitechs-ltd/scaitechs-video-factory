# The Upgrade Didn't Break Maximo. It Broke What You Added: Customisations From Maximo 7.6.1.x to Maximo Application Suite 9.2: narration

Presenter: Mark (AI-generated presenter; the AI-disclosure line follows the hook). Read at about 150 words a minute.
Spoken words: 1818. Estimated runtime with chapter wipes, holds and the 20-second end card: 12:39.
Generated from scenecues.md (single source of truth: the narration there is word for word the same). Speaker labels: MARK = on camera or picture-in-picture; NARRATION = Mark's voice-over; CHALLENGER = viewer-question voice (placeholder name).
Written house style (DB2, ORACLE, SQL SERVER) is spoken through the engine's SSML substitutions.

## Part 1 (445 words, about 3.0 min)

### 0. Hook

**NARRATION:** For six weeks after the upgrade, emergency jobs could be saved without a contact number. The rule that stopped it was still in the register. Its class just wasn't in the new deployment. Two hundred and twelve records later, a supervisor asked why. No error. No alarm. That's how customisations fail.

### 0B. Roadmap

**MARK:** I'm Mark, an AI-generated presenter. An upgrade rarely breaks the product. It breaks what you added, and usually quietly. Here's the route: what counts as a customisation, why this upgrade is different, how to build the inventory in a day, how to sort it, what to do with each type, how the customisation archive works, how to make silent failures loud, and how to make the next update boring.

### 1. What counts

**NARRATION:** Ask a team what they've customised and you'll hear "a few Java classes". That's the tip. Below the waterline sit database configuration, the extra fields and objects; automation scripts; application screens changed in Application Designer; SQL stored in queries, relationships and conditions; integrations; reports; cron tasks; escalations; workflows; security groups and data restrictions; system properties; and add-ons. Twelve kinds. They all belong in one register. In a typical estate that has run Maximo for ten years, the Java tip is a few dozen classes. The part below the water is hundreds of items, and most of the upgrade risk is down there. And here's the uncomfortable part: configured isn't the same as safe. A screen built in Application Designer or a relationship with hand-written SQL is as much yours as any Java class. The vendor didn't write it, so the vendor's upgrade won't test it.

### 2. Why 9.2 is different

**NARRATION:** Going from Maximo 7.6.1 to Maximo Application Suite 9.2 isn't a fix pack. Five things move at once. Deployment: Java and file changes now travel in a customisation archive that the operator builds into images. Java: from the April twenty twenty-six feature release, Manage runs on Java 25 only, so every class is recompiled and retested. Identity: users and groups are administered at suite level, and practitioners report that 9.2 removed some user-management APIs and the old user sync. Any custom code that created users needs a fresh look. And the product itself: ten years of releases may now do what your customisation did. One more surprise: add-ons that aren't available for the new release must be deactivated before the upgrade can proceed. Find them in discovery, not on rehearsal night. The same goes for the Integrity Checker: run it in report mode on a copy of production now, and keep running it until it's clean, along with zero pending database configuration changes. Practitioners who skip this meet the same errors later, inside the upgrade, at three in the morning.

## Part 2 (388 words, about 2.6 min)

### 3. Inventory in a day

**NARRATION:** The good news: most of the inventory is in the database already. Custom classes are registered in the object, attribute, cron task and action metadata. Scripts and their launch points are in their own tables. Custom fields are flagged as user-defined. Active cron tasks, escalations and workflow processes each have a table. Changed system properties can be compared with their defaults. In a synthetic estate, one afternoon of read-only queries produced this: thirty-eight classes, seventy-four scripts, two hundred and eleven custom fields, nineteen changed screens, and dozens of cron tasks, escalations, workflows, integrations and reports. Then compare with what's actually on disk. Class files in the custom folders that nothing registers, and registrations pointing at classes that don't exist, are both common. So are JSP pages, XML property files and third-party JARs someone dropped in years ago. None of those show up in a metadata query. The reliable method is a file comparison: lay a clean installation of the same release and fix pack beside your deployed one, and list every file that differs or exists only on your side. Each difference goes into the register with an owner. A file with no owner is a risk with no one to fix it.

### 4. Sort it

**NARRATION:** Every item gets one of four verdicts. Retire it, because nobody uses it or the business changed. Replace it, because the product or plain configuration now does the same job. Convert it, for example a Java class to an automation script. Or keep it, and give it a test.

**CHALLENGER:** How do I prove nobody uses something, before I retire it?

**MARK:** With evidence, not memory. Cron tasks record when they last ran. Reports have a usage log. For scripts and classes, switch on their logger for thirty days and count the hits. Anything with zero hits and no owner goes on the retire list, and the business owner signs it.

**NARRATION:** In our synthetic estate, two hundred and thirty items became sixty-one to retire, twenty-seven to replace, forty-eight to convert, and ninety-four to keep. Over a third of the upgrade testing disappeared before anyone wrote a test. And "replace" deserves a second look in every review: a custom field class that defaulted values, a script that hid fields by status, a report that only filtered a list. Plain configuration often does those today, with nothing to rebuild.

## Part 3 (392 words, about 2.6 min)

### 5. Type by type

**NARRATION:** Java classes: recompile for Java 25 and package in the archive, or convert. Scripts: they move with the database, so the risk is behaviour, not deployment. Test them, especially any that call Java libraries directly. Screens: the upgrade merges product screen changes with yours. Compare the result with the product screen and re-apply anything lost. Integrations get a new front door. External systems that logged in with a Maximo user and password now authenticate with API keys, and endpoints move. Every interface needs a connection test and a message replay. Reports: Manage ships a newer BIRT engine, so open and run every report you're keeping. And smaller items people forget: customised email templates and communication templates. Partner upgrade notes for 9.2 say some customised templates must be re-applied by hand, so list them and check each one. Stored SQL: if the database engine is unchanged, most of it runs, but test the queries your users run every day. Then the processes that run by themselves. Workflows: walk every path, including rejections and timeouts, not just the happy one. Escalations: check that the conditions select the same records and the actions still fire. Cron tasks: confirm they run as the right user and on schedule in the new platform. And security groups with conditions: prove they still restrict what they used to.

### 6. The customisation archive

**NARRATION:** The archive is a zip that mirrors the Maximo folder structure: your classes where the business object classes live, property files, database scripts, and any extra files. You reference it in the Manage configuration, and the operator builds it into the images. The archive must sit somewhere the cluster can reach at build time, with access controlled like any other release artefact. If the build can't fetch it, the update stops. Four rules. Build it from version control by a script, never by hand. Give every build a version number. Promote the same archive through development, test and production, so what you tested is what goes live. And rebuild it for Java 25.

**CHALLENGER:** Our old classes still work. Why rebuild everything from source?

**MARK:** Because "still works" on Java 8 isn't evidence on Java 25. IBM's guidance is to recompile. And if you can't rebuild a class from source because the source is lost, that's your answer: that class is a risk you can't fix, so convert it or retire it now.

## Part 4 (378 words, about 2.5 min)

### 7. Make it loud

**NARRATION:** Back to the opening story. Every customisation needs an alarm. At the base, one negative test per customisation. Not "can I save a valid job", but "is an invalid job refused". That's the test that would have caught our missing class on day one. Write it in plain words first, then automate it: given an emergency job with no phone number, when I save, then I see the message and nothing is saved. Above it, end-to-end business scenarios. Then integration replay: real messages from production, replayed into the upgraded system. At the top, reconciliation of business totals. Then add canaries. After every deployment, an automated test creates a record that should be refused, and a query checks that it was. If the canary got through, the deployment failed, whatever the logs say. And test as real users from each security group. Administrators skip half the conditions your customisations depend on. Finally, make the logs loud too: send the server logs to a monitoring tool and raise an alert on the handful of error codes that mean a custom class or script failed to load. A missing class should page someone within minutes, not be found by a supervisor in six weeks.

### 8. After Go-Live

**NARRATION:** Here's the real prize. The suite gets updates far more often than Maximo 7.6 ever did. If each one needs a project, you'll never stop upgrading. So keep the register alive, rebuild the archive automatically, run the negative tests and canaries on every update, reconcile, release. When that loop takes days instead of months, you've won. And give the register one named owner. Every new customisation request passes through that owner, who asks the same question every time: can configuration do this instead? The technical lead owns the archive build. The test lead owns the regression pack. The business owner signs each release. Four names, written down. Then measure the loop with three numbers on every update: days from IBM's release to production, customisations that failed a test, and items that left the register because the product caught up. When the first number falls and the third rises, the estate is getting simpler. Report those three numbers to the sponsor every quarter, so the next budget conversation starts from evidence, not from fear of the last upgrade.

## Part 5 (215 words, about 1.4 min)

### 9. A worked example

**NARRATION:** A synthetic university estates team. Two weeks of inventory. Four weeks of usage evidence and verdicts. Eight weeks to convert, rebuild and write the negative tests. Two rehearsals. Go-Live in week nineteen. Thirty-eight classes became six. A hundred and forty-two negative tests and twelve canaries ran on every build. After Go-Live, zero silent failures, and their first suite update took eight days. What would they do differently? Start the thirty-day usage logging before the business case, not after it, because the retire list was the biggest saving in the whole project. And write the negative tests while the people who remember the rules are still on the team.

### 10. Close

**MARK:** So. Count all twelve kinds, not just Java. Inventory from the database, then from the disk. Sort with evidence: retire, replace, convert, keep. Rebuild the archive from source for Java 25. Give every customisation a negative test and the risky ones a canary. Then make updates boring, with one named owner for the register. Start this week with the inventory queries: one afternoon, read-only. Next time: moving from Maximo to a different product altogether, MRI Evolution. We're independent, and not affiliated with MRI Software or IBM. And the bad news first: workflows don't migrate. The inventory queries are in the article on our website.

**NARRATION:** Thanks for watching.
