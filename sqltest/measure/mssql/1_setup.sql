-- Test files for a throw-away container. All tables and data are invented. Never run them on a real system.
CREATE DATABASE mxtest;
GO
USE mxtest;
GO
CREATE TABLE maxvars (varname VARCHAR(100), varvalue VARCHAR(100));
GO
INSERT INTO maxvars VALUES ('MAXUPG', 'V7600-000 INVENTED');
GO
INSERT INTO maxvars VALUES ('OTHER', 'X');
GO
CREATE TABLE workorder (reportdate DATETIME);
GO
INSERT INTO workorder VALUES ('20240615');
GO
INSERT INTO workorder VALUES ('20240615');
GO
INSERT INTO workorder VALUES ('20240615');
GO
INSERT INTO workorder VALUES ('20250615');
GO
INSERT INTO workorder VALUES ('20250615');
GO
INSERT INTO workorder VALUES ('20250615');
GO
INSERT INTO workorder VALUES ('20250615');
GO
INSERT INTO workorder VALUES ('20250615');
GO
CREATE TABLE ticket (reportdate DATETIME);
GO
INSERT INTO ticket VALUES ('20250615');
GO
INSERT INTO ticket VALUES ('20250615');
GO
CREATE TABLE wostatus (changedate DATETIME);
GO
INSERT INTO wostatus VALUES ('20250615');
GO
INSERT INTO wostatus VALUES ('20250615');
GO
INSERT INTO wostatus VALUES ('20250615');
GO
INSERT INTO wostatus VALUES ('20250615');
GO
CREATE TABLE labtrans (transdate DATETIME);
GO
INSERT INTO labtrans VALUES ('20240615');
GO
CREATE TABLE matusetrans (transdate DATETIME);
GO
INSERT INTO matusetrans VALUES ('20250615');
GO
CREATE TABLE matrectrans (transdate DATETIME);
GO
INSERT INTO matrectrans VALUES (NULL);
GO
CREATE TABLE docinfo (urltype VARCHAR(100), createdate DATETIME);
GO
INSERT INTO docinfo VALUES ('FILE', '20240615');
GO
INSERT INTO docinfo VALUES ('FILE', '20250615');
GO
INSERT INTO docinfo VALUES ('FILE', '20250615');
GO
INSERT INTO docinfo VALUES ('URL', '20250615');
GO
INSERT INTO docinfo VALUES (NULL, NULL);
GO
CREATE TABLE logintracking (userid VARCHAR(100), attemptdate DATETIME, attemptresult VARCHAR(100));
GO
INSERT INTO logintracking VALUES ('U1', DATEADD(minute, 545, CAST(DATEADD(day, -10, CAST(GETDATE() AS date)) AS datetime)), 'LOGIN');
GO
INSERT INTO logintracking VALUES ('U1', DATEADD(minute, 590, CAST(DATEADD(day, -10, CAST(GETDATE() AS date)) AS datetime)), 'LOGOUT');
GO
INSERT INTO logintracking VALUES ('U1', DATEADD(minute, 610, CAST(DATEADD(day, -10, CAST(GETDATE() AS date)) AS datetime)), 'LOGIN');
GO
INSERT INTO logintracking VALUES ('U1', DATEADD(minute, 620, CAST(DATEADD(day, -10, CAST(GETDATE() AS date)) AS datetime)), 'LOGOUT');
GO
INSERT INTO logintracking VALUES ('U2', DATEADD(minute, 550, CAST(DATEADD(day, -10, CAST(GETDATE() AS date)) AS datetime)), 'LOGIN');
GO
INSERT INTO logintracking VALUES ('U2', DATEADD(minute, 585, CAST(DATEADD(day, -10, CAST(GETDATE() AS date)) AS datetime)), 'TIMEOUT');
GO
INSERT INTO logintracking VALUES ('U3', DATEADD(minute, 570, CAST(DATEADD(day, -10, CAST(GETDATE() AS date)) AS datetime)), 'LOGIN');
GO
INSERT INTO logintracking VALUES ('U3', DATEADD(minute, 720, CAST(DATEADD(day, -9, CAST(GETDATE() AS date)) AS datetime)), 'LOGIN');
GO
INSERT INTO logintracking VALUES ('U3', DATEADD(minute, 750, CAST(DATEADD(day, -9, CAST(GETDATE() AS date)) AS datetime)), 'LOGOUT');
GO
INSERT INTO logintracking VALUES ('U4', DATEADD(minute, 599, CAST(DATEADD(day, -10, CAST(GETDATE() AS date)) AS datetime)), 'LOGIN');
GO
INSERT INTO logintracking VALUES ('U4', DATEADD(minute, 600, CAST(DATEADD(day, -10, CAST(GETDATE() AS date)) AS datetime)), 'SYSLOGOUT');
GO
INSERT INTO logintracking VALUES ('U5', DATEADD(minute, 540, CAST(DATEADD(day, -10, CAST(GETDATE() AS date)) AS datetime)), 'FAILED');
GO
INSERT INTO logintracking VALUES ('U6', DATEADD(minute, 490, CAST(DATEADD(day, -10, CAST(GETDATE() AS date)) AS datetime)), 'LOGIN');
GO
INSERT INTO logintracking VALUES ('U6', DATEADD(minute, 500, CAST(DATEADD(day, -10, CAST(GETDATE() AS date)) AS datetime)), 'LOGOUT');
GO
INSERT INTO logintracking VALUES ('U6', DATEADD(minute, 539, CAST(DATEADD(day, -10, CAST(GETDATE() AS date)) AS datetime)), 'LOGIN');
GO
INSERT INTO logintracking VALUES ('U6', DATEADD(minute, 540, CAST(DATEADD(day, -10, CAST(GETDATE() AS date)) AS datetime)), 'LOGOUT');
GO
INSERT INTO logintracking VALUES ('U9', DATEADD(minute, 1430, CAST(DATEADD(day, -36, CAST(GETDATE() AS date)) AS datetime)), 'LOGIN');
GO
INSERT INTO logintracking VALUES ('U9', DATEADD(minute, 20, CAST(DATEADD(day, -35, CAST(GETDATE() AS date)) AS datetime)), 'LOGOUT');
GO
INSERT INTO logintracking VALUES ('U7', DATEADD(minute, 540, CAST(DATEADD(day, -100, CAST(GETDATE() AS date)) AS datetime)), 'LOGIN');
GO
INSERT INTO logintracking VALUES ('U8', DATEADD(minute, 560, CAST(DATEADD(day, -10, CAST(GETDATE() AS date)) AS datetime)), 'LOGIN');
GO
INSERT INTO logintracking VALUES ('U8', DATEADD(minute, 565, CAST(DATEADD(day, -10, CAST(GETDATE() AS date)) AS datetime)), 'RESTART');
GO
CREATE TABLE maxsession (servername VARCHAR(100), userid VARCHAR(100));
GO
INSERT INTO maxsession VALUES ('SRV1', 'U1');
GO
INSERT INTO maxsession VALUES ('SRV1', 'U1');
GO
INSERT INTO maxsession VALUES ('SRV1', 'U2');
GO
INSERT INTO maxsession VALUES ('SRV2', 'U3');
GO
CREATE TABLE maxuser (userid VARCHAR(100), status VARCHAR(100), type VARCHAR(100));
GO
INSERT INTO maxuser VALUES ('U1', 'ACTIVE', 'TYPE 1');
GO
INSERT INTO maxuser VALUES ('U2', 'ACTIVE', 'TYPE 1');
GO
INSERT INTO maxuser VALUES ('U3', 'ACTIVE', 'TYPE 1');
GO
INSERT INTO maxuser VALUES ('U4', 'ACTIVE', 'TYPE 1');
GO
INSERT INTO maxuser VALUES ('U5', 'ACTIVE', 'TYPE 1');
GO
INSERT INTO maxuser VALUES ('U6', 'ACTIVE', 'TYPE 1');
GO
INSERT INTO maxuser VALUES ('U7', 'ACTIVE', 'TYPE 2');
GO
INSERT INTO maxuser VALUES ('U8', 'INACTIVE', 'TYPE 1');
GO
CREATE TABLE crontaskinstance (crontaskname VARCHAR(100), instancename VARCHAR(100), schedule VARCHAR(100), active DECIMAL(10,0));
GO
INSERT INTO crontaskinstance VALUES ('JOBA', 'I1', '1h,*,0,0,*,*,*,*,*,*', 1);
GO
INSERT INTO crontaskinstance VALUES ('JOBA', 'I2', '1h,*,0,0,*,*,*,*,*,*', 0);
GO
INSERT INTO crontaskinstance VALUES ('JOBB', 'I1', '1h,*,0,0,*,*,*,*,*,*', 1);
GO
CREATE TABLE crontaskhistory (crontaskname VARCHAR(100), instancename VARCHAR(100), starttime DATETIME, endtime DATETIME);
GO
INSERT INTO crontaskhistory VALUES ('JOBA', 'I1', DATEADD(minute, 60, CAST(DATEADD(day, -5, CAST(GETDATE() AS date)) AS datetime)), DATEADD(minute, 90, CAST(DATEADD(day, -5, CAST(GETDATE() AS date)) AS datetime)));
GO
INSERT INTO crontaskhistory VALUES ('JOBA', 'I1', DATEADD(minute, 1410, CAST(DATEADD(day, -4, CAST(GETDATE() AS date)) AS datetime)), DATEADD(minute, 60, CAST(DATEADD(day, -3, CAST(GETDATE() AS date)) AS datetime)));
GO
INSERT INTO crontaskhistory VALUES ('JOBA', 'I1', DATEADD(minute, 60, CAST(DATEADD(day, -40, CAST(GETDATE() AS date)) AS datetime)), DATEADD(minute, 300, CAST(DATEADD(day, -40, CAST(GETDATE() AS date)) AS datetime)));
GO
INSERT INTO crontaskhistory VALUES ('JOBB', 'I1', DATEADD(minute, 60, CAST(DATEADD(day, -2, CAST(GETDATE() AS date)) AS datetime)), NULL);
GO
CREATE TABLE maxextsystem (extsysname VARCHAR(100), enabled DECIMAL(10,0));
GO
INSERT INTO maxextsystem VALUES ('EXT1', 1);
GO
INSERT INTO maxextsystem VALUES ('EXT2', 0);
GO
CREATE TABLE maxextifacein (extsysname VARCHAR(100), ifacename VARCHAR(100), enabled DECIMAL(10,0));
GO
INSERT INTO maxextifacein VALUES ('EXT1', 'IN1', 1);
GO
INSERT INTO maxextifacein VALUES ('EXT1', 'IN2', 0);
GO
CREATE TABLE maxextifaceout (extsysname VARCHAR(100), ifacename VARCHAR(100), enabled DECIMAL(10,0));
GO
INSERT INTO maxextifaceout VALUES ('EXT1', 'OUT1', 1);
GO
INSERT INTO maxextifaceout VALUES ('EXT1', 'OUT2', 1);
GO
CREATE TABLE maxendpoint (endpointname VARCHAR(100), handlername VARCHAR(100));
GO
INSERT INTO maxendpoint VALUES ('EP1', 'WEBSERVICE');
GO
INSERT INTO maxendpoint VALUES ('EP2', 'FLATFILE');
GO
CREATE TABLE maxintmsgtrk (extsysname VARCHAR(100), ifacename VARCHAR(100), initialdate DATETIME);
GO
INSERT INTO maxintmsgtrk VALUES ('EXT1', 'OUT1', DATEADD(minute, 600, CAST(DATEADD(day, -3, CAST(GETDATE() AS date)) AS datetime)));
GO
INSERT INTO maxintmsgtrk VALUES ('EXT1', 'OUT1', DATEADD(minute, 620, CAST(DATEADD(day, -3, CAST(GETDATE() AS date)) AS datetime)));
GO
INSERT INTO maxintmsgtrk VALUES ('EXT1', 'OUT1', DATEADD(minute, 659, CAST(DATEADD(day, -3, CAST(GETDATE() AS date)) AS datetime)));
GO
INSERT INTO maxintmsgtrk VALUES ('EXT1', 'OUT1', DATEADD(minute, 660, CAST(DATEADD(day, -3, CAST(GETDATE() AS date)) AS datetime)));
GO
INSERT INTO maxintmsgtrk VALUES ('EXT1', 'OUT1', DATEADD(minute, 600, CAST(DATEADD(day, -60, CAST(GETDATE() AS date)) AS datetime)));
GO
CREATE TABLE report (reportname VARCHAR(100), appname VARCHAR(100));
GO
INSERT INTO report VALUES ('R1', 'WOTRACK');
GO
INSERT INTO report VALUES ('R2', 'WOTRACK');
GO
INSERT INTO report VALUES ('R1', 'ASSET');
GO
CREATE TABLE reportusagelog (reportname VARCHAR(100), appname VARCHAR(100), userid VARCHAR(100), startdate DATETIME, enddate DATETIME);
GO
INSERT INTO reportusagelog VALUES ('R1', 'WOTRACK', 'U1', DATEADD(minute, 540, CAST(DATEADD(day, -5, CAST(GETDATE() AS date)) AS datetime)), DATEADD(minute, 555, CAST(DATEADD(day, -5, CAST(GETDATE() AS date)) AS datetime)));
GO
INSERT INTO reportusagelog VALUES ('R1', 'WOTRACK', 'U2', DATEADD(minute, 570, CAST(DATEADD(day, -5, CAST(GETDATE() AS date)) AS datetime)), DATEADD(minute, 575, CAST(DATEADD(day, -5, CAST(GETDATE() AS date)) AS datetime)));
GO
INSERT INTO reportusagelog VALUES ('R1', 'WOTRACK', 'U1', DATEADD(minute, 540, CAST(DATEADD(day, -500, CAST(GETDATE() AS date)) AS datetime)), DATEADD(minute, 550, CAST(DATEADD(day, -500, CAST(GETDATE() AS date)) AS datetime)));
GO
INSERT INTO reportusagelog VALUES ('R1', 'ASSET', 'U1', DATEADD(minute, 600, CAST(DATEADD(day, -5, CAST(GETDATE() AS date)) AS datetime)), NULL);
GO
CREATE TABLE mxbig (id int, pad varchar(700), body varchar(3000));
GO
INSERT INTO mxbig SELECT TOP (5000) ROW_NUMBER() OVER (ORDER BY (SELECT NULL)), REPLICATE('x', 700), REPLICATE('y', 3000) FROM sys.all_objects a CROSS JOIN sys.all_objects b;
GO
CREATE INDEX mxbig_i ON mxbig (pad);
GO
CREATE TABLE mxlob (id int, body varchar(max));
GO
INSERT INTO mxlob SELECT TOP (800) ROW_NUMBER() OVER (ORDER BY (SELECT NULL)), REPLICATE(CAST('x' AS varchar(max)), 9000) FROM sys.all_objects a CROSS JOIN sys.all_objects b;
GO
EXEC msdb.dbo.sp_add_job @job_name = N'MXJOB', @enabled = 1;
GO
BACKUP DATABASE mxtest TO DISK = N'/var/opt/mssql/data/mxtest.bak';
GO
USE master;
GO
CREATE LOGIN mxread WITH PASSWORD = 'Test_12345';
GO
USE msdb;
GO
CREATE USER mxread FOR LOGIN mxread;
GO
GRANT SELECT ON dbo.backupset TO mxread;
GRANT SELECT ON dbo.sysjobs TO mxread;
GRANT SELECT ON dbo.sysjobhistory TO mxread;
GO
USE mxtest;
GO
CREATE USER mxread FOR LOGIN mxread WITH DEFAULT_SCHEMA = dbo;
GO
GRANT SELECT ON SCHEMA::dbo TO mxread;
GRANT VIEW DATABASE STATE TO mxread;
GO
CREATE VIEW v_m00 AS
WITH needed AS (
  SELECT 'MAXVARS' AS table_name, 'VARNAME' AS column_name, 'M01' AS used_by
  UNION ALL
  SELECT 'MAXVARS', 'VARVALUE', 'M01'
  UNION ALL
  SELECT 'WORKORDER', 'REPORTDATE', 'M03'
  UNION ALL
  SELECT 'TICKET', 'REPORTDATE', 'M03'
  UNION ALL
  SELECT 'WOSTATUS', 'CHANGEDATE', 'M03'
  UNION ALL
  SELECT 'LABTRANS', 'TRANSDATE', 'M03'
  UNION ALL
  SELECT 'MATUSETRANS', 'TRANSDATE', 'M03'
  UNION ALL
  SELECT 'MATRECTRANS', 'TRANSDATE', 'M03'
  UNION ALL
  SELECT 'DOCINFO', 'URLTYPE', 'M06'
  UNION ALL
  SELECT 'DOCINFO', 'CREATEDATE', 'M06'
  UNION ALL
  SELECT 'LOGINTRACKING', 'USERID', 'M07 M08 M10'
  UNION ALL
  SELECT 'LOGINTRACKING', 'ATTEMPTDATE', 'M07 M08 M10'
  UNION ALL
  SELECT 'LOGINTRACKING', 'ATTEMPTRESULT', 'M07 M08 M10'
  UNION ALL
  SELECT 'MAXSESSION', 'SERVERNAME', 'M09'
  UNION ALL
  SELECT 'MAXSESSION', 'USERID', 'M09'
  UNION ALL
  SELECT 'MAXUSER', 'USERID', 'M10'
  UNION ALL
  SELECT 'MAXUSER', 'STATUS', 'M10'
  UNION ALL
  SELECT 'MAXUSER', 'TYPE', 'M10'
  UNION ALL
  SELECT 'CRONTASKINSTANCE', 'CRONTASKNAME', 'M11'
  UNION ALL
  SELECT 'CRONTASKINSTANCE', 'INSTANCENAME', 'M11'
  UNION ALL
  SELECT 'CRONTASKINSTANCE', 'SCHEDULE', 'M11'
  UNION ALL
  SELECT 'CRONTASKINSTANCE', 'ACTIVE', 'M11'
  UNION ALL
  SELECT 'CRONTASKHISTORY', 'CRONTASKNAME', 'M12'
  UNION ALL
  SELECT 'CRONTASKHISTORY', 'INSTANCENAME', 'M12'
  UNION ALL
  SELECT 'CRONTASKHISTORY', 'STARTTIME', 'M12'
  UNION ALL
  SELECT 'CRONTASKHISTORY', 'ENDTIME', 'M12'
  UNION ALL
  SELECT 'MAXEXTSYSTEM', 'EXTSYSNAME', 'M14'
  UNION ALL
  SELECT 'MAXEXTSYSTEM', 'ENABLED', 'M14'
  UNION ALL
  SELECT 'MAXEXTIFACEIN', 'EXTSYSNAME', 'M14'
  UNION ALL
  SELECT 'MAXEXTIFACEIN', 'IFACENAME', 'M14'
  UNION ALL
  SELECT 'MAXEXTIFACEIN', 'ENABLED', 'M14'
  UNION ALL
  SELECT 'MAXEXTIFACEOUT', 'EXTSYSNAME', 'M14'
  UNION ALL
  SELECT 'MAXEXTIFACEOUT', 'IFACENAME', 'M14'
  UNION ALL
  SELECT 'MAXEXTIFACEOUT', 'ENABLED', 'M14'
  UNION ALL
  SELECT 'MAXENDPOINT', 'ENDPOINTNAME', 'M15'
  UNION ALL
  SELECT 'MAXENDPOINT', 'HANDLERNAME', 'M15'
  UNION ALL
  SELECT 'MAXINTMSGTRK', 'EXTSYSNAME', 'M16'
  UNION ALL
  SELECT 'MAXINTMSGTRK', 'IFACENAME', 'M16'
  UNION ALL
  SELECT 'MAXINTMSGTRK', 'INITIALDATE', 'M16'
  UNION ALL
  SELECT 'REPORT', 'REPORTNAME', 'M17'
  UNION ALL
  SELECT 'REPORT', 'APPNAME', 'M17'
  UNION ALL
  SELECT 'REPORTUSAGELOG', 'REPORTNAME', 'M17 M18'
  UNION ALL
  SELECT 'REPORTUSAGELOG', 'APPNAME', 'M17 M18'
  UNION ALL
  SELECT 'REPORTUSAGELOG', 'USERID', 'M17 M18'
  UNION ALL
  SELECT 'REPORTUSAGELOG', 'STARTDATE', 'M17 M18'
  UNION ALL
  SELECT 'REPORTUSAGELOG', 'ENDDATE', 'M17 M18'
)
SELECT n.table_name, n.column_name, n.used_by,
       CASE WHEN EXISTS (SELECT 1 FROM sys.columns c
                         JOIN   sys.objects o ON o.object_id = c.object_id AND o.type IN ('U', 'V')
                         WHERE  o.schema_id = SCHEMA_ID()
                         AND    UPPER(o.name) = n.table_name AND UPPER(c.name) = n.column_name)
            THEN 'OK' ELSE 'MISSING' END AS state
