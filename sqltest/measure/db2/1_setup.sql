-- Test files for a throw-away container. All tables and data are invented. Never run them on a real system.
CREATE SCHEMA mxtest;
SET CURRENT SCHEMA = 'MXTEST';
CREATE TABLE maxvars (varname VARCHAR(100), varvalue VARCHAR(100));
INSERT INTO maxvars VALUES ('MAXUPG', 'V7600-000 INVENTED');
INSERT INTO maxvars VALUES ('OTHER', 'X');
CREATE TABLE workorder (reportdate TIMESTAMP);
INSERT INTO workorder VALUES (TIMESTAMP('2024-06-15-10.00.00'));
INSERT INTO workorder VALUES (TIMESTAMP('2024-06-15-10.00.00'));
INSERT INTO workorder VALUES (TIMESTAMP('2024-06-15-10.00.00'));
INSERT INTO workorder VALUES (TIMESTAMP('2025-06-15-10.00.00'));
INSERT INTO workorder VALUES (TIMESTAMP('2025-06-15-10.00.00'));
INSERT INTO workorder VALUES (TIMESTAMP('2025-06-15-10.00.00'));
INSERT INTO workorder VALUES (TIMESTAMP('2025-06-15-10.00.00'));
INSERT INTO workorder VALUES (TIMESTAMP('2025-06-15-10.00.00'));
CREATE TABLE ticket (reportdate TIMESTAMP);
INSERT INTO ticket VALUES (TIMESTAMP('2025-06-15-10.00.00'));
INSERT INTO ticket VALUES (TIMESTAMP('2025-06-15-10.00.00'));
CREATE TABLE wostatus (changedate TIMESTAMP);
INSERT INTO wostatus VALUES (TIMESTAMP('2025-06-15-10.00.00'));
INSERT INTO wostatus VALUES (TIMESTAMP('2025-06-15-10.00.00'));
INSERT INTO wostatus VALUES (TIMESTAMP('2025-06-15-10.00.00'));
INSERT INTO wostatus VALUES (TIMESTAMP('2025-06-15-10.00.00'));
CREATE TABLE labtrans (transdate TIMESTAMP);
INSERT INTO labtrans VALUES (TIMESTAMP('2024-06-15-10.00.00'));
CREATE TABLE matusetrans (transdate TIMESTAMP);
INSERT INTO matusetrans VALUES (TIMESTAMP('2025-06-15-10.00.00'));
CREATE TABLE matrectrans (transdate TIMESTAMP);
INSERT INTO matrectrans VALUES (NULL);
CREATE TABLE docinfo (urltype VARCHAR(100), createdate TIMESTAMP);
INSERT INTO docinfo VALUES ('FILE', TIMESTAMP('2024-06-15-10.00.00'));
INSERT INTO docinfo VALUES ('FILE', TIMESTAMP('2025-06-15-10.00.00'));
INSERT INTO docinfo VALUES ('FILE', TIMESTAMP('2025-06-15-10.00.00'));
INSERT INTO docinfo VALUES ('URL', TIMESTAMP('2025-06-15-10.00.00'));
INSERT INTO docinfo VALUES (NULL, NULL);
CREATE TABLE logintracking (userid VARCHAR(100), attemptdate TIMESTAMP, attemptresult VARCHAR(100));
INSERT INTO logintracking VALUES ('U1', CAST(CURRENT DATE - 10 DAYS AS TIMESTAMP) + 545 MINUTES, 'LOGIN');
INSERT INTO logintracking VALUES ('U1', CAST(CURRENT DATE - 10 DAYS AS TIMESTAMP) + 590 MINUTES, 'LOGOUT');
INSERT INTO logintracking VALUES ('U1', CAST(CURRENT DATE - 10 DAYS AS TIMESTAMP) + 610 MINUTES, 'LOGIN');
INSERT INTO logintracking VALUES ('U1', CAST(CURRENT DATE - 10 DAYS AS TIMESTAMP) + 620 MINUTES, 'LOGOUT');
INSERT INTO logintracking VALUES ('U2', CAST(CURRENT DATE - 10 DAYS AS TIMESTAMP) + 550 MINUTES, 'LOGIN');
INSERT INTO logintracking VALUES ('U2', CAST(CURRENT DATE - 10 DAYS AS TIMESTAMP) + 585 MINUTES, 'TIMEOUT');
INSERT INTO logintracking VALUES ('U3', CAST(CURRENT DATE - 10 DAYS AS TIMESTAMP) + 570 MINUTES, 'LOGIN');
INSERT INTO logintracking VALUES ('U3', CAST(CURRENT DATE - 9 DAYS AS TIMESTAMP) + 720 MINUTES, 'LOGIN');
INSERT INTO logintracking VALUES ('U3', CAST(CURRENT DATE - 9 DAYS AS TIMESTAMP) + 750 MINUTES, 'LOGOUT');
INSERT INTO logintracking VALUES ('U4', CAST(CURRENT DATE - 10 DAYS AS TIMESTAMP) + 599 MINUTES, 'LOGIN');
INSERT INTO logintracking VALUES ('U4', CAST(CURRENT DATE - 10 DAYS AS TIMESTAMP) + 600 MINUTES, 'SYSLOGOUT');
INSERT INTO logintracking VALUES ('U5', CAST(CURRENT DATE - 10 DAYS AS TIMESTAMP) + 540 MINUTES, 'FAILED');
INSERT INTO logintracking VALUES ('U6', CAST(CURRENT DATE - 10 DAYS AS TIMESTAMP) + 490 MINUTES, 'LOGIN');
INSERT INTO logintracking VALUES ('U6', CAST(CURRENT DATE - 10 DAYS AS TIMESTAMP) + 500 MINUTES, 'LOGOUT');
INSERT INTO logintracking VALUES ('U6', CAST(CURRENT DATE - 10 DAYS AS TIMESTAMP) + 539 MINUTES, 'LOGIN');
INSERT INTO logintracking VALUES ('U6', CAST(CURRENT DATE - 10 DAYS AS TIMESTAMP) + 540 MINUTES, 'LOGOUT');
INSERT INTO logintracking VALUES ('U9', CAST(CURRENT DATE - 36 DAYS AS TIMESTAMP) + 1430 MINUTES, 'LOGIN');
INSERT INTO logintracking VALUES ('U9', CAST(CURRENT DATE - 35 DAYS AS TIMESTAMP) + 20 MINUTES, 'LOGOUT');
INSERT INTO logintracking VALUES ('U7', CAST(CURRENT DATE - 100 DAYS AS TIMESTAMP) + 540 MINUTES, 'LOGIN');
INSERT INTO logintracking VALUES ('U8', CAST(CURRENT DATE - 10 DAYS AS TIMESTAMP) + 560 MINUTES, 'LOGIN');
INSERT INTO logintracking VALUES ('U8', CAST(CURRENT DATE - 10 DAYS AS TIMESTAMP) + 565 MINUTES, 'RESTART');
CREATE TABLE maxsession (servername VARCHAR(100), userid VARCHAR(100));
INSERT INTO maxsession VALUES ('SRV1', 'U1');
INSERT INTO maxsession VALUES ('SRV1', 'U1');
INSERT INTO maxsession VALUES ('SRV1', 'U2');
INSERT INTO maxsession VALUES ('SRV2', 'U3');
CREATE TABLE maxuser (userid VARCHAR(100), status VARCHAR(100), type VARCHAR(100));
INSERT INTO maxuser VALUES ('U1', 'ACTIVE', 'TYPE 1');
INSERT INTO maxuser VALUES ('U2', 'ACTIVE', 'TYPE 1');
INSERT INTO maxuser VALUES ('U3', 'ACTIVE', 'TYPE 1');
INSERT INTO maxuser VALUES ('U4', 'ACTIVE', 'TYPE 1');
INSERT INTO maxuser VALUES ('U5', 'ACTIVE', 'TYPE 1');
INSERT INTO maxuser VALUES ('U6', 'ACTIVE', 'TYPE 1');
INSERT INTO maxuser VALUES ('U7', 'ACTIVE', 'TYPE 2');
INSERT INTO maxuser VALUES ('U8', 'INACTIVE', 'TYPE 1');
CREATE TABLE crontaskinstance (crontaskname VARCHAR(100), instancename VARCHAR(100), schedule VARCHAR(100), active DECIMAL(10,0));
INSERT INTO crontaskinstance VALUES ('JOBA', 'I1', '1h,*,0,0,*,*,*,*,*,*', 1);
INSERT INTO crontaskinstance VALUES ('JOBA', 'I2', '1h,*,0,0,*,*,*,*,*,*', 0);
INSERT INTO crontaskinstance VALUES ('JOBB', 'I1', '1h,*,0,0,*,*,*,*,*,*', 1);
CREATE TABLE crontaskhistory (crontaskname VARCHAR(100), instancename VARCHAR(100), starttime TIMESTAMP, endtime TIMESTAMP);
INSERT INTO crontaskhistory VALUES ('JOBA', 'I1', CAST(CURRENT DATE - 5 DAYS AS TIMESTAMP) + 60 MINUTES, CAST(CURRENT DATE - 5 DAYS AS TIMESTAMP) + 90 MINUTES);
INSERT INTO crontaskhistory VALUES ('JOBA', 'I1', CAST(CURRENT DATE - 4 DAYS AS TIMESTAMP) + 1410 MINUTES, CAST(CURRENT DATE - 3 DAYS AS TIMESTAMP) + 60 MINUTES);
INSERT INTO crontaskhistory VALUES ('JOBA', 'I1', CAST(CURRENT DATE - 40 DAYS AS TIMESTAMP) + 60 MINUTES, CAST(CURRENT DATE - 40 DAYS AS TIMESTAMP) + 300 MINUTES);
INSERT INTO crontaskhistory VALUES ('JOBB', 'I1', CAST(CURRENT DATE - 2 DAYS AS TIMESTAMP) + 60 MINUTES, NULL);
CREATE TABLE maxextsystem (extsysname VARCHAR(100), enabled DECIMAL(10,0));
INSERT INTO maxextsystem VALUES ('EXT1', 1);
INSERT INTO maxextsystem VALUES ('EXT2', 0);
CREATE TABLE maxextifacein (extsysname VARCHAR(100), ifacename VARCHAR(100), enabled DECIMAL(10,0));
INSERT INTO maxextifacein VALUES ('EXT1', 'IN1', 1);
INSERT INTO maxextifacein VALUES ('EXT1', 'IN2', 0);
CREATE TABLE maxextifaceout (extsysname VARCHAR(100), ifacename VARCHAR(100), enabled DECIMAL(10,0));
INSERT INTO maxextifaceout VALUES ('EXT1', 'OUT1', 1);
INSERT INTO maxextifaceout VALUES ('EXT1', 'OUT2', 1);
CREATE TABLE maxendpoint (endpointname VARCHAR(100), handlername VARCHAR(100));
INSERT INTO maxendpoint VALUES ('EP1', 'WEBSERVICE');
INSERT INTO maxendpoint VALUES ('EP2', 'FLATFILE');
CREATE TABLE maxintmsgtrk (extsysname VARCHAR(100), ifacename VARCHAR(100), initialdate TIMESTAMP);
INSERT INTO maxintmsgtrk VALUES ('EXT1', 'OUT1', CAST(CURRENT DATE - 3 DAYS AS TIMESTAMP) + 600 MINUTES);
INSERT INTO maxintmsgtrk VALUES ('EXT1', 'OUT1', CAST(CURRENT DATE - 3 DAYS AS TIMESTAMP) + 620 MINUTES);
INSERT INTO maxintmsgtrk VALUES ('EXT1', 'OUT1', CAST(CURRENT DATE - 3 DAYS AS TIMESTAMP) + 659 MINUTES);
INSERT INTO maxintmsgtrk VALUES ('EXT1', 'OUT1', CAST(CURRENT DATE - 3 DAYS AS TIMESTAMP) + 660 MINUTES);
INSERT INTO maxintmsgtrk VALUES ('EXT1', 'OUT1', CAST(CURRENT DATE - 60 DAYS AS TIMESTAMP) + 600 MINUTES);
CREATE TABLE report (reportname VARCHAR(100), appname VARCHAR(100));
INSERT INTO report VALUES ('R1', 'WOTRACK');
INSERT INTO report VALUES ('R2', 'WOTRACK');
INSERT INTO report VALUES ('R1', 'ASSET');
CREATE TABLE reportusagelog (reportname VARCHAR(100), appname VARCHAR(100), userid VARCHAR(100), startdate TIMESTAMP, enddate TIMESTAMP);
INSERT INTO reportusagelog VALUES ('R1', 'WOTRACK', 'U1', CAST(CURRENT DATE - 5 DAYS AS TIMESTAMP) + 540 MINUTES, CAST(CURRENT DATE - 5 DAYS AS TIMESTAMP) + 555 MINUTES);
INSERT INTO reportusagelog VALUES ('R1', 'WOTRACK', 'U2', CAST(CURRENT DATE - 5 DAYS AS TIMESTAMP) + 570 MINUTES, CAST(CURRENT DATE - 5 DAYS AS TIMESTAMP) + 575 MINUTES);
INSERT INTO reportusagelog VALUES ('R1', 'WOTRACK', 'U1', CAST(CURRENT DATE - 500 DAYS AS TIMESTAMP) + 540 MINUTES, CAST(CURRENT DATE - 500 DAYS AS TIMESTAMP) + 550 MINUTES);
INSERT INTO reportusagelog VALUES ('R1', 'ASSET', 'U1', CAST(CURRENT DATE - 5 DAYS AS TIMESTAMP) + 600 MINUTES, NULL);
CREATE TABLE mxbig (id INTEGER, pad VARCHAR(700), body VARCHAR(3000));
INSERT INTO mxbig SELECT n, RPAD(VARCHAR(n), 700, 'x'), REPEAT('y', 3000) FROM (SELECT ROW_NUMBER() OVER () AS n FROM syscat.tables a, syscat.tables b FETCH FIRST 5000 ROWS ONLY) q WHERE n <= 2500;
INSERT INTO mxbig SELECT n, RPAD(VARCHAR(n), 700, 'x'), REPEAT('y', 3000) FROM (SELECT ROW_NUMBER() OVER () AS n FROM syscat.tables a, syscat.tables b FETCH FIRST 5000 ROWS ONLY) q WHERE n > 2500;
CREATE INDEX mxbig_i ON mxbig (pad);
CREATE TABLE mxlob (id INTEGER, body CLOB(100K));
INSERT INTO mxlob SELECT n, CLOB(REPEAT('x', 4000)) || CLOB(REPEAT('x', 4000)) FROM (SELECT ROW_NUMBER() OVER () AS n FROM syscat.tables a, syscat.tables b FETCH FIRST 800 ROWS ONLY) q;
GRANT SELECT ON maxvars TO USER db2fenc1;
GRANT SELECT ON workorder TO USER db2fenc1;
GRANT SELECT ON ticket TO USER db2fenc1;
GRANT SELECT ON wostatus TO USER db2fenc1;
GRANT SELECT ON labtrans TO USER db2fenc1;
GRANT SELECT ON matusetrans TO USER db2fenc1;
GRANT SELECT ON matrectrans TO USER db2fenc1;
GRANT SELECT ON docinfo TO USER db2fenc1;
GRANT SELECT ON logintracking TO USER db2fenc1;
GRANT SELECT ON maxsession TO USER db2fenc1;
GRANT SELECT ON maxuser TO USER db2fenc1;
GRANT SELECT ON crontaskinstance TO USER db2fenc1;
GRANT SELECT ON crontaskhistory TO USER db2fenc1;
GRANT SELECT ON maxextsystem TO USER db2fenc1;
GRANT SELECT ON maxextifacein TO USER db2fenc1;
GRANT SELECT ON maxextifaceout TO USER db2fenc1;
GRANT SELECT ON maxendpoint TO USER db2fenc1;
GRANT SELECT ON maxintmsgtrk TO USER db2fenc1;
GRANT SELECT ON report TO USER db2fenc1;
GRANT SELECT ON reportusagelog TO USER db2fenc1;
GRANT CONNECT ON DATABASE TO USER db2fenc1;
GRANT EXECUTE ON FUNCTION SYSPROC.MON_GET_TABLESPACE TO USER db2fenc1;
CREATE VIEW v_m00 AS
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
FROM   needed n;
CREATE VIEW v_m01 AS
SELECT 'DATABASE VERSION' AS item, CAST(service_level AS VARCHAR(254)) AS item_value
FROM   sysibmadm.env_inst_info
UNION ALL
SELECT 'MEASURED AT', VARCHAR_FORMAT(CURRENT TIMESTAMP, 'YYYY-MM-DD HH24:MI') FROM sysibm.sysdummy1
UNION ALL
SELECT 'MAXIMO VERSION', varvalue FROM maxvars WHERE varname = 'MAXUPG';
CREATE VIEW v_m02 AS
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
SELECT 'LARGE OBJECTS', CAST(ROUND(lob_kb / 1024.0, 0) AS BIGINT) FROM t;
CREATE VIEW v_m02b AS
SELECT 'DATABASE FILES' AS area,
       SUM(CAST(tbsp_total_pages AS BIGINT) * tbsp_page_size) / 1048576 AS size_mb
