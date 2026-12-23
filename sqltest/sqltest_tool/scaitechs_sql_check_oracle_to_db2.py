#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SCAITECHS SQL checker and converter, ORACLE to DB2
Version 1.0, 23 December 2026

What it does
  Reads one file of ORACLE SQL. Marks the parts that behave differently on a
  DB2 (Linux, UNIX, Windows) database WITHOUT the ORACLE compatibility mode.
  Converts only what clear rules can convert. The result should be the same
  under the conditions below, and a person must check it.
  Lists everything else with a reason. It never connects to a database.

How to use it (Python 3.8 or later, nothing to install)
  python scaitechs_sql_check_oracle_to_db2.py my_queries.sql
  python scaitechs_sql_check_oracle_to_db2.py my_queries.sql --columns columns.csv --out results

  --columns  CSV with a header and the fields column,type (table is optional).
             With the types the tool can convert more, for example text joins.
             ORACLE query for it:
             SELECT table_name AS "table", column_name AS "column",
                    data_type || CASE WHEN data_type = 'NUMBER' AND data_precision IS NOT NULL
                      THEN '(' || data_precision || ',' || data_scale || ')' END AS "type"
             FROM user_tab_columns

Output (four new files, the input file is never changed)
  *_db2.sql         converted statements; listed ones are there as comments
  *_findings.csv    one line for each finding
  *_report.html     the same findings, easy to read
  *_summary.txt     the counts

Exit codes: 0 finished and the counts add up; 2 a file or option problem;
            3 the counts do not add up, so do not use the output.

The conversion supposes that
  - the DB2 database is a Unicode database, and has the same data;
  - an ORACLE NULL is still NULL in DB2, not empty text;
  - ORACLE DATE columns became TIMESTAMP (or DATE when they never hold a time);
  - programs send NULL, not empty text, in bind variables such as :siteid;
  - text has no blanks at the end, because DB2 ignores them in comparisons;
  - both databases sort text in the same (binary) order and use the same time zone.

Disclaimer
  Independent tool by SCAITECHS LTD. Not connected with IBM, Oracle or Microsoft.
  It gives a draft, not a finished conversion. A DBA must check the result on a
  copy of the database. No warranty of any kind. Not professional advice.
  All product names belong to their owners. Examples are invented.
"""
import argparse
import bisect
import csv
import datetime
import html
import io
import os
import re
import sys
from collections import Counter
from fractions import Fraction

VERSION = "1.0"
VERSION_DATE = "23 December 2026"
DISCLAIMER = ("Independent tool by SCAITECHS LTD, not connected with IBM, Oracle or Microsoft. "
              "This is a draft, not a finished conversion. A DBA must check the result on a copy "
              "of the database. No warranty. Not professional advice.")
CONV, LIST = "CONVERTED", "LISTED"
MAX_DEPTH = 150
MAX_TEXT = 60000

# ---------------------------------------------------------------- reasons
TITLES = {
    "NVL": "NVL", "NVL2": "NVL2", "DECODE": "DECODE", "SYSDATE": "SYSDATE",
    "TRUNC-DATE": "TRUNC on a date", "DATE-ADD": "Date plus or minus a number",
    "DATE-DIFF": "Date minus date", "DATE-TEXT": "Date written as plain text",
    "DATE-LITERAL": "Date literal", "INTERVAL": "INTERVAL", "TO_CHAR": "TO_CHAR",
    "TO_DATE": "TO_DATE", "TO_NUMBER": "TO_NUMBER", "CURRENT-TIME": "Current date and time",
    "EMPTY-TEXT": "Empty text ('')", "CONCAT": "Joining text with ||",
    "TEXT-FUNCTION": "Text function", "OUTER-JOIN": "(+) outer join", "ROWNUM": "ROWNUM",
    "CONNECT-BY": "CONNECT BY hierarchy", "DUAL": "dual", "SET-OPERATOR": "MINUS and set operators",
    "SEQUENCE": "Sequence", "HINT": "Hint", "Q-QUOTE": "q'...' text", "DIVISION": "Division",
    "AVERAGE": "AVG", "STATISTICS": "Statistical function", "SUBTRACTION": "Plus or minus, type unknown",
    "FUNCTION": "Function to check", "CAST": "CAST", "INLINE-VIEW": "Inline view without a name",
    "SYNTAX": "ORACLE-only syntax", "MERGE": "MERGE", "RECURSIVE": "Recursive WITH",
    "DDL": "Definition statement", "PLSQL": "PL/SQL", "CLIENT": "SQL*Plus command",
    "STATEMENT": "Statement type not covered", "UNREADABLE": "Could not be read",
    "SESSION": "User and session values", "NOT-HANDLED": "Seen but not handled",
    "OPERATOR": "Operator", "COMMENT": "Comment", "VARIABLE": "Substitution variable",
    "REPEAT": "Slash that repeats a statement", "BIND": "Bind variable", "BLANKS": "Blank at the end of text",
    "ORDER": "Order of the rows", "TWO-STATEMENTS": "Two statements without ; between them",
}

R = {
    "sysdate": "SYSDATE holds whole seconds. CURRENT TIMESTAMP(0) gives the same precision.",
    "today": "Midnight today. CURRENT DATE compares as midnight with a timestamp.",
    "dateadd": "DB2 needs the unit (DAYS, HOURS, MINUTES, SECONDS). ORACLE counts in days.",
    "datediff": "ORACLE gives a number of days. DB2 gives a packed duration, so 45 days can read as 115. "
                "There is no error message.",
    "empty": "ORACLE treats '' as NULL. DB2 treats it as a value. A person must decide what is meant.",
    "nullcat": "ORACLE ignores a NULL when it joins text. DB2 returns NULL for the whole result.",
    "bind": "DB2 cannot always see the type of a bind variable here, and ORACLE reads an empty value as NULL while DB2 keeps it as "
            "text. Use NULLIF(CAST(:x AS VARCHAR(n)), '') for text, or a CAST to the real type.",
    "two": "A second statement starts here, but there is no ; or / before it. Add it and run the tool again.",
    "connect": "DB2 has no CONNECT BY without the compatibility mode. Use a recursive WITH query. "
               "In Maximo, try the ancestor tables first (LOCANCESTOR, ASSETANCESTOR).",
    "div": "DB2 cuts the decimals when both sides are whole numbers: 1/2 is 0, on ORACLE 0.5. "
           "The number of decimals can differ too.",
}

KEYWORDS = set("""SELECT FROM WHERE AND OR NOT IN IS NULL LIKE BETWEEN EXISTS CASE WHEN THEN ELSE END AS ON
JOIN INNER LEFT RIGHT FULL OUTER CROSS NATURAL USING GROUP BY HAVING ORDER ASC DESC NULLS UNION ALL MINUS
INTERSECT EXCEPT DISTINCT UNIQUE INTO VALUES INSERT UPDATE DELETE SET CREATE VIEW WITH CONNECT START PRIOR
FETCH FIRST NEXT ROWS ROW ONLY OFFSET FOR OF OVER PARTITION ANY SOME ESCAPE COMMIT ROLLBACK ROLLUP CUBE
GROUPING SETS WITHIN RETURNING MERGE TABLE""".split())
RESERVED_WORDS = KEYWORDS - {"FIRST", "NEXT", "ROW", "ONLY", "OFFSET", "PARTITION", "ROLLUP", "CUBE",
                             "GROUPING", "SETS", "WITHIN", "RETURNING", "OF", "MERGE"}
AGG = set("COUNT SUM MIN MAX AVG LISTAGG STDDEV VARIANCE MEDIAN STDDEV_POP STDDEV_SAMP VAR_POP VAR_SAMP".split())
FN_NUM = set("COUNT SUM ABS CEIL FLOOR SIGN ROW_NUMBER RANK DENSE_RANK".split())
FN_SAME = set("MIN MAX COALESCE NULLIF GREATEST LEAST LAG LEAD FIRST_VALUE LAST_VALUE".split())
FN_STR = set("UPPER LOWER LISTAGG".split())
# words that must not survive in a statement that is called converted
ORACLE_ONLY = set("""SYSDATE SYSTIMESTAMP LOCALTIMESTAMP ROWNUM ROWID DUAL NVL NVL2 DECODE MINUS CONNECT PRIOR
CONNECT_BY_ROOT SYS_CONNECT_BY_PATH TO_CHAR TO_DATE TO_NUMBER TO_TIMESTAMP INSTR SUBSTR LENGTH
MONTHS_BETWEEN SYS_CONTEXT USERENV SYS_GUID UID NOWAIT""".split())
WATCH_FLAT = {
    "SYSDATE": ("SYSDATE", R["sysdate"]), "SYSTIMESTAMP": ("CURRENT-TIME", "Time zone and precision differ."),
    "ROWNUM": ("ROWNUM", "Use FETCH FIRST n ROWS ONLY."), "NVL": ("NVL", "Use COALESCE."),
    "NVL2": ("NVL2", "Use CASE WHEN x IS NOT NULL."), "DECODE": ("DECODE", "Use CASE. DECODE matches NULL with NULL."),
    "DUAL": ("DUAL", "Use SYSIBM.SYSDUMMY1 or VALUES."), "CONNECT": ("CONNECT-BY", R["connect"]),
    "MINUS": ("SET-OPERATOR", "Use EXCEPT."), "TO_CHAR": ("TO_CHAR", "Check the format."),
    "TO_DATE": ("TO_DATE", "Check the format."), "TO_NUMBER": ("TO_NUMBER", "Check the format."),
    "NEXTVAL": ("SEQUENCE", "Use NEXT VALUE FOR."), "CURRVAL": ("SEQUENCE", "Use PREVIOUS VALUE FOR."),
    "MERGE": ("MERGE", "ORACLE and DB2 differ in the WHERE and DELETE parts of MERGE."),
    "ADD_MONTHS": ("FUNCTION", "DB2 has it too. Check the types."),
    "MONTHS_BETWEEN": ("FUNCTION", "Check the decimals on DB2."), "TRUNC": ("TRUNC-DATE", "On a date: DATE(x)."),
}
STARTERS = set("INSERT UPDATE DELETE COMMIT ROLLBACK MERGE CREATE ALTER DROP GRANT REVOKE TRUNCATE".split())
SUBST = re.compile(r"(?<!\w)&&?[^\W\d]\w*")
COMPARE = {"<": ">", ">": "<", "<=": ">=", ">=": "<=", "=": "=", "<>": "<>", "!=": "<>", "^=": "<>"}


# ---------------------------------------------------------------- lexer
class Node:
    __slots__ = ("kind", "text", "off", "end", "up", "parts", "items", "typ", "src", "done",
                 "nonnull", "trunc", "constdiv", "outer", "unit", "seqok", "value")

    def __init__(self, kind, text, off, end, **kw):
        self.kind, self.text, self.off, self.end = kind, text, off, end
        self.up = ""
        self.parts = self.items = self.typ = self.src = self.trunc = self.unit = self.value = None
        self.done = self.nonnull = self.constdiv = self.outer = self.seqok = False
        for k, v in kw.items():
            setattr(self, k, v)


LEX = re.compile(r"""
 (?P<ws>\s+)
