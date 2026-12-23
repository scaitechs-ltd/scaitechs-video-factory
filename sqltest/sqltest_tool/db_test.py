#!/usr/bin/env python3
"""Database test of the SQL checker: same invented data, ORACLE statement against converted DB2 statement, row by row.

  python3 db_test.py build   writes ora_run.sql and db2_run.sql (dates are relative to today, UTC)
  python3 db_test.py compare reads ora_out.txt and db2_out.txt, writes result.txt; exit 0 only if every case is as expected
  python3 db_test.py selftest checks the comparison itself, no database needed
"""
import datetime, os, re, sys
from decimal import Decimal, InvalidOperation
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import scaitechs_sql_check_oracle_to_db2 as T

# name, ORACLE statement, DB2 statement written by hand, expected
PAIRS = [
    ("trap: whole number division", "SELECT 1, 1/2 FROM dual", "SELECT 1, 1/2 FROM SYSIBM.SYSDUMMY1", "DIFFERENT"),
    ("trap: AVG of whole numbers", "SELECT 1, ROUND(AVG(priority), 4) FROM ex_work", "SELECT 1, ROUND(AVG(priority), 4) FROM ex_work", "DIFFERENT"),
    ("trap: STDDEV", "SELECT 1, ROUND(STDDEV(id), 6) FROM ex_work", "SELECT 1, ROUND(DECFLOAT(STDDEV(id)), 6) FROM ex_work", "DIFFERENT"),
    ("trap: text joined with NULL", "SELECT id, wonum || description FROM ex_work", "SELECT id, wonum || description FROM ex_work", "DIFFERENT"),
    ("trap: date minus date", "SELECT id, TRUNC(targdate) - TRUNC(reportdate) FROM ex_work", "SELECT id, DATE(targdate) - DATE(reportdate) FROM ex_work", "DIFFERENT"),
    ("trap: SYSDATE - d > 30", "SELECT id FROM ex_work WHERE SYSDATE - reportdate > 30", "SELECT id FROM ex_work WHERE CURRENT TIMESTAMP - reportdate > 30", "DIFFERENT"),
    ("trap: TRANSLATE order", "SELECT id, TRANSLATE(serial, 'AB-', 'XY.') FROM ex_asset", "SELECT id, TRANSLATE(serial, 'AB-', 'XY.') FROM ex_asset", "DIFFERENT"),
    ("trap: LENGTH in bytes", "SELECT id, LENGTH(name) FROM ex_asset", "SELECT id, LENGTH(name) FROM ex_asset", "DIFFERENT"),
    ("trap: ROWNUM before ORDER BY", "SELECT id, 1 FROM ex_work WHERE ROWNUM <= 3 ORDER BY id DESC", "SELECT id, 1 FROM ex_work ORDER BY id DESC FETCH FIRST 3 ROWS ONLY", "DIFFERENT"),
    ("trap: empty text is NULL", "SELECT COUNT(*), 1 FROM ex_work WHERE TRIM(' ') IS NULL", "SELECT COUNT(*), 1 FROM ex_work WHERE TRIM(' ') IS NULL", "DIFFERENT"),
    ("trap: DECODE and NULL", "SELECT id, DECODE(status, NULL, 'Missing', 'Set') FROM ex_work", "SELECT id, CASE status WHEN CAST(NULL AS VARCHAR(5)) THEN 'Missing' ELSE 'Set' END FROM ex_work", "DIFFERENT"),
    ("trap: INTERSECT order (ORACLE left to right)", "SELECT id, 1 FROM ex_work WHERE id < 4 UNION SELECT id, 1 FROM ex_work WHERE id > 8 INTERSECT SELECT id, 1 FROM ex_work WHERE id > 7",
     "SELECT id, 1 FROM ex_work WHERE id < 4 UNION SELECT id, 1 FROM ex_work WHERE id > 8 INTERSECT SELECT id, 1 FROM ex_work WHERE id > 7", "DIFFERENT"),
    ("trap: SELECT * FROM dual", "SELECT dual.*, 1 FROM dual", "SELECT SYSDUMMY1.*, 1 FROM SYSIBM.SYSDUMMY1", "DIFFERENT"),
    ("trap: blanks at the end", "SELECT COUNT(*), 1 FROM ex_asset WHERE name = 'Fan'", "SELECT COUNT(*), 1 FROM ex_asset WHERE name = 'Fan'", "DIFFERENT"),
    ("draft: division", "SELECT id, ROUND(cost / 7, 6) FROM ex_work", "SELECT id, ROUND(CAST(cost AS DECFLOAT(34)) / 7, 6) FROM ex_work", "SAME"),
    ("draft: AVG", "SELECT 1, ROUND(AVG(priority), 6) FROM ex_work", "SELECT 1, ROUND(AVG(CAST(priority AS DECFLOAT(34))), 6) FROM ex_work", "SAME"),
    ("draft: STDDEV_SAMP", "SELECT 1, ROUND(STDDEV(id), 6) FROM ex_work", "SELECT 1, ROUND(DECFLOAT(STDDEV_SAMP(id)), 6) FROM ex_work", "SAME"),
    ("draft: date difference with decimals", "SELECT id, ROUND(targdate - reportdate, 6) FROM ex_work",
     "SELECT id, ROUND((DAYS(targdate) - DAYS(reportdate) + (MIDNIGHT_SECONDS(targdate) - MIDNIGHT_SECONDS(reportdate)) / DECFLOAT(86400)), 6) FROM ex_work", "SAME"),
]


