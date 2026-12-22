CREATE TABLE maxobject (objectname VARCHAR(50), description VARCHAR(50), classname VARCHAR(50), userdefined DECIMAL(15,2), persistent DECIMAL(15,2), entityname VARCHAR(50))
GO
CREATE TABLE maxattribute (objectname VARCHAR(50), attributename VARCHAR(50), title VARCHAR(50), maxtype VARCHAR(50), length DECIMAL(15,2), scale DECIMAL(15,2), userdefined DECIMAL(15,2), persistent DECIMAL(15,2), domainid VARCHAR(50))
GO
CREATE TABLE securityrestrict (groupname VARCHAR(50), app VARCHAR(50), objectname VARCHAR(50), attributename VARCHAR(50), type VARCHAR(50), conditionnum VARCHAR(50))
GO
CREATE TABLE applicationauth (groupname VARCHAR(50), app VARCHAR(50), optionname VARCHAR(50), conditionnum VARCHAR(50))
GO
CREATE TABLE condition (conditionnum VARCHAR(50), type VARCHAR(50), expression VARCHAR(50), classname VARCHAR(50), description VARCHAR(50))
GO
CREATE TABLE meterreading (assetnum VARCHAR(50), siteid VARCHAR(50), metername VARCHAR(50), reading DECIMAL(15,2), delta DECIMAL(15,2), readingdate DATETIME, meterreadingid DECIMAL(15,2))
GO
CREATE TABLE assetmeter (assetnum VARCHAR(50), siteid VARCHAR(50), metername VARCHAR(50), lastreading VARCHAR(50), lifetodate DECIMAL(15,2), lastreadingdate DATETIME, active DECIMAL(15,2))
GO
CREATE TABLE synonymdomain (domainid VARCHAR(50), maxvalue VARCHAR(50), value VARCHAR(50), description VARCHAR(50), siteid VARCHAR(50), orgid VARCHAR(50), defaults DECIMAL(15,2))
GO
CREATE TABLE pm (pmnum VARCHAR(50), siteid VARCHAR(50), status VARCHAR(50), frequency DECIMAL(15,2), frequnit VARCHAR(50), usetargetdate DECIMAL(15,2), laststartdate DATETIME, lastcompdate DATETIME, nextdate DATETIME, extdate DATETIME, adjnextdue DECIMAL(15,2))
GO
PRINT '== utilities 1'
-- 1. Objects of the solution, with their Java class
SELECT objectname, description, classname, userdefined
FROM   maxobject
WHERE  objectname LIKE 'PLUSD%'
ORDER  BY objectname
GO
PRINT '== utilities 2'
-- 2. Columns of the solution inside core tables
SELECT objectname, attributename, title
FROM   maxattribute
WHERE  attributename LIKE 'PLUSD%'
AND    objectname NOT LIKE 'PLUSD%'
ORDER  BY objectname, attributename
GO
PRINT '== utilities 3'
-- 3. Decimal places of number fields, in the solution
--    and in the core plans that receive its values
SELECT objectname, attributename, maxtype, length, scale
FROM   maxattribute
WHERE  (objectname LIKE 'PLUSD%'
        OR objectname IN ('JOBLABOR', 'JOBMATERIAL', 'JOBTOOL',
                          'WPLABOR', 'WPMATERIAL', 'WPTOOL'))
AND    maxtype IN ('AMOUNT', 'DECIMAL', 'DURATION', 'FLOAT')
ORDER  BY objectname, attributename
GO
PRINT '== service-providers 1'
-- 1. Objects of the solution
SELECT objectname, description, classname
FROM   maxobject
WHERE  objectname LIKE 'PLUSP%'
ORDER  BY objectname
GO
PRINT '== service-providers 2'
-- 2. Data restrictions, global or for a security group
SELECT groupname, app, objectname, attributename, type, conditionnum
FROM   securityrestrict
ORDER  BY groupname, objectname, attributename
GO
PRINT '== service-providers 3'
-- 3. The conditions behind them
SELECT conditionnum, type, expression, classname
FROM   condition
ORDER  BY conditionnum
GO
PRINT '== service-providers 4'
-- 4. Actions that a group has only under a condition
SELECT groupname, app, optionname, conditionnum
FROM   applicationauth
WHERE  conditionnum IS NOT NULL
ORDER  BY groupname, app, optionname
GO
PRINT '== transportation 1'
-- 1. Readings below the one before: a new meter, or an error
SELECT assetnum, siteid, metername, readingdate,
       previousreading, reading, delta
FROM  (SELECT assetnum, siteid, metername, readingdate, reading, delta,
              LAG(reading) OVER (
                PARTITION BY siteid, assetnum, metername
                ORDER BY readingdate, meterreadingid) AS previousreading
       FROM   meterreading) r
WHERE  reading < previousreading
ORDER  BY siteid, assetnum, metername, readingdate
GO
PRINT '== transportation 2'
-- 2. Last reading and life of every active meter
SELECT assetnum, siteid, metername, lastreading, lifetodate, lastreadingdate
FROM   assetmeter
WHERE  active = 1
AND    lifetodate IS NOT NULL
ORDER  BY siteid, assetnum, metername
GO
PRINT '== transportation 3'
-- 3. Columns of the solution inside core tables
SELECT objectname, attributename, title
FROM   maxattribute
WHERE  attributename LIKE 'PLUST%'
AND    objectname NOT LIKE 'PLUST%'
ORDER  BY objectname, attributename
GO
PRINT '== oil-and-gas 1'
-- 1. Objects of the solution, with their Java class
SELECT objectname, description, classname
FROM   maxobject
WHERE  objectname LIKE 'PLUSG%'
ORDER  BY objectname
GO
PRINT '== oil-and-gas 2'
-- 2. Every state that is defined, with your own additions
SELECT domainid, maxvalue, value, description, siteid, orgid
FROM   synonymdomain
WHERE  domainid IN (SELECT domainid
                    FROM   maxattribute
                    WHERE  objectname LIKE 'PLUSG%'
                    AND    domainid IS NOT NULL)
ORDER  BY domainid, maxvalue, value
GO
PRINT '== nuclear-power 1'
-- 1. Schedules, their interval and the way they count
SELECT pmnum, siteid, status, frequency, frequnit,
       usetargetdate, laststartdate, lastcompdate, nextdate,
       extdate, adjnextdue
FROM   pm
WHERE  status = 'ACTIVE'
ORDER  BY siteid, pmnum
GO
PRINT '== nuclear-power 2'
-- 2. How many schedules count in each way
SELECT siteid, usetargetdate, COUNT(*) AS schedules
FROM   pm
WHERE  status = 'ACTIVE'
GROUP  BY siteid, usetargetdate
ORDER  BY siteid, usetargetdate
GO
