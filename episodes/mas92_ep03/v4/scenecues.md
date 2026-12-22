---
title: MAS92 What 9.2 Really Changes, scene cues v4 (rewrite 22 Dec 2026)
clearance: public
families: "addendum 22 Dec: every scene tagged family=drawn|photo|slide; photo scenes carry query and fallback"
engine: renderer/v3 (cues_v3_plan.py -> director.py -> gate_v3.py)
series_position: "after Moving BIRT and Cognos Reports to DB2"
next_title: "OpenShift for Maximo Administrators: Your Old Job, Translated"
---

# What Maximo Application Suite 9.2 Really Changes: Java 25, Identity and the Upgrade

**Series:** Moving to Maximo Application Suite 9.2. **Presenter:** Mark (AI-generated presenter, labelled on screen). **Challenger:** placeholder voice "Challenger" (no name, no face).
**Format:** long, 16:9 1920x1080, target 13:30 including the 20 s end card.
**Own look:** opening = a terminal compiling a custom Java class; the build turns red on "Java 25". Hero diagram = the upgrade ladder, rung by rung, with a "point of no return" marker at activation. Signature device = a key vault animation for the encryption keys. Motif: ladder rungs. No episode numbers on screen.
**Palette:** Maximo blue #1F5FBF, red #C62828 for one-way steps, amber #E0A100, green #2E7D32, navy #0B1726, off-white #F5F7FA. Fonts Inter / JetBrains Mono.
**Asset policy:** Pexels, Pixabay or Unsplash only; no logos, no recognisable people, no imitation product screens. Organisations synthetic, tagged "Synthetic example". Commands tagged "Illustrative: check the docs for your catalog".

---

## 0. Hook

### Part 1: Hook and what is new
[[T01 hook_burst | id=U01 | family=photo | text="BUILD FAILED: Java 25" | broll="Macro of code scrolling on a dark monitor, shallow focus, no readable brand" | kw="code scrolling monitor macro; programming screen dark" | src="Pexels video" | motion="terminal types 'javac CustomWOClass.java'; progress dots; red 'BUILD FAILED' slams in; '--release 25' highlights" | beats=0.5;1.5;2.5;3.5 | sfx=whoosh | query="code scrolling monitor macro" | fallback="drawn illustration: BUILD FAILED: Java 25 (engine plate, same caption)"]]
**MARK:** Your custom Maximo classes were compiled for Java 8. From the April 2026 release, Maximo Manage runs Java 25 only.
[[T02 presenter | id=U02 | family=drawn | slot=[MARK ON SCREEN] | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="The cluster takes an afternoon. Customisations take months." | motion="name card slides in; AI label top right; ladder rungs behind" | beats=0.5;4.6;8.7;12.8]]
I'm Mark, an AI-generated presenter. In this video: what Maximo Application Suite 9.2 really changes for a team coming from Maximo 7.6.1, and why the cluster takes an afternoon while the customisations take months.
[[TS title_slide | id=U03 | family=slide | text="What Maximo Application Suite 9.2 Really Changes" | series="Moving to Maximo Application Suite 9.2" | subtitle="Java 25, identity, and a one-way upgrade" | motion="title climbs a ladder of three rungs as it builds" | beats=0.6;1.6]]
Java 25, identity, and an upgrade step that only goes one way.
[[T14 timeline | id=U04 | family=slide | text="What you will get" | steps="What is new in 9.2; Supported routes; The upgrade ladder; The keys you must keep; Java 25 in practice; Identity and integrations; DB2 inside the upgrade; Rehearsing a one-way door" | motion="roadmap line draws; eight milestones pop as named" | beats=0.8;3.1;5.5;7.8;10.2;12.5;14.9;17.2]]
We cover what is genuinely new and which routes IBM supports, then the upgrade ladder rung by rung, and the two keys whose loss made every integration fail in one team's second rehearsal. After that: Java 25 in practice, identity, DB2 inside the upgrade, and how to rehearse a door that only opens one way.

---

## 1. What is new in 9.2

