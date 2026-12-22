# Lightweight Integration Governance for Maximo Application Suite 9: From 20 Interfaces to 34 in Two Weeks

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

The whiteboard said twenty interfaces, and everyone agreed. Two weeks later the count was thirty-four, and three of the new ones moved money. This guide follows that synthetic organisation through thirty days: how they found the other fourteen, how they ranked thirty-four interfaces on one page, the change notice they used to test their catalogue, the fifteen fields that survived, the status change that quietly broke month-end, and the thirty-minute board that keeps it all current. It is governance sized for a Maximo team, not for a governance department.

## 1. Discover: three places to look

**1.1 Manage's configuration.** Read-only queries list what the integration framework knows (table names as in typical Maximo 7.6 and Manage databases; confirm in yours):

```sql
SELECT extsysname, enabled FROM maxextsystem ORDER BY extsysname;
SELECT extsysname, ifacename, enabled FROM maxextifacein  ORDER BY 1, 2;   -- enterprise services
SELECT extsysname, ifacename, enabled FROM maxextifaceout ORDER BY 1, 2;   -- publish channels
SELECT endpointname, property, value FROM maxendpointdtl
 WHERE property IN ('URL','HOST','DESTJNDINAME','FILEDIR') ORDER BY 1;    -- never select passwords
SELECT crontaskname, instancename, active FROM crontaskinstance
 WHERE crontaskname LIKE 'JMS%' OR crontaskname LIKE '%KAFKA%';
```

In the synthetic case this produced the twenty everyone knew.

