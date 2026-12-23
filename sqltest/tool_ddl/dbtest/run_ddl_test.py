#!/usr/bin/env python3
"""Database test of the DDL sorter: the ORACLE sample on ORACLE, the converted output on DB2.
Throw-away containers and invented tables only. Exit code 0 = every check passed.
Run it from the folder that holds the tool:  python3 dbtest/run_ddl_test.py"""
import csv, os, re, shlex, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TOOL = os.path.join(ROOT, "SCAITECHS_DDL_Sorter_ORACLE_DB2_v1.0.py")
W = os.path.join(ROOT, "dbtest_result")
PW = "Test_12345"                               # throw-away container only
bad = []


def check(ok, text):
    print(("PASS  " if ok else "FAIL  ") + text, flush=True)
    if not ok:
        bad.append(text)


def must(ok, text, log=""):
    check(ok, text)
    if not ok:
        print(log[-6000:])
        sys.exit(1)


def sh(args, text=None):
    r = subprocess.run(args, input=text, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode, r.stdout + r.stderr


def wait(name, sign, seconds):
    end = time.time() + seconds
    while time.time() < end:
        if sign in sh(["docker", "logs", name])[1]:
            return True
        time.sleep(5)
    return False


def save(name, text):
    with open(os.path.join(W, name), "w", encoding="utf-8", newline="") as h:
        h.write(text)
    return os.path.join(W, name)


def ora(text):
    return sh(["docker", "exec", "-i", "-e", "NLS_LANG=.AL32UTF8", "ddl_ora", "sqlplus", "-s", "-L",
               "zzdemo/%s@//localhost/FREEPDB1" % PW], text)


def db2(text):
    return sh(["docker", "exec", "-i", "ddl_db2", "su", "-", "db2inst1", "-c",
               "cat > /tmp/step.sh; bash /tmp/step.sh < /dev/null"], text)



def steps():
    with open(os.path.join(HERE, "behaviour.txt"), encoding="utf-8") as h:
        for x in h.read().split("\n"):
            if x and not x.startswith("#"):
                kind, rest = x.split("|", 1)
                yield [kind] + (rest.split("|", 2) if kind == "FAIL" else ["", "", rest])


def blocks(out):
    p = re.split(r"@@(\d+)@@", out)
    return {int(p[i]): p[i + 1].strip() for i in range(1, len(p), 2)}


def joined(sql):
    """Turn SELECT a, b into one text column, so that both clients print the same."""
    m = re.match(r"SELECT (.*?) FROM (.*)\Z", sql)
    cols, d, cur = [], 0, ""
    for c in m.group(1):
        d += (c == "(") - (c == ")")
        if c == "," and not d:
            cols.append(cur)
            cur = ""
        else:
            cur += c
    cols.append(cur)
    return "SELECT '#' || %s || '#' FROM %s" % (
        " || '/' || ".join("COALESCE(TRIM(CAST(%s AS VARCHAR(60))), '-')" % c.strip() for c in cols), m.group(2))


def main():
    os.makedirs(W, exist_ok=True)
    os.chmod(W, 0o755)
    sh(["docker", "rm", "-f", "ddl_ora", "ddl_db2"])
    for a in (["--name", "ddl_ora", "-e", "ORACLE_PASSWORD=" + PW, "-v", ROOT + ":/w:ro", "gvenzl/oracle-free:slim"],
              ["--name", "ddl_db2", "--privileged=true", "-e", "LICENSE=accept", "-e", "DB2INST1_PASSWORD=" + PW,
               "-e", "DBNAME=testdb", "icr.io/db2_community/db2:latest"]):
        rc, log = sh(["docker", "run", "-d"] + a)
        must(rc == 0, "container starts: " + a[1], log)
    must(wait("ddl_ora", "DATABASE IS READY TO USE", 600), "ORACLE is ready")

    # ---- ORACLE
    rc, log = sh(["docker", "exec", "ddl_ora", "sqlplus", "-s", "/", "as", "sysdba", "@/w/dbtest/oracle_setup.sql"])
    must(rc == 0 and "ORA-" not in log, "ORACLE: set-up", log)
    rc, log = ora("SELECT 'VERSION ' || banner_full FROM v$version;\nWHENEVER SQLERROR EXIT FAILURE\n"
                  "@/w/sample/sample_oracle.sql\nEXIT\n")
    print(log)
    must(rc == 0 and not re.search(r"ORA-|SP2-|PLS-|compilation errors", log), "ORACLE: the whole sample runs without an error", log)
    with open(os.path.join(ROOT, "SCAITECHS_DDL_Sorter_Metadata_Query_ORACLE_v1.0.sql"), encoding="utf-8") as h:
        q = h.read().replace("maximo.", "zzdemo.").replace("'MAXIMO'", "'ZZDEMO'")
    rc, meta = ora("SET MARKUP CSV ON\nSET FEEDBACK OFF\nSET PAGESIZE 50000\n" + q + "\nEXIT\n")
    must(rc == 0 and "ORA-" not in meta and '"CHECK","ROWS"' in meta, "ORACLE: the metadata query runs", meta)
    meta = save("metadata.csv", meta.strip() + "\n")
    rc, ddl = ora("@/w/dbtest/oracle_export_ddl.sql\nEXIT\n")
    must(rc == 0 and "ORA-" not in ddl and "CREATE TABLE" in ddl, "ORACLE: export of the real DDL", ddl)
    ddl = save("exported.sql", ddl)
    rc, cat = ora("SET PAGESIZE 0 LINESIZE 2000 FEEDBACK OFF TRIMOUT ON\n"
                  "SELECT 'C|' || c.table_name || '|' || c.column_name || '|' || c.column_id || '|' || c.nullable "
                  "FROM user_tab_columns c JOIN user_tables t ON t.table_name = c.table_name;\n"
                  "SELECT 'T|' || table_name || '|' || comments FROM user_tab_comments WHERE comments IS NOT NULL;\n"
                  "SELECT 'M|' || table_name || '|' || column_name || '|' || comments FROM user_col_comments WHERE comments IS NOT NULL;\nEXIT\n")
    ora_cat = set(x.strip() for x in cat.split("\n") if x[1:2] == "|")

    # ---- the tool, on the sample and on the DDL that ORACLE wrote
    runs = [("S1", os.path.join(ROOT, "sample", "sample_oracle.sql"), []),
            ("S2", ddl, []), ("S3", ddl, ["--lob-length", "10M", "--time-zone-agreed"])]
    must(wait("ddl_db2", "Setup has completed", 1200), "DB2 is ready")
    rc, log = db2("db2level\ndb2set DB2CODEPAGE=1208\ndb2 terminate\n")
    print(log)
    results = {}
    for schema, src, opts in runs:
        out = os.path.join(W, schema)
        rc, log = sh([sys.executable, TOOL, src, meta, out, "--replace"] + opts)
        print(log)
        must(rc == 0, schema + ": the tool runs", log)
        stem = os.path.join(out, os.path.splitext(os.path.basename(src))[0])
        with open(stem + "_objects.csv", encoding="utf-8-sig", newline="") as h:
            rows = list(csv.DictReader(h))
        conv = [r for r in rows if r["STATUS"] == "CONVERTED"]
        with open(stem + "_listed.txt", encoding="utf-8") as h:
            print("\n".join(x for x in h.read().split("\n") if x.startswith(("[", "REASON", "    REASON"))))
        with open(stem + "_db2.sql", encoding="utf-8") as h:
            sql = h.read()
        rc, log = db2("cat > /tmp/%s.sql <<'END_OF_FILE'\n%sEND_OF_FILE\ndb2 connect to testdb >/dev/null\n"
                      "db2 set current schema %s >/dev/null\ndb2 -tvsf /tmp/%s.sql\necho RC=$?\n" % (schema, sql, schema, schema))
        print(log)
        m = re.search(r"RC=(\d+)", log)
        must(bool(m) and int(m.group(1)) < 4 and not re.search(r"SQL\d+N|DB2\d+E", log),
             "%s: DB2 accepts every converted statement" % schema, log)
        check(not re.search(r"SQL0?(605|598)W", log), schema + ": no index was skipped by DB2")
        rc, log = db2("db2 connect to testdb >/dev/null\ndb2 -x \"select 'C|' || rtrim(c.tabname) || '|' || c.colname || '|' || "
                      "varchar(c.colno + 1) || '|' || c.nulls from syscat.columns c join syscat.tables t on t.tabschema = c.tabschema "
                      "and t.tabname = c.tabname where t.type = 'T' and c.tabschema = '%s'\"\n"
                      "db2 -x \"select 'T|' || tabname || '|' || remarks from syscat.tables where tabschema = '%s' and remarks is not null\"\n"
                      "db2 -x \"select 'M|' || tabname || '|' || colname || '|' || remarks from syscat.columns where tabschema = '%s' and remarks is not null\"\n"
                      "db2 -x \"select 'O|' || case type when 'V' then 'VIEW' else 'TABLE' end || '|' || tabname from syscat.tables where tabschema = '%s'\"\n"
                      "db2 -x \"select 'O|INDEX|' || indname from syscat.indexes where indschema = '%s'\"\n"
                      "db2 -x \"select 'O|SEQUENCE|' || seqname from syscat.sequences where seqschema = '%s'\"\n" % ((schema,) * 6))
        cat = set(x.strip() for x in log.split("\n") if x[1:2] == "|")
        for kind, text in (("C", "columns, order and NOT NULL are the same as on ORACLE"), ("T", "table comments are the same"),
                           ("M", "column comments are the same")):
            mine = {x for x in cat if x.startswith(kind + "|")}
            check(bool(mine) and mine <= ora_cat, "%s: %s (%d)" % (schema, text, len(mine)))
            for x in sorted(mine - ora_cat):
                print("      only on DB2: " + x)
        tabs = {x.split("|")[1] for x in cat if x.startswith("C|")}
        check(all(x in cat for x in ora_cat if x.startswith("C|") and x.split("|")[1] in tabs), schema + ": no column is missing")
        want = {"O|%s|%s" % (r["OBJECT_TYPE"], r["OBJECT_NAME"]) for r in conv if r["OBJECT_TYPE"] in ("TABLE", "VIEW", "INDEX", "SEQUENCE")}
        check(bool(want) and want <= cat, "%s: every converted object exists on DB2 (%d)" % (schema, len(want)))
        for x in sorted(want - cat):
            print("      missing: " + x)
        results[schema] = {(r["OBJECT_TYPE"], r["OBJECT_NAME"]) for r in conv if r["OBJECT_TYPE"] in ("TABLE", "VIEW", "INDEX", "SEQUENCE")}
    # ORACLE writes ZZ_COPY, made with AS SELECT, as a normal table: S2 may convert it
    odd = (results["S1"] ^ results["S2"]) - {("TABLE", "ZZ_COPY")}
    check(not odd, "S1 and S2 convert the same objects, apart from ZZ_COPY")
    for x in sorted(odd):
        print("      different: %s %s" % x)
    check({("TABLE", "ZZ_DOCUMENT"), ("TABLE", "ZZ_ZONE")} <= results["S3"], "S3: the two options convert the CLOB and the time zone table")

    # ---- the same behaviour on both
    st = list(steps())
    script = "SET PAGESIZE 0 LINESIZE 500 FEEDBACK OFF TRIMOUT ON DEFINE OFF\nALTER SESSION SET NLS_NUMERIC_CHARACTERS = '.,';\n"
    for i, (kind, _, _, sql) in enumerate(st):
        script += "PROMPT @@%d@@\n%s;\n" % (i, joined(sql) if kind == "SHOW" else sql)
    o = blocks(ora(script + "COMMIT;\nEXIT\n")[1])
    for schema in ("S1", "S2"):
        script = "export LANG=C.UTF-8\ndb2 connect to testdb >/dev/null\ndb2 set current schema %s >/dev/null\n" % schema
        for i, (kind, _, _, sql) in enumerate(st):
            script += "echo @@%d@@\ndb2 -x %s\n" % (i, shlex.quote(joined(sql) if kind == "SHOW" else sql))
        d = blocks(db2(script)[1])
        for i, (kind, state, code, sql) in enumerate(st):
            a, b = o.get(i, "no result"), d.get(i, "no result")
            if kind == "SHOW":
                a, b = re.findall(r"#.*#", a), re.findall(r"#.*#", b)
                ok = bool(a) and a == b
            elif kind == "OK":
                ok = "ORA-" not in a and a != "no result" and b != "no result" and not re.search(r"SQL\d+N", b)
            else:
                ok = code in a and "SQLSTATE=" + state in b
            check(ok, "%s: %-4s %s" % (schema, kind, sql))
            if not ok or kind == "SHOW":
                print("      ORACLE: %s\n      DB2:    %s" % (a, b))
    rc, log = db2("db2 connect to testdb >/dev/null\ndb2 -x \"values 'NEXT ' || varchar(next value for s1.zz_reading_seq)\"\n"
                  "db2 -x \"values 'NEXT ' || varchar(next value for s1.zz_small_seq)\"\n")
    check(re.findall(r"NEXT (\d+)", log) == ["41", "5"], "S1: the sequences start at 41 and 5")
    print("\n%s: %d checks failed" % ("RESULT PASS" if not bad else "RESULT FAIL", len(bad)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
