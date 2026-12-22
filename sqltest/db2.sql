VALUES 'product: ' || (SELECT service_level FROM TABLE(sysproc.env_get_inst_info()));
CREATE TABLE zz_reading_stage
 ( stageid   BIGINT NOT NULL,
   assetnum  VARCHAR(25),
   reading   DECIMAL(15,2),
   loaddate  TIMESTAMP(0) DEFAULT CURRENT TIMESTAMP,
   CONSTRAINT zz_reading_pk PRIMARY KEY (stageid)
 );
CREATE UNIQUE INDEX zz_reading_u1
    ON zz_reading_stage (assetnum) EXCLUDE NULL KEYS;
VALUES 'expect: two rows without a value pass';
INSERT INTO zz_reading_stage (stageid) VALUES (1);
INSERT INTO zz_reading_stage (stageid) VALUES (2);
VALUES 'expect: first empty text passes, second fails SQL0803N';
INSERT INTO zz_reading_stage (stageid, assetnum) VALUES (3, '');
INSERT INTO zz_reading_stage (stageid, assetnum) VALUES (4, '');
SELECT stageid, loaddate FROM zz_reading_stage ORDER BY stageid;
CREATE TABLE zz_plain (a VARCHAR(5));
CREATE UNIQUE INDEX zz_plain_u ON zz_plain (a);
VALUES 'expect: plain unique index, second row without a value fails SQL0803N';
INSERT INTO zz_plain VALUES (CAST(NULL AS VARCHAR(5)));
INSERT INTO zz_plain VALUES (CAST(NULL AS VARCHAR(5)));
CREATE TABLE zz_two (a VARCHAR(5), b VARCHAR(5));
CREATE UNIQUE INDEX zz_two_u ON zz_two (a,b) EXCLUDE NULL KEYS;
VALUES 'expect: partly empty duplicate fails SQL0803N, as on ORACLE';
INSERT INTO zz_two VALUES ('A', NULL);
INSERT INTO zz_two VALUES ('A', NULL);
VALUES 'expect: 31 digits pass, 32 fail; VARBINARY, CLOB and BLOB with a length pass';
CREATE TABLE zz_d31 (n DECIMAL(31,2));
CREATE TABLE zz_d32 (n DECIMAL(32,2));
CREATE TABLE zz_types (r VARBINARY(16), c CLOB(2M), b BLOB(5M));
VALUES 'expect: bytes, not characters: 3 accents need 6 bytes, so VARCHAR(5) fails SQL0433N or SQL0302N';
CREATE TABLE zz_acc (t VARCHAR(5));
INSERT INTO zz_acc VALUES (U&'\00E9\00E9\00E9');
VALUES 'expect: OR REPLACE works twice for a trigger';
CREATE OR REPLACE TRIGGER zz_t BEFORE INSERT ON zz_acc REFERENCING NEW AS n FOR EACH ROW SET n.t = UPPER(n.t);
CREATE OR REPLACE TRIGGER zz_t BEFORE INSERT ON zz_acc REFERENCING NEW AS n FOR EACH ROW SET n.t = LOWER(n.t);
VALUES 'expect: sequence set above the highest value';
CREATE SEQUENCE zz_s START WITH 1;
ALTER SEQUENCE zz_s RESTART WITH 5001;
VALUES NEXT VALUE FOR zz_s;
