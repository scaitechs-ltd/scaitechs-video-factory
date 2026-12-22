# 4,000 Assets by Friday: Loading Maximo Data With MxLoader, the Free Tool by Bruno Portaluri

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

Wednesday, 16:40. An email: the new site's 4,000 assets must be in Maximo by Friday, with locations and specifications. Typing them would take weeks. A direct database insert would bypass every business rule Maximo has. The third way is a spreadsheet that talks to Maximo through its own integration layer: **MxLoader**, created and maintained by **Bruno Portaluri** and given to the Maximo community for free.

All credit for the tool belongs to its author. This guide explains how to use it safely on Maximo Application Suite 9.2: connecting with an API key, the anatomy of a load sheet, load order, a worked location-hierarchy load, batch and error settings, Excel traps, side effects, three-way reconciliation, and when not to use it.

## 1. What MxLoader is

MxLoader is a macro-enabled Excel workbook that reads and writes Maximo data through object structures, the integration definitions that group a main object with its children. Bruno Portaluri has developed it for more than a decade, following Maximo from object structure services to REST to API keys in Maximo Application Suite. His MaximoDev blog lists recent releases including MxLoader 8.5 (January 2026: binary and text file handling) and MxLoader 8.6 (October 2026: saved query support). Check the current version and its terms on the author's site before a project.

It is free, provided as-is, and supported by its author and the community forum, not by IBM. Read the author's user guide and examples for your version before any serious load.

### Why a spreadsheet can be the safe option

| Approach | Business rules applied | Speed | Typical use |
|---|---|---|---|
| Typing on screen | All | Very slow | A handful of records |
| MxLoader | All, through object structures | Moderate | Hundreds to tens of thousands of records; repeatable extracts |
| Integration framework file import | All, through object structures | Moderate | Scheduled or scripted imports, larger volumes |
| Direct SQL insert | **None** | Fast | Not for business data |

Every record loaded through MxLoader passes the same validation as one typed on screen: required fields, domains, status rules, field validation classes. The time it takes is the validation you'd otherwise skip.

### Before you start: the workstation

MxLoader is a macro-enabled workbook, so it needs desktop Excel with macros allowed; check the author's guide for the platforms and Excel editions his current release supports. Office on Windows blocks macros in files that carry the "mark of the web", which includes anything downloaded from a browser or saved from an email. Download the workbook only from the author's site, then unblock that single file (right-click, Properties, General tab, Unblock) instead of lowering macro security for every file. Keep one clean master copy and work on copies named per load, so a broken sheet never damages the master.

## 2. Connecting to Maximo Application Suite 9.2

### What changed

In Maximo Application Suite, REST calls authenticate with **API keys**, not a Maximo user name and password sent with each request. Community discussions report that the legacy `/maxrest` context doesn't accept API keys; use the current REST API with MxLoader's REST service.

### Setup in five steps

1. **Create a dedicated integration user** for the load (for example `INT_SITELOAD`).
2. **Give it a security group** with access only to the object structures the load needs.
3. **Create an API key** for that user in Manage (API Keys), with an expiry date.
4. **In MxLoader's Config sheet:** server address ending in `/maximo`, service **REST**, authentication **API**, and the key as the password value. Use Test Connection.
5. **Store the key outside the workbook** you share, and revoke it after the load.

The author also documents a shortcut: with authentication set to API, entering a user's credentials and testing the connection makes MxLoader request a key for that user. Whether it works depends on how your suite handles sign-in; the explicit key route above always does.

### The first error most people meet

Object structure security is on by default in the suite (`mxe.int.enableosauth`). Community reports describe custom or copied object structures failing with **BMXAA9301E** until they are given an authorisation application and the user's group is granted it. The standard API object structures, such as **MXAPIASSET** and **MXAPIOPERLOC**, work out of the box, subject to security.

In Maximo Application Suite 9.2, practitioners report that object structure permissions for security groups are administered through the suite's security group pages. Involve the suite administrator, not only the Maximo administrator, and ask for the access a day before the load window, not on the evening of it.

### API key hygiene

| Rule | Reason |
|---|---|
| One integration user per purpose | Clean audit trail; least privilege |
| Never a personal administrator key | 4,000 changes signed with your name, with rights far beyond the job |
| Key not saved in a shared workbook | A key is a password |
| Expiry date set | Forgotten keys don't live forever |
| Revoked after the load | Close the door you opened |

