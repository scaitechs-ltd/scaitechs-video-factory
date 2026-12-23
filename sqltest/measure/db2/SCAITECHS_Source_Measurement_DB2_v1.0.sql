-- ============================================================================
-- SCAITECHS Source Measurement Kit for Maximo, DB2
-- Version 1.0, 23 December 2026
-- ============================================================================
-- READ ONLY: every query only reads. Nothing is created, changed or sent anywhere.
-- Written for DB2 for Linux, UNIX and Windows, 10.5 and later.
--
-- What it measures: size, growth, largest tables, attachments, users at the busiest hour, jobs,
--   interfaces and reports in use.
--
-- HOW TO USE
-- 1. Use a recent copy of production, or a quiet hour. A copy cannot answer M09. The file runs
--    all queries: if the line "Load" of one is too heavy for your system, delete that query from
--    your copy of the file first.
-- 2. Connect with a read-only account, then run: SET CURRENT SCHEMA = 'MAXIMO' (write your schema
--    owner in place of MAXIMO).
-- 3. In a graphical SQL client, run one query at a time and copy the grid. On the command line:
--    db2 -tf and the name of this file.
-- 4. Copy each result, without its header row, into the sheet with the same number in the
--    workbook. Start in cell A7.
--
-- If one query fails, the others still run. Read the error, then the line "If it fails" above
--   that query. An empty result can mean a missing right or a feature that is off. It is never
--   proof of zero.
-- "CHECK IN YOUR RELEASE" marks names that we could not confirm for every release. M00 tells you
--   if they exist in yours.
-- SIZES are whole MB, times are whole minutes. 1 GB = 1,024 MB. The workbook calculates in GB.
-- LOCKS: on a live system a reading query can wait for, or slow down, people who save records.
--   This depends on your isolation level. The line "Load" shows how heavy each query is.
--
-- ALREADY ON OUR SITE, NOT REPEATED HERE
-- Object discovery (unknown tables, views, triggers, code):
--   https://www.scaitechs.com/library/files/SCAITECHS_Object_Discovery_DB2_v1.0.sql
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

-- ----------------------------------------------------------------------------
-- M00 Check first: are the tables and columns there?
-- Why: Shows which of the queries below can run. Read it before the others.
-- Names: database catalogue.
-- Load: LIGHT. Small tables or the database catalogue.
-- Rights: SELECT on SYSCAT.COLUMNS (public by default). It does not check your SELECT rights.
-- If it fails or is empty: All rows MISSING: the current schema is wrong (see step 2 above). One
--   row MISSING: look up the name in MAXATTRIBUTE, change the query named in USED_BY, or leave it
--   out.
VALUES '## M00 Check first: are the tables and columns there?';
WITH needed AS (
  SELECT 'MAXVARS' AS table_name, 'VARNAME' AS column_name, 'M01' AS used_by FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXVARS', 'VARVALUE', 'M01' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'WORKORDER', 'REPORTDATE', 'M03' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'TICKET', 'REPORTDATE', 'M03' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'WOSTATUS', 'CHANGEDATE', 'M03' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'LABTRANS', 'TRANSDATE', 'M03' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MATUSETRANS', 'TRANSDATE', 'M03' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MATRECTRANS', 'TRANSDATE', 'M03' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'DOCINFO', 'URLTYPE', 'M06' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'DOCINFO', 'CREATEDATE', 'M06' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'LOGINTRACKING', 'USERID', 'M07 M08 M10' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'LOGINTRACKING', 'ATTEMPTDATE', 'M07 M08 M10' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'LOGINTRACKING', 'ATTEMPTRESULT', 'M07 M08 M10' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXSESSION', 'SERVERNAME', 'M09' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXSESSION', 'USERID', 'M09' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXUSER', 'USERID', 'M10' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXUSER', 'STATUS', 'M10' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXUSER', 'TYPE', 'M10' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'CRONTASKINSTANCE', 'CRONTASKNAME', 'M11' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'CRONTASKINSTANCE', 'INSTANCENAME', 'M11' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'CRONTASKINSTANCE', 'SCHEDULE', 'M11' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'CRONTASKINSTANCE', 'ACTIVE', 'M11' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'CRONTASKHISTORY', 'CRONTASKNAME', 'M12' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'CRONTASKHISTORY', 'INSTANCENAME', 'M12' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'CRONTASKHISTORY', 'STARTTIME', 'M12' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'CRONTASKHISTORY', 'ENDTIME', 'M12' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXEXTSYSTEM', 'EXTSYSNAME', 'M14' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXEXTSYSTEM', 'ENABLED', 'M14' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXEXTIFACEIN', 'EXTSYSNAME', 'M14' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXEXTIFACEIN', 'IFACENAME', 'M14' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXEXTIFACEIN', 'ENABLED', 'M14' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXEXTIFACEOUT', 'EXTSYSNAME', 'M14' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXEXTIFACEOUT', 'IFACENAME', 'M14' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXEXTIFACEOUT', 'ENABLED', 'M14' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXENDPOINT', 'ENDPOINTNAME', 'M15' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXENDPOINT', 'HANDLERNAME', 'M15' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXINTMSGTRK', 'EXTSYSNAME', 'M16' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXINTMSGTRK', 'IFACENAME', 'M16' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'MAXINTMSGTRK', 'INITIALDATE', 'M16' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'REPORT', 'REPORTNAME', 'M17' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'REPORT', 'APPNAME', 'M17' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'REPORTUSAGELOG', 'REPORTNAME', 'M17 M18' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'REPORTUSAGELOG', 'APPNAME', 'M17 M18' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'REPORTUSAGELOG', 'USERID', 'M17 M18' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'REPORTUSAGELOG', 'STARTDATE', 'M17 M18' FROM sysibm.sysdummy1
  UNION ALL
  SELECT 'REPORTUSAGELOG', 'ENDDATE', 'M17 M18' FROM sysibm.sysdummy1
)
SELECT n.table_name, n.column_name, n.used_by,
       CASE WHEN EXISTS (SELECT 1 FROM syscat.columns c
                         WHERE  c.tabschema = CURRENT SCHEMA
                         AND    c.tabname = n.table_name AND c.colname = n.column_name)
            THEN 'OK' ELSE 'MISSING' END AS state
