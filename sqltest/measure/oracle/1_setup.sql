-- Test files for a throw-away container. All tables and data are invented. Never run them on a real system.
SET DEFINE OFF
ALTER SESSION SET CONTAINER=FREEPDB1;
CREATE USER mxtest IDENTIFIED BY "Test_12345" QUOTA UNLIMITED ON users DEFAULT TABLESPACE users;
GRANT CREATE SESSION, CREATE TABLE, CREATE VIEW, CREATE JOB, SELECT ANY DICTIONARY TO mxtest;
CREATE USER mxread IDENTIFIED BY "Test_12345";
GRANT CREATE SESSION, SELECT_CATALOG_ROLE TO mxread;
CONNECT mxtest/Test_12345@localhost/FREEPDB1
CREATE TABLE maxvars (varname VARCHAR(100), varvalue VARCHAR(100));
INSERT INTO maxvars VALUES ('MAXUPG', 'V7600-000 INVENTED');
INSERT INTO maxvars VALUES ('OTHER', 'X');
CREATE TABLE workorder (reportdate DATE);
INSERT INTO workorder VALUES (DATE '2024-06-15');
INSERT INTO workorder VALUES (DATE '2024-06-15');
INSERT INTO workorder VALUES (DATE '2024-06-15');
INSERT INTO workorder VALUES (DATE '2025-06-15');
INSERT INTO workorder VALUES (DATE '2025-06-15');
INSERT INTO workorder VALUES (DATE '2025-06-15');
INSERT INTO workorder VALUES (DATE '2025-06-15');
INSERT INTO workorder VALUES (DATE '2025-06-15');
CREATE TABLE ticket (reportdate DATE);
INSERT INTO ticket VALUES (DATE '2025-06-15');
INSERT INTO ticket VALUES (DATE '2025-06-15');
CREATE TABLE wostatus (changedate DATE);
INSERT INTO wostatus VALUES (DATE '2025-06-15');
INSERT INTO wostatus VALUES (DATE '2025-06-15');
INSERT INTO wostatus VALUES (DATE '2025-06-15');
INSERT INTO wostatus VALUES (DATE '2025-06-15');
CREATE TABLE labtrans (transdate DATE);
INSERT INTO labtrans VALUES (DATE '2024-06-15');
CREATE TABLE matusetrans (transdate DATE);
INSERT INTO matusetrans VALUES (DATE '2025-06-15');
CREATE TABLE matrectrans (transdate DATE);
INSERT INTO matrectrans VALUES (NULL);
CREATE TABLE docinfo (urltype VARCHAR(100), createdate DATE);
INSERT INTO docinfo VALUES ('FILE', DATE '2024-06-15');
INSERT INTO docinfo VALUES ('FILE', DATE '2025-06-15');
INSERT INTO docinfo VALUES ('FILE', DATE '2025-06-15');
INSERT INTO docinfo VALUES ('URL', DATE '2025-06-15');
INSERT INTO docinfo VALUES (NULL, NULL);
CREATE TABLE logintracking (userid VARCHAR(100), attemptdate DATE, attemptresult VARCHAR(100));
INSERT INTO logintracking VALUES ('U1', TRUNC(SYSDATE) - 10 + NUMTODSINTERVAL(545, 'MINUTE'), 'LOGIN');
INSERT INTO logintracking VALUES ('U1', TRUNC(SYSDATE) - 10 + NUMTODSINTERVAL(590, 'MINUTE'), 'LOGOUT');
INSERT INTO logintracking VALUES ('U1', TRUNC(SYSDATE) - 10 + NUMTODSINTERVAL(610, 'MINUTE'), 'LOGIN');
INSERT INTO logintracking VALUES ('U1', TRUNC(SYSDATE) - 10 + NUMTODSINTERVAL(620, 'MINUTE'), 'LOGOUT');
INSERT INTO logintracking VALUES ('U2', TRUNC(SYSDATE) - 10 + NUMTODSINTERVAL(550, 'MINUTE'), 'LOGIN');
INSERT INTO logintracking VALUES ('U2', TRUNC(SYSDATE) - 10 + NUMTODSINTERVAL(585, 'MINUTE'), 'TIMEOUT');
INSERT INTO logintracking VALUES ('U3', TRUNC(SYSDATE) - 10 + NUMTODSINTERVAL(570, 'MINUTE'), 'LOGIN');
INSERT INTO logintracking VALUES ('U3', TRUNC(SYSDATE) - 9 + NUMTODSINTERVAL(720, 'MINUTE'), 'LOGIN');
INSERT INTO logintracking VALUES ('U3', TRUNC(SYSDATE) - 9 + NUMTODSINTERVAL(750, 'MINUTE'), 'LOGOUT');
INSERT INTO logintracking VALUES ('U4', TRUNC(SYSDATE) - 10 + NUMTODSINTERVAL(599, 'MINUTE'), 'LOGIN');
INSERT INTO logintracking VALUES ('U4', TRUNC(SYSDATE) - 10 + NUMTODSINTERVAL(600, 'MINUTE'), 'SYSLOGOUT');
INSERT INTO logintracking VALUES ('U5', TRUNC(SYSDATE) - 10 + NUMTODSINTERVAL(540, 'MINUTE'), 'FAILED');
INSERT INTO logintracking VALUES ('U6', TRUNC(SYSDATE) - 10 + NUMTODSINTERVAL(490, 'MINUTE'), 'LOGIN');
INSERT INTO logintracking VALUES ('U6', TRUNC(SYSDATE) - 10 + NUMTODSINTERVAL(500, 'MINUTE'), 'LOGOUT');
INSERT INTO logintracking VALUES ('U6', TRUNC(SYSDATE) - 10 + NUMTODSINTERVAL(539, 'MINUTE'), 'LOGIN');
INSERT INTO logintracking VALUES ('U6', TRUNC(SYSDATE) - 10 + NUMTODSINTERVAL(540, 'MINUTE'), 'LOGOUT');
INSERT INTO logintracking VALUES ('U9', TRUNC(SYSDATE) - 36 + NUMTODSINTERVAL(1430, 'MINUTE'), 'LOGIN');
INSERT INTO logintracking VALUES ('U9', TRUNC(SYSDATE) - 35 + NUMTODSINTERVAL(20, 'MINUTE'), 'LOGOUT');
INSERT INTO logintracking VALUES ('U7', TRUNC(SYSDATE) - 100 + NUMTODSINTERVAL(540, 'MINUTE'), 'LOGIN');
INSERT INTO logintracking VALUES ('U8', TRUNC(SYSDATE) - 10 + NUMTODSINTERVAL(560, 'MINUTE'), 'LOGIN');
INSERT INTO logintracking VALUES ('U8', TRUNC(SYSDATE) - 10 + NUMTODSINTERVAL(565, 'MINUTE'), 'RESTART');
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
CREATE TABLE crontaskhistory (crontaskname VARCHAR(100), instancename VARCHAR(100), starttime DATE, endtime DATE);
INSERT INTO crontaskhistory VALUES ('JOBA', 'I1', TRUNC(SYSDATE) - 5 + NUMTODSINTERVAL(60, 'MINUTE'), TRUNC(SYSDATE) - 5 + NUMTODSINTERVAL(90, 'MINUTE'));
INSERT INTO crontaskhistory VALUES ('JOBA', 'I1', TRUNC(SYSDATE) - 4 + NUMTODSINTERVAL(1410, 'MINUTE'), TRUNC(SYSDATE) - 3 + NUMTODSINTERVAL(60, 'MINUTE'));
INSERT INTO crontaskhistory VALUES ('JOBA', 'I1', TRUNC(SYSDATE) - 40 + NUMTODSINTERVAL(60, 'MINUTE'), TRUNC(SYSDATE) - 40 + NUMTODSINTERVAL(300, 'MINUTE'));
INSERT INTO crontaskhistory VALUES ('JOBB', 'I1', TRUNC(SYSDATE) - 2 + NUMTODSINTERVAL(60, 'MINUTE'), NULL);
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
CREATE TABLE maxintmsgtrk (extsysname VARCHAR(100), ifacename VARCHAR(100), initialdate DATE);
INSERT INTO maxintmsgtrk VALUES ('EXT1', 'OUT1', TRUNC(SYSDATE) - 3 + NUMTODSINTERVAL(600, 'MINUTE'));
INSERT INTO maxintmsgtrk VALUES ('EXT1', 'OUT1', TRUNC(SYSDATE) - 3 + NUMTODSINTERVAL(620, 'MINUTE'));
INSERT INTO maxintmsgtrk VALUES ('EXT1', 'OUT1', TRUNC(SYSDATE) - 3 + NUMTODSINTERVAL(659, 'MINUTE'));
INSERT INTO maxintmsgtrk VALUES ('EXT1', 'OUT1', TRUNC(SYSDATE) - 3 + NUMTODSINTERVAL(660, 'MINUTE'));
INSERT INTO maxintmsgtrk VALUES ('EXT1', 'OUT1', TRUNC(SYSDATE) - 60 + NUMTODSINTERVAL(600, 'MINUTE'));
CREATE TABLE report (reportname VARCHAR(100), appname VARCHAR(100));
INSERT INTO report VALUES ('R1', 'WOTRACK');
INSERT INTO report VALUES ('R2', 'WOTRACK');
INSERT INTO report VALUES ('R1', 'ASSET');
CREATE TABLE reportusagelog (reportname VARCHAR(100), appname VARCHAR(100), userid VARCHAR(100), startdate DATE, enddate DATE);
INSERT INTO reportusagelog VALUES ('R1', 'WOTRACK', 'U1', TRUNC(SYSDATE) - 5 + NUMTODSINTERVAL(540, 'MINUTE'), TRUNC(SYSDATE) - 5 + NUMTODSINTERVAL(555, 'MINUTE'));
INSERT INTO reportusagelog VALUES ('R1', 'WOTRACK', 'U2', TRUNC(SYSDATE) - 5 + NUMTODSINTERVAL(570, 'MINUTE'), TRUNC(SYSDATE) - 5 + NUMTODSINTERVAL(575, 'MINUTE'));
INSERT INTO reportusagelog VALUES ('R1', 'WOTRACK', 'U1', TRUNC(SYSDATE) - 500 + NUMTODSINTERVAL(540, 'MINUTE'), TRUNC(SYSDATE) - 500 + NUMTODSINTERVAL(550, 'MINUTE'));
INSERT INTO reportusagelog VALUES ('R1', 'ASSET', 'U1', TRUNC(SYSDATE) - 5 + NUMTODSINTERVAL(600, 'MINUTE'), NULL);
CREATE TABLE mxbig (id NUMBER, pad VARCHAR2(700), body VARCHAR2(3000));
INSERT INTO mxbig SELECT LEVEL, RPAD(TO_CHAR(LEVEL), 700, 'x'), RPAD('y', 3000, 'y') FROM dual CONNECT BY LEVEL <= 5000;
CREATE INDEX mxbig_i ON mxbig (pad);
CREATE TABLE mxlob (id NUMBER, body CLOB);
INSERT INTO mxlob SELECT LEVEL, TO_CLOB(RPAD('x', 4000, 'x')) || TO_CLOB(RPAD('x', 4000, 'x')) FROM dual CONNECT BY LEVEL <= 800;
COMMIT;
BEGIN DBMS_SCHEDULER.CREATE_JOB(job_name => 'MXJOB', job_type => 'PLSQL_BLOCK', job_action => 'BEGIN NULL; END;', enabled => FALSE); END;
/
GRANT SELECT ON maxvars TO mxread;
GRANT SELECT ON workorder TO mxread;
GRANT SELECT ON ticket TO mxread;
GRANT SELECT ON wostatus TO mxread;
GRANT SELECT ON labtrans TO mxread;
GRANT SELECT ON matusetrans TO mxread;
GRANT SELECT ON matrectrans TO mxread;
GRANT SELECT ON docinfo TO mxread;
GRANT SELECT ON logintracking TO mxread;
GRANT SELECT ON maxsession TO mxread;
GRANT SELECT ON maxuser TO mxread;
GRANT SELECT ON crontaskinstance TO mxread;
GRANT SELECT ON crontaskhistory TO mxread;
GRANT SELECT ON maxextsystem TO mxread;
GRANT SELECT ON maxextifacein TO mxread;
GRANT SELECT ON maxextifaceout TO mxread;
GRANT SELECT ON maxendpoint TO mxread;
GRANT SELECT ON maxintmsgtrk TO mxread;
GRANT SELECT ON report TO mxread;
GRANT SELECT ON reportusagelog TO mxread;
CREATE VIEW v_m00 AS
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
FROM   needed n;
CREATE VIEW v_m01 AS
SELECT 'DATABASE VERSION' AS item, MAX(banner) AS item_value
FROM   v$version WHERE banner LIKE 'Oracle%'
UNION ALL
SELECT 'MEASURED AT', TO_CHAR(SYSDATE, 'YYYY-MM-DD HH24:MI') FROM dual
UNION ALL
SELECT 'MAXIMO VERSION', varvalue FROM maxvars WHERE varname = 'MAXUPG';
CREATE VIEW v_m02 AS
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
            ELSE 'OTHER' END;
