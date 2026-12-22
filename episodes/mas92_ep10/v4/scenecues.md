---
title: MAS92 Pre-Migration Discovery, scene cues v4 (rewrite 22 Dec 2026)
clearance: public
families: "addendum 22 Dec: every scene tagged family=drawn|photo|slide; photo scenes carry query and fallback"
engine: renderer/v3 (cues_v3_plan.py -> director.py -> gate_v3.py)
series_position: "first full episode after the trailer"
next_title: "Moving IBM Maximo 7.6.1.x from ORACLE to DB2"
---

# Pre-Migration Discovery for Maximo 7.6.1.x

**Series:** Moving to Maximo Application Suite 9.2. **Presenter:** Mark (AI-generated presenter, labelled on screen). **Challenger:** placeholder voice "Challenger" (no name, no face).
**Format:** long, 16:9 1920x1080, target 13:00 including the 20 s end card.
**Own look:** opening = a radar sweep over a dark schema diagram; each sweep reveals a hidden object (trigger, package, nightly job, external reader) as a red blip. Hero diagram = a findings funnel that splits into four bins (retire, migrate as is, migrate and retest, rework). Motif: sonar rings. No episode numbers on screen.
**Palette:** Maximo blue #1F5FBF, ORACLE #C62828, amber #E0A100 for "needs decision", green #2E7D32 for "retire", navy #0B1726, off-white #F5F7FA. Fonts Inter / JetBrains Mono.
**Asset policy:** Pexels, Pixabay or Unsplash only; no logos, no recognisable people, no real sites; log in assets/manifest.csv. All organisations synthetic, tagged "Synthetic example". SQL panels tagged "Read-only. Illustrative: adapt to your schema."

---

## 0. Hook

### Part 1: Hook and roadmap
[[T01 hook_burst | id=D01 | family=photo | text="41,000 lines nobody mentioned" | broll="Slow push through a dark corridor of server racks, single cold light source" | kw="dark server corridor push; data centre dark aisle" | src="Pexels video" | motion="radar sweep crosses the frame; a line counter spins from 0 to 41,000; red blips appear on each sweep" | beats=0.5;3.4;6.3;9.2 | sfx=whoosh | query="dark server corridor push" | fallback="drawn illustration: 41,000 lines nobody mentioned (engine plate, same caption)"]]
**MARK:** Forty-one thousand lines of database code. Nobody mentioned them in the planning workshop, and they were found in week six, after the budget was signed.
[[T02 presenter | id=D02 | family=drawn | slot=[MARK ON SCREEN] | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="Find it while it is cheap" | motion="name card slides in; AI label top right; sonar ring pulses behind" | beats=0.5;4.2;8.0]]
I'm Mark, an AI-generated presenter. This video is about finding that kind of thing in week one, while it is still cheap.
[[TS title_slide | id=D03 | family=slide | text="Pre-Migration Discovery for Maximo 7.6.1.x" | series="Moving to Maximo Application Suite 9.2" | subtitle="Five weeks, read-only, evidence first" | motion="title types in over a dim schema diagram; sonar ring" | beats=0.6;1.6]]
Pre-migration discovery, for Maximo 7.6.1.
[[T14 timeline | id=D04 | family=slide | text="What you will get" | steps="Why discovery; The first week; The read-only SQL pack; Java 25 and 9.2 changes; Ten conversations; Three stories; The backlog and the decision" | motion="roadmap line draws; seven milestones pop as named; the last one, 'the decision', glows" | beats=0.8;3.4;6.0;8.6;11.2;13.8;16.4]]
In the next thirteen minutes: why discovery pays for itself, what to do in the first week, six read-only queries, what Java 25 means for your custom code, ten conversations no query replaces, three stories, and the one decision all of it feeds.

---

## 1. Why discovery pays for itself

