WHENEVER SQLERROR CONTINUE
SET PAGESIZE 100 LINESIZE 160 FEEDBACK ON
ALTER SESSION SET CONTAINER=FREEPDB1;
CREATE USER maximo IDENTIFIED BY "Test_12345" QUOTA UNLIMITED ON users;
ALTER USER maximo DEFAULT TABLESPACE users;
GRANT CREATE SESSION, CREATE TABLE TO maximo;
-- invented stand-ins for the tables in which Maximo describes itself
CREATE TABLE maximo.maxobject (objectname VARCHAR2(30), entityname VARCHAR2(30), userdefined NUMBER, persistent NUMBER);
CREATE TABLE maximo.maxattribute (objectname VARCHAR2(30), attributename VARCHAR2(50), userdefined NUMBER, persistent NUMBER, maxtype VARCHAR2(8), length NUMBER, scale NUMBER);
CREATE TABLE maximo.asset (assetnum VARCHAR2(25));
CREATE TABLE maximo.zz_conf (id NUMBER);
CREATE TABLE maximo.zz_dropped (id NUMBER);
DROP TABLE maximo.zz_dropped;
INSERT INTO maximo.maxobject VALUES ('ASSET','ASSET',0,1);
INSERT INTO maximo.maxobject VALUES ('MAXOBJECT','MAXOBJECT',0,1);
INSERT INTO maximo.maxobject VALUES ('MAXATTRIBUTE','MAXATTRIBUTE',0,1);
INSERT INTO maximo.maxobject VALUES ('ZZ_CONF','ZZ_CONF',1,1);
INSERT INTO maximo.maxattribute VALUES ('ASSET','ZZFLAG',1,1,'YORN',1,0);
CREATE TABLE maximo."DR$IDX$I" (id NUMBER);
INSERT INTO maximo.maxobject VALUES ('ZZ_ON_ASSET','asset',1,1);
COMMIT;
PROMPT == article example, ORACLE table
CREATE TABLE maximo."ZZ_READING_STAGE"
 ( "STAGEID"   NUMBER(12,0) NOT NULL ENABLE,
   "ASSETNUM"  VARCHAR2(25 BYTE),
   "READING"   NUMBER(15,2),
   "LOADDATE"  DATE DEFAULT SYSDATE,
   CONSTRAINT "ZZ_READING_PK" PRIMARY KEY ("STAGEID") USING INDEX ENABLE
 ) PCTFREE 10 TABLESPACE "USERS";
PROMPT == sorting file, all four statements
@/sql/sort.sql
PROMPT == ORACLE unique index: two rows with no value must pass, partly empty duplicates must fail
CREATE UNIQUE INDEX maximo.u1 ON maximo.zz_reading_stage (assetnum);
INSERT INTO maximo.zz_reading_stage (stageid) VALUES (1);
INSERT INTO maximo.zz_reading_stage (stageid, assetnum) VALUES (2, '');
CREATE TABLE maximo.zz_two (a VARCHAR2(5), b VARCHAR2(5));
CREATE UNIQUE INDEX maximo.u2 ON maximo.zz_two (a,b);
INSERT INTO maximo.zz_two VALUES ('A', NULL);
INSERT INTO maximo.zz_two VALUES ('A', NULL);
SELECT COUNT(*) AS rows_without_value FROM maximo.zz_reading_stage WHERE assetnum IS NULL;
EXIT