[[CW chapter_wipe | id=U05 | family=drawn | text="What is new in 9.2" | hold=0.5 | sfx=whoosh | motion="0.6 s ladder-rung wipe"]]
[[T15 challenger | id=U06 | family=drawn | who=[CHALLENGER] | text="Isn't 9.2 just another fix pack?" | motion="question card slides in from the right; words appear with the voice; music dips"]]
**[CHALLENGER]:** Isn't 9.2 just the next fix pack after 9.1?
[[T06 matrix | id=U07 | family=slide | text="9.2 compared with 9.0 and 9.1" | cols="9.0 / 9.1; 9.2" | rows="Manage Java runtime / Java 17 to Java 25 only; Users and groups / database only, no sync; User management APIs / three families removed; AI agents / native MCP server" | motion="grid builds row by row; the 9.2 column fills blue; 'removed' cells pulse red" | beats=1.0;4.3;7.7;11.0;14.4;17.7;21.1;24.4]]
**MARK:** No. IBM announced 9.2 in June 2026 as a major release. Four changes matter to an upgrade team. Maximo Manage runs Java 25 only. Users and groups now live only in the relational database. Three families of user management APIs that 9.1 deprecated are gone. And there is a native MCP server, so AI agents can call Maximo Manage as an integration client.
[[KT kinetic | id=U08 | family=drawn | text="Same data. New runtime. New identity." | motion="three short lines stack; 'same data' in blue, the other two in amber" | sfx=tick | beats=0.8;4.6;8.4;12.2;16.0;19.8;23.6]]
Your business data survives. The runtime, the identity model and the integration surface change underneath it. So does the commercial model: the suite is licensed in AppPoints rather than per user type, and the cheapest AppPoint plan usually comes from real login data, not from the old licence list. Treat licensing as its own workstream with its own owner, started early.
[[PH photo | id=U09 | family=photo | text="Match the platform first" | photo="Full-bleed: construction scaffolding against a building at dusk, geometric" | kw="scaffolding building dusk; construction frame geometry" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.5;8.2;11.9;15.6 | query="scaffolding building dusk" | fallback="drawn illustration: Match the platform first (engine plate, same caption)"]]
The platform moves too. Practitioners recommend OpenShift 4.18 or later for 9.2, upgraded and validated before the suite itself, and Microsoft's guidance prefers even-numbered releases for production, because those carry extended update support. Check IBM's compatibility reports for the exact combination.

---

## 2. Supported routes

