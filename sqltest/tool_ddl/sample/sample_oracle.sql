-- SCAITECHS sample for the DDL sorter, ORACLE to DB2, v1.0, 23 December 2026
-- Examples are invented. Every object starts with ZZ and belongs to no real system.
SET DEFINE OFF
PROMPT A client's text with a quote ' and a ; is only one entry
/* A block comment; it holds CREATE TABLE zz_ghost (a NUMBER); and is no entry */

-- STANDARD: Maximo creates it on DB2. ZZHOTFIX is a column that Maximo does not know
CREATE TABLE "ZZPRODUCT"
 ( "ZZPRODUCTID" NUMBER NOT NULL ENABLE,
   "PRODNUM" VARCHAR2(25 BYTE) NOT NULL ENABLE,
   "ZZCUSTOM" VARCHAR2(10 BYTE),
   "ZZHOTFIX" VARCHAR2(10 BYTE),
   "ROWSTAMP" VARCHAR2(40 BYTE) NOT NULL ENABLE
 );
CREATE UNIQUE INDEX "ZZPRODUCT_NDX1" ON "ZZPRODUCT" ("PRODNUM");
CREATE INDEX "ZZPRODUCT_BYHAND" ON "ZZPRODUCT" ("ZZCUSTOM");
CREATE SEQUENCE "ZZPRODUCTSEQ" START WITH 1;

-- CONFIGURED: moves as Maximo configuration
CREATE TABLE "ZZCONFIGURED" ( "ZZCONFIGUREDID" NUMBER NOT NULL ENABLE, "NOTE" VARCHAR2(50 BYTE) );

-- UNKNOWN: the table of the article
CREATE TABLE "ZZ_READING_STAGE"
 ( "STAGEID"   NUMBER(12,0) NOT NULL ENABLE,
   "ASSETNUM"  VARCHAR2(25 BYTE),
   "READING"   NUMBER(15,2),
   "LOADDATE"  DATE DEFAULT SYSDATE,
   CONSTRAINT "ZZ_READING_PK" PRIMARY KEY ("STAGEID") USING INDEX ENABLE
 ) SEGMENT CREATION IMMEDIATE PCTFREE 10 INITRANS 1 MAXTRANS 255 NOCOMPRESS LOGGING;
CREATE UNIQUE INDEX "ZZ_READING_U1" ON "ZZ_READING_STAGE" ("ASSETNUM") PCTFREE 10 COMPUTE STATISTICS;
COMMENT ON TABLE "ZZ_READING_STAGE" IS 'Readings; the owner''s name is not here -- and SYSDATE is only a word';
COMMENT ON COLUMN "ZZ_READING_STAGE"."ASSETNUM" IS q'[It's the asset; not a location]';

-- In the result, foreign keys come after all tables
CREATE TABLE zz_parent
 ( parentid NUMBER(10) CONSTRAINT zz_parent_pk PRIMARY KEY,
   code     VARCHAR2(12 CHAR) NOT NULL,
   "ORDER"  NUMBER(5) DEFAULT 0 NOT NULL,
   "Mixed Name" VARCHAR2(20 BYTE) DEFAULT 'a;b ''SYSDATE''',
   empty_default VARCHAR2(5 BYTE) DEFAULT '',
   flag     CHAR(1 BYTE) DEFAULT 'N' NOT NULL CONSTRAINT zz_parent_flag CHECK (flag IN ('Y','N')),
   rate     NUMBER(7,3) DEFAULT 1.5,
   CONSTRAINT zz_parent_uq UNIQUE (code),
   CONSTRAINT zz_parent_rate CHECK (rate IS NULL OR (rate >= 0 AND rate < 1000))
 );
CREATE TABLE zz_child
 ( childid  NUMBER(18) NOT NULL,
   parentid NUMBER(10),
   seen     TIMESTAMP(3) DEFAULT SYSTIMESTAMP,
   raw_id   RAW(16),
   extref   VARCHAR2(30 BYTE),
   extsys   VARCHAR2(10 BYTE),
   CONSTRAINT zz_child_fk FOREIGN KEY (parentid) REFERENCES zz_parent (parentid) ON DELETE CASCADE
 );