FROM   needed n
ORDER  BY 4, 1, 2;

-- ----------------------------------------------------------------------------
-- M01 Database and Maximo version
-- Why: Write the version, the date and the environment beside every other figure.
-- Names: MAXVARS is used in published guides.
-- Load: LIGHT. Small tables or the database catalogue.
-- Rights: SELECT on SYSIBMADM.ENV_INST_INFO and on MAXVARS.
-- If it fails or is empty: Remove the part before or after UNION ALL that fails, and ask the DBA
--   or the Maximo administrator for the value.
VALUES '## M01 Database and Maximo version';
SELECT 'DATABASE VERSION' AS item, CAST(service_level AS VARCHAR(254)) AS item_value
FROM   sysibmadm.env_inst_info
UNION ALL
SELECT 'MEASURED AT', VARCHAR_FORMAT(CURRENT TIMESTAMP, 'YYYY-MM-DD HH24:MI') FROM sysibm.sysdummy1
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
-- Rights: EXECUTE on SYSPROC.ADMIN_GET_TAB_INFO, or DATAACCESS, SQLADM or DBADM. It can take
--   minutes on a large schema.
-- If it fails or is empty: SQL0551N: ask the DBA for the right. Without it, ask for the size of
--   the tablespaces. Range-partitioned tables: the function leaves out indexes that are not
--   partitioned, so the figure is too low. Add them from ADMIN_GET_INDEX_INFO.
VALUES '## M02 Size of the Maximo schema, in MB';
WITH t AS (
  SELECT SUM(data_object_p_size + col_object_p_size) AS data_kb,
         SUM(index_object_p_size) AS index_kb,
         SUM(long_object_p_size + lob_object_p_size + xml_object_p_size) AS lob_kb
  FROM   TABLE(SYSPROC.ADMIN_GET_TAB_INFO(CURRENT SCHEMA, CAST(NULL AS VARCHAR(128)))) AS i
)
SELECT 'TABLES' AS area, CAST(ROUND(data_kb / 1024.0, 0) AS BIGINT) AS size_mb FROM t
UNION ALL
SELECT 'INDEXES', CAST(ROUND(index_kb / 1024.0, 0) AS BIGINT) FROM t
UNION ALL
SELECT 'LARGE OBJECTS', CAST(ROUND(lob_kb / 1024.0, 0) AS BIGINT) FROM t
ORDER  BY 1;

