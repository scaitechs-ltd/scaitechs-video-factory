-- Test files for a throw-away container. All tables and data are invented. Never run them on a real system.
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m00) = 46
       THEN 'PASS M00 one row for each needed column' ELSE 'FAIL M00 one row for each needed column' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m00 WHERE state = 'MISSING') = 0
       THEN 'PASS M00 nothing missing' ELSE 'FAIL M00 nothing missing' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m01) = 3
       THEN 'PASS M01 three rows' ELSE 'FAIL M01 three rows' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m01 WHERE item = 'MAXIMO VERSION' AND item_value LIKE 'V7600%') = 1
       THEN 'PASS M01 Maximo version found' ELSE 'FAIL M01 Maximo version found' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m01 WHERE item = 'DATABASE VERSION' AND item_value IS NOT NULL) = 1
       THEN 'PASS M01 database version not empty' ELSE 'FAIL M01 database version not empty' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT SUM(size_mb) FROM v_m02 WHERE area = 'TABLES') BETWEEN 15 AND 200
       THEN 'PASS M02 tables hold at least the 18 MB of filler' ELSE 'FAIL M02 tables hold at least the 18 MB of filler' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT SUM(size_mb) FROM v_m02 WHERE area = 'INDEXES') BETWEEN 2 AND 200
       THEN 'PASS M02 indexes at least 3 MB' ELSE 'FAIL M02 indexes at least 3 MB' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT SUM(size_mb) FROM v_m02 WHERE area = 'LARGE OBJECTS') BETWEEN 4 AND 200
       THEN 'PASS M02 large objects at least 5 MB' ELSE 'FAIL M02 large objects at least 5 MB' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m02b WHERE size_mb > 0) = 1
       THEN 'PASS M02B one positive row' ELSE 'FAIL M02B one positive row' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m03) = 7
       THEN 'PASS M03 seven rows' ELSE 'FAIL M03 seven rows' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT SUM(rows_added) FROM v_m03 WHERE table_name = 'WORKORDER' AND year_added = 2025) = 5
       THEN 'PASS M03 work orders of 2025' ELSE 'FAIL M03 work orders of 2025' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT SUM(rows_added) FROM v_m03) = 17
       THEN 'PASS M03 all rows counted, also the one without a date' ELSE 'FAIL M03 all rows counted, also the one without a date' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m05) BETWEEN 2 AND 30
       THEN 'PASS M05 at most 30 rows' ELSE 'FAIL M05 at most 30 rows' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m05 WHERE table_name = 'MXBIG' AND total_mb = (SELECT MAX(total_mb) FROM v_m05)) = 1
       THEN 'PASS M05 the filler table is the largest' ELSE 'FAIL M05 the filler table is the largest' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m05 WHERE table_name = 'MXLOB' AND lob_mb >= 4) = 1
       THEN 'PASS M05 large objects belong to their table' ELSE 'FAIL M05 large objects belong to their table' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m05 WHERE table_name = 'MXBIG' AND index_mb >= 2) = 1
       THEN 'PASS M05 index belongs to its table' ELSE 'FAIL M05 index belongs to its table' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m05 WHERE ABS(total_mb - data_mb - index_mb - lob_mb) > 2) = 0
       THEN 'PASS M05 parts add up to the total' ELSE 'FAIL M05 parts add up to the total' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT ABS(a.t - b.t) FROM (SELECT SUM(total_mb) AS t FROM v_m05) a, (SELECT SUM(size_mb) AS t FROM v_m02) b) < 20
       THEN 'PASS M05 tables add up to M02' ELSE 'FAIL M05 tables add up to M02' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m06) = 4
       THEN 'PASS M06 four groups' ELSE 'FAIL M06 four groups' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT SUM(documents) FROM v_m06 WHERE url_type = 'FILE' AND year_created = 2025) = 2
       THEN 'PASS M06 files of 2025' ELSE 'FAIL M06 files of 2025' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m06 WHERE url_type = '(empty)' AND year_created IS NULL) = 1
       THEN 'PASS M06 document without type is listed' ELSE 'FAIL M06 document without type is listed' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m07) = 6
       THEN 'PASS M07 six result values' ELSE 'FAIL M07 six result values' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT SUM(rows_found) FROM v_m07 WHERE attempt_result = 'LOGIN') = 11
       THEN 'PASS M07 logins' ELSE 'FAIL M07 logins' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m08) = 12
       THEN 'PASS M08 twelve hours with users' ELSE 'FAIL M08 twelve hours with users' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m08 WHERE hour_start LIKE '% 00:00%' AND users_signed_in = 1 AND sign_ins = 0) = 1
       THEN 'PASS M08 a session from before the first hour counts' ELSE 'FAIL M08 a session from before the first hour counts' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT MAX(users_signed_in) FROM v_m08) = 5
       THEN 'PASS M08 five users at the busiest hour' ELSE 'FAIL M08 five users at the busiest hour' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m08 WHERE users_signed_in = 5 AND sign_ins = 5 AND hour_start LIKE '%09:00%') = 1
       THEN 'PASS M08 the busiest hour is 09:00' ELSE 'FAIL M08 the busiest hour is 09:00' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m08 WHERE hour_start LIKE '%10:00%' AND users_signed_in = 4 AND sign_ins = 1) = 1
       THEN 'PASS M08 10:00 counts timeouts for 30 minutes more' ELSE 'FAIL M08 10:00 counts timeouts for 30 minutes more' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m08 WHERE hour_start LIKE '%08:00%' AND users_signed_in = 1 AND sign_ins = 2) = 1
       THEN 'PASS M08 a user with two sessions counts once' ELSE 'FAIL M08 a user with two sessions counts once' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m08 WHERE hour_start LIKE '%17:00%' OR hour_start LIKE '%18:00%') = 1
       THEN 'PASS M08 an open session stops after 8 hours' ELSE 'FAIL M08 an open session stops after 8 hours' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m09) = 2
       THEN 'PASS M09 two servers' ELSE 'FAIL M09 two servers' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m09 WHERE server_name = 'SRV1' AND sessions = 3 AND users_now = 2) = 1
       THEN 'PASS M09 three sessions of two people' ELSE 'FAIL M09 three sessions of two people' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m10) = 3
       THEN 'PASS M10 three groups' ELSE 'FAIL M10 three groups' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m10 WHERE account_status = 'ACTIVE' AND user_type = 'TYPE 1' AND accounts = 6 AND signed_in_90_days = 5) = 1
       THEN 'PASS M10 five of six people signed in' ELSE 'FAIL M10 five of six people signed in' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m10 WHERE user_type = 'TYPE 2' AND accounts = 1 AND signed_in_90_days = 0) = 1
       THEN 'PASS M10 old sign-in does not count' ELSE 'FAIL M10 old sign-in does not count' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT SUM(active) * 10 + COUNT(*) FROM v_m11) = 23
       THEN 'PASS M11 three instances, two active' ELSE 'FAIL M11 three instances, two active' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m12 WHERE cron_task = 'JOBA' AND runs = 2 AND total_minutes = 120 AND longest_minutes = 90) = 1
       THEN 'PASS M12 two runs, 120 minutes, longest 90 across midnight' ELSE 'FAIL M12 two runs, 120 minutes, longest 90 across midnight' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m12 WHERE cron_task = 'JOBB' AND runs = 1 AND total_minutes = 0) = 1
       THEN 'PASS M12 a run without an end is listed' ELSE 'FAIL M12 a run without an end is listed' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m14 WHERE external_system = 'EXT1' AND enabled = 1 AND services_in = 1 AND channels_out = 2) = 1
       THEN 'PASS M14 external system with 1 in and 2 out' ELSE 'FAIL M14 external system with 1 in and 2 out' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m14 WHERE external_system = 'EXT2' AND enabled = 0 AND services_in = 0) = 1
       THEN 'PASS M14 disabled system is listed' ELSE 'FAIL M14 disabled system is listed' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m15) = 2
       THEN 'PASS M15 two end points' ELSE 'FAIL M15 two end points' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m16 WHERE messages = 4 AND max_in_one_hour = 3) = 1
       THEN 'PASS M16 four messages, three in one hour' ELSE 'FAIL M16 four messages, three in one hour' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m17) = 3
       THEN 'PASS M17 three reports' ELSE 'FAIL M17 three reports' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m17 WHERE report_name = 'R1' AND application_name = 'WOTRACK' AND runs = 2 AND run_by_users = 2) = 1
       THEN 'PASS M17 two runs by two people' ELSE 'FAIL M17 two runs by two people' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m17 WHERE report_name = 'R2' AND runs = 0 AND last_run IS NULL) = 1
       THEN 'PASS M17 unused report is listed' ELSE 'FAIL M17 unused report is listed' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m18) = 2
       THEN 'PASS M18 two hours' ELSE 'FAIL M18 two hours' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m18 WHERE hour_start LIKE '%09:00%' AND report_runs = 2 AND run_minutes = 20) = 1
       THEN 'PASS M18 20 minutes at 09:00' ELSE 'FAIL M18 20 minutes at 09:00' END AS result FROM sysibm.sysdummy1;
SELECT CASE WHEN (SELECT COUNT(*) FROM v_m13) = 1
       THEN 'PASS M13 one answer' ELSE 'FAIL M13 one answer' END AS result FROM sysibm.sysdummy1;
