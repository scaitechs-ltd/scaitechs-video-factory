---
clearance: public
title: NT23 long-video script v1.2 (NT23 is a provisional working number)
episode: NT23 (provisional)
version: v1.2
supersedes: NT23_Script_v1.1.md (kept in source_v3/_deprecated)
source_article: NT23_Start_Centers_to_Power_BI_Article_v1.0.md | 1ZqmPLcxtMW2NT3IIzYeukhoBpDCsTnBp (sections 1 to 14)
area: "Area 3: Data, Analytics and Reporting"
presenter: Mei (AI-generated presenter)
challenger: [SPANISH CHALLENGER] placeholder (questions are read by the narrator; a question card is shown)
author: Flavio Negri
date: 2026-12-21
review: "R01 format, written only from the article v1.0. Please check: Start Center table names (SCTEMPLATE, SCCONFIG, RSCONFIG, KPIMAIN, QUERY) are always said to be confirmed for your release via MAXATTRIBUTE; the DB2, ORACLE and SQL SERVER 'start of today' expressions in chapter 07; the Power BI row-level security statement (applies to Viewer, not Admin, Member or Contributor) against Microsoft Learn; the IBM Start Center performance guidance (one or two result set portlets per template). All organisations and figures are synthetic."
---
# From Start Centers to Microsoft Power BI: Moving IBM Maximo Operational Dashboards

WORDS: 1885

## 01 The Start Center story
BAR: The Start Center story
NARRATION:
Every Maximo estate has a Start Center story. In the first year somebody builds a tidy template for supervisors: a result set of overdue work orders, a KPI gauge for preventive maintenance compliance, an inbox, and a few favourite applications. Ten years later there are thirty templates, a hundred result set portlets, KPIs that nobody remembers creating, and a planning manager who exports a result set to a spreadsheet every Monday, pastes it into a workbook and sends a chart to the operations director.

By then the organisation usually owns Microsoft Power BI, and someone asks why the maintenance dashboards still live inside Maximo. The question is fair, but the answer is not to move everything. This video shows how to decide which portlets move, which stay, and how to rebuild the ones that move so the numbers agree from day one.
SCREEN: cards
HEADING: Ten years of Start Centers
- Templates grow | Thirty templates and a hundred result set portlets | thirty templates, a hundred result set portlets
- Forgotten KPIs | Measures nobody remembers creating | KPIs that nobody remembers creating
- The Monday spreadsheet | Exported, pasted and emailed every week | exports a result set to a spreadsheet every Monday

## 02 What a Start Center does well
BAR: What Start Centers do well
NARRATION:
A Start Center is the landing page a Maximo user sees after logging in. It is built from a template assigned through security groups, and each template is a layout of portlets: result sets, KPIs, inboxes, bulletin boards, favourite applications and report lists.

Two features of Start Centers matter most. First, they are inside the transaction. A supervisor clicks a row and the work order opens, ready to change, route or assign. Second, they inherit Maximo security. A result set runs the saved query as the logged-in user, so site, organisation and data restrictions apply without anyone designing them.
QUESTION: So can Power BI simply replace Start Centers?
Not natively. Power BI can link to a record with a URL and apply row-level security, but both must be designed and maintained. A straight replacement that ignores these two points is a downgrade.
SCREEN: check
HEADING: Two things Start Centers give for free
- Inside the transaction | Click a row and the work order opens | they are inside the transaction
- Inherited security | Saved queries run as the logged-in user | they inherit Maximo security
- Not native in Power BI | Links and row-level security must be designed | both must be designed and maintained

## 03 What Start Centers do badly
BAR: What Start Centers do badly
NARRATION:
Start Centers also have well-known weaknesses. Performance comes first. Every database-backed portlet runs its query when the Start Center loads. IBM's Start Center performance guidance recommends no more than one or two result set portlets per template, warns that live KPIs which query on every load cause delays and database load, and suggests reading KPI values from a table refreshed by a cron task instead.

