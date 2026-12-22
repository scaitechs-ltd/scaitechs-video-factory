---
title: MAS92 OpenShift for Maximo Administrators, scene cues v4 (rewrite 22 Dec 2026)
clearance: public
families: "addendum 22 Dec: every scene tagged family=drawn|photo|slide; photo scenes carry query and fallback"
engine: renderer/v3 (cues_v3_plan.py -> director.py -> gate_v3.py)
series_position: "after What Maximo Application Suite 9.2 Really Changes"
next_title: "Where Should Maximo Application Suite 9.2 Run?"
---

# OpenShift for Maximo Administrators: Your Old Job, Translated

**Series:** Moving to Maximo Application Suite 9.2. **Presenter:** Mark (AI-generated presenter, labelled on screen). **Challenger:** placeholder voice "Challenger" (no name, no face).
**Format:** long, 16:9 1920x1080, target 13:30 including the 20 s end card.
**Own look:** opening = a terminal where a property edited inside a pod reverts itself five minutes later (clock time-lapse). Hero diagram = a Rosetta-stone table that flips row by row from WebSphere terms to OpenShift terms. Signature device = a packet travelling seven hops to a work order. Motif: hexagon grid (containers). No episode numbers on screen.
**Palette:** Maximo blue #1F5FBF, OpenShift-neutral red accent #D0342C used sparingly for errors, amber #E0A100, green #2E7D32, navy #0B1726, off-white #F5F7FA. Fonts Inter / JetBrains Mono. No product logos.
**Asset policy:** Pexels, Pixabay or Unsplash only; no logos, no recognisable people, no imitation product screens (terminal panels are drawn by the engine). Organisations synthetic. Commands tagged "Illustrative: adapt names to your instance".

---

## 0. Hook

### Part 1: Hook and the translation
[[T01 hook_burst | id=K01 | family=photo | text="02:00 fixed. 02:05 gone." | broll="Time-lapse of a wall clock in a dim office, hands moving fast" | kw="clock time lapse office; wall clock fast motion" | src="Pexels video" | motion="terminal: 'oc rsh' into a pod, a property line edited, green 'saved'; clock spins five minutes; the pod restarts and the line is back to its old value; red flash" | beats=0.5;3.5;6.6;9.6 | sfx=whoosh | query="clock time lapse office" | fallback="drawn illustration: 02:00 fixed. 02:05 gone. (engine plate, same caption)"]]
**MARK:** At two in the morning, an administrator fixes a property inside a running pod. At five past two, the fix is gone, and nobody touched it.
[[T02 presenter | id=K02 | family=drawn | slot=[MARK ON SCREEN] | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="Your old job, translated" | motion="name card slides in; AI label top right; hexagon grid behind" | beats=0.5;4.3;8.2;12.0]]
I'm Mark, an AI-generated presenter. That reverted fix is the whole of OpenShift in one story, and this video translates your old Maximo administration job into the new world, task by task.
[[TS title_slide | id=K03 | family=slide | text="OpenShift for Maximo Administrators" | series="Moving to Maximo Application Suite 9.2" | subtitle="Your old job, translated" | motion="title tiles snap into a hexagon grid" | beats=0.6;1.6]]
OpenShift, for people who ran Maximo on WebSphere.
[[T14 timeline | id=K04 | family=slide | text="What you will get" | steps="Maximo is still Maximo; The translation table; Operators win; Seven hops to a work order; Reading pod states; Day-two tasks; Who does what" | motion="roadmap line draws; seven milestones pop as named" | beats=0.8;3.4;6.0;8.6;11.2;13.8;16.4]]
We start with what does not change, then translate the old vocabulary, explain why operators always win, follow one request through seven hops, learn to read pods the way you once read log files, and finish with day-two tasks and who does what.

---

## 1. Maximo is still Maximo