CREATE VIEW v_m02b AS
SELECT 'DATABASE FILES' AS area, ROUND(SUM(bytes) / 1048576) AS size_mb
FROM   dba_data_files;
CREATE VIEW v_m03 AS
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
FROM   matrectrans GROUP BY EXTRACT(YEAR FROM transdate);
CREATE VIEW v_m04 AS
SELECT TO_CHAR(TRUNC(start_time, 'MM'), 'YYYY-MM-DD') AS month_start,
       ROUND(MAX(input_bytes) / 1048576) AS size_mb
FROM   v$rman_backup_job_details
WHERE  input_type = 'DB FULL'
AND    status LIKE 'COMPLETED%'
GROUP  BY TRUNC(start_time, 'MM');
CREATE VIEW v_m05 AS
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
WHERE  x.rn <= 30;
CREATE VIEW v_m06 AS
SELECT COALESCE(urltype, '(empty)') AS url_type, EXTRACT(YEAR FROM createdate) AS year_created, COUNT(*) AS documents
FROM   docinfo
GROUP  BY COALESCE(urltype, '(empty)'), EXTRACT(YEAR FROM createdate);
CREATE VIEW v_m07 AS
SELECT attemptresult AS attempt_result, COUNT(*) AS rows_found,
       TO_CHAR(MIN(attemptdate), 'YYYY-MM-DD HH24:MI') AS first_seen, TO_CHAR(MAX(attemptdate), 'YYYY-MM-DD HH24:MI') AS last_seen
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
GROUP  BY s.slot_start;
CREATE VIEW v_m09 AS
SELECT servername AS server_name, COUNT(*) AS sessions, COUNT(DISTINCT userid) AS users_now
FROM   maxsession
GROUP  BY servername;
CREATE VIEW v_m10 AS
SELECT mu.status AS account_status, mu.type AS user_type, COUNT(*) AS accounts, COUNT(l.userid) AS signed_in_90_days
FROM   maxuser mu
LEFT   JOIN (SELECT DISTINCT userid FROM logintracking
             WHERE  attemptresult = 'LOGIN' AND attemptdate >= SYSDATE - 90) l ON l.userid = mu.userid