FROM   TABLE(SYSPROC.MON_GET_TABLESPACE(CAST(NULL AS VARCHAR(128)), -1)) AS t
WHERE  tbsp_content_type IN ('ANY', 'LARGE');
CREATE VIEW v_m03 AS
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
FROM   matrectrans GROUP BY YEAR(transdate);
CREATE VIEW v_m05 AS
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
WHERE  x.rn <= 30;
CREATE VIEW v_m06 AS
SELECT COALESCE(urltype, '(empty)') AS url_type, YEAR(createdate) AS year_created, COUNT(*) AS documents
FROM   docinfo
GROUP  BY COALESCE(urltype, '(empty)'), YEAR(createdate);
CREATE VIEW v_m07 AS
SELECT attemptresult AS attempt_result, COUNT(*) AS rows_found,
       VARCHAR_FORMAT(MIN(attemptdate), 'YYYY-MM-DD HH24:MI') AS first_seen, VARCHAR_FORMAT(MAX(attemptdate), 'YYYY-MM-DD HH24:MI') AS last_seen
FROM   logintracking
GROUP  BY attemptresult;
CREATE VIEW v_m08 AS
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
GROUP  BY s.slot_start;
CREATE VIEW v_m09 AS
SELECT servername AS server_name, COUNT(*) AS sessions, COUNT(DISTINCT userid) AS users_now
FROM   maxsession
GROUP  BY servername;
CREATE VIEW v_m10 AS
SELECT mu.status AS account_status, mu.type AS user_type, COUNT(*) AS accounts, COUNT(l.userid) AS signed_in_90_days
FROM   maxuser mu
LEFT   JOIN (SELECT DISTINCT userid FROM logintracking
             WHERE  attemptresult = 'LOGIN' AND attemptdate >= CURRENT TIMESTAMP - 90 DAYS) l ON l.userid = mu.userid
