# Independent review: DDL sorter and converter, ORACLE to DB2, v1.0
23 December 2026. The reviewer did not write the tool.

**Verdict: GREEN, apart from the real database test.** That test must run again: the tool and its tests changed in this
review. No database was used here. The DB2 rules were judged from knowledge of DB2 for Linux, UNIX and Windows; web
searches returned only page titles, so they confirmed nothing.

## What was tested
- About 40 small DDL examples written for this review, run against the first version and the corrected one.
- Command line: names with blanks and accents, swapped inputs, a file as output folder, unreadable bytes, SQL*Plus
  prompts in the file, existing and linked output files.
- All 41 unit tests (30 by the author, 11 new in the class `Review`), with 6,000 damaged inputs in the fuzz test: passed.
- The invented sample, before and after: the DB2 statements are the same. Only remarks were added.
- Not run on Windows.

## Faults found and fixed
Changed meaning, accepted by DB2:
1. `CHECK (t = c)` with VARCHAR2 and CHAR, or `t <> 'N '`: blanks at the end count on ORACLE, not on DB2. Now listed. Other
   VARCHAR2 comparisons get a remark, and so do primary keys on text.
2. Table with a column `"USER"`, then `CREATE VIEW v AS SELECT user FROM t`: became the column, but ORACLE reads the login.
   The same for ROWNUM and similar words. Now listed.
3. Column `true`: written without quotes, which DB2 can read as a truth value. Now quoted.
4. `FOREIGN KEY (a, b) ... ON DELETE SET NULL` with only `a` NOT NULL: ORACLE stops the delete, DB2 empties `b`. Now listed.
5. Silent differences now stated: DB2 cuts surplus decimals and ORACLE rounds; BIGINT keys accept more digits;
   `TIMESTAMP DEFAULT SYSDATE` also stores parts of a second on DB2.

Wrong class, or objects lost:
6. An index of an UNKNOWN table was STANDARD ("Maximo creates it") if Maximo knew the name on another table, or if the
   table was gone from Maximo. Now UNKNOWN: listed for the name clash, or converted.
7. `CREATE PUBLIC SYNONYM zz_a` pushed the table `zz_a` out as "created more than once". The same for a table of another
   schema with `--owner`. Fixed.
8. A foreign key added by ALTER TABLE that cannot be converted took the whole table with it. Now only the ALTER is listed,
   and the table says that a rule is missing.
9. A standard table with columns `a` and `"a"`: the second one was not reported. Fixed. A table without column rows in the
   export now says that its columns were not checked.

DB2 would refuse, or names were wrong:
10. One name for a unique constraint and an index on another table; a default above 254 bytes; a sequence step above
    BIGINT; a name ending with a blank. Now listed.
11. More than 500 columns need a page of 8 KB: remark added. The German sharp s no longer becomes SS.
12. `DROP PUBLIC SYNONYM x` and `COMMENT ON MATERIALIZED VIEW x` showed a wrong object name. Fixed.

Summary and promises:
13. A table scripted twice counted as two tables. Now different tables are counted.
14. The summary now names the schema read as Maximo and warns if `--owner` matches nothing.
15. The disclaimer was missing in the summary and in the listed file. Added.
16. A listed INSTEAD OF trigger is now mentioned on its converted view.

## What stays limited
- STANDARD is not proof. The export has no list of triggers or code, and does not say which schema it came from.
- `ALTER TABLE ... ENABLE ALL TRIGGERS`, `ALTER INDEX ... REBUILD` and similar take the object out: careful, not wrong.
- Text comparison follows a normal DB2 database (binary order, no ORACLE compatibility mode).
- The result can still be loaded wrongly: empty texts, blanks at the end, decimals, time zones. The summary says so.
- Windows-1252 is a guess when a file is not UTF-8. Another old code page needs `--encoding`.
- If the disk fails while the four files are written, some can be missing.
- The 254-byte, 500-column and blank-in-name rules are not covered by the present database test.
