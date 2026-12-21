---
clearance: public
title: MAS92_Ep02 short and reel scripts v1.1
episode: MAS92_Ep02
presenter: Mei
voice: Gemini Aoede (Gemini Flash TTS, free tier)
source_script: MAS92_Ep02_Script_v2.2.md | 1Fz32qJjMJXv66t4x62cMjcsmW6QkcU84
source_mode: adapted from R01 SHORT/REEL
version: v1.1
supersedes: MAS92_Ep02_ShortReel_v1.md (J07_SHORTS_REELS_v1)
author: Flavio Negri
date: 2026-12-21
end_card_disclaimer: General information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures are synthetic.
challengers: none in these cut-downs; if added, write [FRENCH CHALLENGER] or [SPANISH CHALLENGER] only
---
# Moving BIRT and Cognos Reports to DB2: A SQL Dialect Cookbook for ORACLE and SQL SERVER

## SHORT
PRESENTER: Mei
HOOK: The most dangerous report after a DB2 move is the one that runs.
NARRATION:
I'm Mei, the Academy's AI presenter for data, analytics and reporting. When Maximo reports move from ORACLE or SQL SERVER to DB2, the ones that fail to compile are the easy ones. The dangerous ones run, look fine, and return the wrong rows, and nobody notices until a manager questions a monthly figure.

The first trap is outer joins. When you rewrite the ORACLE plus sign as a LEFT OUTER JOIN, a filter on the optional table belongs in the ON clause. Put it in the WHERE clause and the outer join silently becomes an inner join. In one synthetic example, a monthly cost report showed labour costs down seven per cent, because every work order without a location had vanished, and a result-set diff found the cause in minutes.

The second trap is dates. On DB2, current date minus a date returns a packed duration, not a count of days, so a job forty-five days old showed as one hundred and fifteen. The fix is the DAYS function on each date, subtracted one from the other, and a library-wide search found eleven more reports with the same pattern.

The third trap is hiding outside the report. A report ran perfectly from Report Administration and failed from the work order list, because the where parameter carried a public saved query that still used NVL. So convert the saved queries as well as the reports, and test every report from the places users actually launch it, not only from Report Administration.

Compatibility flags will not save you either, because the important ORACLE features only apply when the database is first created, and DB2 has no SQL SERVER compatibility mode. Rewrite in portable SQL, diff every report on a frozen snapshot, and never accept that it ran as proof. The article on the topic page at scaitechs.com has the full cookbook. General information only, and every example here is synthetic.

That is the short version, and in the full video I go through every step with a synthetic worked example.
SCREEN: cards
HEADING: Reports that run and still lie
- Outer join | Optional-table filter belongs in ON, not WHERE | belongs in the ON clause
- Dates | Use DAYS minus DAYS for a day count | a packed duration
- Saved queries | They arrive through the where parameter | the where parameter

## REEL
PRESENTER: Mei
HOOK: Your report ran, and it is still wrong.
NARRATION:
I'm Mei, and here is a DB2 report trap that never raises an error. You rewrite the ORACLE plus sign as a LEFT OUTER JOIN, and you leave the site filter in the WHERE clause. That one line silently turns the outer join into an inner join, and every work order without a location disappears. In one synthetic example, labour costs dropped seven per cent overnight, and nobody saw an error. The fix is to move the filter on the optional table into the ON clause. The habit that catches it is to diff every report on a frozen snapshot and never accept that it ran as proof. The full cookbook is on the topic page at scaitechs.com.
I cover the rest in the full video, so watch that next.
SCREEN: code2
HEADING: WHERE versus ON
- Wrong | Site filter in WHERE turns the join inner | turns the outer join into an
- Right | Site filter inside the ON clause | into the ON clause

## PRONUNCIATION
TERM | spoken as
Mei | May
AI | A I
SCAITECHS | Sky Tecks
scaitechs.com | Sky Tecks dot com
DB2 | D B two
ORACLE | or-uh-kul
SQL SERVER | sequel server
SQL | sequel
BIRT | burt
Cognos | COG-noss
COALESCE | co-a-LESS
DECODE | dee-code
NVL | N V L
ISNULL | is null
GETDATE | get date
DATEADD | date add
INSTR | in string
CHARINDEX | char index
ROWNUM | row num
ROW_NUMBER | row number
CTE | C T E
JDBC | J D B C
DBA | D B A
T-SQL | T sequel
LOCANCESTOR | loc ancestor
ASSETANCESTOR | asset ancestor
Maximo Application Suite 9.2 | Maximo Application Suite nine point two
go-live | go live

## CHANGES (peer review P4, 2026-12-21)
- Compatibility sentence made precise (DB2 has no SQL SERVER compatibility mode)
- Reel: presenter no longer claims personal experience
- Source script moved to MAS92_Ep02_Script_v2.2.md
