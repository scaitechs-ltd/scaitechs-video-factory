"""Tests for the DDL sorter. Invented names only. Run: python -m unittest discover -s tests"""
import csv, importlib.util, io, os, random, subprocess, sys, tempfile, time, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, "..", "SCAITECHS_DDL_Sorter_ORACLE_DB2_v1.0.py")
SAMPLE = os.path.join(HERE, "..", "sample")
spec = importlib.util.spec_from_file_location("tool", TOOL)
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)


def meta(rows=(), check=None):
    rows = [("DICTIONARY", "TABLE", "MAXOBJECT", "", "0")] + list(rows)
    f = io.StringIO()
    w = csv.writer(f)
    w.writerow(["RECORD_SOURCE", "OBJECT_TYPE", "OBJECT_NAME", "TABLE_NAME", "USERDEFINED"])
    w.writerows(rows)
    w.writerow(["CHECK", "ROWS", len(rows) if check is None else check, "", ""])
    return f.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.addCleanup(self.d.cleanup)

    def path(self, *p):
        return os.path.join(self.d.name, *p)

    def cli(self, ddl, m=None, *args, name="in.sql", out="out"):
        with open(self.path(name), "wb") as h:
            h.write(ddl if isinstance(ddl, bytes) else ddl.encode("utf-8"))
        with open(self.path("m.csv"), "wb") as h:
            m = meta() if m is None else m
            h.write(m if isinstance(m, bytes) else m.encode("utf-8"))
        return subprocess.run([sys.executable, TOOL, self.path(name), self.path("m.csv"), self.path(out), *args],
                              capture_output=True, text=True, encoding="utf-8", errors="replace")

    def run_ok(self, ddl, m=None, *args):
        r = self.cli(ddl, m, *args)
        self.assertEqual(r.returncode, 0, r.stderr)
        with open(self.path("out", "in_db2.sql"), encoding="utf-8") as h:
            db2 = h.read()
        with open(self.path("out", "in_objects.csv"), encoding="utf-8-sig", newline="") as h:
            rows = list(csv.DictReader(h))
        with open(self.path("out", "in_listed.txt"), encoding="utf-8") as h:
            listed = h.read()
        return db2, rows, listed

    def one(self, ddl, *args, m=None):
        self.setUp()
        db2, rows, listed = self.run_ok(ddl, m, *args)
        body = "\n".join(x for x in db2.split("\n") if x and not x.startswith("--"))
        return body, rows

    def converted(self, ddl, want, *args):
        body, rows = self.one(ddl, *args)
        self.assertEqual({r["STATUS"] for r in rows}, {"CONVERTED"}, rows)
        self.assertIn(want, " ".join(body.split()))
        return body, rows

    def listed(self, ddl, why, *args, n=-1):
        body, rows = self.one(ddl, *args)
        self.assertEqual(rows[n]["STATUS"], "LISTED", body)
        self.assertIn(why, rows[n]["REASON"])
        return body, rows


