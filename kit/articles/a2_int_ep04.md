---
title: Lightweight Integration Governance for Maximo Application Suite
lead: Know every interface you run, who owns it and what breaks if it stops. This article shows how to find the interfaces nobody listed, rank them on one page, keep a catalogue of fifteen fields, and run a review board in thirty minutes.
theme: maximo
photo: plant
---
## Twenty Interfaces Became Thirty-Four in Two Weeks

The whiteboard said twenty interfaces, and everyone agreed. Two weeks later the count was thirty-four, and three of the new ones moved money. This invented organisation is our example. Its governance is sized for a Maximo team, not for a governance department.

Look in three places, and cover at least one month-end.

:::fig bars
{"title":"Where the Interfaces Were Found","alt":"Bar chart of the interfaces found by each method in the example. The Manage configuration listed 20, traffic logs added 11, and people added 3. The total is 34.","items":[["Configuration",20,"20"],["Traffic logs",11,"11 more"],["People",3,"3 more"]],"why":"Configuration shows what was built, traffic what runs, people what matters.","note":"Illustrative figures. Total: 34."}
:::

**The configuration of Manage.** These read-only queries list what the integration framework knows. The table names are typical of Maximo 7.6 and Manage databases, so confirm them in yours.

```sql
SELECT extsysname, enabled FROM maxextsystem ORDER BY extsysname;
-- enterprise services
SELECT extsysname, ifacename, enabled FROM maxextifacein  ORDER BY 1, 2;
-- publish channels
SELECT extsysname, ifacename, enabled FROM maxextifaceout ORDER BY 1, 2;
-- endpoints: never select passwords
SELECT endpointname, property, value FROM maxendpointdtl
 WHERE property IN ('URL','ENDPOINTURL','HOST','DESTJNDINAME','FILEDIR') ORDER BY 1;
SELECT crontaskname, instancename, active FROM crontaskinstance
 WHERE crontaskname LIKE 'JMS%' OR crontaskname LIKE '%KAFKA%'
    OR crontaskname LIKE '%FILECONS%' OR crontaskname LIKE 'IFACETABLE%';
```

**The traffic.** Group the logs of the gateway, proxy or route by caller (source address, or the user of the API key) and by URL path. The eleven new callers did not use the integration framework at all. They were reports, a mobile add-on, two scripts on a shared server, and others.

**The people.** Ask every department head one question: what would break for you if Maximo stopped answering for a day? This found a planner’s spreadsheet that refreshes every morning. It also found a month-end report that runs only four days a month, so a short log sample misses it.

## Rank Them All on One Page

A list of thirty-four rows does not show what comes first. Score each interface from 1 to 5 on two questions, in one meeting. Keep it rough. Time spent on “3 or 4?” is time not spent on the 5s.

| Question | Score 1 | Score 3 | Score 5 |
|---|---|---|---|
| **Impact** if it stops for a day | Inconvenience | A team works around it | Money, safety or a legal duty |
| **Health** (5 is the worst) | Owner, known login, monitoring and a test | Two of the four | None of the four |

In the example, three interfaces landed in the worst corner: high impact, no owner, no monitoring. Two of them sent invoices. Each interface then gets one decision.

:::fig columns
{"title":"Adopt, Replace or Retire","alt":"Three decisions with counts from the example. Adopt, 22 interfaces: it works, it is needed and it can reach the standard. Replace, 7 interfaces: needed, but built on something the new platform will not support, such as legacy REST, MAXAUTH or a removed API. Retire, 5 interfaces: nobody can name a user after a fair search.","cols":[{"title":"Adopt: 22","icon":"circle-check","color":"green","fit":"It works and is needed","points":[["y","Bring it up to standard"],["y","Name its owners"]]},{"title":"Replace: 7","icon":"refresh-cw","color":"yellow","fit":"Built on something that goes away","points":[["-","Legacy REST, MAXAUTH, removed APIs"],["-","Goes into the migration plan"]]},{"title":"Retire: 5","icon":"trash-2","color":"grey","fit":"Nobody can name a user","points":[["-","Announce a switch-off date"],["-","Search fairly first"]]}],"note":"Illustrative figures."}
:::

For each replacement, record a partner contact and the partner’s earliest change window.

:::warn
**Do not switch off a money flow to see who shouts.** That test is acceptable for a dashboard. It is never acceptable for anything that moves money.
:::

