---
title: MAS92 trailer, scene cues v4 (rewrite 22 Dec 2026)
clearance: public
families: "addendum 22 Dec: every scene tagged family=drawn|photo|slide; photo scenes carry query and fallback"
engine: renderer/v3 (cues_v3_plan.py -> director.py -> gate_v3.py)
series_order: "trailer -> Pre-Migration Discovery -> ORACLE to DB2 -> Reports -> What 9.2 Really Changes -> OpenShift for Maximo Administrators -> Where It Runs -> Database on Azure -> Database on AWS -> Sizing: Users to Nodes -> Sizing on AWS"
next_title: "Pre-Migration Discovery for Maximo 7.6.1.x"
---

# Maximo 7.6.1.x to Maximo Application Suite 9.2: The Route in Four Minutes

**Series:** Moving to Maximo Application Suite 9.2. **Presenter:** Mark (AI-generated presenter, labelled on screen). **Challenger:** placeholder voice "Challenger" (no name, no face).
**Format:** series trailer, 16:9 1920x1080, target 3:50 to 4:10 including the end card. Short-format rules apply to runtime; every other Visual Standard v3 minimum is met.
**Own look:** opening = a countdown clock that stops at 30 Sep 2025 and turns red; hero diagram = a metro map, one line, ten stations, lit in viewing order. No episode numbers anywhere: stations carry titles only.
**Palette:** Maximo blue #1F5FBF, ORACLE #C62828, slate #8A99AD, Azure outline #0078D4, AWS outline #FF9900 (outlines only, no logos), navy #0B1726, off-white #F5F7FA. Fonts Inter / JetBrains Mono.
**Asset policy:** photos and B-roll from Pexels, Pixabay or Unsplash only; no logos, no recognisable people, no real client sites; log every asset in assets/manifest.csv. All organisations are synthetic and tagged "Synthetic example".

---

## 0. Hook

### Part 1: Hook and the route
[[T01 hook_burst | id=A01 | family=photo | text="30 SEP 2025" | broll="Macro shot of a wall clock's second hand sweeping, cool light, shallow focus" | kw="clock second hand macro; wall clock close up" | src="Pexels video" | motion="countdown digits roll down and freeze on 30 SEP 2025; digits flash red; a 'BASE SUPPORT ENDED' stamp lands at 2.2 s" | beats=0.6;1.4;2.2;3.4 | sfx=whoosh | est="0:00-0:05" | query="clock second hand macro" | fallback="drawn illustration: 30 SEP 2025 (engine plate, same caption)"]]
**MARK:** Base support for Maximo 7.6.1 ended on 30 September 2025. Here is the way out, in four minutes.
[[T02 presenter | id=A02 | family=drawn | slot=[MARK ON SCREEN] | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="Written by an EAM architect, 16 years in the field" | motion="name card slides in; AI label top right; voice-reactive ring" | beats=0.5;6.0 | est="0:05-0:13"]]
I'm Mark, an AI-generated presenter, reading a route written by an asset management architect with sixteen years in the field.
[[TS title_slide | id=A03 | family=slide | text="The Route in Four Minutes" | series="Moving to Maximo Application Suite 9.2" | subtitle="Ten stops, one line" | motion="title slides in; a 4:00 chip starts counting down" | beats=0.6;1.4 | est="0:13-0:16"]]
Ten stops, one line.
[[T14 timeline | id=A04 | family=slide | text="Where you are, where you are going" | steps="Find it; Convert it; Rebuild it; Choose and size it" | motion="roadmap line draws left to right; four milestones pop as named; a 'you are here' pin sits on the far left" | beats=0.8;3.3;5.9;8.4 | est="0:16-0:26"]]
Four movements: find what you really have, convert it, rebuild the platform, then choose where it runs and how big it must be.

---

## 1. Why now