class Types(Base):
    def col(self, typ, want, *a):
        self.converted("CREATE TABLE zz_a (c %s);" % typ, "( c %s )" % want, *a)

    def test_types(self):
        for a, b in [("VARCHAR2(25)", "VARCHAR(25)"), ("VARCHAR2(25 BYTE)", "VARCHAR(25)"),
                     ("VARCHAR2(25 CHAR)", "VARCHAR(25 CODEUNITS32)"), ("NUMBER(15,2)", "DECIMAL(15,2)"),
                     ("NUMBER(31)", "DECIMAL(31)"), ("NUMBER(12,0)", "DECIMAL(12)"), ("CHAR", "CHAR(1)"),
                     ("DATE", "TIMESTAMP(0)"), ("TIMESTAMP", "TIMESTAMP(6)"), ("TIMESTAMP(9)", "TIMESTAMP(9)"),
                     ("RAW(16)", "VARBINARY(16)"), ("VARCHAR2(10) DEFAULT ''", "VARCHAR(10)"),
                     ("DATE DEFAULT SYSDATE NOT NULL", "TIMESTAMP(0) DEFAULT CURRENT TIMESTAMP NOT NULL"),
                     ("NUMBER(5,2) DEFAULT (-1.50)", "DECIMAL(5,2) DEFAULT -1.5"),
                     ("NUMBER(5) DEFAULT NULL", "DECIMAL(5)"),
                     ("VARCHAR2(9) DEFAULT q'[a'b;]'", "VARCHAR(9) DEFAULT 'a''b;'"),
                     ('VARCHAR2(5) COLLATE "USING_NLS_COMP"', "VARCHAR(5)"),
                     ("VARCHAR2(5) CONSTRAINT zz_nn NOT NULL ENABLE", "VARCHAR(5) NOT NULL")]:
            with self.subTest(a):
                self.col(a, b)
        self.col("CLOB", "CLOB(10M)", "--lob-length", "10m")
        self.col("BLOB", "BLOB(2147483647)", "--lob-length", "2G")
        self.col("TIMESTAMP(6) WITH TIME ZONE", "TIMESTAMP(6)", "--time-zone-agreed")

    def test_types_without_a_rule(self):
        for a, why in [("NUMBER", "without a size"), ("NUMBER(38)", "31 digits"), ("NUMBER(32,2)", "31 digits"),
                       ("NUMBER(*,0)", "38 digits"), ("NUMBER(5,-2)", "negative"), ("NUMBER(2,5)", "decimals"),
                       ("INTEGER", "38 digits"), ("FLOAT(126)", "FLOAT"), ("BINARY_DOUBLE", "BINARY_DOUBLE"),
                       ("NVARCHAR2(5)", "NVARCHAR2"), ("LONG", "LONG"), ("XMLTYPE", "XMLTYPE"), ("CLOB", "length"),
                       ("TIMESTAMP WITH TIME ZONE", "time zone"), ("TIMESTAMP WITH LOCAL TIME ZONE", "LOCAL"),
                       ("CHAR(256)", "longer"), ("VARCHAR2(32767)", "longer"), ("VARCHAR2(9000 CHAR)", "longer"),
                       ("zz_owntype", "ZZ_OWNTYPE"), ("NUMBER(5) DEFAULT 1.5", "exactly"),
                       ("NUMBER(2) DEFAULT 100", "exactly"), ("NUMBER(5) DEFAULT 'x'", "not a text"),
                       ("VARCHAR2(3) DEFAULT 'abcd'", "longer than the column"),
                       ("VARCHAR2(1) DEFAULT '\u00e9'", "UTF-8 bytes"), ("DATE DEFAULT SYSDATE+1", "default"),
                       ("DATE DEFAULT TRUNC(SYSDATE)", "default"), ("VARCHAR2(30) DEFAULT USER", "default"),
                       ("NUMBER(9) DEFAULT zz_s.NEXTVAL", "default"), ("NUMBER(9) DEFAULT ON NULL 1", "ON NULL"),
                       ("NUMBER(9) GENERATED ALWAYS AS IDENTITY", "identity"),
                       ("VARCHAR2(5) DEFAULT N'a'", "default"), ("VARCHAR2(9) DEFAULT 'a\nb'", "line break"),
                       ("DATE DEFAULT SYSTIMESTAMP", "default")]:
            with self.subTest(a):
                self.listed("CREATE TABLE zz_a (c %s);" % a, why)