GROUP  BY mu.status, mu.type;
CREATE VIEW v_m11 AS
SELECT crontaskname AS cron_task, instancename AS instance_name, schedule, active
FROM   crontaskinstance;
CREATE VIEW v_m12 AS
SELECT crontaskname AS cron_task, instancename AS instance_name, COUNT(*) AS runs,
       ROUND(COALESCE(SUM((endtime - starttime) * 1440), 0)) AS total_minutes,
       ROUND(COALESCE(MAX((endtime - starttime) * 1440), 0)) AS longest_minutes
FROM   crontaskhistory
WHERE  starttime >= SYSDATE - 30
GROUP  BY crontaskname, instancename;
CREATE VIEW v_m13 AS
SELECT job_name, CASE WHEN enabled = 'TRUE' THEN 'YES' ELSE 'NO' END AS enabled,
       TO_CHAR(last_start_date, 'YYYY-MM-DD HH24:MI') AS last_run
FROM   dba_scheduler_jobs
WHERE  owner = SYS_CONTEXT('USERENV', 'CURRENT_SCHEMA');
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
              TRUNC(initialdate, 'HH24') AS msg_hour, COUNT(*) AS messages
       FROM   maxintmsgtrk
       WHERE  initialdate >= SYSDATE - 30
       GROUP  BY extsysname, ifacename, TRUNC(initialdate, 'HH24')) h
GROUP  BY external_system, interface_name;
CREATE VIEW v_m17 AS
SELECT r.reportname AS report_name, r.appname AS application_name, COUNT(u.reportname) AS runs,
       COUNT(DISTINCT u.userid) AS run_by_users, TO_CHAR(MAX(u.startdate), 'YYYY-MM-DD HH24:MI') AS last_run
FROM   report r
LEFT   JOIN reportusagelog u ON u.reportname = r.reportname AND u.appname = r.appname
                            AND u.startdate >= ADD_MONTHS(SYSDATE, -12)
GROUP  BY r.reportname, r.appname;
CREATE VIEW v_m18 AS
SELECT TO_CHAR(hour_start, 'YYYY-MM-DD HH24:MI') AS hour_start, COUNT(*) AS report_runs,
       ROUND(COALESCE(SUM(run_minutes), 0)) AS run_minutes
FROM  (SELECT TRUNC(startdate, 'HH24') AS hour_start,
              (enddate - startdate) * 1440 AS run_minutes
       FROM   reportusagelog
       WHERE  startdate >= SYSDATE - 35) h
GROUP  BY hour_start;
EXIT