## 3. Anatomy of a load sheet

Each sheet is one load or one query against one object structure.

| Row or cell | Content |
|---|---|
| Row 1 | Object structure and main object |
| Action cell | What Run does: Query, Add, Change, AddChange, Sync, Delete |
| Where-clause cell | Optional SQL filter for queries |
| Row 2 | Attribute names as column headers |
| Row 3 onwards | One record (or one child row) per line |

**Query first, load second.** Query a few existing records into a new sheet to get the exact columns, formats and codes Maximo expects, then copy that layout for the load. You can't break anything by reading.

### Child records

Children use dotted column names; parent columns repeat on every child line; sort by the parent key so rows group:

| ASSETNUM | SITEID | DESCRIPTION | CLASSSTRUCTUREID | ASSETSPEC.ASSETATTRID | ASSETSPEC.NUMVALUE |
|---|---|---|---|---|---|
| PMP-1001 | NORTH | Feed pump 1 | 1204 | FLOWRATE | 45 |
| PMP-1001 | NORTH | Feed pump 1 | 1204 | HEAD | 32 |
| PMP-1002 | NORTH | Feed pump 2 | 1204 | FLOWRATE | 45 |

### AddChange vs Sync

| | AddChange | Sync |
|---|---|---|
| Main record | Create or update | Create or update |
| Child rows not in your sheet | Left alone | May be removed, depending on version and structure |

Read the author's description for your version and test both on a copy before touching specifications, job plan tasks or similar children in production.

### Result columns

With the REST service, a result or error column records the outcome per row. Add an error column yourself when stop-on-error is off, so every rejected row keeps its message.

## 4. Load order

| # | Data | Typical object structure | Depends on |
|---|---|---|---|
| 1 | Domains, classifications | MXDOMAIN, MXCLASSIFICATION | — |
| 2 | Persons, labour, crafts | MXPERSON, MXLABOR | Domains |
| 3 | Locations, top-down | MXAPIOPERLOC / MXOPERLOC | Sites |
| 4 | Assets | MXAPIASSET / MXASSET | Locations, classifications |
| 5 | Specifications, meters | Asset structure children | Assets, classification attributes |
| 6 | Items, inventory | MXITEM, MXINVENTORY | Storerooms |
| 7 | Job plans | MXJOBPLAN | Crafts, items |
| 8 | Preventive maintenance | MXPM | Assets or locations, job plans |

Names vary by release and site: check them in the Object Structures application. Each step has its own sheet, exceptions list and reconciliation, and runs in a test system first from the same files.

## 5. Preparation: three files

| File | Owner | Content |
|---|---|---|
| Source file | Business | Data in the business's own layout |
| Mapping sheet | Data lead | Source column → Maximo attribute, with rules (defaults, translations, domain mapping) |
| Load sheet | Generated by script | The MxLoader sheet |

Generating the load sheet by script (Power Query, Python, or whatever your team supports) means each rehearsal produces exactly the same output from the same input. Fix errors in the **source**, not the load sheet, or the next rehearsal brings them back.

### Pre-load checks

| Check | Example |
|---|---|
| Mandatory values | Every asset has site, description, location |
| Domains | Every criticality exists in its domain |
| References | Every location parent exists in the file or in Maximo |
| Duplicates | No duplicate asset number within a site |
| Lengths | No description longer than the attribute |
| Formats | ISO dates; numbers without currency symbols or separators |

Returning a clear list of 40 problems before the load is far better than 40 integration errors after it.

## 6. Worked example: a location hierarchy (synthetic)

One top-level site location, 3 buildings, 41 floors, 612 rooms: 657 locations in the hierarchy (1 + 3 + 41 + 612). The results below are from the rehearsal in test.

1. Sort by hierarchy level.
2. Load one level per pass: buildings (with the site location as the first row), then floors, then rooms. Read the result column before the next pass.
3. Rerun only failures after fixing the source.

| Pass | Rows | Loaded | Errors | Cause |
|---|---|---|---|---|
| Site location and buildings | 4 | 4 | 0 | |
| Floors | 41 | 41 | 0 | |
| Rooms | 612 | 598 | 14 | 12 floor codes with a trailing space; 2 descriptions too long |
| Rooms rerun | 14 | 14 | 0 | Source fixed |

## 7. Batches and errors

