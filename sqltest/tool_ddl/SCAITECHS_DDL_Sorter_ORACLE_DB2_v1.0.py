#!/usr/bin/env python3
r"""SCAITECHS LTD - DDL sorter and converter, ORACLE to DB2, for Maximo
Version 1.0, 23 December 2026

WHAT IT DOES
  It reads a file of ORACLE DDL and a CSV export of the tables in which Maximo
  describes itself. It sorts every statement into STANDARD (the "Product" pile),
  CONFIGURED or UNKNOWN. It converts a statement only when the object is UNKNOWN
  to Maximo and every part of it has a rule below. It lists all the rest, each
  with a reason. It runs offline: one file, Python 3.8 or later, nothing to
  install, no network. It never connects to a database.

  It does not finish a conversion for you. A statement that DB2 accepts can still
  give another result. A DBA must check everything on a copy.

DISCLAIMER
  Independent tool. SCAITECHS LTD is not connected with IBM, Oracle or Microsoft.
  Provided as is, no warranty, not professional advice. Test outside production.
  SCAITECHS LTD accepts no responsibility for its use. Examples are invented.

HOW TO USE IT
  1. Print the read-only query, save the result as CSV, with its header line:
       python SCAITECHS_DDL_Sorter_ORACLE_DB2_v1.0.py --show-query
  2. Sort and convert:
       python SCAITECHS_DDL_Sorter_ORACLE_DB2_v1.0.py scripts.sql metadata.csv result
  Output folder "result":
       <name>_db2.sql       converted statements, for an EMPTY DB2 database first
       <name>_listed.txt    everything not converted, each with a reason
       <name>_objects.csv   one row for each statement, with class and status
       <name>_summary.txt   the numbers, and what to check
  Existing files are never replaced, unless you add --replace. Input files are
  never replaced at all.
  Exit code: 0 = input count is converted + listed; 1 = the count or a self-check
  failed, no files written; 2 = the input or the command could not be used.

CLASSES
  STANDARD    Maximo has it, without the custom mark. Maximo creates it on DB2.
              The mark is not proof: compare with a clean installation.
  CONFIGURED  Maximo has it, with userdefined = 1. Move it as configuration.
  UNKNOWN     Maximo does not have it: convert, replace or retire it.
  NO OBJECT   Not DDL for one object: SQL*Plus commands, data, unreadable text.
  Triggers and code are always UNKNOWN: the export has no list of them.

RULES FOR CONVERSION (UNKNOWN objects only; no rule means: listed)
  Names       Quotes go when they are not needed. The schema name goes.
  Text        VARCHAR2(n) or (n BYTE) -> VARCHAR(n); (n CHAR) -> VARCHAR(n CODEUNITS32).
              CHAR the same way, up to 255 bytes. Longest VARCHAR: 32672 bytes.
  Numbers     NUMBER(p,s) -> DECIMAL(p,s), up to 31 digits.
              NUMBER(10) to NUMBER(18) in a primary, unique or foreign key -> BIGINT.
              NUMBER without size, INTEGER, FLOAT: listed. Measure the data, write
              the size that you chose into a copy of the DDL, and run again.
              Too many decimals: ORACLE rounds when it stores them, DB2 cuts them.
              BIGINT accepts more digits than NUMBER(10) to NUMBER(18) did.
  Dates       DATE -> TIMESTAMP(0). TIMESTAMP(n) -> TIMESTAMP(n).
              TIMESTAMP WITH TIME ZONE -> TIMESTAMP only with --time-zone-agreed.
  Large       CLOB, BLOB -> the same with a length, only with --lob-length.
              RAW(n) -> VARBINARY(n).
  Defaults    Plain numbers and texts that fit, up to 254 bytes. SYSDATE -> CURRENT TIMESTAMP.
              Empty text '' -> no default, because ORACLE stores it as no value.
  Constraints Primary, unique, foreign and simple check constraints. DISABLE,
              NOVALIDATE and DEFERRABLE are listed: old data may break the rule.
              UNIQUE on columns that can be empty -> unique index.
              VARCHAR2 compared with CHAR, or with a text ending in a blank: listed.
  Indexes     Plain columns only. A unique index whose columns can all be empty gets
              EXCLUDE NULL KEYS. An index that repeats a key is listed.
  Sequences   Start, step, limits and cache are kept. Set each one above the highest
              value after the last load. CYCLE and negative steps are listed.
  Views       Named columns of one converted table or view, with a simple WHERE.
  Comments    On converted tables, views and columns, up to 254 bytes.
  Removed     PCTFREE, PCTUSED, INITRANS, MAXTRANS, STORAGE, TABLESPACE, SEGMENT
              CREATION, LOGGING, COMPRESS, CACHE, PARALLEL, ENABLE and similar.
  Never       Triggers, packages, procedures, functions, types, synonyms, grants,
              materialized views, partitions, CREATE TABLE AS SELECT, DROP.
  A statement is converted whole or listed whole. If a table is listed, what
  depends on it is listed too.
"""
import argparse
import bisect
import csv
import io
import os
import re
import sys

VERSION = "1.0"
STD, CONF, UNK, NONE = "STANDARD", "CONFIGURED", "UNKNOWN", "NO OBJECT"

QUERY = """\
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
"""

# Reserved words of DB2. A name in this list stays in quotes, which is always safe.
RESERVED = set("""
ACTIVATE ADD AFTER ALIAS ALL ALLOCATE ALLOW ALTER AND ANY ARRAY AS ASENSITIVE ASSOCIATE ASUTIME AT
ATTRIBUTES AUDIT AUTHORIZATION AUX AUXILIARY BEFORE BEGIN BETWEEN BINARY BOTH BUFFERPOOL BY CACHE CALL
CALLED CAPTURE CARDINALITY CASCADED CASE CAST CCSID CHAR CHARACTER CHECK CLONE CLOSE CLUSTER COLLECTION
COLLID COLUMN COMMENT COMMIT CONCAT CONDITION CONNECT CONNECTION CONSTRAINT CONTAINS CONTINUE COUNT
COUNT_BIG CREATE CROSS CURRENT CURRENT_DATE CURRENT_LC_CTYPE CURRENT_PATH CURRENT_SCHEMA CURRENT_SERVER
CURRENT_TIME CURRENT_TIMESTAMP CURRENT_TIMEZONE CURRENT_USER CURSOR CYCLE DATA DATABASE
DATAPARTITIONNAME DATAPARTITIONNUM DATE DAY DAYS DB2GENERAL DB2GENRL DB2SQL DBINFO DBPARTITIONNAME
DBPARTITIONNUM DEALLOCATE DECLARE DEFAULT DEFAULTS DEFINITION DELETE DENSERANK DENSE_RANK DESCRIBE
DESCRIPTOR DETERMINISTIC DIAGNOSTICS DISABLE DISALLOW DISCONNECT DISTINCT DO DOCUMENT DOUBLE DROP DSSIZE
DYNAMIC EACH EDITPROC ELSE ELSEIF ENABLE ENCODING ENCRYPTION END END-EXEC ENDING ERASE ESCAPE EVERY
EXCEPT EXCEPTION EXCLUDING EXCLUSIVE EXECUTE EXISTS EXIT EXPLAIN EXTENDED EXTERNAL EXTRACT FENCED FETCH
FIELDPROC FILE FINAL FIRST1 FOR FOREIGN FREE FROM FULL FUNCTION GENERAL GENERATED GET GLOBAL GO GOTO
GRANT GRAPHIC GROUP HANDLER HASH HASHED_VALUE HAVING HINT HOLD HOUR HOURS IDENTITY IF IMMEDIATE IMPORT
IN INCLUDING INCLUSIVE INCREMENT INDEX INDICATOR INDICATORS INF INFINITY INHERIT INNER INOUT INSENSITIVE
INSERT INTEGRITY INTERSECT INTO IS ISNULL ISOBID ISOLATION ITERATE JAR JAVA JOIN KEEP KEY LABEL LANGUAGE
LAST LATERAL LC_CTYPE LEAVE LEFT LIKE LIMIT LINKTYPE LOCAL LOCALDATE LOCALE LOCALTIME LOCALTIMESTAMP
LOCATOR LOCATORS LOCK LOCKMAX LOCKSIZE LONG LOOP MAINTAINED MATERIALIZED MAXVALUE MICROSECOND
MICROSECONDS MINUS MINUTE MINUTES MINVALUE MODE MODIFIES MONTH MONTHS NAN NEW NEW_TABLE NEXTVAL NO
NOCACHE NOCYCLE NODENAME NODENUMBER NOMAXVALUE NOMINVALUE NONE NOORDER NORMALIZED NOT NOTNULL NULL NULLS
NUMPARTS OBID OF OFF OFFSET OLD OLD_TABLE ON OPEN OPTIMIZATION OPTIMIZE OPTION OR ORDER OUT OUTER OVER
OVERRIDING PACKAGE PADDED PAGESIZE PARAMETER PART PARTITION PARTITIONED PARTITIONING PARTITIONS PASSWORD
PATH PERCENT PIECESIZE PLAN POSITION PRECISION PREPARE PREVVAL PRIMARY PRIQTY PRIVILEGES PROCEDURE
PROGRAM PSID PUBLIC QUERY QUERYNO RANGE RANK READ READS RECOVERY REFERENCES REFERENCING REFRESH RELEASE
RENAME REPEAT RESET RESIGNAL RESTART RESTRICT RESULT RESULT_SET_LOCATOR RETURN RETURNS REVOKE RIGHT ROLE
ROLLBACK ROUND_CEILING ROUND_DOWN ROUND_FLOOR ROUND_HALF_DOWN ROUND_HALF_EVEN ROUND_HALF_UP ROUND_UP
ROUTINE ROW ROWNUMBER ROWS ROWSET ROW_NUMBER RRN RUN SAVEPOINT SCHEMA SCRATCHPAD SCROLL SEARCH SECOND
SECONDS SECQTY SECURITY SELECT SENSITIVE SEQUENCE SESSION SESSION_USER SET SIGNAL SIMPLE SNAN SOME SOURCE
SPECIFIC SQL SQLID STACKED STANDARD START STARTING STATEMENT STATIC STATMENT STAY STOGROUP STORES STYLE
SUBSTRING SUMMARY SYNONYM SYSFUN SYSIBM SYSPROC SYSTEM SYSTEM_USER TABLE TABLESPACE THEN TIME TIMESTAMP
TO TRANSACTION TRIGGER TRIM TRUNCATE TYPE UNDO UNION UNIQUE UNTIL UPDATE USAGE USER USING VALIDPROC VALUE
VALUES VARIABLE VARIANT VCAT VERSION VIEW VOLATILE VOLUMES WHEN WHENEVER WHERE WHILE WITH WITHOUT WLM
WRITE XMLELEMENT XMLEXISTS XMLNAMESPACES YEAR YEARS ABS AVG MAX MIN SUM LOWER UPPER
TRUE FALSE UNKNOWN BOOLEAN ROWNUM ROWID LEVEL PRIOR SYSDATE SYSTIMESTAMP UID CURRVAL PERIOD INTERVAL
""".split())

# Without quotes, ORACLE reads these as a value of its own, also when a column has the same name.
ORA_VALUES = set("""USER UID SYSDATE SYSTIMESTAMP ROWNUM ROWID LEVEL ORA_ROWSCN CURRENT_DATE CURRENT_TIMESTAMP
LOCALTIMESTAMP SESSIONTIMEZONE DBTIMEZONE NULL TRUE FALSE""".split())


class Rule(Exception):
    """No rule covers this part: the statement goes to the list."""


class Refuse(Exception):
    """The input or the command cannot be used."""


# ---------------------------------------------------------------- reading files

def read_text(path, encoding):
    """Return (text, encoding name). Line ends become \\n."""
    with open(path, "rb") as h:
        raw = h.read()
    if encoding:
        try:
            text, used = raw.decode(encoding), encoding
        except (LookupError, UnicodeError) as e:
            raise Refuse("%s: cannot be read as %s (%s)" % (path, encoding, e))
    elif raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        try:
            text, used = raw.decode("utf-16"), "UTF-16"
        except UnicodeError as e:
            raise Refuse("%s: damaged UTF-16 (%s)" % (path, e))
    else:
        try:
            text, used = raw.decode("utf-8-sig"), "UTF-8"
        except UnicodeError:
            try:
                text, used = raw.decode("cp1252"), "Windows-1252 (guessed, check accented letters)"
            except UnicodeError:
                raise Refuse("%s: neither UTF-8 nor Windows-1252. Use --encoding." % path)
    if text.startswith("\ufeff"):
        text = text[1:]
    if "\0" in text:
        raise Refuse("%s: holds zero bytes. It is not a text file, or it needs --encoding." % path)
    return text.replace("\r\n", "\n").replace("\r", "\n"), used