FROM   needed n;
GO
CREATE VIEW v_m01 AS
SELECT 'DATABASE VERSION' AS item,
       CAST(SERVERPROPERTY('ProductVersion') AS varchar(100)) + ' '
       + CAST(SERVERPROPERTY('Edition') AS varchar(100)) AS item_value
UNION ALL
SELECT 'MEASURED AT', CONVERT(char(16), GETDATE(), 120)
UNION ALL
SELECT 'MAXIMO VERSION', varvalue FROM maxvars WHERE varname = 'MAXUPG';
GO
CREATE VIEW v_m02 AS
WITH t AS (
  SELECT SUM(CASE WHEN p.index_id IN (0, 1)
                  THEN p.in_row_reserved_page_count + p.row_overflow_reserved_page_count ELSE 0 END) AS data_pages,
         SUM(CASE WHEN p.index_id > 1
                  THEN p.in_row_reserved_page_count + p.row_overflow_reserved_page_count ELSE 0 END) AS index_pages,
         SUM(p.lob_reserved_page_count) AS lob_pages
  FROM   sys.dm_db_partition_stats p
  JOIN   sys.tables o ON o.object_id = p.object_id
  WHERE  o.schema_id = SCHEMA_ID()
)
SELECT 'TABLES' AS area, CAST(ROUND(data_pages / 128.0, 0) AS bigint) AS size_mb FROM t
UNION ALL
SELECT 'INDEXES', CAST(ROUND(index_pages / 128.0, 0) AS bigint) FROM t
UNION ALL
SELECT 'LARGE OBJECTS', CAST(ROUND(lob_pages / 128.0, 0) AS bigint) FROM t;
GO
CREATE VIEW v_m02b AS
SELECT 'DATABASE FILES' AS area, CAST(ROUND(SUM(CAST(size AS bigint)) / 128.0, 0) AS bigint) AS size_mb
FROM   sys.database_files
WHERE  type_desc = 'ROWS';
GO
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
GO
CREATE VIEW v_m04 AS
SELECT CONVERT(char(7), backup_finish_date, 120) + '-01' AS month_start,
       CAST(ROUND(MAX(backup_size) / 1048576.0, 0) AS bigint) AS size_mb