### Part 2: Why discovery, and the first week
[[CW chapter_wipe | id=D05 | family=drawn | text="Why discovery pays for itself" | hold=0.5 | sfx=whoosh | motion="0.6 s sonar-ring wipe"]]
[[T04 architecture | id=D06 | family=drawn | text="Three changes at once" | motion="isometric stack: bottom block 'servers on premises' slides out for 'cloud'; middle block 'WebSphere, Java 8' morphs to 'OpenShift, Java 25'; top block 'ORACLE' turns blue 'DB2'; each change lands with a thud" | beats=1.0;4.7;8.4;12.2;15.9;19.6]]
A move from Maximo 7.6.1 to Maximo Application Suite 9.2 can change three things at once. The application platform moves from WebSphere servers to containers on OpenShift, with Java 25. The hosting often moves to a cloud.
[[PH photo | id=D06p0 | family=photo | text="Ask the people who know" | photo="Full-bleed real photo: maintenance workshop tools wall; no identifiable faces, no logos" | kw="maintenance workshop tools wall" | query="maintenance workshop tools wall" | fallback="drawn illustration: tool wall in a workshop" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.8]]
And for many estates the database moves from ORACLE or SQL SERVER to DB2.
[[KT kinetic | id=D07 | family=drawn | text="Each is fine. Together they compound." | motion="three chips collide and merge into one red chip" | sfx=tick | beats=0.8;6.0]]
Each change is manageable on its own. Together, on a system customised for a decade, they compound.
[[T15 challenger | id=D08 | family=drawn | who=[CHALLENGER] | text="We've run it for twelve years. We know it." | motion="question card slides in from the right; words appear with the voice; music dips" | beats=0.8;4.2;7.6]]
**[CHALLENGER]:** We have run this system for twelve years. We know it inside out. Why do we need five weeks of discovery?
[[PH photo | id=D09 | family=photo | text="Twelve years of small decisions" | photo="Full-bleed: stacked old binders and sticky notes on a shelf, warm light, no readable text" | kw="old binders shelf; office archive folders" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.4;8.0;11.6;15.2;18.8 | query="old binders shelf" | fallback="drawn illustration: Twelve years of small decisions (engine plate, same caption)"]]
**MARK:** That is exactly why. Twelve years means twelve years of small decisions, many made by people who have since moved on, and most of them never written down. Documentation tells you what was intended. The database tells you what actually happened. Discovery reads the database, then asks the people.
[[T09 chart | id=D10 | family=drawn | text="Where overruns come from (synthetic)" | motion="stacked bar grows for a synthetic programme: planned work in blue, then 'found late' segments in red stack on top: database code, external readers, unowned reports" | beats=1.0;4.9;8.9;12.8 | illustrative=true | sfx=tick]]
Discovery does not make the work smaller. It moves the surprises from month four, when a team is hired and a date is announced, to week two, when changing the plan costs a meeting.
[[T14 timeline | id=D10b | family=slide | text="Five weeks, three overlapping phases" | steps="Weeks 1-2: access and the SQL pack; Weeks 2-3: ten interviews; Weeks 3-5: classify, decide, design" | motion="Gantt bars draw in sequence and overlap; a gate diamond drops at the end of week five labelled 'decision'" | beats=1.0;4.3;7.6;11.0;14.3;17.6]]
It has a simple shape. Weeks one and two: access, and the read-only SQL pack. Weeks two and three: the interviews. Weeks three to five: classify what you found, decide, and design. At the end there is a backlog and a decision, not a slide deck.

---

## 2. The first week