-- ----------------------------------------------------------------------------
-- M02B Size of the database files, in MB
-- Why: Files are larger than the data: they hold free space and other schemas. Paste this row
--   under the rows of M02.
-- Names: database catalogue.
-- Load: LIGHT. Small tables or the database catalogue.
-- Rights: EXECUTE on SYSPROC.MON_GET_TABLESPACE, or DATAACCESS, SQLADM or DBADM.
-- If it fails or is empty: Ask the DBA for this one figure and type it into the workbook.
VALUES '## M02B Size of the database files, in MB';
SELECT 'DATABASE FILES' AS area,
       SUM(CAST(tbsp_total_pages AS BIGINT) * tbsp_page_size) / 1048576 AS size_mb
FROM   TABLE(SYSPROC.MON_GET_TABLESPACE(CAST(NULL AS VARCHAR(128)), -1)) AS t
WHERE  tbsp_content_type IN ('ANY', 'LARGE');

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
VALUES '## M03 Growth: rows added in each year';
SELECT 'WORKORDER' AS table_name, YEAR(reportdate) AS year_added, COUNT(*) AS rows_added
FROM   workorder GROUP BY YEAR(reportdate)
UNION ALL
SELECT 'TICKET', YEAR(reportdate), COUNT(*)
FROM   ticket GROUP BY YEAR(reportdate)
UNION ALL
SELECT 'WOSTATUS', YEAR(changedate), COUNT(*)
FROM   wostatus GROUP BY YEAR(changedate)
UNION ALL
SELECT 'LABTRANS', YEAR(transdate), COUNT(*)
FROM   labtrans GROUP BY YEAR(transdate)
UNION ALL
SELECT 'MATUSETRANS', YEAR(transdate), COUNT(*)
FROM   matusetrans GROUP BY YEAR(transdate)
UNION ALL
SELECT 'MATRECTRANS', YEAR(transdate), COUNT(*)
FROM   matrectrans GROUP BY YEAR(transdate)
ORDER  BY 1, 2;

-- ----------------------------------------------------------------------------
-- M04 Growth: size of the full backups in each month
-- Why: A second source for growth, if the database remembers its backups. It covers the whole
--   database, not only the Maximo schema.
-- Names: database catalogue.
-- Load: LIGHT. Small tables or the database catalogue.
-- Rights: None.
-- If it fails or is empty: DB2 has no free view that keeps old sizes, so this kit has no M04
--   query for DB2. Run M02 every month and write the total in GB into the size log of the
--   workbook.
VALUES '## M04 has no query for DB2, see the comment in the file';

-- ----------------------------------------------------------------------------
-- M05 The 30 largest tables, with their indexes and large objects
-- Why: The largest tables decide how long the copy takes. ROWS_ESTIMATE is only as good as the
--   last statistics run.
-- Names: database catalogue.
-- Load: MEDIUM. It reads the sizes of all objects and can take minutes on a large schema. It does
--   not read business data.
-- Rights: As for M02, and SELECT on SYSCAT.TABLES.
-- If it fails or is empty: SQL0551N: ask the DBA for the right. ROWS_ESTIMATE = -1 means that the
--   table has no statistics.
VALUES '## M05 The 30 largest tables, with their indexes and large objects';
WITH part AS (
  SELECT tabname, SUM(data_object_p_size + col_object_p_size) AS data_kb,
         SUM(index_object_p_size) AS index_kb,
         SUM(long_object_p_size + lob_object_p_size + xml_object_p_size) AS lob_kb
  FROM   TABLE(SYSPROC.ADMIN_GET_TAB_INFO(CURRENT SCHEMA, CAST(NULL AS VARCHAR(128)))) AS i
  GROUP  BY tabname
),
total AS (
  SELECT tabname, data_kb, index_kb, lob_kb,
         ROW_NUMBER() OVER (ORDER BY data_kb + index_kb + lob_kb DESC, tabname) AS rn
  FROM   part
)
SELECT x.tabname AS table_name, t.card AS rows_estimate,
       CAST(ROUND(x.data_kb / 1024.0, 0) AS BIGINT) AS data_mb,
       CAST(ROUND(x.index_kb / 1024.0, 0) AS BIGINT) AS index_mb,
       CAST(ROUND(x.lob_kb / 1024.0, 0) AS BIGINT) AS lob_mb,
       CAST(ROUND((x.data_kb + x.index_kb + x.lob_kb) / 1024.0, 0) AS BIGINT) AS total_mb
