"""Reads the log of run_db_test.sh and gives one verdict. Standard library only.
python3 check_log.py oracle|db2|mssql result.log     Exit 0 only if everything adds up."""
import re, sys, pathlib
STEPS = ["M00","M01","M02","M02B","M03","M04","M05","M06","M07","M08","M09","M10","M11","M12","M13","M14","M15","M16","M17","M18"]
ERR = re.compile(r"\b(ORA-\d{4,5}|SP2-\d{4}|PLS-\d{5}|SQL\d{4,5}N|DB2\d{4,5}E)\b|^(Msg \d+)|^(Sqlcmd: Error)", re.M)
def stages(text):
    parts = re.split(r"^=== STAGE (\w+).*$", text, flags=re.M)
    return dict(zip(parts[1::2], parts[2::2]))
def sections(text):
    p = re.split(r'^\W*## (M\d\dB?|WRITE|End)\b.*$', text, flags=re.M)
    return p[0], list(zip(p[1::2], p[2::2]))
def main(db, path, folder=None):
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="replace").replace("\r", "")
    folder = pathlib.Path(folder or pathlib.Path(__file__).parent / db)
    want = re.findall(r"THEN '(PASS (?:.*?))' ELSE", (folder / "3_check.sql").read_text())
    st, bad = stages(text), []
    for name in ("SETUP", "KIT", "CHECK", "READONLY", "MISSING"):
        if name not in st: bad.append(f"stage {name} did not run")
    e = ERR.search(st.get("SETUP", ""))
    if e: bad.append("SETUP error: " + e.group(0))
    for name, allowed in (("KIT", set()), ("READONLY", {"WRITE"}), ("MISSING", {"M16"})):
        if name not in st: continue
        pre, sec = sections(st[name]); seen = [s for s, _ in sec]
        for s in STEPS + ["End"] + (["WRITE"] if name == "READONLY" else []):
            if seen.count(s) != 1: bad.append(f"{name}: step {s} seen {seen.count(s)} times, expected 1")
        if ERR.search(pre): bad.append(f"{name}: error before the first step: {ERR.search(pre).group(0)}")
        for s, body in sec:
            m = ERR.search(body)
            if m and s not in allowed: bad.append(f"{name}: {s} failed with {m.group(0)}")
            if not m and s in allowed: bad.append(f"{name}: {s} should have failed and did not")
        if name == "MISSING":
            n = len(re.findall(r"MAXINTMSGTRK.*MISSING", dict(sec).get("M00", "")))
            if n != 3: bad.append(f"MISSING: M00 reported {n} missing columns, expected 3")
        print(f"{name}: {len(set(seen) & set(STEPS))} of {len(STEPS)} steps ran, {sum(1 for _, b in sec if ERR.search(b))} with an error, {len(allowed)} expected")
    out = [l.strip().strip('"').rstrip() for l in st.get("CHECK", "").splitlines()]
    ok = [w for w in want if w in out]; no = [w for w in want if "FAIL" + w[4:] in out and w not in ok]
    lost = [w for w in want if w not in ok and w not in no]
    bad += ["check failed: " + w[5:] for w in no] + ["check without a result: " + w[5:] for w in lost]
    print(f"CHECKS: {len(want)} expected = {len(ok)} passed + {len(no)} failed + {len(lost)} without a result")
    if not want or len(want) != len(ok) + len(no) + len(lost): bad.append("the counts do not add up")
    for b in bad: print("PROBLEM", b)
    print("VERDICT", db, "PASSED" if not bad else f"FAILED, {len(bad)} problems")
    return 1 if bad else 0
if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:4]))