|(?P<lcom>--[^\r\n]*)
|(?P<bcom>/\*(?:[^*]|\*(?!/))*\*/)
|(?P<badcom>/\*)
|(?P<qstr>(?:[nN])?[qQ]'(?=[^\s]))
|(?P<str>(?:[nN]|[uU]&)?'(?:[^']|'')*'(?!'))
|(?P<badstr>(?:[nN]|[uU]&)?')
|(?P<qid>"[^"]*")
|(?P<badqid>")
|(?P<num>(?:\d+(?:\.(?!\.)\d*)?|\.\d+)(?:[eE][+-]?\d+)?[fFdD]?(?![\w$\#]))
|(?P<bind>:[^\W\d][\w$\#]*|:\d+|\?)
|(?P<id>[^\W\d][\w$\#]*)
|(?P<op>\|\||<=|>=|<>|!=|\^=|:=|=>|\.\.|\*\*|[-+*/=<>(),.;@&%|:])
|(?P<bad>.)
""", re.X | re.S)
Q_CLOSE = {"[": "]", "(": ")", "{": "}", "<": ">"}


class Unterminated(Exception):
    pass


def next_token(text, pos):
    m = LEX.match(text, pos)
    k = m.lastgroup
    if k == "qstr":
        d = text[m.end()]
        e = text.find(Q_CLOSE.get(d, d) + "'", m.end() + 1)
        if e < 0:
            raise Unterminated("text that starts with q' has no end")
        return "qstr", e + 2
    if k in ("badcom", "badstr", "badqid"):
        raise Unterminated({"badcom": "a comment that starts with /* has no end",
                            "badstr": "a text has an opening quote but no closing quote",
                            "badqid": "a name in double quotes has no closing quote"}[k])
    return k, m.end()


class Unit:
    def __init__(self, kind, start, end, body_end, toks, note=""):
        self.kind, self.start, self.end, self.body_end = kind, start, end, body_end
        self.toks, self.note = toks, note
        self.findings, self.output, self.status = [], None, None
        self.no = self.line = 0


CLIENT = set("""PROMPT REM REMARK SPOOL DEFINE UNDEFINE COLUMN COL WHENEVER EXEC EXECUTE CONN CONNECT DISCONNECT
SHOW VARIABLE VAR PRINT ACCEPT PAUSE TTITLE BTITLE BREAK CLEAR HOST START EXIT QUIT DESC DESCRIBE TIMING
COMPUTE SHUTDOWN STARTUP""".split())
WORD = re.compile(r"[^\W\d][\w$#]*")


def line_bounds(text, pos, starts):
    a = starts[bisect.bisect_right(starts, pos) - 1]
    m = re.compile(r"[\r\n]").search(text, pos)
    return a, (m.start() if m else len(text))


def slash_line(text, pos):
    i = pos - 1
    while i >= 0 and text[i] in " \t":
        i -= 1
    if i >= 0 and text[i] not in "\r\n":
        return False
    j = pos + 1
    while j < len(text) and text[j] in " \t":
        j += 1
    return j >= len(text) or text[j] in "\r\n"


def split_units(text):
    """Cut the file into units. Everything between two units is blanks or comments."""
    units, pos, n = [], 0, len(text)
    starts = [0] + [m.end() for m in re.finditer(r"\r\n|\r|\n", text)]
    seen = -1                       # the first word of a line, so that a line with many statements stays quick
    while pos < n:
        try:
            k, e = next_token(text, pos)
        except Unterminated as x:
            units.append(Unit("unreadable", pos, n, n, [], str(x)))
            return units
        if k in ("ws", "lcom", "bcom"):
            pos = e
            continue
        ch = text[pos]
        w = WORD.match(text, pos)
        word = w.group().upper() if w else ""
        la = starts[bisect.bisect_right(starts, pos) - 1]
        first_in_line = la != seen and not text[la:pos].strip()
        seen = la
        if ch == ";":
            units.append(Unit("empty", pos, pos + 1, pos, []))
            pos += 1
            continue
        if ch == "/" and slash_line(text, pos):
            units.append(Unit("slash", pos, pos + 1, pos, []))
            pos += 1
            continue
        is_set = word == "SET" and not re.match(r"SET\s+(ROLE|TRANSACTION|CONSTRAINTS?)\b", text[pos:pos + 60], re.I)
        if first_in_line and (word in CLIENT or is_set or ch in "@!"):
            end = line_bounds(text, pos, starts)[1]
            while text[pos:end].rstrip(" \t").endswith("-") and end < n and word not in ("REM", "REMARK", "PROMPT"):
                nx = end + (2 if text[end:end + 2] == "\r\n" else 1)
                if nx >= n:
                    break
                end = line_bounds(text, nx, starts)[1]
            units.append(Unit("client", pos, end, end, []))
            pos = end
            continue
        # a SQL or PL/SQL statement
        start, toks, words, plsql, unit = pos, [], [], ch == "<", None
        while pos < n:
            try:
                k, e = next_token(text, pos)
            except Unterminated as x:
                unit = Unit("unreadable", start, n, n, toks, str(x) + ", see line %d"
                            % (len(re.findall(r"\r\n|\r|\n", text[:pos])) + 1))
                break
            t = text[pos:e]
            if t == "/" and slash_line(text, pos):
                unit = Unit("plsql" if plsql else "sql", start, e, pos, toks)
                break
            if t == ";" and not plsql:
                unit = Unit("sql", start, e, pos, toks)
                break
            toks.append(Node(k, t, pos, e))
            if k == "id" and len(words) < 8:
                words.append(t.upper())
                plsql = plsql or starts_plsql(words)
            pos = e
        if unit is None:
            unit = Unit("plsql" if plsql else "sql", start, n, n, toks, "end of file without ; or /")
        units.append(unit)
        pos = unit.end
    return units


def starts_plsql(w):
    if w[0] in ("DECLARE", "BEGIN"):
        return True
    if w[:2] in (["WITH", "FUNCTION"], ["WITH", "PROCEDURE"]):
        return True
    if w[0] == "CREATE":
        r = [x for x in w[1:] if x not in ("OR", "REPLACE", "EDITIONABLE", "NONEDITIONABLE", "AND", "COMPILE", "RESOLVE")]
        return bool(r) and r[0] in ("FUNCTION", "PROCEDURE", "PACKAGE", "TRIGGER", "TYPE", "LIBRARY", "JAVA")
    return False


# ---------------------------------------------------------------- tree
class BadTree(Exception):
    pass


def sig(items):
    return [n for n in items if n.kind not in ("ws", "lcom", "bcom")]


def build_tree(toks):
    root, stack = [], []
    cur = root
    i, n = 0, len(toks)
    while i < n:
        t = toks[i]
        if t.kind in ("id", "qid"):
            j, parts = i + 1, [t]
            while j + 1 < n and toks[j].text == "." and toks[j + 1].kind in ("id", "qid"):
                parts.append(toks[j + 1])
                j += 2
            star = j + 1 < n and toks[j].text == "." and toks[j + 1].text == "*"
            if star:
                j += 2
            last = toks[j - 1]
            nd = Node("star" if star else "name", "".join(x.text for x in toks[i:j]), t.off, last.end)
            nd.parts = [p.text.upper() if p.kind == "id" else p.text for p in parts]
            nd.up = nd.parts[0] if len(parts) == 1 and not star else ""
            k = j                                   # look for (+)
            seen = []
            while k < n and len(seen) < 3:
                if toks[k].kind not in ("ws", "lcom", "bcom"):
                    if toks[k].text != "(+)"[len(seen)]:
                        break
                    seen.append(k)
                k += 1
            if len(seen) == 3:
                nd.outer, nd.text, nd.end, j = True, nd.text + OUTER, toks[k - 1].end, k
            if nd.up == "CASE":
                g = Node("case", "", t.off, t.end, items=[nd])
                cur.append(g)
                stack.append((cur, g))
                cur = g.items
            elif nd.up == "END" and stack and stack[-1][1].kind == "case":
                cur.append(nd)
                cur, g = stack.pop()
                g.end = nd.end
            else:
                cur.append(nd)
            i = j
        elif t.text == "(" and t.kind == "op":
            g = Node("grp", "", t.off, t.end, items=[])
            cur.append(g)
            stack.append((cur, g))
            if len(stack) > MAX_DEPTH:
                raise BadTree("more than %d nested brackets" % MAX_DEPTH)
            cur = g.items
            i += 1
        elif t.text == ")" and t.kind == "op":
            if not stack or stack[-1][1].kind != "grp":
                raise BadTree("a closing bracket has no partner, or CASE has no END")
            cur, g = stack.pop()
            g.end = t.end
            i += 1
        else:
            t.up = t.text if t.kind == "op" else ""
            cur.append(t)
            i += 1
    if stack:
        raise BadTree("an opening bracket or CASE has no end")
    return root


OUTER = "\ue0f1"      # stands for (+) inside rebuilt text; replaced before output


def render(items, rebuild=False):
    out = []
    for n in items:
        if n.kind == "grp":
            out.append("(" + render(n.items, rebuild) + ")")
        elif n.kind == "case":
            out.append(render(n.items, rebuild))
        elif rebuild and n.kind == "lcom":
            out.append("/* " + n.text[2:].strip().replace("*/", "* /").replace("/*", "/ *") + " */")
        else:
            out.append(n.text)
    return "".join(out)


def rb(items):
    return render(items, True).strip()


def walk(items):
    """All nodes, also those inside parts that were replaced."""
    stack = list(reversed(items))
    while stack:
        n = stack.pop()
        yield n
        kids = n.src if n.kind == "expr" else n.items
        if kids:
            stack.extend(reversed(kids))


def sorted_with(g):
    return any(x.up == "ORDER" for x in g.items) and any(x.up == "SELECT" for x in g.items)


def has_query(items):
    return any(n.kind == "name" and n.up == "SELECT" for n in walk(items))


def split_args(items):
    args, cur = [], []
    for n in items:
        if n.kind == "op" and n.text == ",":
            args.append(cur)
            cur = []
        else:
            cur.append(n)
    args.append(cur)
    return [] if len(args) == 1 and not sig(args[0]) else args


def one(items):
    s = sig(items)
    return s[0] if len(s) == 1 else None


def is_null(items):
    n = one(items)
    return n is not None and n.kind == "name" and n.up == "NULL"


def fam(t):
    return {"int": "num", "num": "num", "ts": "date", "day": "date", "str": "str"}.get(t)


def const_items(items):
    """Value of an expression that holds only numbers, + - * / and brackets."""
    total, term, op, sign, want = Fraction(0), None, "+", 1, True
    s = sig(items)
    if not s:
        return None
    for n in s:
        if n.kind == "op" and n.text in "+-*/":
            if want:
                if n.text == "-":
                    sign = -sign
                elif n.text != "+":
                    return None
                continue
            op, want = n.text, True
            continue
        if not want:
            return None
        if n.kind == "num" and n.text[-1] not in "fFdD" and len(n.text) < 40 and "e" not in n.text.lower():
            v = Fraction(n.text if not n.text.endswith(".") else n.text[:-1])
        elif n.kind == "grp":
            v = const_items(n.items)
        elif n.kind == "expr" and n.typ == "num" and n.src and n.text == render(n.src):
            v = const_items(n.src)
        else:
            return None
        if v is None:
            return None
        v, sign = v * sign, 1
        if op == "*":
            term *= v
        elif op == "/":
            if v == 0:
                return None
            term /= v
        else:
            if term is not None:
                total += term
            term = v if op == "+" else -v
        want = False
    return None if want else total + term


def duration(days):
    secs = days * 86400
    if secs.denominator != 1:
        return None
    s = abs(int(secs))
    if s > 86400 * 3000000:
        return None
    for size, unit in ((86400, "DAY"), (3600, "HOUR"), (60, "MINUTE"), (1, "SECOND")):
        if s % size == 0:
            v = s // size
            return ("-" if secs < 0 else "+", "%d %s%s" % (v, unit, "" if v == 1 else "S"), unit)


MASK_PART = re.compile(r"YYYY|IYYY|YY|MM|DDD|DD|HH24|HH12|MI|SS|IW|Q|[-./,;: ]")
MASK_RX = {"YYYY": r"(?P<Y>\d{4})", "MM": r"(?P<M>\d\d)", "DD": r"(?P<D>\d\d)", "HH24": r"(?P<H>\d\d)",
           "MI": r"(?P<I>\d\d)", "SS": r"(?P<S>\d\d)"}
DATE_LIKE = re.compile(r"^\s*(\d{1,4}[-/.]\d{1,2}[-/.]\d{1,4}|\d{1,2}[-/. ]?[A-Za-z]{3}[-/. ]?\d{2,4})(\s+\d\d?[:.]\d\d.*)?\s*$")
DATE_NAME = re.compile(r"(DATE|DATETIME|TIMESTAMP|_DT|_TS)$")
TRUNC_UNITS = {"YYYY": "YYYY", "YEAR": "YYYY", "YY": "YYYY", "Y": "YYYY", "Q": "Q", "MM": "MM", "MON": "MM",
               "MONTH": "MM", "DD": "DD", "DDD": "DD", "J": "DD", "IW": "IW", "HH24": "HH24", "HH": "HH24",
               "HH12": "HH24", "MI": "MI"}


def mask_parts(mask):
    out, pos, m = [], 0, mask.upper()
    while pos < len(m):
        x = MASK_PART.match(m, pos)
        if not x:
            return None
        out.append(x.group())
        pos = x.end()
    return out


# ---------------------------------------------------------------- converter
class Converter:
    def __init__(self, text, unit, columns, line_of, nl):
        self.text, self.unit, self.columns, self.line_of, self.nl = text, unit, columns, line_of, nl
        self.found = []
        self.alias = 0
        self.define = True
        self.sorted_names = set()
        self.names_used = set(re.findall(r"[A-Z0-9_]+", text[unit.start:unit.end].upper())) \
            if unit.kind == "sql" else set()

    # -- findings
    def add(self, status, code, off, end, new, reason):
        self.found.append({"status": status, "code": code, "off": off,
                           "line": self.line_of(off), "old": self.text[off:end].strip(),
                           "new": new.replace(OUTER, "(+)") if new else "", "reason": reason})

    def conv(self, code, nodes, new, reason, typ=None, **kw):
        a, b = nodes[0].off, nodes[-1].end
        if len(new) > MAX_TEXT:
            return self.lst(code, nodes, "The converted text would be too long.", typ=typ)
        new += self.lost_comments(nodes, new)
        self.add(CONV, code, a, b, new, reason)
        return Node("expr", new, a, b, typ=typ, src=list(nodes), **kw)

    @staticmethod
    def lost_comments(nodes, new):
        out = []
        for n in walk(nodes):
            if n.kind in ("bcom", "lcom"):
                t = rb([n])
                if t not in new and t not in out:
                    out.append(t)
        return "".join(" " + t for t in out)

    def lst(self, code, nodes, reason, new="", typ=None, **kw):
        a, b = nodes[0].off, nodes[-1].end
        self.add(LIST, code, a, b, new, reason)
        for n in nodes:
            n.done = True
        return Node("expr", render(nodes), a, b, typ=typ, src=list(nodes), **kw)

    def keep(self, nodes, typ=None, **kw):
        return Node("expr", render(nodes), nodes[0].off, nodes[-1].end, typ=typ, src=list(nodes), **kw)

    # -- types
    def typ(self, items):
        n = one(items)
        if n is None:
            s = sig(items)
            if s and const_items(items) is not None:
                return "num"
            if s and any(x.kind == "op" and x.text in "*/" for x in s) and \
                    not any(x.kind == "name" and x.up in KEYWORDS for x in s):
                return "num"
            return None
        if n.kind == "str":
            return "str"
        if n.kind == "num":
            return "int" if n.text.isdigit() else "num"
        if n.kind == "expr":
            return n.typ
        if n.kind == "name":
            return self.columns.get(n.parts[-1].strip('"')) if n.up not in RESERVED_WORDS else None
        if n.kind == "grp" and not has_query(n.items):
            return self.typ(n.items)
        if n.kind == "case":
            res, s = set(), n.items
            depth_words = [(k, x.up) for k, x in enumerate(s) if x.kind == "name" and x.up in
                           ("CASE", "WHEN", "THEN", "ELSE", "END")]
            for (a, w), (b, _) in zip(depth_words, depth_words[1:]):
                if w in ("THEN", "ELSE") and not is_null(s[a + 1:b]):
                    res.add(self.typ(s[a + 1:b]))
            if len(res) == 1:
                return res.pop()
        return None

    @staticmethod
    def nonnull(items):
        n = one(items)
        if n is None:
            return False
        return n.kind == "num" or (n.kind == "str" and n.text != "''") or (n.kind == "expr" and n.nonnull)

    # -- main entry
    def run(self):
        toks = self.unit.toks
        for t in toks:
            if t.kind == "bcom":
                self.comment(t)
            elif t.kind == "lcom" and t.text.startswith("--+"):
                self.hint(t)
            elif t.kind == "bad":
                self.add(LIST, "UNREADABLE", t.off, t.end, "", "This character is not part of SQL.")
            elif t.kind == "op" and t.text in "&%|:" and t.text != "||":
                self.add(LIST, "VARIABLE", t.off, t.end, "",
                         "A substitution variable or an unknown sign. Put the real value in first.")
            elif t.kind in ("str", "qstr") and self.define and SUBST.search(t.text):
                self.add(LIST, "VARIABLE", t.off, t.end, "", "SQL*Plus asks for a value here (&name). DB2 would read it as plain text. "
                         "Put the real value in first. If & is part of the text, put SET DEFINE OFF at the start of the file.")
        s = [t for t in toks if t.kind == "id"]
        w = [t.text.upper() for t in s[:8]]
        first = w[0] if w else ""
        try:
            tree = build_tree(toks)
        except BadTree as x:
            self.add(LIST, "UNREADABLE", self.unit.start, self.unit.body_end, "", "Not understood: %s." % x)
            self.flat()
            return None
        self.tree = tree
        kind = first
        if first == "CREATE":
            r = [x for x in w[1:] if x not in ("OR", "REPLACE")]
            kind = "VIEW" if r and r[0] == "VIEW" else "DDL"
        elif first in ("ALTER", "DROP", "TRUNCATE", "COMMENT", "GRANT", "REVOKE", "RENAME"):
            kind = "DDL"
        if kind == "DDL":
            self.head("DDL", "This tool covers queries, views, INSERT, UPDATE and DELETE. "
                             "Definitions need a DDL conversion (types, options, storage).")
            self.flat()
            return None
        if first == "MERGE":
            self.head("MERGE", "ORACLE allows WHERE and DELETE inside the UPDATE part of MERGE. DB2 writes these "
                               "as conditions on WHEN MATCHED. Convert by hand and compare the rows.")
            self.flat()
            return None
        if kind not in ("SELECT", "WITH", "INSERT", "UPDATE", "DELETE", "VIEW", "COMMIT", "ROLLBACK"):
            self.head("STATEMENT", "The tool does not know this kind of statement, so a person must check it.")
            self.flat()
            return None
        if first == "ROLLBACK" and "TO" in w:
            self.head("STATEMENT", "Savepoints have other options on DB2.")
        self.kind = kind
        self.second_statement(sig(tree))
        self.forget_aliases(tree)
        self.prepare(tree)
        tree = self.process(tree, top=True)
        tree = self.statement(tree)
        self.leftovers(tree)
        return render(tree).replace(OUTER, "(+)")

    def second_statement(self, s):
        for k, n in enumerate(s):
            before = s[k - 1].up if k else ""
            if k and n.up in STARTERS and before not in ("FOR", "AS", ".") and not (n.up in ("MERGE", "TRUNCATE") and before != ")" and
                                                                                   (k + 1 == len(s) or s[k + 1].kind == "op")) \
                    or k and n.up == "SELECT" and self.kind in ("UPDATE", "DELETE", "COMMIT", "ROLLBACK") \
                    or k and n.up == "SELECT" and self.kind == "INSERT" and any(x.up == "VALUES" for x in s[:k]):
                self.add(LIST, "TWO-STATEMENTS", n.off, n.end, "", R["two"])
                n.done = True
                return

    def forget_aliases(self, tree):
        """A new name such as TO_CHAR(d, 'YYYY') qty hides the column qty, so its type is no longer certain."""
        names = set()

        def look(items):
            s = sig(items)
            for k, n in enumerate(s):
                if n.kind in ("grp", "case"):
                    look(n.items)
                if n.kind == "name" and len(n.parts) == 1 and k and n.parts[0].strip('"') in self.columns:
                    b = s[k - 1]
                    m = b
                    if b.up == "AS" and k > 1:
                        m = s[k - 2]
                    elif not (b.kind in ("grp", "case", "str", "num", "qstr", "bind") or b.kind == "name" and b.up not in KEYWORDS):
                        continue
                    if not (m.kind == "name" and m.parts[-1] == n.parts[0] and (k < 3 or s[k - 2].text in (",", "") or s[k - 2].up)):
                        names.add(n.parts[0].strip('"'))
        look(tree)
        if names:
            self.columns = {k: v for k, v in self.columns.items() if k not in names}

    def head(self, code, reason):
        s = sig(self.unit.toks)
        self.add(LIST, code, s[0].off, s[min(len(s), 6) - 1].end, "", reason)

    def flat(self):
        """Statements that are not converted: only mark the known patterns."""
        toks = sig(self.unit.toks)
        for i, t in enumerate(toks):
            u = t.text.upper()
            if t.kind == "id" and u in WATCH_FLAT:
                code, why = WATCH_FLAT[u]
                if u in ("NEXTVAL", "CURRVAL") or i == 0 or toks[i - 1].text != ".":
                    if not (u == "MERGE" and i == 0):
                        self.add(LIST, code, t.off, t.end, "", why)
            elif t.kind == "str" and t.text == "''":
                self.add(LIST, "EMPTY-TEXT", t.off, t.end, "", R["empty"])
            elif t.text == "||":
                self.add(LIST, "CONCAT", t.off, t.end, "", R["nullcat"])
            elif t.text == "+" and 0 < i < len(toks) - 1 and toks[i - 1].text == "(" and toks[i + 1].text == ")":
                self.add(LIST, "OUTER-JOIN", toks[i - 1].off, toks[i + 1].end, "", "Use LEFT OUTER JOIN ... ON.")

    def comment(self, t):
        if t.text.startswith("/*+"):
            self.hint(t)
        elif "/*" in t.text[2:]:
            new = "/*" + t.text[2:-2].replace("/*", "/ *") + "*/"
            self.add(CONV, "COMMENT", t.off, t.end, new, "DB2 counts /* inside a comment as a second comment.")
            t.text = new

    def hint(self, t):
        body = t.text[3:-2] if t.kind == "bcom" else t.text[3:]
        if re.search(r"IGNORE_ROW_ON_DUPKEY|CHANGE_DUPKEY|RETRY_ON_ROW", body, re.I):
            self.add(LIST, "HINT", t.off, t.end, "", "This hint changes the result, not only the speed.")
            return
        new = "/* ORACLE hint, no effect on DB2: " + body.strip().replace("/*", "/ *").replace("*/", "* /") + " */"
        self.add(CONV, "HINT", t.off, t.end, new,
                 "Hints change the speed, not the rows. DB2 reads this one as a comment. Check the speed.")
        t.text, t.kind = new, "bcom"

    # -- before the expressions: positions where '' and sequences are safe
    def prepare(self, tree):
        s = sig(tree)
        ups = [n.up for n in s]
        seqs = [n for n in walk(tree) if n.kind == "name" and len(n.parts) > 1 and n.parts[-1] in ("NEXTVAL", "CURRVAL")]
        both = {n.parts[-1] for n in seqs} == {"NEXTVAL", "CURRVAL"}

        def ok(nodes):
            for n in nodes:
                if n.kind == "name" and not both:
                    n.seqok = True
        if self.kind == "INSERT" and "VALUES" in ups:
            v = ups.index("VALUES")
            for g in s[v + 1:]:
                if g.kind == "grp":
                    ok(g.items)
                    for a in split_args(g.items):
                        self.empty_to_null(one(a))
        if self.kind == "UPDATE" and "SET" in ups:
            a = ups.index("SET")
            b = ups.index("WHERE") if "WHERE" in ups else len(s)
            ok(s[a:b])
            for k in range(a + 1, b):
                if s[k].text == "=" and k + 1 < b and (k + 2 >= b or s[k + 2].text == ","):
                    self.empty_to_null(s[k + 1])
                if s[k].kind == "name" and len(s[k].parts) > 1 and k + 1 < len(s) and s[k + 1].text == "=" \
                        and (s[k - 1].up == "SET" or s[k - 1].text == ","):
                    self.add(LIST, "SYNTAX", s[k].off, s[k].end, s[k].parts[-1],
                             "Write the column after SET without the table name.")
        if "SELECT" in ups and self.kind in ("SELECT", "INSERT") and "FROM" in ups and \
                not set(ups) & {"DISTINCT", "UNIQUE", "GROUP", "ORDER", "UNION", "MINUS", "INTERSECT", "EXCEPT"}:
            ok(s[ups.index("SELECT"):ups.index("FROM")])

    def empty_to_null(self, n):
        if n is not None and n.kind == "str" and n.text == "''":
            self.add(CONV, "EMPTY-TEXT", n.off, n.end, "NULL", "ORACLE stores '' as NULL, so NULL keeps the same data.")
            n.kind, n.up, n.parts, n.text, n.done = "name", "NULL", ["NULL"], "NULL", True

    # -- expressions
    def process(self, items, top=False):
        for n in items:
            if n.kind in ("grp", "case"):
                if n.kind == "grp" and const_items(n.items) is not None:
                    n.constdiv = any(x.text == "/" for x in walk(n.items))
                    continue
                n.items = self.process(n.items)
        self.words(items)
        items = self.literals(items)
        items = self.functions(items)
        items = self.chains(items)
        self.tests(items)
        for n in items:
            if n.kind == "grp" and n.constdiv and not n.done:
                self.division([n])
        if not top and any(n.kind == "name" and n.up in ("SELECT", "WITH") for n in items):
            if sig(items)[0].up == "WITH":
                w = sig(items)[0]
                self.add(LIST, "SYNTAX", w.off, w.end, "", "DB2 allows WITH only at the start of the statement. Move it there.")
            items = self.query(items)
        return items

    def tests(self, items):
        """Comparisons: dates or numbers against text, blanks at the end, and words that do not belong there."""
        s = sig(items)
        inside, empty, assign = False, Node("", "", 0, 0), False

        def text(n):
            return n.kind == "str" or n.kind == "expr" and n.typ == "str"

        def pair(a, b, equal):
            for x, y in ((a, b), (b, a)):
                if fam(self.typ([x])) == "date" and (text(y) or y.kind == "num") and not y.done:
                    y.done = True
                    self.add(LIST, "DATE-TEXT", y.off, y.end, "", "A date is compared with text or a number. ORACLE converts it with the format "
                             "of the session, DB2 only from its own forms. Use a real date value.")
                if equal and x.kind == "str" and re.search(r"[^' ] +'$", x.text) and not x.done:
                    x.done = True
                    self.add(LIST, "BLANKS", x.off, x.end, "", "The text ends with a blank. DB2 ignores it in a comparison, ORACLE does not.")
        for k, n in enumerate(s):
            a = s[k - 1] if k else empty
            b = s[k + 1] if k + 1 < len(s) else empty
            assign = n.up == "SET" or assign and n.up != "WHERE"
            left = s[k - 2] if a.up == "NOT" and k > 1 else a
            if n.up in ("WHERE", "ON", "HAVING", "WHEN") and b.up != "OVERFLOW":
                inside = True
            elif n.up in ("AND", "OR"):
                continue
            elif n.kind == "name" and n.up in RESERVED_WORDS | {"FETCH", "OFFSET", "SEARCH"} - \
                    {"NOT", "IN", "IS", "NULL", "LIKE", "BETWEEN", "EXISTS", "ANY", "SOME", "ALL", "ESCAPE"}:
                inside = False
            elif inside and k and self.is_prim(n) and self.is_prim(a) and not (a.done or n.done) and a.kind != "str":
                self.add(LIST, "SYNTAX", a.off, n.end, "", "Two values stand next to each other without an operator. The tool cannot read this part. "
                         "Perhaps a ; is missing before it.")
                n.done = True
            if n.up == "IS" and b.kind == "name" and (s[k + 2] if b.up == "NOT" and k + 2 < len(s) else b).up != "NULL":
                self.add(LIST, "SYNTAX", n.off, b.end, "", "A test that is not IS NULL or IS NOT NULL. Check the DB2 form.")
            if a.kind == "bind" and n.up == "IS":
                self.add(LIST, "BIND", a.off, b.end or n.end, "", R["bind"])
            if n.kind == "op" and n.text in COMPARE and k:
                pair(a, b, not assign)
            elif n.up == "WHEN" and k + 2 < len(s) and s[k + 2].up == "THEN":
                pair(empty, b, True)
            elif n.up == "LIKE":
                if fam(self.typ([left])) in ("date", "num"):
                    self.add(LIST, "TEXT-FUNCTION", left.off, b.end or n.end, "", "LIKE on a date or number. The text form differs.")
            elif n.up == "BETWEEN" and k:
                for y in s[k + 1:k + 4:2]:
                    pair(left, y, False)
            elif n.up == "IN" and k and b.kind == "grp" and not has_query(b.items):
                for y in split_args(b.items):
                    if one(y) is not None:
                        pair(left, one(y), True)

    def words(self, items):
        s = sig(items)

        def nxt(k, d=1):
            return s[k + d] if 0 <= k + d < len(s) else Node("", "", 0, 0)
        for k, n in enumerate(s):
            if n.kind == "op":
                if n.text == "@":
                    self.add(LIST, "SYNTAX", n.off, nxt(k).end or n.end, "",
                             "A database link. DB2 uses a nickname from federation, or the data must be moved.")
                elif n.text == "^=":
                    self.add(CONV, "OPERATOR", n.off, n.end, "<>", "Standard sign for 'not equal'.")
                    n.text = "<>"
                elif n.text in ("**", ":=", "=>", ".."):
                    self.add(LIST, "OPERATOR", n.off, n.end, "", "Not a DB2 SQL operator in this place.")
                continue
            if n.kind == "num" and n.text[-1] in "fFdD":
                self.add(LIST, "FUNCTION", n.off, n.end, "", "A floating point number. Check its type on DB2.")
            if n.kind != "name" or not n.up:
                continue
            u, a, b = n.up, nxt(k), nxt(k, -1)
            code = why = None
            end = n.end
            if u == "CONNECT" and a.up == "BY":
                code, why, end = "CONNECT-BY", R["connect"], a.end
            elif u == "START" and a.up == "WITH" or u in ("PRIOR", "CONNECT_BY_ROOT", "CONNECT_BY_ISLEAF", "CONNECT_BY_ISCYCLE"):
                code, why = "CONNECT-BY", R["connect"]
            elif u in ("SYSTIMESTAMP", "LOCALTIMESTAMP", "CURRENT_TIMESTAMP"):
                code, why = "CURRENT-TIME", "Time zone and precision differ. Decide: CURRENT TIMESTAMP(6) or CURRENT TIMESTAMP(0)."
            elif u == "CURRENT_DATE":
                code, why = "CURRENT-TIME", "On ORACLE it also holds the time, in the time zone of the session. On DB2 it is only a date."
            elif u in ("USER", "UID", "SESSIONTIMEZONE", "DBTIMEZONE"):
                code, why = "SESSION", "The database user is often another one on DB2. Check what the statement needs."
            elif u in ("ROWID", "ORA_ROWSCN"):
                code, why = "SYNTAX", "A physical address of ORACLE. Use the primary key."
            elif u in ("PIVOT", "UNPIVOT") and (a.kind == "grp" or a.up in ("XML", "INCLUDE", "EXCLUDE")):
                code, why = "SYNTAX", "DB2 has no PIVOT clause. Use CASE with GROUP BY."
            elif u == "FOR" and a.up == "UPDATE":
                code, why, end = "SYNTAX", "Locking differs. DB2 has no NOWAIT here; it uses isolation levels and a lock time-out.", a.end
            elif u in ("NATURAL", "USING") and (b.kind and u == "NATURAL" or a.kind == "grp"):
                code, why = "SYNTAX", "Write the join condition with ON, and check which columns it means."
            elif u == "KEEP" and a.kind == "grp" or u in ("IGNORE", "RESPECT") and a.up == "NULLS":
                code, why = "SYNTAX", "ORACLE form of an analytic function. Rewrite it with ROW_NUMBER, or check the DB2 form."
            elif u == "APPLY" and b.up in ("CROSS", "OUTER") or u == "LATERAL":
                code, why = "SYNTAX", "Check the DB2 form with TABLE or LATERAL."
            elif u == "TIES" and b.up == "WITH" or u == "PERCENT" and b.kind == "num":
                code, why = "SYNTAX", "This form of FETCH FIRST is not available in the same way on DB2."
            elif u == "RETURNING" or u == "LOG" and a.up == "ERRORS":
                code, why = "SYNTAX", "DB2 uses SELECT ... FROM FINAL TABLE (...)."
            elif u in ("SAMPLE", "PARTITION", "SUBPARTITION") and a.kind == "grp" and b.up not in ("OVER", "") and b.kind == "name":
                code, why = "SYNTAX", "Reads a sample or one partition. DB2 has another way."
            elif u == "OF" and b.up == "AS" or u == "VERSIONS" and a.up == "BETWEEN":
                code, why = "SYNTAX", "Reads old data (flashback). DB2 needs temporal tables."
            elif u in ("SEARCH", "CYCLE") and a.up in ("DEPTH", "BREADTH") or u == "CYCLE" and b.kind == "grp":
                code, why = "RECURSIVE", "DB2 has no such clause. Add a level or path column."
            elif u == "READ" and a.up == "ONLY":
                code, why = "SYNTAX", "DB2 has no WITH READ ONLY for views. Use GRANT to control changes."
            elif u == "IN" and b.kind == "grp" and a.kind == "grp" and sig(a.items)[:1] and sig(a.items)[0].kind == "grp":
                code, why = "SYNTAX", "A list of value pairs. Check that DB2 accepts it, or join to VALUES."
            elif u == "MODEL" and a.up in ("DIMENSION", "PARTITION", "RETURN", "MAIN", "RULES", "IGNORE", "KEEP"):
                code, why = "SYNTAX", "DB2 has no MODEL clause."
            elif u in ("ANY", "SOME", "ALL") and a.kind == "grp" and b.kind == "op" and not has_query(a.items):
                code, why = "SYNTAX", "DB2 accepts only a query here. Use IN or several conditions."
            elif u == "ALL" and k and b.up == "MINUS":
                code, why = "SET-OPERATOR", "MINUS ALL: check EXCEPT ALL."
            elif u == "TABLE" and a.kind == "grp" and b.up != "INTO":
                code, why = "SYNTAX", "Rows from a collection or a table function. DB2 has other rules for TABLE(...)."
            elif u == "COLLATE" and k:
                code, why = "SYNTAX", "Another sort or comparison rule for this text. DB2 uses COLLATION_KEY or UPPER."
            elif u == "INTO" and self.kind != "INSERT" and b.kind:
                code, why = "SYNTAX", "SELECT INTO belongs to a program or procedure."
            elif u == "RANGE" and any(x.kind in ("num", "bind") for x in s[k + 1:]):
                code, why = "SYNTAX", "A RANGE window with a distance. On a date, ORACLE counts days. Check the DB2 form."
            elif u == "UNIQUE" and (b.up == "SELECT" or k == 0):
                self.add(CONV, "SYNTAX", n.off, n.end, "DISTINCT", "Same meaning, standard word.")
                n.text, n.up, n.parts = "DISTINCT", "DISTINCT", ["DISTINCT"]
            elif u == "INSERT" and a.up in ("ALL", "FIRST"):
                code, why = "SYNTAX", "INSERT into several tables. Write one INSERT for each table."
            if code:
                self.add(LIST, code, n.off, end, "", why)
                n.done = True

    def literals(self, items):
        out, i = [], 0
        while i < len(items):
            n = items[i]
            if n.kind == "qstr":
                pre = 1 if n.text[0] in "nN" else 0
                val = n.text[pre + 3:-2].replace("'", "''")
                if pre:
                    out.append(self.lst("Q-QUOTE", [n], "National character text. Check the column type on DB2.", typ="str"))
                elif not val:
                    out.append(self.lst("EMPTY-TEXT", [n], R["empty"], typ="str"))
                else:
                    out.append(self.conv("Q-QUOTE", [n], "'" + val + "'", "DB2 has no q'...' form. The text is the same.",
                                         typ="str", nonnull=True))
                i += 1
                continue
            if n.kind == "str" and n.text[0] != "'":
                out.append(self.lst("Q-QUOTE", [n], "National character text. Check the column type on DB2.", typ="str"))
                i += 1
                continue
            if n.kind == "name":
                j = i + 1
                while j < len(items) and items[j].kind in ("ws", "bcom", "lcom"):
                    j += 1
                nx = items[j] if j < len(items) else None
                if n.up in ("DATE", "TIMESTAMP") and nx is not None and nx.kind == "str":
                    v, nodes = nx.text[1:-1], items[i:j + 1]
                    nx.done = True
                    good = re.fullmatch(r"\d{4}-\d\d-\d\d" if n.up == "DATE" else
                                        r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d(\.\d{1,6})?", v)
                    if good:
                        out.append(self.conv("DATE-LITERAL", nodes, "%s('%s')" % (n.up, v),
                                             "The function form works on every DB2 release.",
                                             typ="day" if n.up == "DATE" else "ts", nonnull=True))
                    else:
                        out.append(self.lst("DATE-LITERAL", nodes, "Not in the form YYYY-MM-DD, or it holds a time zone.", typ="ts"))
                    i = j + 1
                    continue
                if n.up == "INTERVAL" and nx is not None and nx.kind == "str":
                    k = j + 1
                    while k < len(items) and items[k].kind in ("ws", "bcom", "lcom"):
                        k += 1
                    unit = items[k].up if k < len(items) else ""
                    m = k + 1
                    while m < len(items) and items[m].kind == "ws":
                        m += 1
                    more = m < len(items) and (items[m].up == "TO" or items[m].kind == "grp")
                    v = nx.text[1:-1].strip()
                    if unit in ("DAY", "HOUR", "MINUTE", "SECOND") and v.isdigit() and not more:
                        nd = self.keep(items[i:k + 1], typ="ival")
                        nd.unit, nd.value = unit, int(v)
                        out.append(nd)
                        i = k + 1
                        continue
                    out.append(self.lst("INTERVAL", items[i:j + 1],
                                        "Use a DB2 duration such as + 1 MONTH. For months and years the last days "
                                        "of a month behave differently: ORACLE can give an error."))
                    i = j + 1
                    continue
                if n.up == "SYSDATE":
                    out.append(self.conv("SYSDATE", [n], "CURRENT TIMESTAMP(0)", R["sysdate"], typ="ts", nonnull=True))
                    n.done = True
                    i += 1
                    continue
                if len(n.parts) > 1 and n.parts[-1] in ("NEXTVAL", "CURRVAL"):
                    seq = n.text[:n.text.rfind(".")]
                    new = ("NEXT" if n.parts[-1] == "NEXTVAL" else "PREVIOUS") + " VALUE FOR " + seq
                    n.done = True
                    if n.seqok:
                        out.append(self.conv("SEQUENCE", [n], new, "Set the start value of the DB2 sequence above the highest "
                                             "used number. Gaps are normal in both databases.", typ="num"))
                    else:
                        out.append(self.lst("SEQUENCE", [n], "DB2 does not allow a sequence in this place, or the statement "
                                            "uses NEXTVAL and CURRVAL together, which gives another number.", new, typ="num"))
                    i += 1
                    continue
            out.append(n)
            i += 1
        return out

    # -- function calls
    def functions(self, items):
        out, i, L = [], 0, len(items)
        prev = None
        solid = [0] * (L + 1)                # position of the next part that is not a blank or a comment
        solid[L] = L
        for k in range(L - 1, -1, -1):
            solid[k] = solid[k + 1] if items[k].kind in ("ws", "bcom", "lcom") else k

        def skip(j):
            return solid[min(j, L)]
        while i < L:
            n = items[i]
            j = skip(i + 1)
            if not (n.kind == "name" and j < L and items[j].kind == "grp" and
                    (n.up not in KEYWORDS or n.up in ("LEFT", "RIGHT")) and not n.outer):
                out.append(n)
                if n.kind not in ("ws", "bcom", "lcom"):
                    prev = n
                i += 1
                continue
            g = items[j]
            if g.constdiv:
                self.division([g])
            after = skip(j + 1)
            nx = items[after] if after < L else None
            nx2 = skip(after + 1)
            if prev is not None and prev.up in ("INTO", "VIEW", "TABLE", "UPDATE") or \
                    (nx is not None and nx.up == "AS" and nx2 < L and items[nx2].kind == "grp" and has_query(items[nx2].items)):
                out.extend(items[i:j + 1])          # a table or a WITH name with its columns
                prev, i = g, j + 1
                continue
            end = j + 1
            window = False
            while True:                              # WITHIN GROUP (...), OVER (...)
                k = skip(end)
                if k < L and items[k].up == "WITHIN":
                    k = skip(k + 1)
                    if k < L and items[k].up == "GROUP":
                        k = skip(k + 1)
                    else:
                        break
                elif k < L and items[k].up == "OVER":
                    k, window = skip(k + 1), True
                else:
                    break
                if k < L and items[k].kind in ("grp", "name"):
                    end = k + 1
                else:
                    break
            nodes = items[i:end]
            nd = self.function(n, g, nodes, end == j + 1)
            nd.value = "WINDOW" if window else nd.value
            out.append(nd)
            prev, i = nd, end
        return out

    def function(self, n, g, nodes, simple):
        name = ".".join(n.parts)
        args = split_args(g.items)
        A = [rb(a) for a in args]
        T = [self.typ(sig(a)[1:] if len(sig(a)) > 1 and sig(a)[0].up in ("DISTINCT", "UNIQUE", "ALL") else a) for a in args]
        c = len(args)
        n.done = True

        def lst(code, why, new="", typ=None):
            return self.lst(code, nodes, why, new, typ=typ)

        def conv(code, new, why, typ=None, **kw):
            return self.conv(code, nodes, new, why, typ=typ, **kw)
        if any(not sig(a) for a in args):
            return lst("FUNCTION", "An argument is missing.")
        over = any(x.up == "OVER" for x in nodes)
        if name not in ("UPPER", "LOWER", "TO_DATE", "TO_TIMESTAMP", "TO_NUMBER") and any(one(a) is not None and one(a).kind == "bind" for a in args):
            return lst("BIND", R["bind"])
        if name in AGG and not over and any(x.kind == "expr" and x.value == "AGG" for a in args for x in self.shallow_all(a)):
            nd = lst("FUNCTION", "A total of totals, such as MAX(COUNT(*)). DB2 does not allow it. Put the inner one in an inline view.", typ="num")
            nd.value = "AGG"
            return nd
        if name == "LISTAGG" and (over or any(x.up == "OVERFLOW" for a in args for x in a)):
            return lst("FUNCTION", "LISTAGG with OVER or ON OVERFLOW. Check that DB2 accepts it, or use LISTAGG with GROUP BY.", typ="str")
        if name in ("RANK", "DENSE_RANK") and args:
            return lst("FUNCTION", "The rank of a supposed value. DB2 has no such form.", typ="num")
        if simple and name in ("NVL", "NVL2", "DECODE", "TRUNC", "TO_CHAR", "TO_DATE", "ADD_MONTHS", "LAST_DAY",
                               "SUBSTR", "LENGTH", "INSTR", "TRIM", "LTRIM", "RTRIM", "REPLACE", "TRANSLATE",
                               "MOD", "ROUND", "CHR", "EXTRACT", "CONCAT"):
            r = getattr(self, "f_" + name.lower())(args, A, T, c, lst, conv, nodes)
            if r is not None:
                return r
            return lst("FUNCTION", "The arguments are not in the usual form.")
        if name in FN_NUM or name in FN_SAME or name in FN_STR:
            known = {fam(t) for t in T if fam(t)}
            if name in FN_SAME and name not in ("LAG", "LEAD") and len(known) > 1:
                return lst("FUNCTION", "The arguments mix numbers, text or dates. The two databases convert them differently.")
            if name == "LISTAGG" and T and fam(T[0]) in ("num", "date"):
                return lst("FUNCTION", "LISTAGG on numbers or dates: convert them to text with a clear format first.")
            if name in FN_STR and T and fam(T[0]) in ("num", "date"):
                return lst("FUNCTION", "A number or date is used as text. The text form differs.")
            typ = "num" if name in FN_NUM else "str" if name in FN_STR else next((t for t in T if t), None)
            if name == "COUNT" or name.endswith("RANK") or name == "ROW_NUMBER":
                typ = "int"
            nn = name == "COUNT" or name == "COALESCE" and any(self.nonnull(a) for a in args)
            nd = self.keep(nodes, typ=typ, nonnull=nn)
            nd.value = "AGG" if name in AGG else None
            return nd
        if name == "AVG":
            nd = lst("AVERAGE", "On whole numbers, DB2 AVG cuts the decimals. On other numbers the scale can differ.",
                     "AVG(CAST(%s AS DECFLOAT(34)))" % (A[0] if A else ""), "num")
            nd.value = "AGG"
            return nd
        if name in ("STDDEV", "VARIANCE", "MEDIAN") or name.startswith(("STDDEV_", "VAR_")):
            nd = lst("STATISTICS", "STDDEV and VARIANCE use the sample formula on ORACLE and the population formula on DB2. "
                     "Use STDDEV_SAMP or VARIANCE_SAMP, and compare.", typ="num")
            nd.value = "AGG"
            return nd
        if name == "CAST":
            return lst("CAST", "Check the target type. CAST AS DATE keeps the time on ORACLE and drops it on DB2. "
                               "VARCHAR2 and NUMBER do not exist without the compatibility mode.")
        if name in ("TO_NUMBER", "TO_BINARY_DOUBLE", "TO_BINARY_FLOAT"):
            return lst("TO_NUMBER", "Blanks, signs and decimal marks are read differently. DB2 gives a DECFLOAT.", typ="num")
        if name == "TO_TIMESTAMP":
            return lst("TO_DATE", "Check the format and the fraction of a second.", "TIMESTAMP_FORMAT(%s)" % ", ".join(A), "ts")
        if name in ("SYS_CONTEXT", "USERENV", "SYS_GUID"):
            return lst("SESSION", "A value of the ORACLE session or server. DB2 has other special registers and functions.")
        if name == "SYS_CONNECT_BY_PATH":
            return lst("CONNECT-BY", R["connect"], typ="str")
        if name == "MONTHS_BETWEEN":
            return lst("FUNCTION", "DB2 has it too, but the number of decimals differs. Compare, or round both.", typ="num")
        if name == "NEXT_DAY":
            return lst("FUNCTION", "The name of the day depends on the language of the session.", typ="ts")
        if name in ("LPAD", "RPAD"):
            return lst("TEXT-FUNCTION", "DB2 counts bytes here, so accents can change the length. Safe for plain letters and digits.", typ="str")
        if name.startswith("REGEXP_"):
            return lst("TEXT-FUNCTION", "DB2 has regular expressions, but some patterns and options differ. Test each pattern.")
        if name in ("TABLE", "XMLTABLE", "XMLTYPE", "EXTRACTVALUE") or name.startswith(("XML", "JSON_", "DBMS_", "UTL_")):
            return lst("FUNCTION", "An ORACLE package or XML/JSON function. Rewrite it by hand.")
        return lst("FUNCTION", "Not in the list of functions that this tool has checked. It can be your own function, "
                               "or one with another result on DB2.")

    def f_nvl(self, args, A, T, c, lst, conv, nodes):
        if c != 2:
            return None
        n = one(args[1])
        if n is not None and n.kind == "str" and n.text == "''":
            n.done = True
            return lst("NVL", "On ORACLE '' is NULL, so this NVL does nothing. On DB2 it would return empty text.", A[0], T[0])
        a, b = fam(T[0]), fam(T[1])
        if a and b and a != b:
            return lst("NVL", "The two arguments have different types. ORACLE converts the second one.")
        t = T[0] or T[1]
        if T[0] and T[1] and T[0] != T[1]:
            t = {"num": "num", "date": "ts"}.get(a, t)
        elif not T[0] and T[1] == "int":
            t = "num"
        elif not T[0] and T[1] == "day":
            t = "ts"
        why = "Same result."
        if not T[0] and b:
            why = "Same result if the first argument is %s." % {"num": "a number", "str": "text", "date": "a date"}[b]
        return conv("NVL", "COALESCE(%s, %s)" % (A[0], A[1]), why, t, nonnull=self.nonnull(args[1]))

    def f_nvl2(self, args, A, T, c, lst, conv, nodes):
        if c != 3:
            return None
        if is_null(args[1]) or fam(T[1]) and fam(T[2]) and fam(T[1]) != fam(T[2]):
            return lst("NVL2", "The results are NULL or have different types. ORACLE converts them by its own rules.")
        return conv("NVL2", "CASE WHEN %s IS NOT NULL THEN %s ELSE %s END" % (self.par(args[0]), A[1], A[2]),
                    "Same result.", T[1] if T[1] == T[2] else None,
                    nonnull=self.nonnull(args[1]) and self.nonnull(args[2]))

    @staticmethod
    def par(items):
        t = rb(items)
        return t if len(sig(items)) == 1 and (sig(items)[0].kind != "expr" or " " not in t or t.endswith(")")) else "(" + t + ")"

    def f_decode(self, args, A, T, c, lst, conv, nodes):
        if c < 3:
            return None
        x = args[0]
        if has_query(x) or any(n.kind == "bind" and n.text == "?" or n.kind == "name" and n.parts[-1] in ("NEXTVAL",)
                               for a in args for n in walk(a)):
            return lst("DECODE", "The value would be read more than once. Convert by hand.")
        if is_null(x) or one(x) is not None and one(x).kind == "bind":
            return lst("DECODE", "DB2 cannot see the type of the first argument. Use CASE with a CAST.")
        pairs = [(args[k], args[k + 1]) for k in range(1, c - 1, 2)]
        default = args[-1] if c % 2 == 0 else None
        res = [p[1] for p in pairs] + ([default] if default is not None else [])
        rt = [self.typ(r) for r in res if not is_null(r)]
        fams = {fam(t) for t in rt if t}
        if not rt or len(fams) > 1:
            return lst("DECODE", "The results have different types, or are all NULL. ORACLE uses the type of the first result.")
        if is_null(res[0]) and fams != {"str"}:
            return lst("DECODE", "When the first result is NULL, ORACLE returns text, also for numbers and dates. "
                                 "Sorting and comparing can then change.")
        sf = {fam(self.typ(p[0])) for p in pairs if not is_null(p[0])} | {fam(T[0])}
        sf.discard(None)
        if len(sf) > 1:
            return lst("DECODE", "The compared values have different types. ORACLE converts them to the type of the first one.")
        for a in [x] + [p[0] for p in pairs]:
            if one(a) is not None and one(a).kind == "str" and re.search(r"[^' ] +'$", one(a).text):
                return lst("BLANKS", "A compared text ends with a blank. DB2 ignores it in a comparison, ORACLE does not.")
        X, w = self.par(x), []
        for s, r in pairs:
            S = self.par(s)
            if is_null(s):
                cond = "%s IS NULL" % X
            elif self.nonnull(s) or one(s) is not None and one(s).kind == "str":
                cond = "%s = %s" % (X, S)
            else:
                cond = "(%s = %s OR (%s IS NULL AND %s IS NULL))" % (X, S, X, S)
            w.append("WHEN %s THEN %s" % (cond, rb(r)))
        if default is not None:
            w.append("ELSE " + rb(default))
        return conv("DECODE", "CASE %s END" % " ".join(w), "DECODE matches NULL with NULL, so NULL has its own test.",
                    rt[0] if len(set(rt)) == 1 else None,
                    nonnull=default is not None and all(self.nonnull(r) for r in res))

    def f_trunc(self, args, A, T, c, lst, conv, nodes):
        if c == 1:
            if fam(T[0]) == "date":
                if A[0] == "CURRENT TIMESTAMP(0)":
                    return conv("TRUNC-DATE", "CURRENT DATE", R["today"], "day", nonnull=True, trunc="CURRENT DATE")
                return conv("TRUNC-DATE", "DATE(%s)" % A[0], "Removes the time.", "day", trunc=A[0],
                            nonnull=self.nonnull(args[0]))
            if fam(T[0]) == "num":
                return self.keep(nodes, typ="num")
            return self.keep(nodes, trunc=A[0])         # works on DB2 for numbers and for dates
        if c == 2:
            n = one(args[1])
            if n is not None and n.kind == "str":
                n.done = True
                u = TRUNC_UNITS.get(n.text[1:-1].upper())
                if u is None:
                    return lst("TRUNC-DATE", "The start of the week, or this format, differs between the databases.", typ="ts")
                return conv("TRUNC-DATE", "TRUNC_TIMESTAMP(%s, '%s')" % (A[0], u), "Same start of the period.", "ts",
                            nonnull=self.nonnull(args[0]))
            if const_items(args[1]) is not None and fam(T[0]) != "date":
                return self.keep(nodes, typ="num")
        return lst("TRUNC-DATE", "The second argument is not a fixed value.")

    def f_round(self, args, A, T, c, lst, conv, nodes):
        n = one(args[-1]) if c == 2 else None
        if fam(T[0]) == "date" or n is not None and n.kind == "str" or c == 1 and self.looks_date(args[0]):
            if n is not None:
                n.done = True
            return lst("FUNCTION", "ROUND on a date: check the rounding at noon and in the middle of the month.", typ="ts")
        if c == 1 or c == 2 and const_items(args[1]) is not None:
            return self.keep(nodes, typ="num" if c == 2 or fam(T[0]) == "num" else None)
        return None

    def f_mod(self, args, A, T, c, lst, conv, nodes):
        if c == 2 and const_items(args[1]) not in (None, 0):
            return self.keep(nodes, typ="num")
        return lst("FUNCTION", "MOD by zero returns the first number on ORACLE and an error on DB2.", typ="num")

    def f_chr(self, args, A, T, c, lst, conv, nodes):
        v = const_items(args[0]) if c == 1 else None
        if v is not None and v.denominator == 1 and 1 <= v <= 127:
            return self.keep(nodes, typ="str", nonnull=True)
        return lst("TEXT-FUNCTION", "Above 127 the character depends on the code page.", typ="str")

    def mask(self, items):
        n = one(items)
        if n is None or n.kind != "str":
            return None, None
        n.done = True
        m = n.text[1:-1]
        return m, mask_parts(m)

    def f_to_char(self, args, A, T, c, lst, conv, nodes):
        if c == 1:
            if T[0] == "int":
                return conv("TO_CHAR", "VARCHAR(%s)" % A[0], "Same text for whole numbers.", "str", nonnull=self.nonnull(args[0]))
            return lst("TO_CHAR", "Without a format, the text depends on the session and on the DB2 type. "
                                  "VARCHAR(x) is right for whole numbers only: 5 in a DECIMAL(10,2) becomes 5.00.",
                       "VARCHAR(%s)" % A[0], "str")
        if c == 2:
            m, p = self.mask(args[1])
            if p and fam(T[0]) in (None, "date") and any(x[0].isalpha() for x in p):
                if one(args[0]) is not None and one(args[0]).kind == "str":
                    return lst("TO_CHAR", "Text goes in, not a date. ORACLE converts it with the session format.", typ="str")
                return conv("TO_CHAR", "VARCHAR_FORMAT(%s, '%s')" % (A[0], m.upper()), "Only number parts in the format, so the text is the same.",
                            "str", nonnull=self.nonnull(args[0]))
            return lst("TO_CHAR", "This format is not on the safe list. Names of days and months depend on the language, FM removes "
                                  "zeros and blanks, and number formats add a blank for the sign.",
                       "VARCHAR_FORMAT(%s, %s)" % (A[0], A[1]), "str")
        return lst("TO_CHAR", "Language settings in the third argument. Check the DB2 form.", typ="str")

    def f_to_date(self, args, A, T, c, lst, conv, nodes):
        src = one(args[0])
        if src is not None and src.kind == "str":
            src.done = True
        if c == 2:
            m, p = self.mask(args[1])
            new = "TIMESTAMP_FORMAT(%s, %s)" % (A[0], A[1].upper())
            if p and src is not None and src.kind == "str" and all(x in MASK_RX or not x[0].isalnum() for x in p) \
                    and {"YYYY", "MM", "DD"} <= set(p) and len(p) == len({x for x in p if x in MASK_RX}) + \
                    sum(1 for x in p if x not in MASK_RX):
                x = re.fullmatch("".join(MASK_RX.get(q, re.escape(q)) for q in p), src.text[1:-1])
                try:
                    d = {k: int(v) for k, v in x.groupdict().items()} if x else None
                    if d:
                        datetime.datetime(d["Y"], d["M"], d["D"], d.get("H", 0), d.get("I", 0), d.get("S", 0))
                except ValueError:
                    d = None
                if d:
                    whole = not (d.get("H") or d.get("I") or d.get("S"))
                    nd = conv("TO_DATE", new, "Full date that fits its format.", "ts", nonnull=True)
                    nd.trunc = "TIMESTAMP_FORMAT(%s, %s)" % (A[0], A[1].upper()) if whole else None
                    return nd
            return lst("TO_DATE", "The tool converts only a fixed full date that fits a format of numbers. Here the value or the "
                                  "format is open: two-digit years, names of months, missing parts or a variable. Test it.", new, "ts")
        return lst("TO_DATE", "Without a format, ORACLE uses the setting of the session.", typ="ts")

    def f_add_months(self, args, A, T, c, lst, conv, nodes):
        v = const_items(args[1]) if c == 2 else None
        if v is not None and v.denominator == 1 and fam(T[0]) != "str" and one(args[0]) is not None:
            return self.keep(nodes, typ=T[0] or "ts", nonnull=self.nonnull(args[0]))
        return lst("FUNCTION", "DB2 has ADD_MONTHS, but only a fixed whole number of months is safe to keep.", typ="ts")

    def f_last_day(self, args, A, T, c, lst, conv, nodes):
        return self.keep(nodes, typ=T[0] or "ts", nonnull=self.nonnull(args[0])) if c == 1 and fam(T[0]) != "str" else None

    def f_extract(self, args, A, T, c, lst, conv, nodes):
        s = sig(args[0])
        if c == 1 and len(s) > 2 and s[1].up == "FROM" and s[0].up in ("YEAR", "MONTH", "DAY"):
            return self.keep(nodes, typ="num")
        return lst("FUNCTION", "Check the fraction of seconds and the time zone.", typ="num")

    def notext(self, T, lst):
        if fam(T[0]) in ("num", "date"):
            return lst("TEXT-FUNCTION", "A number or date is used as text. The text form differs.", typ="str")

    def f_substr(self, args, A, T, c, lst, conv, nodes):
        bad = self.notext(T, lst)
        if bad is not None:
            return bad
        p = const_items(args[1]) if c > 1 else None
        q = const_items(args[2]) if c == 3 else Fraction(1)
        if c in (2, 3) and p is not None and q is not None and p.denominator == q.denominator == 1 and p >= 1 and q >= 1 \
                and not has_query(args[0]) and not any(n.kind == "bind" for n in walk(args[0])):
            cut = "SUBSTRING(%s, %d, %sCODEUNITS32)" % (A[0], p, "%d, " % q if c == 3 else "")
            return conv("TEXT-FUNCTION", "CASE WHEN CHARACTER_LENGTH(%s, CODEUNITS32) >= %d THEN %s END" % (A[0], p, cut),
                        "DB2 SUBSTR counts bytes, can add blanks and gives an error after the end of the text. "
                        "This form counts characters and returns NULL after the end, as ORACLE does. The first argument must be text.", "str")
        return lst("TEXT-FUNCTION", "The start or length is negative, zero or not fixed. DB2 SUBSTR counts bytes and gives an error "
                                    "outside the text. For the last n characters use RIGHT.", typ="str")

    def f_length(self, args, A, T, c, lst, conv, nodes):
        if c != 1:
            return None
        return self.notext(T, lst) or conv("TEXT-FUNCTION", "CHARACTER_LENGTH(%s, CODEUNITS32)" % A[0],
                                           "DB2 LENGTH counts bytes. This form counts characters. The argument must be text.", "int")

    def f_instr(self, args, A, T, c, lst, conv, nodes):
        if c == 2 and self.nonnull(args[1]) and one(args[1]).kind == "str":
            return self.notext(T, lst) or conv("TEXT-FUNCTION", "POSITION(%s, %s, CODEUNITS32)" % (A[1], A[0]),
                                               "Counts characters, not bytes. The order of the arguments changes.", "int")
        return lst("TEXT-FUNCTION", "Start, occurrence or search text is not fixed. Check LOCATE_IN_STRING with CODEUNITS32.", typ="int")

    def f_trim(self, args, A, T, c, lst, conv, nodes, fn="TRIM"):
        if c != 1 or any(n.up == "FROM" for n in sig(args[0])):
            return lst("TEXT-FUNCTION", "Removes other characters than blanks. Check the DB2 form, and an empty result.", typ="str")
        return self.notext(T, lst) or conv("TEXT-FUNCTION", "NULLIF(%s(%s), '')" % (fn, A[0]),
                                           "When only blanks were there, ORACLE gives NULL and DB2 empty text.", "str")

    def f_ltrim(self, *a):
        return self.f_trim(*a, fn="LTRIM")

    def f_rtrim(self, *a):
        return self.f_trim(*a, fn="RTRIM")

    def f_replace(self, args, A, T, c, lst, conv, nodes):
        b = one(args[1]) if c > 1 else None
        d = one(args[2]) if c > 2 else None
        if c == 3 and d is not None and d.kind == "str" and d.text == "''":
            d.done = True
        bad = self.notext(T, lst)
        if bad is not None:
            return bad
        if c == 3 and self.nonnull(args[1]) and self.nonnull(args[2]) and b.kind == d.kind == "str":
            return self.keep(nodes, typ="str", nonnull=self.nonnull(args[0]))
        return lst("TEXT-FUNCTION", "The result can become empty: NULL on ORACLE, empty text on DB2. "
                                    "With a NULL search text, DB2 returns NULL.", typ="str")

    def f_translate(self, args, A, T, c, lst, conv, nodes):
        if c == 3:
            x, y = one(args[1]), one(args[2])
            if x is not None and y is not None and x.kind == y.kind == "str":
                a, b = x.text[1:-1], y.text[1:-1]
                if len(a) == len(b) > 0 and (a + b).isascii() and "'" not in a + b and len(set(a)) == len(a) \
                        and fam(T[0]) in (None, "str"):
                    return conv("TEXT-FUNCTION", "TRANSLATE(%s, %s, %s)" % (A[0], A[2], A[1]),
                                "DB2 wants the new characters first. The old order runs without an error and gives wrong text.",
                                "str", nonnull=self.nonnull(args[0]))
        for a in args:
            if one(a) is not None and one(a).text == "''":
                one(a).done = True
        return lst("TEXT-FUNCTION", "DB2 wants the new characters before the old ones, and fills missing ones with a blank. "
                                    "ORACLE removes them.", typ="str")

    def f_concat(self, args, A, T, c, lst, conv, nodes):
        return self.concat([x for a in args for x in [Node("grp", "", a[0].off, a[-1].end, items=a) if one(a) is None else one(a)]],
                           nodes)

    # -- chains of + - * / ||
    def is_prim(self, n):
        return n.kind in ("str", "num", "bind", "expr", "grp", "case") or n.kind == "name" and n.up not in RESERVED_WORDS

    def looks_date(self, items):
        n = one(items)
        return n is not None and n.kind == "name" and self.typ([n]) is None and bool(DATE_NAME.search(n.parts[-1].strip('"')))

    def chains(self, items):
        s = [k for k, n in enumerate(items) if n.kind not in ("ws", "bcom", "lcom")]
        out, copied, p = [], 0, 0
        while p < len(s):
            n = items[s[p]]
            start = p
            while p < len(s) and items[s[p]].kind == "op" and items[s[p]].text in "+-" and \
                    p + 1 < len(s) and self.is_prim(items[s[p + 1]]):
                p += 1
            if not self.is_prim(items[s[p]]):
                p = max(p, start) + 1
                continue
            q = p + 1
            while q + 1 < len(s) and items[s[q]].kind == "op" and items[s[q]].text in ("+", "-", "*", "/", "||"):
                r = q + 1
                while r < len(s) - 1 and items[s[r]].kind == "op" and items[s[r]].text in "+-":
                    r += 1
                if not self.is_prim(items[s[r]]):
                    break
                q = r + 1
            if q - start > 1:
                idx = s[start:q]
                res, used = self.chain(items, idx, s, start, q)
                if res is not None:
                    a, b = idx[0], s[used - 1] + 1
                    out.extend(items[copied:a])
                    out.append(res)
                    copied, q = b, used
            elif items[s[p]].kind == "expr" and items[s[p]].typ == "ival":
                items[s[p]] = self.lst("INTERVAL", [items[s[p]]], "Use a DB2 duration such as + 1 DAY.")
            p = q
        out.extend(items[copied:])
        return out

    def chain(self, items, idx, s, start, stop):
        """Returns (new node or None, index in s where the replaced part ends)."""
        nodes = [items[k] for k in idx]
        full = items[idx[0]:idx[-1] + 1]
        ops = {n.text for n in nodes if n.kind == "op"}
        if "||" in ops:
            if ops != {"||"}:
                return self.lst("CONCAT", full, "|| together with + - * /: the order of calculation differs. Add brackets.", typ="str"), stop
            return self.concat([n for n in nodes if n.kind != "op"], full), stop
        # split into terms at + and -
        terms, cur, sign, signs = [], [], "+", []
        for n in nodes:
            if n.kind == "op" and n.text in "+-" and cur and cur[-1].kind != "op":
                terms.append(cur)
                signs.append(sign)
                cur, sign = [], n.text
            else:
                cur.append(n)
        terms.append(cur)
        signs.append(sign)
        T = [self.typ(t) if len(t) == 1 else ("num" if all(x.kind == "op" or x.kind != "expr" or fam(x.typ) != "date" for x in t) else None)
             for t in terms]
        for t in terms:                                    # date * 2 and the like
            if len(t) > 1 and any(x.kind != "op" and fam(self.typ([x])) == "date" for x in t):
                return self.lst("DATE-ADD", full, "A calculation with a date that the tool does not know."), stop
        dates = [k for k, t in enumerate(T) if fam(t) == "date"]
        ivals = [k for k, t in enumerate(T) if t == "ival"]
        consts = [const_items(t) for t in terms]
        rest = range(1, len(terms))
        if (dates == [0] or not dates and ivals and 0 not in ivals) and all(consts[k] is not None or T[k] == "ival" for k in rest):
            base = terms[0][0]
            if len(terms[0]) == 1:
                txt, typ, day = rb([base]), T[0] or "ts", T[0] == "day"
                parts, sub = [], False
                for k in rest:
                    if T[k] == "ival":
                        iv = terms[k][0]
                        d = duration(Fraction(iv.value * {"DAY": 86400, "HOUR": 3600, "MINUTE": 60, "SECOND": 1}[iv.unit], 86400))
                    else:
                        d = duration(consts[k])
                    if d is None:
                        parts = None
                        break
                    neg = (d[0] == "-") != (signs[k] == "-")
                    parts.append("%s %s" % ("-" if neg else "+", d[1]))
                    sub = sub or d[2] != "DAY"
                if parts is not None:
                    for t in terms:
                        for x in t:
                            x.done = True
                    # a truncated date can be a DATE on DB2, which takes no hours
                    if sub and (day or any(x.kind == "expr" and x.trunc for x in walk([base]))):
                        txt, typ = "TIMESTAMP(%s)" % txt, "ts"
                    return self.conv("DATE-ADD", full, " ".join([txt] + parts), R["dateadd"], typ=typ,
                                     nonnull=self.nonnull([base])), stop
        if dates or ivals:
            if len(terms) == 2 and signs[1] == "-" and not ivals and len(terms[0]) == len(terms[1]) == 1:
                a, b = terms[0][0], terms[1][0]
                r = self.compare_diff(items, idx, s, start, stop, a, b, T)
                if r:
                    return r
                ta, tb = self.day_text(a, T[0]), self.day_text(b, T[1])
                if ta and tb:
                    return self.conv("DATE-DIFF", full, "(DAYS(%s) - DAYS(%s))" % (ta, tb),
                                     "Whole days on both sides, so DAYS gives the same number.", typ="int"), stop
                if fam(T[1]) == "date" or fam(T[1]) is None:
                    A, B = rb([a]), rb([b])
                    return self.lst("DATE-DIFF", full, R["datediff"] + " The draft gives days with decimals; round it if you need whole days.",
                                    "(DAYS({0}) - DAYS({1}) + (MIDNIGHT_SECONDS({0}) - MIDNIGHT_SECONDS({1})) / DECFLOAT(86400))".format(A, B),
                                    typ="num"), stop
            return self.lst("DATE-ADD", full, "The number of days is not a fixed number of whole seconds, or the parts are in an unusual order. "
                            "On DB2: date + (number) DAYS, which drops decimals.",
                            typ="ts" if len(dates) == 1 else None), stop
        if "/" in ops:
            return self.division(full), stop
        for t in terms:
            for x in t:
                if x.constdiv:
                    x.done = True
                    return self.division(full), stop
        for k in rest:
            if consts[k] is not None and self.looks_date(terms[0]) and len(terms) == 2:
                d = duration(consts[k])
                return self.lst("DATE-ADD", full, "The name looks like a date. If it is one, DB2 needs the unit. "
                                "Give the types with --columns and the tool can convert it.",
                                "%s %s %s" % (rb(terms[0]), signs[k], d[1]) if d and d[0] == "+" else ""), stop
        plus = [k for k in range(len(T)) if signs[k] == "+" and fam(T[k]) is None]
        if len(terms) > 1 and plus:                                    # one of them can be a date
            return self.lst("SUBTRACTION", full, "The tool cannot see if these are numbers or dates. Numbers are fine as they are. "
                            "Date minus date gives a wrong number without an error, and date plus a number needs DAYS. "
                            "Give the types with --columns."), stop
        if all(fam(t) == "num" for t in T):
            return self.keep(full, typ="num"), stop
        return None, stop

    @staticmethod
    def day_text(n, t):
        if t == "day":
            return n.trunc or n.text
        if n.kind == "expr" and n.trunc:
            return n.trunc
        return None

    def compare_diff(self, items, idx, s, start, stop, a, b, T):
        """SYSDATE - d > 30  becomes  d < CURRENT TIMESTAMP(0) - 30 DAYS"""
        if fam(T[0]) == "date" and fam(T[1]) in (None, "date"):
            known, other, flip = a, b, True
        elif fam(T[1]) == "date" and T[0] is None:
            known, other, flip = b, a, False
        else:
            return None
        if fam(T[0]) == fam(T[1]) == "date" and self.day_text(a, T[0]) and self.day_text(b, T[1]):
            return None
        if stop + 1 >= len(s):
            return None
        op, v = items[s[stop]], items[s[stop + 1]]
        after = items[s[stop + 2]] if stop + 2 < len(s) else None
        before = items[s[start - 1]] if start else None
        if op.kind != "op" or op.text not in COMPARE or v.kind != "num" or not v.text.isdigit() or \
                after is not None and not (after.kind == "name" and after.up in KEYWORDS) or \
                before is not None and before.up not in ("WHERE", "AND", "OR", "NOT", "ON", "WHEN", "HAVING"):
            return None
        d = duration(Fraction(v.text))
        if d is None:
            return None
        o = COMPARE[op.text] if flip else ("<>" if op.text in ("!=", "^=") else op.text)
        new = "%s %s %s %s %s" % (rb([other]), o, rb([known]), "-" if flip else "+", d[1])
        nd = self.conv("DATE-DIFF", items[idx[0]:s[stop + 1] + 1], new,
                       "Same test without a date difference. On DB2 a date difference is a packed number.")
        return nd, stop + 2

    def division(self, full):
        for n in full:
            n.done = True
        s = sig(full)
        new = ""
        if len(s) == 3 and s[1].text == "/":
            new = "CAST(%s AS DECFLOAT(34)) / %s" % (rb([s[0]]), rb([s[2]]))
        return self.lst("DIVISION", full, R["div"], new, typ="num")

    def concat(self, prims, full):
        parts, unknown, solid = [], [], False
        for n in prims:
            t, x = self.typ([n]), rb([n])
            if n.kind == "str" and n.text == "''":
                n.done = True
                return self.lst("CONCAT", full, "Empty text in a join: it adds nothing on ORACLE. Remove it.", typ="str")
            if t == "int":
                x, t = "VARCHAR(%s)" % x, "str"
            if fam(t) in ("num", "date"):
                return self.lst("CONCAT", full, "A number or date is joined with text. The text form differs, for example 5 and 5.00. "
                                "Use an explicit format.", typ="str")
            if fam(t) != "str":
                unknown.append(n)
            if self.nonnull([n]):
                parts.append(x)
                solid = True
            else:
                parts.append("COALESCE(%s, '')" % x)
        if all(self.nonnull([n]) and n.kind != "num" for n in prims):
            return self.keep(full, typ="str", nonnull=True)
        new = " || ".join(parts)
        if not solid:
            if any(has_query([n]) for n in prims):
                return self.lst("CONCAT", full, R["nullcat"], new, typ="str")
            new = "CASE WHEN %s THEN %s END" % (" OR ".join("%s IS NOT NULL" % self.par([n]) for n in prims), new)
        if unknown:
            return self.lst("CONCAT", full, R["nullcat"] + " The tool cannot see if every part is text. The draft is right for text columns only; "
                            "give the types with --columns.", new, typ="str")
        return self.conv("CONCAT", full, new, R["nullcat"], typ="str", nonnull=solid)

    # -- whole statements and query blocks
    def statement(self, items):
        s = sig(items)
        ups = [n.up for n in s]
        if self.kind == "DELETE" and len(s) > 1:
            if s[1].kind == "name" and s[1].up != "FROM":
                self.add(CONV, "SYNTAX", s[0].off, s[1].end, "DELETE FROM " + s[1].text, "DB2 needs the word FROM.")
                s[0].text += " FROM"
        tgt = 1 if self.kind == "UPDATE" else 2 if self.kind in ("DELETE", "INSERT") else 0
        if tgt and len(s) > tgt and s[tgt].kind == "grp" and (self.kind != "DELETE" or ups[1] == "FROM"):
            self.add(LIST, "SYNTAX", s[0].off, s[tgt].end, "", "Changes the rows of a query. Name the table and use WHERE EXISTS.")
        if self.kind == "WITH" or "WITH" in ups[:6]:
            for k, n in enumerate(s):
                if n.kind == "grp" and k > 1 and ups[k - 1] == "AS":
                    nm = s[k - 2] if s[k - 2].kind == "name" else s[k - 3] if k > 2 else None
                    if nm is not None and nm.up and any(x.kind == "name" and x.up == nm.up for x in walk(n.items)):
                        self.add(LIST, "RECURSIVE", nm.off, nm.end, "", "A recursive query. DB2 has rules for the join and the column "
                                 "lengths inside it. Test it, and add a limit for the level.")
                    if nm is not None and nm.kind in ("name", "expr") and sorted_with(n):
                        self.sorted_names.add((nm.parts or sig(nm.src or [nm])[0].parts or [""])[-1])
        if "SELECT" in ups or any(n.kind == "grp" and sig(n.items)[:1] and sig(n.items)[0].up == "SELECT" and
                                  self.kind == "" for n in s):
            items = self.query(items, top=True)
        return items

    def query(self, items, top=False):
        first = next((k for k, n in enumerate(items) if n.up == "SELECT"), None)
        if first is None:
            return items
        for k in range(first - 1, -1, -1):               # (SELECT ...) MINUS SELECT ...
            if items[k].kind == "grp" and sig(items[k].items)[:1] and sig(items[k].items)[0].up == "SELECT" and \
                    any(x.up in ("MINUS", "UNION", "INTERSECT") for x in items[k:first]) and \
                    not any(x.up == "AS" for x in sig(items[:k])[-1:]):
                first = k
                break
        cuts = [k for k in range(first, len(items)) if items[k].up in ("UNION", "MINUS", "INTERSECT", "EXCEPT")]
        kinds = {items[k].up for k in cuts}
        if "INTERSECT" in kinds and len(kinds) > 1:
            n = items[cuts[0]]
            self.add(LIST, "SET-OPERATOR", n.off, n.end, "", "ORACLE works from left to right. DB2 does INTERSECT first. "
                     "Add brackets to fix the order.")
        for k in cuts:
            if items[k].up == "MINUS":
                items[k].done = True
                items[k] = self.conv("SET-OPERATOR", [items[k]], "EXCEPT", "Same result, NULL and double rows included.")
        out, a = items[:first], first
        for b in cuts + [len(items)]:
            out.extend(self.block(items[a:b], len(cuts) + 1, top))
            if b < len(items):
                out.append(items[b])
            a = b + 1
        return out

    def block(self, items, nblocks, top):
        names = {}
        for k, n in enumerate(items):
            if n.kind == "name" and n.up in ("SELECT", "FROM", "WHERE", "GROUP", "HAVING", "ORDER", "CONNECT", "START",
                                             "FETCH", "OFFSET", "FOR", "JOIN", "DISTINCT", "PIVOT", "UNPIVOT") and n.up not in names:
                names[n.up] = k
        if "SELECT" not in names:
            return items
        for n in [n for n in items if n.up == "SELECT"][1:]:
            self.add(LIST, "TWO-STATEMENTS", n.off, n.end, "", R["two"])
        if "FROM" not in names:
            n = items[names["SELECT"]]
            self.add(LIST, "SYNTAX", n.off, n.end, "", "SELECT without FROM. On DB2 add FROM SYSIBM.SYSDUMMY1.")
            return items
        f = names["FROM"]
        ends = [names[w] for w in ("WHERE", "GROUP", "HAVING", "ORDER", "CONNECT", "START", "FETCH", "OFFSET", "FOR",
                                   "PIVOT", "UNPIVOT") if w in names and names[w] > f]
        fe = min(ends) if ends else len(items)
        head, frm, tail = items[:f + 1], items[f + 1:fe], items[fe:]
        w = names.get("WHERE")
        where = None
        if w is not None and w == fe:
            we = min([e for e in ends if e > w] or [len(items)])
            where, tail = items[w + 1:we], items[we:]
            head_where = items[w]
        select = sig(head)[1:-1]
        parts = split_args(frm)
        for p in parts:
            ps = [x for x in sig(p) if x.up != "AS"]
            if len(ps) > 2 and all(self.is_prim(x) for x in ps[:3]) and not any(x.up in ("PARTITION", "SAMPLE", "SUBPARTITION", "VERSIONS") for x in ps[:3]):
                self.add(LIST, "SYNTAX", ps[2].off, ps[2].end, "", "The tool cannot read this part after the table name. Perhaps a ; is missing before it.")
        if top and self.kind == "VIEW" and set(names) & {"ORDER", "FETCH", "OFFSET"}:
            n = items[min(names[w] for w in ("ORDER", "FETCH", "OFFSET") if w in names)]
            self.add(LIST, "ORDER", n.off, n.end, "", "ORDER BY or a row limit at the end of a view. DB2 can refuse it. Sort in the query that reads the view.")
        lost = self.sorted_source(frm)
        # dual
        for p in parts:
            ps = sig(p)
            if ps and ps[0].kind == "name" and ps[0].parts in (["DUAL"], ["SYS", "DUAL"]):
                ps[0].done = True
                k = next(i for i, x in enumerate(frm) if x is ps[0])
                star = any(n.kind == "star" or n.kind == "op" and n.text == "*" and (i == 0 or select[i - 1].kind == "op" or
                           select[i - 1].up == "DISTINCT") or n.kind == "name" and n.parts[-1] == "DUMMY" for i, n in enumerate(select))
                if star:
                    frm[k] = self.lst("DUAL", [ps[0]], "The row holds 'X' on ORACLE and 'Y' on DB2.", "SYSIBM.SYSDUMMY1")
                else:
                    frm[k] = self.conv("DUAL", [ps[0]], "SYSIBM.SYSDUMMY1", "The one-row table of DB2.")
        # names for inline views
        new = []
        fs = [k for k, n in enumerate(frm) if n.kind not in ("ws", "bcom", "lcom")]
        add_at = {}
        for q, k in enumerate(fs):
            n = frm[k]
            before = frm[fs[q - 1]] if q else None
            if n.kind == "grp" and sig(n.items)[:1] and sig(n.items)[0].up in ("SELECT",) and \
                    (before is None or before.text == "," or before.up == "JOIN"):
                nx = frm[fs[q + 1]] if q + 1 < len(fs) else None
                if nx is None or nx.kind == "op" or nx.up in KEYWORDS - {"AS"}:
                    self.alias += 1
                    while "SCQ%d" % self.alias in self.names_used:
                        self.alias += 1
                    nm = "SCQ%d" % self.alias
                    add_at[k] = nm
                    self.add(CONV, "INLINE-VIEW", n.off, n.end, "( ... ) AS " + nm, "A name that works on every DB2 release.")
        for k, n in enumerate(frm):
            new.append(n)
            if k in add_at:
                new.append(Node("expr", " AS " + add_at[k], n.end, n.end, src=[], value=add_at[k]))
        frm = new
        # ROWNUM
        fetch = order_of = None
        note = ""
        conj = self.conjuncts(where) if where is not None else []
        rows = [n for n in items if n.kind == "name" and n.up == "ROWNUM"]
        rows += [n for part in (select, where or [], tail) for g in part if g.kind in ("grp", "case", "expr")
                 for n in self.shallow(g) if n.kind == "name" and n.up == "ROWNUM"]
        if rows:
            r = self.rownum(rows, conj, names, nblocks, top, select, frm, tail, lost)
            for n in rows:
                n.done = True
            if isinstance(r, str):
                n = rows[0]
                self.add(LIST, "ROWNUM", n.off, n.end, "FETCH FIRST n ROWS ONLY", r)
            else:
                k, cnt, order_of, first, last = r
                fetch = "FETCH FIRST %d ROW%s ONLY" % (cnt, "" if cnt == 1 else "S")
                note = self.lost_comments(conj.pop(k), "")
                self.add(CONV, "ROWNUM", first.off, last.end, fetch,
                         "The inline view fixes the order, and the outer query keeps it." if order_of else
                         "Same number of rows. Without ORDER BY neither database promises which rows.")
        elif lost is not None and top and self.kind in ("SELECT", "WITH") and not set(names) & {"ORDER", "GROUP"} and nblocks == 1 and \
                not any(n.kind == "expr" and n.value == "AGG" for n in self.shallow_all(select)):
            self.add(LIST, "ORDER", lost.off, lost.end, "", "Only the inner query is sorted. ORACLE often keeps that order, DB2 often does not. "
                     "Put ORDER BY at the end of the whole statement.")
        # (+)
        mine = [n for c in conj for n in self.shallow_all(c) if n.kind == "name" and n.outer and not n.done]
        joined = None
        if mine:
            joined = self.outer_join(frm, conj, mine, select, names)
            for n in mine:
                n.done = True
            if isinstance(joined, str):
                self.add(LIST, "OUTER-JOIN", mine[0].off, mine[0].end, "LEFT OUTER JOIN ... ON", joined)
                joined = None
        if fetch is None and joined is None:
            res = head + frm
            if where is not None:
                res += [head_where] + where
            return res + tail
        ws = Node("ws", " ", 0, 0)
        nl = Node("ws", self.nl, 0, 0)
        if joined is not None:
            text, conj = joined
            a = sig(frm)[0].off
            res = head + [ws, Node("expr", text, a, a, src=frm + [n for c in self.moved for n in c])]
        else:
            res = head + frm
            while res and res[-1].kind == "ws":
                res.pop()
        if where is not None:
            if conj:
                res += [nl, head_where]
                for q, c in enumerate(conj):
                    if q:
                        res += [nl, Node("name", "AND", 0, 0, up="AND", parts=["AND"])]
                    c = list(c)
                    while c and c[-1].kind == "ws":
                        c.pop()
                    if c and c[0].kind != "ws":
                        c.insert(0, ws)
                    res += c
            res.append(Node("expr", "", 0, 0, src=[n for n in where if n.kind in ("name",) and n.up == "ROWNUM"]))
        tail = list(tail)
        if sig(tail):
            res += [nl] + tail
        elif tail:
            res += [n for n in tail]
        if fetch:
            k = len(res)
            while k and (res[k - 1].kind in ("ws", "bcom", "lcom")):
                k -= 1
            txt = note + (self.nl + "ORDER BY ORDER OF " + order_of if order_of else "") + self.nl + fetch
            res.insert(k, Node("expr", txt, 0, 0, src=[]))
        return res

    def sorted_source(self, frm):
        """The first sorted query that feeds this FROM list, directly, through a WITH name or some levels down."""
        for n in frm:
            if n.kind == "name" and n.parts[-1] in self.sorted_names:
                return n
            if n.kind == "grp" and any(x.up == "SELECT" for x in n.items):
                o = next((x for x in n.items if x.up == "ORDER" or x.kind == "expr" and "ORDER BY ORDER OF" in x.text and not x.src), None)
                if o is not None:
                    return o if o.off else n
                f = next(k for k, x in enumerate(n.items) if x.up == "SELECT")
                rest = n.items[f + 1:]
                f = next((k for k, x in enumerate(rest) if x.up == "FROM"), None)
                if f is not None and not any(x.up == "GROUP" for x in rest):
                    stop = next((k for k, x in enumerate(rest) if k > f and x.up in ("WHERE", "HAVING", "UNION", "EXCEPT")), len(rest))
                    got = self.sorted_source(rest[f + 1:stop])
                    if got is not None:
                        return got
            elif n.kind == "expr" and n.src:
                got = self.sorted_source(n.src)
                if got is not None:
                    return got
        return None

    def shallow(self, n):
        """Names inside n, but not inside a query of its own."""
        kids = n.src if n.kind == "expr" else n.items
        if not kids or any(x.up == "SELECT" for x in kids):
            return []
        out = []
        for x in kids:
            out.append(x)
            if x.kind in ("grp", "case", "expr"):
                out.extend(self.shallow(x))
        return out

    def shallow_all(self, items):
        out = []
        for n in items:
            out.append(n)
            if n.kind in ("grp", "case", "expr"):
                out.extend(self.shallow(n))
        return out

    @staticmethod
    def conjuncts(where):
        out, cur, between = [], [], False
        for n in where:
            if n.kind == "name" and n.up == "BETWEEN":
                between = True
            if n.kind == "name" and n.up == "AND":
                if between:
                    between = False
                else:
                    out.append(cur)
                    cur = []
                    continue
            cur.append(n)
        out.append(cur)
        return out

    def rownum(self, rows, conj, names, nblocks, top, select, frm, tail, lost):
        if len(rows) != 1:
            return "ROWNUM is used more than once, or as a column. Use ROW_NUMBER() OVER (ORDER BY ...)."
        hit = None
        for k, c in enumerate(conj):
            c = sig(c)
            if len(c) == 3 and c[0] is rows[0] and c[1].text in ("<", "<=", "=") and c[2].kind == "num" and c[2].text.isdigit():
                hit = (k, c)
        if hit is None:
            return "ROWNUM is not a simple limit with a fixed number. Use FETCH FIRST or ROW_NUMBER() OVER (ORDER BY ...)."
        k, c = hit
        v = int(c[2].text) - (1 if c[1].text == "<" else 0)
        if v < 1 or c[1].text == "=" and v != 1:
            return "This condition returns no rows on ORACLE. Ask what was meant."
        if any(n.up == "OR" for x in conj for n in x):
            return "ROWNUM together with OR. Convert by hand."
        if "ORDER" in names:
            return ("ORACLE takes the rows first and sorts them after. FETCH FIRST sorts first, so the rows can differ. "
                    "Decide which one was meant.")
        if nblocks > 1:
            return "ROWNUM in one part of a UNION or MINUS. Put that part in brackets with its own FETCH FIRST."
        aggs = any(n.kind == "expr" and n.value in ("AGG", "WINDOW") for n in self.shallow_all(select))
        if set(names) & {"GROUP", "HAVING", "DISTINCT", "CONNECT", "START", "FETCH", "OFFSET", "FOR", "PIVOT", "UNPIVOT"} or aggs:
            return ("ORACLE limits the rows before it groups or counts them. FETCH FIRST works after. "
                    "Put the limit in an inline view.")
        if top and self.kind == "VIEW":
            return "A row limit at the end of a view. Check that DB2 accepts it, or put it in the calling query."
        order_of = None
        fs = sig(frm)
        inner = [n for n in fs if n.kind == "grp" and any(x.up == "ORDER" for x in n.items)]
        if inner:
            if len(split_args(frm)) != 1 or fs[0] is not inner[0] or len(fs) > 3 or "JOIN" in names:
                return "The sorted inline view is joined with other tables, so the order is not certain."
            last = fs[-1]
            order_of = last.value if last.kind == "expr" else last.text if last.kind == "name" else None
            if not order_of:
                return "The sorted inline view has no clear name."
        elif lost is not None:
            return ("A query deeper inside, or in WITH, is sorted. ORACLE often keeps that order and takes the first rows of it. "
                    "FETCH FIRST can take other rows. Put ORDER BY next to the limit.")
        return k, v, order_of, c[0], c[2]

    def outer_join(self, frm, conj, mine, select, names):
        self.moved = []
        if "JOIN" in names or any(n.up in ("JOIN", "ON") for n in frm):
            return "(+) and JOIN in the same query are not allowed together."
        if set(names) & {"CONNECT", "START", "PIVOT"}:
            return "(+) together with a hierarchy. Convert by hand."
        tables = []
        for p in split_args(frm):
            ps = sig(p)
            if not ps or ps[0].kind not in ("name", "grp", "expr"):
                return "The FROM list is not in the usual form."
            if any(n.up in ("TABLE", "LATERAL", "PARTITION", "SAMPLE") for n in ps) or any(n.text == "@" for n in ps):
                return "The FROM list holds a special table form."
            last = ps[-1]
            key = last.value if last.kind == "expr" and last.value else last.parts[-1] if last.kind == "name" else None
            if key is None or len(ps) > 3:
                return "A table in the FROM list has no clear name."
            tables.append((key.upper() if not key.startswith('"') else key, rb(p)))
        keys = [t[0] for t in tables]
        if len(set(keys)) != len(keys):
            return "Two tables have the same name in the FROM list."
        if any(n.up == "OR" for c in conj for n in c):
            return "(+) together with OR. Convert by hand."
        on, deps, rest = {}, {}, []
        for c in conj:
            al = self.shallow_all(c)
            marks = [n for n in al if n.kind == "name" and n.outer]
            if not marks:
                rest.append(c)
                continue
            if any(n.up in ("OR", "IN", "EXISTS") for n in al if n.kind == "name") or any(has_query([n]) for n in c):
                return "(+) inside OR, IN or a subquery."
            funcs = {id(a) for x in [c] + [n.items or n.src for n in al if n.kind in ("grp", "case", "expr")] if x
                     for a, b in zip(sig(x), sig(x)[1:]) if a.kind == "name" and b.kind == "grp"}
            mt, ot = set(), set()
            for n in al:
                if n.kind != "name" or n.up in KEYWORDS or id(n) in funcs or n.up in ("SYSDATE", "DATE", "TIMESTAMP", "INTERVAL",
                                                                                     "DAY", "HOUR", "MINUTE", "SECOND"):
                    continue
                if len(n.parts) < 2:
                    return "The column %s has no table name in front, so the side of the join is not certain." % n.text.replace(OUTER, "")
                (mt if n.outer else ot).add(n.parts[-2])
            if len(mt) != 1 or mt & ot:
                return "One condition marks two tables with (+), or only one side of the same table."
            if not (mt | ot) <= set(keys):
                return "A condition uses a table that is not in this FROM list."
            t = mt.pop()
            on.setdefault(t, []).append(c)
            deps.setdefault(t, set()).update(ot)
        for t, d in deps.items():
            if not d:
                return "(+) is only on a condition with a fixed value. ORACLE then makes no outer join. Check what was meant."
        done = [k for k in keys if k not in on]
        if not done:
            return "Every table is marked with (+)."
        order, todo = list(done), [k for k in keys if k in on]
        while todo:
            nxt = next((k for k in todo if deps[k] <= set(order)), None)
            if nxt is None:
                return "The outer joins go round in a circle."
            order.append(nxt)
            todo.remove(nxt)
        bare = any(n.kind == "op" and n.text == "*" and (i == 0 or select[i - 1].text == "," or select[i - 1].up in ("DISTINCT", "ALL"))
                   for i, n in enumerate(select))
        if bare and order != keys:
            return "SELECT * and a new order of the tables would change the order of the columns. Name the columns."
        text = dict(tables)
        lines = [text[order[0]]]
        for k in order[1:]:
            if k in on:
                lines.append("LEFT OUTER JOIN %s ON %s" % (text[k], " AND ".join(rb(c).replace(OUTER, "") for c in on[k])))
                self.moved += on[k]
            else:
                lines.append("CROSS JOIN " + text[k])
        new = self.nl.join(lines)
        self.add(CONV, "OUTER-JOIN", mine[0].off, mine[0].end, " / ".join(lines[1:]),
                 "%d condition(s) moved to ON. Filters without (+) stay in WHERE, as on ORACLE." % sum(len(v) for v in on.values()))
        return new, rest

    # -- the safety net: nothing known may be left without a finding
    def leftovers(self, tree):
        seen = set()
        for n in walk(tree):
            if n.off in seen and n.kind not in ("str", "name"):
                continue
            if n.done:
                continue
            if n.kind == "str" and n.text == "''":
                n.done = True
                self.add(LIST, "EMPTY-TEXT", n.off, n.end, "", R["empty"])
            elif n.kind == "str" and DATE_LIKE.match(n.text[1:-1]):
                n.done = True
                self.add(LIST, "DATE-TEXT", n.off, n.end, "", "Looks like a date written as text. ORACLE reads it with the format of the "
                         "session, DB2 only in its own forms. Use a real date value. If it is only text, no change is needed.")
            elif n.kind == "name" and n.outer:
                n.done = True
                self.add(LIST, "OUTER-JOIN", n.off, n.end, "", "(+) in a place that the tool does not know.")
            elif n.kind == "name" and n.up in ("ROWNUM", "SYSDATE", "DUAL", "MINUS", "LEVEL") and (n.up != "LEVEL" or any(
                    f["code"] == "CONNECT-BY" for f in self.found)):
                n.done = True
                code = {"LEVEL": "CONNECT-BY", "MINUS": "SET-OPERATOR"}.get(n.up, n.up)
                self.add(LIST, code, n.off, n.end, "", R["connect"] if n.up == "LEVEL" else
                         "%s in a place that the tool does not convert, for example in UPDATE or DELETE." % n.up)


# ---------------------------------------------------------------- run
def still_oracle(text):
    """Second look at converted text: ORACLE-only words outside texts, names in quotes and comments."""
    toks, pos = [], 0
    try:
        while pos < len(text):
            k, e = next_token(text, pos)
            if k not in ("ws", "lcom", "bcom"):
                toks.append((k, text[pos:e].upper()))
            pos = e
    except Unterminated as x:
        return [str(x)]
    bad = []
    for i, (k, t) in enumerate(toks):
        dot = i and toks[i - 1][1] == "."
        if k == "id" and (t in ORACLE_ONLY and not dot or t in ("NEXTVAL", "CURRVAL") and dot):
            if not (i and toks[i - 1][1] == "AS"):
                bad.append(t)
        if t == "+" and 0 < i < len(toks) - 1 and toks[i - 1][1] == "(" and toks[i + 1][1] == ")":
            bad.append("(+)")
        if k == "qstr":
            bad.append(t[:10])
    return bad


UNIT_TEXT = {
    "client": ("CLIENT", "A command of SQL*Plus, not SQL. DB2 tools have other commands."),
    "slash": ("REPEAT", "In SQL*Plus this line runs the statement before it. If that statement already ended with ; it runs twice."),
    "plsql": ("PLSQL", "Procedures, functions, packages, triggers and blocks must be rewritten in DB2 SQL PL by a developer."),
}


def check_text(text, columns=None):
    """Returns (units, nl). Each unit has status, output and findings."""
    nl = "\r\n" if text.count("\r\n") * 2 > text.count("\n") else "\n"
    starts = [0] + [m.end() for m in re.finditer(r"\r\n|\r|\n", text)]

    def line_of(off):
        return bisect.bisect_right(starts, off)
    units = [u for u in split_units(text)]
    define = True
    for no, u in enumerate(units, 1):
        u.no, u.line = no, line_of(u.start)
        c = Converter(text, u, columns or {}, line_of, nl)
        m = re.match(r"SET\s+DEF(?:INE)?\s+(\S+)", text[u.start:u.start + 40], re.I) if u.kind == "client" else None
        if m:
            define = m.group(1).upper() != "OFF"
        c.define = define
        new = None
        if u.kind == "sql":
            snapshot = [(t.kind, t.text, t.up) for t in u.toks]
            try:
                new = c.run()
            except RecursionError:
                c.found = []
                for t, (k, x, up) in zip(u.toks, snapshot):
                    t.kind, t.text, t.up = k, x, up
                c.add(LIST, "UNREADABLE", u.start, u.body_end, "", "Too many levels inside each other.")
        elif u.kind == "unreadable":
            c.add(LIST, "UNREADABLE", u.start, u.end, "", "Not understood: %s. Everything from here to the end of the file "
                  "(%d lines) is in this one entry. Repair it and run the tool again." % (u.note, line_of(max(u.end - 1, 0)) - u.line + 1))
        elif u.kind == "empty":
            c.add(LIST, "STATEMENT", u.start, u.end, "", "A semicolon without a statement.")
        else:
            code, why = UNIT_TEXT[u.kind]
            c.add(LIST, code, u.start, u.end if u.kind != "plsql" else u.start + min(80, u.body_end - u.start), "", why)
            if u.kind == "plsql":
                c.flat()
        if new is not None and not any(f["status"] == LIST for f in c.found):
            left = still_oracle(new)
            if left:
                c.add(LIST, "NOT-HANDLED", u.start, u.start + 1, "", "ORACLE words are left after the conversion: %s." % ", ".join(sorted(set(left))[:8]))
        c.found.sort(key=lambda f: f["off"])
        u.findings, u.output = c.found, new
        u.status = LIST if any(f["status"] == LIST for f in c.found) else CONV
        if u.status == CONV and new is None:
            raise AssertionError("statement %d has no output" % no)
    return units, nl


def make_output(text, units, nl, source):
    out = ["-- Draft for DB2, made by the SCAITECHS SQL checker and converter, ORACLE to DB2, version %s (%s)" % (VERSION, VERSION_DATE),
           "-- Source: " + re.sub(r"[\r\n]", " ", source),
           "-- " + DISCLAIMER,
           "-- Statements marked LISTED are comments here. A person must finish them. See the report.", ""]
    parts = [nl.join(out) + nl]
    pos = 0
    for u in units:
        gap = text[pos:u.start]
        parts.append(gap)
        if not "".join(parts[-2:]).endswith(("\n", "\r")):
            parts.append(nl)
        if u.status == CONV:
            changed = sum(1 for f in u.findings)
            parts.append("-- [SCAITECHS %d] line %d: %s%s" % (u.no, u.line, "CONVERTED, %d change(s)" % changed if changed else
                                                             "NO CHANGE MADE", nl))
            body = u.output.rstrip()
            last = body[max(body.rfind("\n"), body.rfind("\r")) + 1:]
            parts.append(body + (nl if ends_in_line_comment(body, last) else "") + ";")
        else:
            codes = []
            for f in u.findings:
                if f["status"] == LIST and TITLES[f["code"]] not in codes:
                    codes.append(TITLES[f["code"]])
            parts.append("-- [SCAITECHS %d] line %d: LISTED, not ready: %s%s" % (u.no, u.line, "; ".join(codes), nl))
            body = (u.output if u.output is not None else text[u.start:u.body_end]).strip()
            parts.append("-- %s:%s" % ("Draft with the safe parts converted" if u.output is not None else "Original text", nl))
            parts.append(nl.join("--   " + x for x in re.split(r"\r\n|\r|\n", body)))
        pos = u.end
        if text[pos:pos + 1] not in ("\n", "\r", ""):
            parts.append(nl)
    parts.append(text[pos:])
    s = "".join(parts)
    return s if s.endswith(("\n", "\r")) else s + nl


def ends_in_line_comment(body, last):
    if "--" not in last:
        return False
    pos, k = 0, None
    while pos < len(body):
        k, pos = next_token(body, pos)
    return k == "lcom"


def counts(units):
    c = Counter()
    c["units"] = len(units)
    for u in units:
        c["u_" + u.status] += 1
        if u.status == CONV and not u.findings:
            c["same"] += 1
        for f in u.findings:
            c["findings"] += 1
            c["f_" + f["status"]] += 1
    return c


def verify(text, units, sql_out, rows):
    """The rule of this tool: input = converted + listed. Checked on the finished files."""
    errs, pos = [], 0
    for u in units:
        if u.start < pos:
            errs.append("two units overlap at line %d" % u.line)
        errs += gap_errors(text, pos, u.start)
        pos = u.end
    errs += gap_errors(text, pos, len(text))
    marks = re.findall(r"(?m)^-- \[SCAITECHS (\d+)\] line \d+: (CONVERTED|NO CHANGE|LISTED)", sql_out)
    old = len(re.findall(r"(?m)^-- \[SCAITECHS (\d+)\] line \d+: (CONVERTED|NO CHANGE|LISTED)", text))
    if old == 0:
        done = sum(1 for m in marks if m[1] != "LISTED")
        listed = sum(1 for m in marks if m[1] == "LISTED")
        if [int(m[0]) for m in marks] != list(range(1, len(units) + 1)) or done + listed != len(units):
            errs.append("the output file holds %d + %d statements, the input %d" % (done, listed, len(units)))
    c = counts(units)
    if c["units"] != c["u_" + CONV] + c["u_" + LIST]:
        errs.append("statements do not add up")
    if c["findings"] != c["f_" + CONV] + c["f_" + LIST] or rows != c["findings"]:
        errs.append("findings do not add up")
    if any(u.status == LIST and not any(f["status"] == LIST for f in u.findings) for u in units):
        errs.append("a listed statement has no reason")
    return errs


def gap_errors(text, a, b):
    while a < b:
        try:
            k, e = next_token(text, a)
        except Unterminated:
            k, e = "bad", b
        if k not in ("ws", "lcom", "bcom") or e > b:
            return ["text at position %d belongs to no statement" % a]
        a = e
    return []


def cell(v):
    v = str(v)
    return "'" + v if v[:1] in ("=", "+", "-", "@", "\t", "\r") else v


def short(s, n=300):
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[:n] + " ..."


HEADERS = ["Statement", "Line", "Status of statement", "Finding", "Subject", "ORACLE text", "DB2 text or draft", "Reason"]


def finding_rows(units):
    for u in units:
        for f in u.findings:
            yield [u.no, f["line"], u.status, f["status"], TITLES[f["code"]], short(f["old"], 1000), short(f["new"], 1000), f["reason"]]


def make_csv(units):
    b = io.StringIO()
    w = csv.writer(b, lineterminator="\r\n")
    w.writerow(HEADERS)
    n = 0
    for r in finding_rows(units):
        w.writerow([cell(x) for x in r])
        n += 1
    return b.getvalue(), n


def make_summary(units, source, enc, has_columns):
    c = counts(units)
    by = Counter((TITLES[f["code"]], f["status"]) for u in units for f in u.findings)
    nulls = sum(1 for u in units for a, b in zip(sig(u.toks), sig(u.toks)[1:])
                if a.text.upper() == "IS" and b.text.upper() in ("NULL", "NOT"))
    L = ["SCAITECHS SQL checker and converter, ORACLE to DB2, version %s, %s" % (VERSION, VERSION_DATE),
         "Source: %s (%s)" % (source, enc), "Column types given: %s" % ("yes" if has_columns else "no"), "",
         "Statements and commands read %6d" % c["units"],
         "  = converted                %6d   (in %d of them nothing to convert was found)" % (c["u_" + CONV], c["same"]),
         "  + listed                   %6d   (a person must finish them)" % c["u_" + LIST], "",
         "Findings                     %6d" % c["findings"],
         "  = converted                %6d" % c["f_" + CONV],
         "  + listed                   %6d" % c["f_" + LIST], ""]
    if by:
        L.append("%-32s %10s %8s" % ("Subject", "converted", "listed"))
        for t in sorted({k[0] for k in by}):
            L.append("%-32s %10d %8d" % (t, by[(t, CONV)], by[(t, LIST)]))
        L.append("")
    if nulls:
        L += ["Reminder: %d test(s) with IS NULL or IS NOT NULL. They are right only if the data move kept NULL as NULL." % nulls, ""]
    binds = sum(1 for u in units for t in u.toks if t.kind == "bind")
    if binds:
        L += ["Reminder: %d bind variable(s). When a program sends an empty text, ORACLE reads NULL and DB2 keeps empty text," % binds,
              "also in INSERT and UPDATE. Check what the program sends.", ""]
    L += ["The conversion supposes: a Unicode DB2 database with the same data; NULL is still NULL, not empty text;",
          "ORACLE DATE columns are TIMESTAMP (or DATE without a time); no blanks at the end of texts;",
          "the same (binary) sort order and time zone.", "", DISCLAIMER]
    return "\n".join(L) + "\n"


def make_html(units, source, summary):
    e = html.escape
    L = ["<!DOCTYPE html><html lang='en-GB'><head><meta charset='utf-8'><title>ORACLE to DB2: findings</title><style>",
         "body{font:16px/1.5 Segoe UI,Arial,sans-serif;margin:2rem auto;max-width:75rem;padding:0 1rem;color:#1b2430;background:#fff}",
         "pre{background:#f3f5f8;padding:1rem;overflow:auto}h2{font-size:1.1rem;margin:2rem 0 .3rem}",
         "table{border-collapse:collapse;width:100%;table-layout:fixed}td,th{border:1px solid #c9d0d9;padding:.4rem;text-align:left;",
         "vertical-align:top;overflow-wrap:anywhere}th{background:#e9edf2}code{font-family:Consolas,monospace;font-size:.9em}",
         ".l{color:#a11313;font-weight:600}.c{color:#14603a;font-weight:600}th:nth-child(1){width:4rem}th:nth-child(2){width:7rem}",
         "th:nth-child(3){width:9rem}</style></head><body>",
         "<h1>ORACLE to DB2: findings</h1><p>%s</p><pre>%s</pre>" % (e(source), e(summary))]
    for u in units:
        if not u.findings:
            continue
        L.append("<h2>Statement %d, line %d: <span class='%s'>%s</span></h2>" % (u.no, u.line, "l" if u.status == LIST else "c", u.status))
        L.append("<table><tr><th>Line</th><th>Finding</th><th>Subject</th><th>ORACLE text</th><th>DB2 text or draft</th><th>Reason</th></tr>")
        for f in u.findings:
            L.append("<tr><td>%d</td><td class='%s'>%s</td><td>%s</td><td><code>%s</code></td><td><code>%s</code></td><td>%s</td></tr>" % (
                f["line"], "l" if f["status"] == LIST else "c", f["status"], e(TITLES[f["code"]]), e(short(f["old"])),
                e(short(f["new"], 600)), e(f["reason"])))
        L.append("</table>")
    same = [str(u.no) for u in units if not u.findings]
    if same:
        L.append("<h2>No change made, nothing to convert was found</h2><p>Statements %s</p>" % ", ".join(same))
    L.append("</body></html>")
    return "\n".join(L)


def decode(data):
    if data[:3] == b"\xef\xbb\xbf":
        return data[3:].decode("utf-8"), "utf-8-sig", "UTF-8 with BOM"
    if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return data.decode("utf-16"), "utf-8", "UTF-16, output in UTF-8"
    try:
        return data.decode("utf-8"), "utf-8", "UTF-8"
    except UnicodeDecodeError:
        try:
            return data.decode("cp1252"), "cp1252", "Windows-1252"
        except UnicodeDecodeError:
            return data.decode("latin-1"), "latin-1", "Latin-1"


def read_columns(path):
    with open(path, "rb") as f:
        text = decode(f.read())[0]
    head = text.splitlines()[0] if text.strip() else ""
    rows = csv.DictReader(io.StringIO(text, newline=""), delimiter=";" if head.count(";") > head.count(",") else ",")
    names = {(h or "").strip().lower(): h for h in rows.fieldnames or []}
    if "column" not in names or "type" not in names:
        raise ValueError("the columns file needs a header line with the fields column and type")
    found = {}
    for r in rows:
        col, t = (r[names["column"]] or "").strip().upper(), re.sub(r"\s+", "", (r[names["type"]] or "").upper())
        if not col:
            continue
        if t == "DATE":                                  # not TIMESTAMP: ORACLE drops or keeps fractions, or gives an INTERVAL
            k = "ts"
        elif re.match(r"(N?VARCHAR2?|N?CHAR|N?CLOB)\b", t):
            k = "str"
        elif re.match(r"(NUMBER|NUMERIC|DECIMAL)\(\d+(,0)?\)$|INTEGER$|INT$|SMALLINT$|BIGINT$", t):
            k = "int"
        elif re.match(r"(NUMBER|NUMERIC|DECIMAL|FLOAT|BINARY_)", t):
            k = "num"
        else:
            k = None
        found.setdefault(col, set()).add(k)
    out = {}
    for col, s in found.items():
        if len(s) == 1:
            out[col] = next(iter(s))
        elif s == {"int", "num"}:
            out[col] = "num"
    return {k: v for k, v in out.items() if v}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Checks ORACLE SQL for DB2, converts the safe parts and lists the rest. Offline.",
                                 epilog=DISCLAIMER)
    ap.add_argument("input", help="file with ORACLE SQL")
    ap.add_argument("--columns", help="CSV with the fields column,type (table is optional)")
    ap.add_argument("--out", help="folder for the results (default: the folder of the input file)")
    ap.add_argument("--overwrite", action="store_true", help="replace results of an earlier run")
    ap.add_argument("--version", action="version", version="%s, %s" % (VERSION, VERSION_DATE))
    a = ap.parse_args(argv)
    sys.setrecursionlimit(max(sys.getrecursionlimit(), 6000))
    try:
        with open(a.input, "rb") as f:
            text, enc, label = decode(f.read())
        columns = read_columns(a.columns) if a.columns else {}
    except (OSError, ValueError, UnicodeError, csv.Error) as x:
        print("Problem with a file: %s" % x, file=sys.stderr)
        return 2
    folder = a.out or os.path.dirname(os.path.abspath(a.input))
    base = os.path.splitext(os.path.basename(a.input))[0]
    paths = [os.path.join(folder, base + x) for x in ("_db2.sql", "_findings.csv", "_report.html", "_summary.txt")]
    inputs = [os.path.realpath(p) for p in (a.input, a.columns) if p]
    if any(os.path.realpath(p) in inputs for p in paths):
        print("An output file would replace an input file. Rename the input or use --out.", file=sys.stderr)
        return 2
    if not a.overwrite and any(os.path.exists(p) for p in paths):
        print("Results exist already: %s\nUse --overwrite, or --out with another folder." %
              ", ".join(p for p in paths if os.path.exists(p)), file=sys.stderr)
        return 2
    source = os.path.basename(a.input)
    units, nl = check_text(text, columns)
    sql_out = make_output(text, units, nl, source)
    csv_out, rows = make_csv(units)
    summary = make_summary(units, source, label, bool(a.columns))
    errs = verify(text, units, sql_out, rows)
    if errs:
        print("STOP. The counts do not add up, so no file was written: " + "; ".join(errs), file=sys.stderr)
        return 3
    try:
        os.makedirs(folder, exist_ok=True)
        for p, t, en in zip(paths, (sql_out, csv_out, make_html(units, source, summary), summary),
                            (enc, "utf-8-sig", "utf-8", "utf-8")):
            data = t.encode(en, "replace" if en == "cp1252" else "strict")
            with open(p, "wb") as f:
                f.write(data)
    except OSError as x:
        print("Problem with a file: %s" % x, file=sys.stderr)
        return 2
    try:
        print(summary)
    except UnicodeEncodeError:
        print(summary.encode("ascii", "replace").decode())
    print("Files:\n  " + "\n  ".join(paths).encode("ascii", "replace").decode())
    return 0


if __name__ == "__main__":
    sys.exit(main())