class Tables(Base):
    def test_keys_become_bigint_and_not_null(self):
        body, _ = self.converted("CREATE TABLE zz_a (id NUMBER(10), b NUMBER(18), c NUMBER(9), PRIMARY KEY (id));"
                                 "CREATE TABLE zz_b (x NUMBER(10));"
                                 "ALTER TABLE zz_b ADD CONSTRAINT zz_f FOREIGN KEY (x) REFERENCES zz_a;",
                                 "id BIGINT NOT NULL")
        self.assertIn("b  DECIMAL(18)", body)
        self.assertIn("x BIGINT", body)

    def test_storage_goes(self):
        self.converted('CREATE TABLE "OWN"."ZZ_A" ("ID" NUMBER(9) NOT NULL ENABLE, "D" VARCHAR2(9 BYTE) COLLATE '
                       '"USING_NLS_COMP", CONSTRAINT "ZZ_P" PRIMARY KEY ("ID") USING INDEX PCTFREE 10 INITRANS 2 '
                       'MAXTRANS 255 COMPUTE STATISTICS STORAGE(INITIAL 65536 NEXT 1048576 BUFFER_POOL DEFAULT) '
                       'TABLESPACE "USERS" ENABLE) DEFAULT COLLATION "USING_NLS_COMP" SEGMENT CREATION DEFERRED '
                       'PCTFREE 10 PCTUSED 40 INITRANS 1 MAXTRANS 255 NOCOMPRESS LOGGING TABLESPACE "USERS" ;',
                       "CREATE TABLE zz_a ( id DECIMAL(9) NOT NULL, d VARCHAR(9), CONSTRAINT zz_p PRIMARY KEY (id) );")

    def test_parts_without_a_rule(self):
        for tail, why in [("(a NUMBER(5)) PARTITION BY HASH (a) PARTITIONS 4", "partitioned"),
                          ("(a NUMBER(5) PRIMARY KEY) ORGANIZATION INDEX", "special way"),
                          ("(a NUMBER(5) UNIQUE DEFERRABLE)", "DEFERRABLE"),
                          ("(a NUMBER(5) CHECK (a > 0) DISABLE)", "DISABLED"),
                          ("(a NUMBER(5) NOT NULL ENABLE NOVALIDATE)", "NOVALIDATE"),
                          ("(a NUMBER(5), b NUMBER(5) AS (a*2))", "calculated"),
                          ("(a NUMBER(5), a DATE)", "twice"), ("(a NUMBER(5)) SOMETHING NEW", "SOMETHING"),
                          ("(a NUMBER(5) UNIQUE)", "without a name"),
                          ("(a VARCHAR2(20000), b VARCHAR2(20000))", "32677"),
                          ("(a NUMBER(5), CHECK (LENGTH(a) > 1))", "LENGTH"), ("(a NUMBER(5) CHECK (a = '1'))", "kinds"),
                          ("(a VARCHAR2(5) CHECK (a <> ''))", "empty text"),
                          ("(a VARCHAR2(5) CHECK (a > 'b'))", "order of texts"),
                          ("(a NUMBER(5) CHECK (%sa > 1%s))" % ("(" * 900, ")" * 900), "brackets")]:
            with self.subTest(why):
                self.listed("CREATE TABLE zz_a %s;" % tail, why)

    def test_unique_with_empty_values(self):
        self.converted("CREATE TABLE zz_a (a NUMBER(5), CONSTRAINT zz_u UNIQUE (a));",
                       "CREATE UNIQUE INDEX zz_u ON zz_a (a) EXCLUDE NULL KEYS;")
        body, _ = self.converted("CREATE TABLE zz_a (a NUMBER(5) NOT NULL, b DATE, CONSTRAINT zz_u UNIQUE (a, b));",
                                 "CREATE UNIQUE INDEX zz_u ON zz_a (a, b);")
        self.assertNotIn("EXCLUDE", body)

    def test_key_and_index_with_one_name(self):
        self.listed("CREATE INDEX zz_u ON zz_a (b);CREATE TABLE zz_a (a DATE, b DATE, CONSTRAINT zz_u UNIQUE (a));", "same name")

    def test_later_change_takes_the_table_out(self):
        base = "CREATE TABLE zz_a (a NUMBER(5) NOT NULL);\nCREATE INDEX zz_i ON zz_a (a);\n"
        for x in ("ALTER TABLE zz_a ADD (b DATE);", "ALTER TABLE zz_a MODIFY (a NUMBER(7));", "DROP TABLE zz_a;",
                  "RENAME zz_a TO zz_b;", "ALTER TABLE zz_a DROP COLUMN a;", "ALTER TABLE zz_a DISABLE CONSTRAINT q;",
                  "ALTER TABLE zz_a ADD b DATE"):
            with self.subTest(x):
                body, rows = self.one(base + x)
                self.assertEqual([r["STATUS"] for r in rows], ["LISTED"] * 3)
                self.assertEqual(body, "")
        body, rows = self.one("DROP TABLE zz_a;\n" + base)
        self.assertEqual([r["STATUS"] for r in rows], ["LISTED", "CONVERTED", "CONVERTED"])

    def test_same_name_twice(self):
        _, rows = self.one("CREATE TABLE zz_a (a NUMBER(5));CREATE TABLE \"ZZ_A\" (a DATE);")
        self.assertEqual([r["STATUS"] for r in rows], ["LISTED"] * 2)

    def test_foreign_keys(self):
        a = "CREATE TABLE zz_a (a NUMBER(5) PRIMARY KEY, b NUMBER(5), CONSTRAINT zz_fa FOREIGN KEY (b) REFERENCES zz_b%s);"
        b = "CREATE TABLE zz_b (a NUMBER(5) PRIMARY KEY, b NUMBER(5), CONSTRAINT zz_fb FOREIGN KEY (b) REFERENCES zz_a%s);"
        self.converted(a % "" + b % "", "ADD CONSTRAINT zz_fa FOREIGN KEY (b) REFERENCES zz_b;")
        body, rows = self.one(a % " ON DELETE CASCADE" + b % " ON DELETE CASCADE")
        self.assertEqual(body, "")
        self.listed("CREATE TABLE zz_c (a NUMBER(5) REFERENCES zz_nowhere (a));", "ZZ_NOWHERE")
        self.listed("CREATE TABLE zz_p (a NUMBER(5), CONSTRAINT zz_u UNIQUE (a));"
                    "CREATE TABLE zz_c (a NUMBER(5) REFERENCES zz_p (a));", "primary or unique")

    def test_names(self):
        self.converted('CREATE TABLE "zz Mixed" ("Order" NUMBER(5), "ORDER" NUMBER(5), a$b# NUMBER(5), "\u00c4" DATE);',
                       'CREATE TABLE "zz Mixed" ( "Order" DECIMAL(5), "ORDER" DECIMAL(5), a$b# DECIMAL(5), "\u00c4" TIMESTAMP(0) );')
        self.listed('CREATE TABLE "zz\nx" (a DATE);', "control")