## Test the Catalogue With a Real Question

Before you invest in a catalogue, decide how you will know that it works. Give it a real change notice, and time the answer.

The example used a vendor change. Practitioners report that Maximo Application Suite 9.2 removes the user management APIs deprecated in 9.1: user creation, workspace assignment and role assignment. They also report that the task that synchronised users between the suite and Manage is gone. Confirm the exact list in IBM’s 9.2 documentation for your build. The question was: which of our interfaces call those?

:::fig matrix
{"title":"One Question, Two Answers","alt":"The same question answered without and with a catalogue. Without a catalogue it took 6 working days of emails and found 1 interface. With the catalogue it took 4 minutes, by filtering one column, and found 2 interfaces.","heads":["Without a catalogue","With the catalogue"],"rows":[{"icon":"clock","label":"Time","color":"blue","cells":["6 working days of emails","4 minutes, one filter"]},{"icon":"search","label":"Found","color":"teal","cells":["1: the one people remembered","2: both of them"]}],"note":"Illustrative figures."}
:::

The second interface was a sign-up portal for contractors that nobody in IT knew before the search. Both rows got a dated action. The team rewrote the user script for the supported method. The portal’s owner booked the change with the supplier in the same week, months before the upgrade.

That is the purpose of a catalogue: a fast answer during a change, or at 02:00.

## Fifteen Fields, All of Them Filled

Design the catalogue from the questions people ask during incidents and changes. Every field must answer one of them.

| Question | Fields |
|---|---|
| What is it? | ID, plain name, status, version |
| Who do I call? | Business owner, technical owner, reprocessing owner (each with a deputy), partner contact |
| What does it touch? | Route, Manage parts (object structure, channel or service, endpoint), integration user |
| How does it get in? | Login method, key expiry, partner certificate expiry |
| Does it use anything that is going away? | Removed or deprecated APIs: yes or no, and which |
| How would we know that it failed? | Alert rule, and who receives it |
| What breaks if it stops? | Impact score |
| Can we prove that it works? | Link to the regression test, and date of the last run |
| What is still open? | Open conditions from the board |

That is about fifteen fields. A spreadsheet or a wiki table is enough. One row looks like this:

```yaml
id: INT-007
name: Approved purchase orders to finance
status: live       # proposed | build | live | changing | retiring | retired
version: 2.1
owners:
  business: "Head of Finance Operations (deputy: AP lead)"
  technical: "Integration lead (deputy: developer 2)"
  reprocessing: AP lead
  partner_contact: Finance system support desk
route: publish channel -> sequential queue -> HTTPS endpoint
manage_parts: [ACM_FIN_PO_OS, ACM_FIN_PO_PC, ACM_FIN_EP]
integration_user: INT_FIN_A       # rotation pair INT_FIN_B
auth: API key, expires 2027-03-31
partner_cert_expiry: 2027-01-14   # inside 60 days: on the next expiry list
uses_removed_or_deprecated_apis: no
alert: >
  queue depth > 0 for 15 min, or any Message Reprocessing entry
  -> AP lead + integration on-call
impact: 5 (invoices)
test: regression collection INT-007, last run 2026-12-18
open_conditions: []
```

:::case
{"title":"The Catalogue With Too Many Columns","what":"The first draft had 62 columns. A month later, only 9 were filled for every row, and nobody trusted the rest.","why":"A field that nobody fills is worse than no field. It suggests that the answer is known.","fix":"The team cut the catalogue to fifteen fields and filled every one."}
:::

Compare the catalogue with reality once a month. Run the configuration queries and the log grouping again. Anything without a row is a new, unregistered interface. If a live row has no traffic for a month, ask its owner: some interfaces run only at year-end. Run the regression tests of every live interface after each update of the suite.

Maximo Application Suite 9.2 also lets external AI agents connect through a Maximo MCP server. Give each agent connection a catalogue row, an owner and its own integration user, as you do for any partner.

## A Changed Meaning Is a Breaking Change

The Manage team added a status between COMP (completed) and CLOSE, to hold jobs that wait for a quality check. It was a sensible decision. But the finance interface sent work orders when they reached CLOSE. Overnight, about a fifth of the month’s completed work stopped reaching finance before month-end. Finance received 1,185 work orders in October and only 960 in November. The month-end estimates came out wrong.