Then there is no history. A result set shows the state now, so it cannot tell you whether the backlog is growing. There is no cross-system view, because a Start Center sees Maximo only. Executives who never log in cannot see Start Centers at all, hence the Monday spreadsheet. And ownership is unclear, because templates are often edited by local administrators and nobody can say which version of overdue is the official one.
SCREEN: cards
HEADING: Why the conversation starts
- Load at login | One or two result set portlets per template, says IBM | no more than one or two result set portlets per template
- No history | A result set shows only the state now | A result set shows the state now
- Maximo only | No finance, supplier or sensor data alongside | a Start Center sees Maximo only
- Unclear ownership | Several versions of overdue, none official | nobody can say which version of overdue is the official one

## 04 Keep, move, split or retire
BAR: Keep, move, split or retire
NARRATION:
The useful unit of decision is the portlet, not the template. For each portlet, ask three questions. Does the user act on the rows? If supervisors open records from the list, it is an action list, and it stays in Maximo. Does anyone need trend, comparison or a cross-system view? Then the measure belongs in Power BI. And who reads it? If the readers do not use Maximo daily, it belongs there too.

That gives four outcomes. Keep covers inboxes, assignments, my open work orders and approvals. Move covers KPI gauges for compliance, backlog and mean time to repair, counting result sets, and anything exported weekly to a spreadsheet. Split is for a portlet used both ways, such as overdue preventive work: a lean action list stays in Maximo, and the count, trend and comparison move to Power BI, both reading the same definition. Retire covers portlets nobody has opened in months, duplicates and broken queries.
SCREEN: cards
HEADING: Four outcomes per portlet
- Keep | Action lists, inboxes, approvals stay in Maximo | it is an action list, and it stays in Maximo
- Move | KPI gauges and counting lists go to Power BI | the measure belongs in Power BI
- Split | Action list in Maximo, count and trend in Power BI | Split is for a portlet used both ways
- Retire | Unused, duplicate or broken portlets are removed | Retire covers portlets nobody has opened in months

## 05 Inventory the estate
BAR: Inventory the estate
NARRATION:
You cannot decide portlet by portlet without a list of portlets. The configuration is held in Maximo tables, but table and column names differ between releases and configurations, so ask Maximo's own metadata first. A read-only query on MAXATTRIBUTE, for objects such as SCTEMPLATE, SCCONFIG, RSCONFIG, KPIMAIN and QUERY, lists the persistent attributes in your database, and it is the same on DB2, ORACLE and SQL SERVER. If an object returns no rows, your release stores that part elsewhere, so confirm for your release.

Result set portlets point at saved queries, which live in the QUERY table with the application, the query name, the owner, the public flag and the where clause text. Export the full clause text, because it is the definition you will translate. Then build one inventory sheet, with one row per portlet, recording the decision and the definition owner.
SCREEN: code2
HEADING: Ask the metadata first
- Discover | MAXATTRIBUTE lists Start Center and KPI attributes | A read-only query on MAXATTRIBUTE
- Saved queries | QUERY holds application, owner and where clause | live in the QUERY table
- Inventory sheet | One row per portlet, with decision and owner | with one row per portlet

## 06 One definition per measure
BAR: One definition per measure
NARRATION:
The hardest part of this work is not Power BI. It is getting the business to agree what overdue means, once. The inventory usually reveals three or four versions of the same idea. One result set uses the target completion date, another uses the scheduled finish, a KPI excludes work orders waiting for approval, and a spreadsheet excludes low-priority corrective work. Each gives a different number, and each has a defender.

So write a measure definition card for every measure that moves: the plain-English definition, the grain, the status logic, the date logic, the exclusions, the owner, and the old sources it replaces. Beware status synonyms. Maximo lets organisations define their own status values that map to an internal value. A query that tests the status for COMP misses a local synonym such as FINISHED whose internal value is COMP. Always map through the synonym domain.
QUESTION: Why not just let each team keep its own version of overdue?
Because two numbers for the same measure, in two tools, is exactly how trust in a dashboard is lost. One definition, one owner, signed.
SCREEN: check
HEADING: The measure definition card
- Plain English | One sentence the owner signs | the plain-English definition
- Status logic | Map local synonyms to internal values | Always map through the synonym domain
- Owner | One named owner per measure | One definition, one owner, signed