**1.2 Traffic.** Gateway, proxy or route logs, grouped by caller (source address, API key's user, or both) and by URL path. This found eleven more callers, none of which used the integration framework: reports pulling data through the API, a mobile add-on, two scripts on a shared server, and others.

**1.3 People.** One question to every department head: *what would break for you if Maximo stopped answering for a day?* This found the last three, including a planner's spreadsheet refreshed every morning and a month-end report that only runs four days a month and so rarely appears in a short log sample.

Configuration tells you what someone built. Traffic tells you what actually runs. People tell you what matters.

## 2. Triage: thirty-four interfaces on one page

A list of thirty-four rows tells you nothing about priority. Score each interface on two axes, 1 to 5, in a single meeting. Keep it crude; arguing over 3 versus 4 is time not spent on the 5s.

| Axis | 1 | 3 | 5 |
|---|---|---|---|
| **Impact** if stopped for a day | Inconvenience | A team works around it | Money, safety or a legal duty affected |
| **Health** (inverted: 5 = worst) | Owner, known authentication, monitoring and a test | Two of the four | None of the four |

> **Diagram for the illustrator (hero):** a 5×5 heat map, impact on the vertical axis, poor health on the horizontal. Thirty-four dots; three pulse red in the top-right cell (two labelled "invoices"); a grey cluster bottom-left. In the video, the dots drift towards green as owners are named.

In the synthetic case, three interfaces landed in the worst corner: high impact, no owner, no monitoring. Two of them sent invoices.

Each interface then gets one decision:

| Decision | When | Count (synthetic) |
|---|---|---|
| **Adopt** | It works, it is needed, and it can be brought up to standard | 22 |
| **Replace** | Needed, but built on something the new platform will not support (legacy REST, MAXAUTH, a removed API) | 7 |
| **Retire** | Nobody can name a user after a fair search | 5 |

Replacements go straight into the migration plan with a partner contact and the partner's earliest change window. Retirements get an announced switch-off date. A "scream test" (switch off and see who shouts) is acceptable for a dashboard; never for anything that moves money.

## 3. The test every catalogue must pass

Before investing in a catalogue, decide how you will know it works: give it a real change notice and time the answer.

The synthetic organisation used a vendor change. Practitioner reports on Maximo Application Suite 9.2 say that the user management APIs deprecated in 9.1 (user creation, workspace assignment and role assignment) are removed in 9.2, and that the core-to-Manage user synchronisation task is gone (confirm the exact list against IBM's 9.2 documentation for your build). The question: *which of our interfaces call those?*

| | Without a catalogue | With the catalogue |
|---|---|---|
| Time to answer | 6 working days of emails | 4 minutes (filter one column) |
| Interfaces found | 1 (the one people remembered) | 2 |

The second was a contractor onboarding portal that nobody in IT had heard of before discovery. Both rows got a dated action: the provisioning script was rewritten against the supported user management method for the new version, and the portal's business owner booked the change with their supplier the same week, months before the upgrade date.

That is the purpose of a catalogue: to answer a question fast, during a change or at 02:00.

## 4. Fields come from questions

Design the catalogue from the questions asked during incidents and changes, not from a template. Every field must answer one of them.

| Question | Fields |
|---|---|
| What is it? | ID, plain name, status, version |
| Who do I call? | Business owner, technical owner, reprocessing owner (each with a deputy), partner contact |
| What does it touch? | Route; Manage parts (object structure, channel or service, endpoint); integration user |
| How does it get in? | Authentication method; key expiry; partner certificate expiry |
| Does it use anything going away? | Calls removed or deprecated APIs (yes/no, which) |
| How would we know it failed? | Alert rule and who receives it |
| What breaks if it stops? | Impact score |
| Can we prove it works? | Link to regression test and date last run |
| What is still open? | Open conditions from the board |

About fifteen fields. A spreadsheet or a wiki table is enough. What matters is one list, kept current.

**One row (synthetic):**

```yaml
id: INT-007
name: Approved purchase orders to finance
status: live            # proposed | build | live | changing | retiring | retired
version: 2.1
owners:
  business: Head of Finance Operations (deputy: AP lead)
  technical: Integration lead (deputy: developer 2)
  reprocessing: AP lead
  partner_contact: Finance system support desk
route: publish channel -> sequential queue -> HTTPS endpoint
manage_parts: [ACM_FIN_PO_OS, ACM_FIN_PO_PC, ACM_FIN_EP]
integration_user: INT_FIN_A          # rotation pair INT_FIN_B
auth: API key, expires 2027-03-31
partner_cert_expiry: 2027-01-14   # inside 60 days: on the next board's expiry list
uses_removed_or_deprecated_apis: no
alert: queue depth > 0 for 15 min, or any Message Reprocessing entry -> AP lead + integration on-call
impact: 5 (invoices)
test: regression collection INT-007, last run 2026-12-18
open_conditions: []
```

**The eighty-column trap.** The common failure is a catalogue with eighty columns, a third of them filled. A field nobody fills is worse than no field: it suggests the answer is known. The synthetic organisation's first draft had 62 columns; a month later only 9 were filled for every row, and nobody trusted the rest. They cut it to the fifteen above and filled every one.

**Copy-ready check that the catalogue matches reality.** Once a month, re-run the configuration queries from section 1.1 and the log grouping from section 1.2 and compare them with the catalogue's IDs. Anything in configuration or traffic without a row is a new unregistered interface; any live row with no traffic for a month is a retirement candidate.

## 5. When a word changes meaning

The Manage team added a status between COMP and CLOSE to hold jobs awaiting a quality check: a sensible decision. The finance interface sent work orders on reaching CLOSE. Overnight, about a fifth of the month's completed work stopped reaching finance before month-end (synthetic: 1,185 in October, 960 in November), and accruals came out wrong.

No field was added or removed and no message failed. It surfaced only because a daily count between Manage and finance stopped matching, and that check existed only because the catalogue row required it.

**Versioning rule, on one card:**

| Minor (tell the board) | Major (new version, run both) |
|---|---|
| New optional field | Removed or renamed field |
| New value that consumers may ignore | Changed meaning of a status, code or date |
| Same object structure or topic | New object structure or topic, run in parallel, with a retirement date in the catalogue |

Consumers must ignore fields they do not recognise; REST consumers that select fields by name are protected automatically.

## 6. Owners: the two roles nobody names

Every interface had a technical owner. Two roles were missing almost everywhere:

- **Business owner**: decides data rules and accepts the risk of a workaround.
- **Reprocessing owner**: decides, when a message fails, whether it is fixed, resubmitted or dropped. Without this person, failed messages wait in Message Reprocessing because nobody feels entitled to decide.

| Activity | Business owner | Technical owner | Reprocessing owner | Platform team |
|---|---|---|---|---|
| Decide data rules | A | C | I | I |
| Fix a failed message | I | C | R | I |
| Rotate keys and certificates | I | R | I | C |
| Approve a breaking change | A | R | C | C |

*(R responsible, A accountable, C consulted, I informed.)*

An owner counts only when it is a named person (not a mailbox), has a deputy, is on the alert route, and their manager has agreed. In the synthetic case, naming real owners for the top ten interfaces took eight days, mostly waiting for managers. It was the cheapest week of the programme.

## 7. Promises you can measure

Each important interface makes two measurable promises, each checked by an alert:

1. **Time**: for example, an approved order reaches finance within 15 minutes on 99 days in 100.
2. **Completeness**: what left Manage today matches what the partner received, checked by a daily count.

Add a **silence** alert: an interface that normally sends 300 messages by 07:00 and has sent none is failing, even with no error anywhere.

| Signal | Source | Who receives it |
|---|---|---|
| Queue depth growing with no processing | JMS provider metrics or scheduled checks | Reprocessing owner + integration on-call |
| New Message Reprocessing entry (critical interfaces) | Scheduled query or automation script | Reprocessing owner |
| Kafka consumer lag at half of retention | Provider metrics or `kafka-consumer-groups.sh --describe` | Integration on-call |
| Daily count mismatch | Reconciliation query on both sides | Business owner |
| Silence past expected time | Last message timestamp from message tracking | Reprocessing owner |
| Key or certificate expiring in 60/30 days | Catalogue dates | Technical owner |

**One-page runbook per interface:** how to check health; how to reprocess or set aside a failed message; how to rotate the key and certificates; who to call at the partner and when. If the runbook needs ten pages, the interface needs redesigning.

## 8. A board that takes thirty minutes

**Members:** integration lead (chair), a platform representative, a security representative, the business owner of the item, and the partner's technical lead when relevant. Quorum: three.

**Fortnightly agenda, fixed:**

| Minutes | Item |
|---|---|
| 00–05 | Close conditions set at the last board |
| 05–20 | New interfaces and breaking changes (each arrives with its catalogue row and a short specification) |
| 20–25 | Keys and certificates expiring in the next 60 days (straight from the catalogue) |
| 25–30 | Retirements and decisions |

**Scope:** breaking changes, new partners and new authentication methods come to the board. Minor additive changes need only a peer review. Urgent items go by email against the same checklist, so nobody waits a fortnight for a fix.

**Conditions are tracked, not trusted.** Every approval condition goes on the catalogue row as an open item, and Go-Live waits until it is closed. That is what makes thirty minutes enough.

## 9. Conventions, on one screen

| Artefact | Convention (example prefix ACM) | Example |
|---|---|---|
| Object structure | `<prefix>_<system>_<object>_OS` | `ACM_FIN_PO_OS` |
| Publish channel / enterprise service / invocation channel | Same stem, suffix `_PC` / `_ES` / `_IC` | `ACM_FIN_PO_PC` |
| Endpoint | `<prefix>_<system>_EP`, identical name in every environment | `ACM_FIN_EP` |
| Integration users | `INT_<system>_A` and `_B` (rotation pair) | `INT_FIN_A` |
| Security group | `INT_<system>` | `INT_FIN` |
| Kafka business topic | `<domain>.<entity>.<event>.v<major>` | `maint.workorder.statuschanged.v2` |

Rules: never use the product's own prefixes (such as `MX`); check name length limits in your configuration before fixing the convention; endpoint values (URLs, credentials) differ per environment, names do not; no key or integration user is shared between test and production. (In the synthetic case, test and production once shared an integration user, and a tester's 500 dummy orders reached the real finance system on a Tuesday morning.)

**Environments.** Partners often have fewer environments than you. Agree early which of theirs pairs with which of yours, and keep a mock service for the gaps; one that accepts a message and logs it covers most of your side of the testing.

## 10. Keeping the catalogue alive

Each row has a status that changes when work already happens:

| Status | Set when | Set by |
|---|---|---|
| Proposed | Someone asks for an interface | Requester, with the integration lead |
| Build | Work starts | Technical owner |
| Live | Go-Live, with all conditions closed | Integration lead |
| Changing | A change request opens | Technical owner |
| Retiring | A switch-off date is set | Business owner |
| Retired | It is switched off and credentials revoked | Technical owner |

Nobody audits the catalogue separately. Updating the row is part of finishing the job.

## 11. The first thirty days

| Week | Do | Output |
|---|---|---|
| 1 | Discover from configuration, traffic and people | Raw list with sources |
| 2 | Triage impact and health; adopt, replace or retire; run a real change notice through the list | Heat map, decisions, test result |
| 3 | Name business and reprocessing owners for the top ten; add their alerts | Owned top ten |
| 4 | Hold the first 30-minute board | Board running, conditions on rows |

## 12. Template to download

**Idea for a downloadable template: "Integration catalogue starter" (spreadsheet).** The fifteen fields of section 4 as columns, with drop-downs for status, route, authentication method and impact; date columns for key and certificate expiry with 60- and 30-day highlighting; a triage sheet that plots impact against health as the heat map in section 2; a board sheet that filters the next 60 days' expiries and the open conditions automatically; and the RACI from section 6 on its own tab.

## 13. Checklist

- [ ] Discovery used configuration, traffic and people, and covered a month-end.
- [ ] Every interface has an impact and health score and a decision.
- [ ] The catalogue answered a real change notice in minutes.
- [ ] Every field answers an incident or change question; every row is filled.
- [ ] Changed meanings are treated as breaking changes.
- [ ] Business and reprocessing owners are named people with deputies.
- [ ] Each important interface has time, completeness and silence alerts.
- [ ] Each interface has a one-page runbook.
- [ ] The board meets for 30 minutes with a fixed agenda; conditions block Go-Live.
- [ ] Status changes are part of normal work, not a separate audit.

## Sources

- IBM Docs, Maximo Manage integration framework (external systems, publish channels, enterprise services, Message Reprocessing): https://www.ibm.com/docs/SSLPL8_latest/com.ibm.mif.doc/
- IBM Docs, Integration by using Apache Kafka (Manage): https://www.ibm.com/docs/SSLPL8_latest/com.ibm.mif.doc/kafka/c_kafka_overview.html
- IBM Community blog, "Maximo Integrations in MAS 9.1 and 9.2: What Really Changed" (December 2026), community.ibm.com
- The Maximo Guys, "MAS 9.2 upgrade watch-list" (August 2026; practitioner source for the 9.2 user-API removals): https://themaximoguys.ai/blog/mas-92-upgrade-watchlist
- IBM Community discussion, best practices for REST/OSLC integrations in MAS (retrieved December 2026), community.ibm.com

## Disclaimer

General information only. All organisations, interfaces, figures and names are synthetic. SQL, names and thresholds are illustrative: confirm against IBM documentation for your release and test in a non-production environment. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.
