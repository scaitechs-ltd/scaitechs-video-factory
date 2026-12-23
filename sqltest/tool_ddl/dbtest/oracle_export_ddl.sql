-- Test only. The real DDL of the invented objects, as ORACLE writes it.
SET LONG 1000000 LONGCHUNKSIZE 32767 LINESIZE 32767 PAGESIZE 0 TRIMSPOOL ON TRIMOUT ON FEEDBACK OFF HEADING OFF ECHO OFF
EXEC DBMS_METADATA.SET_TRANSFORM_PARAM(DBMS_METADATA.SESSION_TRANSFORM, 'SQLTERMINATOR', TRUE)
SELECT DBMS_METADATA.GET_DDL('TABLE', table_name) FROM user_tables WHERE temporary = 'N' ORDER BY table_name;
SELECT DBMS_METADATA.GET_DDL('INDEX', i.index_name) FROM user_indexes i WHERE i.index_type <> 'LOB' AND i.generated = 'N' AND NOT EXISTS (SELECT 1 FROM user_constraints c WHERE c.index_name = i.index_name) ORDER BY i.index_name;
SELECT DBMS_METADATA.GET_DDL('SEQUENCE', sequence_name) FROM user_sequences ORDER BY sequence_name;
SELECT DBMS_METADATA.GET_DDL('VIEW', view_name) FROM user_views ORDER BY view_name;
SELECT DBMS_METADATA.GET_DDL('TRIGGER', trigger_name) FROM user_triggers ORDER BY trigger_name;
SELECT DBMS_METADATA.GET_DDL('PACKAGE', object_name) FROM user_objects WHERE object_type = 'PACKAGE' ORDER BY object_name;
SELECT DBMS_METADATA.GET_DEPENDENT_DDL('COMMENT', t.table_name) FROM user_tables t WHERE EXISTS (SELECT 1 FROM user_tab_comments c WHERE c.table_name = t.table_name AND c.comments IS NOT NULL) ORDER BY t.table_name;
