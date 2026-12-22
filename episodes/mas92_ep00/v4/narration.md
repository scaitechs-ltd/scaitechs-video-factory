# Maximo 7.6.1.x to Maximo Application Suite 9.2: The Route in Four Minutes: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger".
Spoken words: 556. Estimated narration at 150 words a minute: 3:42; with the 20 s end card: 4:02.
Text is written form (captions show it as written). The SSML layer applies pronunciations: DB2 "D B two", SQL SERVER "sequel server", ORACLE "Oracle", CAFM "CAF-M", SCAITECHS "Sky Tecks", 9.2 "nine point two", 7.6.1 "seven point six point one", IOPS "eye ops" (voice only).
Word for word identical to the narration lines in scenecues.md (generated from it by _tools/check.py).

## Part 1: Hook and the route (0:00–0:26, 65 words)

**MARK:** Base support for Maximo 7.6.1 ended on 30 September 2025. Here is the way out, in four minutes. I'm Mark, an AI-generated presenter, reading a route written by an asset management architect with sixteen years in the field. Ten stops, one line. Four movements: find what you really have, convert it, rebuild the platform, then choose where it runs and how big it must be.

## Part 2: Why now (0:26–1:06, 99 words)

**MARK:** The dates are not in dispute. The last fix pack for 7.6.1 shipped in 2022. Base support ended in September 2025. Maximo Application Suite 9.2 arrived in June 2026. Extended support was a paid bridge, not a destination, and IBM's one-year extension ended in September 2026. And from the April 2026 release, Maximo Manage runs on Java 25 only, with no compatibility mode. Every custom Java class you own gets recompiled and retested. The data copy almost never fails. What fails is everything built around it. Twelve years of small decisions, made by people who have since moved on.

## Part 3: Find it, convert it (1:06–1:58, 131 words)

**MARK:** The first three stops find and convert what you already have. Discovery comes first: a read-only look at everything twelve years of small decisions left behind. Database code nobody mentioned, ORACLE SQL saved inside Maximo, outside systems reading your tables, and which reports anyone still opens. Then the database move. The trap is not the tables. It is the SQL that people saved as data, in queries, conditions and scripts. When the evidence allows it, change one thing at a time: new database on the same release, then the upgrade. Then the reports. The dangerous ones are not the ones that fail. They are the ones that run, and quietly lose rows.

**CHALLENGER:** Ten stops is a lot. Where do I actually start?

**MARK:** With discovery. Everything else rests on what it finds.

## Part 4: Rebuild, choose, size (1:58–3:20, 204 words)

**MARK:** Next, what 9.2 really changes. Java 25. Users and groups that now live only in the database. And an upgrade step that, once run, cannot be run backwards. Then OpenShift, for people who ran WebSphere. The jobs stay the same. Restarting a server becomes rolling a deployment, and you change the declaration, never the pod. Then where it runs. A managed OpenShift is not a managed Maximo, and that line decides who gets the call at three in the morning. Then the database, on Azure and on AWS. Azure SQL Database and Aurora look like natural fits. Neither is a supported home for Maximo Manage. And finally sizing. Most sizing mistakes are made in the first fortnight, by copying the old server list. We put every multiplication on screen instead. Licences tell you what was bought. Peak concurrent users tell you what is needed. From there to pods and nodes, and enough spare capacity to lose a whole zone without anyone noticing.

**CHALLENGER:** Can't we just upgrade now and move the database later?

**MARK:** You can. Both orders are legitimate. The upgrade keeps your database engine either way, so the real question is which order your own evidence supports. And that is exactly what discovery answers.

## Part 5: Close (3:20–3:42, 57 words)

**MARK:** Find it. Convert it. Rebuild it. Size it.

**MARK:** Every stop has its own video and a full written guide, with the SQL, the checklists and the worked examples. Watch them in order, because each one assumes the one before. Start with discovery. It is the cheapest month of the whole programme.

**MARK:** Thanks for watching. Next: pre-migration discovery.
