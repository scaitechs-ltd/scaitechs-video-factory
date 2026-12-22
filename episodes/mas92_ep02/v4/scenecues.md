---
title: MAS92 Reports to DB2, scene cues v4 (rewrite 22 Dec 2026)
clearance: public
families: "addendum 22 Dec: every scene tagged family=drawn|photo|slide; photo scenes carry query and fallback"
engine: renderer/v3 (cues_v3_plan.py -> director.py -> gate_v3.py)
series_position: "after Moving IBM Maximo 7.6.1.x from ORACLE to DB2"
next_title: "What Maximo Application Suite 9.2 Really Changes"
---

# Moving BIRT and Cognos Reports to DB2

**Series:** Moving to Maximo Application Suite 9.2. **Presenter:** Mei (AI-generated presenter, data and reporting, labelled on screen). **Challenger:** placeholder voice "Challenger" (no name, no face).
**Format:** long, 16:9 1920x1080, target 13:30 including the 20 s end card. Same pipeline and voice family as the rest of the series (no separate legacy pipeline).
**Own look:** opening = a monthly cost line chart that drops seven per cent overnight while a green "Report completed" toast stays on screen. Hero diagram = a report triage funnel (400 in, parity proved out). Signature device = a parity scoreboard: old and new totals per report with green or red deltas. Motif: ledger grid lines. No episode numbers on screen.
**Palette:** Mei teal accent #00897B, DB2 Maximo blue #1F5FBF, ORACLE #C62828, SQL SERVER slate #8A99AD, green #2E7D32, red #C62828, navy #0B1726, off-white #F5F7FA. Fonts Inter / JetBrains Mono.
**Asset policy:** Pexels, Pixabay or Unsplash only; no logos, no recognisable people, no real sites; no imitation product screens. Organisations synthetic, tagged "Synthetic example". SQL tagged "Illustrative: test on your release".

---

## 0. Hook

### Part 1: Hook and roadmap
[[T01 hook_burst | id=R01 | family=photo | text="-7% overnight. Nothing errored." | broll="Close-up of printed financial charts on a desk, shallow focus, numbers unreadable" | kw="printed charts desk close; business report paper blur" | src="Pexels video" | motion="line chart draws twelve months; the last point drops 7%; a green 'Report completed' toast stays on screen; the drop flashes red" | beats=0.5;1.5;2.5;3.5 | sfx=whoosh | query="printed charts desk close" | fallback="drawn illustration: -7% overnight. Nothing errored. (engine plate, same caption)"]]
**MEI:** Labour cost down seven per cent, overnight. The report completed. Nothing errored. And the number was wrong.
[[T02 presenter | id=R02 | family=drawn | slot=[MEI ON SCREEN] | lower_third="Mei, AI-generated presenter, SCAITECHS Academy" | text="The dangerous report is the one that runs" | motion="name card slides in; AI label top right; ledger grid behind" | beats=0.5;4.1;7.6;11.2]]
I'm Mei, an AI-generated presenter. When reports move to DB2, the dangerous ones are not the reports that fail. They are the ones that run and return the wrong rows.
[[TS title_slide | id=R03 | family=slide | text="Moving BIRT and Cognos Reports to DB2" | series="Moving to Maximo Application Suite 9.2" | subtitle="Portable SQL, a production line, and proof" | motion="title slides in over ledger lines; teal underline draws" | beats=0.6;3.9;7.2]]
This is how to move BIRT and Cognos reports to DB2, from ORACLE or SQL SERVER, and prove every one.
[[T14 timeline | id=R04 | family=slide | text="What you will get" | steps="Is BIRT dead?; No compatibility shortcut; Three conversions that lie; Inside a BIRT data set; Cognos in four layers; The production line; Proof" | motion="roadmap line draws; seven milestones pop as named" | beats=0.8;3.3;5.9;8.4;10.9;13.5;16.0]]
We start with what IBM has actually said about BIRT and Cognos, then the cookbook, three conversions that lie, what hides inside a BIRT data set, Cognos in four layers, and a production line that gets four hundred reports across with proof.