FROM   msdb.dbo.backupset
WHERE  type = 'D'
AND    database_name = DB_NAME()
GROUP  BY CONVERT(char(7), backup_finish_date, 120);
GO
CREATE VIEW v_m05 AS
WITH part AS (
  SELECT o.name AS table_name,
         SUM(CASE WHEN p.index_id IN (0, 1) THEN p.row_count ELSE 0 END) AS rows_estimate,
         SUM(CASE WHEN p.index_id IN (0, 1)
                  THEN p.in_row_reserved_page_count + p.row_overflow_reserved_page_count ELSE 0 END) AS data_pages,
         SUM(CASE WHEN p.index_id > 1
                  THEN p.in_row_reserved_page_count + p.row_overflow_reserved_page_count ELSE 0 END) AS index_pages,
         SUM(p.lob_reserved_page_count) AS lob_pages
  FROM   sys.dm_db_partition_stats p
  JOIN   sys.tables o ON o.object_id = p.object_id
  WHERE  o.schema_id = SCHEMA_ID()
  GROUP  BY o.name
),
total AS (
  SELECT table_name, rows_estimate, data_pages, index_pages, lob_pages,
         ROW_NUMBER() OVER (ORDER BY data_pages + index_pages + lob_pages DESC, table_name) AS rn
  FROM   part
)
SELECT UPPER(table_name) AS table_name, rows_estimate,
       CAST(ROUND(data_pages / 128.0, 0) AS bigint) AS data_mb,
       CAST(ROUND(index_pages / 128.0, 0) AS bigint) AS index_mb,
       CAST(ROUND(lob_pages / 128.0, 0) AS bigint) AS lob_mb,
       CAST(ROUND((data_pages + index_pages + lob_pages) / 128.0, 0) AS bigint) AS total_mb