def data():
    day = datetime.datetime.combine(datetime.datetime.now(datetime.timezone.utc).date(), datetime.time())
    d = lambda n, h=12, m=0, s=0: day + datetime.timedelta(days=n, hours=h, minutes=m, seconds=s)
    f = datetime.datetime
    return {
        "ex_site": ["S1", "S2", "S3"] and [("S1", "North"), ("S2", "South"), ("S3", None)],
        "ex_asset": [(1, "A1", "S1", None, "Pump caf\u00e9", "AB-100", 1), (2, "A2", "S1", "A1", "Motor \u00fcber alles", "BA-2", 0),
                     (3, "A3", "S2", "A9", "   ", None, 1), (4, "A1", "S2", None, "  Fan  ", "-", None), (5, "A5", "S3", "A1", None, "aab", 1),
                     (6, "A6", "S1", None, "Fan ", "C", 1), (7, "A7", "S1", None, "\u20ac 5", "B", 1)],
        "ex_work": [(1, "W1", "Check pump", "COMP", 1, "120.50", "A1", "A1", "S1", d(-10), d(-3), d(-1, 23, 59, 59), "2.55"),
                    (2, "W2", None, "OPEN", 2, "0.00", "A2", "A1", "S1", d(-28), d(5), None, "-2.55"),
                    (3, "W3", "Oil", None, 3, None, "A3", None, "S2", d(-45), d(0, 0), d(0, 0), "0.05"),
                    (4, "W4", "Grease", "CLOSE", None, "15.10", None, None, "S2", d(-60, 6, 7, 8), d(40), d(-9), "-0.05"),
                    (5, "W5", "Belt", "COMP", 2, "-3.25", "A9", "A2", "S1", d(-100), None, d(-7), "10"),
                    (6, "W6", None, "OPEN", 5, "99.99", "A1", "A1", "S2", d(-368), d(-300), d(-6), "1.45"),
                    (7, "W7", "Seal", None, 7, "120.50", "A5", "A5", "S3", f(2024, 2, 29, 23, 59, 59), f(2024, 3, 1), f(2024, 2, 29, 1), None),
                    (8, "W8", "Last day", "OPEN", 1, "7", "A6", None, "S1", f(2025, 12, 31, 13, 5), f(2026, 1, 31), f(2025, 1, 1), "3"),
                    (9, "W9", "Year start", "COMP", 9, None, "A7", "A7", "S1", f(2021, 1, 3, 0, 0, 1), f(2021, 1, 4), None, "0"),
                    (10, "W10", "Night", "OPEN", 2, "1000.01", "A2", "A2", "S1", f(2027, 1, 1), f(2027, 1, 1, 12), None, "7.7")],
    }


DDL = """CREATE TABLE ex_site (siteid {V}(8) NOT NULL, label {V}(40));
CREATE TABLE ex_asset (id {I} NOT NULL, assetnum {V}(12) NOT NULL, siteid {V}(8) NOT NULL, parent {V}(12), name {V}(60), serial {V}(30), active {I});
CREATE TABLE ex_work (id {I} NOT NULL, wonum {V}(12) NOT NULL, description {V}(100), status {V}(16), priority {I}, cost {N}(10,2), assetnum {V}(12), parentasset {V}(12), siteid {V}(8), reportdate {D}, targdate {D}, changedate {D}, factor {N}(10,2));
CREATE TABLE ex_log (id {I} NOT NULL, note {V}(40), made {D});
CREATE SEQUENCE ex_seq START WITH 1 INCREMENT BY 1;
"""


