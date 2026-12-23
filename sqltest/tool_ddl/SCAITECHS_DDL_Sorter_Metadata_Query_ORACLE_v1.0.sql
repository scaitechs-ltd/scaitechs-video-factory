-- SCAITECHS metadata export for the DDL sorter, ORACLE to DB2, v1.0, 23 December 2026
-- Database: ORACLE. Read-only: one SELECT. Run it on a restored copy.
-- Independent: not connected with IBM, Oracle or Microsoft. Provided as is, no
-- warranty, not professional advice. A DBA must check the result on a copy.
--
-- 1. Replace maximo. and 'MAXIMO' with the owner of your Maximo schema.
-- 2. Run it, and save the result as CSV with the header line. In SQL*Plus:
--      SET MARKUP CSV ON
--      SET FEEDBACK OFF
--      SPOOL metadata.csv
--      @this_file.sql
--      SPOOL OFF
-- The row CHECK / ROWS holds the number of the other rows. The sorter refuses a
-- file in which this number is wrong, because a cut export would make tables of
-- Maximo look unknown.
-- ALL_OBJECTS shows only what the login may see. Use the schema owner.
WITH q AS (
SELECT 'DICTIONARY' AS record_source,
       CASE WHEN MAX(isview) = 1 THEN 'VIEW' ELSE 'TABLE' END AS object_type,
       UPPER(entityname) AS object_name,
       CAST(NULL AS VARCHAR2(128)) AS table_name,
       MIN(userdefined) AS userdefined
FROM   maximo.maxobject
WHERE  persistent = 1
AND    entityname IS NOT NULL
GROUP  BY UPPER(entityname)
UNION ALL
SELECT 'DICTIONARY', 'COLUMN', UPPER(a.columnname), UPPER(o.entityname), MIN(a.userdefined)
FROM   maximo.maxattribute a
JOIN   maximo.maxobject o ON o.objectname = a.objectname
WHERE  a.persistent = 1
AND    o.persistent = 1
AND    a.columnname IS NOT NULL
AND    o.entityname IS NOT NULL
GROUP  BY UPPER(a.columnname), UPPER(o.entityname)
UNION ALL
SELECT 'DICTIONARY', 'VIEWNAME', UPPER(viewname), CAST(NULL AS VARCHAR2(128)), CAST(NULL AS NUMBER)
FROM   maximo.maxview
WHERE  viewname IS NOT NULL
UNION ALL
SELECT 'DICTIONARY', 'INDEX', UPPER(name), UPPER(tbname), CAST(NULL AS NUMBER)
FROM   maximo.maxsysindexes
WHERE  name IS NOT NULL
UNION ALL
SELECT 'DICTIONARY', 'SEQUENCE', UPPER(sequencename), UPPER(tbname), CAST(NULL AS NUMBER)
FROM   maximo.maxsequence
WHERE  sequencename IS NOT NULL
UNION ALL
SELECT 'DATABASE', object_type, object_name, CAST(NULL AS VARCHAR2(128)), CAST(NULL AS NUMBER)
FROM   all_objects
WHERE  owner = 'MAXIMO'
AND    generated = 'N'
AND    object_name NOT LIKE 'BIN$%'
AND    object_type IN ('TABLE', 'VIEW', 'INDEX', 'SEQUENCE', 'TRIGGER', 'PROCEDURE',
                       'FUNCTION', 'PACKAGE', 'PACKAGE BODY', 'TYPE', 'TYPE BODY',
                       'SYNONYM', 'MATERIALIZED VIEW')
)
SELECT record_source, object_type, object_name, table_name, userdefined FROM q
UNION ALL
SELECT 'CHECK', 'ROWS', TO_CHAR(COUNT(*)), CAST(NULL AS VARCHAR2(128)), CAST(NULL AS NUMBER) FROM q
ORDER  BY 1, 2, 3, 4;
