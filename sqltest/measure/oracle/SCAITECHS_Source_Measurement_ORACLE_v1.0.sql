-- ============================================================================
-- SCAITECHS Source Measurement Kit for Maximo, ORACLE
-- Version 1.0, 23 December 2026
-- ============================================================================
-- READ ONLY: every query only reads. Nothing is created, changed or sent anywhere.
-- Written for ORACLE 11.2 and later.
--
-- What it measures: size, growth, largest tables, attachments, users at the busiest hour, jobs,
--   interfaces and reports in use.
--
-- ORACLE LICENCE WARNING: some views need the paid Diagnostics Pack or Tuning Pack, even if the
--   query works. Examples: AWR, ASH and ADDM data, DBA_HIST views and V$ACTIVE_SESSION_HISTORY.
--   This file uses NONE of them. Do not add them, and do not run AWR or ASH reports, before your
--   licence owner confirms the pack in writing.
--
-- HOW TO USE
-- 1. Use a recent copy of production, or a quiet hour. A copy cannot answer M04, M09 and M13. The
--    file runs all queries: if the line "Load" of one is too heavy for your system, delete that
--    query from your copy of the file first.
-- 2. Connect with a read-only account, then run: ALTER SESSION SET CURRENT_SCHEMA = MAXIMO (write
--    your schema owner in place of MAXIMO).
-- 3. SQL*Plus 12.2 or later writes CSV: SPOOL result1.csv CREATE, then @ and the name of this
--    file, then SPOOL OFF. CREATE never overwrites a file. SQLcl and SQL Developer also work.
-- 4. Copy each result, without its header row, into the sheet with the same number in the
--    workbook. Start in cell A7.
--
-- If one query fails, the others still run. Read the error, then the line "If it fails" above
--   that query. An empty result can mean a missing right or a feature that is off. It is never
--   proof of zero.
-- "CHECK IN YOUR RELEASE" marks names that we could not confirm for every release. M00 tells you
--   if they exist in yours.
-- SIZES are whole MB, times are whole minutes. 1 GB = 1,024 MB. The workbook calculates in GB.
-- LOAD: the line "Load" above each query shows how heavy it is.
--
-- ALREADY ON OUR SITE, NOT REPEATED HERE
-- ORACLE Move Inventory (character sets, links, log volume, code size):
--   https://www.scaitechs.com/library/files/SCAITECHS_ORACLE_Move_Inventory_v1.0.sql
-- Object discovery (unknown tables, views, triggers, code):
--   https://www.scaitechs.com/library/files/SCAITECHS_Object_Discovery_ORACLE_v1.0.sql
-- Doclinks Archive Queries (links and paths of attachments):
--   https://www.scaitechs.com/library/files/SCAITECHS_Doclinks_Archive_Queries_v1.0.sql
-- Access Review Queries (names of users and groups):
--   https://www.scaitechs.com/library/files/SCAITECHS_Access_Review_Queries_v1.0.sql
-- Licence guide (peak by security group): https://www.scaitechs.com/guides-mas92-licensing
-- BIRT and Cognos guide: https://www.scaitechs.com/guides-mas92-birt-cognos-reports
--
-- DISCLAIMER
-- SCAITECHS LTD is independent and not connected with IBM, Oracle or Microsoft. All names are
--   trademarks of their owners. A DBA must check this file and its results on a copy first.
--   Provided as is, without warranty. General information, not professional advice. Examples are
--   invented.
-- PRIVACY: the results hold names of servers, reports and interfaces. Treat them as confidential.
-- ============================================================================

SET DEFINE OFF
SET PAGESIZE 50000 LINESIZE 400 TRIMSPOOL ON FEEDBACK ON
-- The next line needs SQL*Plus 12.2. An older version shows an error and goes on.
SET MARKUP CSV ON