No field changed and no message failed. The gap appeared only because a daily count between Manage and finance no longer matched. That check existed because the catalogue row required it.

| Minor change: tell the board | Major change: new version, run both |
|---|---|
| New optional field | Removed or renamed field, changed type, or new mandatory field |
| New value that consumers may ignore | Changed meaning of a status, code or date |
| Same object structure or topic | New object structure or topic, in parallel, with a retirement date |

Consumers must ignore fields they do not recognise. REST consumers that select fields by name are protected automatically.

## Name the Two Owners Everyone Forgets

Every interface in the example had a technical owner. Two other roles were missing almost everywhere.

:::fig hub
{"title":"Three Owners for Every Interface","alt":"One interface in the centre with three owners. The business owner decides data rules and accepts the risk of a workaround. The reprocessing owner decides whether a failed message is fixed, resubmitted or dropped. The technical owner rotates keys and certificates and makes changes.","center":["plug","One interface"],"items":[["handshake","Business owner","decides data rules, accepts risk"],["wrench","Reprocessing owner","fix, resubmit or drop"],["user-cog","Technical owner","keys, certificates, changes"]]}
:::

Without a reprocessing owner, failed messages wait, because nobody feels entitled to decide.

| Activity | Business owner | Technical owner | Reprocessing owner | Platform team |
|---|---|---|---|---|
| Decide data rules | A | C | I | I |
| Repair a failed message | I | C | R | I |
| Rotate keys and certificates | I | R | I | C |
| Approve a breaking change | A | R | C | C |

R is responsible, A is accountable, C is consulted, I is informed.

An owner counts only as a named person, not a mailbox. The owner has a deputy and is on the alert route, and their manager has agreed. In the example, naming owners for the top ten interfaces took eight days, mostly waiting for managers. It was the cheapest week of the programme.

## Make Promises You Can Measure

Each important interface makes two promises. **Time:** for example, an approved order reaches finance within 15 minutes on 99 days in 100. **Completeness:** what left Manage today matches what the partner received.

Add an alert for **silence**. An interface that normally sends 300 messages by 07:00 and has sent none is failing, even with no error anywhere.

| Signal | Source | Who receives it |
|---|---|---|
| Queue grows with no processing | JMS provider metrics or scheduled checks | Reprocessing owner and integration on-call |
| New Message Reprocessing entry, critical interfaces | Scheduled query or automation script | Reprocessing owner |
| Kafka consumer lag at half of the retention | Provider metrics or `kafka-consumer-groups.sh --describe` | Integration on-call |
| Daily counts do not match | Reconciliation query on both sides | Reprocessing owner, business owner |
| Silence past the expected time | Last message in Message Tracking | Reprocessing owner |
| Key or certificate expires in 60 or 30 days | Catalogue dates | Technical owner |

Each interface also has a one-page runbook. It says how to check its health, how to reprocess or set aside a message, how to rotate the key and certificates, and who to call at the partner. If the runbook needs ten pages, the interface needs a new design.

## Run the Board in Thirty Minutes

The members are the integration lead as chair, a platform representative, a security representative and the business owner of the item. The partner’s technical lead joins when relevant. Three people are enough to decide. The board meets every two weeks, with a fixed agenda.

:::fig timeline
{"title":"One Fixed Agenda","alt":"Agenda of a 30-minute board. Minutes 1 to 5: close the conditions set last time. Minutes 6 to 20: new interfaces and breaking changes. Minutes 21 to 25: keys and certificates that expire in the next 60 days. Minutes 26 to 30: retirements and decisions.","total":30,"items":[["Close old conditions",1,5,"teal"],["New interfaces, breaking changes",6,20,"blue"],["Keys and certificates, next 60 days",21,25,"coral"],["Retirements, decisions",26,30,"purple"]],"note":"Minutes."}
:::

Each new interface arrives with its catalogue row and a short specification. New partners and new login methods also come to the board. Small additions need only a peer review. Urgent items go by email against the same checklist.

:::tip
**Track conditions, do not trust them.** Every condition of an approval goes on the catalogue row as an open item. Go-live waits until it is closed.
:::

## Agree Names, Environments and Promotion

