# Java or Automation Scripts? Customising Maximo and Maximo Application Suite 9.2

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

One business rule: priority 1 work orders need a failure code. Written as a Java field class, it's about 40 lines plus a build, a customisation archive, an image rebuild and a rolling restart. Written as an automation script, it's six lines, live in about a minute.

So why does anyone still write Java? Sometimes for good reasons. This guide sets out how each model runs, the same rule written both ways, what Java 25 changes, which performance worries are real, a seven-question test for design reviews, the governance that makes scripts safe, and a method to convert old classes without a gap in behaviour.

## 1. Two models

### Java customisation

You extend a Maximo class (a business object, a field, a cron task, an action or a condition) and register your class in the metadata so Maximo uses it in place of the standard one.

| | Maximo 7.6.1.x | Maximo Manage in Maximo Application Suite 9.2 |
|---|---|---|
| Where the code lives | Class files in the installation folders | A **customisation archive**: a zip that mirrors the Maximo folder structure, referenced in the Manage configuration |
| How it's deployed | Rebuild the EAR files, redeploy in the application server | The operator rebuilds the Manage images and rolls the server bundles |
| Runtime | Java 8 in typical installations | Java 25 only, from the April 2026 feature release |
| Typical drift | Classes hand-copied to some servers | Archive version in production not matching version control |

Every change to a class, however small, means a new archive version, a new deployment and a restart of the bundles that carry it.

### Automation scripts

The script lives in the database. A **launch point** decides when it runs:

| Launch point | Runs when | Typical use |
|---|---|---|
| Object | Initialise, validate, save (before, after, after commit), delete checks | Cross-field rules, defaults, save blockers |
| Attribute | Initialise value, validate, run action, retrieve list, access restriction | Field-level rules and lists |
| Action | An action is invoked (workflow, escalation, UI) | Custom behaviour behind a button or a workflow step |
| Integration | Inbound or outbound processing on an object structure, channel or service | Transformations, routing |
| Custom condition | A condition is evaluated | Logic too complex for an expression |

Scripts without a launch point can be called from other scripts as libraries, or exposed as small HTTP endpoints. Scripts are written in Python syntax (Jython) or JavaScript. Maximo compiles and caches them, and activation needs no restart.

**Diagram for the illustrator (hero):** a split-screen race. Left lane, orange: Java, with five stations (edit, compile, package archive, operator rebuild, rolling restart) and a stopwatch. Right lane, teal: script, with three stations (edit, save, activate) and a stopwatch. The right stopwatch stops first.

## 2. The same rule, two ways

Requirement: when work order priority is 1, the failure code becomes required.

### Java (field class on WORKORDER.WOPRIORITY)

```java
package custom.app.workorder;

import java.rmi.RemoteException;
import psdi.mbo.*;
import psdi.util.MXException;

public class CustFldWOPriority extends MboValueAdapter {
    public CustFldWOPriority(MboValue mbv) { super(mbv); }

    @Override
    public void action() throws MXException, RemoteException {
        super.action();
        MboRemote wo = getMboValue().getMbo();
        boolean p1 = !getMboValue().isNull() && getMboValue().getInt() == 1;
        wo.setFieldFlag("FAILURECODE", MboConstants.REQUIRED, p1);
    }
}
```

Then register the class on the attribute in Database Configuration, apply the configuration change, add the class to the customisation archive, rebuild, redeploy and test. If WOPRIORITY already had a product or custom field class, you must extend that one instead, or you lose its behaviour.

### Script (attribute launch point WORKORDER.WOPRIORITY, event Run action, Jython)

```python
from psdi.mbo import MboConstants
p1 = (not mbo.isNull("WOPRIORITY")) and mbo.getInt("WOPRIORITY") == 1
mbo.setFieldFlag("FAILURECODE", MboConstants.REQUIRED, p1)
```

Save, activate, test. `mbo` is an implicit variable the launch point provides.

| | Java | Script |
|---|---|---|
| Lines | ~40 with imports, logging and build files | 3–6 |
| Deploy steps | Compile, register, archive, rebuild, restart | Save, activate |
| Time to live (synthetic team) | ~90 minutes | ~1 minute |
| Rollback | Previous archive, rebuild, restart | Deactivate the launch point |