### Part 2: Why now
[[CW chapter_wipe | id=A05 | family=drawn | text="Why now" | hold=0.5 | sfx=whoosh | motion="0.5 s blue diagonal wipe" ]]
[[T09 chart | id=A06 | family=drawn | text="The clock behind every Maximo 7.6.1 estate" | motion="horizontal date strip from 2022 to 2027 draws; markers pop: last fix pack, end of base support, 9.2 available; a playhead slides to 'today'" | beats=0.8;1.8;2.8;4.0 | sfx=tick | est="0:26-0:38"]]
The dates are not in dispute. The last fix pack for 7.6.1 shipped in 2022. Base support ended in September 2025.
[[PH photo | id=A06p0 | family=photo | text="Real systems, real deadlines" | photo="Full-bleed real photo: maintenance engineer tablet plant room back view; no identifiable faces, no logos" | kw="maintenance engineer tablet plant room back view" | query="maintenance engineer tablet plant room back view" | fallback="drawn illustration: engineer silhouette with tablet in a plant room" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left"]]
Maximo Application Suite 9.2 arrived in June 2026.
[[KT kinetic | id=A07 | family=drawn | text="The paid bridge ended in September 2026." | motion="words punch in one by one; a bridge line draws under them and ends in mid-air" | sfx=tick | est="0:38-0:42"]]
Extended support was a paid bridge, not a destination, and IBM's one-year extension ended in September 2026.
[[T08 metric | id=A08 | family=drawn | text="Java 17 to Java 25" | motion="two counters: 'Java 17' greys out, 'Java 25' ticks up in blue; caption 'Maximo Manage, from the April 2026 release'" | beats=0.6;3.7;6.9;10.0 | sfx=tick | est="0:42-0:52"]]
And from the April 2026 release, Maximo Manage runs on Java 25 only, with no compatibility mode. Every custom Java class you own gets recompiled and retested.
[[PH photo | id=A09 | family=photo | text="The copy succeeds. The surprises don't." | photo="Full-bleed: empty office at night, one monitor glowing, nobody visible" | kw="empty office night monitor; late night desk screen" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%; caption lower left" | est="0:52-0:58" | query="empty office night monitor" | fallback="drawn illustration: The copy succeeds. The surprises don't. (engine plate, same caption)" | beats=0.8;4.4]]
The data copy almost never fails. What fails is everything built around it.
[[KT kinetic | id=A09b | family=drawn | text="12 years of small decisions" | motion="number 12 counts up, then the words stack beneath it" | sfx=tick | beats=0.8;4.4]]
Twelve years of small decisions, made by people who have since moved on.

---

## 2. Find it first

### Part 3: Find it, convert it
[[CW chapter_wipe | id=A10 | family=drawn | text="Find it first" | hold=0.5 | sfx=whoosh | motion="0.5 s blue diagonal wipe"]]
[[T05 migration_path | id=A11 | family=drawn | text="The metro line" | steps="Discovery; ORACLE to DB2; Reports" | motion="metro line draws; first three stations light in turn as named; a train token moves station to station" | beats=0.8;2.0;3.2 | est="0:58-1:06"]]
The first three stops find and convert what you already have.
[[BR broll | id=A12 | family=photo | text="Pre-Migration Discovery" | broll="Slow push past rows of archive boxes on shelves, warm light, no labels readable" | kw="archive boxes shelves; storage boxes warehouse slow" | src="Pexels video" | motion="push-in; station card 'Pre-Migration Discovery' slides in lower left" | est="1:06-1:12" | query="archive boxes shelves" | fallback="drawn illustration: Pre-Migration Discovery (engine plate, same caption)" | beats=0.8;5.2]]
Discovery comes first: a read-only look at everything twelve years of small decisions left behind.
[[T13 checklist | id=A13 | family=slide | text="Read-only, five weeks" | items="Database code; Stored SQL; Integrations; Reports that really run" | motion="padlock 'read-only' badge; items tick as spoken; progress ring fills" | sfx=tick | est="1:12-1:22" | beats=0.8;4.0;7.2]]
Database code nobody mentioned, ORACLE SQL saved inside Maximo, outside systems reading your tables, and which reports anyone still opens.
[[T12 code | id=A14 | family=slide | text="ORACLE SQL stored as data" | lang=sql | motion="editor types a saved query; NVL, SYSDATE and the plus-sign join glow amber one after another" | beats=1.0;4.9;8.8 | label="Illustrative" | est="1:22-1:31"]]
Then the database move. The trap is not the tables. It is the SQL that people saved as data, in queries, conditions and scripts.
[[T05 migration_path | id=A14b | family=drawn | text="One change at a time" | steps="Maximo 7.6.1 on ORACLE; Maximo 7.6.1 on DB2; Maximo Application Suite 9.2 on DB2" | motion="three isometric blocks; the database block morphs from red ORACLE to blue DB2 first, then the application block morphs to 9.2" | beats=0.8;4.0;7.2 | est="1:31-1:38"]]
When the evidence allows it, change one thing at a time: new database on the same release, then the upgrade.
[[T11 pitfall | id=A15 | family=drawn | text="Report ran. 140 technicians vanished." | fix="Fix: compare business totals, old and new" | motion="report card shows 900, counter drops to 760 with no error; card shakes and flips to the fix" | est="1:31-1:39" | beats=0.8;4.0]]
Then the reports. The dangerous ones are not the ones that fail.
[[PH photo | id=A15p1 | family=photo | text="The route starts here" | photo="Full-bleed real photo: empty road at dawn perspective; no identifiable faces, no logos" | kw="empty road at dawn perspective" | query="empty road at dawn perspective" | fallback="drawn illustration: a road drawn in perspective with a start pin" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left"]]
They are the ones that run, and quietly lose rows.
[[T15 challenger | id=A16 | family=drawn | who=[CHALLENGER] | text="Ten stops is a lot. Where do I start?" | motion="question card slides in from the right; words appear with the voice; music dips"]]
**[CHALLENGER]:** Ten stops is a lot. Where do I actually start?
[[KT kinetic | id=A17 | family=drawn | text="Start with discovery." | motion="words stack; the metro pin drops on the first station" | sfx=tick]]
**MARK:** With discovery. Everything else rests on what it finds.

---

## 3. Rebuild the platform

### Part 4: Rebuild, choose, size
[[CW chapter_wipe | id=A18 | family=drawn | text="Rebuild the platform" | hold=0.5 | sfx=whoosh | motion="0.5 s blue diagonal wipe"]]
[[PH photo | id=A18b | family=photo | text="What 9.2 really changes" | photo="Full-bleed: close-up of server front panels with blue status lights, slow rack focus" | kw="server lights close up; rack status lights blue" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 108%; caption lower left" | query="server lights close up" | fallback="drawn illustration: What 9.2 really changes (engine plate, same caption)"]]
Next, what 9.2 really changes.
[[T04 architecture | id=A19 | family=drawn | text="What 9.2 really changes" | motion="isometric stack builds: OpenShift base, operators ring, Maximo Manage pods, DB2 block; three red tags snap on: Java 25, identity in the database, activation is one way" | beats=0.8;3.3;5.9;8.4 | est="1:46-1:58"]]
Java 25. Users and groups that now live only in the database. And an upgrade step that, once run, cannot be run backwards.
[[T07 comparison | id=A20 | family=slide | pip=Mark | text="Your old job, translated" | cols="Maximo 7.6.1; Maximo Application Suite 9.2" | rows="Restart a server / Roll a deployment; Add a server / Raise a replica count; Edit a file on the box / Change the resource, never the pod" | motion="rows flip left to right one at a time; Mark PiP lower right" | beats=1.0;4.0;7.0;10.0 | est="1:58-2:08"]]
Then OpenShift, for people who ran WebSphere. The jobs stay the same. Restarting a server becomes rolling a deployment, and you change the declaration, never the pod.
[[PH photo | id=A21 | family=photo | text="A managed OpenShift is not a managed Maximo" | photo="Full-bleed: road junction from above at dusk, three exits, light trails" | kw="road junction aerial dusk; interchange light trails" | src="Pexels or Pixabay" | motion="slow drift; caption lower left" | est="2:08-2:14" | query="road junction aerial dusk" | fallback="drawn illustration: A managed OpenShift is not a managed Maximo (engine plate, same caption)" | beats=0.8;4.0]]
Then where it runs. A managed OpenShift is not a managed Maximo,
[[KT kinetic | id=A21b | family=drawn | text="Who gets the 3 a.m. call?" | motion="phone icon buzzes; words punch in; a responsibility line slides between 'cloud provider' and 'you'" | sfx=tick | beats=0.8;4.4]]
and that line decides who gets the call at three in the morning.

---

## 4. Choose and size

[[CW chapter_wipe | id=A22 | family=drawn | text="Choose and size" | hold=0.5 | sfx=whoosh | motion="0.5 s blue diagonal wipe"]]
[[PH photo | id=A22b | family=photo | text="Same engine, new home?" | photo="Full-bleed: aerial view of a data centre campus at dusk, no logos" | kw="data centre aerial dusk; server campus aerial" | src="Pexels or Pixabay" | motion="slow aerial drift; caption lower left" | query="data centre aerial dusk" | fallback="drawn illustration: Same engine, new home? (engine plate, same caption)"]]
Then the database, on Azure and on AWS.
[[T06 matrix | id=A23 | family=slide | text="Database: what is actually supported" | cols="Azure; AWS" | rows="SQL Managed Instance / RDS for SQL SERVER; Azure SQL Database / Aurora PostgreSQL; DB2 in cluster or on VMs / DB2 on EC2 or RDS for DB2" | motion="grid builds; red UNSUPPORTED stamps land on Azure SQL Database and Aurora; amber 'confirm with IBM in writing' tags on the managed rows" | beats=1.0;2.4;3.8 | est="2:14-2:26"]]
Azure SQL Database and Aurora look like natural fits. Neither is a supported home for Maximo Manage.
[[BR broll | id=A24 | family=photo | text="Sizing: every multiplication on screen" | broll="Hands on a calculator over printed tables, top-down, slow slide" | kw="calculator hands top down; desk calculation papers" | src="Pexels video" | motion="slide left; caption types in" | est="2:26-2:31" | query="calculator hands top down" | fallback="drawn illustration: Sizing: every multiplication on screen (engine plate, same caption)" | beats=0.8;5.0;9.2]]
And finally sizing. Most sizing mistakes are made in the first fortnight, by copying the old server list. We put every multiplication on screen instead.
[[T09 chart | id=A25 | family=drawn | text="From users to nodes" | motion="waterfall chart: named users, peak concurrent, Manage pods, cores, worker nodes; each bar drops from the previous; a zone-loss bar adds headroom in amber" | beats=0.8;1.6;2.4;3.2;4.0 | illustrative=true | sfx=tick | est="2:31-2:43"]]
Licences tell you what was bought. Peak concurrent users tell you what is needed.
[[PH photo | id=A25p2 | family=photo | text="Operations never stop" | photo="Full-bleed real photo: control room monitors night no faces; no identifiable faces, no logos" | kw="control room monitors night no faces" | query="control room monitors night no faces" | fallback="drawn illustration: control room desks with glowing screens" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left"]]
From there to pods and nodes,
[[KT kinetic | id=A25b | family=drawn | text="Size for losing a zone." | motion="three zone columns; one greys out; pods hop to the other two; words stack" | sfx=tick | beats=0.8;4.0]]
and enough spare capacity to lose a whole zone without anyone noticing.
[[T15 challenger | id=A26 | family=drawn | who=[CHALLENGER] | text="Upgrade now, fix the database later?" | motion="question card slides in from the left; words appear with the voice; music dips"]]
**[CHALLENGER]:** Can't we just upgrade now and move the database later?
[[PH photo | id=A26b | family=photo | text="Two orders, both legitimate" | photo="Full-bleed real photo: fork in a forest path from above; no identifiable faces, no logos" | kw="forest path fork aerial" | query="forest path fork aerial" | fallback="drawn illustration: a path splitting in two" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left"]]
**MARK:** You can. Both orders are legitimate.
[[T03 pip | id=A27 | family=drawn | pip=Mark | main="two route options draw side by side: 'DB2 first, then upgrade' and 'upgrade on ORACLE, DB2 later'; discovery evidence cards drop onto the winning route" | text="The evidence picks the order" | motion="Mark PiP lower right; routes draw; evidence cards drop" | beats=1.0;2.5;4.0 | est="2:47-2:58"]]
The upgrade keeps your database engine either way, so the real question is which order your own evidence supports.
[[PH photo | id=A27p0 | family=photo | text="One route, every stop" | photo="Full-bleed real photo: railway tracks junction aerial; no identifiable faces, no logos" | kw="railway tracks junction aerial" | query="railway tracks junction aerial" | fallback="drawn illustration: railway junction (engine plate, same caption)" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;5.2;9.6]]
And that is exactly what discovery answers.

---

## 5. Close

### Part 5: Close
[[CW chapter_wipe | id=A28 | family=drawn | text="Close" | hold=0.5 | sfx=whoosh | motion="0.5 s blue diagonal wipe"]]
[[KT kinetic | id=A29 | family=drawn | text="Find. Convert. Rebuild. Size." | motion="four words punch in, one per beat, each lighting a section of the metro line" | sfx=tick]]
Find it. Convert it. Rebuild it. Size it.
[[T03 pip | id=A30 | family=drawn | pip=Mark | main="recap: the full metro line lights station by station in viewing order; the first station pulses 'Start here'" | text="Every stop has a full guide on scaitechs.com" | motion="Mark PiP lower right; recap list builds one line per beat (Find, Convert, Rebuild, Choose, Size); website card slides in; 'Start here' pin pulses on discovery" | beats=1.0;4.0;6.9;9.9;12.9;15.8;18.8 | est="3:04-3:18"]]
**MARK:** Every stop has its own video and a full written guide, with the SQL, the checklists and the worked examples. Watch them in order, because each one assumes the one before. Start with discovery. It is the cheapest month of the whole programme.
[[EC end_card | id=A31 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="Next: Pre-Migration Discovery for Maximo 7.6.1.x" | pointers="Playlist: Moving to Maximo Application Suite 9.2; guides on scaitechs.com" | disclaimer="General information only, not professional advice. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; next-episode tile pulses; music rises after the last word" | beats=1.5;3.0]]
**MARK:** Thanks for watching. Next: pre-migration discovery.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  A04:
    milestones: ["Find it", "Convert it", "Rebuild it", "Choose and size it"]
  A06:
    axis: [2022, 2023, 2024, 2025, 2026, 2027]
    markers:
      - {date: "2022-07", label: "Last 7.6.1 fix pack"}
      - {date: "2025-09-30", label: "Base support ends"}
      - {date: "2026-09-30", label: "One-year extended support ends"}
      - {date: "2026-06-25", label: "Maximo Application Suite 9.2 announced"}
    playhead: "today"
  A08:
    counters:
      - {label: "Manage runtime before", value: "Java 17", colour: slate}
      - {label: "Manage runtime from Apr 2026", value: "Java 25", colour: blue}
  A11:
    stages: ["Pre-Migration Discovery", "ORACLE to DB2", "Reports to DB2", "What 9.2 Really Changes", "OpenShift for Maximo Administrators", "Where It Runs", "Database on Azure", "Database on AWS", "Sizing: Users to Nodes", "Sizing on AWS"]
    lit: [0, 1, 2]
  A14:
    code: |
      -- saved query, stored as data (illustrative)
      NVL(wo.supervisor, ' ') ... AND wo.reportdate > SYSDATE - 30
      AND wo.location = l.location(+)
  A15:
    counters:
      - {label: "Technicians, old system", value: 900}
      - {label: "Technicians, new system", value: 760}
  A23:
    columns: ["Azure", "AWS"]
    rows:
      - {row: "Managed SQL SERVER", Azure: "SQL Managed Instance: supported (Microsoft)", AWS: "RDS for SQL SERVER: confirm with IBM"}
      - {row: "Tempting default", Azure: "Azure SQL Database: not supported", AWS: "Aurora PostgreSQL: not a Manage database"}
      - {row: "DB2", Azure: "In cluster or on VMs", AWS: "EC2, in cluster, or RDS for DB2: confirm with IBM"}
  A25:
    illustrative: true
    bars:
      - {label: "Named users", value: 2000}
      - {label: "Peak concurrent", value: 500}
      - {label: "Manage UI pods (about 50 each)", value: 10}
      - {label: "Worker nodes, incl. zone loss", value: 9}
```