## 07 The reference query
BAR: The reference query
NARRATION:
Write the agreed definition as a read-only reference query, keep it in version control, and use it as the test oracle for Power BI. For overdue preventive work orders by site, the query joins WORKORDER to SYNONYMDOMAIN on the work order status domain, excludes tasks and history records, keeps the PM work type, and excludes internal statuses complete, closed and cancelled.

Only the date test changes between dialects. On DB2, the target completion date is compared with TIMESTAMP of CURRENT DATE. On ORACLE, with TRUNC of SYSDATE. On SQL SERVER, GETDATE is cast to a date and back to datetime2. All three mean the start of today, on the database server's clock.

Check three details. The synonym join can return more than one row per work order if a status is defined at several levels, so compare with a count of distinct work orders. PM is a common work type convention, not a rule. And if sites span time zones, decide whether today means the site's local date, and write it on the card.
SCREEN: code2
HEADING: Start of today, three dialects
- DB2 | targcompdate < TIMESTAMP(CURRENT DATE) | TIMESTAMP of CURRENT DATE
- ORACLE | targcompdate < TRUNC(SYSDATE) | TRUNC of SYSDATE
- SQL SERVER | GETDATE cast to date, then to datetime2 | cast to a date and back to datetime2
- Check | Distinct work orders, work types, time zones | compare with a count of distinct work orders

## 08 Design the Power BI side
BAR: Design the Power BI side
NARRATION:
There are four realistic ways to feed Power BI from Maximo. A read replica or reporting copy suits most estates and puts no load on production. A reporting warehouse suits cross-system dashboards and history. Direct query on production suits very small estates only, because it brings back the load problem. And Maximo APIs suit small volumes or cloud estates without database access. For Maximo Application Suite estates, direct database access may be restricted, so confirm what your hosting model allows.

For operational dashboards, scheduled import refreshed several times a day is usually enough, because supervisors who need the current minute already have Maximo. Keep the model small: a work order fact table, site, asset, location and date dimensions, a user-to-site security table, and a daily snapshot table. Calculate the open and overdue flags in the source view, using the reference query logic, rather than in DAX.

The snapshot table is what Start Centers could never give you: the backlog as it was on each day. Start it now, because history cannot be recreated later.
SCREEN: flow
HEADING: From Maximo to Power BI
- Source | Reporting copy, not production | A read replica or reporting copy suits most estates
- Refresh | Scheduled import, several times a day | scheduled import refreshed several times a day
- Flags | Open and overdue calculated in the source view | rather than in DAX
- Snapshot | Daily backlog history from day one | history cannot be recreated later

## 09 Security and the link back
BAR: Security and the link back
NARRATION:
A Start Center result set respects the user's site access. A Power BI report does not, unless you design it to. Microsoft documents dynamic row-level security with a rule that compares a user-mapping table with USERPRINCIPALNAME, and notes that row-level security applies to users with the Viewer role in the workspace, not to Admin, Member or Contributor roles.

In practice, build the user-to-site table from Maximo's own security configuration on each refresh, mapped to the sign-in names Power BI uses. That mapping is often the messiest part, so agree it early. Publish to an app, give readers Viewer access only, and test as real reader accounts, never as the workspace owner.

Then give back the thing supervisors miss most. Add a URL column to every detail table that opens the work order in Maximo, where the user's own security applies. Confirm the URL pattern for your release, because in Maximo Application Suite the host name and path differ from IBM Maximo 7.6.1.x.
SCREEN: check
HEADING: Rebuild what Start Centers gave for free
- Row-level security | Built from Maximo site authorisations on each refresh | build the user-to-site table
- Test as a Viewer | Editors bypass the rule, so owner tests mislead | test as real reader accounts
- Link back | URL column opens the record in Maximo | Add a URL column to every detail table

## 10 Reconcile, then switch
BAR: Reconcile, then switch
NARRATION:
A dashboard that disagrees with the Start Center on the first morning will not be trusted again. So reconcile on a frozen point in time. Refresh the reporting copy and Power BI at a known time, run the reference query against the same copy, compare by site and then by work order key, never only on totals, and explain every difference.