A second example, a save blocker: an emergency work order can't be saved without a contact phone number.

```python
# Object launch point: WORKORDER, event Validate application (add and update)
from psdi.util import MXApplicationException
if mbo.getString("WORKTYPE") == "EM" and mbo.isNull("PHONE"):
    raise MXApplicationException("workorder", "custEmergencyPhoneRequired")
```

The message key `custEmergencyPhoneRequired` is created in the Messages dialog so users see a proper message, not a stack trace. In Java the same rule is an `appValidate()` override in a custom WO class, with the same registration and archive steps.

## 3. Java 25 changes the sums

IBM's published timeline for Maximo Manage:

| Releases | Java |
|---|---|
| 8.6.x, 8.7.x, 9.0.x and 9.1 up to February 2025 | Java 11 in Java 8 compatibility mode |
| 9.1 and 9.2 feature releases, March 2025 to March 2026 | Java 17 |
| 9.2, April 2026 feature release and later | Java 25 only, no compatibility mode |

IBM's actions for customers:

- recompile Java customisations with Java 25;
- upgrade conflicting JAR files (IBM names ant.jar as an example);
- upgrade industry solutions and add-ons to their Java 25 builds;
- test customisations, reports, automation scripts and web services.

Every custom class becomes a rebuild, a repackage, a redeploy and a retest, now and at each future runtime change. Scripts run on the same Java, so Java library calls inside them must be tested too. A script is retested; a class is rebuilt *and* retested.

**Older JavaScript libraries.** When Maximo moved to Java 8, IBM warned that the JavaScript engine underneath scripts changed (from Rhino to Nashorn) and some scripts behaved differently. If your library is mostly old JavaScript, test those scripts first, and consider Python syntax for new work.

## 4. Where Java still wins

Honest reasons to keep a class in Java:

1. **No launch point exists** for the behaviour, such as some user-interface bean logic or framework methods with no script hook.
2. **Deep framework override:** you're replacing how the framework behaves, not adding a rule on top.
3. **Heavy third-party library:** document generation or specialised cryptography you'd rather compile against than call from a script.
4. **Very high-volume processing** in tight loops, where per-call overhead is multiplied by millions.

Write the reason next to the class in the register. Habits are not reasons: "we've always done it in Java", "our developers don't know Python", "scripts aren't real code".

In the suite, every library your Java needs travels in the archive too, and must itself be built for Java 25.

## 5. Performance: folklore and facts

| Folklore | Fact |
|---|---|
| Every call re-parses the script | Maximo caches compiled scripts; there is a small fixed cost per call |
| Java is always faster | Only measurably in tight loops and very high call volumes |
| Rewriting slow logic in Java fixes it | Not if the time is in SQL |

Where scripts genuinely hurt:

- **Object initialise scripts on lists.** They run for every record loaded. A lookup on a list tab of 500 rows becomes 500 script calls and maybe 1,500 SQL statements. In one synthetic case, moving the lookup to the event that needed it took the list load from 7.8 s to 0.9 s.
- **Related sets fetched inside loops.** Each `mbo.getMboSet("REL")` inside a loop builds a new set and runs new SQL. Fetch once, outside the loop, or do the work as one set-based query.
- **Logging left at DEBUG in production.** It costs more than the logic.

Measure before rewriting. In a test system, switch on the script logger and the SQL logger with a time threshold, reproduce the slow action, and look at where the time goes. Then put the log levels back.

Rule of thumb: logic that runs up to a few thousand times an hour and touches a handful of records per run is fine as a script. Above that, design carefully in either language and test with realistic volumes.

## 6. Seven questions for a design review

| # | Question | Script if… | Java if… |
|---|---|---|---|
| 1 | Is there a launch point for the event? | Yes | No |
| 2 | How often does it run? | Up to a few thousand times an hour | Millions, in tight loops |
| 3 | Does it need a heavy third-party library? | No | Yes |
| 4 | Does it override framework behaviour? | No, it adds a rule | Yes |
| 5 | Will it change often? | Yes | Rarely |
| 6 | Who maintains it in three years? | Configuration-skilled admins | A Java team that will still exist |
| 7 | Must it survive every runtime change cheaply? | Yes | Accept the rebuild cost |