-- ----------------------------------------------------------------------------
-- M00 Check first: are the tables and columns there?
-- Why: Shows which of the queries below can run. Read it before the others.
-- Names: database catalogue.
-- Load: LIGHT. Small tables or the database catalogue.
-- Rights: None beyond SELECT on the Maximo tables. ALL_TAB_COLUMNS lists only what the account
--   may see.
-- If it fails or is empty: All rows MISSING: the current schema is wrong (see step 2 above) or
--   the account has no right. One row MISSING: look up the name in MAXATTRIBUTE, change the query
--   named in USED_BY, or leave it out.
PROMPT ## M00 Check first: are the tables and columns there?
WITH needed AS (
  SELECT 'MAXVARS' AS table_name, 'VARNAME' AS column_name, 'M01' AS used_by FROM dual
  UNION ALL
  SELECT 'MAXVARS', 'VARVALUE', 'M01' FROM dual
  UNION ALL
  SELECT 'WORKORDER', 'REPORTDATE', 'M03' FROM dual
  UNION ALL
  SELECT 'TICKET', 'REPORTDATE', 'M03' FROM dual
  UNION ALL
  SELECT 'WOSTATUS', 'CHANGEDATE', 'M03' FROM dual
  UNION ALL
  SELECT 'LABTRANS', 'TRANSDATE', 'M03' FROM dual
  UNION ALL
  SELECT 'MATUSETRANS', 'TRANSDATE', 'M03' FROM dual
  UNION ALL
  SELECT 'MATRECTRANS', 'TRANSDATE', 'M03' FROM dual
  UNION ALL
  SELECT 'DOCINFO', 'URLTYPE', 'M06' FROM dual
  UNION ALL
  SELECT 'DOCINFO', 'CREATEDATE', 'M06' FROM dual
  UNION ALL
  SELECT 'LOGINTRACKING', 'USERID', 'M07 M08 M10' FROM dual
  UNION ALL
  SELECT 'LOGINTRACKING', 'ATTEMPTDATE', 'M07 M08 M10' FROM dual
  UNION ALL
  SELECT 'LOGINTRACKING', 'ATTEMPTRESULT', 'M07 M08 M10' FROM dual
  UNION ALL
  SELECT 'MAXSESSION', 'SERVERNAME', 'M09' FROM dual
  UNION ALL
  SELECT 'MAXSESSION', 'USERID', 'M09' FROM dual
  UNION ALL
  SELECT 'MAXUSER', 'USERID', 'M10' FROM dual
  UNION ALL
  SELECT 'MAXUSER', 'STATUS', 'M10' FROM dual
  UNION ALL
  SELECT 'MAXUSER', 'TYPE', 'M10' FROM dual
  UNION ALL
  SELECT 'CRONTASKINSTANCE', 'CRONTASKNAME', 'M11' FROM dual
  UNION ALL
  SELECT 'CRONTASKINSTANCE', 'INSTANCENAME', 'M11' FROM dual
  UNION ALL
  SELECT 'CRONTASKINSTANCE', 'SCHEDULE', 'M11' FROM dual
  UNION ALL
  SELECT 'CRONTASKINSTANCE', 'ACTIVE', 'M11' FROM dual
  UNION ALL
  SELECT 'CRONTASKHISTORY', 'CRONTASKNAME', 'M12' FROM dual
  UNION ALL
  SELECT 'CRONTASKHISTORY', 'INSTANCENAME', 'M12' FROM dual
  UNION ALL
  SELECT 'CRONTASKHISTORY', 'STARTTIME', 'M12' FROM dual
  UNION ALL
  SELECT 'CRONTASKHISTORY', 'ENDTIME', 'M12' FROM dual
  UNION ALL
  SELECT 'MAXEXTSYSTEM', 'EXTSYSNAME', 'M14' FROM dual
  UNION ALL
  SELECT 'MAXEXTSYSTEM', 'ENABLED', 'M14' FROM dual
  UNION ALL
  SELECT 'MAXEXTIFACEIN', 'EXTSYSNAME', 'M14' FROM dual
  UNION ALL
  SELECT 'MAXEXTIFACEIN', 'IFACENAME', 'M14' FROM dual
  UNION ALL
  SELECT 'MAXEXTIFACEIN', 'ENABLED', 'M14' FROM dual
  UNION ALL
  SELECT 'MAXEXTIFACEOUT', 'EXTSYSNAME', 'M14' FROM dual
  UNION ALL
  SELECT 'MAXEXTIFACEOUT', 'IFACENAME', 'M14' FROM dual
  UNION ALL
  SELECT 'MAXEXTIFACEOUT', 'ENABLED', 'M14' FROM dual
  UNION ALL
  SELECT 'MAXENDPOINT', 'ENDPOINTNAME', 'M15' FROM dual
  UNION ALL
  SELECT 'MAXENDPOINT', 'HANDLERNAME', 'M15' FROM dual
  UNION ALL
  SELECT 'MAXINTMSGTRK', 'EXTSYSNAME', 'M16' FROM dual
  UNION ALL
  SELECT 'MAXINTMSGTRK', 'IFACENAME', 'M16' FROM dual
  UNION ALL
  SELECT 'MAXINTMSGTRK', 'INITIALDATE', 'M16' FROM dual
  UNION ALL
  SELECT 'REPORT', 'REPORTNAME', 'M17' FROM dual
  UNION ALL
  SELECT 'REPORT', 'APPNAME', 'M17' FROM dual
  UNION ALL
  SELECT 'REPORTUSAGELOG', 'REPORTNAME', 'M17 M18' FROM dual
  UNION ALL
  SELECT 'REPORTUSAGELOG', 'APPNAME', 'M17 M18' FROM dual
  UNION ALL
  SELECT 'REPORTUSAGELOG', 'USERID', 'M17 M18' FROM dual
  UNION ALL
  SELECT 'REPORTUSAGELOG', 'STARTDATE', 'M17 M18' FROM dual
  UNION ALL
  SELECT 'REPORTUSAGELOG', 'ENDDATE', 'M17 M18' FROM dual
)
SELECT n.table_name, n.column_name, n.used_by,
       CASE WHEN EXISTS (SELECT 1 FROM all_tab_columns c
                         WHERE  c.owner = SYS_CONTEXT('USERENV', 'CURRENT_SCHEMA')
                         AND    c.table_name = n.table_name AND c.column_name = n.column_name)
            THEN 'OK' ELSE 'MISSING' END AS state