ALTER TABLE zz_child ADD CONSTRAINT zz_child_pk PRIMARY KEY (childid);
ALTER TABLE zz_child MODIFY (seen NOT NULL ENABLE);
-- UNIQUE on columns that can be empty: a unique index on DB2
ALTER TABLE zz_child ADD CONSTRAINT zz_child_uq UNIQUE (extsys, extref);
CREATE INDEX zz_child_ix1 ON zz_child (parentid, seen DESC);

CREATE SEQUENCE zz_reading_seq MINVALUE 1 MAXVALUE 9999999999999999999999999999 INCREMENT BY 1 START WITH 41 CACHE 20 NOORDER NOCYCLE;
CREATE SEQUENCE zz_small_seq START WITH 5 INCREMENT BY 5 MAXVALUE 5000 NOCACHE;

CREATE OR REPLACE VIEW zz_reading_v (stage, asset, taken) AS
  SELECT r.stageid, r.assetnum, r.loaddate FROM zz_reading_stage r
  WHERE r.reading > 0 AND NOT (r.assetnum IS NULL);
CREATE OR REPLACE VIEW zz_reading_v2 AS SELECT stage AS s, asset FROM zz_reading_v WHERE asset <> 'X;Y';

-- UNKNOWN, but no safe rule: all of these must be listed
CREATE TABLE zz_nosize ( id NUMBER, val NUMBER(38,10) );
CREATE INDEX zz_nosize_ix ON zz_nosize (id);
CREATE TABLE zz_disabled ( id NUMBER(9) NOT NULL, CONSTRAINT zz_disabled_ck CHECK (id > 0) DISABLE );
CREATE TABLE zz_document ( id NUMBER(9) NOT NULL, body CLOB );
CREATE TABLE zz_zone ( id NUMBER(9) NOT NULL, at_time TIMESTAMP(6) WITH TIME ZONE );
CREATE TABLE zz_copy AS SELECT * FROM zz_reading_stage WHERE 1 = 0;
CREATE GLOBAL TEMPORARY TABLE zz_temp ( id NUMBER(9) ) ON COMMIT DELETE ROWS;
CREATE INDEX zz_upper_ix ON zz_reading_stage (UPPER(assetnum));
CREATE OR REPLACE VIEW zz_total_v AS SELECT assetnum, SUM(NVL(reading, 0)) total FROM zz_reading_stage GROUP BY assetnum;
CREATE OR REPLACE VIEW zz_product_v AS SELECT prodnum FROM zzproduct;
CREATE SYNONYM zz_reading_syn FOR zz_reading_stage;
GRANT SELECT ON zz_reading_stage TO PUBLIC;

CREATE OR REPLACE TRIGGER zz_reading_bi
BEFORE INSERT ON zz_reading_stage
FOR EACH ROW
WHEN (NEW.stageid IS NULL)
BEGIN
  -- a ; and a / inside code do not end it
  :NEW.stageid := zz_reading_seq.NEXTVAL;
  :NEW.reading := :NEW.reading
  / 1;
END;
/
CREATE OR REPLACE PACKAGE zz_tools AS
  FUNCTION half(p NUMBER) RETURN NUMBER;
END zz_tools;
/
CREATE OR REPLACE PACKAGE BODY zz_tools AS
  FUNCTION half(p NUMBER) RETURN NUMBER IS
    s VARCHAR2(50) := q'{CREATE TABLE zz_ghost; it's text}';
  BEGIN
    RETURN p / 2;
  END half;
END zz_tools;
/
BEGIN
  EXECUTE IMMEDIATE 'COMMENT ON TABLE zz_parent IS ''Made by a block''';
END;
/
INSERT INTO zz_parent (parentid, code) VALUES (1, 'A');
COMMIT;
