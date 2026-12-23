#!/usr/bin/env bash
# Runs the database test in two throw-away containers on one machine. Invented data only.
# Needs docker, python3 and about 12 GB of free disk. Run from any folder: bash run_db_test.sh
set -u
D="$(cd "$(dirname "$0")" && pwd)"; cd "$D"
rm -f ora_out.txt db2_out.txt db2_log.txt result.txt
python3 db_test.py selftest || exit 1
docker run -d --name sqlt_ora -e TZ=UTC -e ORACLE_PASSWORD=Test_12345 -e APP_USER=extest -e APP_USER_PASSWORD=Test_12345 -v "$D:/sql:ro" gvenzl/oracle-free:slim
docker run -d --name sqlt_db2 --privileged=true -e TZ=UTC -e LICENSE=accept -e DB2INST1_PASSWORD=Test_12345 -e DBNAME=testdb -v "$D:/sql:ro" icr.io/db2_community/db2:latest
for _ in $(seq 1 90); do docker logs sqlt_ora 2>&1 | grep -q "DATABASE IS READY TO USE" && break; sleep 5; done
for _ in $(seq 1 120); do docker logs sqlt_db2 2>&1 | grep -q "Setup has completed" && break; sleep 10; done
# build now, so that "today" in the data is the day of the test
python3 db_test.py build || exit 1
chmod a+rX . ; chmod a+r ./*.sql
docker exec -e NLS_LANG=AMERICAN_AMERICA.AL32UTF8 sqlt_ora sqlplus -s extest/Test_12345@//localhost/FREEPDB1 @/sql/ora_run.sql > ora_out.txt 2>&1
docker exec sqlt_db2 su - db2inst1 -c "export DB2CODEPAGE=1208; db2 connect to testdb; db2 get db cfg for testdb | grep -iE 'compat|code (page|set)|collat'; db2level | grep -i DB2; db2set -all; db2 -tf /sql/db2_run.sql" > db2_log.txt 2>&1
# one block for each case: the exported rows, or the message when there is no export file
python3 - <<'PY'
import re, subprocess
log = open("db2_log.txt", encoding="utf-8", errors="replace").read()
files = subprocess.run(["docker", "exec", "sqlt_db2", "bash", "-c", "for f in /tmp/case_*.del; do echo \"@@FILE $f\"; cat $f; done"], capture_output=True).stdout.decode("utf-8", "replace")
rows = {int(m[1]): m[2] for m in re.finditer(r"@@FILE /tmp/case_(\d+)\.del\n(.*?)(?=@@FILE |\Z)", files, re.S)}
with open("db2_out.txt", "w", encoding="utf-8") as f:
    for m in re.finditer(r"@@CASE (\d+)[^\n]*\n(.*?)(?=@@CASE |\Z)", log, re.S):
        err = re.search(r"SQL(?!3104N|3105N)\d{4,5}N", m[2])
        f.write("@@CASE %s\n%s\n" % (m[1], m[2] if err or int(m[1]) not in rows else rows[int(m[1])]))
PY
echo "--- DB2 settings (varchar2_compat, number_compat and date_compat must be OFF)"; head -30 db2_log.txt
python3 db_test.py compare; rc=$?
[ $rc -ne 0 ] && { echo "--- ORACLE output"; head -c 6000 ora_out.txt; }
docker rm -f sqlt_ora sqlt_db2 >/dev/null
exit $rc