class Others(Base):
    A = "CREATE TABLE zz_a (a NUMBER(12) NOT NULL, t VARCHAR2(9), d DATE, CONSTRAINT zz_p PRIMARY KEY (a));\n"

    def test_index(self):
        self.converted(self.A + "CREATE UNIQUE INDEX zz_i ON zz_a (t, d);", "ON zz_a (t, d) EXCLUDE NULL KEYS;")
        self.converted(self.A + "CREATE UNIQUE INDEX zz_i ON zz_a (t, a);", "ON zz_a (t, a);")
        for x, why in [("INDEX zz_i ON zz_a (a)", "Not needed"), ("INDEX zz_i ON zz_a (UPPER(t))", "calculation"),
                       ("BITMAP INDEX zz_i ON zz_a (t)", "bitmap"), ("INDEX zz_i ON zz_a (t) LOCAL", "partitioned"),
                       ("INDEX zz_i ON zz_a (nope)", "NOPE"), ("UNIQUE INDEX zz_i ON zz_a (t DESC)", "DESC"),
                       ("INDEX zz_i ON zz_a (t) INDEXTYPE IS CTXSYS.CONTEXT", "INDEXTYPE"),
                       ("INDEX zz_i ON zz_a (a+1)", "calculation"), ("INDEX zz_i ON zz_other (a)", "ZZ_OTHER")]:
            with self.subTest(x):
                self.listed(self.A + "CREATE %s;" % x, why)

    def test_sequence(self):
        self.converted("CREATE SEQUENCE zz_s;", "START WITH 1 INCREMENT BY 1 MINVALUE 1 NO MAXVALUE CACHE 20")
        for x, why in [("CYCLE MAXVALUE 9", "CYCLE"), ("INCREMENT BY -1", "down"), ("MAXVALUE 99999999999999999999", "BIGINT"),
                       ("START WITH 5 MAXVALUE 4", "fit"), ("SCALE", "SCALE"), ("SESSION", "SESSION")]:
            with self.subTest(x):
                self.listed("CREATE SEQUENCE zz_s %s;" % x, why)

    def test_view(self):
        self.converted("CREATE VIEW zz_v2 AS SELECT b FROM zz_v1;" + self.A +
                       "CREATE OR REPLACE FORCE EDITIONABLE VIEW zz_v1 (\"B\") AS SELECT x.a \"B\" FROM zz_a x "
                       "WHERE x.t IN ('p','q') OR d IS NOT NULL AND a BETWEEN 1 AND 2;",
                       "WHERE t IN ('p', 'q') OR d IS NOT NULL AND a BETWEEN 1 AND 2;")
        for q, why in [("SELECT * FROM zz_a", "view"), ("SELECT a, a+1 b FROM zz_a", "calculation"),
                       ("SELECT DISTINCT a FROM zz_a", "Compare rows"), ("SELECT a FROM zz_a ORDER BY a", "ORDER"),
                       ("SELECT a FROM zz_a WHERE ROWNUM < 5", "ROWNUM"), ("SELECT a FROM zz_a, zz_b", ","),
                       ("SELECT a FROM zz_a x JOIN zz_b y ON x.a = y.a", "JOIN"), ("SELECT a FROM zz_a WITH READ ONLY", "READ ONLY"),
                       ("SELECT a FROM zz_a WHERE d > SYSDATE", "SYSDATE"), ("SELECT a FROM zz_a WHERE a(+) = 1", "("),
                       ("SELECT a FROM zz_a WHERE t = ''", "empty text"), ("SELECT a FROM zz_a@far", "link"),
                       ("SELECT a FROM zz_a WHERE a = 1 UNION SELECT a FROM zz_a", "UNION"),
                       ("SELECT a FROM zz_a WHERE a = 1.5e3", "number"), ("SELECT SYSDATE FROM zz_a", "SYSDATE")]:
            with self.subTest(q):
                self.listed(self.A + "CREATE VIEW zz_v AS %s;" % q, why)

    def test_comment(self):
        self.listed(self.A + "COMMENT ON TABLE zz_a IS '%s';" % ("x" * 255), "254")
        self.listed(self.A + "COMMENT ON TABLE zz_a IS '';", "empty")
        self.listed(self.A + "COMMENT ON COLUMN zz_a.nope IS 'x';", "NOPE")
        self.listed(self.A + "COMMENT ON TABLE zz_a IS 'one;\n-- two';", "line break")
        self.converted(self.A + "COMMENT ON COLUMN zz_a.t IS 'caf\u00e9; -- /* no */';", "'caf\u00e9; -- /* no */';")

    def test_code_never_converted(self):
        for x in ("CREATE OR REPLACE EDITIONABLE TRIGGER zz_t BEFORE INSERT ON zz_a BEGIN NULL; END;\n/",
                  "CREATE PACKAGE BODY zz_t AS END;\n/", "CREATE PROCEDURE zz_t AS BEGIN NULL; END;\n/",
                  "CREATE TYPE zz_t AS OBJECT (a NUMBER(5));\n/", "CREATE FUNCTION zz_t RETURN NUMBER IS BEGIN RETURN 1; END;\n/",
                  "DECLARE x NUMBER; BEGIN NULL; END;\n/", "<<l>> BEGIN NULL; END;\n/"):
            with self.subTest(x):
                body, rows = self.one(x)
                self.assertEqual((body, len(rows), rows[0]["STATUS"]), ("", 1, "LISTED"))

    def test_schemas(self):
        self.assertEqual(self.cli('CREATE TABLE a.zz_a (a DATE);CREATE TABLE b.zz_b (a DATE);').returncode, 2)
        self.setUp()
        db2, rows, _ = self.run_ok('CREATE TABLE a.zz_a (a DATE);CREATE TABLE b.zz_b (a DATE);', None, "--owner", "a")
        self.assertEqual([r["STATUS"] for r in rows], ["CONVERTED", "LISTED"])