| Item | Convention (example prefix ACM) | Example |
|---|---|---|
| Object structure | `<prefix>_<system>_<object>_OS` | `ACM_FIN_PO_OS` |
| Publish channel, enterprise service, invocation channel | Same stem, with `_PC`, `_ES`, `_IC` | `ACM_FIN_PO_PC` |
| Endpoint | `<prefix>_<system>_EP` | `ACM_FIN_EP` |
| Integration users | `INT_<system>_A` and `_B`, a rotation pair | `INT_FIN_A` |
| Security group | `INT_<system>` | `INT_FIN` |
| Kafka business topic | `<domain>.<entity>.<event>.v<major>` | `maint.workorder.statuschanged.v2` |

- **Never use the prefixes of the product**, such as `MX`. Check the length limits for names in your configuration first.
- **Names are the same in every environment.** URLs and credentials differ. Set them after import, and never ship them in the package.
- **Move the parts with Migration Manager packages**, as in Maximo 7.6. Keep each package in version control with the interface ID and version.
- **Pair environments early.** Partners often have fewer than you. For the gaps, a mock service that accepts and logs a message covers most of your tests. Use masked or invented test data.

:::warn
**Never share a key or an integration user between test and production.** In the example they once shared a user, and a tester’s 500 dummy orders reached the real finance system.
:::

## Keep It Alive Through Normal Work

Nobody audits the catalogue. Each row has a status that changes when work already happens, so updating it is part of finishing the job.

:::fig steps
{"title":"The Six Statuses of an Interface","alt":"Six statuses in order. Proposed: someone asks for an interface. Build: work starts. Live: go-live with all conditions closed. Changing: a change request opens. Retiring: a switch-off date is set. Retired: switched off and credentials revoked.","items":[["lightbulb","Proposed: someone asks"],["hammer","Build: work starts"],["play","Live: all conditions closed"],["pencil","Changing: a request opens"],["calendar","Retiring: a date is set"],["archive","Retired: credentials revoked"]],"cols":3}
:::

The requester and the integration lead set “proposed”. The integration lead sets “live”. The business owner sets “retiring”. The technical owner sets “build”, “changing” and “retired”.

## Your First Thirty Days

| Week | Do | Result |
|---|---|---|
| 1 | Search the configuration, the traffic and the people | A raw list with sources |
| 2 | Score impact and health, decide, and test with a real change notice | A ranked page and a test result |
| 3 | Name business and reprocessing owners for the top ten, and add their alerts | Ten interfaces with owners |
| 4 | Hold the first 30-minute board | Conditions on the rows |

:::checklist
{"title":"You are done when","items":[["search","The search covered configuration, traffic, people and a month-end"],["gauge","Every interface has two scores and a decision"],["timer","The catalogue answers a real change notice in minutes"],["list-checks","Every field answers a question, and every row is full"],["users","Owners are named people with deputies"],["bell","Important interfaces have time, completeness and silence alerts"]]}
:::

The catalogue is also the start of an [upgrade impact assessment](/insights-maximo-integration-upgrade-impact). If you still have to choose the routes, begin with [deciding the approach once](/insights-integration-approach-decision).

## Sources

- [IBM Docs: Maximo Manage integration framework](https://www.ibm.com/docs/SSLPL8_latest/com.ibm.mif.doc/)
- [IBM Docs: Integration by using Apache Kafka in Manage](https://www.ibm.com/docs/SSLPL8_latest/com.ibm.mif.doc/kafka/c_kafka_overview.html)
- [IBM Docs: Integrating with external systems in the suite](https://www.ibm.com/docs/SSRHPA_cd/appsuite/upgrade_eam_to_mas/t_integration.html)
- [IBM Docs: Guidelines for the Manage customisation archive](https://ibm.com/docs/SSLPL8_cd/com.ibm.mam.doc/manage_deploy/c_mas_man_customization_archive.html)
- [IBM: Maximo REST API guide](https://ibm-maximo-dev.github.io/maximo-restapi-documentation/)
- [IBM Support: Continuous outbound queue behaviour](https://www.ibm.com/support/pages/continuous-outbound-queue)
- IBM Community blog on what changed for Maximo integrations in 9.1 and 9.2 (December 2026), community.ibm.com
- [The Maximo Guys: 9.2 upgrade watch-list (August 2026, practitioner source)](https://themaximoguys.ai/blog/mas-92-upgrade-watchlist)
- IBM Community discussion on best practices for REST and OSLC integrations (retrieved December 2026), community.ibm.com
- [Bruno Portaluri, MaximoDev: Integration Framework articles](https://bportaluri.com/pages/integration-framework/)