GROUP  BY mu.status, mu.type;
CREATE VIEW v_m11 AS
SELECT crontaskname AS cron_task, instancename AS instance_name, schedule, active
FROM   crontaskinstance;
CREATE VIEW v_m12 AS
SELECT crontaskname AS cron_task, instancename AS instance_name, COUNT(*) AS runs,
       CAST(ROUND(COALESCE(SUM(((DAYS(endtime) - DAYS(starttime)) * 86400 + MIDNIGHT_SECONDS(endtime) - MIDNIGHT_SECONDS(starttime)) / 60.0), 0), 0) AS BIGINT) AS total_minutes,
       CAST(ROUND(COALESCE(MAX(((DAYS(endtime) - DAYS(starttime)) * 86400 + MIDNIGHT_SECONDS(endtime) - MIDNIGHT_SECONDS(starttime)) / 60.0), 0), 0) AS BIGINT) AS longest_minutes
FROM   crontaskhistory
WHERE  starttime >= CURRENT TIMESTAMP - 30 DAYS
GROUP  BY crontaskname, instancename;
CREATE VIEW v_m13 AS
SELECT 'DB2 TASK SCHEDULER IN USE' AS job_name,
       CASE WHEN COUNT(*) > 0 THEN 'YES' ELSE 'NO' END AS enabled,
       CAST(NULL AS VARCHAR(16)) AS last_run