FROM   needed n
ORDER  BY 4, 1, 2;

-- ----------------------------------------------------------------------------
-- M01 Database and Maximo version
-- Why: Write the version, the date and the environment beside every other figure.
-- Names: MAXVARS is used in published guides.
-- Load: LIGHT. Small tables or the database catalogue.
-- Rights: SELECT on V$VERSION (public by default) and on MAXVARS.
-- If it fails or is empty: Remove the part before or after UNION ALL that fails, and ask the DBA
--   or the Maximo administrator for the value.
PROMPT ## M01 Database and Maximo version
SELECT 'DATABASE VERSION' AS item, MAX(banner) AS item_value
FROM   v$version WHERE banner LIKE 'Oracle%'
UNION ALL
SELECT 'MEASURED AT', TO_CHAR(SYSDATE, 'YYYY-MM-DD HH24:MI') FROM dual
UNION ALL
SELECT 'MAXIMO VERSION', varvalue FROM maxvars WHERE varname = 'MAXUPG';

-- ----------------------------------------------------------------------------
-- M02 Size of the Maximo schema, in MB
-- Why: The space that is allocated to tables, indexes and large objects such as long text. All
--   sizes are whole MB (1 GB = 1,024 MB), so that no decimal sign can go wrong in your
--   spreadsheet.
-- Names: database catalogue.
-- Load: MEDIUM. It reads the sizes of all objects and can take minutes on a large schema. It does
--   not read business data.
-- Rights: SELECT on DBA_SEGMENTS, or SELECT_CATALOG_ROLE.
-- If it fails or is empty: ORA-00942: no right. Connect as the schema owner, read USER_SEGMENTS
--   and remove the line that starts with AND owner. Names that start with BIN$ are dropped
--   objects in the recycle bin: they are left out.
PROMPT ## M02 Size of the Maximo schema, in MB
SELECT CASE WHEN segment_type LIKE 'TABLE%' THEN 'TABLES'
            WHEN segment_type LIKE 'INDEX%' THEN 'INDEXES'
            WHEN segment_type LIKE 'LOB%'   THEN 'LARGE OBJECTS'
            ELSE 'OTHER' END AS area,
       ROUND(SUM(bytes) / 1048576) AS size_mb
FROM   dba_segments
WHERE  segment_name NOT LIKE 'BIN$%'
AND    owner = SYS_CONTEXT('USERENV', 'CURRENT_SCHEMA')
GROUP  BY CASE WHEN segment_type LIKE 'TABLE%' THEN 'TABLES'
            WHEN segment_type LIKE 'INDEX%' THEN 'INDEXES'
            WHEN segment_type LIKE 'LOB%'   THEN 'LARGE OBJECTS'
            ELSE 'OTHER' END
ORDER  BY 1;

-- ----------------------------------------------------------------------------
-- M02B Size of the database files, in MB
-- Why: Files are larger than the data: they hold free space and other schemas. Paste this row
--   under the rows of M02.
-- Names: database catalogue.
-- Load: LIGHT. Small tables or the database catalogue.
-- Rights: SELECT on DBA_DATA_FILES, or SELECT_CATALOG_ROLE.
-- If it fails or is empty: Ask the DBA for this one figure and type it into the workbook.
PROMPT ## M02B Size of the database files, in MB
SELECT 'DATABASE FILES' AS area, ROUND(SUM(bytes) / 1048576) AS size_mb
FROM   dba_data_files;