Worked answer for the emergency-phone rule: there's a launch point (validate application), it runs on save only, needs no library, overrides nothing and may change with business rules. Script. Two minutes, recorded in the register.

Our rule: **default to scripts, and make Java justify itself in writing.**

### Hybrids that work

- A thin Java class where one is unavoidable, calling a script that holds the business rule.
- Library scripts for shared logic, invoked from several launch points, instead of copies.
- Configuration first: conditional expressions, domains, conditional UI and workflow conditions often remove the need for code.

## 7. Governance: making scripts as safe as Java

"Anyone can change production logic in a browser" is a governance failure, not a property of scripts.

1. **Restrict editing.** In production, the Automation Scripts application belongs to a very small administrator group.
2. **Version control is the source of truth.** Export scripts as files, review changes like code, and treat the database as a deployment target.
3. **Promote by package.** Use Migration Manager or your own promotion tooling to move scripts and launch points. Never retype a script in production.
4. **Naming convention.** For example `CUST_<OBJECT>_<EVENT>_<PURPOSE>` for scripts and launch points. Duplicates become visible.
5. **One logger per script.** INFO for business events, DEBUG for diagnostics; production levels agreed in advance.
6. **One regression test per script**, run on every upgrade and every runtime change.

The same list applies to Java, with the build pipeline in place of export and import.

### Script mistakes we see most often

| Mistake | Effect | Better |
|---|---|---|
| Hard-coded site, org or status values | Breaks when a site is added or a synonym changes | Read from a domain, a system property or a lookup table |
| Logic copied into five scripts | Five places to fix, and they drift | One library script, called from each launch point |
| Saving inside a save event | Recursion, or a second transaction you didn't intend | Change the current record; let the framework save |
| Swallowing exceptions | Silent failure, no trace in the log | Log and re-raise, or show a proper message |
| Two scripts on the same event with no order | Results depend on which runs first | Use the launch-point ordering IBM provides, or merge them |
| No test for the integration path | Works in the UI, fails for inbound messages | Include integration and mobile paths in every test case |

**Diagram:** a pipeline from "developer" through "version control and review", "development", "test with regression pack", "package", to "production (read-only for most)", with a padlock at the end.

### The customisation register

| Field | Example |
|---|---|
| ID | CUST-WO-007 |
| Requirement | Priority 1 needs a failure code |
| Type | Automation script, attribute launch point |
| Objects and attributes | WORKORDER.WOPRIORITY, WORKORDER.FAILURECODE |
| Events | Run action |
| Replaces product behaviour? | No |
| Database-specific SQL? | No |
| Owner | Maintenance systems team |
| Test case | TC-WO-007: add, change priority, approve, inbound integration |
| Java reason (if Java) | — |
| Last regression-tested | Release identifier |

With a register, an upgrade assessment is a filter on a table.

## 8. Converting Java to scripts

### Step 1: inventory every registered class

```sql
-- Read-only. ORACLE/DB2 syntax shown; on SQL SERVER use + instead of ||.
SELECT 'OBJECT' AS kind, objectname AS item, classname FROM maxobjectcfg
 WHERE classname NOT LIKE 'psdi.%' AND classname NOT LIKE 'com.ibm.%'
UNION ALL
SELECT 'FIELD', objectname || '.' || attributename, classname FROM maxattributecfg
 WHERE classname IS NOT NULL AND classname NOT LIKE 'psdi.%' AND classname NOT LIKE 'com.ibm.%'
UNION ALL
SELECT 'CRON', crontaskname, classname FROM crontaskdef
 WHERE classname NOT LIKE 'psdi.%' AND classname NOT LIKE 'com.ibm.%'
UNION ALL
SELECT 'ACTION', action, value FROM action
 WHERE type = 'CUSTOM' AND value NOT LIKE 'psdi.%' AND value NOT LIKE 'com.ibm.%';
```

Add integration processing classes and bean classes referenced in application XML. Then compare this list with the class files in your custom folders: classes on disk that nothing registers, and registrations pointing at classes that don't exist, are both common.

### Step 2: classify

Keep in Java (with a written reason), convert to a script, replace with configuration, or retire because the product now does it.

### Step 3: convert one class at a time