FROM   total
WHERE  rn <= 30;
GO
CREATE VIEW v_m06 AS
SELECT COALESCE(urltype, '(empty)') AS url_type, YEAR(createdate) AS year_created, COUNT(*) AS documents
FROM   docinfo
GROUP  BY COALESCE(urltype, '(empty)'), YEAR(createdate);
GO
CREATE VIEW v_m07 AS
SELECT attemptresult AS attempt_result, COUNT(*) AS rows_found,
       CONVERT(char(16), MIN(attemptdate), 120) AS first_seen, CONVERT(char(16), MAX(attemptdate), 120) AS last_seen
FROM   logintracking
GROUP  BY attemptresult;
GO
CREATE VIEW v_m08 AS
WITH ev AS (
  SELECT userid, attemptdate, attemptresult,
         LEAD(attemptdate) OVER (PARTITION BY userid
           ORDER BY attemptdate, CASE WHEN attemptresult = 'LOGIN' THEN 1 ELSE 0 END) AS next_date,
         LEAD(attemptresult) OVER (PARTITION BY userid
           ORDER BY attemptdate, CASE WHEN attemptresult = 'LOGIN' THEN 1 ELSE 0 END) AS next_result
  FROM   logintracking
  WHERE  attemptresult IN ('LOGIN', 'LOGOUT', 'TIMEOUT', 'SYSLOGOUT', 'RESTART')
  AND    attemptdate >= DATEADD(day, -36, CAST(GETDATE() AS date))
),
sessions AS (
  SELECT userid, attemptdate AS start_time,
         CASE WHEN next_result IN ('LOGOUT', 'RESTART')    THEN next_date
              WHEN next_result IN ('TIMEOUT', 'SYSLOGOUT') THEN DATEADD(minute, 30, next_date)
              WHEN next_date < DATEADD(hour, 8, attemptdate) THEN next_date
              ELSE DATEADD(hour, 8, attemptdate) END AS end_time
  FROM   ev
  WHERE  attemptresult = 'LOGIN'
),
slots AS (
  SELECT DATEADD(hour, n, CAST(DATEADD(day, -35, CAST(GETDATE() AS date)) AS datetime)) AS slot_start
  FROM   (SELECT CAST(ROW_NUMBER() OVER (ORDER BY object_id, column_id) AS int) - 1 AS n FROM sys.all_columns) q
  WHERE  n < 864
)
SELECT CONVERT(char(16), s.slot_start, 120) AS hour_start,
       COUNT(DISTINCT x.userid) AS users_signed_in,
       SUM(CASE WHEN x.start_time >= s.slot_start THEN 1 ELSE 0 END) AS sign_ins
