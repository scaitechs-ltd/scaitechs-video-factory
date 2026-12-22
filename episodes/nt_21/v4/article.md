# Migrating BIRT Reports to Power BI and SQL Server Reporting Services: The Security You Lose Without Noticing

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

Yesterday, a supervisor's work report showed the one site they manage. Today, after the migration to Microsoft, it shows all fourteen, including a contract they aren't allowed to see. Nobody changed a permission. In Maximo, a BIRT report run from a list receives the user's current query, and in the standard pattern its data inherits the user's site restrictions. The rebuilt paginated report connected to the database with a service account, and a service account sees everything. Testing missed it because the tester had access to every site.

This guide covers moving BIRT reports to Microsoft's reporting tools without losing security, context or correct numbers. It covers what to move and what to keep, the four Microsoft destinations and Microsoft's 2025 consolidation of on-premises reporting, an inventory method, a security bridge that brings Maximo's site authorisations into every Microsoft report, rebuilding context and parameters, and reconciliation before cutover.


---

## 1. Rule one: test as two people

Every migrated report is tested as **at least two personas**: one with narrow access (one site) and one with wide access. A tester with all-site access sees every site and concludes that every site is right.

---

## 2. What to move, and what to keep

**Reasons teams move** (name yours, because they decide the order): a Microsoft company standard, new source systems, scarce BIRT skills, load on the live database, and the cost of retesting everything at each upgrade.

| Keep in BIRT | Move to Microsoft |
|---|---|
| Work packs printed from the planner's current list | Trends and cross-site summaries |
| Barcoded pick lists, labels | Contractor packs |
| Permits and signature documents | Anything joining Maximo with another system |
| Reports whose value is the record context | Reports nobody can run without production pain |

**No converter.** We know of none that converts Maximo BIRT designs with fidelity. Plan a rebuild guided by the original. A one-to-one conversion would carry old faults across (query per row, unsigned definitions, database-specific SQL), whereas a rebuild fixes them once on a shared model and makes someone say who owns each report.

---

## 3. Four Microsoft destinations, and the 2025 change

| Destination | Hosts | Best for |
|---|---|---|
| Power BI interactive (service) | Microsoft cloud | Dashboards and trends |
| Paginated reports (Power BI service) | Microsoft cloud | Pixel-precise documents and subscriptions |
| SQL Server Reporting Services | On premises | Existing RDL estates |
| Power BI Report Server | On premises | Both interactive and paginated reports |

### What Microsoft announced (Reporting Services consolidation FAQ)

- **SQL Server Reporting Services 2022 is the last version.** No new versions will be released.
- SSRS 2022 is supported to **11 January 2033**, in line with the SQL SERVER 2022 lifecycle.
- From **SQL SERVER 2025**, **Power BI Report Server** is the default on-premises reporting tool, available with **all paid editions, including licences without Software Assurance**, using the same key.
- For **SQL SERVER 2022 and earlier**, Report Server still requires **Enterprise edition with Software Assurance**.
- **Existing RDL reports are fully compatible** with Power BI Report Server.

**Implication:** paginated reports you rebuild today have a future, on premises or in the service. Which on-premises route you take depends on which SQL SERVER version you're licensed for, so ask your licensing team before your report writers start.

---

## 4. Inventory before rebuild

A BIRT design (`.rptdesign`) is XML, so a small script can read every design file in an afternoon.

| Column | Why |
|---|---|
| Report, launching application | Where it's used |
| Data sets and their SQL | Rebuild scope and database dialect |
| Scripted data set? | Most expensive to rebuild |
| Child query per row? | Performance fault to fix, not copy |
| Parameters (including `where`) | Context to rebuild |
| Runs in the last 12 months | Retirement evidence |
| Target | BIRT / paginated / interactive / retire |

### Effort by trait

| Trait | Effort |
|---|---|
| Scripted data set (JavaScript logic) | High |
| Child query per row | Medium |
| Database-specific SQL (DB2 or ORACLE dialect) | Medium |
| Simple list on one object | Low |

Move SQL out of reports and into **views on a replica**, owned by the database team (created on the primary if the replica is a read-only standby), so DB2 or ORACLE dialect doesn't follow you into the Microsoft world.

### Synthetic inventory (90 custom reports)

| Outcome | Reports |
|---|---|
| Retired (no runs in 12 months) | 31 |
| Kept in BIRT (record documents) | 18 |
| Paginated | 26 |
| Power BI interactive | 15 |

---

## 5. Security by design: the security bridge

Don't rebuild Maximo security by hand in another tool, because two lists of who can see what will disagree within a month. Bring Maximo's own authorisations with the data:

1. **Nightly**, extract which login may see which site, from Maximo users, security groups and site authorisations, **including groups authorised for all sites**.
2. Load it as a **mapping table** (login, site) beside the reporting data.
3. Filter every report through it: **row-level security** in Power BI models, and a **filter on the signed-in user** in paginated reports.