class Meta:
    def __init__(self):
        self.objects = {}     # name -> userdefined (0/1)
        self.columns = {}     # table -> {column: userdefined}
        self.indexes = {}     # name -> table
        self.sequences = {}   # name -> table
        self.database = set()  # (type, name)

    def table_class(self, name):
        if name in self.objects:
            return CONF if self.objects[name] == 1 else STD
        return UNK

    def via_table(self, known, name):
        if name not in known:
            return UNK
        c = self.table_class(known[name])
        return STD if c == UNK else c


def read_meta(path, encoding):
    text, _ = read_text(path, encoding)
    lines = text.lstrip("\n ")
    if not lines.strip():
        raise Refuse("%s: the metadata file is empty." % path)
    first = lines.split("\n", 1)[0]
    delim = max(",;\t|", key=first.count)
    csv.field_size_limit(2 ** 31 - 1)
    want = ["RECORD_SOURCE", "OBJECT_TYPE", "OBJECT_NAME", "TABLE_NAME", "USERDEFINED"]
    try:
        rows = [r for r in csv.reader(io.StringIO(lines), delimiter=delim, strict=True)
                if any(c.strip() for c in r)]
    except csv.Error as e:
        raise Refuse("%s: not readable as CSV (%s)." % (path, e))
    head = [c.strip().upper() for c in rows[0]]
    if any(w not in head for w in want):
        raise Refuse("%s: the header must hold %s. Use the query from --show-query."
                     % (path, ", ".join(want)))
    pos = [head.index(w) for w in want]
    m, count, check, views = Meta(), 0, None, []
    for i, r in enumerate(rows[1:], 2):
        if [c.strip().upper() for c in r] == head:
            continue                                   # a header repeated by the client
        if len(r) != len(head):
            raise Refuse("%s: row %d has %d fields, not %d." % (path, i, len(r), len(head)))
        src, typ, name, table, ud = (r[p].strip() for p in pos)
        src, typ = src.upper(), typ.upper()
        if src == "CHECK":
            if not name.isdigit() or check is not None:
                raise Refuse("%s: row %d: the CHECK row is not usable." % (path, i))
            check = int(name)
            continue
        count += 1
        if not name:
            raise Refuse("%s: row %d has no object name." % (path, i))
        if src == "DATABASE":
            m.database.add((typ, name))
        elif src != "DICTIONARY":
            raise Refuse("%s: row %d: unknown RECORD_SOURCE '%s'." % (path, i, src))
        elif typ in ("TABLE", "VIEW", "COLUMN"):
            if ud not in ("0", "1"):
                raise Refuse("%s: row %d: USERDEFINED must be 0 or 1, not '%s'." % (path, i, ud))
            if typ == "COLUMN":
                m.columns.setdefault(table.upper(), {})[name.upper()] = int(ud)
            else:
                m.objects[name.upper()] = min(int(ud), m.objects.get(name.upper(), 1))
        elif typ == "VIEWNAME":
            views.append(name.upper())
        elif typ == "INDEX":
            m.indexes[name.upper()] = table.upper()
        elif typ == "SEQUENCE":
            m.sequences[name.upper()] = table.upper()
        else:
            raise Refuse("%s: row %d: unknown OBJECT_TYPE '%s'." % (path, i, typ))
    if check is None:
        raise Refuse("%s: the CHECK row is missing. The export may be cut." % path)
    if check != count:
        raise Refuse("%s: the CHECK row says %d rows, the file has %d. The export is cut or changed."
                     % (path, check, count))
    if "MAXOBJECT" not in m.objects:
        raise Refuse("%s: the table MAXOBJECT is not in the export. Without the full list, "
                     "tables of Maximo would look unknown." % path)
    for v in views:
        m.objects.setdefault(v, 0)
    return m


# ---------------------------------------------------------------- reading SQL

WS = re.compile(r"\s+")
WORD = re.compile(r"[^\W\d][\w$#]*")
NUM = re.compile(r"(?:\d+(?:\.(?!\.)\d*)?|\.\d+)(?:[eE][+-]?\d+)?[fFdD]?(?![\w$#])")
QCLOSE = {"[": "]", "(": ")", "{": "}", "<": ">"}


class Tok:
    __slots__ = ("k", "v", "s", "e")

    def __init__(self, k, v, s, e):
        self.k, self.v, self.s, self.e = k, v, s, e


def next_tok(t, p):
    """Token kinds: W word, Q quoted name, S text, X national text, N number, P sign,
    C comment, U text, name or comment without an end. None at the end."""
    n = len(t)
    m = WS.match(t, p)
    if m:
        p = m.end()
    if p >= n:
        return None
    c = t[p]
    if c == "-" and t.startswith("--", p):
        e = t.find("\n", p)
        return Tok("C", "", p, n if e < 0 else e)
    if c == "/" and t.startswith("/*", p):
        e = t.find("*/", p + 2)
        return Tok("U", "comment", p, n) if e < 0 else Tok("C", "", p, e + 2)
    if c == '"':
        e = t.find('"', p + 1)
        return Tok("U", "quoted name", p, n) if e < 0 else Tok("Q", t[p + 1:e], p, e + 1)
    pre = 0
    if c in "nNqQ":
        two = t[p:p + 3].upper()
        if two[:2] == "Q'" or two == "NQ'":
            pre = 2 if two[:2] == "Q'" else 3
            if p + pre >= n:
                return Tok("U", "text", p, n)
            e = t.find(QCLOSE.get(t[p + pre], t[p + pre]) + "'", p + pre + 1)
            if e < 0:
                return Tok("U", "text", p, n)
            return Tok("S" if pre == 2 else "X", t[p + pre + 1:e], p, e + 2)
        if two[:2] == "N'":
            pre = 1
    if c == "'" or pre:
        i = p + pre + 1
        while True:
            e = t.find("'", i)
            if e < 0:
                return Tok("U", "text", p, n)
            if t.startswith("''", e):
                i = e + 2
                continue
            return Tok("X" if pre else "S", t[p + pre + 1:e].replace("''", "'"), p, e + 1)
    m = WORD.match(t, p)
    if m:
        return Tok("W", m.group(), p, m.end())
    m = NUM.match(t, p)
    if m:
        return Tok("N", m.group(), p, m.end())
    for op in ("<>", "!=", "^=", "<=", ">=", "||", ":=", ".."):
        if t.startswith(op, p):
            return Tok("P", op, p, p + 2)
    return Tok("P", c, p, p + 1)


SQLPLUS = re.compile(
    r"(?:(?:SET(?!\s+(?:ROLE|TRANSACTION|CONSTRAINTS?)\b)|PROMPT|REM|REMARK|SPOOL|WHENEVER|DEFINE|DEF|UNDEFINE|"
    r"COLUMN|COL|EXEC|EXECUTE|SHOW|SHO|CONNECT|CONN|DISCONNECT|ACCEPT|VARIABLE|VAR|PRINT|TTITLE|BTITLE|"
    r"CLEAR|EXIT|QUIT|HOST|START|PAUSE|DESC|DESCRIBE|TIMING|BREAK|COMPUTE|STORE|PASSWORD)(?![\w$#])|[@!])",
    re.I)
BOUND = re.compile(
    r"(?:CREATE\s+(?:OR\s+REPLACE|TABLE|GLOBAL|PRIVATE|UNIQUE|BITMAP|INDEX|VIEW|FORCE|NOFORCE|"
    r"(?:NON)?EDITIONABLE|SEQUENCE|PUBLIC|SYNONYM|TRIGGER|PACKAGE|PROCEDURE|FUNCTION|TYPE|MATERIALIZED|"
    r"DATABASE\s+LINK|DIRECTORY|CONTEXT|USER|ROLE)"
    r"|ALTER\s+(?:TABLE|INDEX|TRIGGER|VIEW|SEQUENCE|SESSION|PACKAGE|PROCEDURE|FUNCTION|TYPE)"
    r"|DROP\s+(?:TABLE|INDEX|TRIGGER|VIEW|SEQUENCE|PACKAGE|PROCEDURE|FUNCTION|TYPE|SYNONYM)"
    r"|COMMENT\s+ON\s+(?:TABLE|COLUMN)|GRANT\s+\w+(?:\s*,\s*\w+)*\s+(?:ON|TO))(?![\w$#])", re.I)
CODE = {"TRIGGER", "PROCEDURE", "FUNCTION", "PACKAGE", "TYPE", "JAVA", "LIBRARY"}
MODS = set("OR REPLACE GLOBAL TEMPORARY PRIVATE UNIQUE BITMAP FORCE NO NOFORCE EDITIONABLE NONEDITIONABLE "
           "EDITIONING PUBLIC SHARED AND RESOLVE COMPILE SHARDED DUPLICATED IMMUTABLE BLOCKCHAIN "
           "MULTIVALUE VECTOR".split())


def is_code(words):
    """True when only a line with / ends the statement."""
    if words[0] in ("DECLARE", "BEGIN"):
        return True
    if words[0] == "CREATE":
        for w in words[1:]:
            if w not in MODS:
                return w in CODE
    return False


class Unit:
    """One statement or one SQL*Plus command."""

    def __init__(self, s):
        self.s = self.e = s
        self.kind = "SQL"        # SQL, CODE, COMMAND
        self.toks = []
        self.broken = None       # why it could not be read to its end


def alone(t, tok):
    """Is this / the only sign on its line?"""
    a = t.rfind("\n", 0, tok.s) + 1
    b = t.find("\n", tok.e)
    return not t[a:tok.s].strip() and not t[tok.e:len(t) if b < 0 else b].strip()


def split(t):
    """Return (units, gaps). A gap is the text between units; it is checked later."""
    units, gaps, p, n = [], [], 0, len(t)
    while True:
        gap = p
        while True:                                       # skip what is not a statement
            tok = next_tok(t, p)
            if tok is None:
                gaps.append((gap, n))
                return units, gaps
            if tok.k == "C" or tok.v == ";" or (tok.v == "/" and alone(t, tok)):
                p = tok.e
                continue
            break
        gaps.append((gap, tok.s))
        u = Unit(tok.s)
        units.append(u)
        a = t.rfind("\n", 0, tok.s) + 1
        if SQLPLUS.match(t, tok.s) and not t[a:tok.s].strip():
            u.kind, e = "COMMAND", tok.s
            while True:                                   # - at the end continues a command
                e = t.find("\n", e)
                if e < 0:
                    e = n
                    break
                if t[u.s:e].rstrip().endswith("-") and e + 1 < n and not re.match(r"REM", t[u.s:u.s + 3], re.I) \
                        and not BOUND.match(t, WS.match(t, e).end()):
                    e += 1
                    continue
                break
            u.e = p = e
            continue
        words, code = [], None
        while True:
            if tok is None:
                u.broken = "The last statement has no end (%s)." % ("no / line" if code else "no ; or / line")
                p = n
                break
            if tok.k == "U":
                u.broken = "A %s starts here and never ends. The rest of the file is in this entry." % tok.v
                u.e = p = n
                break
            if tok.k == "P" and tok.v == "/" and alone(t, tok):
                p = tok.e
                break
            if tok.k == "P" and tok.v == ";" and not code:
                p = tok.e
                break
            if u.toks and tok.k == "W" and tok.v[0] in "cCaAdDgG" and BOUND.match(t, tok.s):
                a = t.rfind("\n", 0, tok.s) + 1
                if not t[a:tok.s].strip():
                    u.broken = "The end of this statement is missing: a new statement starts after it."
                    p = tok.s
                    break
            if tok.k != "C":
                u.toks.append(tok)
                u.e = tok.e
                if code is None:
                    if tok.k == "W":
                        words.append(tok.v.upper())
                    if tok.k != "W" or len(words) >= 9 or words[-1] not in MODS and words[-1] != "CREATE":
                        code = is_code(words) if words else tok.v == "<"
                        if code:
                            u.kind = "CODE"
            tok = next_tok(t, tok.e)


# ---------------------------------------------------------------- parsing helpers

NAME_OK = re.compile(r"[A-Z][A-Z0-9_$#]*\Z")


def upper(name):
    """Capitals as ORACLE does it: the length stays the same (the German sharp s stays)."""
    return "".join(c.upper() if len(c.upper()) == 1 else c for c in name)


def ident(name):
    """Write a name for DB2."""
    if any(ord(c) < 32 for c in name):
        raise Rule("A name holds a control character.")
    if name != name.rstrip():
        raise Rule("The name \"%s\" ends with a blank. DB2 drops it, ORACLE does not." % name)
    if len(name.encode("utf-8")) > 128:
        raise Rule("The name %s is longer than 128 bytes." % name)
    if NAME_OK.match(name) and name not in RESERVED:
        return name.lower()
    return '"%s"' % name


def text_lit(v):
    if any(ord(c) < 32 and c != "\t" for c in v):
        raise Rule("A text holds a line break or a control character.")
    return "'%s'" % v.replace("'", "''")