The causes repeat. If Power BI is higher by a handful per site, tasks or history records were not excluded. If it is lower, status synonyms were tested by value. If it is off by a day's worth, the date boundary or the time zone is wrong. And a difference that changes during the day means you are comparing live Maximo with an older copy.

Then run in parallel. Keep the portlet and the Power BI page side by side for two to four weeks, including one month end, with the owner signing off each measure. Only then remove the portlet from the template.
SCREEN: check
HEADING: Before anyone switches
- Frozen point | Refresh both sides at a known time | reconcile on a frozen point in time
- Key level | Compare by site, then by work order key | never only on totals
- Parallel run | Two to four weeks, including a month end | including one month end

## 11 A synthetic example
BAR: A synthetic example
NARRATION:
Here is a synthetic example. Calderbrook Asset Services is an invented maintenance organisation running IBM Maximo 7.6.1.2 on ORACLE across three sites, with around 160 users, planning Maximo Application Suite 9.2. The inventory found 14 templates, 71 result set portlets and 26 KPIs. The decisions were 29 Keep, 17 Move, eight Split and 17 Retire.

The inventory also found four versions of overdue PM. The planning manager chose target completion date, internal status not complete, closed or cancelled, and work waiting for approval included, because unapproved preventive work past its target is still a compliance risk.

On the first comparison, Power BI showed 412 overdue against 389 in the old KPI. The key-level check found 19 tasks wrongly included and four work orders in a local on-hold status that the old KPI excluded by value. After the fix, it was 393 against 389, fully explained. The Monday spreadsheet stopped, and the operations director now reads a twelve-week backlog trend that did not exist before.
SCREEN: cards
HEADING: Calderbrook, an invented estate
- Decisions | 29 Keep, 17 Move, eight Split, 17 Retire | 29 Keep, 17 Move, eight Split and 17 Retire
- First comparison | 412 in Power BI against 389 in the KPI | Power BI showed 412 overdue against 389
- After the fix | 393 against 389, every difference explained | 393 against 389, fully explained

## 12 Close
BAR: Close
NARRATION:
To sum up, decide portlet by portlet, not template by template: keep, move, split or retire. Agree one definition per measure, write it as a reference query, and test Power BI against it at work order level. Rebuild site security deliberately with dynamic row-level security, and test as a real Viewer. Start a daily snapshot on day one, because trends need history you cannot recreate. And run in parallel through a month end before you switch off a portlet.

If you are also moving to Maximo Application Suite, take the dashboard decision inside that programme, and check every kept saved query for dialect issues if the database changes. The full article on the topic page at scaitechs.com has the queries, the model and the checklist.

The presenter and voice in this video are AI-generated. This is general information only, and every example is synthetic.
SCREEN: cards
HEADING: Three things to remember
- Decide per portlet | Keep, move, split or retire | decide portlet by portlet
- One definition | Reference query as the test oracle | Agree one definition per measure
- Snapshot on day one | Trends need history you cannot recreate | Start a daily snapshot on day one

## SHORT
HOOK: Your Start Center already gives you two things Power BI does not.
NARRATION:
Many Maximo estates want to move their Start Center dashboards to Microsoft Power BI. It is a fair idea, but moving everything is a downgrade, because Start Centers do two things Power BI does not do natively. They are inside the transaction, so a supervisor clicks a row and the work order opens. And they inherit Maximo security, because a result set runs as the logged-in user.

So decide portlet by portlet, not template by template. If people act on the rows, keep the portlet in Maximo. If someone needs a trend, a comparison or a cross-system view, or the readers never log in to Maximo, move the measure to Power BI. If a portlet is used both ways, split it: a lean action list in Maximo, and the count and trend in Power BI. And retire the duplicates, the broken queries and the portlets nobody has opened in months.

The hard part is not Power BI. It is agreeing what overdue means, once. Write a measure definition card, map statuses through the synonym domain so local synonyms are included, and turn the definition into a read-only reference query that becomes the test oracle. Keep that definition in version control, with one named owner who signs it.