FROM   total x
LEFT   JOIN syscat.tables t ON t.tabschema = CURRENT SCHEMA AND t.tabname = x.tabname
WHERE  x.rn <= 30
ORDER  BY 6 DESC, 1;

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
VALUES '## M06 Attachments: documents by type and year';
SELECT COALESCE(urltype, '(empty)') AS url_type, YEAR(createdate) AS year_created, COUNT(*) AS documents
FROM   docinfo
GROUP  BY COALESCE(urltype, '(empty)'), YEAR(createdate)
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
VALUES '## M07 Is login tracking on, and since when?';
SELECT attemptresult AS attempt_result, COUNT(*) AS rows_found,
       VARCHAR_FORMAT(MIN(attemptdate), 'YYYY-MM-DD HH24:MI') AS first_seen, VARCHAR_FORMAT(MAX(attemptdate), 'YYYY-MM-DD HH24:MI') AS last_seen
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
VALUES '## M08 Users at the busiest hour, last 35 days';
WITH ev AS (
  SELECT userid, attemptdate, attemptresult,
         LEAD(attemptdate) OVER (PARTITION BY userid
           ORDER BY attemptdate, CASE WHEN attemptresult = 'LOGIN' THEN 1 ELSE 0 END) AS next_date,
         LEAD(attemptresult) OVER (PARTITION BY userid
           ORDER BY attemptdate, CASE WHEN attemptresult = 'LOGIN' THEN 1 ELSE 0 END) AS next_result
  FROM   logintracking
  WHERE  attemptresult IN ('LOGIN', 'LOGOUT', 'TIMEOUT', 'SYSLOGOUT', 'RESTART')
  AND    attemptdate >= CURRENT DATE - 36 DAYS
),
sessions AS (
  SELECT userid, attemptdate AS start_time,
         CASE WHEN next_result IN ('LOGOUT', 'RESTART')    THEN next_date
              WHEN next_result IN ('TIMEOUT', 'SYSLOGOUT') THEN next_date + 30 MINUTES
              WHEN next_date < attemptdate + 8 HOURS THEN next_date
              ELSE attemptdate + 8 HOURS END AS end_time
  FROM   ev
  WHERE  attemptresult = 'LOGIN'
),
slots AS (
  SELECT CAST(CURRENT DATE - 35 DAYS AS TIMESTAMP) + n HOURS AS slot_start
  FROM   (SELECT ROW_NUMBER() OVER (ORDER BY tabschema, tabname, colno) - 1 AS n FROM syscat.columns) q
  WHERE  n < 864
)
SELECT VARCHAR_FORMAT(s.slot_start, 'YYYY-MM-DD HH24:MI') AS hour_start,
       COUNT(DISTINCT x.userid) AS users_signed_in,
       SUM(CASE WHEN x.start_time >= s.slot_start THEN 1 ELSE 0 END) AS sign_ins
FROM   slots s
JOIN   sessions x ON x.start_time < s.slot_start + 1 HOUR
                 AND x.end_time   > s.slot_start