FROM   syscat.tables
WHERE  tabschema = 'SYSTOOLS' AND tabname = 'ADMIN_TASK_LIST';
CREATE VIEW v_m14 AS
SELECT s.extsysname AS external_system, s.enabled,
       (SELECT COUNT(*) FROM maxextifacein i  WHERE i.extsysname = s.extsysname AND i.enabled = 1) AS services_in,
       (SELECT COUNT(*) FROM maxextifaceout o WHERE o.extsysname = s.extsysname AND o.enabled = 1) AS channels_out
FROM   maxextsystem s;
CREATE VIEW v_m15 AS
SELECT endpointname AS endpoint_name, handlername AS handler_name
FROM   maxendpoint;
CREATE VIEW v_m16 AS
SELECT external_system, interface_name, SUM(messages) AS messages, MAX(messages) AS max_in_one_hour
FROM  (SELECT extsysname AS external_system, ifacename AS interface_name,
              TRUNC_TIMESTAMP(initialdate, 'HH24') AS msg_hour, COUNT(*) AS messages
       FROM   maxintmsgtrk
       WHERE  initialdate >= CURRENT TIMESTAMP - 30 DAYS
       GROUP  BY extsysname, ifacename, TRUNC_TIMESTAMP(initialdate, 'HH24')) h