On the Power BI side, use a reporting copy, not production. Build dynamic row-level security from Maximo site authorisations and test it as a real Viewer, because row-level security does not apply to workspace editors. Add a link back to Maximo on every detail table, and start a daily snapshot on day one, because history cannot be recreated.

Finally, reconcile at work order level, never only on totals, and run in parallel through a month end before you switch off a portlet. The full article on the topic page at scaitechs.com has the queries and the checklist. General information only, and every example is synthetic.
SCREEN: cards
HEADING: Start Centers to Power BI
- Keep action lists | Supervisors act on rows inside Maximo | keep the portlet in Maximo
- One definition | A reference query as the test oracle | agreeing what overdue means, once
- Test as a Viewer | Row-level security skips workspace editors | test it as a real Viewer

## REEL
HOOK: Moving every Start Center to Power BI is a downgrade.
NARRATION:
Start Centers do two things Power BI does not do natively. A supervisor clicks a row and the work order opens, and every result set runs with the user's own Maximo security. So decide portlet by portlet. Action lists stay in Maximo. Counts, trends and cross-system views move to Power BI. Agree one definition of overdue, test Power BI against it at work order level, and start a daily snapshot on day one, because history cannot be recreated later. The full article is on the topic page at scaitechs.com, and every example is synthetic.
SCREEN: cards
HEADING: Decide per portlet
- Stay in Maximo | Action lists people work from | Action lists stay in Maximo
- Move to Power BI | Counts, trends and cross-system views | Counts, trends and cross-system views move to Power BI

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
scaitechs.com | Sky Tecks dot com
DB2 | D B two
ORACLE | or-uh-kul
SQL SERVER | sequel server
KPI | K P I
KPIs | K P Is
DAX | dax
SSRS | S S R S
BIRT | burt
MAXATTRIBUTE | max attribute
SCTEMPLATE | S C template
SCCONFIG | S C config
RSCONFIG | R S config
KPIMAIN | K P I main
WORKORDER | work order
SYNONYMDOMAIN | synonym domain
COMP | comp
PM | P M
TRUNC | trunk
SYSDATE | sys date
GETDATE | get date
datetime2 | date time two
USERPRINCIPALNAME | user principal name
Microsoft Entra | Microsoft en-tra
IBM Maximo 7.6.1.2 | I B M Maximo seven point six point one point two
IBM Maximo 7.6.1.x | I B M Maximo seven point six point one point x
Maximo Application Suite 9.2 | Maximo Application Suite nine point two

## CHANGES
- v1.0 (20 Dec 2026): first R01 script for this topic, written only from the article v1.0. Other videos named by title only. The topic number is provisional and does not appear in any public text.
- v1.1 (2026-12-21, peer review P4): Microsoft product title kept in title case (SQL Server Reporting Services); facts checked against IBM (Start Center performance, MAXATTRIBUTE, QUERY, SYNONYMDOMAIN) and Microsoft Learn (row-level security Viewer scope); narration word count unchanged (runtime cap 14:30); end-card disclaimer gains the vendor line in scene plan v3.1; code windows labelled "Illustrative, confirm for your release".
- v1.2 (21 Dec 2026): trimmed for length (v1.1 measured 15:07 with Azure, including the 20 s end hold, over the 15:00 cap); 135 spoken words abbreviated (2020 to 1885), aiming at about 14:07. Removed the cross-reference to related videos in the close, the repeated "action lists stay in Maximo" summary line, the visuals-limited aside and the long Entra mapping clause (the mapping is still named and shown on screen); shortened the method sentence, the two-features and downgrade sentences, the metadata advice, the direct-query, snapshot, dialect and reconciliation sentences and the close. No figure, public-source statement (IBM performance guidance, Microsoft row-level security scope), caution, disclaimer, AI-presenter notice or on-screen anchor removed. Same word edits applied to NT23_SceneCues_v3.2.md. Review: self-review cycle 1 restored the "Start Centers" antecedent in the two-features sentence and named Start Centers in the executives sentence; independent peer review (cycle 2) approved with two fixes, applied: "the ones that move" restored in the method sentence, and "site security ... with dynamic row-level security" restored in the close.
