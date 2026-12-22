-- SCAITECHS sorting of ORACLE scripts for a Maximo move to DB2, v1.0, December 2026
-- Database: ORACLE
-- Read-only: every statement is a SELECT. Run it on a restored copy.
-- Not run on every release: test it on a copy first.
-- Provided as is, no warranty, not advice, test outside production.
-- SCAITECHS LTD accepts no responsibility for its use.
--
-- Before you run: replace 'MAXIMO' and the prefix maximo. with the
-- owner of your Maximo schema.
-- A result is a CANDIDATE. Compare it with a clean installation of the
-- same release, fix level and add-ons.
-- ALL_ views show only what the login may see. Compare with DBA_ views.

-- 1. One pile for each table. Left out: the recycle bin (dropped) and
--    the helper tables of ORACLE Text (DR$)
--    PRODUCT is not proof: a table added by a script may lack the mark.
--    UNKNOWN can hold technical tables, such as integration queues or
--    backup tables that start with XX
SELECT t.table_name,
       CASE WHEN o.entityname IS NULL THEN 'UNKNOWN TO MAXIMO'
            WHEN o.userdefined = 1    THEN 'CONFIGURED'
            ELSE 'PRODUCT' END AS pile
FROM   all_tables t
LEFT JOIN (SELECT UPPER(entityname) AS entityname, MIN(userdefined) AS userdefined
           FROM   maximo.maxobject
           WHERE  persistent = 1
           GROUP  BY UPPER(entityname)) o
       ON o.entityname = t.table_name
WHERE  t.owner = 'MAXIMO'
AND    t.dropped = 'NO'
AND    t.table_name NOT LIKE 'DR$%'
ORDER  BY pile, t.table_name;

-- 2. The three numbers
SELECT pile, COUNT(*) AS tables_found
FROM  (SELECT CASE WHEN o.entityname IS NULL THEN 'UNKNOWN TO MAXIMO'
                   WHEN o.userdefined = 1    THEN 'CONFIGURED'
                   ELSE 'PRODUCT' END AS pile
       FROM   all_tables t
       LEFT JOIN (SELECT UPPER(entityname) AS entityname, MIN(userdefined) AS userdefined
                  FROM   maximo.maxobject
                  WHERE  persistent = 1
                  GROUP  BY UPPER(entityname)) o
              ON o.entityname = t.table_name
       WHERE  t.owner = 'MAXIMO'
       AND    t.dropped = 'NO'
       AND    t.table_name NOT LIKE 'DR$%') s
GROUP  BY pile
ORDER  BY pile;

-- 3. Custom columns inside product tables: they move as configuration
SELECT a.objectname, a.attributename, a.maxtype, a.length, a.scale
FROM   maximo.maxattribute a
JOIN   maximo.maxobject b ON b.objectname = a.objectname
WHERE  a.userdefined = 1
AND    b.userdefined = 0
AND    a.persistent = 1
ORDER  BY a.objectname, a.attributename;

-- 4. Objects by type: compare with the number of scripts you received.
--    Some types, such as LOB, have no script of their own
SELECT o.object_type, COUNT(*) AS objects_found
FROM   all_objects o
WHERE  o.owner = 'MAXIMO'
AND    o.object_name NOT LIKE 'BIN$%'
GROUP  BY o.object_type
ORDER  BY o.object_type;