GROUP  BY external_system, interface_name;
CREATE VIEW v_m17 AS
SELECT r.reportname AS report_name, r.appname AS application_name, COUNT(u.reportname) AS runs,
       COUNT(DISTINCT u.userid) AS run_by_users, VARCHAR_FORMAT(MAX(u.startdate), 'YYYY-MM-DD HH24:MI') AS last_run
FROM   report r
LEFT   JOIN reportusagelog u ON u.reportname = r.reportname AND u.appname = r.appname
                            AND u.startdate >= CURRENT TIMESTAMP - 12 MONTHS
GROUP  BY r.reportname, r.appname;
CREATE VIEW v_m18 AS
SELECT VARCHAR_FORMAT(hour_start, 'YYYY-MM-DD HH24:MI') AS hour_start, COUNT(*) AS report_runs,
       CAST(ROUND(COALESCE(SUM(run_minutes), 0), 0) AS BIGINT) AS run_minutes
FROM  (SELECT TRUNC_TIMESTAMP(startdate, 'HH24') AS hour_start,
              ((DAYS(enddate) - DAYS(startdate)) * 86400 + MIDNIGHT_SECONDS(enddate) - MIDNIGHT_SECONDS(startdate)) / 60.0 AS run_minutes
       FROM   reportusagelog
       WHERE  startdate >= CURRENT TIMESTAMP - 35 DAYS) h
GROUP  BY hour_start;