FROM   slots s
JOIN   sessions x ON x.start_time < DATEADD(hour, 1, s.slot_start)
                 AND x.end_time   > s.slot_start
WHERE  s.slot_start <= GETDATE()
GROUP  BY s.slot_start;
GO
CREATE VIEW v_m09 AS
SELECT servername AS server_name, COUNT(*) AS sessions, COUNT(DISTINCT userid) AS users_now
FROM   maxsession
GROUP  BY servername;
GO
CREATE VIEW v_m10 AS
SELECT mu.status AS account_status, mu.type AS user_type, COUNT(*) AS accounts, COUNT(l.userid) AS signed_in_90_days
FROM   maxuser mu
LEFT   JOIN (SELECT DISTINCT userid FROM logintracking
             WHERE  attemptresult = 'LOGIN' AND attemptdate >= DATEADD(day, -90, GETDATE())) l ON l.userid = mu.userid
GROUP  BY mu.status, mu.type;
GO
CREATE VIEW v_m11 AS
SELECT crontaskname AS cron_task, instancename AS instance_name, schedule, active
FROM   crontaskinstance;
GO
CREATE VIEW v_m12 AS
SELECT crontaskname AS cron_task, instancename AS instance_name, COUNT(*) AS runs,
       CAST(ROUND(COALESCE(SUM(DATEDIFF(second, starttime, endtime) / 60.0), 0), 0) AS BIGINT) AS total_minutes,
       CAST(ROUND(COALESCE(MAX(DATEDIFF(second, starttime, endtime) / 60.0), 0), 0) AS BIGINT) AS longest_minutes