```sql
-- read-only: which login may see which site (illustrative; confirm on your release)
SELECT mu.loginid, sa.siteid
FROM maxuser mu
JOIN groupuser gu ON gu.userid = mu.userid
JOIN siteauth  sa ON sa.groupname = gu.groupname
UNION
SELECT mu.loginid, s.siteid
FROM maxuser mu
JOIN groupuser gu ON gu.userid = mu.userid
JOIN maxgroup  g  ON g.groupname = gu.groupname AND g.authallsites = 1
CROSS JOIN site s;
```

Map Maximo login IDs to the identities your Microsoft tenant uses (for example user principal names) in the same job.

**Result:** a supervisor who loses a site in Maximo loses it in every Microsoft report the next morning, with no second list to maintain. Check the mapping weekly. Logins with no sites, and logins with every site, are the two rows worth reading.

**Why not one report per site?** Fourteen copies drift apart, and regional managers who need several sites still aren't covered. Use one report, one mapping table, and test it as two people.

### Two more leaks: workspace roles and parameters

**Workspace roles.** In Power BI, row-level security restricts only users with **Viewer** permissions. It doesn't apply to workspace **Admin**, **Member** or **Contributor** roles, because they can edit the model. The supervisor you made a contributor "to help with testing" sees every site again.

- Give report readers the Viewer role, or share through an **app**.
- Keep the build team small, and review workspace membership monthly alongside the mapping table.
- Test row-level security with "View as" for a narrow role **and** by signing in as a real narrow user.

**Parameters.** In paginated reports, never filter security by a parameter, even a hidden one, because a parameter is a value the user (or a crafted URL) can change. Filter the data set on the built-in **User ID** field, joined to the mapping table, and use parameters only for choices the user is allowed to make, such as status or date range.

| Leak | Symptom | Fix |
|---|---|---|
| Contributor or Member reads the report | Sees all sites despite RLS | Viewer role or app audience |
| Security passed as a parameter | Changing the URL shows another site | Filter on built-in User ID |
| Service account with no filter | Everyone sees everything | Mapping table in every data set |

---

## 6. Context, parameters and speed

### Rebuild the context users rely on

| BIRT habit | Microsoft rebuild |
|---|---|
| Run from a record | Link on the Maximo record that opens the report with the record key as a parameter |
| Run from a filtered list | Explicit parameters (site, status, date range, owner group) instead of a free-form `where` |

Ask planners which five filters they use every week. Five parameters usually cover almost every real use, and each one can be tested, documented and secured.

### Speed, and the latency trade-off

Reading replica views keeps month-end load off production. In a synthetic example, the slowest contractor pack went from about 94 seconds on the live database to 7 seconds on the replica. But a replica is minutes or hours behind, which is fine for a monthly trend and wrong for a pick list. **Print the as-of time** on every page, and agree the acceptable delay report by report.

---

## 7. Prove the numbers, then cut over

**Reconciliation before cutover:**

- [ ] Old and new reports run with the **same parameters**, on the **same day**, against the **same copy** of the data.
- [ ] Totals match.
- [ ] **Row lists match record by record.** One missing and one duplicated work order give a perfect total.
- [ ] Two personas tested (narrow and wide).
- [ ] The business owner signs the comparison, and it's kept with the report.

**Cut over in waves:**

1. Contractor packs (most likely to leak data across companies).
2. Trends and summaries.
3. Remaining paginated reports.
4. Archive BIRT originals, don't delete them, so they can return if a number is challenged.

---

## Worked example: one report, end to end

**Synthetic report:** *Open work by site and supervisor*, a BIRT list report launched from Work Order Tracking and run about 900 times a year.

| Step | BIRT original | Microsoft rebuild |
|---|---|---|
| Data | Scripted data set with SQL in the design, plus a child query per row for labour | View `rpt_open_work` on the replica, with labour pre-aggregated in a second view |
| Filter | User's current list (`where`) | Parameters: site (multi), status group, owner group, date range |
| Security | User's site restrictions inherited | Mapping table (login, site) applied as a dataset filter on the signed-in user |
| Layout | A4 landscape, grouped by supervisor | Paginated report, same grouping, with the as-of time in the footer |
| Launch | From the list toolbar | Link on the work order list and from the Operational Dashboard external content card |
| Delivery | On demand | On demand, plus a Monday 07:00 subscription that each supervisor creates for themselves. Don't have an administrator create it for them: a subscription can run with its creator's access and send the administrator's sites. Test with a one-site user |
| Test | — | Same parameters, same day. Totals and row lists compared. Personas: one-site supervisor, regional manager |
| Sign-off | — | Business owner signs the comparison. BIRT original archived |

Effort: about two days, most of it on the view and the personas. Run time at month end fell from about 40 seconds to under 5.

## Questions we hear

**"Can paginated reports use the same Power BI model?"** Yes. Paginated reports can use a Power BI semantic model as their source, which keeps definitions and row-level security in one place. Test the security behaviour with your two personas, because it depends on how the identity reaches the model.