-- ----------------------------------------------------------------------------
-- M03 Growth: rows added in each year
-- Why: A database keeps no free history of its size. The dates in the business tables show how
--   fast it grows. The workbook turns rows into GB. Rows that were deleted or archived are not
--   seen, so the growth can look too low.
-- Names: public Maximo tables. TRANSDATE and CHANGEDATE: CHECK IN YOUR RELEASE.
-- Load: HEAVY. It reads whole business tables. Run it on a copy. On a live system only in a quiet
--   hour, and only if the DBA agrees.
-- Rights: SELECT on the six tables.
-- If it fails or is empty: Delete the two lines of a table that is missing, together with one
--   UNION ALL. Add your own large history tables in the same way.
PROMPT ## M03 Growth: rows added in each year
SELECT 'WORKORDER' AS table_name, EXTRACT(YEAR FROM reportdate) AS year_added, COUNT(*) AS rows_added
FROM   workorder GROUP BY EXTRACT(YEAR FROM reportdate)
UNION ALL
SELECT 'TICKET', EXTRACT(YEAR FROM reportdate), COUNT(*)
FROM   ticket GROUP BY EXTRACT(YEAR FROM reportdate)
UNION ALL
SELECT 'WOSTATUS', EXTRACT(YEAR FROM changedate), COUNT(*)
FROM   wostatus GROUP BY EXTRACT(YEAR FROM changedate)
UNION ALL
SELECT 'LABTRANS', EXTRACT(YEAR FROM transdate), COUNT(*)
FROM   labtrans GROUP BY EXTRACT(YEAR FROM transdate)
UNION ALL
SELECT 'MATUSETRANS', EXTRACT(YEAR FROM transdate), COUNT(*)
FROM   matusetrans GROUP BY EXTRACT(YEAR FROM transdate)
UNION ALL
SELECT 'MATRECTRANS', EXTRACT(YEAR FROM transdate), COUNT(*)
FROM   matrectrans GROUP BY EXTRACT(YEAR FROM transdate)
ORDER  BY 1, 2;

-- ----------------------------------------------------------------------------
-- M04 Growth: size of the full backups in each month
-- Why: A second source for growth, if the database remembers its backups. It covers the whole
--   database, not only the Maximo schema.
-- Names: database catalogue.
-- Load: LIGHT. Small tables or the database catalogue.
-- Rights: SELECT on V$RMAN_BACKUP_JOB_DETAILS, or SELECT_CATALOG_ROLE.
-- If it fails or is empty: No rows: backups are made without RMAN, as incremental backups, or on
--   another copy, or the control file has forgotten them. Ask the backup team.
PROMPT ## M04 Growth: size of the full backups in each month
SELECT TO_CHAR(TRUNC(start_time, 'MM'), 'YYYY-MM-DD') AS month_start,
       ROUND(MAX(input_bytes) / 1048576) AS size_mb
FROM   v$rman_backup_job_details
WHERE  input_type = 'DB FULL'
AND    status LIKE 'COMPLETED%'
GROUP  BY TRUNC(start_time, 'MM')
ORDER  BY 1;

-- ----------------------------------------------------------------------------
-- M05 The 30 largest tables, with their indexes and large objects
-- Why: The largest tables decide how long the copy takes. ROWS_ESTIMATE is only as good as the
--   last statistics run.
-- Names: database catalogue.
-- Load: MEDIUM. It reads the sizes of all objects and can take minutes on a large schema. It does
--   not read business data.
-- Rights: SELECT on DBA_SEGMENTS, DBA_INDEXES, DBA_LOBS and DBA_TABLES, or SELECT_CATALOG_ROLE.
-- If it fails or is empty: ORA-00942: no right. Connect as the schema owner, write USER_ in place
--   of DBA_ and remove the owner conditions.
PROMPT ## M05 The 30 largest tables, with their indexes and large objects
WITH seg AS (
  SELECT segment_name, segment_type, SUM(bytes) AS b
  FROM   dba_segments
  WHERE  segment_name NOT LIKE 'BIN$%'
  AND    owner = SYS_CONTEXT('USERENV', 'CURRENT_SCHEMA')
  GROUP  BY segment_name, segment_type
),
part AS (
  SELECT segment_name AS table_name, b AS data_b, 0 AS index_b, 0 AS lob_b
  FROM   seg WHERE segment_type LIKE 'TABLE%'
  UNION ALL
  SELECT i.table_name, 0, CASE WHEN s.segment_type LIKE 'LOB%' THEN 0 ELSE s.b END,
         CASE WHEN s.segment_type LIKE 'LOB%' THEN s.b ELSE 0 END
  FROM   seg s
  JOIN   dba_indexes i ON i.owner = SYS_CONTEXT('USERENV', 'CURRENT_SCHEMA') AND i.index_name = s.segment_name
  WHERE  s.segment_type NOT LIKE 'TABLE%'
  UNION ALL
  SELECT l.table_name, 0, 0, s.b
  FROM   seg s
  JOIN   dba_lobs l ON l.owner = SYS_CONTEXT('USERENV', 'CURRENT_SCHEMA') AND l.segment_name = s.segment_name
),
total AS (
  SELECT table_name, SUM(data_b) AS data_b, SUM(index_b) AS index_b, SUM(lob_b) AS lob_b,
         ROW_NUMBER() OVER (ORDER BY SUM(data_b + index_b + lob_b) DESC, table_name) AS rn
  FROM   part
  WHERE  table_name NOT LIKE 'BIN$%'
  GROUP  BY table_name
)
SELECT x.table_name, t.num_rows AS rows_estimate,
       ROUND(x.data_b / 1048576) AS data_mb, ROUND(x.index_b / 1048576) AS index_mb,
       ROUND(x.lob_b / 1048576) AS lob_mb,
       ROUND((x.data_b + x.index_b + x.lob_b) / 1048576) AS total_mb