PHYS_NUM = {"PCTFREE", "PCTUSED", "INITRANS", "MAXTRANS"}
PHYS_ONE = {"LOGGING", "NOLOGGING", "NOCOMPRESS", "CACHE", "NOCACHE", "MONITORING", "NOMONITORING",
            "NOPARALLEL", "ONLINE", "VISIBLE", "USABLE", "NOREVERSE", "REVERSE", "NOROWDEPENDENCIES"}


class Parser:
    def __init__(self, toks, owner=None):
        self.t, self.i, self.owner = toks, 0, owner
        self.removed = []

    def peek(self, d=0):
        return self.t[self.i + d] if self.i + d < len(self.t) else None

    def word(self, d=0):
        x = self.peek(d)
        return x.v.upper() if x and x.k == "W" else ""

    def sign(self, v):
        x = self.peek()
        return bool(x and x.k == "P" and x.v == v)

    def take(self, *words):
        for d, w in enumerate(words):
            if self.word(d) != w:
                return False
        self.i += len(words)
        return True

    def take_sign(self, v):
        if self.sign(v):
            self.i += 1
            return True
        return False

    def need(self, v):
        x = self.peek()
        if not x or x.k not in "WP" or x.v.upper() != v:
            self.no_rule()
        self.i += 1

    def no_rule(self):
        x = self.peek()
        if x is None:
            raise Rule("The statement stops too early.")
        v = x.v if len(x.v) < 40 else x.v[:37] + "..."
        raise Rule("No rule for this part: %s" % (v.upper() if x.k == "W" else v))

    def name(self):
        x = self.peek()
        if not x or x.k not in "WQ":
            self.no_rule()
        self.i += 1
        return upper(x.v) if x.k == "W" else x.v

    def number(self):
        x = self.peek()
        if not x or x.k != "N" or not x.v.isdigit():
            self.no_rule()
        self.i += 1
        return int(x.v)

    def qname(self):
        """[owner.]name. Another owner has no rule."""
        a = self.name()
        if self.take_sign("."):
            b = self.name()
            if self.owner is not None and a != self.owner:
                raise Rule("It belongs to, or uses, another schema: %s." % a)
            a = b
        if self.sign("@"):
            raise Rule("It uses a database link.")
        return a

    def parens(self):
        """Skip ( ... ) and return the inner tokens."""
        self.need("(")
        s, d = self.i, 1
        while self.i < len(self.t):
            x = self.t[self.i]
            self.i += 1
            if x.k == "P":
                d += (x.v == "(") - (x.v == ")")
                if not d:
                    return self.t[s:self.i - 1]
        raise Rule("A closing bracket is missing.")

    def names(self):
        p = Parser(self.parens(), self.owner)
        out = [p.name()]
        while p.take_sign(","):
            out.append(p.name())
        if p.peek():
            p.no_rule()
        if len(set(out)) != len(out):
            raise Rule("A column is named twice in one list.")
        return out

    def physical(self, table=False):
        """Remove clauses that belong only to ORACLE storage."""
        while True:
            w = self.word()
            if w in PHYS_NUM:
                self.i += 1
                self.number()
            elif w == "TABLESPACE":
                self.i += 1
                self.name()
            elif w == "STORAGE" and self.peek(1) and self.peek(1).v == "(":
                self.i += 1
                self.parens()
            elif w in PHYS_ONE:
                self.i += 1
            elif w == "PARALLEL":
                self.i += 1
                if self.peek() and self.peek().k == "N":
                    self.number()
                elif self.sign("("):
                    self.parens()
            elif w == "COMPUTE" and self.word(1) == "STATISTICS":
                self.i += 2
            elif table and w == "COMPRESS":
                self.i += 1
                if not (self.take("BASIC") or self.take("FOR", "OLTP") or self.take("FOR", "ALL", "OPERATIONS")
                        or self.take("FOR", "DIRECT_LOAD", "OPERATIONS")):
                    if self.take("ADVANCED"):
                        self.take("LOW")
            elif w == "COMPRESS":
                self.i += 1
                if self.take("ADVANCED"):
                    self.take("LOW") or self.take("HIGH")
                elif self.peek() and self.peek().k == "N":
                    self.number()
            elif table and w == "SEGMENT" and self.word(1) == "CREATION" and self.word(2) in ("IMMEDIATE", "DEFERRED"):
                self.i += 3
            elif table and w == "ORGANIZATION" and self.word(1) == "HEAP":
                self.i += 2
            elif table and w in ("ENABLE", "DISABLE") and self.word(1) == "ROW" and self.word(2) == "MOVEMENT":
                self.i += 3
            elif table and w == "LOB" and self.peek(1) and self.peek(1).v == "(":
                self.i += 1
                self.parens()
                self.need("STORE")
                self.need("AS")
                self.take("SECUREFILE") or self.take("BASICFILE")
                if self.peek() and self.peek().k == "Q":
                    self.name()
                if self.sign("("):
                    self.parens()
            elif table and w == "DEFAULT" and self.word(1) == "COLLATION":
                self.i += 2
                self.collation()
            else:
                return
            if w not in " ".join(self.removed).split():
                self.removed.append({"SEGMENT": "SEGMENT CREATION", "COMPUTE": "COMPUTE STATISTICS",
                                     "ENABLE": "ROW MOVEMENT", "DISABLE": "ROW MOVEMENT"}.get(w, w))

    def collation(self):
        c = self.name()
        if c not in ("USING_NLS_COMP", "BINARY"):
            raise Rule("The collation %s changes how text compares. Decide it for DB2 first." % c)

    def state(self):
        """What follows a constraint."""
        while True:
            w = self.word()
            if w == "USING" and self.word(1) == "INDEX":
                self.i += 2
                if self.sign("("):
                    raise Rule("The constraint holds its own CREATE INDEX. Write the two apart first.")
                x = self.peek()
                if x and x.k == "Q" or x and x.k == "W" and self.peek(1) and self.peek(1).v == ".":
                    self.qname()
                else:
                    before = self.i
                    self.physical()
                    y = self.word()
                    if self.i == before and y and y not in ("ENABLE", "DISABLE", "VALIDATE", "NOVALIDATE", "RELY",
                                                            "NORELY", "LOCAL", "GLOBAL", "CONSTRAINT", "PRIMARY",
                                                            "UNIQUE", "FOREIGN", "CHECK", "ADD", "NOT", "NULL",
                                                            "DEFAULT", "REFERENCES"):
                        self.name()
                self.physical()
            elif w in ("ENABLE", "VALIDATE") and self.word(1) != "ROW":
                self.i += 1
            elif w == "NOT" and self.word(1) == "DEFERRABLE":
                self.i += 2
            elif w == "INITIALLY" and self.word(1) == "IMMEDIATE":
                self.i += 2
            elif w == "NORELY":
                self.i += 1
            elif w == "DISABLE" and self.word(1) != "ROW":
                raise Rule("A constraint is DISABLED. Old data may break the rule: ask before you create it.")
            elif w == "NOVALIDATE":
                raise Rule("A constraint is NOVALIDATE. Old data may break the rule: check the data first.")
            elif w in ("DEFERRABLE", "INITIALLY", "RELY"):
                raise Rule("The constraint option %s has no match in the rules." % w)
            else:
                return


# ---------------------------------------------------------------- types and defaults

class Type:
    def __init__(self, sql, cls, size, limit=0, scale=0, unit="", key=None):
        self.sql, self.cls, self.size = sql, cls, size      # cls: T text, N number, D date, B binary, L large
        self.limit, self.scale, self.unit, self.key = limit, scale, unit, key


class Opts:
    lob = None
    tz = False