**"Our BIRT reports call Maximo application logic. What then?"** Logic in scripted data sets (status synonyms, translations, calculated fields) must be rebuilt in views or in the model. List each piece in the inventory and test it explicitly. This is where most rebuild time goes.

**"What about multi-language labels?"** BIRT reports may use Maximo's language resources. Microsoft reports need their own approach (separate reports or translated labels in the model). Decide early if you report in more than one language.

**"Do we still need BIRT skills after the migration?"** Yes, for the record documents you keep. Keep at least one person able to maintain them, or a support arrangement that includes it.

## A first 30 days

| Week | Action |
|---|---|
| 1 | Scan all designs. Build the inventory with usage |
| 2 | Retire zero-run reports with owner sign-off. Choose the first wave (contractor packs) |
| 3 | Build the security bridge and the replica views for wave 1 |
| 4 | Rebuild, test with two personas, reconcile, sign. Cut over wave 1 |

---

## Mistakes we see

| Mistake | Consequence | Prevention |
|---|---|---|
| Service account with no row filter | Every user sees every site | Security bridge plus two-persona tests |
| Testing as an administrator | Leaks not detected | Narrow and wide personas |
| Converting instead of rebuilding | Old faults carried across | Rebuild on views, guided by the original |
| Keeping DB2 or ORACLE SQL in Microsoft reports | Dialect lock-in, slow reports | SQL in views on a replica |
| Free-form `where` replaced by nothing | Users lose their filters | Explicit, tested parameters |
| Switching off BIRT before reconciling | Disputed numbers with no fallback | Signed comparison, BIRT archived |
| Ignoring the 2033 date | A rebuild onto a dead end | Paginated reports that can move to Report Server or the service |
| Bursting contractor packs without the mapping table | Cross-company data leaks | Contractor packs filtered by supplier and tested first |

## Reconciliation record (template)

| Field | Value |
|---|---|
| Report | |
| Parameters used | |
| Data copy and timestamp | |
| Old total / new total | |
| Row differences (count and IDs) | |
| Personas tested | |
| Result | Pass / fail |
| Business owner signature and date | |

---

## Copy-ready kit

**Only active users in the mapping.** Add `WHERE mu.status = 'ACTIVE'` (check your status values and synonyms) to both halves of the mapping query in section 5, so a blocked or inactive login never keeps a row.

**Download idea: "BIRT inventory sheet",** filled mostly by a script that reads the `.rptdesign` XML:
Report file | Title | Launching application | Data sets (count) | Scripted data sets (yes or no) | Child query per row (yes or no) | Database-specific SQL (yes or no) | Parameters | Runs in 12 months | Last run | Destination (retire, keep in BIRT, paginated, interactive) | Effort (cheap, medium, expensive) | Business owner | Comparison signed on.

**Cutover checklist per report:**

- [ ] Old and new run with the same parameters, same day, same copy of the data.
- [ ] Totals and row lists compared record by record.
- [ ] Tested as a narrow user and a wide user, signed in for real.
- [ ] Readers are Viewers or app users, not workspace members.
- [ ] Security filters on the signed-in user, never on a parameter.
- [ ] As-of time printed on every page.
- [ ] Business owner has signed the comparison. BIRT original archived.

**Read next:** *From Start Centers to Power BI: What the Backlog Was Last Tuesday*

---

## Diagrams for the illustrator

1. **Hero: the security bridge.** Maximo users, groups and site authorisations flow into a login–site table, which filters a Power BI model (RLS) and a paginated report (user filter).
2. **Fourteen pins.** A map where one lit pin becomes fourteen red pins after migration.
3. **Where security lived.** Left: user filter and site restrictions flowing into the BIRT query. Right: a single service account reading everything.
4. **Four destinations** with a 2033 marker. The SSRS block fades and the Report Server block lights.
5. **Inventory bar.** 31 / 18 / 26 / 15.
6. **Waves.** Three waves roll right while the matching BIRT cards move to an archive shelf.

---

## Sources (public pages, checked 22 December 2026)

- Microsoft Learn: Reporting Services consolidation FAQ (SSRS 2022 last version, support to 11 January 2033, Power BI Report Server with SQL Server 2025 paid editions without Software Assurance, RDL compatibility). https://learn.microsoft.com/en-us/sql/reporting-services/reporting-services-consolidation-faq
- IBM Community: Why BIRT reports are being phased out (thread, Oct–Nov 2025). https://community.ibm.com/community/user/discussion/why-birt-reports-are-being-phased-out-in-maximo-implementations-and-whats-replacing-them-1
- Microsoft Learn: Row-level security (RLS) with Power BI (RLS restricts Viewer permissions only; not Admin, Member or Contributor). https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security

---

*General information only. All examples, figures and names are synthetic. Confirm product lifecycle and licensing with Microsoft, and table names and security behaviour on your Maximo release with IBM. Test every migrated report as more than one person before switching anything off. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.*
