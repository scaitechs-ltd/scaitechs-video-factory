#!/usr/bin/env bash
# Runs the kit on ONE real database in a throw-away container, with invented tables only.
# Usage: bash run_db_test.sh oracle|db2|mssql      Log: result_<db>.log beside this file.
# Test passwords are for these containers only.
set -u
db="${1:?oracle, db2 or mssql}"; here="$(cd "$(dirname "$0")" && pwd)"; log="$here/result_$db.log"; c="mxkit_$db"; P=Test_12345
[ -e "$log" ] && { echo "$log exists. Move it first."; exit 2; }
trap 'docker rm -f "$c" >/dev/null 2>&1' EXIT
stage() { echo "=== STAGE $1"; }
wait_log() { for _ in $(seq 1 "$2"); do docker logs "$c" 2>&1 | grep -q "$1" && return 0; sleep 5; done; echo "container not ready"; return 1; }
case "$db" in
oracle)
  docker run -d --name "$c" -e ORACLE_PASSWORD=$P -v "$here/oracle:/sql:ro" gvenzl/oracle-free:slim >/dev/null && wait_log "DATABASE IS READY TO USE" 90 || exit 3
  X="docker exec $c sqlplus -s"; M="mxtest/$P@localhost/FREEPDB1"; R="mxread/$P@localhost/FREEPDB1"
  { stage SETUP;    $X / as sysdba @/sql/1_setup.sql
    stage KIT;      $X "$M" @/sql/2_run_kit.sql
    stage CHECK;    $X "$M" @/sql/3_check.sql
    stage READONLY; $X "$R" @/sql/4_readonly.sql
    stage MISSING;  $X "$M" @/sql/5_missing.sql; } >"$log" 2>&1 ;;
db2)
  docker run -d --name "$c" --privileged=true -e LICENSE=accept -e DB2INST1_PASSWORD=$P -e DBNAME=testdb -v "$here/db2:/sql:ro" icr.io/db2_community/db2:latest >/dev/null && wait_log "Setup has completed" 240 || exit 3
  K=/sql/SCAITECHS_Source_Measurement_DB2_v1.0.sql; I="docker exec $c su - db2inst1 -c"
  { stage SETUP;    $I "db2 connect to testdb && db2 -tf /sql/1_setup.sql"
    stage KIT;      $I "db2 connect to testdb && db2 -tf /sql/0_schema.sql && db2 -tf $K"
    stage CHECK;    $I "db2 connect to testdb && db2 -tf /sql/0_schema.sql && db2 -x -tf /sql/3_check.sql"
    stage READONLY; docker exec "$c" su - db2fenc1 -s /bin/bash -c ". ~db2inst1/sqllib/db2profile; db2 connect to testdb && db2 -tf /sql/0_schema.sql && db2 -tf $K; db2 -tf /sql/4_write.sql"
    stage MISSING;  $I "db2 connect to testdb && db2 -tf /sql/0_schema.sql && db2 -tf /sql/5_drop.sql && db2 -tf $K"; } >"$log" 2>&1 ;;
mssql)
  docker run -d --name "$c" -e ACCEPT_EULA=Y -e MSSQL_SA_PASSWORD=$P -v "$here/mssql:/sql:ro" mcr.microsoft.com/mssql/server:2022-latest >/dev/null && wait_log "Recovery is complete" 40 || exit 3
  sleep 8; K=/sql/SCAITECHS_Source_Measurement_SQL_SERVER_v1.0.sql; X="docker exec $c /opt/mssql-tools18/bin/sqlcmd -C -S localhost -W -P $P"
  { stage SETUP;    $X -U sa -d master -i /sql/1_setup.sql
    stage KIT;      $X -U sa -d mxtest -i "$K"
    stage CHECK;    $X -U sa -d mxtest -h -1 -i /sql/3_check.sql
    stage READONLY; $X -U mxread -d mxtest -i "$K"; $X -U mxread -d mxtest -i /sql/4_write.sql
    stage MISSING;  $X -U sa -d mxtest -i /sql/5_drop.sql; $X -U sa -d mxtest -i "$K"; } >"$log" 2>&1 ;;
*) echo "oracle, db2 or mssql"; exit 2 ;;
esac
cat "$log"; python3 "$here/check_log.py" "$db" "$log"