FROM   total x
LEFT   JOIN dba_tables t ON t.owner = SYS_CONTEXT('USERENV', 'CURRENT_SCHEMA') AND t.table_name = x.table_name
WHERE  x.rn <= 30
ORDER  BY x.rn;

-- ----------------------------------------------------------------------------
-- M06 Attachments: documents by type and year
-- Why: Counts the documents that Maximo knows. The files are outside the database, so SQL cannot
--   measure them: use the folder command in the workbook.
-- Names: DOCINFO, URLTYPE and CREATEDATE are used in published scripts.
-- Load: MEDIUM. It reads a whole log or history table, which can be large. Prefer a copy or a
--   quiet hour. Stop it if it runs longer than the DBA allows.
-- Rights: SELECT on DOCINFO.
-- If it fails or is empty: Leave out the year if CREATEDATE is missing. For links, paths and
--   documents that no record uses, run the Doclinks Archive Queries (address above).
PROMPT ## M06 Attachments: documents by type and year
SELECT COALESCE(urltype, '(empty)') AS url_type, EXTRACT(YEAR FROM createdate) AS year_created, COUNT(*) AS documents
FROM   docinfo
GROUP  BY COALESCE(urltype, '(empty)'), EXTRACT(YEAR FROM createdate)
ORDER  BY 1, 2;

-- ----------------------------------------------------------------------------
-- M07 Is login tracking on, and since when?
-- Why: M08 and M10 are only as good as this table. A short or old period means: switch login
--   tracking on, wait for a month end and measure again.
-- Names: LOGINTRACKING is described by IBM Support and used in published guides.
-- Load: MEDIUM. It reads a whole log or history table, which can be large. Prefer a copy or a
--   quiet hour. Stop it if it runs longer than the DBA allows.
-- Rights: SELECT on LOGINTRACKING.
-- If it fails or is empty: No rows: login tracking is off. In Maximo 7.6, Security Controls
--   (Users or Security Groups application) switches it on. Use M09 in the meantime.
PROMPT ## M07 Is login tracking on, and since when?
SELECT attemptresult AS attempt_result, COUNT(*) AS rows_found,
       TO_CHAR(MIN(attemptdate), 'YYYY-MM-DD HH24:MI') AS first_seen, TO_CHAR(MAX(attemptdate), 'YYYY-MM-DD HH24:MI') AS last_seen
FROM   logintracking
GROUP  BY attemptresult
ORDER  BY 1;