[[CW chapter_wipe | id=D11 | family=drawn | text="The first week" | hold=0.5 | sfx=whoosh | motion="0.6 s sonar-ring wipe"]]
[[BR broll | id=D12 | family=photo | text="Read-only, from day one" | broll="Close-up of a key turning in a lock, slow motion, neutral background" | kw="key turning lock slow motion; padlock key close" | src="Pexels video" | motion="slow push; padlock badge 'read-only' stamps on" | sfx=tick | beats=0.8;4.6;8.4 | query="key turning lock slow motion" | fallback="drawn illustration: Read-only, from day one (engine plate, same caption)"]]
Week one is about access and trust. Ask for a read-only database account on a recent copy of production, not on production itself.
[[T12 code | id=D13 | family=slide | text="Pre-flight: can we trust the results?" | lang=sql | motion="editor types four short queries; each result line appears green: user, schema owner, version, character set" | beats=1.0;4.9;8.9;12.8 | label="Read-only. Illustrative: adapt to your schema."]]
Then run a pre-flight script before anything else. It confirms which account you are, who owns the Maximo schema, the database version and the character set. Every later result depends on those four facts.
[[T13 checklist | id=D14 | family=slide | text="The inventory you can't query" | items="Add-ons and industry solutions; Mobile and Spatial; Integrity Checker report; Pending database configuration; Customisation archive and source" | motion="items tick on the spoken word; two items turn amber" | sfx=tick | beats=0.8;4.1;7.3;10.6;13.9;17.1;20.4]]
In the same week, collect what no query shows. The add-ons and industry solutions installed, including any that no longer exist in the suite, because those must be deactivated before an upgrade can proceed. Whether you use Maximo Mobile or Spatial. An Integrity Checker report. Confirmation that no database configuration changes are pending.
[[PH photo | id=D14b | family=photo | text="Every door in and out" | photo="Full-bleed: tangle of network patch cables in a rack, shallow focus, no labels" | kw="network cables rack close up; patch panel cables" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; caption lower left; small icons for queues, files and web services fade in around the caption" | beats=0.8;4.3;7.7;11.2 | query="network cables rack close up" | fallback="drawn illustration: Every door in and out (engine plate, same caption)"]]
Then the integrations: every endpoint, publish channel, enterprise service, interface table and file drop, with the system on the other side and the person who would notice if it stopped.
[[T11 pitfall | id=D15 | family=drawn | text="Archive found. Source code lost." | fix="Fix: find the source in week one, or plan a rewrite" | motion="jar icon opens to show compiled classes only; card shakes; flips to the fix" | beats=0.8;4.3;7.8;11.3;14.8]]
And finally the customisation archive, with the source code behind it. That one matters more than ever. If the compiled classes exist but the source has been lost, you will find out when Java 25 asks you to recompile.

---

## 3. The read-only SQL pack

### Part 3: The read-only SQL pack
[[CW chapter_wipe | id=D16 | family=drawn | text="The read-only SQL pack" | hold=0.5 | sfx=whoosh | motion="0.6 s sonar-ring wipe"]]
[[KT kinetic | id=D17 | family=drawn | text="Six queries. Six questions." | motion="six numbered chips fall into a row; words stack" | sfx=tick]]
Now the pack itself. Six read-only queries, each answering one question.
[[T12 code | id=D18 | family=slide | text="How much of the data model is custom?" | lang=sql | motion="query types in; the alias 'a.USERDEFINED' highlights amber with a note 'qualify it: both tables have the column'; result bars slide in" | beats=1.0;4.5;8.1;11.6;15.2 | label="Read-only. Illustrative."]]
Question one: how much of the data model is custom? Join MAXATTRIBUTE to MAXOBJECT and count user-defined objects and attributes. Both tables carry a USERDEFINED column, so qualify it with a table alias, or ORACLE rejects the query as ambiguous.
[[T08 metric | id=D19 | family=drawn | text="Custom attributes vs custom objects" | motion="two counters tick up: '142 custom attributes' (blue, normal) and '61 custom objects' (amber, 'a module inside Maximo')" | beats=0.8;4.8;8.8;12.8 | illustrative=true | sfx=tick]]
A hundred custom attributes on standard objects is normal. Dozens of custom objects usually means someone built a whole module inside Maximo, and that module needs its own test plan and its own owner.
[[T10 risk_heatmap | id=D20 | family=drawn | text="ORACLE-dialect SQL stored as data" | motion="grid: rows = where it lives (relationships, saved queries, conditions, escalations, KPIs, scripts); columns = construct (NVL, DECODE, SYSDATE, ROWNUM, (+), CONNECT BY); cells fill with heat as counts arrive" | beats=1.0;4.6;8.1;11.7;15.3;18.8;22.4 | illustrative=true]]
Question two: how much SQL stored inside Maximo is written in ORACLE's dialect? Search relationships, saved queries, conditions, escalations, start centre KPIs and automation scripts for NVL, DECODE, SYSDATE, ROWNUM, the plus-sign outer join and CONNECT BY. Count the hits by table and by construct. Some fail outright on DB2. Others, such as NVL, DECODE and the plus-sign join, still run on current DB2 but can return different answers, so they belong on the list too.
[[PH photo | id=D20p1 | family=photo | text="The system behind the system" | photo="Full-bleed real photo: data centre aisle cold light; no identifiable faces, no logos" | kw="data centre aisle cold light" | query="data centre aisle cold light" | fallback="drawn illustration: server aisle drawn in perspective" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.8]]
That grid is the most reliable early estimate of conversion effort you will get.
[[KT kinetic | id=D20b | family=drawn | text="Rewrite on ORACLE. Before the move." | motion="three bins (unchanged, rewrite, retire) fill; words punch in over them" | sfx=tick | beats=0.8;4.8;8.8;12.8]]
Then classify each hit: works unchanged, needs a rewrite, or can be retired. Do the portable rewrites on ORACLE, before the move, so they are proven in production before the platform changes. Prove any DB2-only forms on the DB2 rehearsal database.
[[T12 code | id=D21 | family=slide | text="Database code Maximo doesn't know about" | lang=sql | motion="query on DBA_SOURCE, filtered by schema owner, types in; result table: PACKAGE BODY 18,400 lines, TRIGGER 2,100, PROCEDURE 900; a filter line 'exclude utility and ORACLE Text objects' highlights" | beats=1.0;4.8;8.5;12.3;16.0 | label="Read-only. Illustrative."]]
Question three: what database code lives in the Maximo schema? Count lines of source by object type, and list the scheduled database jobs with their owners. Standard Maximo keeps its logic in the application, so most of what you find is custom.
[[KT kinetic | id=D21b | family=drawn | text="Most of it. Not all of it." | motion="list of object names; two rows (text index, DBA utility) slide out to the side marked 'not conversion work'" | sfx=tick | beats=0.8;4.6;8.4]]
Most, not all: ORACLE Text indexes and DBA utilities can appear too, so review the list before you count it as conversion work.
[[T11 pitfall | id=D22 | family=drawn | text="Trigger not rebuilt. Rule gone." | fix="Fix: list every trigger and the rule it enforces" | motion="insert arrow passes a trigger icon that flashes; on the DB2 side the icon is missing and the arrow passes straight through; card flips to the fix" | beats=0.8;4.1;7.4;10.7;14.0]]
And take triggers seriously. A trigger runs silently on every insert or update, so it can be the only place a business rule exists.
[[PH photo | id=D22p2 | family=photo | text="Evidence before opinions" | photo="Full-bleed real photo: documents spread on table with highlighter; no identifiable faces, no logos" | kw="documents spread on table with highlighter" | query="documents spread on table with highlighter" | fallback="drawn illustration: papers with highlighted lines" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.4]]
If it is not rebuilt, the rule simply stops, and nothing tells you.
[[T09 chart | id=D23 | family=drawn | text="Work orders by year (synthetic)" | motion="column chart grows year by year 2014 to 2026; a dashed line splits 'archive candidates' from 'move'; five-year projection extends in outline" | beats=1.0;4.7;8.3;12.0;15.7;19.4;23.0;26.7;30.4 | illustrative=true | sfx=tick]]
Question four: how fast does the data grow? Count work orders, and the other large transaction tables, by year. The curve tells you what you can archive before the move, and how much storage the target needs for the next five years. Every year of history you leave behind is a year you do not convert, load, reconcile or pay to store. Agree the retention rule with the business and the auditors before the move, not during it.
[[T11 pitfall | id=D24 | family=drawn | text="Sequence behind its own data" | fix="Fix: correct it now, before it moves with you" | motion="sequence gauge shows 88,410; table maximum shows 91,206; red gap flashes; card flips to the fix" | beats=0.8;4.3;7.7;11.2;14.7;18.1;21.6]]
Question five: is any sequence behind its own data? MAXSEQUENCE tells you which table and column each sequence feeds. When the next value is lower than the highest value already stored, someone once loaded data around Maximo. That is a duplicate key waiting to happen.
[[PH photo | id=D24p3 | family=photo | text="What runs at night" | photo="Full-bleed real photo: city at night office lights; no identifiable faces, no logos" | kw="city at night office lights" | query="city at night office lights" | fallback="drawn illustration: night skyline with lit windows" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left"]]
Fix it now, or you carry it into the new system.
[[T09 chart | id=D25 | family=drawn | text="Which reports actually run? (synthetic)" | motion="histogram of 410 reports by runs in 12 months; a long tail of zero-run bars drops to grey; one grey bar keeps a gold outline: 'yearly, regulator'" | beats=1.0;4.4;7.8;11.2;14.6;18.0;21.4;24.8 | illustrative=true | sfx=tick]]
Question six: which reports does anyone actually run? If report usage logging is on, twelve months of history shows the long tail nobody opens. Those are retirement candidates, but only after the reporting lead confirms, because some regulatory reports run once a year. If usage logging was never switched on, switch it on today. Even two months of real data beats a confident guess.

---

## 4. Java 25 and the 9.2 changes

### Part 4: Java 25, and ten conversations
[[CW chapter_wipe | id=D26 | family=drawn | text="Java 25 and the 9.2 changes" | hold=0.5 | sfx=whoosh | motion="0.6 s sonar-ring wipe"]]
[[T05 migration_path | id=D27 | family=drawn | text="The Java line" | steps="Java 8 mode on 7.6.1; Java 17 to March 2026; Java 25 only from April 2026" | motion="lane draws left to right; three stations light; a red 'no compatibility mode' gate drops before the last station" | beats=1.0;4.1;7.3;10.4;13.6]]
Discovery used to say: the target runs a much newer Java, confirm the version. Today we can be precise. From the April 2026 feature release, Maximo Manage runs on Java 25 only, with no compatibility mode.
[[T13 checklist | id=D28 | family=slide | text="What Java 25 puts on your list" | items="Custom Java classes; Third-party and conflicting JARs; Add-ons and industry solutions; Automation scripts by language" | motion="items tick; each gets a count chip from the discovery queries" | sfx=tick | beats=0.8;4.5;8.2;11.9;15.6]]
So the pack lists every custom Java class referenced in the metadata, every third-party library in the archive, every add-on and its Java 25 build, and your automation scripts grouped by language, so each family can be tested on the target.
[[KT kinetic | id=D28b | family=drawn | text="Recompile. Replace. Retest." | motion="three verbs punch in on three beats; a JAR icon swaps for a new one on 'replace'" | sfx=tick | beats=0.8;4.6;8.3;12.1;15.8;19.6]]
Code written for an older Java often still compiles. What breaks is usually around it: an old third-party library, an API that was removed, an add-on without a Java 25 build. IBM names the actions plainly: recompile with Java 25, upgrade conflicting libraries, and test customisations, reports, scripts and web services.
[[PH photo | id=D29 | family=photo | text="Small 9.2 changes, found early" | photo="Full-bleed: magnifying glass over printed code, shallow focus" | kw="magnifying glass code printout; magnifier paper code" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.2;7.6;11.0;14.4 | query="magnifying glass code printout" | fallback="drawn illustration: Small 9.2 changes, found early (engine plate, same caption)"]]
Add the small 9.2 changes that discovery should catch. Customised email templates must be reapplied by hand. User provisioning scripts may call user APIs that 9.2 removes. And Self Service Center is deprecated in favour of Self Serve.

---

## 5. Ten conversations

[[CW chapter_wipe | id=D30 | family=drawn | text="Ten conversations" | hold=0.5 | sfx=whoosh | motion="0.6 s sonar-ring wipe"]]
[[T04 architecture | id=D31 | family=drawn | text="Ten roles around one system" | motion="Maximo hub in the centre; ten role nodes snap into a ring one by one: administrator, DBA, integration owner, reporting lead, finance, planning, mobile lead, security, service desk, business owner" | beats=0.8;4.1;7.3;10.6;13.9;17.1;20.4]]
Queries show what exists. People explain why it exists, and who would notice if it stopped. Plan about ten short interviews, half an hour each, in weeks two and three: the administrator, the DBA, the integration owner, the reporting lead, finance, planning, the mobile lead, security, the service desk and the business owner.
[[T07 comparison | id=D32 | family=slide | pip=Mark | text="Ask this, not that" | cols="Weak question; Strong question" | rows="Do you have integrations? / Who reads Maximo tables directly?; Any customisations? / What was ever changed straight in the database?; Which reports matter? / Which figure does finance check every month?" | motion="rows flip left to right; Mark PiP lower right" | beats=1.0;4.8;8.5;12.3;16.0]]
Ask concrete questions. Not "do you have integrations", but "who reads Maximo tables directly". Not "any customisations", but "what was ever changed straight in the database". And ask the business owner what has to be true on the first Monday after go-live.
[[KT kinetic | id=D33 | family=drawn | text="What do you know that nobody else knows?" | motion="question types in, cursor blinks; a gold underline draws" | sfx=tick | beats=0.8;4.1;7.5;10.8]]
End every interview with the same question: what do you know about Maximo that you think nobody else knows? It regularly produces the most valuable line in the backlog.
[[PH photo | id=D33b | family=photo | text="Half an hour each. Notes, not slides." | photo="Full-bleed: two people's hands over a notebook and coffee cups on a meeting table, faces out of frame" | kw="meeting notebook hands coffee; interview notes table" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.4;8.0;11.6;15.2;18.8 | query="meeting notebook hands coffee" | fallback="drawn illustration: Half an hour each. Notes, not slides. (engine plate, same caption)"]]
Write the answers straight into the backlog, not into minutes. Ask the DBA which outside systems log in and which jobs run at night. Ask finance which monthly figures come out of Maximo and who checks them. Those two answers alone have saved more go-live weekends than any tool.

---

## 6. Three discovery stories

### Part 5: Three stories, the backlog and the decision
[[CW chapter_wipe | id=D34 | family=drawn | text="Three discovery stories" | hold=0.5 | sfx=whoosh | motion="0.6 s sonar-ring wipe"]]
[[BR broll | id=D35 | family=photo | text="Synthetic example: a rail maintenance company" | broll="Railway track maintenance yard at dawn, wide, no people identifiable, no logos" | kw="railway yard dawn; train depot wide" | src="Pexels video" | motion="slow pan; 'Synthetic example' tag top left" | beats=0.8;4.9;9.1;13.2 | query="railway yard dawn" | fallback="drawn illustration: Synthetic example: a rail maintenance company (engine plate, same caption)"]]
Three stories, all synthetic, all familiar. A rail maintenance company has four hundred and ten custom reports. Two hundred and sixty have not run in a year, and the team wants to retire them all.
[[T09 chart | id=D36 | family=drawn | text="410 reports: 259 retired, 1 rescued" | motion="bar of 260 unused reports drains to the 'retire' bin; one bar stays, re-coloured gold: 'safety compliance, yearly, no owner'; counter shows report work down by more than half" | beats=1.0;4.6;8.3;11.9;15.5;19.2;22.8 | illustrative=true | sfx=tick]]
One interview stops them. A safety compliance report runs once a year for the regulator. It has no owner, and it uses CONNECT BY across the location hierarchy. Two hundred and fifty-nine reports go. That one is rewritten with the location ancestor table, and it gets an owner. Report conversion work falls by more than half, in one conversation.
[[T04 architecture | id=D37 | family=drawn | text="The 2 a.m. job" | motion="Maximo DB node; at '02:00' a dotted arrow draws to a file icon, then to a warehouse system; the arrow turns into a solid Maximo publish channel" | beats=1.0;4.5;8.1;11.6;15.1;18.6;22.1;25.7;29.2]]
In the second story, the pack finds a database job running every night at two. Nobody on the project knows it. The DBA interview traces it: it writes stock levels to a file that a warehouse system collects. The warehouse team thought Maximo sent it. Without discovery, the warehouse would have stopped receiving stock levels on the first night after go-live.
[[PH photo | id=D37p4 | family=photo | text="Every report has a reader" | photo="Full-bleed real photo: printed reports stack on desk; no identifiable faces, no logos" | kw="printed reports stack on desk" | query="printed reports stack on desk" | fallback="drawn illustration: stack of report sheets" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.8]]
Instead, before the move, the feed becomes a proper publish channel with an owner.
[[T08 metric | id=D38 | family=drawn | text="41,000 lines, 18 packages" | motion="line counter climbs to 41,000; estimate range bar 8 to 14 weeks draws; route flips to 'upgrade on ORACLE first'" | beats=0.8;4.5;8.2;11.8;15.5;19.2 | illustrative=true | sfx=tick]]
The third story is our opening: forty-one thousand lines in eighteen packages, a cost allocation engine built over ten years. Conversion estimates range from eight to fourteen weeks, so the team changes the order. Upgrade on ORACLE first, keep the engine running, and move to DB2 as a separate project.

---

## 7. The backlog and the decision

[[CW chapter_wipe | id=D39 | family=drawn | text="The backlog and the decision" | hold=0.5 | sfx=whoosh | motion="0.6 s sonar-ring wipe"]]
[[T06 matrix | id=D40 | family=slide | text="Every finding gets one decision" | cols="Retire; Migrate as is; Migrate and retest; Rework" | rows="Reports; Custom objects; Database code; Integrations" | motion="findings funnel pours into four bins; counts fill each cell; 'Retire' column glows green" | beats=1.0;4.8;8.6;12.4;16.2;20.0 | illustrative=true]]
Five weeks in, every report, custom object, piece of database code and integration is one line in a backlog. Each line has an origin, one of four decisions, an estimate and a named owner. Retire is the most valuable decision, because everything retired is one less thing to convert, test and support.
[[T04 architecture | id=D40b | family=drawn | text="Two pictures every steering group needs" | motion="left: 'today' architecture draws; right: 'target' draws; red dashed arrows mark flows that touch the database directly; they turn into integration-framework arrows" | beats=1.0;4.1;7.3;10.4;13.6]]
Discovery also produces two pictures: the architecture before and after, and the data flows. Flows that touch the database directly, instead of going through the integration framework, are the ones that break when the database changes.
[[KT kinetic | id=D40c | family=drawn | text="AI drafts. People decide. Results prove." | motion="three short lines stack; a shield icon for 'no client data in public tools'" | sfx=tick | beats=0.8;4.0;7.2;10.4;13.6;16.8]]
AI tools can speed this up, by classifying reports and drafting SQL rewrites. Three rules keep it safe: no client data or schemas in public services, a person reviews every rewrite, and nothing is accepted until it returns the same results as the original.
[[T07 comparison | id=D41 | family=slide | text="Which order? Let the evidence decide" | cols="DB2 first, then upgrade; Upgrade on ORACLE, DB2 later" | rows="Little database code / Large PL/SQL estate; Mostly portable stored SQL / Many systems reading tables; ORACLE licence renewal due / Tight go-live date" | motion="evidence cards slide into the left or right column; scale tips" | beats=1.0;4.6;8.1;11.7;15.2;18.8]]
And all of it feeds one decision: in which order do you change the database and the application? Little database code and portable stored SQL point to DB2 first, on the same release. A large PL/SQL estate, or many systems reading tables directly, points to upgrading on ORACLE first.
[[T15 challenger | id=D42 | family=drawn | who=[CHALLENGER] | text="Five weeks still sounds long." | motion="question card slides in from the left; words appear with the voice; music dips" | beats=0.8;4.0]]
**[CHALLENGER]:** Five weeks still sounds like a long time before anyone builds anything.
[[T03 pip | id=D43 | family=drawn | pip=Mark | main="calendar: five discovery weeks in blue against a three-month replan block in red later in the year" | text="Five weeks now, or a replan in month four" | motion="Mark PiP lower right; blocks draw; red block shakes" | beats=1.0;4.2;7.3;10.5;13.6;16.8]]
**MARK:** Compare it with replanning in month four, with a team hired and a date announced.
[[PH photo | id=D43p5 | family=photo | text="Plant and people first" | photo="Full-bleed real photo: engineer checking pipework plant room back view; no identifiable faces, no logos" | kw="engineer checking pipework plant room back view" | query="engineer checking pipework plant room back view" | fallback="drawn illustration: pipework and a gauge" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.1;7.5;10.8]]
Write the decision down with its evidence and its date, so that when a sponsor asks why this order, you hand over a page of evidence, not an opinion.

---

## 8. Close

### Part 6: Close
[[CW chapter_wipe | id=D44 | family=drawn | text="Close" | hold=0.5 | sfx=whoosh | motion="0.6 s sonar-ring wipe"]]
[[KT kinetic | id=D45 | family=drawn | text="Query. Ask. Decide." | motion="three words punch in on three beats" | sfx=tick | beats=0.8;4.2;7.6]]
Three things to keep. Run the read-only pack first. Have the ten conversations, and end each one with the same question.
[[T03 pip | id=D46 | family=drawn | pip=Mark | main="recap: three takeaways build as a list; then the metro line appears with the next station 'ORACLE to DB2' pulsing" | text="Next: moving Maximo 7.6.1.x from ORACLE to DB2" | motion="Mark PiP lower right; recap builds; next station pulses" | beats=1.0;4.3;7.6;11.0;14.3;17.6;20.9;24.3;27.6]]
**MARK:** And let the evidence choose the order of the move. The full guide, with every query, is on scaitechs.com. Next, we take the first conversion head on: moving Maximo 7.6.1 from ORACLE to DB2, where the data copy succeeds and everything around it is at risk.
[[EC end_card | id=D47 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="Next: Moving IBM Maximo 7.6.1.x from ORACLE to DB2" | pointers="Playlist: Moving to Maximo Application Suite 9.2; guide and query pack on scaitechs.com" | disclaimer="General information only, not professional advice. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; next tile pulses" | beats=1.5;3.0]]
**MARK:** Thanks for watching. All companies and figures were synthetic, and the presenter is AI-generated, so validate everything against the vendor's documentation and your own tests.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  D04:
    milestones: ["Why discovery", "The first week", "The read-only SQL pack", "Java 25 and 9.2 changes", "Ten conversations", "Three stories", "The backlog and the decision"]
  D10:
    illustrative: true
    series:
      - {name: "Planned work", values: [100]}
      - {name: "Database code found late", values: [22]}
      - {name: "External readers found late", values: [9]}
      - {name: "Unowned reports found late", values: [14]}
  D13:
    code: |
      -- pre-flight (ORACLE source, read-only)
      SELECT USER FROM dual;
      SELECT owner, COUNT(*) FROM all_tables WHERE table_name = 'MAXOBJECT' GROUP BY owner;
      SELECT banner FROM v$version WHERE ROWNUM = 1;
      SELECT value FROM nls_database_parameters WHERE parameter = 'NLS_CHARACTERSET';
  D18:
    code: |
      SELECT o.objectname, COUNT(*) AS custom_attrs
      FROM   maxattribute a JOIN maxobject o ON o.objectname = a.objectname
      WHERE  a.userdefined = 1
      GROUP  BY o.objectname ORDER BY 2 DESC;
  D19:
    counters:
      - {label: "Custom attributes on standard objects", value: 142, colour: blue}
      - {label: "Custom objects", value: 61, colour: amber}
  D20:
    risks:
      rows: ["Relationships", "Saved queries", "Conditions", "Escalations", "KPIs", "Automation scripts"]
      cols: ["NVL", "DECODE", "SYSDATE", "ROWNUM", "(+)", "CONNECT BY"]
      values: [[48, 12, 30, 2, 19, 1], [210, 34, 88, 9, 4, 0], [22, 8, 15, 0, 1, 0], [6, 1, 40, 0, 0, 0], [14, 9, 11, 3, 0, 0], [31, 4, 12, 6, 2, 3]]
  D21:
    code: |
      SELECT type, COUNT(DISTINCT name) AS objects, COUNT(*) AS lines
      FROM   dba_source WHERE owner = '<schema owner>'
      GROUP  BY type ORDER BY lines DESC;
      -- needs SELECT_CATALOG_ROLE; zero rows = check grants
      -- review names: ORACLE Text and DBA utility objects are not conversion work
  D23:
    illustrative: true
    years: [2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026]
    workorders_k: [38, 41, 44, 47, 50, 52, 49, 55, 58, 61, 63, 66, 68]
  D25:
    illustrative: true
    buckets: {"0 runs": 260, "1-11 runs": 70, "12-99 runs": 52, "100+ runs": 28}
  D27:
    stages: ["Java 8 mode (Maximo 7.6.1)", "Java 17 (Mar 2025 - Mar 2026)", "Java 25 only (from Apr 2026)"]
  D36:
    counters:
      - {label: "Reports", value: 410}
      - {label: "Retired", value: 259}
      - {label: "Rescued and owned", value: 1}
  D38:
    counters:
      - {label: "Lines of PL/SQL", value: 41000}
      - {label: "Packages", value: 18}
      - {label: "Estimate, weeks", value: "8-14"}
  D40:
    columns: ["Retire", "Migrate as is", "Migrate and retest", "Rework"]
    rows:
      - {row: "Reports", values: [259, 60, 70, 21]}
      - {row: "Custom objects", values: [9, 30, 18, 4]}
      - {row: "Database code", values: [5, 0, 3, 10]}
      - {row: "Integrations", values: [2, 4, 7, 3]}
```