class Classes(Base):
    M = [("DICTIONARY", "TABLE", "ZZSTD", "", "0"), ("DICTIONARY", "TABLE", "ZZCONF", "", "1"), ("DICTIONARY", "COLUMN", "A", "ZZSTD", "0"),
         ("DICTIONARY", "COLUMN", "C", "ZZSTD", "1"), ("DICTIONARY", "VIEWNAME", "ZZVIEW", "", ""), ("DICTIONARY", "INDEX", "ZZSTD_I", "ZZSTD", ""),
         ("DICTIONARY", "SEQUENCE", "ZZCONFSEQ", "ZZCONF", ""), ("DATABASE", "TABLE", "ZZ_LOST", "", ""), ("DATABASE", "INDEX", "ZZ_PK", "", "")]

    def test_classes(self):
        _, rows, listed = self.run_ok(
            "CREATE TABLE zzstd (a NUMBER, c DATE, hot DATE, rowstamp DATE);CREATE TABLE zzconf (a DATE);"
            "CREATE VIEW zzview AS SELECT a FROM zzstd;CREATE INDEX zzstd_i ON zzstd (a);CREATE INDEX zz_x ON zzstd (hot);"
            "CREATE SEQUENCE zzconfseq;ALTER TABLE zzstd ADD CONSTRAINT zz_pk PRIMARY KEY (a);COMMENT ON TABLE zzconf IS 'x';GRANT SELECT ON zzstd TO zz_r;"
            "CREATE TRIGGER zzstd_t BEFORE UPDATE ON zzstd BEGIN NULL; END;\n/\nCREATE TABLE zz_u (a DATE);", meta(self.M))
        self.assertEqual([r["CLASS"][:4] for r in rows],
                         ["STAN", "CONF", "STAN", "STAN", "UNKN", "CONF", "STAN", "CONF", "STAN", "UNKN", "UNKN"])
        self.assertEqual([r["STATUS"] for r in rows], ["LISTED"] * 10 + ["CONVERTED"])
        self.assertIn("does not know these columns: HOT.", rows[0]["NOTES"])
        self.assertIn("ROWSTAMP", rows[9]["REASON"])
        with open(self.path("out", "in_summary.txt"), encoding="utf-8") as h:
            s = h.read()
        self.assertIn("without a script in this file: 1 ", s)
        self.assertIn("TABLE ZZ_LOST", s)

    def test_bad_metadata_is_refused(self):
        good = meta(self.M)
        for m in ("", "a,b\n1,2\n", meta(self.M, 3), good.replace("MAXOBJECT", "OTHER"), good.replace("CHECK,ROWS", "DICTIONARY,INDEX"),
                  good.replace("ZZCONF,,1", "ZZCONF,,"), good[:len(good) // 2], good + 'x,"y'):
            with self.subTest(m[:30]):
                r = self.cli("CREATE TABLE zz_a (a DATE);", m)
                self.assertEqual(r.returncode, 2, r.stdout)
                self.assertFalse(os.path.exists(self.path("out")))

    def test_metadata_forms(self):
        for m in (meta(self.M).replace(",", ";"), meta(self.M).encode("utf-8-sig"), "\n\n" + meta(self.M), meta(self.M).encode("utf-16")):
            self.setUp()
            self.assertEqual(self.cli("CREATE TABLE zz_a (a DATE);", m).returncode, 0)


class Reading(Base):
    X = "CREATE TABLE zz_a (a DATE);"

    def test_encodings(self):
        s = "CREATE TABLE zz_a (a VARCHAR2(9) DEFAULT 'caf\u00e9');\r\nCREATE SEQUENCE zz_s;\r\n"
        for enc in ("utf-8", "utf-8-sig", "cp1252", "utf-16"):
            with self.subTest(enc):
                self.setUp()
                db2, rows, _ = self.run_ok(s.encode(enc))
                self.assertIn("'caf\u00e9'", db2)
                self.assertNotIn("\r", db2)
                self.assertEqual((len(rows), rows[1]["LINE_FROM"]), (2, "2"))
        self.assertEqual(self.cli(s.encode("utf-16-le"), out="o2").returncode, 2)

    def test_empty(self):
        for x in ("", "\n \n", "-- only a comment\n/* x */;\n/\n"):
            r = self.cli(x)
            self.assertEqual(r.returncode, 2)
            self.assertFalse(os.path.exists(self.path("out")))

    def test_no_end(self):
        for x, n in [(self.X[:-1], 1), (self.X + "CREATE TABLE zz_b (a VARCHAR2(5) DEFAULT 'x);\nCREATE TABLE zz_c (a DATE);", 2),
                     (self.X + "/* no end CREATE TABLE zz_b (a DATE);", 2), (self.X + 'CREATE TABLE "zz_b (a DATE);', 2),
                     (self.X + "CREATE TABLE zz_b (a VARCHAR2(9) DEFAULT q'[x');", 2),
                     ("CREATE TABLE zz_b (a DATE)\nCREATE TABLE zz_c (a DATE)\n" + self.X, 3),
                     ("CREATE TRIGGER zz_t BEFORE INSERT ON zz_a BEGIN NULL; END;\n" + self.X, 2)]:
            with self.subTest(x):
                body, rows = self.one(x)
                self.assertEqual(len(rows), n)
                self.assertEqual(sum(r["STATUS"] == "LISTED" for r in rows), n if x == self.X[:-1] else n - 1)
        body, rows = self.one(self.X[:-1] + "\n/\n")
        self.assertEqual(rows[0]["STATUS"], "CONVERTED")

    def test_rubbish_is_listed(self):
        body, rows = self.one(self.X + "\nHELLO there;\n)(;\n12 13;\n~~ \u20ac;\nSELECT ';' FROM dual;\nREM it's\n@other.sql\n" +
                              "CREATE;\nCREATE TABLE;\nALTER TABLE;\nCREATE TABLE .;\nCOMMENT ON;\nGRANT;\nDROP;")
        self.assertEqual(len(rows), 15)
        self.assertEqual(sum(r["STATUS"] == "CONVERTED" for r in rows), 1)

    def test_prompt_line_does_not_hide_a_statement(self):
        _, rows = self.one("PROMPT -----\nCREATE TABLE zz_a (a DATE);\nREM ---\nCREATE TABLE zz_b (a DATE);\nSET X -\n Y\n" + "CREATE SEQUENCE zz_s;")
        self.assertEqual([r["STATUS"][0] for r in rows], list("LCLCLC"))

    def test_huge_line_and_many(self):
        t = time.time()
        text = "x" * 3000000
        cols = ", ".join("c%d NUMBER(5)" % i for i in range(1000))
        s = "COMMENT ON TABLE zz_a IS '" + text + "'; CREATE TABLE zz_w (" + cols + "); " + self.X
        s += "".join("CREATE TABLE zz_t%d (a NUMBER(12) PRIMARY KEY, b VARCHAR2(10));" % i for i in range(5000))
        s += "".join("CREATE VIEW zz_v%d AS SELECT a FROM zz_v%d;" % (i, i + 1) for i in range(400))
        s += "CREATE VIEW zz_v400 AS SELECT a FROM zz_a;"
        _, rows, _ = self.run_ok(s)
        self.assertEqual(sum(r["STATUS"] == "CONVERTED" for r in rows), 5000 + 400 + 3)
        self.assertLess(time.time() - t, 60)

    def test_files_are_safe(self):
        self.assertEqual(self.cli(self.X).returncode, 0)
        self.assertEqual(self.cli(self.X).returncode, 2)
        self.assertEqual(self.cli(self.X, None, "--replace").returncode, 0)
        r = self.cli(self.X, None, "--replace", name="q_db2.sql", out=".")
        self.assertEqual(r.returncode, 0)
        os.link(self.path("q_db2.sql"), self.path("q_db2_db2.sql")) if not os.path.exists(self.path("q_db2_db2.sql")) else None
        os.remove(self.path("q_db2_db2.sql"))
        os.link(self.path("q_db2.sql"), self.path("q_db2_db2.sql"))
        r = self.cli(self.X, None, "--replace", name="q_db2.sql", out=".")
        self.assertEqual(r.returncode, 2)
        with open(self.path("q_db2.sql")) as h:
            self.assertEqual(h.read(), self.X)
        self.assertEqual(self.cli(self.X, None, "--lob-length", "3G", out="z").returncode, 2)

    def test_no_network_and_query(self):
        with open(TOOL, encoding="utf-8") as h:
            s = h.read()
        imports = {x.split()[1] for x in s.split("\n") if x.startswith(("import ", "from "))}
        self.assertEqual(imports, {"argparse", "bisect", "csv", "io", "os", "re", "sys"})
        with open(os.path.join(HERE, "..", "SCAITECHS_DDL_Sorter_Metadata_Query_ORACLE_v1.0.sql"), encoding="utf-8") as h:
            self.assertEqual(h.read(), T.QUERY)

    def test_broken_count_stops(self):
        with open(self.path("in.sql"), "w") as h:
            h.write(self.X * 2 + "HELLO;")
        with open(self.path("m.csv"), "w") as h:
            h.write(meta())
        real, err = T.split, sys.stderr
        def lossy(t):
            u, g = real(t)
            if "HELLO" in t:
                return u[:-1], g[:-2] + [(g[-2][0], len(t))]
            return u, g
        T.split, sys.stderr = lossy, io.StringIO()
        try:
            self.assertEqual(T.main([self.path("in.sql"), self.path("m.csv"), self.path("out")]), 1)
        finally:
            T.split, sys.stderr = real, err
        self.assertFalse(os.path.exists(self.path("out")))


class Review(Base):
    """Faults found by the independent review, each with its smallest example."""
    A = "CREATE TABLE zz_a (a NUMBER(5) NOT NULL, b NUMBER(5), t VARCHAR2(9), c CHAR(9));\n"

    def status(self, ddl, *args, m=None):
        body, rows = self.one(ddl, *args, m=m)
        return [r["STATUS"][0] for r in rows], rows, body

    def test_blanks_at_the_end_of_a_text(self):
        for x in ("t = c", "t <> 'N '", "t IN ('Y', 'N ')"):
            with self.subTest(x):
                self.listed("CREATE TABLE zz_a (t VARCHAR2(9), c CHAR(9), CHECK (%s));" % x, "blank")
        self.converted("CREATE TABLE zz_a (c CHAR(9), CHECK (c = 'N '));", "CHECK (c = 'N ')")
        _, rows = self.converted("CREATE TABLE zz_a (t VARCHAR2(9), CHECK (t = 'N'));", "CHECK (t = 'N')")
        self.assertIn("ignores blanks", rows[0]["NOTES"])
        _, rows = self.converted("CREATE TABLE zz_a (t VARCHAR2(9) PRIMARY KEY);", "PRIMARY KEY (t)")
        self.assertIn("ignores blanks", rows[0]["NOTES"])

    def test_oracle_value_with_the_name_of_a_column(self):
        t = 'CREATE TABLE zz_a ("USER" VARCHAR2(9), "ROWNUM" NUMBER(5));'
        self.listed(t + "CREATE VIEW zz_v AS SELECT user FROM zz_a;", "USER")
        self.listed(t + 'CREATE VIEW zz_v AS SELECT "USER" FROM zz_a WHERE rownum < 5;', "ROWNUM")
        self.converted(t + 'CREATE VIEW zz_v AS SELECT "USER" FROM zz_a WHERE "ROWNUM" < 5;', 'WHERE "ROWNUM" < 5')
        self.converted('CREATE TABLE zz_a ("TRUE" NUMBER(1));CREATE VIEW zz_v AS SELECT "TRUE" t FROM zz_a;', 'SELECT "TRUE" FROM')

    def test_public_synonym_and_other_schema_are_other_name_spaces(self):
        st, rows, _ = self.status("CREATE TABLE zz_a (a DATE);CREATE PUBLIC SYNONYM zz_a FOR zz_a;DROP PUBLIC SYNONYM zz_a;")
        self.assertEqual((st, rows[2]["OBJECT_NAME"]), (list("CLL"), "ZZ_A"))
        st, _, _ = self.status("CREATE TABLE a.zz_a (a DATE);CREATE TABLE b.zz_a (a DATE);", "--owner", "A")
        self.assertEqual(st, list("CL"))

    def test_listed_foreign_key_leaves_table_and_index(self):
        st, rows, body = self.status(self.A + "CREATE INDEX zz_i ON zz_a (a);ALTER TABLE zz_a ADD CONSTRAINT zz_u UNIQUE (a) "
                                     "ADD CONSTRAINT zz_f FOREIGN KEY (b) REFERENCES zz_no (b);")
        self.assertEqual(st, list("CCL"))
        self.assertIn("CREATE INDEX zz_i", body)
        self.assertIn("Entry 3 adds a rule", rows[0]["NOTES"])
        st, rows, _ = self.status(self.A + "ALTER TABLE zz_a MODIFY (b NOT NULL NOVALIDATE);")
        self.assertIn("Entry 2 adds a rule", rows[0]["NOTES"])

    def test_one_index_name_on_two_tables(self):
        self.assertEqual(self.status("CREATE TABLE zz_a (a DATE, CONSTRAINT zz_u UNIQUE (a));CREATE TABLE zz_b (a DATE);"
                                     "CREATE INDEX zz_u ON zz_b (a);")[0], list("LCC"))

    def test_class_of_an_index(self):
        m = meta([("DICTIONARY", "TABLE", "ZZSTD", "", "0"), ("DICTIONARY", "INDEX", "ZZSTD_N", "ZZSTD", ""),
                  ("DICTIONARY", "INDEX", "ZZ_OLD_N", "ZZ_B", "")])
        _, rows, _ = self.status("CREATE TABLE zz_b (a DATE);CREATE INDEX zzstd_n ON zz_b (a);CREATE INDEX zz_old_n ON zz_b (a);"
                                 "CREATE INDEX zzstd_n2 ON zzstd (a);DROP INDEX zzstd_n;", m=m)
        self.assertEqual([(r["CLASS"], r["STATUS"][0]) for r in rows],
                         [("UNKNOWN", "C"), ("UNKNOWN", "L"), ("UNKNOWN", "C"), ("UNKNOWN", "L"), ("STANDARD", "L")])
        self.assertIn("another table", rows[1]["REASON"])

    def test_columns_of_standard_tables(self):
        m = meta([("DICTIONARY", "TABLE", "ZZSTD", "", "0"), ("DICTIONARY", "COLUMN", "A", "ZZSTD", "0"),
                  ("DICTIONARY", "TABLE", "ZZBARE", "", "0")])
        _, rows, _ = self.status('CREATE TABLE zzstd (a DATE, "a" DATE);CREATE TABLE zzbare (a DATE);', m=m)
        self.assertIn("does not know these columns: a.", rows[0]["NOTES"])
        self.assertIn("were not checked", rows[1]["NOTES"])

    def test_limits(self):
        self.converted("CREATE TABLE zz_a (t VARCHAR2(400) DEFAULT '%s');" % ("x" * 252), "DEFAULT 'xxx")
        self.listed("CREATE TABLE zz_a (t VARCHAR2(400) DEFAULT '%s');" % ("x" * 253), "254")
        self.listed("CREATE SEQUENCE zz_s INCREMENT BY 10000000000000000000;", "BIGINT")
        self.listed('CREATE TABLE zz_a ("A " DATE, a DATE);', "ends with a blank")
        _, rows = self.converted("CREATE TABLE zz_a (%s);" % ", ".join("c%d NUMBER(1)" % i for i in range(501)), "c500")
        self.assertIn("8 KB", rows[0]["NOTES"])
        self.converted("CREATE TABLE zz_\u00df (a DATE);", 'CREATE TABLE "ZZ_\u00df"')

    def test_set_null_with_one_column_that_cannot_be_empty(self):
        self.listed("CREATE TABLE zz_p (a NUMBER(5), b NUMBER(5), PRIMARY KEY (a, b));CREATE TABLE zz_c (a NUMBER(5) NOT NULL, "
                    "b NUMBER(5), CONSTRAINT zz_f FOREIGN KEY (a, b) REFERENCES zz_p ON DELETE SET NULL);", "SET NULL")

    def test_notes(self):
        _, rows = self.one(
            "CREATE TABLE zz_a (d TIMESTAMP DEFAULT SYSDATE, a NUMBER(12) PRIMARY KEY);CREATE VIEW zz_v AS SELECT d FROM zz_a;"
            "CREATE TRIGGER zz_t INSTEAD OF INSERT ON zz_v BEGIN NULL; END;\n/\n")
        self.assertIn("parts of a second", rows[0]["NOTES"])
        self.assertIn("more digits", rows[0]["NOTES"])
        self.assertIn("ZZ_T on this view", rows[1]["NOTES"])

    def test_summary_is_honest(self):
        r = self.cli("CREATE TABLE a.zz_a (a DATE);CREATE TABLE a.zz_a (a DATE);", None, "--owner", "typo")
        self.assertEqual(r.returncode, 0)
        for x in ("ATTENTION: no statement names the schema TYPO", "SCHEMA read as Maximo: TYPO", "unknown 1", "DB2 cuts it",
                  "not connected with IBM, Oracle or Microsoft", "INPUT 2 = CONVERTED 0 + LISTED 2"):
            self.assertIn(x, r.stdout)
        with open(self.path("out", "in_listed.txt"), encoding="utf-8") as h:
            self.assertIn("No warranty", h.read())


class Fuzz(Base):
    def test_damaged_input_never_breaks_the_count(self):
        with open(os.path.join(SAMPLE, "sample_oracle.sql"), encoding="utf-8") as h:
            s = h.read()
        m = T.read_meta(os.path.join(SAMPLE, "sample_metadata.csv"), None)
        rnd = random.Random(23)
        bits = ["'", '"', ";", "\n/\n", "/*", "*/", "--", "(", ")", ",", "q'[", "\n", " CREATE TABLE ", "\nCREATE TABLE ", ".", "@", "N'",
                " NULL ", " DISABLE ", " ADD ", "\u00e9", "&x", "ZZ_PARENT"]
        for k in range(int(os.environ.get("FUZZ", "1500"))):
            t = s
            for _ in range(rnd.randint(1, 6)):
                a = rnd.randrange(len(t))
                b = a + rnd.choice([0, 0, 1, 3, 40, 400])
                t = t[:a] + rnd.choice(bits + [""] * 5) + t[b:]
            try:
                job = T.Job(t, m, T.Opts(), "OWN")
                db2, n = T.write_db2(job, "x")
                lst, nl = T.write_listed(job, "x")
                obj = T.write_objects(job)
                _, c, l = T.write_summary(job, "x", "", n)
                self.assertEqual(T.self_check(job, db2, n, lst, nl, obj, c, l), [], t)
            except Exception:
                print("CASE", k)
                raise


if __name__ == "__main__":
    unittest.main()