| Setting | Recommendation |
|---|---|
| Service | REST: good rows save, bad rows report their own errors. With the older object structure service, one bad row can roll back its whole batch |
| Batch size | 1 for the first pass of dirty data; 50–200 once clean, tuned by testing |
| Stop on error | Off for bulk passes, with an error column; on for small critical loads |
| Maximum objects (queries) | Filter with a where clause before raising it |

Synthetic timings for 4,000 rows: batch size 1 about 52 minutes; 50 about 14; 200 about 11. Larger batches are faster but one bad row can hide its neighbours' status: find the bad rows first.

## 8. Excel traps and side effects

### Excel traps

| You typed | Excel kept | Prevention |
|---|---|---|
| 00412 | 412 | Format code columns as text before pasting |
| 03/04/2026 | 3 April or 4 March, by regional setting | Use year-month-day |
| 123456789012 | 1.23457E+11 (and digits beyond the fifteenth lost for longer codes) | Text format for long numeric codes |
| "PUMP " | "PUMP " with an invisible space | Trim in the preparation script |

### Side effects of loading through business rules

| Side effect | What can happen | Control |
|---|---|---|
| Workflow auto-start | Thousands of workflow instances | Agree with the owner; disable auto-start for the load window |
| Escalations | Overnight actions on new records | Pause or exclude by condition |
| Communication templates | 4,000 emails at 2 a.m. | Pause notifications |
| Autonumbering | Your keys overridden | Check autokey settings in rehearsal |
| Active PMs | Work orders generated immediately | Load PMs inactive; activate later |
| Cron tasks | Recalculation for every new record | Check schedules; run the load off-peak |

List side effects before the load, agree what to pause **in writing**, and switch everything back afterwards. A common pattern: load records in a non-active status, check them, then change status in a second pass.

## 9. Reconcile three ways

| Count | Locations | Assets | Specifications |
|---|---|---|---|
| Source file | 657 | 4,000 | 11,200 |
| Successful rows in result columns | 657 | 4,000 | 11,200 |
| Queried back from Maximo with MxLoader | 657 | 4,000 | 11,200 |

All three must agree or carry a written explanation. Then compare a sample field by field between source and query-back sheets, and have someone on site check 20 assets against the system. Counts prove nothing was lost; field checks prove nothing changed.

File the source, result sheets and query-back sheet together, dated: that folder is the audit trail of the load.

## 10. By Friday (synthetic)

| When | Activity |
|---|---|
| Wed 17:00 | Integration user, security group, API key with expiry, set up with the suite administrator (normally book this a day ahead; here they were on call) |
| Wed evening | Load sheets generated by script; validation returns 43 problems to the site team |
| Thu 09:00 | Full rehearsal in test |
| Thu 14:00 | Fixes in the source; second rehearsal of failed sheets |
| Fri 08:00 | Production load, side effects paused |
| Fri 13:00 | Reconciled three ways and signed |

Result: 657 locations, 4,000 assets, 11,200 specifications; zero errors in production because they all happened on Thursday; zero accidental emails.

## 10A. Beyond loading

MxLoader is as useful for reading as for writing:

- **Data gathering:** query reference data, locations, assets or saved-query results into sheets for profiling, without database access.
- **Before-and-after snapshots:** query the records a load will touch before you run it, so you can compare or roll back by hand if needed.
- **Configuration comparison:** query the same object structure from two environments and compare sheets to spot differences.
- **Attachments and saved queries:** the author's recent releases added file handling and saved-query support; read his posts for how they work in your version before relying on them.

## 10B. Troubleshooting the usual errors

Most rejected rows fall into a handful of patterns. Read the message in the result column, then fix the **source**, not the load sheet.

| Symptom in the result column | Usual cause | Fix |
|---|---|---|
| BMXAA9301E, user not authorised for the object structure | Custom or copied object structure without an authorisation application, or the group lacks it | Set the authorisation application on the structure; grant it to the integration user's group; or use the standard MXAPI structure |
| Authentication failure on every row | API key expired, revoked or pasted with a trailing space | Create a fresh key; paste it cleanly; test the connection |
| Parent location or asset does not exist | Child loaded before its parent, or a code with a trailing space | Load by level; trim codes in the preparation script |
| Value is not valid for the domain | Code typed in a different case or a synonym not in the list | Map to the internal value in the mapping sheet |
| Value too long for the attribute | Description or code longer than the field length | Check lengths in the pre-load checks; agree a truncation rule with the data owner |
| Record already exists | Add used where AddChange was meant, or a duplicate key in the file | Use AddChange; de-duplicate on the key before loading |
| Request timed out | Batch too large, or heavy processing triggered on save | Reduce the batch size; check side effects (section 8) |