-- ----------------------------------------------------------------------------
-- M08 Users at the busiest hour, last 35 days
-- Why: One row for each hour with at least one user. A user counts once in an hour. A session
--   ends at LOGOUT or RESTART, 30 minutes after TIMEOUT or SYSLOGOUT, at the next LOGIN, or after
--   8 hours. One day more is read, so that sessions from before the first hour count. The result
--   is usually a little high. It can be a little low when one person has two sessions open at the
--   same time.
-- Names: LOGINTRACKING as in M07.
-- Load: MEDIUM. It reads a whole log or history table, which can be large. Prefer a copy or a
--   quiet hour. Stop it if it runs longer than the DBA allows.
-- Rights: SELECT on LOGINTRACKING.
-- If it fails or is empty: Another result value in M07: add it to the list. Slow: write 15 in
--   place of 36, 14 in place of 35 and 360 in place of 864. For peaks by security group and by 15
--   minutes, use the query of the licence guide (address above). To leave out integration
--   accounts, add AND userid NOT IN ('NAME1', 'NAME2') after the date condition.
PROMPT ## M08 Users at the busiest hour, last 35 days
WITH ev AS (
  SELECT userid, attemptdate, attemptresult,
         LEAD(attemptdate) OVER (PARTITION BY userid
           ORDER BY attemptdate, CASE WHEN attemptresult = 'LOGIN' THEN 1 ELSE 0 END) AS next_date,
         LEAD(attemptresult) OVER (PARTITION BY userid
           ORDER BY attemptdate, CASE WHEN attemptresult = 'LOGIN' THEN 1 ELSE 0 END) AS next_result
  FROM   logintracking
  WHERE  attemptresult IN ('LOGIN', 'LOGOUT', 'TIMEOUT', 'SYSLOGOUT', 'RESTART')
  AND    attemptdate >= TRUNC(SYSDATE) - 36
),
sessions AS (
  SELECT userid, attemptdate AS start_time,
         CASE WHEN next_result IN ('LOGOUT', 'RESTART')    THEN next_date
              WHEN next_result IN ('TIMEOUT', 'SYSLOGOUT') THEN next_date + NUMTODSINTERVAL(30, 'MINUTE')
              WHEN next_date < attemptdate + NUMTODSINTERVAL(8, 'HOUR') THEN next_date
              ELSE attemptdate + NUMTODSINTERVAL(8, 'HOUR') END AS end_time
  FROM   ev
  WHERE  attemptresult = 'LOGIN'
),
slots AS (
  SELECT TRUNC(SYSDATE) - 35 + NUMTODSINTERVAL(n, 'HOUR') AS slot_start
  FROM   (SELECT LEVEL - 1 AS n FROM dual CONNECT BY LEVEL <= 864) q
)
SELECT TO_CHAR(s.slot_start, 'YYYY-MM-DD HH24:MI') AS hour_start,
       COUNT(DISTINCT x.userid) AS users_signed_in,
       SUM(CASE WHEN x.start_time >= s.slot_start THEN 1 ELSE 0 END) AS sign_ins
FROM   slots s
JOIN   sessions x ON x.start_time < s.slot_start + NUMTODSINTERVAL(1, 'HOUR')
                 AND x.end_time   > s.slot_start
WHERE  s.slot_start <= SYSDATE
GROUP  BY s.slot_start
ORDER  BY 1;

-- ----------------------------------------------------------------------------
-- M09 Sessions open at this moment
-- Why: A cross-check for M08. Run it at a busy time on the live system, or have a scheduler
--   outside Maximo run it every five minutes.
-- Names: MAXSESSION is used in published guides. Columns: CHECK IN YOUR RELEASE.
-- Load: LIGHT. Small tables or the database catalogue.
-- Rights: SELECT on MAXSESSION.
-- If it fails or is empty: Always small or empty on a restored copy. If your release has the
--   ACTIVE and ISSYSTEM columns, add WHERE active = 1 AND issystem = 0 to leave out closed and
--   system sessions.
PROMPT ## M09 Sessions open at this moment
SELECT servername AS server_name, COUNT(*) AS sessions, COUNT(DISTINCT userid) AS users_now
FROM   maxsession
GROUP  BY servername
ORDER  BY 1;

-- ----------------------------------------------------------------------------
-- M10 User accounts and real use
-- Why: Names compared with people who really signed in.
-- Names: MAXUSER and LOGINTRACKING are used in published scripts.
-- Load: MEDIUM. It reads a whole log or history table, which can be large. Prefer a copy or a
--   quiet hour. Stop it if it runs longer than the DBA allows.
-- Rights: SELECT on MAXUSER and LOGINTRACKING.
-- If it fails or is empty: SIGNED_IN_90_DAYS is 0 everywhere: login tracking is off or sign-in is
--   recorded in another place. For the list of names, use the Access Review Queries (address
--   above). It holds personal data, this query does not.
PROMPT ## M10 User accounts and real use
SELECT mu.status AS account_status, mu.type AS user_type, COUNT(*) AS accounts, COUNT(l.userid) AS signed_in_90_days
FROM   maxuser mu
LEFT   JOIN (SELECT DISTINCT userid FROM logintracking
             WHERE  attemptresult = 'LOGIN' AND attemptdate >= SYSDATE - 90) l ON l.userid = mu.userid