[[CW chapter_wipe | id=U10 | family=drawn | text="Supported routes" | hold=0.5 | sfx=whoosh | motion="0.6 s ladder-rung wipe"]]
[[T05 migration_path | id=U11 | family=drawn | text="Where you can start from" | steps="Maximo 7.6.1.2 or 7.6.1.3; Maximo Application Suite 8.10 or 8.11; Maximo Application Suite 9.2" | motion="two lanes converge on 9.2; the suite lane climbs one version at a time; a third lane from 7.6.0 greys out with a 'bring to 7.6.1.x first' tag" | beats=1.0;4.5;7.9;11.4;14.8;18.3;21.7;25.2]]
From Maximo 7.6, the practical starting point is 7.6.1.2 or 7.6.1.3. Older 7.6.0 levels have been out of support for years, so bring them up to 7.6.1 first. Estates already on the suite at 8.10 or 8.11 cannot jump straight to 9.2: IBM's policy is one version at a time, so plan each step in between. Standard support for the 8 series ended in April 2026, so most of the world is converging on the same release you are.
[[PH photo | id=U11b | family=photo | text="One destination, several starting points" | photo="Full-bleed: several railway tracks converging into one at a junction, aerial" | kw="railway tracks converging aerial; rail junction from above" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.1;7.5;10.8 | query="railway tracks converging aerial" | fallback="drawn illustration: One destination, several starting points (engine plate, same caption)"]]
Whatever your starting point, check IBM's upgrade documentation for the exact source levels it accepts for your target catalog, and record the answer in the plan, with its date.
[[T04 architecture | id=U12 | family=drawn | text="Migration, not in-place" | motion="left: WebSphere servers on a 7.6.1 database; right: an empty OpenShift cluster with the suite; the database backup travels across; the old servers grey out with 'stop before activation'" | beats=1.0;4.2;7.5;10.7;14.0;17.2]]
From 7.6.1 the move is a migration, not an in-place upgrade. You build the suite on OpenShift, restore a copy of your 7.6.1 database, and let Maximo Manage upgrade that copy when it activates.
[[PH photo | id=U12p0 | family=photo | text="Same data, new runtime" | photo="Full-bleed real photo: server room blue lights close; no identifiable faces, no logos" | kw="server room blue lights close" | query="server room blue lights close" | fallback="drawn illustration: server lights" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left"]]
The old WebSphere servers stay where they are until you switch.
[[T15 challenger | id=U12b | family=drawn | who=[CHALLENGER] | text="Why not start clean on 9.2?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=0.8;4.8]]
**[CHALLENGER]:** Wouldn't it be cleaner to start a fresh 9.2 and just load our data?
[[KT kinetic | id=U12c | family=drawn | text="Reimplementing is a different project." | motion="two roads split: 'upgrade' and 'reimplement'; words punch in" | sfx=tick | beats=0.8;4.7;8.6;12.5;16.4]]
**MARK:** Sometimes, but it is a different project. A fresh implementation means redesigning configuration, workflows and security, then migrating data into it. The upgrade keeps twelve years of configuration that works. Choose deliberately, with discovery's evidence, and never drift into a half-reimplementation by accident.

---

## 3. The upgrade ladder

### Part 2: The ladder and the keys
[[CW chapter_wipe | id=U13 | family=drawn | text="The upgrade ladder" | hold=0.5 | sfx=whoosh | motion="0.6 s ladder-rung wipe"]]
[[PH photo | id=U14a | family=photo | text="Rung by rung, every rehearsal" | photo="Full-bleed real photo: ladder against a building wall at dusk; no identifiable faces, no logos" | kw="ladder against wall dusk" | query="ladder against wall dusk" | fallback="drawn illustration: a ladder with seven rungs" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;6.0]]
Now the order of work, the part every rehearsal repeats from the first rung to the last.
[[T05 migration_path | id=U14 | family=drawn | text="Rung by rung" | steps="OpenShift aligned; Operator catalog; Dependencies; Suite core; Restore 7.6.1 database; Activate Manage; Validate" | motion="vertical ladder: rungs light from the bottom as named; the 'Activate Manage' rung turns red with a 'point of no return' marker" | beats=1.0;3.4;5.9;8.3;10.7;13.2;15.6]]
Here is the ladder. Align OpenShift. Apply IBM's operator catalog for the release you chose. Install the dependencies: the licence service, MongoDB, and the database. Install the suite core. Restore your 7.6.1 database. Then activate Maximo Manage against it, and validate.
[[PH photo | id=U14b | family=photo | text="Prerequisites, gathered once" | photo="Full-bleed: neatly arranged tools on a workbench, top-down, even light" | kw="tools workbench top down; organised tools flat lay" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 105%; caption lower left; small labels fade in: entitlement key, pull secret, licence file, certificates" | beats=0.8;4.5;8.3;12.0;15.7;19.5;23.2 | query="tools workbench top down" | fallback="drawn illustration: Prerequisites, gathered once (engine plate, same caption)"]]
Each rung has prerequisites, so gather them once: the IBM entitlement key, the Red Hat pull secret, the licence file for the licence service, certificates for your domain, and a decision on whether MongoDB and DB2 run inside the cluster or as external services. Those decisions shape backup and recovery for years, so make them deliberately, not by accepting defaults.
[[T12 code | id=U15 | family=slide | text="The CLI does the climbing" | lang=shell | motion="terminal: 'mas install' starts; a pipeline of tasks lights one after another; elapsed timer runs to about 2h 30m" | beats=1.0;4.3;7.7;11.0 | label="Illustrative: check the docs for your catalog"]]
IBM's command-line tool runs the install as a pipeline inside the cluster, typically a couple of hours, and it can point Manage at an existing database instead of creating a new one.
[[T05 migration_path | id=U15b | family=drawn | text="Automatic approval, dated catalog" | steps="Operator approval: automatic; Dated catalog, pinned; Tested in every rehearsal; Promoted unchanged to production" | motion="a dated catalog card travels along four stops; the first stop shows a green 'Automatic' switch; the same date stays on the card to the end" | beats=1.0;5.0;9.0;13.0;17.0;21.0;25.0]]
Pin the catalog version, record it, and use the same one in every rehearsal. Leave operator approval on automatic, as IBM advises. Control change with a dated catalog instead: test it first, then promote the same one, unchanged, to production. Practitioners have reported individual catalog releases linked to failed upgrades, so read the release notes and community reports for your catalog before you adopt it.
[[T13 checklist | id=U16 | family=slide | text="Before you touch the activate button" | items="MAXVARS shows a version 7 database; No pending database configuration; Integrity Checker clean; Custom triggers listed and disabled where needed; 7.6.1 servers stopped" | motion="items tick; the last item shows a power icon switching off" | sfx=tick | beats=0.8;4.5;8.2;11.8;15.5;19.2]]
Before activation, check that the database reports itself as a version seven database, that no configuration changes are pending, and that the Integrity Checker is clean. List custom triggers, because some must be disabled during the upgrade.
[[PH photo | id=U16p0 | family=photo | text="A one-way door" | photo="Full-bleed real photo: heavy steel door corridor data centre; no identifiable faces, no logos" | kw="heavy steel door corridor data centre" | query="heavy steel door corridor data centre" | fallback="drawn illustration: steel door (engine plate, same caption)" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.4]]
And stop the 7.6.1 servers: once upgraded, that database cannot serve them again.
[[T07 comparison | id=U16b | family=slide | text="Validate like a user, not like an operator" | cols="Operator view; User view" | rows="All pods Running / I can log in and see my start centre; Operator status Ready / A work order saves and routes; No errors in the log / Cron tasks, reports and integrations ran" | motion="left column turns green quickly; right column ticks slowly, one row at a time" | beats=1.0;4.2;7.3;10.5;13.6;16.8]]
After activation, validate like a user, not like an operator. Green pods only prove the containers started. Log in as real roles, create and route a work order, let the cron tasks run, run the heaviest reports, and send one message through every integration.
[[KT kinetic | id=U17 | family=drawn | text="Activation is a one-way door." | motion="door icon swings shut with a clunk; words punch in" | sfx=tick]]
Activation upgrades the schema in place. It is a one-way door.

---

## 4. The keys you must keep

[[CW chapter_wipe | id=U18 | family=drawn | text="The keys you must keep" | hold=0.5 | sfx=whoosh | motion="0.6 s ladder-rung wipe"]]
[[T04 architecture | id=U19 | family=drawn | text="Two keys, every secret" | motion="key vault: two keys (crypto, cryptox) flow from the 7.6.1 side into an OpenShift secret; encrypted fields light up blue (endpoint passwords, SMTP, LDAP bind); a red branch shows 'keys lost -> reset' and the fields turn grey" | beats=1.0;3.9;6.9;9.8;12.8]]
Maximo encrypts stored secrets, such as endpoint passwords and mail server credentials, with two keys. Many 7.6.1 systems still use the default keys.
[[PH photo | id=U19p1 | family=photo | text="Plan like an engineer" | photo="Full-bleed real photo: engineering drawings desk; no identifiable faces, no logos" | kw="engineering drawings desk" | query="engineering drawings desk" | fallback="drawn illustration: blueprints on a desk" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left"]]
When Manage activates, it can generate new keys and re-encrypt everything.
[[T11 pitfall | id=U20 | family=drawn | text="Keys lost: every stored password gone" | fix="Fix: set both keys explicitly and store them before activation" | motion="reset script runs; endpoint and SMTP password fields blank one by one; card shakes; flips to the fix" | beats=0.8;4.2;7.6;11.0;14.4;17.8;21.2;24.6;28.0]]
If those keys are lost, there is a reset, but every encrypted value is lost with it. So set both keys explicitly in the workspace configuration before activation, store them in your vault, and use the same keys in every rehearsal and in production. The change tracker table in the database shows whether encryption settings were ever changed on your 7.6.1 system, so check it in discovery rather than assuming the defaults.
[[BR broll | id=U21 | family=photo | text="Synthetic example: the rehearsal that worked once" | broll="Bank vault door closing slowly, metallic, no branding" | kw="vault door closing; safe door metal slow" | src="Pexels video" | motion="slow push; 'Synthetic example' tag top left" | beats=0.8;4.7;8.5;12.4 | query="vault door closing" | fallback="drawn illustration: Synthetic example: the rehearsal that worked once (engine plate, same caption)"]]
In a synthetic example, a team rehearsed perfectly once, rebuilt the cluster for the second rehearsal, and found every outbound integration failing on authentication. The first activation had generated keys that nobody kept.

---

## 5. Java 25 in practice

### Part 3: Java 25, identity and DB2
[[CW chapter_wipe | id=U22 | family=drawn | text="Java 25 in practice" | hold=0.5 | sfx=whoosh | motion="0.6 s ladder-rung wipe"]]
[[T09 chart | id=U23 | family=drawn | text="The Java line for Maximo Manage" | motion="timeline bars: Java 8 compatibility mode to Feb 2025; Java 17 Mar 2025 to Mar 2026; Java 25 only from Apr 2026, with a red 'no compatibility mode' tag" | beats=1.0;4.6;8.1;11.7;15.2;18.8 | sfx=tick]]
IBM's statement is clear, and IBM has upgraded the Liberty runtime underneath Manage to match. Up to early 2025, Manage ran in Java 8 compatibility mode. From March 2025 to March 2026, Java 17. From the April 2026 feature release, Java 25 only, with no compatibility mode at all.
[[T13 checklist | id=U24 | family=slide | text="IBM's own action list" | items="Recompile Java customisations with Java 25; Upgrade conflicting JARs, such as ant.jar; Move add-ons and industry solutions to Java 25 builds; Test customisations, reports, scripts and web services" | motion="items tick one by one; a JAR icon swaps on item two" | sfx=tick | beats=0.8;4.7;8.6;12.5;16.4]]
IBM's own action list has four lines. Recompile Java customisations with Java 25. Upgrade conflicting libraries, and IBM names ant dot jar as one. Move add-ons and industry solutions to their Java 25 builds. And test customisations, reports, automation scripts and web services.
[[T07 comparison | id=U25 | family=slide | pip=Mark | text="What usually breaks" | cols="Compiles fine; Fails at run time" | rows="Your own business logic / Old third-party libraries; Simple field validations / Removed or restricted APIs; Most automation scripts / Script engines and reflection tricks" | motion="two columns build; failures column pulses amber; Mark PiP lower right" | beats=1.0;4.5;8.1;11.6;15.1;18.7;22.2;25.7;29.3;32.8]]
In practice your own business logic usually compiles. What fails is around it: an old third-party library, an API that was removed or locked down, a reflection trick that newer Java no longer allows. That is why the customisation archive must be rebuilt from source, not copied as compiled classes. Discovery already listed where custom classes hide: object and attribute class names, cron task definitions, and integration processing classes and handlers. Every one of them gets a Java 25 build and a test case.
[[KT kinetic | id=U26 | family=drawn | text="Rebuild from source. Every time." | motion="source folder flows into a fresh archive; old archive crosses out" | sfx=tick | beats=0.8;4.0;7.2]]
Rebuild the archive from source, and rebuild it again after every rehearsal fix, so production gets exactly what you tested.
[[KT kinetic | id=U26b | family=drawn | text="Test every script family." | motion="script icons in three colours (Jython, JavaScript, other) each get a test tick" | sfx=tick | beats=0.8;4.0;7.2;10.4;13.6;16.8]]
Automation scripts deserve their own test pass. They are not compiled into the archive, so nothing fails at build time. Group them by language and test each family on the target, especially older JavaScript scripts, where partners report script engine differences on newer Java.

---

## 6. Identity and integrations

[[CW chapter_wipe | id=U27 | family=drawn | text="Identity and integrations" | hold=0.5 | sfx=whoosh | motion="0.6 s ladder-rung wipe"]]
[[PH photo | id=U28h2 | family=photo | text="Night of the upgrade" | photo="Full-bleed real photo: data centre night corridor; no identifiable faces, no logos" | kw="data centre night corridor" | query="data centre night corridor" | fallback="drawn illustration: dark corridor with racks" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.0]]
In 9.2, user and group data live only in the relational database.
[[T04 architecture | id=U28 | family=drawn | text="Where users live now" | motion="before: users in MongoDB sync to the Manage database through a cron task; after: the sync arrow and cron task fade out; users and groups sit only in the relational database; three API tiles stamp 'removed'" | beats=1.0;4.6;8.3;11.9;15.6;19.2]]
The synchronisation from the suite core to Manage is removed, with its cron task and status page, except for the Real Estate and Facilities application. And the user creation, workspace assignment and role assignment API families are removed.
[[T11 pitfall | id=U29 | family=drawn | text="Provisioning script returns 404" | fix="Fix: list every caller of the user APIs in discovery" | motion="joiner-process script calls the old API; red 404; card flips to the fix with a list of callers" | beats=0.8;4.3;7.8;11.4;14.9;18.4]]
So any provisioning script or identity integration that called those APIs will fail after the upgrade. Find every caller in discovery, not on go-live day, and agree the replacement route, whether that is your identity provider's group synchronisation or a supported interface in IBM's documentation for your release.
[[PH photo | id=U30 | family=photo | text="AI agents are integration clients too" | photo="Full-bleed: abstract network of glowing nodes and lines on dark background" | kw="network nodes glowing abstract; connection lines dark" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.2;7.6;11.0;14.4 | query="network nodes glowing abstract" | fallback="drawn illustration: AI agents are integration clients too (engine plate, same caption)"]]
The new MCP server adds a surface rather than removing one. It lets AI agents call Maximo Manage with API keys, so treat agents like any other integration client: their own keys, least privilege, and a named owner.
[[KT kinetic | id=U30b | family=drawn | text="MAXAUTH out. API keys in." | motion="a Base64 header decodes into a visible password and crosses out; an API key tile slides in" | sfx=tick | beats=0.8;4.5;8.2;11.9;15.6]]
The same applies to every older integration. Basic and MAXAUTH authentication are not accepted in the suite, so partners that send a username and password in a header must move to API keys. Our integration series takes that apart in detail.

---

## 7. DB2 inside the upgrade

[[CW chapter_wipe | id=U31 | family=drawn | text="DB2 inside the upgrade" | hold=0.5 | sfx=whoosh | motion="0.6 s ladder-rung wipe"]]
[[T13 checklist | id=U32 | family=slide | text="DB2 decisions you can't take back" | items="Db2uInstance, not the deprecated Db2uCluster; Archive log storage sized, not left at default; Storage access mode chosen once; DB2 12 licence in place before upgrading" | motion="items tick; 'chosen once' item gets a padlock" | sfx=tick | beats=0.8;4.2;7.6;11.0;14.5;17.9;21.3;24.7;28.1;31.5;35.0;38.4;41.8;45.2]]
If the database runs inside the cluster, four decisions matter during the upgrade. Use the current Db2uInstance resource, not the deprecated Db2uCluster. Size the archive log storage instead of leaving the default. Choose storage access modes carefully, because some cannot change later. And if you move from DB2 eleven to twelve, partners report it needs a DB2 Warehouse licence and an upgrade flag, or it runs on a thirty-day trial. Verify that with IBM before you rely on it. MongoDB moves forward with the suite too. It holds less in 9.2, now that users have left it, but it is still a dependency with its own version, its own backup, and its own recovery plan.
[[T08 metric | id=U33 | family=drawn | text="Doclinks: 2 pods Pending" | motion="pod counter shows 3 replicas requested, 1 Running, 2 Pending; storage label 'ReadWriteOnce' flashes; switches to 'ReadWriteMany' and all three go green" | beats=0.8;4.3;7.9;11.4;15.0;18.6;22.1;25.6;29.2 | sfx=tick]]
Attached documents need shared storage. Every Manage pod must read the same files, so the volume must allow many writers. With single-writer storage, the first pod starts and the next two stay pending. After the volume is mounted, set the attached document path properties so Manage writes to it. The suite can also keep attachments in object storage, S3 for several releases and Azure Blob since Manage 9.1, which removes the shared volume from the design entirely.

---

## 8. Rehearsing a one-way door

### Part 4: Rehearsal and close
[[CW chapter_wipe | id=U34 | family=drawn | text="Rehearsing a one-way door" | hold=0.5 | sfx=whoosh | motion="0.6 s ladder-rung wipe"]]
[[T09 chart | id=U35 | family=drawn | text="Where the time goes (synthetic plan)" | motion="Gantt: 'cluster and suite' bar is short (2 weeks); 'customisations and Java 25' is long (4 months); 'integrations and identity' long (3 months); 'rehearsals' three diamonds" | beats=1.0;4.6;8.3;11.9;15.5;19.1;22.8;26.4 | illustrative=true | sfx=tick]]
Look at a realistic plan and the shape is always the same. The cluster and the suite take days to weeks. The customisations, Java 25 and the integrations take months.
[[PH photo | id=U35p3 | family=photo | text="Keys belong in a vault" | photo="Full-bleed real photo: safe deposit boxes; no identifiable faces, no logos" | kw="safe deposit boxes" | query="safe deposit boxes" | fallback="drawn illustration: row of safe deposit boxes" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.2;7.6;11.0;14.4]]
So staff the plan that way: one platform engineer can build the cluster, but the custom code, the integrations and the testing need the people who know the business, and they need them for most of the programme.
[[T15 challenger | id=U36 | family=drawn | who=[CHALLENGER] | text="If activation is one way, how do we practise it?" | motion="question card slides in from the left; words appear with the voice; music dips" | beats=0.8;4.0]]
**[CHALLENGER]:** If activation only goes one way, how do we ever practise it?
[[T03 pip | id=U37 | family=drawn | pip=Mark | main="three copies of the 7.6.1 database line up; each goes through the ladder; rehearsal timer shrinks each round; keys icon identical on all three" | text="Copies, not the original" | motion="Mark PiP lower right; copies pass the red rung one after another" | beats=1.0;4.5;8.1;11.6;15.2;18.7;22.2;25.8;29.3;32.9;36.4]]
**MARK:** On copies, and with a log of what went wrong. Practitioners report the same rehearsal failures again and again: activation run against the wrong database copy, a customisation archive that was not rebuilt after the last fix, an Integrity Checker report that was never clean, and custom triggers left enabled. So restore a fresh copy of production for each rehearsal, walk through the door, and throw the copy away. Three rehearsals: the first finds problems, the second proves fixes, the third proves timing. The original database is never touched until the real night.
[[T14 timeline | id=U37b | family=slide | text="The go-live night, from rehearsal three" | steps="Freeze; Final backup; Restore; Activate; Smoke tests; Business checks; Go or no-go" | motion="timeline draws with hour markers; each step shows the duration measured in rehearsal three; the go/no-go diamond glows" | beats=1.0;3.8;6.5;9.3;12.1;14.8;17.6]]
Time every rung in every rehearsal. By the third, you know how long the backup, the restore and the activation take on real data, and the go-live night becomes a timetable with a go or no-go point and a named decision maker, rather than a hope.
[[KT kinetic | id=U38 | family=drawn | text="Rollback is slow. Rehearse instead." | motion="rewind icon drags slowly; words punch in" | sfx=tick | beats=0.8;4.6;8.4]]
The operators do offer a failure rollback, but it restores the database and images slowly. A good rehearsal is faster than any rollback.

---

## 9. Close

[[CW chapter_wipe | id=U39 | family=drawn | text="Close" | hold=0.5 | sfx=whoosh | motion="0.6 s ladder-rung wipe"]]
[[BR broll | id=U40 | family=photo | text="Java 25. Identity. Keys." | broll="Slow aerial over a container port at dusk, stacked containers, no logos" | kw="container port aerial dusk; shipping containers drone" | src="Pexels video" | motion="slow drift; three takeaways type in" | beats=0.8;4.5;8.3;12.0 | query="container port aerial dusk" | fallback="drawn illustration: Java 25. Identity. Keys. (engine plate, same caption)"]]
Three things to keep. Java 25 is a deadline for every custom class, so rebuild from source. Identity now lives in the database, so find every caller of the removed user APIs.
[[T03 pip | id=U41 | family=drawn | pip=Mark | main="recap list builds; metro line returns with the next station 'OpenShift for Maximo administrators' pulsing" | text="Next: OpenShift for Maximo administrators" | motion="Mark PiP lower right; recap builds; next station pulses" | beats=1.0;4.3;7.6;10.9;14.2;17.5;20.8]]
**MARK:** And keep the two encryption keys before the first activation. The guide on scaitechs.com has the full ladder and checklists. Next: OpenShift for Maximo administrators, where your old WebSphere job gets translated, task by task.
[[EC end_card | id=U42 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="Next: OpenShift for Maximo Administrators: Your Old Job, Translated" | pointers="Playlist: Moving to Maximo Application Suite 9.2; guide on scaitechs.com" | disclaimer="General information only, not professional advice. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; next tile pulses" | beats=1.5;3.0]]
**MARK:** Thanks for watching. Examples were synthetic and I am AI-generated, so validate with IBM's documentation and your own tests.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  U04:
    milestones: ["What is new", "Routes", "Ladder", "Keys", "Java 25", "Identity", "DB2", "Rehearsal"]
  U07:
    columns: ["9.0 / 9.1", "9.2"]
    rows:
      - {row: "Manage Java runtime", "9.0 / 9.1": "Java 11 compatibility, then Java 17", "9.2": "Java 25 only (from Apr 2026 release)"}
      - {row: "Users and groups", "9.0 / 9.1": "MongoDB with sync to Manage", "9.2": "Relational database only; sync removed (except Real Estate and Facilities)"}
      - {row: "User management APIs", "9.0 / 9.1": "Deprecated in 9.1", "9.2": "User creation, workspace and role assignment removed"}
      - {row: "AI agents", "9.0 / 9.1": "-", "9.2": "Native MCP server"}
  U11:
    stages: ["Maximo 7.6.1.2 / 7.6.1.3", "Maximo Application Suite 8.10 / 8.11", "Maximo Application Suite 9.2"]
  U14:
    stages: ["OpenShift aligned", "Operator catalog", "Dependencies", "Suite core", "Restore 7.6.1 database", "Activate Manage", "Validate"]
    one_way: "Activate Manage"
  U15:
    code: |
      mas install --help          # pipeline runs inside the cluster
      # point Manage at an existing database: see the CLI 'EAM 7 to MAS 9' example
      oc get pipelineruns -n mas-<instance>-pipelines
  U15b:
    stages: ["Operator approval: automatic", "Dated catalog, pinned", "Tested in every rehearsal", "Promoted unchanged to production"]
  U23:
    bars:
      - {label: "Java 8 compatibility mode (Java 11)", from: "2023", to: "2025-02"}
      - {label: "Java 17", from: "2025-03", to: "2026-03"}
      - {label: "Java 25 only", from: "2026-04", to: "onwards"}
  U33:
    counters:
      - {label: "Manage pods requested", value: 3}
      - {label: "Running with ReadWriteOnce", value: 1}
      - {label: "Pending", value: 2}
  U35:
    illustrative: true
    tasks:
      - {task: "Cluster and suite", weeks: 2}
      - {task: "Customisations and Java 25", weeks: 16}
      - {task: "Integrations and identity", weeks: 12}
      - {task: "Rehearsals", milestones: 3}
```
