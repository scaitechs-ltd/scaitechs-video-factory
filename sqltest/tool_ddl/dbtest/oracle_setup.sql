-- Test only, for a throw-away container. Invented user and invented stand-ins for the
-- tables in which Maximo describes itself: only the columns that the export query reads.
WHENEVER SQLERROR EXIT FAILURE
ALTER SESSION SET CONTAINER=FREEPDB1;
CREATE USER zzdemo IDENTIFIED BY "Test_12345" DEFAULT TABLESPACE users QUOTA UNLIMITED ON users;
GRANT CREATE SESSION, CREATE TABLE, CREATE VIEW, CREATE SEQUENCE, CREATE TRIGGER, CREATE PROCEDURE, CREATE SYNONYM, CREATE TYPE TO zzdemo;
CREATE TABLE zzdemo.maxobject (objectname VARCHAR2(30), entityname VARCHAR2(30), userdefined NUMBER, persistent NUMBER, isview NUMBER);
CREATE TABLE zzdemo.maxattribute (objectname VARCHAR2(30), attributename VARCHAR2(50), columnname VARCHAR2(50), userdefined NUMBER, persistent NUMBER);
CREATE TABLE zzdemo.maxview (viewname VARCHAR2(30));
CREATE TABLE zzdemo.maxsysindexes (name VARCHAR2(30), tbname VARCHAR2(30));
CREATE TABLE zzdemo.maxsequence (tbname VARCHAR2(30), name VARCHAR2(30), sequencename VARCHAR2(30));
INSERT INTO zzdemo.maxobject SELECT t, t, 0, 1, 0 FROM (SELECT 'MAXOBJECT' t FROM dual UNION ALL SELECT 'MAXATTRIBUTE' FROM dual UNION ALL SELECT 'MAXVIEW' FROM dual UNION ALL SELECT 'MAXSYSINDEXES' FROM dual UNION ALL SELECT 'MAXSEQUENCE' FROM dual UNION ALL SELECT 'ZZPRODUCT' FROM dual);
INSERT INTO zzdemo.maxobject VALUES ('ZZCONFIGURED', 'zzconfigured', 1, 1, 0);
INSERT INTO zzdemo.maxobject VALUES ('ZZNONPERSISTENT', NULL, 1, 0, 0);
INSERT INTO zzdemo.maxattribute VALUES ('ZZPRODUCT', 'ZZPRODUCTID', 'ZZPRODUCTID', 0, 1);
INSERT INTO zzdemo.maxattribute VALUES ('ZZPRODUCT', 'PRODNUM', 'PRODNUM', 0, 1);
INSERT INTO zzdemo.maxattribute VALUES ('ZZPRODUCT', 'ZZCUSTOM', 'ZZCUSTOM', 1, 1);
INSERT INTO zzdemo.maxattribute VALUES ('ZZCONFIGURED', 'ZZCONFIGUREDID', 'ZZCONFIGUREDID', 1, 1);
INSERT INTO zzdemo.maxattribute VALUES ('ZZCONFIGURED', 'NOTE', 'NOTE', 1, 1);
INSERT INTO zzdemo.maxsysindexes VALUES ('ZZPRODUCT_NDX1', 'ZZPRODUCT');
INSERT INTO zzdemo.maxsequence VALUES ('ZZPRODUCT', 'ZZPRODUCTID', 'ZZPRODUCTSEQ');
COMMIT;
EXIT