GROUP  BY mu.status, mu.type
ORDER  BY 1, 2;

-- ----------------------------------------------------------------------------
-- M11 Scheduled jobs of Maximo (cron tasks)
-- Why: The jobs that need an owner and a time slot on the new platform. Escalations and scheduled
--   reports run as cron tasks too.
-- Names: CRONTASKINSTANCE is used in published guides.
-- Load: LIGHT. Small tables or the database catalogue.
-- Rights: SELECT on CRONTASKINSTANCE.
-- If it fails or is empty: Ask the Maximo administrator for a list from the Cron Task Setup
--   application.
PROMPT ## M11 Scheduled jobs of Maximo (cron tasks)
SELECT crontaskname AS cron_task, instancename AS instance_name, schedule, active
FROM   crontaskinstance
ORDER  BY 1, 2;

-- ----------------------------------------------------------------------------
-- M12 Run time of the cron tasks, last 30 days
-- Why: Long and frequent jobs shape the load at night and may need their own server group. Whole
--   minutes: 0 means less than half a minute, or no end time.
-- Names: CRONTASKHISTORY is used in a published guide. Columns and row types: CHECK IN YOUR
--   RELEASE.
-- Load: MEDIUM. It reads a whole log or history table, which can be large. Prefer a copy or a
--   quiet hour. Stop it if it runs longer than the DBA allows.
-- Rights: SELECT on CRONTASKHISTORY.
-- If it fails or is empty: No rows: history is switched off or was cleaned. Some releases also
--   store start and stop events as rows, with an ACTIVITY column: read a few rows first and
--   filter if needed.
PROMPT ## M12 Run time of the cron tasks, last 30 days
SELECT crontaskname AS cron_task, instancename AS instance_name, COUNT(*) AS runs,
       ROUND(COALESCE(SUM((endtime - starttime) * 1440), 0)) AS total_minutes,
       ROUND(COALESCE(MAX((endtime - starttime) * 1440), 0)) AS longest_minutes
FROM   crontaskhistory
WHERE  starttime >= SYSDATE - 30
GROUP  BY crontaskname, instancename
ORDER  BY 4 DESC, 1, 2;

-- ----------------------------------------------------------------------------
-- M13 Jobs inside the database
-- Why: Jobs that Maximo does not know. They stop on the day of the move if nobody lists them.
-- Names: database catalogue.
-- Load: LIGHT. Small tables or the database catalogue.
-- Rights: SELECT on DBA_SCHEDULER_JOBS, or SELECT_CATALOG_ROLE.
-- If it fails or is empty: Use USER_SCHEDULER_JOBS as the schema owner. This list has only the
--   jobs of the Maximo schema. Old databases can also have jobs in DBA_JOBS: ask the DBA. The
--   Move Inventory (address above) shows database links and other schemas. Ask also about jobs of
--   other owners and of the operating system.
PROMPT ## M13 Jobs inside the database
SELECT job_name, CASE WHEN enabled = 'TRUE' THEN 'YES' ELSE 'NO' END AS enabled,
       TO_CHAR(last_start_date, 'YYYY-MM-DD HH24:MI') AS last_run
FROM   dba_scheduler_jobs
WHERE  owner = SYS_CONTEXT('USERENV', 'CURRENT_SCHEMA')
ORDER  BY 1;

-- ----------------------------------------------------------------------------
-- M14 Interfaces: external systems
-- Why: The systems that the integration framework knows, with the number of enabled inbound
--   services and outbound channels.
-- Names: table names are typical of Maximo 7.6 and used in published guides. Columns: CHECK IN
--   YOUR RELEASE.
-- Load: LIGHT. Small tables or the database catalogue.
-- Rights: SELECT on MAXEXTSYSTEM, MAXEXTIFACEIN and MAXEXTIFACEOUT.
-- If it fails or is empty: Export the list from the External Systems application. Programs that
--   read the database or call the REST API are NOT here: ask for the web server log and the list
--   of database logins.
PROMPT ## M14 Interfaces: external systems
SELECT s.extsysname AS external_system, s.enabled,
       (SELECT COUNT(*) FROM maxextifacein i  WHERE i.extsysname = s.extsysname AND i.enabled = 1) AS services_in,
       (SELECT COUNT(*) FROM maxextifaceout o WHERE o.extsysname = s.extsysname AND o.enabled = 1) AS channels_out
FROM   maxextsystem s
ORDER  BY 1;