---

## 1. Is BIRT dead?

### Part 2: The facts, and the cookbook
[[CW chapter_wipe | id=R05 | family=drawn | text="Is BIRT dead?" | hold=0.5 | sfx=whoosh | motion="0.6 s ledger-line wipe"]]
[[T15 challenger | id=R06 | family=drawn | who=[CHALLENGER] | text="Isn't BIRT being phased out anyway?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=0.8;4.4]]
**[CHALLENGER]:** Isn't BIRT being phased out anyway? Why convert reports we will throw away?
[[KT kinetic | id=R07 | family=drawn | text="No deprecation notice." | motion="stamp 'DEPRECATED?' slides in, then a red cross removes the question mark's certainty; words punch in" | sfx=tick | beats=0.8;5.2;9.6]]
**MEI:** There is no IBM deprecation notice for BIRT. It is still the report engine inside Maximo Manage, and the BIRT runtime was updated in Manage 9.1.
[[PH photo | id=R08h0 | family=photo | text="Reports people actually read" | photo="Full-bleed real photo: printed charts business meeting table no faces; no identifiable faces, no logos" | kw="printed charts business meeting table no faces" | query="printed charts business meeting table no faces" | fallback="drawn illustration: charts on a meeting table" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left"]]
What changed is the choice around it.
[[T04 architecture | id=R08 | family=drawn | text="Four reporting routes" | motion="decision tree grows from 'Maximo Manage data': branch 1 BIRT (built in); branch 2 Cognos Analytics 12, your own licence, stand-alone; branch 3 Cognos included with the suite, limited scope; branch 4 Power BI or another tool on a replica; licence tags drop on each branch" | beats=1.0;4.7;8.4;12.0;15.7;19.4;23.1;26.7;30.4]]
From Manage 9.0 you can connect your own stand-alone Cognos Analytics 12. The Cognos entitlement that comes with the suite is narrower, scoped to suite data and a small number of authors. And many organisations already run Power BI on a reporting copy of the database. That is a legitimate route for analytics, but it is a rebuild, not a conversion, and it needs its own owner for the data model.
[[PH photo | id=R09 | family=photo | text="Convert, retire, or replace: decide per report" | photo="Full-bleed: three paths diverging in a park, top-down, autumn" | kw="three paths aerial park; diverging footpaths top down" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.0;7.2;10.4;13.6;16.8 | query="three paths aerial park" | fallback="drawn illustration: Convert, retire, or replace: decide per report (engine plate, same caption)"]]
So the decision is per report: convert it, retire it, or rebuild it in another tool. Whatever survives must return the same answers on DB2. And a report with no owner and no runs in a year is not a conversion candidate at all.

---

## 2. No compatibility shortcut

[[CW chapter_wipe | id=R10 | family=drawn | text="No compatibility shortcut" | hold=0.5 | sfx=whoosh | motion="0.6 s ledger-line wipe"]]
[[T12 code | id=R11 | family=slide | text="The compatibility vector, and its catch" | lang=shell | motion="db2set line types in; bit panel lights ROWNUM, DUAL, CONNECT BY; a side chip reads 'always accepted: (+), NVL, DECODE'; NUMBER, VARCHAR2 and DATE bits padlock with 'creation time only'" | beats=1.0;4.7;8.5;12.2;16.0 | label="Illustrative: test on your release"]]
DB2 has an ORACLE compatibility profile. It switches on ROWNUM, DUAL and CONNECT BY. Current DB2 accepts the plus-sign join, NVL and DECODE even without it, which only means any difference shows up later, in the results. But ORACLE number, string and date behaviour only apply to a database created with the setting, and a Maximo database is normally created without it.
[[T07 comparison | id=R12 | family=slide | pip=Mei | text="Two sources, one target" | cols="ORACLE reports; SQL SERVER reports" | rows="Partial compatibility profile / No compatibility mode; NVL, DECODE, SYSDATE / ISNULL, TOP, GETDATE; Empty string is NULL / Plus-sign concatenation" | motion="columns build row by row; both arrows converge on 'portable SQL'; Mei PiP lower right" | beats=1.0;4.7;8.5;12.2;16.0]]
SQL SERVER reports have no compatibility mode at all. ISNULL, TOP, GETDATE, DATEDIFF and plus-sign concatenation simply fail, and DATEDIFF in days becomes DAYS minus DAYS. So for both sources the answer is the same: rewrite every data set in portable SQL.
[[PH photo | id=R12p1 | family=photo | text="Numbers someone signs" | photo="Full-bleed real photo: finance desk calculator documents; no identifiable faces, no logos" | kw="finance desk calculator documents" | query="finance desk calculator documents" | fallback="drawn illustration: calculator and documents" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left"]]
Reports written that way survive the next upgrade too.
[[T06 matrix | id=R13 | family=slide | text="The cookbook, three columns" | cols="ORACLE; SQL SERVER; DB2 portable" | rows="NVL(a,b) / ISNULL(a,b) / COALESCE(a,b); SYSDATE / GETDATE() / CURRENT TIMESTAMP; ROWNUM <= n / TOP n / FETCH FIRST n ROWS ONLY; INSTR(s,x) / CHARINDEX(x,s) / LOCATE(x,s); a || b / a + b / a || b with COALESCE" | motion="grid builds row by row; the DB2 column glows teal" | beats=1.0;4.9;8.7;12.6;16.4]]
The cookbook is three columns. NVL and ISNULL become COALESCE. SYSDATE and GETDATE become CURRENT TIMESTAMP. ROWNUM and TOP become FETCH FIRST, at the very end, after the ORDER BY. And LOCATE takes the search string first, like CHARINDEX, the reverse of INSTR.
[[KT kinetic | id=R13b | family=drawn | text="Dates: labelled durations only." | motion="'+ 0.5' morphs into '+ 12 HOURS'; DATEADD morphs into '+ 30 DAYS'" | sfx=tick | beats=0.8;4.4;8.0;11.6;15.2;18.8;22.4;26.0]]
Dates get their own rule. Adding days or hours uses labelled durations, written out: plus thirty DAYS, plus twelve HOURS. A fractional day on ORACLE, plus nought point five, becomes plus twelve HOURS, and DATEADD on SQL SERVER becomes the same labelled form. And watch the types: COALESCE on DB2 wants compatible types across its arguments, so cast a number to text explicitly when you mix them.
[[T11 pitfall | id=R14 | family=drawn | text="'comp' no longer matches 'COMP'" | fix="Fix: UPPER on both sides, and check the index" | motion="status filter 'comp' returns rows on SQL SERVER, zero on DB2; card shakes; flips to the fix" | beats=0.8;4.3;7.8;11.4;14.9;18.4]]
One SQL SERVER habit bites quietly. Many SQL SERVER databases are case-insensitive, so a filter on comp in lower case matched COMP. DB2 is case-sensitive.
[[PH photo | id=R14p2 | family=photo | text="Month-end is the real test" | photo="Full-bleed real photo: calendar month end circled; no identifiable faces, no logos" | kw="calendar month end circled" | query="calendar month end circled" | fallback="drawn illustration: calendar with a circled date" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.6;8.4]]
Normalise user text with UPPER on both sides, and remember that wrapping an indexed column in UPPER can stop the index being used. Check every LIKE pattern as well, because a search that matched any case before now misses rows without a word.

---

## 3. Three conversions that lie

### Part 3: Conversions that lie, and inside BIRT
[[CW chapter_wipe | id=R15 | family=drawn | text="Three conversions that lie" | hold=0.5 | sfx=whoosh | motion="0.6 s ledger-line wipe"]]
[[KT kinetic | id=R16 | family=drawn | text="Valid SQL. Wrong answer." | motion="green tick appears, then turns red; words punch in" | sfx=tick | beats=0.8;4.8;8.8]]
Three conversions produce valid SQL and the wrong answer. No compiler catches them and no log records them. Only a comparison of results does.
[[T12 code_diff | id=R17 | family=slide | text="Lie one: the outer join that became inner" | lang=sql | motion="LEFT OUTER JOIN with the site filter in WHERE; rows without a location fade out; filter moves into ON; rows return" | beats=1.0;4.4;7.8;11.2;14.6;18.0 | label="Illustrative: test on your release"]]
Lie one. You rewrite the ORACLE plus sign as a LEFT OUTER JOIN, and the filter on the optional table lands in the WHERE clause. The outer join silently becomes an inner join, and every row without a match disappears. The filter belongs in the ON clause.
[[BR broll | id=R18 | family=photo | text="Synthetic example: a bus company" | broll="Bus depot with rows of parked buses, slow pan, no fleet livery or logos" | kw="bus depot rows; parked buses garage" | src="Pexels video" | motion="slow pan; 'Synthetic example' tag top left" | beats=0.8;4.1;7.4;10.7;14.0 | query="bus depot parked buses no logos" | fallback="drawn illustration: Synthetic example: a bus company (engine plate, same caption)"]]
That was our opening. A synthetic regional bus company's monthly cost report showed labour down seven per cent after the first DB2 rehearsal. Work orders without a location had dropped out. A result-set comparison found it in minutes.
[[T12 code_diff | id=R19 | family=slide | text="Lie two: DECODE and NULL" | lang=sql | motion="DECODE(status, NULL, 'none', status) matches NULL; simple CASE status WHEN NULL never matches; rewrites to CASE WHEN status IS NULL" | beats=1.0;4.8;8.6;12.4 | label="Illustrative: test on your release"]]
Lie two. DECODE treats two NULLs as equal. A simple CASE that says when NULL never matches, because NULL equals NULL is unknown. Always use the searched form, case when status is null.
[[T08 metric | id=R20 | family=drawn | text="45 days old reads as 115" | motion="counter shows a job age of 45 days; DB2 date subtraction returns 115; label decodes it '1 month, 15 days'; flashes amber" | beats=0.8;4.1;7.3;10.6;13.9;17.1;20.4 | sfx=tick]]
Lie three, the cleverest. On DB2, subtracting one date from another returns a packed date duration, not a count of days. A job forty-five days old comes back as one hundred and fifteen: one month, fifteen days. Use DAYS of one minus DAYS of the other, and labelled durations like minus ninety DAYS.
[[T04 architecture | id=R20b | family=drawn | text="Hierarchies and 'latest per asset'" | motion="location tree with CONNECT BY crosses out; LOCANCESTOR join draws; then a meter-reading table partitions by asset and keeps row 1 of each partition, highlighted" | beats=1.0;4.3;7.6;11.0;14.3;17.6;20.9;24.3;27.6]]
Two more patterns appear in almost every library. Hierarchies written with CONNECT BY become a join to the location or asset ancestor table, which already holds every parent of every record, or a recursive query with a depth guard for custom trees. And "latest meter reading per asset" becomes ROW_NUMBER in a common table expression, partitioned by asset and ordered by reading date descending, keeping the first row of each partition.

---

## 4. Inside a BIRT data set

[[CW chapter_wipe | id=R21 | family=drawn | text="Inside a BIRT data set" | hold=0.5 | sfx=whoosh | motion="0.6 s ledger-line wipe"]]
[[T12 code | id=R22 | family=slide | text="Where the SQL really lives" | lang=javascript | motion="scripted data set opens: open() builds sqlText from three pieces, each piece highlights as it is appended; params['where'] arrow injects from the application list; fetch() binds columns" | beats=1.0;4.6;8.3;11.9;15.5;19.1;22.8;26.4 | label="Illustrative: test on your release"]]
Most cookbooks stop at the SQL. In a Maximo BIRT report, the SQL usually lives in a scripted data set, written in JavaScript. The statement is built as a text string in the open method, often from several pieces, then read row by row in the fetch method. Search the design file for select, then read the whole open method, and list every place the string is extended.
[[T11 pitfall | id=R23 | family=drawn | text="Runs from Report Admin, fails from the list" | fix="Fix: convert saved queries too" | motion="report runs green from Report Administration; from the work order list it fails; the where parameter expands to show CONNECT BY from a public saved query; card flips to the fix" | beats=0.8;4.2;7.7;11.1;14.6;18.0]]
And the where parameter can arrive from the application list, carrying whatever saved query the user applied. In a synthetic fleet operator, a report ran perfectly from Report Administration and failed from the work order list. The report was clean. The public saved query still walked the location hierarchy with CONNECT BY.
[[T15 challenger | id=R24 | family=drawn | who=[CHALLENGER] | text="Why do aliases matter if it runs?" | motion="question card slides in from the left; words appear with the voice; music dips"]]
**[CHALLENGER]:** Why do column aliases matter, if the query already runs?
[[T12 code | id=R25 | family=slide | text="Unique aliases, matching bindings" | lang=javascript | motion="three DESCRIPTION columns collide in fetch(); aliases wo_desc, asset_desc, loc_desc appear; bindings re-point; collision icon clears" | beats=1.0;4.5;8.0;11.5;15.0;18.5;22.0;25.5;29.0;32.5;36.0 | label="Illustrative: test on your release"]]
**MEI:** Because the DB2 driver returns column names and aliases differently. Work order, asset and location all have a DESCRIPTION column. Without unique aliases, the bindings in fetch collide, and the report errors or shows the wrong field. While you are in there, remove hard-coded schema names. A data set that says MAXIMO dot WORKORDER works until the target schema has a different owner, and then it fails on every environment except the one it was written on.
[[PH photo | id=R25p0 | family=photo | text="Totals the business trusts" | photo="Full-bleed real photo: calculator ledger desk hands no faces; no identifiable faces, no logos" | kw="calculator ledger desk hands no faces" | query="calculator ledger desk hands no faces" | fallback="drawn illustration: calculator and ledger (engine plate, same caption)" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;5.2]]
Give every repeated or calculated column its own alias, and bind to exactly that name.
[[T12 code_diff | id=R25b | family=slide | text="One report, before and after" | lang=sql | motion="ORACLE version on the left: NVL, DECODE, TRUNC(SYSDATE) - reportdate, (+), ROWNUM 500 before ORDER BY; each token highlights red and its DB2 replacement appears on the right in teal" | beats=1.0;4.7;8.5;12.2;16.0;19.7;23.5;27.2 | label="Illustrative: test on your release"]]
Here is one synthetic work order cost report, before and after. Before: NVL on costs, DECODE on status, age as truncated SYSDATE minus report date, plus-sign joins to locations, and ROWNUM five hundred before the ORDER BY. After: COALESCE, a searched CASE, DAYS minus DAYS for a true age, a LEFT OUTER JOIN with the site match in the ON clause, and FETCH FIRST five hundred rows after the sort.
[[PH photo | id=R25c | family=photo | text="The output changed. That's the fix." | photo="Full-bleed: two printed lists side by side on a desk, one with highlighter marks, unreadable text" | kw="two printed lists highlighter; comparing documents desk" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.6;8.4;12.2;16.0 | query="two printed lists highlighter" | fallback="drawn illustration: The output changed. That's the fix. (engine plate, same caption)"]]
Tell the report owner one thing in advance. The old version cut five hundred rows and then sorted them. The new one returns the five hundred most recent, as the title always promised. The output changes, and that change is the fix.

---

## 5. Cognos in four layers

### Part 4: Cognos, the production line, and proof
[[CW chapter_wipe | id=R26 | family=drawn | text="Cognos in four layers" | hold=0.5 | sfx=whoosh | motion="0.6 s ledger-line wipe"]]
[[T05 migration_path | id=R27 | family=drawn | text="Four layers, in order" | steps="Data source connection; Framework model; Native SQL query subjects; Packages and reports" | motion="four stacked layers light one by one from the bottom; a tick lands on each after its test" | beats=1.0;4.6;8.3;11.9;15.6]]
If Maximo data also feeds Cognos Analytics, work in four layers. First the data source connection: create the DB2 connection under the same name, so packages keep finding it. Second the framework model: recheck date versus timestamp, decimal precision and relationships.
[[PH photo | id=R28 | family=photo | text="Let Cognos write the dialect" | photo="Full-bleed: architect's layered drawings on a table, shallow focus" | kw="layered drawings table; blueprints overlay desk" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.2;7.5;10.9;14.3;17.7;21.0;24.4 | query="layered drawings table" | fallback="drawn illustration: Let Cognos write the dialect (engine plate, same caption)"]]
Third, native SQL and pass-through query subjects. They carry ORACLE or SQL SERVER dialect, so rewrite them, or better, replace them with model query subjects and let Cognos generate the dialect. Fourth, republish the packages and run every report with the same prompts on both databases. Data modules follow the same pattern: repoint the connection, reload the metadata, and retest every date calculation.
[[KT kinetic | id=R28b | family=drawn | text="Same prompts. Same totals." | motion="prompt panel duplicates onto two databases; totals match with a green tick" | sfx=tick | beats=0.8;4.0;7.2;10.4;13.6;16.8]]
If you take the Cognos entitlement that comes with the suite instead of your own licence, check its scope first. It is limited to suite data and a small number of authors, and it runs on Cloud Pak for Data, which needs real hardware.

---

## 6. The production line

[[CW chapter_wipe | id=R29 | family=drawn | text="The production line" | hold=0.5 | sfx=whoosh | motion="0.6 s ledger-line wipe"]]
[[T09 chart | id=R30 | family=drawn | text="400 reports through the funnel (synthetic)" | motion="funnel chart: 400 inventoried; 140 retired drop out green; 260 classified; 150 green, 80 amber, 30 red; bars settle" | beats=1.0;4.5;8.1;11.6;15.1;18.7;22.2;25.7;29.3;32.8 | illustrative=true | sfx=tick]]
Converting one report is easy. Four hundred on time needs a production line. Inventory every design and Cognos specification with its owner, last run date and consumers. The REPORT table lists every registered BIRT design with its application, and the usage log adds the run history, so the inventory is a query, not a survey. Then retire before you convert: reports nobody has run in a year, and nobody needs for audit, go first. In most libraries that is a third of the work.
[[T13 checklist | id=R31 | family=slide | text="Green, amber, red" | items="Green: portable already; Amber: mechanical rewrite; Red: logic change (dates, hierarchies, row limits)" | motion="three items tick, each with a colour chip and a count" | sfx=tick | beats=0.8;4.4;8.0;11.6;15.2]]
Classify the rest in three colours. Green is already portable. Amber is a mechanical rewrite. Red is a logic change: date arithmetic, hierarchies, or row limits before the sort. Convert in batches by application area, with one reviewer per batch.
[[PH photo | id=R31b | family=photo | text="Scheduling and output move too" | photo="Full-bleed: office printer tray with printed sheets, soft light" | kw="printer output tray; printed pages tray" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.2;7.6;11.0;14.4;17.8;21.2 | query="printer output tray" | fallback="drawn illustration: Scheduling and output move too (engine plate, same caption)"]]
Include what surrounds the SQL. In the suite, report scheduling, output locations and libraries work differently from a WebSphere server, so list every scheduled report, where its output went, and who received it. Match the BIRT designer version to the runtime of your target release, or designs saved in a newer designer will not deploy.
[[KT kinetic | id=R32 | family=drawn | text="AI drafts. People review. Diffs prove." | motion="three short lines stack; shield icon 'no client data in public tools'" | sfx=tick | beats=0.8;4.7;8.5;12.4]]
AI tools can draft the amber rewrites and save weeks of typing. Keep client data and schemas out of public services, have a person review every rewrite, and let the result comparison decide.

---

## 7. Proof

[[CW chapter_wipe | id=R33 | family=drawn | text="Proof" | hold=0.5 | sfx=whoosh | motion="0.6 s ledger-line wipe"]]
[[T09 chart | id=R34 | family=drawn | text="Parity scoreboard (synthetic)" | motion="paired bars per report, old in slate, new in teal; most pairs match with green ticks; one pair 912 vs 847 flashes red; drill-down shows 65 missing keys" | beats=1.0;4.5;8.1;11.6;15.1;18.6;22.1;25.7;29.2 | illustrative=true | sfx=tick]]
Proof is a diff, not a screenshot. Restore the same backup on both sides, so the data is identical, and run both reports with the same parameters. Run each converted report against the original on a frozen snapshot of the same data. Compare row counts, missing keys, column values, and NULL against empty string. Nine hundred and twelve rows against eight hundred and forty-seven is not a rounding issue.
[[PH photo | id=R34p3 | family=photo | text="The field depends on these lists" | photo="Full-bleed real photo: maintenance technician clipboard plant back view; no identifiable faces, no logos" | kw="maintenance technician clipboard plant back view" | query="maintenance technician clipboard plant back view" | fallback="drawn illustration: technician clipboard" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left"]]
It is sixty-five records to explain.
[[KT kinetic | id=R34b | family=drawn | text="EXCEPT both ways." | motion="two result sets; EXCEPT arrows run left-to-right and right-to-left; leftover rows highlight" | sfx=tick | beats=0.8;4.5;8.3;12.0]]
The quickest diff is set arithmetic: export both result sets to tables and run EXCEPT in both directions. Anything left over is a real difference, with a key you can look up.
[[T08 metric | id=R34c | family=drawn | text="Right rows, 20 minutes: still wrong" | motion="stopwatch counter runs to 20:00 beside a green parity tick; the tick turns amber; a 'run on the read-only standby' tag slides in" | beats=0.8;4.1;7.4;10.6;13.9;17.2 | sfx=tick]]
And time every heavy report on DB2 with realistic data. A report that returns the right rows in twenty minutes while holding locks is still a defect. Move the heavy ones to a read-only standby, so month-end reporting never competes with people closing work orders.
[[T06 matrix | id=R35 | family=slide | text="Four weekly measures" | cols="Measure; Target" | rows="Reports retired / rising; Converted per week / steady; Zero diff at first attempt / 80% after batch one; Diffs open over 5 days / near zero" | motion="grid builds; target cells fill with small sparklines" | beats=1.0;4.3;7.5;10.8;14.0]]
Watch four measures every week: reports retired, reports converted, the share with a zero diff at the first attempt, aiming for eighty per cent after the first batch, and diffs open for more than five working days.
[[PH photo | id=R36 | family=photo | text="Signed on totals, not on looks" | photo="Full-bleed: pen signing a printed page beside a calculator, hands only" | kw="signing document pen calculator; hands sign paper" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.2;7.6;11.0;14.4;17.8;21.2 | query="signing document pen calculator" | fallback="drawn illustration: Signed on totals, not on looks (engine plate, same caption)"]]
Sign-off happens with the report owner, on totals and a handful of spot-checked records, never on whether the layout looks right. Keep the evidence pack: the snapshot date, both row counts, the diff result and the owner's name. When an auditor asks how you know the figures survived the move, that pack is the answer.

---

## 8. Close

### Part 5: Close
[[CW chapter_wipe | id=R37 | family=drawn | text="Close" | hold=0.5 | sfx=whoosh | motion="0.6 s ledger-line wipe"]]
[[KT kinetic | id=R38 | family=drawn | text="Portable. Complete. Proven." | motion="three words punch in on three beats" | sfx=tick | beats=0.8;4.8;8.8;12.8]]
Three things to keep. Portable SQL, not compatibility flags, whether the reports came from ORACLE or SQL SERVER. Saved queries converted along with the reports, because users bring them in through the where parameter.
[[T03 pip | id=R39 | family=drawn | pip=Mei | main="recap list builds; metro line returns with the next station 'What 9.2 really changes' pulsing; a compile error turns red on a Java file" | text="Next: what Maximo Application Suite 9.2 really changes" | motion="Mei PiP lower right; recap builds; next station pulses" | beats=1.0;4.3;7.6;10.9;14.1;17.4;20.7;24.0]]
**MEI:** And every report proven on a frozen snapshot before business users see it. The full cookbook, with every construct side by side, is on scaitechs.com. Next, Mark takes the platform: what Maximo Application Suite 9.2 really changes, starting with Java 25.
[[EC end_card | id=R40 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="Next: What Maximo Application Suite 9.2 Really Changes" | pointers="Playlist: Moving to Maximo Application Suite 9.2; SQL cookbook on scaitechs.com" | disclaimer="General information only, not professional advice. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. IBM Maximo and Cognos are IBM products; Eclipse BIRT is an Eclipse Foundation project." | ai_notice="Mei is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; next tile pulses" | beats=1.5;3.0]]
**MEI:** Thanks for watching. The companies were synthetic and I am AI-generated, so validate with the vendor's documentation and your own tests.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  R04:
    milestones: ["Is BIRT dead?", "No shortcut", "Conversions that lie", "Inside BIRT", "Cognos", "Production line", "Proof"]
  R08:
    branches:
      - {route: "BIRT", note: "Built into Maximo Manage; runtime updated in Manage 9.1"}
      - {route: "Cognos Analytics 12, own licence", note: "Stand-alone server, from Manage 9.0"}
      - {route: "Cognos included with the suite", note: "Scoped to suite data; limited authors"}
      - {route: "Power BI or other tool", note: "On a reporting replica"}
  R11:
    code: |
      db2set DB2_COMPATIBILITY_VECTOR=ORA
      db2stop && db2start
      # NUMBER, VARCHAR2, DATE semantics: only for databases created after this
  R13:
    columns: ["ORACLE", "SQL SERVER", "DB2 portable"]
    rows:
      - ["NVL(a,b)", "ISNULL(a,b)", "COALESCE(a,b)"]
      - ["SYSDATE", "GETDATE()", "CURRENT TIMESTAMP"]
      - ["ROWNUM <= n", "TOP n", "FETCH FIRST n ROWS ONLY"]
      - ["INSTR(s,x)", "CHARINDEX(x,s)", "LOCATE(x,s)"]
      - ["a || b", "a + b", "COALESCE(a,'') || COALESCE(b,'')"]
  R17:
    before: "FROM workorder wo LEFT OUTER JOIN locations l ON l.location = wo.location WHERE l.siteid = 'NORTH'"
    after:  "FROM workorder wo LEFT OUTER JOIN locations l ON l.location = wo.location AND l.siteid = 'NORTH'"
  R19:
    before: "DECODE(status, NULL, 'none', status)"
    wrong:  "CASE status WHEN NULL THEN 'none' ELSE status END"
    right:  "CASE WHEN status IS NULL THEN 'none' ELSE status END"
  R20:
    counters:
      - {label: "Actual age, days", value: 45}
      - {label: "DB2 CURRENT DATE - reportdate", value: 115}
  R25:
    code: |
      // open(): unique aliases
      sqlText = "select wo.description as wo_desc, a.description as asset_desc, l.description as loc_desc ..."
      // fetch(): bind to the alias
      row["wo_desc"] = maximoDataSet.getString("wo_desc");
  R27:
    stages: ["Data source connection", "Framework model", "Native SQL query subjects", "Packages and reports"]
  R30:
    illustrative: true
    stages: {"Inventoried": 400, "Retired": 140, "Green": 150, "Amber": 80, "Red": 30}
  R34:
    illustrative: true
    pairs:
      - {report: "WO cost by site", old: 912, new: 847}
      - {report: "PM compliance", old: 3120, new: 3120}
      - {report: "Stock value", old: 418, new: 418}
  R35:
    columns: ["Measure", "Target"]
    rows: [["Reports retired", "rising"], ["Converted per week", "steady"], ["Zero diff at first attempt", "80% after batch one"], ["Diffs open over 5 working days", "near zero"]]
```