FROM   crontaskhistory
WHERE  starttime >= DATEADD(day, -30, GETDATE())
GROUP  BY crontaskname, instancename;
GO
CREATE VIEW v_m13 AS
SELECT j.name AS job_name, CASE WHEN j.enabled = 1 THEN 'YES' ELSE 'NO' END AS enabled,
       CONVERT(char(10), CONVERT(date, CAST(NULLIF(MAX(h.run_date), 0) AS char(8)), 112), 120) AS last_run
FROM   msdb.dbo.sysjobs j
LEFT   JOIN msdb.dbo.sysjobhistory h ON h.job_id = j.job_id AND h.step_id = 0
GROUP  BY j.name, j.enabled;
GO
CREATE VIEW v_m14 AS
SELECT s.extsysname AS external_system, s.enabled,
       (SELECT COUNT(*) FROM maxextifacein i  WHERE i.extsysname = s.extsysname AND i.enabled = 1) AS services_in,
       (SELECT COUNT(*) FROM maxextifaceout o WHERE o.extsysname = s.extsysname AND o.enabled = 1) AS channels_out
FROM   maxextsystem s;
GO
CREATE VIEW v_m15 AS
SELECT endpointname AS endpoint_name, handlername AS handler_name
FROM   maxendpoint;
GO
CREATE VIEW v_m16 AS
SELECT external_system, interface_name, SUM(messages) AS messages, MAX(messages) AS max_in_one_hour
FROM  (SELECT extsysname AS external_system, ifacename AS interface_name,
              DATEADD(hour, DATEDIFF(hour, 0, initialdate), 0) AS msg_hour, COUNT(*) AS messages
       FROM   maxintmsgtrk
       WHERE  initialdate >= DATEADD(day, -30, GETDATE())
       GROUP  BY extsysname, ifacename, DATEADD(hour, DATEDIFF(hour, 0, initialdate), 0)) h
GROUP  BY external_system, interface_name;
GO
CREATE VIEW v_m17 AS
SELECT r.reportname AS report_name, r.appname AS application_name, COUNT(u.reportname) AS runs,
       COUNT(DISTINCT u.userid) AS run_by_users, CONVERT(char(16), MAX(u.startdate), 120) AS last_run
FROM   report r
LEFT   JOIN reportusagelog u ON u.reportname = r.reportname AND u.appname = r.appname
                            AND u.startdate >= DATEADD(month, -12, GETDATE())
GROUP  BY r.reportname, r.appname;
GO
CREATE VIEW v_m18 AS
SELECT CONVERT(char(16), hour_start, 120) AS hour_start, COUNT(*) AS report_runs,
       CAST(ROUND(COALESCE(SUM(run_minutes), 0), 0) AS BIGINT) AS run_minutes
FROM  (SELECT DATEADD(hour, DATEDIFF(hour, 0, startdate), 0) AS hour_start,
              DATEDIFF(second, startdate, enddate) / 60.0 AS run_minutes
       FROM   reportusagelog
       WHERE  startdate >= DATEADD(day, -35, GETDATE())) h
GROUP  BY hour_start;
GO