WHERE  s.slot_start <= CURRENT TIMESTAMP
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
VALUES '## M09 Sessions open at this moment';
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
VALUES '## M10 User accounts and real use';
SELECT mu.status AS account_status, mu.type AS user_type, COUNT(*) AS accounts, COUNT(l.userid) AS signed_in_90_days
FROM   maxuser mu
LEFT   JOIN (SELECT DISTINCT userid FROM logintracking
             WHERE  attemptresult = 'LOGIN' AND attemptdate >= CURRENT TIMESTAMP - 90 DAYS) l ON l.userid = mu.userid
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
VALUES '## M11 Scheduled jobs of Maximo (cron tasks)';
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
VALUES '## M12 Run time of the cron tasks, last 30 days';
SELECT crontaskname AS cron_task, instancename AS instance_name, COUNT(*) AS runs,
       CAST(ROUND(COALESCE(SUM(((DAYS(endtime) - DAYS(starttime)) * 86400 + MIDNIGHT_SECONDS(endtime) - MIDNIGHT_SECONDS(starttime)) / 60.0), 0), 0) AS BIGINT) AS total_minutes,
       CAST(ROUND(COALESCE(MAX(((DAYS(endtime) - DAYS(starttime)) * 86400 + MIDNIGHT_SECONDS(endtime) - MIDNIGHT_SECONDS(starttime)) / 60.0), 0), 0) AS BIGINT) AS longest_minutes
FROM   crontaskhistory
WHERE  starttime >= CURRENT TIMESTAMP - 30 DAYS
GROUP  BY crontaskname, instancename
ORDER  BY 4 DESC, 1, 2;

-- ----------------------------------------------------------------------------
-- M13 Jobs inside the database
-- Why: Jobs that Maximo does not know. They stop on the day of the move if nobody lists them.
-- Names: database catalogue.
-- Load: LIGHT. Small tables or the database catalogue.
-- Rights: SELECT on SYSCAT.TABLES (public by default).
-- If it fails or is empty: The answer says only whether the DB2 task scheduler was ever used. If
--   it says YES, run SELECT name, begin_time, end_time, schedule FROM systools.admin_task_list.
--   Most DB2 jobs run from the operating system: ask the DBA.
VALUES '## M13 Jobs inside the database';
SELECT 'DB2 TASK SCHEDULER IN USE' AS job_name,
       CASE WHEN COUNT(*) > 0 THEN 'YES' ELSE 'NO' END AS enabled,
       CAST(NULL AS VARCHAR(16)) AS last_run
FROM   syscat.tables
WHERE  tabschema = 'SYSTOOLS' AND tabname = 'ADMIN_TASK_LIST';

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
VALUES '## M14 Interfaces: external systems';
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
VALUES '## M15 Interfaces: end points';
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
VALUES '## M16 Interfaces: messages in the last 30 days';
SELECT external_system, interface_name, SUM(messages) AS messages, MAX(messages) AS max_in_one_hour
FROM  (SELECT extsysname AS external_system, ifacename AS interface_name,
              TRUNC_TIMESTAMP(initialdate, 'HH24') AS msg_hour, COUNT(*) AS messages
       FROM   maxintmsgtrk
       WHERE  initialdate >= CURRENT TIMESTAMP - 30 DAYS
       GROUP  BY extsysname, ifacename, TRUNC_TIMESTAMP(initialdate, 'HH24')) h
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
VALUES '## M17 Reports in use, last 12 months';
SELECT r.reportname AS report_name, r.appname AS application_name, COUNT(u.reportname) AS runs,
       COUNT(DISTINCT u.userid) AS run_by_users, VARCHAR_FORMAT(MAX(u.startdate), 'YYYY-MM-DD HH24:MI') AS last_run
FROM   report r
LEFT   JOIN reportusagelog u ON u.reportname = r.reportname AND u.appname = r.appname
                            AND u.startdate >= CURRENT TIMESTAMP - 12 MONTHS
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
VALUES '## M18 Reports by hour, last 35 days';
SELECT VARCHAR_FORMAT(hour_start, 'YYYY-MM-DD HH24:MI') AS hour_start, COUNT(*) AS report_runs,
       CAST(ROUND(COALESCE(SUM(run_minutes), 0), 0) AS BIGINT) AS run_minutes
FROM  (SELECT TRUNC_TIMESTAMP(startdate, 'HH24') AS hour_start,
              ((DAYS(enddate) - DAYS(startdate)) * 86400 + MIDNIGHT_SECONDS(enddate) - MIDNIGHT_SECONDS(startdate)) / 60.0 AS run_minutes
       FROM   reportusagelog
       WHERE  startdate >= CURRENT TIMESTAMP - 35 DAYS) h
GROUP  BY hour_start
ORDER  BY 1;

VALUES '## End of the kit: 20 steps, 19 queries, 1 without a query';