def setup(ora):
    m = dict(V="VARCHAR2", I="NUMBER(10,0)", N="NUMBER", D="DATE") if ora else dict(V="VARCHAR", I="INTEGER", N="DECIMAL", D="TIMESTAMP(0)")

    def lit(v):
        if v is None:
            return "NULL"
        if isinstance(v, datetime.datetime):
            return ("TO_DATE('%s', 'YYYY-MM-DD HH24:MI:SS')" if ora else "TIMESTAMP('%s')") % v.strftime("%Y-%m-%d %H:%M:%S")
        if isinstance(v, int) or re.fullmatch(r"-?\d+(\.\d+)?", v):
            return str(v)
        return "'" + v + "'"
    out = [DDL.format(**m)]
    for t, rows in data().items():
        out += ["INSERT INTO %s VALUES (%s);\n" % (t, ", ".join(lit(v) for v in r)) for r in rows]
    return "".join(out) + "COMMIT;\n"


def load():
    with open(os.path.join(HERE, "cases_oracle.sql"), encoding="utf-8") as f:
        text = f.read()
    units, _ = T.check_text(text, T.read_columns(os.path.join(HERE, "columns.csv")))
    cases = []
    for u in units:
        if u.status != "CONVERTED":
            raise SystemExit("case at line %d is listed, not converted: %s" % (u.line, [f["reason"] for f in u.findings if f["status"] == "LISTED"]))
        cases.append(("line %d" % u.line, text[u.start:u.body_end].strip(), u.output.strip(), "SAME"))
    return cases + PAIRS


def is_query(s):
    return s.split()[0].upper() in ("SELECT", "WITH")


def build():
    o = ["SET ECHO OFF FEEDBACK OFF VERIFY OFF DEFINE OFF HEADING OFF PAGESIZE 0 LINESIZE 32767 TRIMSPOOL ON NUMWIDTH 40 SQLBLANKLINES ON\n",
         "ALTER SESSION SET NLS_DATE_FORMAT = 'YYYY-MM-DD HH24:MI:SS';\nALTER SESSION SET NLS_NUMERIC_CHARACTERS = '.,';\n",
         setup(True), "SET MARKUP CSV ON DELIMITER , QUOTE ON\n"]
    d = [setup(False)]
    for n, (name, a, b, want) in enumerate(load(), 1):
        o.append("PROMPT @@CASE %03d\n%s;\n" % (n, a))
        d.append("ECHO @@CASE %03d;\n%s%s;\n" % (n, "EXPORT TO /tmp/case_%03d.del OF DEL MODIFIED BY DATESISO " % n if is_query(b) else "", b))
    o.append("PROMPT @@END\nCOMMIT;\nEXIT\n")
    d.append("COMMIT;\n")
    for f, t in (("ora_run.sql", o), ("db2_run.sql", d)):
        with open(os.path.join(HERE, f), "w", encoding="utf-8", newline="\n") as h:
            h.write("".join(t))
    print("built, %d cases" % n)


def parse_rows(text):
    """CSV with a difference between nothing (NULL) and "" (empty text)."""
    rows, row, i, n = [], [], 0, len(text)
    while i < n:
        if text[i] == '"':
            j, buf = i + 1, []
            while j < n:
                if text[j] == '"':
                    if text[j + 1:j + 2] == '"':
                        buf.append('"')
                        j += 2
                        continue
                    break
                buf.append(text[j])
                j += 1
            row.append(("s", "".join(buf)))
            i = j + 1
        else:
            j = i
            while j < n and text[j] not in ",\r\n":
                j += 1
            v = text[i:j].strip()
            row.append(("n", v) if v else ("null", ""))
            i = j
        if text[i:i + 1] == ",":
            i += 1
            if i >= n or text[i] in "\r\n":
                row.append(("null", ""))
            else:
                continue
        while i < n and text[i] in " \t":
            i += 1
        if row != [("null", "")]:
            rows.append(tuple(value(c) for c in row))
        row = []
        while i < n and text[i] in "\r\n":
            i += 1
    return rows


def value(c):
    kind, v = c
    if kind == "null":
        return "<NULL>"
    m = re.fullmatch(r"(\d{4}-\d\d-\d\d)(?:[- ](\d\d)[.:](\d\d)[.:](\d\d)(?:\.0+)?)?", v)
    if m:
        return "%s %s:%s:%s" % (m[1], m[2] or "00", m[3] or "00", m[4] or "00")
    if kind == "n":
        try:
            x = Decimal(v)
            return "#0" if x == 0 else "#" + format(x.normalize(), "f")
        except InvalidOperation:
            pass
    return "'" + v + "'"