### A rollback plan you hope not to use

Loading through business rules means there's no single "undo". Prepare one before production:

1. **Snapshot first:** query every record the load will change into a dated sheet (section 10A).
2. **Tag the load:** where the structure allows, set a field such as a load batch reference on every new record, so the whole batch can be found with one query.
3. **Reverse in the same order, backwards:** children before parents; set new records to an inactive status rather than deleting, unless the business owner agrees deletion in writing.
4. **Reconcile the reversal** three ways, exactly like the load.

A rollback plan that exists on paper rarely needs using, because writing it forces the questions that prevent the problem.

## 11. When not to use MxLoader

- **Very large volumes** (hundreds of thousands of rows): use the integration framework's file import or a planned migration tool.
- **Recurring scheduled feeds:** build a proper interface. A spreadsheet someone runs weekly is an interface without monitoring.
- **History that must keep old statuses and dates:** that's a migration design, not a spreadsheet load.

## 12. Checklist

- [ ] Current MxLoader version and terms checked on the author's site
- [ ] Dedicated integration user; least-privilege group; API key with expiry
- [ ] REST service and API authentication configured; connection tested
- [ ] Custom object structures have an authorisation application granted
- [ ] Layouts taken from a query of existing records
- [ ] Source, mapping and generated load sheets kept separate
- [ ] Pre-load checks run; exceptions returned to the business
- [ ] Load order followed; rehearsal in test from the same files
- [ ] Side effects listed, paused in writing, restored afterwards
- [ ] Three-way reconciliation, field sample and site check done; evidence filed
- [ ] API key revoked

## Take-away template: the load pack folder

MxLoader itself must always come from the author's own site; don't redistribute it. What you can standardise is the folder around it:

- `01_Source/`: the business's file as received, read-only, dated.
- `02_Mapping.xlsx`: source column, Maximo attribute, transformation, trim and case rules, owner.
- `03_Load/`: load sheets generated by script, one per step in the load order, never edited by hand.
- `04_Prechecks.xlsx`: duplicates, missing parents, lengths, domain values, with the exceptions returned to the business.
- `05_Side_effects.xlsx`: each workflow, escalation, template, cron task and PM paused, who agreed it, when it was restored.
- `06_Results/`: result sheets with error columns, query-back sheets and the three-way reconciliation, signed.
- `07_Rollback.md`: the four rollback steps from section 10B, filled in for this load.

We plan to publish a blank version of the non-MxLoader files on our website.

## Disclaimer

General information only, not professional advice. Examples, screens and numbers are synthetic or simulated. Confirm settings, labels and behaviour for your MxLoader and Maximo versions, and test on a non-production system. MxLoader is a third-party free tool by Bruno Portaluri, provided as-is by its author; SCAITECHS LTD has no affiliation with it, with its author or with IBM, and accepts no responsibility for errors in calculations, information or advice in this article, or for decisions based on it.

## Sources (public pages, checked 22 December 2026)

1. Bruno Portaluri, MaximoDev blog, home page listing MxLoader 8.5 and 8.6 posts: https://bportaluri.com/
2. Bruno Portaluri, "Using API authentication with MxLoader" (October 2021): https://bportaluri.com/2021/10/api-key-authentication-mxloader.html
3. IBM Community, "Alternatives for using MAXAUTH in API calls in MAS9" (discussion): https://community.ibm.com/community/user/discussion/alternatives-for-using-maxauth-in-api-calls-in-mas9
4. IBM Docs, Maximo 7.6.1.2, "API keys" (integration framework): https://ibm.com/docs/SSLKT6_7.6.1.2/com.ibm.mif.doc/gp_intfrmwk/c_api_keys_comp.html
5. IBM, "Introducing Maximo Application Suite 9.2" (announcement, 25 June 2026): https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2
6. IBM Community, "MxLoader with MAS 9" (discussion, March 2025; authorisation error BMXAA9301E and `mxe.int.enableosauth`): https://community.ibm.com/community/user/discussion/mxloader-with-mas-9
7. Microsoft Learn, "Macros from the internet are blocked by default in Office": https://learn.microsoft.com/en-us/microsoft-365-apps/security/internet-macros-blocked