[[CW chapter_wipe | id=K05 | family=drawn | text="Maximo is still Maximo" | hold=0.5 | sfx=whoosh | motion="0.6 s hexagon wipe"]]
[[PH photo | id=K06 | family=photo | text="Same application, new building" | photo="Full-bleed: old warehouse converted into a modern office, wide shot, no people identifiable" | kw="converted warehouse office interior; industrial loft office" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.2;7.6;11.0;14.4 | query="converted warehouse office interior" | fallback="drawn illustration: Same application, new building (engine plate, same caption)"]]
Start with the reassuring part. Maximo Manage is still Maximo. The applications, the data model, workflow, escalations, automation scripts and the integration framework all work the way you know. What changed is the building the application lives in.
[[T04 architecture | id=K07 | family=drawn | text="From named servers to bundles" | motion="left: three named WebSphere JVMs (UI, cron, MIF); they dissolve into hexagons; right: four Manage bundles appear as pod groups: UI, cron, integration, report; replica counters on each" | beats=1.0;4.5;8.0;11.5;15.0;18.5;22.0;25.5;29.0;32.5;36.0]]
On WebSphere you had named servers: a UI cluster, a cron server, an integration server, maybe a reporting server. In the suite, the same split exists as server bundles: groups of identical pods, each with a role, each with a replica count. Same idea, different furniture. A UI bundle with three replicas is your old three-member UI cluster. A cron bundle with one replica is your old cron server. The integration bundle runs the queues and web services, and the report bundle takes the heavy BIRT work off the people entering data.
[[T08 metric | id=K08 | family=drawn | text="800+ pods with standard apps" | motion="pod counter climbs to 800; a breakdown ring splits it: suite core, Manage, dependencies, other apps" | beats=0.8;4.8;8.8;12.8 | sfx=tick]]
The scale is different, though. Microsoft notes that the suite with some standard applications deploys more than eight hundred pods. Nobody manages eight hundred things by hand.
[[PH photo | id=K08p0 | family=photo | text="Ops rooms changed shape" | photo="Full-bleed real photo: operations room monitors dim no faces; no identifiable faces, no logos" | kw="operations room monitors dim no faces" | query="operations room monitors dim no faces" | fallback="drawn illustration: ops room screens" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left"]]
That is why the next chapter matters.
[[T15 challenger | id=K09 | family=drawn | who=[CHALLENGER] | text="Eight hundred pods? I need to learn Kubernetes first?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=0.8;5.6]]
**[CHALLENGER]:** Eight hundred pods. Do I need to become a Kubernetes engineer before I can run Maximo?
[[KT kinetic | id=K10 | family=drawn | text="Ten concepts. Not a career change." | motion="ten small hexagons light one after another; words punch in" | sfx=tick | beats=0.8;4.4;8.0;11.6]]
**MARK:** No. You need about ten concepts and a handful of commands. The platform team owns the cluster. You own Maximo on top of it, and most of your job translates directly.
[[PH photo | id=K10b | family=photo | text="Storage: claimed, not mounted by hand" | photo="Full-bleed: rows of labelled storage lockers in a corridor, labels unreadable" | kw="storage lockers corridor; lockers row perspective" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left; two tags fade in: 'one writer', 'many writers'" | beats=0.8;4.6;8.4;12.2;16.0;19.8;23.6 | query="storage lockers corridor" | fallback="drawn illustration: Storage: claimed, not mounted by hand (engine plate, same caption)"]]
One of those concepts deserves a minute now: storage. Pods are disposable, so anything that must survive, such as attached documents or database files, lives on a persistent volume, requested through a claim. Each claim has an access mode. One writer at a time suits a database. Many writers suits attached documents, because every Manage pod must read the same files.

---

## 2. The translation table

[[CW chapter_wipe | id=K11 | family=drawn | text="The translation table" | hold=0.5 | sfx=whoosh | motion="0.6 s hexagon wipe"]]
[[T07 comparison | id=K12 | family=slide | pip=Mark | text="The Rosetta stone, part one" | cols="Maximo 7.6.1 on WebSphere; Maximo Application Suite 9.2 on OpenShift" | rows="WebSphere cell / OpenShift cluster and namespace; JVM / Pod; Cluster member / Replica; Restart a server / Rollout restart of a deployment" | motion="rows flip from left to right one at a time; Mark PiP lower right" | beats=1.0;4.7;8.4;12.2;15.9;19.6]]
Here is the translation, row by row. The WebSphere cell becomes an OpenShift cluster and a namespace. A JVM becomes a pod. A cluster member becomes a replica. And restarting a misbehaving server becomes a rollout restart of a deployment, which replaces pods one at a time, so users barely notice.
[[T06 matrix | id=K13 | family=slide | text="The Rosetta stone, part two" | cols="Old task; New task" | rows="Edit maximo.properties / Edit the workspace custom resource or its secret; Deploy a new EAR / Operator builds and rolls a new image; Read SystemOut.log / Read pod logs, or the central log store; Add a JVM for month-end / Raise the bundle's replica count" | motion="grid builds row by row; the new-task column fills blue" | beats=1.0;4.8;8.5;12.3;16.1;19.8;23.6]]
Editing maximo dot properties becomes editing the workspace custom resource, or the secret it points to. Deploying a new EAR file becomes the operator building and rolling out a new image when the customisation archive changes. Reading SystemOut dot log becomes reading pod logs, ideally from a central log store. And adding a JVM for month-end becomes raising a replica count.
[[KT kinetic | id=K13b | family=drawn | text="Secrets hold what properties held." | motion="a maximo.properties file splits into two icons: a padlocked secret and an open config map" | sfx=tick | beats=0.8;4.4;8.0;11.6;15.2]]
Passwords and keys that once sat in property files, or in WebSphere's own configuration, now live in secrets: encoded, access-controlled objects that pods read at start-up. Non-sensitive settings live in config maps. Neither should be edited inside a running pod.
[[T12 code_diff | id=K14 | family=slide | text="Old job, new command" | lang=shell | motion="left: 'stop server, start server' strikes through; right: 'oc rollout restart deployment/...' types in green; second pair: 'add JVM' to 'replicas: 3'" | beats=1.0;4.6;8.3;11.9;15.5;19.1;22.8;26.4;30.0 | label="Illustrative: adapt names to your instance"]]
In commands, it looks like this. One line restarts a bundle safely. One change in the workspace resource adds replicas. The new world has fewer commands than the old one, not more. The JDBC data source you once defined in the WebSphere console becomes database settings in the workspace, with the password in a secret. And the console itself becomes the OpenShift web console plus the command line, which is better for anything you want to repeat.

---

## 3. Operators win

### Part 2: Operators, the request path and pod states
[[CW chapter_wipe | id=K15 | family=drawn | text="Operators win" | hold=0.5 | sfx=whoosh | motion="0.6 s hexagon wipe"]]
[[T04 architecture | id=K16 | family=drawn | text="Desired state, actual state, reconcile" | motion="loop diagram: custom resource (desired) at the top, running pods (actual) at the bottom, the operator in between; an arrow loops: compare, differ, fix; a hand-edited pod turns red and is replaced" | beats=1.0;4.3;7.6;10.9;14.2;17.5;20.8]]
Now the reverted fix from the opening. An operator is software that keeps a component in the state its custom resource declares. It compares what you declared with what is running, and when they differ, it fixes the running side. Your hand edit inside the pod was a difference, so the operator removed it.
[[KT kinetic | id=K17 | family=drawn | text="Change the declaration, never the pod." | motion="pod icon with a red 'no edit' badge; a YAML document with a green pencil" | sfx=tick | beats=0.8;5.2]]
So the rule of the new world is short: change the declaration, never the pod.
[[BR broll | id=K17b | family=photo | text="Tell it what you want, not how" | broll="Thermostat dial being turned by a hand, close-up, warm home light" | kw="thermostat dial hand; turning thermostat close" | src="Pexels video" | motion="slow push; caption lower left" | beats=0.8;4.2;7.6;11.0;14.4;17.8;21.2 | query="thermostat dial hand" | fallback="drawn illustration: Tell it what you want, not how (engine plate, same caption)"]]
Think of a thermostat. You do not switch the boiler on and off yourself; you set the temperature, and the thermostat does the rest. Set the UI bundle to three replicas, and the operator creates the third pod, waits until it is ready, and keeps three running, even if a node fails in the night.
[[T12 code | id=K18 | family=slide | text="Where Manage settings live" | lang=yaml | motion="ManageWorkspace resource scrolls; three blocks highlight in turn: server bundles with replicas, podTemplates with resources, the property secret reference" | beats=1.0;4.3;7.6;11.0;14.3;17.6 | label="Illustrative: adapt names to your instance"]]
For Manage, the declaration is the ManageWorkspace resource. It lists the server bundles and their replica counts, the resources each pod requests, and references to secrets for properties and certificates. Since 9.0, pod templates take precedence over the older pass-through settings, so set pod resources there.
[[T11 pitfall | id=K19 | family=drawn | text="Change made in the console, lost on upgrade" | fix="Fix: keep the resource in Git and apply it from there" | motion="console edit saved; catalog upgrade rolls through; the edit disappears; card flips to the fix with a Git icon" | beats=0.8;4.9;9.1;13.2]]
Keep those resources in version control and apply them from there. A change made once in a web console and never recorded will be lost at the next upgrade, and nobody will know it existed.

---

## 4. Seven hops to a work order

[[CW chapter_wipe | id=K20 | family=drawn | text="Seven hops to a work order" | hold=0.5 | sfx=whoosh | motion="0.6 s hexagon wipe"]]
[[T05 migration_path | id=K21 | family=drawn | text="One request, seven hops" | steps="Browser; Corporate DNS and firewall; Cloud load balancer; OpenShift router; Service; Manage UI pod; Database" | motion="a glowing packet travels left to right, pausing at each hop as named; latency chips appear under each hop" | beats=1.0;4.7;8.3;12.0;15.7;19.4;23.0;26.7;30.4]]
Follow one request. A planner opens a work order. The browser resolves the name through corporate DNS and firewalls, reaches the cloud load balancer, then the OpenShift router, which matches the route. The router hands it to a service, the service picks one Manage UI pod, and the pod queries the database.
[[PH photo | id=K21p1 | family=photo | text="Containers, not servers" | photo="Full-bleed real photo: shipping containers port aerial; no identifiable faces, no logos" | kw="shipping containers port aerial" | query="shipping containers port aerial" | fallback="drawn illustration: stacked containers" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;5.2;9.6]]
Encryption is usually terminated at the router or passed through to the pod, and every certificate on that path has an expiry date somebody must own.
[[T09 chart | id=K22 | family=drawn | text="Where the slow second went (synthetic)" | motion="stacked horizontal bar of a 1.8 s request: browser 0.1, network 0.2, router 0.05, pod 0.4, database 1.05; the database segment pulses" | beats=1.0;4.4;7.7;11.1;14.4 | illustrative=true | sfx=tick]]
When users say Maximo is slow, those seven hops are your checklist. Measure each one before you blame any of them. In this synthetic trace, the pod is fine and most of the time sits in the database.
[[PH photo | id=K23 | family=photo | text="Sticky sessions still matter" | photo="Full-bleed: queue of people at airport check-in desks, backs to camera, blurred" | kw="airport check in queue blurred; queue desks backs" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.2;7.6;10.9;14.3;17.7;21.1;24.5;27.9;31.2;34.6;38.0 | query="airport check in queue blurred" | fallback="drawn illustration: Sticky sessions still matter (engine plate, same caption)"]]
One detail survives from WebSphere: sessions. A Maximo user session lives in one UI pod, so the router keeps a user on the same pod. When you restart a bundle, users on the replaced pod log in again, which is why rollout restarts belong in quiet hours, like server restarts did. The router only sends traffic to pods that report themselves ready. Health probes ask each pod regularly whether it is alive and ready, and a pod that stops answering is restarted for you. That is the cluster doing what your night-time monitoring scripts used to do.

---

## 5. Reading pod states

[[CW chapter_wipe | id=K24 | family=drawn | text="Reading pod states" | hold=0.5 | sfx=whoosh | motion="0.6 s hexagon wipe"]]
[[T06 matrix | id=K25 | family=slide | text="Pod states, read like a log" | cols="State; Usually means; First command" | rows="Pending / No room or no storage / describe the pod; CrashLoopBackOff / Starts, fails, retries / logs of the previous run; ImagePullBackOff / Cannot fetch the image / check the pull secret; OOMKilled / Memory limit too low / raise the limit in the template" | motion="grid builds; each state gets a colour chip; the 'first command' column types in" | beats=1.0;4.4;7.7;11.1;14.5;17.8;21.2]]
You used to read SystemOut to know whether a server was healthy. Now you read pod states. Pending usually means the scheduler found no room, or the storage could not be attached. CrashLoopBackOff means the container starts, fails and retries. ImagePullBackOff means it cannot fetch its image. And OOMKilled means it hit its memory limit.
[[PH photo | id=K25b | family=photo | text="Requests reserve. Limits cap." | photo="Full-bleed: parking lot from above with reserved bays marked, some empty, no plates visible" | kw="parking lot aerial reserved bays; car park from above" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.2;7.6;11.0;14.4;17.8;21.2 | query="parking lot aerial reserved bays" | fallback="drawn illustration: Requests reserve. Limits cap. (engine plate, same caption)"]]
Two numbers explain most of those states. A request is what the scheduler reserves for a pod on a node, like a reserved parking bay. A limit is the most the pod may use. IBM's performance guidance suggests keeping limit overcommit on a node below three hundred per cent, or pods start fighting at month-end.
[[T12 code | id=K26 | family=slide | text="Four commands you will use every week" | lang=shell | motion="four commands type in; output lines appear under each; the events output highlights a 'FailedMount' reason" | beats=1.0;4.2;7.3;10.5;13.6;16.8 | label="Illustrative: adapt names to your instance"]]
Four commands cover most days. List the pods and their states. Describe one pod to read its events, where the real reason usually sits. Read its logs, including the previous run after a crash. And list recent events in the namespace, sorted by time.
[[T11 pitfall | id=K27 | family=drawn | text="All green, nothing works" | fix="Fix: monitor user journeys, not only pod states" | motion="dashboard of green pods; a synthetic login probe fails in red; card flips to the fix" | beats=0.8;4.3;7.9;11.4;14.9;18.4;22.0;25.5;29.0;32.5;36.1;39.6]]
And remember the trap practitioners keep reporting: every pod green while users cannot log in, because an integration, a certificate or the identity provider is broken. Green pods mean containers started, nothing more. Add a probe that logs in and opens a work order every few minutes. In a synthetic example, a new UI pod stayed Pending for an hour after a node failure. Describe showed the reason in one line: its volume lived in one zone and the only free node was in another. The fix was storage that can follow the pod, decided in the design, not at night.

---

## 6. Day-two tasks

### Part 3: Day two, roles and close
[[CW chapter_wipe | id=K28 | family=drawn | text="Day-two tasks" | hold=0.5 | sfx=whoosh | motion="0.6 s hexagon wipe"]]
[[T13 checklist | id=K29 | family=slide | text="The new weekly routine" | items="Check operator and suite status; Review pod restarts and memory kills; Watch certificate expiry dates; Confirm backups ran and one restore was tested; Plan the next catalog update" | motion="items tick; certificate item shows a countdown chip '23 days'" | sfx=tick | beats=0.8;4.6;8.3;12.1;15.8;19.6]]
The weekly routine changes shape. Check the suite and operator status. Review pod restarts and memory kills, which are the new early warnings. Watch certificate expiry dates, because an expired certificate stops everything at once. Confirm that backups ran, and that someone tested a restore. And plan the next catalog update.
[[KT kinetic | id=K29b | family=drawn | text="Back up five things. Restore one." | motion="five icons (database, MongoDB, secrets, custom resources, volumes) drop into a backup box; one comes back out with a green tick" | sfx=tick | beats=0.8;4.5;8.2;11.8;15.5;19.2]]
Backups also change shape. A working restore needs the database, MongoDB, the secrets including the encryption keys, the custom resources that declare the suite, and the persistent volumes with attached documents. Back up all five, and prove the restore at least once a quarter, on a cluster you can break.
[[BR broll | id=K30 | family=photo | text="Updates arrive as a channel, not a project" | broll="Conveyor belt moving packages steadily in a warehouse, no logos" | kw="conveyor belt packages warehouse; parcel conveyor" | src="Pexels video" | motion="steady push; caption lower left" | beats=0.8;4.7;8.6;12.5;16.4 | query="conveyor belt packages warehouse" | fallback="drawn illustration: Updates arrive as a channel, not a project (engine plate, same caption)"]]
Updates are the biggest cultural change. On 7.6.1 a fix pack was a project every year or two. In the suite, IBM publishes catalog updates regularly, and staying current is a routine: test in a lower environment, read the release notes, then promote.
[[T09 chart | id=K31 | family=drawn | text="Monthly memory kills (synthetic)" | motion="column chart of OOMKilled events per week for the UI bundle: 0, 0, 1, 4, 9 at month-end; a limit raise marker; then back to 0" | beats=1.0;4.5;8.1;11.6;15.1;18.7;22.2;25.7;29.3;32.8 | illustrative=true | sfx=tick]]
Use the numbers. In this synthetic estate, memory kills on the UI bundle climbed towards month-end. The fix was not more pods; it was a realistic memory limit in the pod template, applied through the workspace resource, and the kills stopped. Treat the cron bundle differently from the UI bundle, too. More UI replicas serve more users. Cron tasks are scheduled work, so more cron replicas do not make a task run faster, and some tasks are meant to run in only one place.
[[KT kinetic | id=K32 | family=drawn | text="Logs leave the pod." | motion="log lines stream out of a pod into a central store icon" | sfx=tick | beats=0.8;4.6;8.5;12.3;16.2;20.0]]
And get logs out of the pods. A pod that restarts takes its local log with it, so a central log store is not a luxury. It is how you answer the question "what happened at ten past nine". Agree retention with security and audit, because Maximo logs can contain personal data.

---

## 7. Who does what

[[CW chapter_wipe | id=K33 | family=drawn | text="Who does what" | hold=0.5 | sfx=whoosh | motion="0.6 s hexagon wipe"]]
[[T06 matrix | id=K34 | family=slide | text="Three teams, one system" | cols="Platform team; Maximo administrator; DBA" | rows="Cluster upgrades and nodes / leads / informed / informed; Operator catalog and suite updates / consulted / leads / consulted; Workspace resources and bundles / consulted / leads / informed; Database backups and HADR / informed / informed / leads; Maximo configuration and users / informed / leads / informed" | motion="RACI grid builds; each row gets one 'leads' badge" | beats=1.0;4.4;7.7;11.1;14.5;17.9;21.2;24.6;28.0]]
Write down who does what before go-live. The platform team owns the cluster, its nodes and its upgrades. The Maximo administrator leads suite updates and owns the workspace resources and bundles. The DBA owns the database, its backups and its standby. Every row gets exactly one lead. And route changes through version control with an approval, so a replica change at month-end is as traceable as a change request used to be.
[[T15 challenger | id=K35 | family=drawn | who=[CHALLENGER] | text="Where do we even start with skills?" | motion="question card slides in from the left; words appear with the voice; music dips"]]
**[CHALLENGER]:** Our team has never touched containers. Where do we even start?
[[T03 pip | id=K36 | family=drawn | pip=Mark | main="three skill tiles fill one by one: containers and images, operators and custom resources, storage and persistent volume claims; a lab environment icon under them" | text="Three skills, one lab" | motion="Mark PiP lower right; tiles fill" | beats=1.0;4.7;8.4;12.2;15.9;19.6]]
**MARK:** With three skills and a lab. Containers and images. Operators and custom resources. And storage, meaning persistent volume claims and access modes. Give the team a non-production cluster they are allowed to break, and have them practise the four commands, a rollout restart and a replica change until it is boring.
[[PH photo | id=K36b | family=photo | text="Escalate with evidence" | photo="Full-bleed: hands typing on a laptop next to a phone and notebook, faces out of frame" | kw="hands laptop phone notebook; support call desk" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.2;7.7;11.1;14.6;18.0 | query="hands laptop phone notebook" | fallback="drawn illustration: Escalate with evidence (engine plate, same caption)"]]
Finally, agree how you escalate. Problems in the cluster go to the platform team and Red Hat. Problems in the suite go to IBM. Both will ask for evidence collected with their diagnostic tools, so practise collecting it before you need it at three in the morning.

---

## 8. Close

[[CW chapter_wipe | id=K37 | family=drawn | text="Close" | hold=0.5 | sfx=whoosh | motion="0.6 s hexagon wipe"]]
[[KT kinetic | id=K38 | family=drawn | text="Declare. Observe. Never hand-edit." | motion="three words punch in on three beats" | sfx=tick | beats=0.8;5.6]]
Three takeaways. Your Maximo job translates; it does not disappear. Change the declaration, never the pod.
[[T03 pip | id=K39 | family=drawn | pip=Mark | main="recap list builds; metro line returns with the next station 'Where it runs' pulsing; three platform tiles (self-managed, managed OpenShift, as a service) appear" | text="Next: where should it run?" | motion="Mark PiP lower right; recap builds; next station pulses" | beats=1.0;4.3;7.6;11.0;14.3;17.6;20.9;24.3;27.6]]
**MARK:** And read pods, logs and user journeys, not just green lights. The guide on scaitechs.com has the full translation table and command sheet. Next: where should Maximo Application Suite 9.2 run? Self-managed, a managed OpenShift service, or as a service, and why a managed OpenShift is not a managed Maximo.
[[EC end_card | id=K40 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="Next: Where Should Maximo Application Suite 9.2 Run?" | pointers="Playlist: Moving to Maximo Application Suite 9.2; guide on scaitechs.com" | disclaimer="General information only, not professional advice. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; next tile pulses" | beats=1.5;3.0]]
**MARK:** Thanks for watching. The examples were synthetic and I am AI-generated, so validate with the vendor's documentation and your own tests.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  K04:
    milestones: ["Still Maximo", "Translation", "Operators", "Seven hops", "Pod states", "Day two", "Who does what"]
  K08:
    counters:
      - {label: "Pods, suite with standard apps", value: 800}
  K12:
    columns: ["Maximo 7.6.1 on WebSphere", "Maximo Application Suite 9.2 on OpenShift"]
    rows: [["WebSphere cell", "Cluster and namespace"], ["JVM", "Pod"], ["Cluster member", "Replica"], ["Restart a server", "Rollout restart"]]
  K14:
    before: "stopServer.sh MXUI1 ; startServer.sh MXUI1"
    after: "oc rollout restart deployment/<instance>-<workspace>-ui -n mas-<instance>-manage"
  K18:
    code: |
      apiVersion: apps.mas.ibm.com/v1
      kind: ManageWorkspace
      spec:
        settings:
          deployment:
            serverBundles:
              - name: ui
                bundleType: ui
                replica: 3
              - name: cron
                bundleType: cron
                replica: 1
        podTemplates: [...]   # resources per bundle; takes precedence since 9.0
  K21:
    stages: ["Browser", "Corporate DNS and firewall", "Cloud load balancer", "OpenShift router", "Service", "Manage UI pod", "Database"]
  K22:
    illustrative: true
    segments: {browser: 0.1, network: 0.2, router: 0.05, pod: 0.4, database: 1.05}
  K25:
    columns: ["State", "Usually means", "First command"]
    rows:
      - ["Pending", "No capacity, or storage not attachable", "oc describe pod <name>"]
      - ["CrashLoopBackOff", "Starts, fails, retries", "oc logs <name> --previous"]
      - ["ImagePullBackOff", "Cannot fetch image", "check pull secret / registry"]
      - ["OOMKilled", "Memory limit too low", "raise limit in podTemplates"]
  K26:
    code: |
      oc get pods -n mas-<instance>-manage
      oc describe pod <pod> -n mas-<instance>-manage
      oc logs <pod> -n mas-<instance>-manage --previous
      oc get events -n mas-<instance>-manage --sort-by=.lastTimestamp
  K31:
    illustrative: true
    weeks: ["W1", "W2", "W3", "W4 (month-end)", "W5", "W6"]
    oomkilled: [0, 0, 1, 9, 0, 0]
  K34:
    columns: ["Platform team", "Maximo administrator", "DBA"]
    rows:
      - ["Cluster upgrades and nodes", "Leads", "Informed", "Informed"]
      - ["Operator catalog and suite updates", "Consulted", "Leads", "Consulted"]
      - ["Workspace resources and bundles", "Consulted", "Leads", "Informed"]
      - ["Database backups and HADR", "Informed", "Informed", "Leads"]
      - ["Maximo configuration and users", "Informed", "Leads", "Informed"]
```