def blocks(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        t = f.read()
    out = {}
    for m in re.finditer(r"@@CASE (\d+)[ \t]*\r?\n(.*?)(?=@@CASE |@@END|\Z)", t, re.S):
        out[int(m[1])] = m[2]
    return out


def judge(a, b, ora_sql, want):
    if a is None or b is None:
        return "FAIL", "no output from " + ("ORACLE" if a is None else "DB2")
    if re.search(r"\b(ORA|SP2|PLS)-\d{4,5}", a) or re.search(r"\bSQL(?!3104N|3105N)\d{4,5}N\b", b):
        return "FAIL", "error message: " + (a if re.search(r"\b(ORA|SP2|PLS)-", a) else b).strip()[:300]
    if not is_query(ora_sql):
        return "OK", "ran on both"
    x, y = parse_rows(a), parse_rows(b)
    order = re.search(r"ORDER BY[^()]*$", ora_sql, re.I) or re.search(r"ORDER BY[^()]*\)\s*\w*\s*WHERE.*ROWNUM", ora_sql, re.I)
    if not order:
        x, y = sorted(x), sorted(y)
    if not x and want == "SAME":
        return "FAIL", "no rows, so nothing was compared"
    same = x == y
    if same == (want == "SAME"):
        return "OK", "%d rows %s" % (len(x), "equal" if same else "on ORACLE, other result on DB2, as expected")
    diff = next(((p, q) for p, q in zip(x, y) if p != q), (x[len(y):len(y) + 1], y[len(x):len(x) + 1]))
    return "FAIL", "expected %s; ORACLE %d rows, DB2 %d rows; first difference %s | %s" % (want, len(x), len(y), diff[0], diff[1])


def compare():
    a, b = blocks(os.path.join(HERE, "ora_out.txt")), blocks(os.path.join(HERE, "db2_out.txt"))
    lines, bad = [], 0
    for n, (name, sql, db2, want) in enumerate(load(), 1):
        r, why = judge(a.get(n), b.get(n), sql, want)
        bad += r != "OK"
        lines.append("%s %03d %s: %s" % (r, n, name, why))
        if r != "OK":
            lines += ["     ORACLE: " + re.sub(r"\s+", " ", sql), "     DB2:    " + re.sub(r"\s+", " ", db2)]
    lines.append("RESULT: %d cases, %d as expected, %d failed" % (n, n - bad, bad))
    with open(os.path.join(HERE, "result.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 1 if bad else 0


def selftest():
    q = "SELECT a, b FROM t"
    J = lambda a, b, s=q, w="SAME": judge(a, b, s, w)[0]
    assert J('1,"x"\n2,\n', '+000000002.00,\n1,"x"\n') == "OK"
    assert J('1,\n', '1,""\n') == "FAIL"                          # NULL is not empty text
    assert J('1,"a"\n2,"b"\n', '2,"b"\n1,"a"\n', q + " ORDER BY a") == "FAIL"
    assert J('1,2026-01-31 00:00:00\n', '1,2026-01-31\n') == "OK"
    assert J('1,"2026-01-31 12:00:00"\n', '1,"2026-01-31-12.00.00.000000"\n') == "OK"
    assert J('1,"2026-01-31 12:00:00"\n', '1,"2026-01-31-12.00.01.000000"\n') == "FAIL"
    assert J('1,.5\n', '1,0\n') == "FAIL" and J('1,.5\n', '1,0\n', w="DIFFERENT") == "OK"
    assert J('1,5\n', '1,"5"\n') == "FAIL"                        # number is not text
    assert J('', '') == "FAIL" and J(None, '1') == "FAIL" and J('1,2\n', None) == "FAIL"
    assert J("ORA-00942: no table", '1,2') == "FAIL" and J('1,2', "SQL0104N  An unexpected token") == "FAIL"
    assert J('', "SQL3104N  The Export utility is beginning", "INSERT INTO t VALUES (1)") == "OK"
    assert J('1,"a""b"\n', '1,"a""b"\n') == "OK" and J('1,"a "\n', '1,"a"\n') == "FAIL"
    assert J('1,2\n1,2\n', '1,2\n') == "FAIL"
    print("comparison: ok")


if __name__ == "__main__":
    sys.exit({"build": build, "compare": compare, "selftest": selftest}[sys.argv[1] if len(sys.argv) > 1 else "compare"]())
