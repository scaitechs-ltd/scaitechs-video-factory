-- Test files for a throw-away container. All tables and data are invented. Never run them on a real system.
ALTER SESSION SET CURRENT_SCHEMA = mxtest;
@@SCAITECHS_Source_Measurement_ORACLE_v1.0.sql
PROMPT ## WRITE must fail
INSERT INTO maxvars VALUES ('X', 'X');
EXIT