| Java override | Script launch point and event |
|---|---|
| MBO `init()` | Object, Initialise |
| MBO `appValidate()` | Object, Validate application |
| MBO `canDelete()` | Object, Allow object deletion |
| MBO `save()` | Object, Save (before, after, after commit) |
| Field `initValue()` | Attribute, Initialise value |
| Field `validate()` | Attribute, Validate |
| Field `action()` | Attribute, Run action |
| Field `getList()` | Attribute, Retrieve list |
| Cron `cronAction()` | Script cron task class with the script name as a parameter |
| Custom action class | Action launch point |
| Custom condition class | Custom condition launch point |
| Integration user exit | Integration launch point |

The mapping isn't always one to one. Some overrides combine several events, and some framework methods have no hook: those are the genuine Java survivors.

Remove the Java registration and activate the script **in the same release**, so there's never a period with both rules running or with neither.

### Step 4: test behaviour, not syntax

Reuse the business test cases. The question isn't "does the script compile" but "does every path behave as before": add, update, approve, inbound integration, mobile.

### Step 5: measure the hot paths

Compare timings before and after on the screens and interfaces that matter.

## 9. Worked example (synthetic)

An invented utility reaches its upgrade with 40 custom classes and six people who remember them.

| Verdict | Classes |
|---|---|
| Retired: the product now does it | 11 |
| Converted to scripts | 22 |
| Replaced by configuration | 3 |
| Kept in Java, reason written | 4 |

**Diagram:** a waterfall from 40 down to 4, coloured by verdict.

The conversion ran over three monthly releases, 11 or 12 classes at a time, each with its business tests. The Java 25 rebuild became four classes instead of forty, and the customisation archive shrank from dozens of class files to a handful.

## 10. Checklist

- [ ] Class inventory run from metadata and compared with the custom folders
- [ ] Every class has a verdict; every Java survivor has a written reason
- [ ] Customisation archive versioned and matching version control
- [ ] Java customisations rebuilt and tested for Java 25
- [ ] Old JavaScript scripts tested first
- [ ] Automation Scripts application restricted in production
- [ ] Scripts promoted by package from version control
- [ ] Naming convention and one logger per script
- [ ] Regression test per script and per class
- [ ] Customisation register maintained

## Take-away template: the script-or-Java decision register

Suggested structure for one Excel sheet (we plan to publish a blank copy on our website):

| Column | Content |
|---|---|
| ID, name | Customisation name, following your naming convention |
| Q1–Q7 | The seven design-review questions as drop-downs (launch point? frequency? heavy library? framework override? changes often? maintainer? survives runtime change?) |
| Suggested verdict | Formula: Java only when Q1 is "no", or Q3 or Q4 is "yes"; otherwise script; "configuration" when a domain or conditional expression does the job |
| Written reason | Required for every Java verdict |
| Java 25 rebuild | Yes/no, with test case ID |
| Owner, last review | Named person, date |

Pre-fill it from the class inventory query in section 8, and the review meeting becomes a filter on a table.

## Disclaimer

General information only, not professional advice. Code is illustrative and simplified: confirm class names, events and APIs for your release, and test on a non-production system. Examples and numbers are synthetic. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice in this article, or for decisions based on it.

## Sources (public pages, checked 22 December 2026)

1. IBM Support, "IBM Maximo Manage transition to Java 25 from Maximo Application Suite 9.2" (modified 29 April 2026): https://www.ibm.com/support/pages/node/7270573
2. IBM Support, "IBM Maximo Manage guidelines, diagnostics and testing when migrating from Java 17 to Java 25" (modified 29 April 2026): https://www.ibm.com/support/pages/ibm-maximo-manage-guidelines-diagnostics-and-testing-when-migrating-java-17-java-25-maximo-application-suite-92
3. IBM Support, "Automation scripts updates required for JavaScript engine in JDK 1.8": https://www.ibm.com/support/pages/automation-scripts-updates-required-javascript-engine-jdk-18
4. IBM Support, "Overview of automation script launch points and sequentially ordered automation scripts": https://www.ibm.com/support/pages/overview-automation-script-launch-points-and-sequentially-ordered-automation-scripts
5. IBM Maximo developer documentation, "Maximo automation scripts: components" (community documentation on GitHub Pages): https://ibm-maximo-dev.github.io/maximo-autoscript-documentation/introduction/components