def parse_type(p, opts, notes):
    w = p.name() if p.word() else p.no_rule()
    if w in ("VARCHAR2", "VARCHAR", "CHAR"):
        fixed = w == "CHAR"
        n, unit = 1, ""
        if p.take_sign("("):
            n = p.number()
            unit = "CHAR" if p.take("CHAR") else "BYTE" if p.take("BYTE") else ""
            p.need(")")
        elif not fixed:
            raise Rule("%s has no length." % w)
        if n < 1:
            raise Rule("%s(%d) has no valid length." % (w, n))
        if not unit:
            notes.add("A text length without BYTE or CHAR was read as bytes. Check NLS_LENGTH_SEMANTICS on ORACLE.")
        top = (63 if fixed else 8168) if unit == "CHAR" else (255 if fixed else 32672)
        if n > top:
            raise Rule("%s(%d%s) is longer than DB2 allows here (%d)." % (w, n, " CHAR" if unit == "CHAR" else "", top))
        if unit == "CHAR":
            notes.add("CODEUNITS32 lengths need a Unicode database.")
        return Type("%s(%d%s)" % ("CHAR" if fixed else "VARCHAR", n, " CODEUNITS32" if unit == "CHAR" else ""),
                    "T", (n * 4 if unit == "CHAR" else n) + (0 if fixed else 4), n, 0, unit)
    if w in ("NUMBER", "DECIMAL", "NUMERIC", "DEC"):
        if not p.take_sign("("):
            raise Rule("%s without a size. Find the longest value and the most decimals first." % w)
        if p.sign("*"):
            raise Rule("%s(*,s) allows 38 digits and DB2 stops at 31. Measure the data first." % w)
        a, s = p.number(), 0
        if p.take_sign(","):
            if p.sign("-"):
                raise Rule("A number with a negative scale rounds the value. Decide the type by hand.")
            s = p.number()
        p.need(")")
        if a > 31:
            raise Rule("%s(%d,%d): DB2 stops at 31 digits. Measure the data first." % (w, a, s))
        if a < 1 or s > a:
            raise Rule("%s(%d,%d): DB2 needs at least as many digits as decimals." % (w, a, s))
        return Type("DECIMAL(%d,%d)" % (a, s) if s else "DECIMAL(%d)" % a, "N",
                    max(a // 2 + 1, 8 if s == 0 and 10 <= a <= 18 else 0), a, s,
                    key="BIGINT" if s == 0 and 10 <= a <= 18 else None)
    if w in ("INTEGER", "INT", "SMALLINT"):
        raise Rule("%s is a NUMBER of 38 digits on ORACLE. Measure the data, then choose a type." % w)
    if w == "DATE":
        return Type("TIMESTAMP(0)", "D", 7, 0)
    if w == "TIMESTAMP":
        f = 6
        if p.take_sign("("):
            f = p.number()
            p.need(")")
        if f > 9:
            raise Rule("TIMESTAMP(%d) is not valid on ORACLE." % f)
        if p.take("WITH"):
            if p.take("LOCAL"):
                raise Rule("TIMESTAMP WITH LOCAL TIME ZONE has no match in DB2. Agree one time zone first.")
            p.need("TIME")
            p.need("ZONE")
            if not opts.tz:
                raise Rule("TIMESTAMP WITH TIME ZONE has no match in DB2. Agree one time zone first, "
                           "then use --time-zone-agreed.")
            notes.add("A time zone is lost. Load every value in the one time zone that you agreed.")
        return Type("TIMESTAMP(%d)" % f, "D", (f + 1) // 2 + 7, f)
    if w in ("CLOB", "BLOB"):
        if not opts.lob:
            raise Rule("%s needs a length on DB2. Measure the longest value, then use --lob-length." % w)
        notes.add("The length of every %s is the one from --lob-length: %s." % (w, opts.lob))
        return Type("%s(%s)" % (w, opts.lob), "L", 312)
    if w == "RAW":
        p.need("(")
        n = p.number()
        p.need(")")
        if not 1 <= n <= 32672:
            raise Rule("RAW(%d) is longer than DB2 allows (32672)." % n)
        notes.add("RAW became VARBINARY: check your DB2 release and your driver.")
        return Type("VARBINARY(%d)" % n, "B", n + 4, n)
    raise Rule("No rule for the type %s." % w)


def parse_default(p, ty, notes):
    """Return DB2 text of the default, or None for no default."""
    if p.word() == "ON" and p.word(1) == "NULL":
        raise Rule("DEFAULT ON NULL has no match in DB2. A trigger or the program must do it.")
    got, d = [], 0
    stop = {"NOT", "CONSTRAINT", "PRIMARY", "UNIQUE", "CHECK", "REFERENCES", "ENABLE", "COLLATE", "GENERATED",
            "VISIBLE", "INVISIBLE", "ENCRYPT"}
    while p.peek():
        x = p.peek()
        if x.k == "P":
            if d == 0 and x.v in ",)":
                break
            d += (x.v == "(") - (x.v == ")")
        if d == 0 and got and x.k == "W" and (x.v.upper() in stop or x.v.upper() == "NULL"):
            break
        got.append(x)
        p.i += 1
    while len(got) > 2 and got[0].v == "(" and got[0].k == "P" and got[-1].v == ")" and got[-1].k == "P":
        got = got[1:-1]
    show = " ".join(x.v for x in got)[:60]
    if len(got) == 1:
        x = got[0]
        w = x.v.upper() if x.k == "W" else ""
        if w == "NULL":
            return None
        if x.k == "S":
            if x.v == "":
                notes.add("A default of empty text was removed: ORACLE stores it as no value.")
                return None
            if ty.cls != "T":
                raise Rule("The default '%s' is a text on a column that is not a text." % show)
            size = len(x.v) if ty.unit == "CHAR" else len(x.v.encode("utf-8"))
            if size > ty.limit:
                raise Rule("The default '%s' is longer than the column, counted in UTF-8 bytes." % show)
            if len(text_lit(x.v).encode("utf-8")) > 254:
                raise Rule("The default text is longer than 254 bytes with its quotes, the limit of DB2.")
            return text_lit(x.v)
        if w == "SYSDATE" and ty.cls == "D" or w == "SYSTIMESTAMP" and ty.cls == "D" and ty.limit:
            notes.add("A default of today became CURRENT TIMESTAMP. Compare the time zones of the two servers.")
            if w == "SYSDATE" and ty.limit:
                notes.add("SYSDATE stops at the second. On this TIMESTAMP column DB2 also stores the parts of a second.")
            return "CURRENT TIMESTAMP"
    neg = len(got) == 2 and got[0].v == "-"
    if (len(got) == 1 or neg) and got[-1].k == "N" and ty.cls == "N":
        v = got[-1].v
        m = re.match(r"(\d*)(?:\.(\d*))?\Z", v)
        if m:
            whole, frac = (m.group(1) or "").lstrip("0"), (m.group(2) or "").rstrip("0")
            if len(whole) <= ty.limit - ty.scale and len(frac) <= ty.scale:
                return ("-" if neg else "") + (whole or "0") + ("." + frac if frac else "")
        raise Rule("The default %s does not fit the column exactly." % show)
    raise Rule("No rule for the default: %s" % (show or "(empty)"))


# ---------------------------------------------------------------- conditions

def condition(toks, cols, alias=(), notes=None):
    """Simple conditions only. cols: {name: Type}. Returns DB2 text."""
    p = Parser(toks)

    def operand():
        x = p.peek()
        if x is None:
            p.no_rule()
        if x.k == "S":
            if x.v == "":
                raise Rule("It compares with an empty text. ORACLE never finds a match, DB2 can.")
            p.i += 1
            return "T", text_lit(x.v), False, "blank" if x.v.endswith(" ") else ""
        neg = p.take_sign("-")
        x = p.peek()
        if x and x.k == "N":
            if not re.match(r"\d+(?:\.\d+)?\Z", x.v) or len(x.v.replace(".", "")) > 31:
                raise Rule("No rule for the number %s." % x.v[:40])
            p.i += 1
            return "N", ("-" if neg else "") + x.v, False, ""
        if neg or not x or x.k not in "WQ":
            p.no_rule()
        n = p.name()
        if x.k == "W" and n in ORA_VALUES and not p.sign("."):
            raise Rule("No rule for %s: without quotes ORACLE can read its own value here, not a column." % n)
        if p.sign("."):
            if n not in alias:
                raise Rule("No rule for the name %s here." % n)
            p.i += 1
            n = p.name()
        if n not in cols:
            raise Rule("No rule for %s: it is not a column of the table." % n)
        return cols[n].cls, ident(n), True, "fixed" if cols[n].sql.startswith("CHAR(") else "var"

    def same(a, *rest):
        if a[0] in "LB":
            raise Rule("No rule for a comparison of large or binary columns.")
        for r in rest:
            if r[0] != a[0]:
                raise Rule("It compares two different kinds of value. ORACLE converts silently, DB2 may not.")
        if not any(o[2] for o in (a,) + rest):
            raise Rule("No rule for a comparison without a column.")
        kinds = {o[3] for o in (a,) + rest}
        if a[0] == "T" and "var" in kinds:
            if kinds & {"fixed", "blank"}:
                raise Rule("It compares a VARCHAR2 column with a CHAR column, or with a text that ends with a blank. "
                           "ORACLE counts blanks at the end here, DB2 ignores them.")
            if notes is not None:
                notes.add("It compares texts. DB2 ignores blanks at the end, ORACLE does not for VARCHAR2: check for "
                          "values that end with a blank.")

    def predicate(depth):
        if p.take("NOT"):
            return "NOT " + predicate(depth)
        if p.sign("("):
            if depth > 40:
                raise Rule("The condition has too many brackets.")
            q = Parser(p.parens())
            keep, out = (p.t, p.i), None
            p.t, p.i = q.t, 0
            out = either(depth + 1)
            if p.peek():
                p.no_rule()
            p.t, p.i = keep
            return "(%s)" % out
        a = operand()
        if p.take("IS"):
            if not a[2]:
                raise Rule("No rule for IS after a fixed value.")
            if a[0] == "L":
                raise Rule("No rule for a condition on a large column.")
            neg = p.take("NOT")
            p.need("NULL")
            return "%s IS %sNULL" % (a[1], "NOT " if neg else "")
        neg = p.take("NOT")
        if p.take("IN"):
            q = p.parens()
            keep = (p.t, p.i)
            p.t, p.i = q, 0
            vals = [operand()]
            while p.take_sign(","):
                vals.append(operand())
            if p.peek():
                p.no_rule()
            p.t, p.i = keep
            same(a, *vals)
            return "%s %sIN (%s)" % (a[1], "NOT " if neg else "", ", ".join(v[1] for v in vals))
        if p.take("BETWEEN"):
            b = operand()
            p.need("AND")
            c = operand()
            same(a, b, c)
            if a[0] == "T":
                raise Rule("The order of texts can differ between ORACLE and DB2.")
            return "%s %sBETWEEN %s AND %s" % (a[1], "NOT " if neg else "", b[1], c[1])
        x = p.peek()
        if neg or not x or x.k != "P" or x.v not in ("=", "<>", "!=", "^=", "<", ">", "<=", ">="):
            p.no_rule()
        p.i += 1
        b = operand()
        same(a, b)
        op = "<>" if x.v in ("!=", "^=") else x.v
        if a[0] == "T" and op not in ("=", "<>"):
            raise Rule("The order of texts can differ between ORACLE and DB2.")
        return "%s %s %s" % (a[1], op, b[1])

    def both(depth):
        out = [predicate(depth)]
        while p.take("AND"):
            out.append(predicate(depth))
        return " AND ".join(out)

    def either(depth):
        out = [both(depth)]
        while p.take("OR"):
            out.append(both(depth))
        return " OR ".join(out)

    try:
        res = either(0)
    except RecursionError:
        raise Rule("The condition is too deep.")
    if p.peek():
        p.no_rule()
    return res


# ---------------------------------------------------------------- statements

class Con:
    def __init__(self, kind, name, cols=(), ref=None, refcols=(), rule="", cond=None):
        self.kind, self.name, self.cols, self.ref = kind, name, list(cols), ref
        self.refcols, self.rule, self.cond, self.sql = list(refcols), rule, cond, None


class Item:
    def __init__(self, n, unit, line1, line2, text):
        self.n, self.u, self.line1, self.line2, self.text = n, unit, line1, line2, text
        self.type, self.name, self.table, self.cls = "", "", "", NONE
        self.owner, self.foreign = None, False
        self.problem, self.notes, self.m = None, set(), {}
        self.structural = False     # a listed change that makes the CREATE wrong
        self.out = []               # (phase, sql)


def parse_constraint(p, name=None, col=None):
    """After an optional CONSTRAINT name. col: the column of an inline constraint."""
    if p.take("PRIMARY"):
        p.need("KEY")
        c = Con("PK", name, [col] if col else p.names())
    elif p.take("UNIQUE"):
        c = Con("UQ", name, [col] if col else p.names())
    elif p.take("CHECK"):
        c = Con("CK", name, cond=p.parens())
    elif p.word() == "REFERENCES" and col or p.take("FOREIGN"):
        if not col:
            p.need("KEY")
        cols = [col] if col else p.names()
        p.need("REFERENCES")
        ref = p.qname()
        refcols = p.names() if p.sign("(") else []
        rule = ""
        if p.take("ON", "DELETE"):
            if p.take("CASCADE"):
                rule = "ON DELETE CASCADE"
            else:
                p.need("SET")
                p.need("NULL")
                rule = "ON DELETE SET NULL"
        c = Con("FK", name, cols, ref, refcols, rule)
    else:
        p.no_rule()
    p.state()
    return c


CON_WORDS = ("CONSTRAINT", "PRIMARY", "UNIQUE", "CHECK", "FOREIGN")


def parse_table(it, p, opts):
    p.need("CREATE")
    if p.word() in ("GLOBAL", "PRIVATE"):
        raise Rule("A temporary table keeps rows in another way on DB2. Design it by hand.")
    p.need("TABLE")
    if p.word() == "IF" and p.word(1) == "NOT":
        raise Rule("CREATE TABLE IF NOT EXISTS: the table may already exist in another shape.")
    p.qname()
    if p.word() == "AS":
        raise Rule("CREATE TABLE AS SELECT has no column types to convert. Export the real DDL of the table.")
    if not p.sign("("):
        p.no_rule()
    q = Parser(p.parens(), p.owner)
    cols, cons = [], []
    while True:
        w = q.word()
        if w in CON_WORDS and (w == "CONSTRAINT" or q.peek(1) and (q.peek(1).v == "(" or q.word(1) == "KEY")):
            cons.append(parse_constraint(q, q.name() if q.take("CONSTRAINT") else None))
        elif w == "SUPPLEMENTAL":
            raise Rule("SUPPLEMENTAL LOG belongs to a replication tool. Ask who reads it.")
        else:
            c = {"name": q.name(), "default": None, "nn": False}
            ident(c["name"])
            if q.word() == "GENERATED" or q.word() == "AS":
                raise Rule("The column %s is calculated. No rule for that." % c["name"])
            c["type"] = parse_type(q, opts, it.notes)
            while q.peek() and not q.sign(","):
                if q.take("DEFAULT"):
                    c["default"] = parse_default(q, c["type"], it.notes)
                elif q.take("COLLATE"):
                    q.collation()
                elif q.take("VISIBLE"):
                    pass
                elif q.word() == "AS":
                    raise Rule("The column %s is calculated. No rule for that." % c["name"])
                elif q.word() == "GENERATED":
                    raise Rule("The column %s is an identity or a calculated column. Its next value must be "
                               "set after the load: write it by hand." % c["name"])
                else:
                    cn = q.name() if q.take("CONSTRAINT") else None
                    if q.take("NOT", "NULL"):
                        c["nn"] = True
                        q.state()
                    elif q.take("NULL"):
                        q.state()
                    else:
                        cons.append(parse_constraint(q, cn, c["name"]))
            cols.append(c)
        if not q.peek():
            break
        q.need(",")
    if not cols:
        raise Rule("The table has no columns.")
    if len({c["name"] for c in cols}) != len(cols):
        raise Rule("A column name appears twice.")
    if len(cols) > 1012:
        raise Rule("DB2 allows 1012 columns in a table.")
    p.physical(True)
    if p.word() == "AS":
        raise Rule("CREATE TABLE AS SELECT: the query and the columns must be separated first.")
    if p.word() == "PARTITION":
        raise Rule("The table is partitioned. Partitions need a design for DB2.")
    if p.word() == "ORGANIZATION":
        raise Rule("The table is organised in a special way (%s). Design it by hand." % (p.word(1) or "?"))
    if p.peek():
        p.no_rule()
    if len([1 for c in cons if c.kind == "PK"]) > 1:
        raise Rule("The table has two primary keys.")
    types = {c["name"]: c["type"] for c in cols}
    for c in cons:
        for x in c.cols:
            if x not in types:
                raise Rule("A constraint names a column that the table does not have: %s." % x)
        if c.name:
            ident(c.name)
        if c.kind == "CK":
            c.sql = condition(c.cond, types, (), it.notes)
    row = sum(c["type"].size + 1 for c in cols)
    if row > 32677:
        raise Rule("A row can hold %d bytes. The largest DB2 page takes 32677. Shorten or split it." % row)
    if row <= 4005 and len(cols) > 500:
        it.notes.add("The table has more than 500 columns: choose a table space with a page of 8 KB or more.")
    if row > 4005:
        it.notes.add("A row can hold %d bytes: choose a table space with a page of %s or more."
                     % (row, "8 KB" if row <= 8101 else "16 KB" if row <= 16293 else "32 KB"))
    it.m = {"cols": cols, "cons": cons, "types": types}


def parse_alter(it, p):
    p.need("ALTER")
    p.need("TABLE")
    it.structural = True
    p.qname()
    w = p.word()
    if w in ("LOGGING", "NOLOGGING", "PARALLEL", "NOPARALLEL", "CACHE", "NOCACHE") or \
            w == "ADD" and p.word(1) == "SUPPLEMENTAL" or p.word(1) == "ROW" and p.word(2) == "MOVEMENT":
        it.structural = False
        raise Rule("This setting belongs only to ORACLE. DB2 does not need it.")
    cons, nn = [], []
    if p.take("ADD"):
        inner = p
        if p.sign("("):
            inner = Parser(p.parens(), p.owner)
        if inner.word() not in CON_WORDS:
            raise Rule("The statement adds a column later. Put it into the CREATE TABLE, and run again.")
        it.structural = False
        it.m["cons_part"] = True
        while True:
            cons.append(parse_constraint(inner, inner.name() if inner.take("CONSTRAINT") else None))
            if not inner.peek():
                break
            if inner is p:
                p.need("ADD")
            else:
                inner.need(",")
    elif p.take("MODIFY"):
        inner = Parser(p.parens(), p.owner) if p.sign("(") else p
        while True:
            c = inner.name()
            if inner.take("CONSTRAINT"):
                inner.name()
            if not inner.take("NOT", "NULL"):
                raise Rule("The statement changes a column later. Put it into the CREATE TABLE, and run again.")
            it.structural = False
            it.m["cons_part"] = True
            inner.state()
            nn.append(c)
            if not inner.peek():
                break
            it.structural = True
            inner.need(",")
        it.structural = False
    else:
        raise Rule("No rule for ALTER TABLE ... %s." % (w or "?"))
    if p.peek():
        it.structural = True
        p.no_rule()
    it.m = {"cons": cons, "nn": nn, "cons_part": bool(cons)}


def parse_index(it, p):
    p.need("CREATE")
    if p.word() == "BITMAP":
        raise Rule("DB2 has no bitmap index that you create. Check first whether an index is needed.")
    unique = p.take("UNIQUE")
    p.need("INDEX")
    if p.word() == "IF" and p.word(1) == "NOT":
        raise Rule("CREATE INDEX IF NOT EXISTS: the index may already exist in another shape.")
    p.qname()
    p.need("ON")
    if p.word() == "CLUSTER":
        raise Rule("An index on a cluster has no match in DB2.")
    p.qname()
    cols, q = [], Parser(p.parens())
    while True:
        x = q.name() if q.peek() and q.peek().k in "WQ" else None
        if x is None or q.sign("("):
            raise Rule("An index on a calculation. Decide by hand whether DB2 needs it.")
        d = "DESC" if q.take("DESC") else ""
        q.take("ASC")
        if q.peek() and not q.sign(","):
            raise Rule("An index on a calculation. Decide by hand whether DB2 needs it.")
        cols.append((x, d))
        if not q.peek():
            break
        q.need(",")
    p.physical()
    if p.word() in ("LOCAL", "GLOBAL", "PARTITION"):
        raise Rule("The index is partitioned. Partitions need a design for DB2.")
    if p.word() == "INDEXTYPE":
        raise Rule("A text or special index (INDEXTYPE) has no rule. DB2 Text Search is another product part.")
    if p.word() in ("UNUSABLE", "INVISIBLE"):
        raise Rule("The index is %s on ORACLE. Ask whether anybody needs it." % p.word())
    if p.peek():
        p.no_rule()
    if len({c for c, _ in cols}) != len(cols):
        raise Rule("A column is named twice in the index.")
    if len(cols) > 64:
        raise Rule("DB2 allows 64 columns in an index.")
    if unique and any(d for _, d in cols):
        raise Rule("A unique index with DESC treats empty values in its own way on ORACLE. Test it by hand.")
    it.m = {"unique": unique, "cols": cols}


def parse_sequence(it, p):
    p.need("CREATE")
    p.need("SEQUENCE")
    if p.word() == "IF" and p.word(1) == "NOT":
        raise Rule("CREATE SEQUENCE IF NOT EXISTS: the sequence may already exist with other values.")
    p.qname()
    v = {"START": None, "INC": 1, "MIN": None, "MAX": None, "CACHE": 20, "ORDER": False}

    def integer():
        neg = p.take_sign("-")
        n = p.number()
        return -n if neg else n
    while p.peek():
        if p.take("START"):
            p.need("WITH")
            v["START"] = integer()
        elif p.take("INCREMENT"):
            p.need("BY")
            v["INC"] = integer()
        elif p.take("MINVALUE"):
            v["MIN"] = integer()
        elif p.take("MAXVALUE"):
            v["MAX"] = integer()
        elif p.take("CACHE"):
            v["CACHE"] = p.number()
        elif p.take("NOCACHE"):
            v["CACHE"] = 0
        elif p.take("ORDER"):
            v["ORDER"] = True
        elif p.word() in ("NOMINVALUE", "NOMAXVALUE", "NOORDER", "NOCYCLE", "NOKEEP", "NOSCALE", "NOSHARD", "GLOBAL"):
            p.i += 1
        elif p.word() == "CYCLE":
            raise Rule("The sequence starts again at its end (CYCLE), so numbers repeat. Confirm that this is wanted.")
        else:
            p.no_rule()
    if v["INC"] < 1:
        raise Rule("The sequence counts down. No rule for that.")
    lo = 1 if v["MIN"] is None else v["MIN"]
    start = lo if v["START"] is None else v["START"]
    big = 9223372036854775807
    hi = v["MAX"]
    if hi is not None and hi >= 10 ** 27:
        hi = None                                  # ORACLE writes its own top limit
    if start < lo or hi is not None and start > hi or lo < -big:
        raise Rule("The limits and the start of the sequence do not fit together.")
    if v["CACHE"] == 1 or v["CACHE"] > 2147483647:
        raise Rule("No rule for CACHE %d." % v["CACHE"])
    if max(start, hi or 0, v["INC"]) > big:
        raise Rule("The sequence is above the limit of BIGINT. Choose its type by hand.")
    it.notes.add("Set the sequence above the highest value after the last load.")
    it.m = {"sql": "CREATE SEQUENCE %s AS BIGINT\n    START WITH %d INCREMENT BY %d\n    MINVALUE %d %s\n    %s NO CYCLE %s"
            % (ident(it.name), start, v["INC"], lo, "NO MAXVALUE" if hi is None else "MAXVALUE %d" % hi,
               "CACHE %d" % v["CACHE"] if v["CACHE"] else "NO CACHE", "ORDER" if v["ORDER"] else "NO ORDER")}


def parse_view(it, p):
    p.need("CREATE")
    p.take("OR", "REPLACE")
    p.take("NO", "FORCE") or p.take("FORCE") or p.take("NOFORCE")
    p.take("EDITIONABLE") or p.take("NONEDITIONABLE")
    p.need("VIEW")
    p.qname()
    heads = p.names() if p.sign("(") else None
    if p.take("DEFAULT", "COLLATION"):
        p.collation()
    p.need("AS")
    p.need("SELECT")
    p.take("ALL")
    cols = []
    simple = "Only a view of named columns of one table has a rule. "
    while True:
        x = p.peek()
        if not x or x.k not in "WQ" or x.k == "W" and x.v.upper() in ("DISTINCT", "UNIQUE", "CASE", "CAST"):
            raise Rule(simple + "Compare rows and totals when you rewrite it.")
        a, q = p.name(), None
        if x.k == "W" and a in ORA_VALUES and not p.sign("."):
            raise Rule("No rule for %s: without quotes ORACLE can read its own value here, not a column." % a)
        if p.take_sign("."):
            q = a
            if p.sign("*"):
                raise Rule("The view uses *. Write the column names first.")
            a = p.name()
        out = a
        if p.take("AS"):
            out = p.name()
        elif p.peek() and p.peek().k == "Q" or p.word() and p.word() != "FROM":
            out = p.name()
        cols.append((q, a, out))
        if p.take("FROM"):
            break
        if not p.take_sign(","):
            raise Rule(simple + "This one holds a calculation or a function.")
    source = p.qname()
    alias = {source}
    if p.peek() and (p.peek().k == "Q" or p.word() not in ("", "WHERE", "GROUP", "ORDER", "UNION", "WITH", "JOIN", "INNER",
                                                          "LEFT", "RIGHT", "FULL", "CROSS", "CONNECT", "START", "HAVING",
                                                          "FETCH", "MINUS", "INTERSECT", "NATURAL", "OUTER", "OFFSET",
                                                          "FOR", "PARTITION", "SAMPLE", "MODEL", "PIVOT", "UNPIVOT")):
        alias = {p.name()}
    where = None
    if p.take("WHERE"):
        where, d = [], 0
        while p.peek():
            x = p.peek()
            if x.k == "P":
                d += (x.v == "(") - (x.v == ")")
            if d == 0 and x.k == "W" and x.v.upper() in ("GROUP", "ORDER", "UNION", "WITH", "CONNECT", "START",
                                                         "HAVING", "FETCH", "MINUS", "INTERSECT", "OFFSET", "FOR",
                                                         "MODEL"):
                break
            where.append(x)
            p.i += 1
    if p.take("WITH", "READ", "ONLY"):
        raise Rule("WITH READ ONLY has no match in DB2. Use privileges to protect the view.")
    if p.peek():
        raise Rule(simple + "This one goes on with: %s" % p.peek().v[:30].upper())
    outs = heads or [o for _, _, o in cols]
    if len(outs) != len(cols) or len(set(outs)) != len(outs):
        raise Rule("The column names of the view do not match its query.")
    for q, _, _ in cols:
        if q is not None and q not in alias:
            raise Rule("No rule for the name %s here." % q)
    it.notes.add("Compare rows and totals of the view on both databases.")
    it.m = {"cols": [(a, o) for (_, a, _), o in zip(cols, outs)], "source": source, "alias": alias, "where": where}


def parse_comment(it, p):
    p.need("COMMENT")
    p.need("ON")
    col = None
    if p.take("COLUMN"):
        parts = [p.name()]
        while p.take_sign("."):
            parts.append(p.name())
        if len(parts) == 3 and parts[0] == p.owner:
            parts = parts[1:]
        if len(parts) != 2:
            raise Rule("The comment is for another schema, or its name is not clear.")
        col = parts[1]
    else:
        p.need("TABLE")
        p.qname()
    p.need("IS")
    x = p.peek()
    if not x or x.k != "S":
        p.no_rule()
    p.i += 1
    if p.peek():
        p.no_rule()
    if x.v == "":
        raise Rule("An empty comment only removes a comment. Nothing to convert.")
    if len(x.v.encode("utf-8")) > 254:
        raise Rule("The comment is longer than 254 bytes, the limit of DB2. Shorten it.")
    it.m = {"col": col, "text": text_lit(x.v)}


WHY = {
    "TRIGGER": "ORACLE code inside a trigger rarely runs unchanged. Rewrite it, or replace it with a Maximo "
               "function, then test each event.",
    "PACKAGE": "Standard DB2 uses modules instead of packages. Replace it, or rewrite it.",
    "PROCEDURE": "ORACLE code. Replace it, or rewrite it and compare the results.",
    "FUNCTION": "ORACLE code. Replace it, or rewrite it and compare the results.",
    "TYPE": "An ORACLE type has no rule. Find out which code uses it.",
    "MATERIALIZED VIEW": "DB2 has materialized query tables, with other refresh rules. Design it by hand.",
    "SYNONYM": "DB2 uses an ALIAS. Check that the target exists on DB2, also when it is in another database.",
    "DATABASE LINK": "A link to another database is an interface. DB2 needs federation, or another design.",
    "GRANT": "Users and roles are different on DB2. Design the privileges again.",
    "DROP": "The tool never writes a DROP. Run it yourself, if you need it.",
    "RENAME": "A name changes later in the file. Export the DDL again after the change.",
}


def header(it, meta):
    """Type, name, table and class, also for statements that no rule can read."""
    t = it.u.toks
    p = Parser(t)
    if it.u.kind == "COMMAND":
        it.type, it.name = "SQL*PLUS", it.text.split(None, 1)[0].upper()[:20]
        it.problem = "A command of the SQL*Plus program, not SQL."
        return
    if not t:
        it.type, it.problem = "UNREADABLE", "This text could not be read."
        return
    first = p.word()

    def qn():
        a = p.name()
        if p.take_sign("."):
            it.owner = a
            a = p.name()
        return a
    try:
        if first in ("CREATE", "ALTER", "DROP", "TRUNCATE"):
            p.i = 1
            while p.word() in MODS and first == "CREATE" or p.word() == "PUBLIC":
                it.m["public"] = it.m.get("public") or p.word() == "PUBLIC"
                p.i += 1
            typ = p.word() or "STATEMENT"
            p.i += 1
            if typ in ("PACKAGE", "TYPE") and p.take("BODY"):
                typ += " BODY"
            elif typ == "MATERIALIZED":
                p.need("VIEW")
                typ = "MATERIALIZED VIEW" + (" LOG" if p.take("LOG") else "")
                if typ.endswith("LOG"):
                    p.need("ON")
            elif typ == "DATABASE" and p.take("LINK"):
                typ = "DATABASE LINK"
            it.type = typ if first == "CREATE" else first + " " + typ
            it.m["target"] = typ
            if typ == "SESSION" or typ == "SYSTEM":
                it.type, it.problem = first + " " + typ, "A setting of the ORACLE session or server."
                return
            if p.word() == "IF":
                p.i += 1
                p.take("NOT")
                p.take("EXISTS")
            it.name = qn()
            if typ == "INDEX" and p.take("ON"):
                p.take("CLUSTER")
                own, it.owner = it.owner, None
                it.table = qn()
                it.owner = own or it.owner
            elif typ == "TRIGGER" and first == "CREATE":
                for i, x in enumerate(t):
                    if i > p.i and x.k == "W" and x.v.upper() == "ON":
                        p.i = i + 1
                        own = it.owner
                        it.table = qn()
                        it.owner = own or it.owner
                        break
            elif typ in ("TABLE", "VIEW", "MATERIALIZED VIEW"):
                it.table = it.name
        elif first == "COMMENT":
            p.i = 2
            typ = p.word()
            p.i += 2 if typ == "MATERIALIZED" else 1
            it.type = "COMMENT"
            parts = [p.name()]
            while p.take_sign("."):
                parts.append(p.name())
            if typ == "COLUMN":
                parts.pop()
            if not parts:
                raise Rule("")
            it.name = it.table = parts[-1]
            it.owner = parts[-2] if len(parts) > 1 else None
        elif first in ("GRANT", "REVOKE"):
            it.type = "GRANT"
            for i, x in enumerate(t):
                if x.k == "W" and x.v.upper() == "ON":
                    p.i = i + 1
                    it.name = it.table = qn()
                    break
        elif first == "RENAME":
            it.type = "RENAME"
            p.i = 1
            it.name = it.table = qn()
        elif first in ("INSERT", "UPDATE", "DELETE", "MERGE", "SELECT", "WITH", "COMMIT", "ROLLBACK", "CALL", "LOCK",
                       "SAVEPOINT", "EXPLAIN", "ANALYZE", "SET", "AUDIT", "PURGE", "FLASHBACK"):
            it.type, it.problem = "NOT DDL", "This is not DDL for an object. Moving the data is separate work."
            return
        elif it.u.kind == "CODE":
            it.type, it.problem = "CODE BLOCK", "A block of ORACLE code. Read what it creates or changes, and do it by hand."
            return
        else:
            it.type, it.problem = "UNREADABLE", "The tool does not know this statement."
            return
    except Rule:
        it.problem = "The name of the object could not be read."
    base = it.m.get("target", it.type)
    if base in ("INDEX",):
        known = meta.indexes.get(it.name)
        if it.table and known and known != it.table:
            it.cls = UNK
            it.problem = it.problem or "Maximo uses this index name on another table, %s. Two indexes cannot share a " \
                                       "name on DB2: choose another name." % known
        elif it.table and known:
            it.cls = meta.table_class(known)
        else:
            it.cls = meta.via_table(meta.indexes, it.name)
    elif base == "SEQUENCE":
        it.cls = meta.via_table(meta.sequences, it.name)
    elif base in ("TABLE", "VIEW", "MATERIALIZED VIEW", "COMMENT", "GRANT", "RENAME"):
        it.cls = meta.table_class(it.table) if it.table else UNK
        if base in ("GRANT", "RENAME") and it.name in meta.sequences:
            it.cls = meta.via_table(meta.sequences, it.name)
    else:
        it.cls = UNK
    if it.problem is None:
        for k in (base, base.split(" ")[0], it.type.split(" ")[0]):
            if k in WHY and (it.type.startswith("DROP") is False or k == "DROP"):
                it.problem = WHY[k]
                break
        if it.type.startswith("DROP"):
            it.problem = WHY["DROP"]
    if it.type == "TRIGGER" and it.table and it.name == it.table + "_T" and meta.table_class(it.table) != UNK:
        it.problem = "The name looks like a ROWSTAMP trigger of Maximo. Read its text. If it is, Maximo creates " \
                     "what it needs on DB2, and you do not convert it."


def column_names(it):
    """Column names of a CREATE TABLE, also when it has parts without a rule."""
    t = it.u.toks
    i = next((k for k, x in enumerate(t) if x.k == "P" and x.v == "("), None)
    if i is None:
        return []
    p = Parser(t)
    p.i = i
    try:
        inner = p.parens()
    except Rule:
        return []
    out, d, start = [], 0, True
    for k, x in enumerate(inner):
        if start and x.k in "WQ":
            nxt = inner[k + 1] if k + 1 < len(inner) else None
            w = x.v.upper() if x.k == "W" else ""
            if w != "SUPPLEMENTAL" and not (w in CON_WORDS and nxt and (nxt.k != "W" or nxt.v.upper() == "KEY")):
                out.append(upper(x.v) if x.k == "W" else x.v)
        start = False
        if x.k == "P":
            d += (x.v == "(") - (x.v == ")")
            start = x.v == "," and d == 0
    return out


# ---------------------------------------------------------------- the whole file

class Job:
    def __init__(self, text, meta, opts, owner=None):
        self.text, self.meta, self.opts = text, meta, opts
        self.units, self.gaps = split(text)
        nl = [m.start() for m in re.finditer("\n", text)]
        self.items = []
        for n, u in enumerate(self.units, 1):
            self.items.append(Item(n, u, bisect.bisect_left(nl, u.s) + 1,
                                   bisect.bisect_left(nl, max(u.s, u.e - 1)) + 1, text[u.s:u.e]))
        for it in self.items:
            header(it, meta)
        owners = sorted({i.owner for i in self.items if i.owner})
        if owner:
            self.owner = owner
        elif len(owners) > 1:
            raise Refuse("The DDL uses more than one schema (%s). Say which one is Maximo with --owner."
                         % ", ".join(owners[:10]))
        else:
            self.owner = owners[0] if owners else ""
        for it in self.items:
            self.first_look(it)
        self.conflicts()
        self.resolve()
        self.build()

    def first_look(self, it):
        if it.owner and it.owner != self.owner:
            it.cls, it.foreign = UNK, True
            it.problem = "It belongs to another schema: %s." % it.owner
            return
        if it.u.broken:
            it.problem = it.u.broken
            it.structural = it.type.split(" ")[0] in ("ALTER", "DROP", "RENAME")
            if it.type.startswith("DROP"):
                it.structural = "DROP"
            return
        mine = self.meta.table_class(it.table) if it.table else UNK
        if it.type == "TABLE" and it.cls != UNK and it.name in self.meta.columns:
            known = self.meta.columns[it.name]
            names = column_names(it)
            extra = [c for c in names if c not in known and c != "ROWSTAMP"]
            custom = [c for c in names if known.get(c) == 1]
            if extra:
                it.notes.add("ATTENTION: Maximo does not know these columns: %s. Nobody will move them for you."
                             % ", ".join(extra))
            if custom and it.cls == STD:
                it.notes.add("Custom columns that move as configuration: %s." % ", ".join(custom))
        elif it.type == "TABLE" and it.cls != UNK:
            it.notes.add("Custom columns were not checked: the export has no columns for this table.")
        code = it.type.split(" ")[0] in ("TRIGGER", "PACKAGE", "PROCEDURE", "FUNCTION")
        if it.cls != UNK and not code and it.cls != NONE:
            if it.type == "GRANT":
                pass                                  # the reason is already there
            elif it.type == "ALTER TABLE":
                it.problem = "It changes a table of Maximo. If it is part of the export of the table, Maximo does it " \
                             "on DB2. If somebody added it by hand, Maximo does not know it: ask."
            elif it.type.startswith(("ALTER", "DROP", "RENAME", "TRUNCATE")):
                it.problem = "It changes an object of Maximo. Do not run it on DB2. Find out why it is here."
            elif it.type == "COMMENT":
                it.problem = "It is a comment on an object of Maximo. Do not convert it."
            elif it.cls == STD:
                it.problem = "Maximo creates it on DB2. Do not convert the script."
            else:
                it.problem = "Made in Database Configuration. Move it as Maximo configuration."
            return
        if it.type == "INDEX" and mine != UNK:
            it.problem = "The table belongs to Maximo, but Maximo does not know this index. If it is needed, add it in " \
                         "Database Configuration, so that Maximo keeps it."
            return
        if it.problem:
            if it.type.startswith("DROP") or it.type == "RENAME":
                it.structural = "DROP" if it.type.startswith("DROP") else True
            return
        p = Parser(it.u.toks, self.owner)
        try:
            if it.type == "TABLE":
                parse_table(it, p, self.opts)
            elif it.type == "ALTER TABLE":
                parse_alter(it, p)
            elif it.type == "INDEX":
                parse_index(it, p)
            elif it.type == "SEQUENCE":
                parse_sequence(it, p)
            elif it.type == "VIEW":
                parse_view(it, p)
            elif it.type == "COMMENT":
                parse_comment(it, p)
            else:
                it.structural = it.type in ("ALTER INDEX", "ALTER SEQUENCE", "ALTER VIEW")
                raise Rule("No rule for %s." % it.type)
            if it.name:
                ident(it.name)
        except Rule as e:
            it.problem = str(e)
            it.notes = {x for x in it.notes if x.startswith("ATTENTION")}
        if p.removed and not it.problem:
            it.notes.add("Removed, only for ORACLE: %s." % ", ".join(p.removed))
        if it.type == "TABLE" and it.name.startswith(("XX", "DR$")):
            it.notes.add("The name looks technical (a backup by Maximo, or a helper of ORACLE Text). Retire it if so.")

    def conflicts(self):
        seen = {}
        shared = ("TABLE", "VIEW", "SEQUENCE", "MATERIALIZED VIEW", "SYNONYM", "PROCEDURE", "FUNCTION", "PACKAGE", "TYPE")
        for it in self.items:
            if it.foreign or it.m.get("public"):
                continue                               # another name space
            if it.type in shared or it.type == "INDEX":
                seen.setdefault((it.type == "INDEX", it.name), []).append(it)
        for (_, name), group in seen.items():
            if len(group) > 1:
                for it in group:
                    if not it.problem:
                        it.problem = "The file creates the name %s more than once (entries %s). Keep the right one." \
                                     % (name, ", ".join(str(g.n) for g in group[:10]))
        for ch in self.items:
            if ch.structural and ch.problem and ch.name:
                target = ch.m.get("target", "TABLE")
                if target != "INDEX" and target not in shared or ch.m.get("public"):
                    continue
                for it in seen.get((target == "INDEX", ch.name), []):
                    if it.problem or it is ch or ch.structural == "DROP" and ch.n < it.n:
                        continue
                    it.problem = "Entry %d (%s) changes this object, and has no rule. Write the final shape into the " \
                                 "DDL, and run again." % (ch.n, ch.type)

    def resolve(self):
        """Take out what depends on listed objects, until nothing changes."""
        live = [i for i in self.items if not i.problem]
        while True:
            live = [i for i in live if not i.problem]
            self.tables = {i.name: i for i in live if i.type == "TABLE"}
            self.index_cols = {i.name: (i.table, i.m["cols"]) for i in live if i.type == "INDEX"}
            for t in self.tables.values():
                t.nn = {c["name"] for c in t.m["cols"] if c["nn"]}
                t.keys = list(t.m["cons"])
                for c in t.keys:
                    if c.kind == "PK":
                        t.nn.update(c.cols)
            for it in live:
                if it.type == "ALTER TABLE":
                    self.check_alter(it)
            for t in self.tables.values():
                for c in t.m["cons"]:
                    self.check_con(t, c)
            for it in live:
                if it.type == "ALTER TABLE" and not it.problem:
                    for c in it.m["cons"]:
                        self.check_con(it, c)
            if any(i.problem for i in live):
                continue                               # keys changed: look again before views and indexes
            self.check_views([i for i in live if i.type == "VIEW"])
            for it in live:
                if it.type == "INDEX" and not it.problem:
                    self.check_index(it)
                elif it.type == "COMMENT" and not it.problem:
                    cols = self.shape(it.table)
                    if cols is None:
                        it.problem = "The table or view %s is not converted here." % it.table
                    elif it.m["col"] is not None and it.m["col"] not in cols:
                        it.problem = "The table or view has no column %s." % it.m["col"]
            if not any(i.problem for i in live):
                return

    def shape(self, name):
        if name in self.tables and not self.tables[name].problem:
            return self.tables[name].m["types"]
        return self.views.get(name)

    def check_alter(self, it):
        t = self.tables.get(it.table)
        if not t:
            it.problem = "The table %s is not converted here." % it.table
            return
        names = {c.name for c in t.keys if c.name}
        for c in it.m["cons"]:
            if any(x not in t.m["types"] for x in c.cols):
                it.problem = "It names a column that the table does not have."
            elif c.name and c.name in names or c.kind == "PK" and any(k.kind == "PK" for k in t.keys):
                it.problem = "The table already has this key or this constraint name."
            elif c.kind == "CK":
                try:
                    c.sql = condition(c.cond, t.m["types"], (), it.notes)
                except Rule as e:
                    it.problem = str(e)
            if it.problem:
                return
            try:
                if c.name:
                    ident(c.name)
            except Rule as e:
                it.problem = str(e)
                return
            names.add(c.name)
        if any(x not in t.m["types"] for x in it.m["nn"]):
            it.problem = "It names a column that the table does not have."
            return
        t.nn.update(it.m["nn"])
        for c in it.m["cons"]:
            t.keys.append(c)
            if c.kind == "PK":
                t.nn.update(c.cols)

    def check_con(self, it, c):
        t = self.tables[it.table]
        if it.problem:
            return
        types = t.m["types"]
        if c.kind in ("PK", "UQ"):
            size = sum(types[x].size + 1 for x in c.cols)
            if size > 8192 or len(c.cols) > 64:
                it.problem = "The key can hold %d bytes in %d columns. DB2 allows 8192 bytes and 64 columns." \
                             % (size, len(c.cols))
            elif size > 1024:
                it.notes.add("The key %s can hold %d bytes: use a table space with a page of %s or more."
                             % (c.name or "", size, page(size)))
            same = (it.table, [(x, "") for x in c.cols])
            if c.name and self.index_cols.get(c.name, same) != same:
                it.problem = "The key %s and an index on another table or other columns have the same name. DB2 cannot " \
                             "create both." % c.name
            if c.kind == "UQ" and any(x not in t.nn for x in c.cols) and not c.name:
                it.problem = "A UNIQUE constraint without a name on columns that can be empty. DB2 needs a unique index: " \
                             "give it a name first."
        if c.kind != "FK":
            return
        par = self.tables.get(c.ref)
        if not par or par.problem:
            it.problem = "A foreign key points to %s, which is not converted here." % c.ref
            return
        ref = c.refcols or next((k.cols for k in par.keys if k.kind == "PK"), [])
        good = any(k.kind == "PK" and k.cols == ref or
                   k.kind == "UQ" and k.cols == ref and all(x in par.nn for x in k.cols) for k in par.keys)
        if not good or len(ref) != len(c.cols):
            it.problem = "A foreign key needs a primary or unique constraint with the same columns on %s. " \
                         "It is not in the converted part." % c.ref
        elif any(types[a].cls != par.m["types"][b].cls for a, b in zip(c.cols, ref)):
            it.problem = "The columns of a foreign key and its parent have different kinds of type."
        elif c.rule:
            if c.rule.endswith("NULL") and (any(x in t.nn for x in c.cols) or c.ref == it.table):
                it.problem = "ON DELETE SET NULL cannot work here on DB2. Decide the rule by hand."
            elif sum(1 for k in t.keys if k.kind == "FK") > 1 or c.ref != it.table and self.reaches(par, it.table):
                it.problem = "%s, and the table has more than one foreign key or is part of a circle. DB2 limits this: " \
                             "decide the rule by hand." % c.rule

    def reaches(self, start, name):
        seen, todo = set(), [start]
        while todo:
            t = todo.pop()
            for k in t.keys:
                if k.kind == "FK" and k.ref not in seen:
                    if k.ref == name:
                        return True
                    seen.add(k.ref)
                    if k.ref in self.tables:
                        todo.append(self.tables[k.ref])
        return False

    def check_views(self, views):
        self.views, self.view_order, todo = {}, [], [v for v in views if not v.problem]
        while todo:
            left = []
            for v in todo:
                cols = self.shape(v.m["source"])
                if cols is None:
                    left.append(v)
                    continue
                try:
                    miss = [a for a, _ in v.m["cols"] if a not in cols]
                    if miss:
                        raise Rule("%s is not a column of %s." % (miss[0], v.m["source"]))
                    v.where = condition(v.m["where"], cols, v.m["alias"], v.notes) if v.m["where"] is not None else None
                    for _, o in v.m["cols"]:
                        ident(o)
                    self.views[v.name] = {o: cols[a] for a, o in v.m["cols"]}
                    self.view_order.append(v)
                except Rule as e:
                    v.problem = str(e)
            if len(left) == len(todo):
                for v in left:
                    s = v.m["source"]
                    v.problem = ("It reads %s, which belongs to Maximo. Write it after Maximo has created the table on "
                                 "DB2, and compare rows and totals." if self.meta.table_class(s) != UNK else
                                 "It reads %s, which is not converted here.") % s
                return
            todo = left

    def check_index(self, it):
        t = self.tables.get(it.table)
        if not t or t.problem:
            it.problem = "The table %s is not converted here." % it.table
            return
        types, cols = t.m["types"], [c for c, _ in it.m["cols"]]
        miss = [c for c in cols if c not in types]
        if miss:
            it.problem = "%s is not a column of the table." % miss[0]
            return
        if any(types[c].cls == "L" for c in cols):
            it.problem = "DB2 has no plain index on a CLOB or BLOB."
            return
        for k in t.keys:
            if k.kind in ("PK", "UQ") and k.cols == cols and not any(d for _, d in it.m["cols"]):
                it.problem = "Not needed: the key %s creates an index on the same columns on DB2." % (k.name or "of the table")
                return
        size = sum(types[c].size + 1 for c in cols)
        if size > 8192:
            it.problem = "The index key can hold %d bytes. DB2 allows 8192." % size
        elif size > 1024:
            it.notes.add("The index key can hold %d bytes: use a table space with a page of %s or more."
                         % (size, page(size)))

    # -------------------------------------------------- writing DB2

    def build(self):
        live = {i.name: i for i in self.items if i.type in ("TABLE", "VIEW") and not i.problem}
        for it in self.items:
            if it.foreign or it.table not in live:
                continue
            if it.type == "TRIGGER":
                live[it.table].notes.add("The trigger %s on this %s is listed. Without it, DB2 does not do what it did."
                                         % (it.name, live[it.table].type.lower()))
            elif it.type == "ALTER TABLE" and it.problem and it.m.get("cons_part"):
                live[it.table].notes.add("Entry %d adds a rule to this table and is listed: DB2 does not enforce it."
                                         % it.n)
        for it in self.items:
            if it.problem:
                it.notes = {x for x in it.notes if x.startswith(("ATTENTION", "Custom"))}
                continue
            if it.type == "TABLE":
                self.build_table(it)
            elif it.type == "ALTER TABLE":
                for c in it.m["cons"]:
                    self.build_con(it, c)
                if it.m["nn"]:
                    it.notes.add("NOT NULL is written inside the CREATE TABLE.")
                    it.out.append((0, None))
            elif it.type == "INDEX":
                t = self.tables[it.table]
                every = it.m["unique"] and not any(c in t.nn for c, _ in it.m["cols"])
                if it.m["unique"]:
                    self.unique_note(it, [c for c, _ in it.m["cols"]])
                it.out.append((3, "CREATE %sINDEX %s\n    ON %s (%s)%s" % (
                    "UNIQUE " if it.m["unique"] else "", ident(it.name), ident(it.table),
                    ", ".join(ident(c) + (" DESC" if d else "") for c, d in it.m["cols"]),
                    " EXCLUDE NULL KEYS" if every else "")))
            elif it.type == "SEQUENCE":
                it.out.append((5, it.m["sql"]))
            elif it.type == "VIEW":
                it.out.append((6, "CREATE VIEW %s\n    (%s) AS\nSELECT %s\nFROM   %s%s" % (
                    ident(it.name), ",\n     ".join(ident(o) for _, o in it.m["cols"]),
                    ",\n       ".join(ident(a) for a, _ in it.m["cols"]), ident(it.m["source"]),
                    "\nWHERE  " + it.where if it.where else "")))
            elif it.type == "COMMENT":
                c = it.m["col"]
                it.out.append((7, "COMMENT ON %s %s%s IS\n    %s" % (
                    "TABLE" if c is None else "COLUMN", ident(it.table), "" if c is None else "." + ident(c),
                    it.m["text"])))

    def unique_note(self, it, cols):
        types = self.tables[it.table].m["types"]
        if any(types[c].cls == "T" for c in cols):
            it.notes.add("Load empty texts as NULL. DB2 also ignores blanks at the end of a text when it compares, so "
                         "check for values that differ only there.")

    def build_table(self, it):
        t, keyed = it, set()
        for c in t.keys:
            if c.kind != "CK":
                keyed.update(c.cols)
        lines, width = [], min(30, max(len(ident(c["name"])) for c in t.m["cols"]))
        for c in t.m["cols"]:
            ty = c["type"]
            sql = ty.key if ty.key and c["name"] in keyed else ty.sql
            if sql == "BIGINT":
                it.notes.add("A key column became BIGINT: DB2 accepts more digits there than ORACLE did.")
            lines.append("%s %s%s%s" % (ident(c["name"]).ljust(width), sql,
                                        " DEFAULT " + c["default"] if c["default"] is not None else "",
                                        " NOT NULL" if c["name"] in t.nn else ""))
        later = []
        for c in t.m["cons"]:
            if c.kind == "FK" or c.kind == "UQ" and any(x not in t.nn for x in c.cols):
                later.append(c)
            else:
                lines.append(self.con_sql(it, c))
        it.out.append((1, "CREATE TABLE %s\n  ( %s\n  )" % (ident(it.name), ",\n    ".join(lines))))
        for c in later:
            self.build_con(it, c)

    def con_sql(self, it, c):
        head = "CONSTRAINT %s " % ident(c.name) if c.name else ""
        cols = ", ".join(ident(x) for x in c.cols)
        if c.kind == "PK":
            self.unique_note(it, c.cols)
            return "%sPRIMARY KEY (%s)" % (head, cols)
        if c.kind == "UQ":
            self.unique_note(it, c.cols)
            return "%sUNIQUE (%s)" % (head, cols)
        if c.kind == "CK":
            return "%sCHECK (%s)" % (head, c.sql)
        return "%sFOREIGN KEY (%s)\n    REFERENCES %s%s%s" % (
            head, cols, ident(c.ref), " (%s)" % ", ".join(ident(x) for x in c.refcols) if c.refcols else "",
            " " + c.rule if c.rule else "")

    def build_con(self, it, c):
        t = self.tables[it.table]
        if c.kind == "UQ" and any(x not in t.nn for x in c.cols):
            every = not any(x in t.nn for x in c.cols)
            self.unique_note(it, c.cols)
            it.notes.add("The UNIQUE constraint %s became a unique index, because its columns can be empty." % c.name)
            it.out.append((2, "CREATE UNIQUE INDEX %s\n    ON %s (%s)%s" % (
                ident(c.name), ident(it.table), ", ".join(ident(x) for x in c.cols),
                " EXCLUDE NULL KEYS" if every else "")))
        else:
            it.out.append((4 if c.kind == "FK" else 2, "ALTER TABLE %s\n    ADD %s" % (ident(it.table), self.con_sql(it, c))))


def page(size):
    return "8 KB" if size <= 2048 else "16 KB" if size <= 4096 else "32 KB"


# ---------------------------------------------------------------- output

PHASES = {0: "", 1: "Tables", 2: "Keys, unique indexes and checks", 3: "Indexes", 4: "Foreign keys",
          5: "Sequences: set each one above the highest value after the last load", 6: "Views", 7: "Comments"}


def clean(s):
    """Safe for one comment line: no line break, no ; that a client could read as an end."""
    return re.sub(r"[\x00-\x1f\x7f]+", " ", s).replace(";", ",").strip()


def write_db2(job, name):
    o = ["-- Converted by the SCAITECHS DDL sorter, ORACLE to DB2, version %s" % VERSION,
         "-- Source file: %s" % clean(name),
         "-- A DRAFT. A DBA must check it on a copy. Run it on an EMPTY DB2 database first.",
         "-- Read the listed file too: what is not here is there, with a reason.",
         "-- Independent: not connected with IBM, Oracle or Microsoft. No warranty.",
         "-- File in UTF-8. For the DB2 command line, set DB2CODEPAGE=1208 before you connect.",
         "-- Set the schema and choose the table spaces on purpose before you run it."]
    parts = []
    order = {v.n: k for k, v in enumerate(job.view_order)}
    for it in job.items:
        for ph, sql in it.out:
            parts.append((ph, order.get(it.n, 0) if ph == 6 else 0, it.n, sql, it))
    parts.sort(key=lambda x: x[:3])
    count, last = 0, None
    for ph, _, n, sql, it in parts:
        if ph != last and ph:
            o += ["", "-- ======== %s ========" % PHASES[ph]]
            last = ph
        if sql is None:
            continue
        o += ["", "-- [%d] %s %s, line %d" % (n, it.type, clean(it.name), it.line1)]
        if ph < 2 or ph == 5:
            o += ["-- Check: " + clean(x) for x in sorted(it.notes)]
        o.append(sql + ";")
        count += 1
    return "\n".join(o) + "\n", count


def write_listed(job, name):
    listed = [i for i in job.items if i.problem]
    o = ["LISTED, NOT CONVERTED: %d of %d entries" % (len(listed), len(job.items)),
         "Source file: %s" % clean(name),
         "This file is for reading. Do not run it.",
         "Independent: not connected with IBM, Oracle or Microsoft. No warranty, not professional advice.", "",
         "PART 1. UNKNOWN to Maximo, and text that is no object: a person must decide.", ""]
    mine = [i for i in listed if i.cls in (UNK, NONE)]
    for it in mine:
        o += ["=" * 78, "[%d] %s %s   lines %d-%d   class %s" % (it.n, it.type, clean(it.name), it.line1, it.line2, it.cls),
              "REASON: " + clean(it.problem)]
        o += ["NOTE:   " + clean(x) for x in sorted(it.notes)]
        o += ["-" * 78, it.text]
    if not mine:
        o.append("(none)")
    o += ["=" * 78, "", "PART 2. STANDARD and CONFIGURED: do not convert. The text stays in the source file.", ""]
    rest = [i for i in listed if i.cls in (STD, CONF)]
    for it in rest:
        o.append("[%d] %s %s   lines %d-%d   class %s" % (it.n, it.type, clean(it.name), it.line1, it.line2, it.cls))
        o.append("    REASON: " + clean(it.problem))
        o += ["    NOTE:   " + clean(x) for x in sorted(it.notes)]
    if not rest:
        o.append("(none)")
    return "\n".join(o) + "\n", len(listed)


def cell(v):
    v = str(v)
    return "'" + v if v[:1] in "=+-@\t\r" and v[:1] else v


def write_objects(job):
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\r\n")
    w.writerow(["ENTRY", "LINE_FROM", "LINE_TO", "OBJECT_TYPE", "OBJECT_NAME", "TABLE_NAME", "CLASS", "STATUS", "REASON",
                "NOTES"])
    for i in job.items:
        w.writerow([i.n, i.line1, i.line2, cell(i.type), cell(i.name), cell(i.table), i.cls,
                    "LISTED" if i.problem else "CONVERTED", cell(i.problem or ""), cell(" | ".join(sorted(i.notes)))])
    return f.getvalue()


def missing_scripts(job):
    """Objects of the database without a script in the DDL file."""
    if not job.meta.database:
        return None
    have = {(i.type, i.name) for i in job.items}
    cons = {c.name for i in job.items for c in i.m.get("cons", []) if c.name}
    names = {x.v for i in job.items for a, x in zip(i.u.toks, i.u.toks[1:])
             if a.k == "W" and a.v.upper() == "CONSTRAINT" and x.k in "WQ"}
    cons |= {n.upper() for n in names} | names
    mv = {n for t, n in job.meta.database if t == "MATERIALIZED VIEW"}
    return sorted((t, n) for t, n in job.meta.database if (t, n) not in have
                  and not (t == "INDEX" and n in cons) and not (t == "TABLE" and n in mv))


def write_summary(job, name, used, db2_count):
    it = job.items
    conv, lst = sum(1 for i in it if not i.problem), sum(1 for i in it if i.problem)
    o = ["SCAITECHS DDL sorter, ORACLE to DB2, version %s" % VERSION, "Source file: %s   read as %s" % (clean(name), used), "",
         "%-12s %10s %10s %10s" % ("CLASS", "CONVERTED", "LISTED", "TOTAL")]
    for c in (STD, CONF, UNK, NONE):
        a = sum(1 for i in it if i.cls == c and not i.problem)
        b = sum(1 for i in it if i.cls == c and i.problem)
        o.append("%-12s %10d %10d %10d" % (c, a, b, a + b))
    o += ["%-12s %10d %10d %10d" % ("ALL", conv, lst, len(it)), "",
          "INPUT %d = CONVERTED %d + LISTED %d" % (len(it), conv, lst),
          "DB2 statements written: %d (one entry can need more than one, or none)" % db2_count, "",
          "DIFFERENT TABLES: %s" % ", ".join("%s %d" % (c.lower(), len({(i.owner if i.foreign else "", i.name) for i in it
                                                                         if i.type == "TABLE" and i.cls == c}))
                                   for c in (STD, CONF, UNK))]
    named = {i.owner for i in it if i.owner}
    o += ["SCHEMA read as Maximo: %s" % (job.owner or "(the file names none)")]
    if named and job.owner not in named:
        o += ["", "ATTENTION: no statement names the schema %s. Check the word after --owner." % job.owner]
    broken = [i for i in it if i.u.broken]
    if broken:
        o += ["", "ATTENTION: %d entries have no proper end: %s. Correct the file and run again."
              % (len(broken), ", ".join("[%d] line %d" % (i.n, i.line1) for i in broken[:10]))]
    extra = [i for i in it if any(n.startswith("ATTENTION") for n in i.notes)]
    if extra:
        o += ["", "ATTENTION: %d tables of Maximo have columns that Maximo does not know: %s. See the listed file."
              % (len(extra), ", ".join(clean(i.name) for i in extra[:10]))]
    miss = missing_scripts(job)
    if miss is None:
        o += ["", "Missing scripts: not checked, the export has no DATABASE rows."]
    else:
        o += ["", "Objects of the database without a script in this file: %d (not part of the count above)" % len(miss)]
        o += ["  %s %s" % (t, clean(n)) for t, n in miss[:200]]
        if len(miss) > 200:
            o.append("  ... and %d more" % (len(miss) - 200))
    o += ["", "CHECK BEFORE YOU TRUST THE RESULT",
          "- STANDARD is not proof. Compare the pile with a clean installation of the same level.",
          "- Check whether anybody still uses each UNKNOWN object. Retire first, replace second, convert last.",
          "- DB2 counts text in bytes by default. In UTF-8, most accented letters need two.",
          "- ORACLE stores an empty text as no value. DB2 keeps it as a value. Load it as NULL.",
          "- DB2 ignores blanks at the end of a text when it compares. ORACLE does not, for VARCHAR2.",
          "- A number with too many decimals: ORACLE rounds it when it is stored, DB2 cuts it. Check loads and programs.",
          "- Set every sequence above the highest value after the last load.",
          "- Load a difficult sample: longest texts, accents, empty fields, largest numbers, dates with a time.",
          "- Comments inside the DDL file (-- and /* */) are not copied and not counted.",
          "- This is a draft, not a finished conversion. A DBA must check it on a copy.", "",
          "Independent tool: not connected with IBM, Oracle or Microsoft. No warranty, not professional advice."]
    return "\n".join(o) + "\n", conv, lst


def self_check(job, db2_text, db2_count, listed_text, listed_count, objects_text, conv, lst):
    """Every sign of the input belongs to one entry, and every entry to one result."""
    errors = []
    if conv + lst != len(job.items) or listed_count != lst:
        errors.append("the numbers do not add up")
    pos = 0
    for i, (a, b) in enumerate(job.gaps):
        if a < pos or i < len(job.units) and job.units[i].s != b:
            errors.append("a part of the input has no entry")
            break
        p = a
        while True:
            tok = next_tok_limit(job.text, p, b)
            if tok is None:
                break
            if tok.k != "C" and tok.v not in (";", "/"):
                errors.append("text near character %d is in no entry" % tok.s)
                break
            p = tok.e
        pos = b
        if i < len(job.units):
            pos = job.units[i].e
    if len(job.gaps) != len(job.units) + 1:
        errors.append("entries and gaps do not match")
    units, _ = split(db2_text)
    if len(units) != db2_count or any(u.broken or u.kind != "SQL" for u in units):
        errors.append("the DB2 file does not read back as %d statements" % db2_count)
    for i in job.items:
        if not i.problem and not i.out:
            errors.append("entry %d is neither converted nor listed" % i.n)
        if i.problem and i.out:
            errors.append("entry %d is both converted and listed" % i.n)
        if not i.problem and i.cls != UNK:
            errors.append("entry %d belongs to Maximo and was converted" % i.n)
    csv.field_size_limit(2 ** 31 - 1)
    if len(list(csv.reader(io.StringIO(objects_text, newline="")))) != len(job.items) + 1:
        errors.append("the object list does not have one row for each entry")
    return errors


def next_tok_limit(t, p, b):
    m = WS.match(t, p)
    if m:
        p = m.end()
    return None if p >= b else next_tok(t, p)


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(errors="replace")
    a = argparse.ArgumentParser(description="Sorts ORACLE DDL of a Maximo database, and converts only by clear rules to "
                                "DB2. Offline. A draft for a DBA, not a finished conversion.",
                                epilog="The rules are at the top of this file. --rules prints them.")
    a.add_argument("ddl", nargs="?", help="file with ORACLE DDL")
    a.add_argument("metadata", nargs="?", help="CSV made with the query from --show-query")
    a.add_argument("output", nargs="?", help="output folder")
    a.add_argument("--owner", help="name of the Maximo schema, if the DDL names more than one")
    a.add_argument("--lob-length", metavar="N[K|M|G]", help="length for every CLOB and BLOB, for example 10M")
    a.add_argument("--time-zone-agreed", action="store_true", help="convert TIMESTAMP WITH TIME ZONE to TIMESTAMP")
    a.add_argument("--encoding", help="encoding of the input files, if the tool cannot find it")
    a.add_argument("--replace", action="store_true", help="replace result files that exist")
    a.add_argument("--show-query", action="store_true", help="print the read-only query for the metadata")
    a.add_argument("--rules", action="store_true", help="print the rules")
    a.add_argument("--version", action="version", version=VERSION)
    x = a.parse_args(argv)
    if x.show_query:
        sys.stdout.write(QUERY)
        return 0
    if x.rules:
        print(__doc__)
        return 0
    if not (x.ddl and x.metadata and x.output):
        a.print_usage(sys.stderr)
        print("Three names are needed: DDL file, metadata CSV, output folder.", file=sys.stderr)
        return 2
    try:
        opts = Opts()
        opts.tz = x.time_zone_agreed
        if x.lob_length:
            m = re.match(r"([1-9]\d{0,9})([KMG]?)\Z", x.lob_length.upper())
            if not m or int(m.group(1)) * {"": 1, "K": 2 ** 10, "M": 2 ** 20, "G": 2 ** 30}[m.group(2)] > 2 ** 31:
                raise Refuse("--lob-length must be a number with K, M or G, up to 2G.")
            opts.lob = m.group(0)
            if opts.lob in ("2G", "2048M", "2097152K", "2147483648"):
                opts.lob = "2147483647"
        text, used = read_text(x.ddl, x.encoding)
        meta = read_meta(x.metadata, x.encoding)
        name = os.path.basename(x.ddl)
        stem = os.path.splitext(name)[0]
        if x.owner:
            x.owner = x.owner.upper() if NAME_OK.match(x.owner.upper()) else x.owner
        job = Job(text, meta, opts, x.owner)
        if not job.items:
            raise Refuse("%s: no statement found. Is it the right file?" % x.ddl)
        db2, n_db2 = write_db2(job, name)
        listed, n_listed = write_listed(job, name)
        objects = write_objects(job)
        summary, conv, lst = write_summary(job, name, used, n_db2)
        errors = self_check(job, db2, n_db2, listed, n_listed, objects, conv, lst)
        if errors:
            print("SELF-CHECK FAILED. No files written.", file=sys.stderr)
            for e in errors[:10]:
                print("- " + e, file=sys.stderr)
            return 1
        out = [(os.path.join(x.output, stem + s), t, enc) for s, t, enc in (
            ("_db2.sql", db2, "utf-8"), ("_listed.txt", listed, "utf-8"),
            ("_objects.csv", objects, "utf-8-sig"), ("_summary.txt", summary, "utf-8"))]
        os.makedirs(x.output, exist_ok=True)
        for path, _, _ in out:
            if os.path.lexists(path):
                if any(os.path.exists(path) and os.path.samefile(path, s) for s in (x.ddl, x.metadata)):
                    raise Refuse("%s is an input file. Choose another output folder." % path)
                if not x.replace:
                    raise Refuse("%s exists. Choose another folder, or add --replace." % path)
        for path, t, enc in out:
            with open(path, "w" if x.replace else "x", encoding=enc, newline="", errors="backslashreplace") as h:
                h.write(t)
        print(summary)
        print("Files in %s" % os.path.abspath(x.output))
        return 0
    except Refuse as e:
        print("STOPPED: %s" % e, file=sys.stderr)
        return 2
    except OSError as e:
        print("STOPPED: %s" % e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