-- ----------------------------------------------------------------------------
-- M15 Interfaces: end points
-- Why: The technical way out: web service, file, queue, interface table. File and queue handlers
--   need a new design in containers. The query reads no address and no password, on purpose.
-- Names: MAXENDPOINT is named in published guides. HANDLERNAME: CHECK IN YOUR RELEASE.
-- Load: LIGHT. Small tables or the database catalogue.
-- Rights: SELECT on MAXENDPOINT.
-- If it fails or is empty: Export the list from the End Points application. Never copy the
--   properties of an end point into the workbook: they can hold secrets.
PROMPT ## M15 Interfaces: end points
SELECT endpointname AS endpoint_name, handlername AS handler_name
FROM   maxendpoint
ORDER  BY 2, 1;

-- ----------------------------------------------------------------------------
-- M16 Interfaces: messages in the last 30 days
-- Why: The volume that the new integration layer must carry, and its busiest hour.
-- Names: MAXINTMSGTRK is named in published guides. All columns: CHECK IN YOUR RELEASE.
-- Load: MEDIUM. It reads a whole log or history table, which can be large. Prefer a copy or a
--   quiet hour. Stop it if it runs longer than the DBA allows.
-- Rights: SELECT on MAXINTMSGTRK.
-- If it fails or is empty: No rows: message tracking is off for these interfaces, which does not
--   mean that there are no messages. Ask for the counts of the queue or of the other system.
PROMPT ## M16 Interfaces: messages in the last 30 days
SELECT external_system, interface_name, SUM(messages) AS messages, MAX(messages) AS max_in_one_hour
FROM  (SELECT extsysname AS external_system, ifacename AS interface_name,
              TRUNC(initialdate, 'HH24') AS msg_hour, COUNT(*) AS messages
       FROM   maxintmsgtrk
       WHERE  initialdate >= SYSDATE - 30
       GROUP  BY extsysname, ifacename, TRUNC(initialdate, 'HH24')) h
GROUP  BY external_system, interface_name
ORDER  BY 3 DESC, 1, 2;

-- ----------------------------------------------------------------------------
-- M17 Reports in use, last 12 months
-- Why: Reports with 0 runs are candidates to retire, not proof. A yearly report for an authority
--   may be among them.
-- Names: REPORT and REPORTUSAGELOG are used in published guides. Date columns: CHECK IN YOUR
--   RELEASE.
-- Load: MEDIUM. It reads a whole log or history table, which can be large. Prefer a copy or a
--   quiet hour. Stop it if it runs longer than the DBA allows.
-- Rights: SELECT on REPORT and REPORTUSAGELOG.
-- If it fails or is empty: Only zeros: usage logging is off. Runs through REST may not be logged.
--   If STARTDATE is missing, look up the date column in MAXATTRIBUTE. For security and schedules,
--   see the BIRT and Cognos guide (address above).
PROMPT ## M17 Reports in use, last 12 months
SELECT r.reportname AS report_name, r.appname AS application_name, COUNT(u.reportname) AS runs,
       COUNT(DISTINCT u.userid) AS run_by_users, TO_CHAR(MAX(u.startdate), 'YYYY-MM-DD HH24:MI') AS last_run
FROM   report r
LEFT   JOIN reportusagelog u ON u.reportname = r.reportname AND u.appname = r.appname
                            AND u.startdate >= ADD_MONTHS(SYSDATE, -12)
GROUP  BY r.reportname, r.appname
ORDER  BY 3 DESC, 1, 2;

-- ----------------------------------------------------------------------------
-- M18 Reports by hour, last 35 days
-- Why: Heavy reports in the busiest hour decide the report servers. All minutes of a run belong
--   to the hour in which it started. 60 or more means that reports overlap, or that one report
--   ran for a long time.
-- Names: as for M17.
-- Load: MEDIUM. It reads a whole log or history table, which can be large. Prefer a copy or a
--   quiet hour. Stop it if it runs longer than the DBA allows.
-- Rights: SELECT on REPORTUSAGELOG.
-- If it fails or is empty: As for M17.
PROMPT ## M18 Reports by hour, last 35 days
SELECT TO_CHAR(hour_start, 'YYYY-MM-DD HH24:MI') AS hour_start, COUNT(*) AS report_runs,
       ROUND(COALESCE(SUM(run_minutes), 0)) AS run_minutes
FROM  (SELECT TRUNC(startdate, 'HH24') AS hour_start,
              (enddate - startdate) * 1440 AS run_minutes
       FROM   reportusagelog
       WHERE  startdate >= SYSDATE - 35) h
GROUP  BY hour_start
ORDER  BY 1;

PROMPT ## End of the kit: 20 steps, 20 queries, 0 without a query
