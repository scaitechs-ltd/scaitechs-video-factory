# Maximo Integration after the Move to Maximo Application Suite 9: the Series Guide

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

Every pod is green, the smoke tests have passed, and since Saturday night not one purchase order has reached finance. That is the most common way a Maximo integration fails after a move to Maximo Application Suite 9: not with a crash, but with silence. This guide explains why it happens, maps the five ways data now reaches Manage, and gives you the inventory queries and monitoring checks to run before any design work starts. It is also the map for the five episodes that follow.

## 1. The quiet weekend (a synthetic case)

A mid-sized organisation moves Manage to Maximo Application Suite 9 over a weekend. The functional checks pass on Saturday afternoon. Users log in, work orders open, the start centre loads. The team goes home.

At 21:12 on Saturday evening, three hours after the team left, a partner system sent one purchase order with an unexpected currency code. The enterprise service sat on a **sequential** inbound queue. A sequential queue processes messages strictly in order and, by design, stops at the first error until someone deals with it. Everything sent after 21:12 waited behind that one message.

By Monday at 08:00 there were about 1,400 messages in the queue. Finance had received nothing. The first person to notice was a supplier chasing a payment.

Nothing crashed, so nothing alerted. Every monitor the platform team had built looked at pods, routes and CPU. None looked at the queue depth or the error count of an integration. The application was healthy; the integration was dead.

Three things would have turned this into a non-event:

1. An alert on queue depth and on new entries in Message Reprocessing, sent to a named person, not a shared mailbox.
2. A runbook that says who may move a failed message aside, and how quickly.
3. A decision, made in design, about whether that interface really needed strict ordering. Many do not, and a continuous queue would have carried on past the bad message.

The rest of the series is about making those three things normal.

## 2. What changes underneath, and what does not

The integration framework you know from Maximo 7.6 survives the move almost unchanged in concept. Object structures still define the data shape. Enterprise services still receive, publish channels still send, invocation channels still call out. Endpoints and handlers still exist. Most of your mapping logic, processing rules and automation scripts will carry over.

What changes is everything around the framework:

| Area | Maximo 7.6.1.x (typical) | Maximo Application Suite 9 |
|---|---|---|
| Authentication for API calls | MAXAUTH header, basic authentication, or a login session | API key in the `apikey` header; MAXAUTH and basic authentication are not accepted for API calls |
| REST context | `/maxrest/rest/...` (legacy) and `/maximo/oslc/...` | `/maximo/api/...` (the JSON API); legacy REST needs testing case by case |
| Object structure security | Optional | `mxe.int.enableosauth` is on by default; each object structure used for integration needs authorisation through security groups |
| Queues | External JMS on the application server, often IBM MQ | Built-in JMS inside the cluster (the `standalonejms` server bundle), an external provider registered through External Systems, or Kafka |
| Certificates | Application server trust store | Certificates imported into the Manage workspace |
| Outbound network | Fixed server IP addresses that partners allow-listed | Calls leave from cluster egress addresses; partners must allow-list them again |
| Custom Java | Built for the 7.6 Java level | Rebuilt for the Java level of your Manage release (Java 25 only, with no compatibility mode, from the April 2026 release in the 9.2 cycle, per IBM) |
| User provisioning APIs | Custom scripts against Maximo | In 9.2 user data lives in the relational database; the deprecated user, workspace and role assignment API families are reported as removed (confirm against IBM's 9.2 documentation for your build) |

Two practical consequences follow. First, almost every external caller needs at least a configuration change: a new URL, a new header, a new certificate, or a new firewall rule on their side. Second, those changes belong to the partners, not to you, and each partner works to its own release calendar.

> **Diagram for the illustrator (before/after):** two panels side by side. Left: "Maximo 7.6.1.x": an application server box, an external MQ box, a password icon on each incoming arrow, a padlock labelled "server trust store", and three partner boxes with fixed IP labels. Right: "Maximo Application Suite 9": an OpenShift cluster outline containing Manage, an in-cluster queue and a Kafka box beside it; incoming arrows carry a key icon; the padlock sits inside the Manage workspace; outbound arrows leave from an "egress" gate with new addresses. Changed elements are outlined in amber.

## 3. Five doors into Manage

Data reaches Manage through five doors. Each suits a different kind of work.

| Door | Use it when | Watch out for |
|---|---|---|
| REST API (`/maximo/api/os/<object structure>`) | The caller needs an answer now: a lookup, a create that returns a number, a status check | Bulk calls return HTTP 200 even when individual items fail; read each item's response |
| Integration framework queues (enterprise services, publish channels) | The work can wait its turn, volumes are moderate, and you want reprocessing for free | Sequential queues stop on the first error; continuous queues do not keep order |
| Kafka topics | High volumes, many consumers, replay needed | Messages are not deleted when processed; they expire with the topic's retention, whether consumed or not |
| File import (REST `importfile`, flat or XML, optionally asynchronous) | Periodic loads and spreadsheets | Preview before you load; the error file holds only the failed rows |
| Model context protocol (MCP) server (new in 9.2) | AI agents reading and acting in Manage | An agent with a key is an integration user: it needs an owner, limits and an audit trail |

The fifth door is the one most teams have not yet put on their list. IBM's announcement of Maximo Application Suite 9.2 (25 June 2026) lists an MCP server for agent integration, and an IBM Community write-up on 9.1 and 9.2 integration changes describes agents authenticating with an API key or an access token. Treat it exactly as you would a new partner: its own integration user, its own key, least-privilege object structure access, and logging you can read.

> **Diagram for the illustrator (hero image of the series):** Manage as a circle in the centre. Five doors around it, each a different colour: REST (blue), MIF queues (amber), Kafka (green), files (slate), MCP (violet). Each door has one small moving packet in the animation. Beside each door, a single-line label of what it is for.

## 4. Before any design: the day-one inventory

Most integration plans start from a spreadsheet someone remembers. Start from the system instead. These are read-only queries and searches you can run against a Maximo 7.6.1.x source. Table and column names are as found in typical 7.6 databases; check them in your own before relying on them.

**4.1 What the framework knows about** (illustrative SQL, standard tables of the integration framework):

```sql
-- External systems and whether they are enabled
SELECT extsysname, enabled, description
FROM   maxextsystem
ORDER  BY extsysname;

-- Enterprise services (inbound) per external system
SELECT extsysname, ifacename, enabled
FROM   maxextifacein
ORDER  BY extsysname, ifacename;

-- Publish channels (outbound) per external system
SELECT extsysname, ifacename, enabled
FROM   maxextifaceout
ORDER  BY extsysname, ifacename;

-- Endpoints and their target addresses (do NOT select password properties)
SELECT endpointname, property, value
FROM   maxendpointdtl
WHERE  property IN ('URL', 'HOST', 'DESTJNDINAME', 'FILEDIR')   -- DESTJNDINAME = JMS destination
ORDER  BY endpointname;

-- Queue consumers that are running
SELECT crontaskname, instancename, active, schedule
FROM   crontaskinstance
WHERE  crontaskname LIKE 'JMS%' OR crontaskname LIKE '%KAFKA%';
```

**4.2 What actually calls you.** The framework does not know about REST callers. Your web server or proxy logs do. On the 7.6.1.x front end, search the access logs (illustrative):

```bash
# Who calls the legacy REST context, and how often?
grep -h "/maxrest/" access*.log | awk '{print $1}' | sort | uniq -c | sort -rn | head -20

# Credentials passed in the URL (should never happen, often does)
grep -hE "_lid=|_lpwd=" access*.log | awk '{print $1}' | sort | uniq -c

# Callers of the JSON API by source address
grep -hE "/maximo/(oslc|api)/" access*.log | awk '{print $1}' | sort | uniq -c | sort -rn
```

Request headers such as MAXAUTH are usually not written to access logs. To find MAXAUTH callers, either switch on header logging at the proxy for a short, approved window, or ask each partner to confirm how they authenticate. Do not assume.

**4.3 What the people know.** Finally, ask the business owners of each partner system three questions: what do you send or receive, how often, and what happens on your side if it stops for a day. The third answer sets the priority.

In a synthetic estate we use for training, the framework's configuration listed 20 interfaces; access logs and interviews brought the total to 34. The extra 14 were reports, spreadsheets with web queries, a mobile add-on and two scripts on a shared server. That gap is the subject of the governance episode.

## 5. Watching the queue, not just the pod

Platform monitoring on OpenShift tells you whether Manage is running. It does not tell you whether data is moving. Add four signals, each with an owner and a threshold.

| Signal | Where it comes from | Starting threshold (adjust to your volumes) |
|---|---|---|
| Inbound queue depth per enterprise service | JMS provider metrics, or a scheduled count of messages in error and in progress | Alert if it grows for 15 minutes with no processing |
| New entries in Message Reprocessing | The Message Reprocessing application's underlying table, counted by a scheduled query or automation script | Alert on the first new error for interfaces marked critical |
| Kafka consumer lag per topic | `kafka-consumer-groups.sh --describe --group <group>` (LAG column) or the provider's metrics | Alert when lag time reaches half of the topic's retention |
| Silence | Last successful message per interface, from message tracking | Alert if a daily interface has not delivered by its expected time |

The Kafka line deserves a note. IBM's documentation states that Manage does not delete Kafka messages after processing; they leave the topic only when its retention time passes. A consumer that falls far enough behind will lose messages it never read, with no error at all. Check retention with:

```bash
kafka-configs.sh --bootstrap-server <broker:port> --command-config client.properties \
  --describe --entity-type topics --entity-name <topic>
# look for retention.ms
```

Silence is the signal teams forget. An interface that normally delivers 300 messages by 07:00 and has delivered none is a failure, even though no error exists anywhere.

## 6. The five answers every interface needs

By the end of the series, each interface in your catalogue should have five answers written down:

1. **A route, with a reason.** REST, queue, Kafka, file or MCP, and one sentence on why. The first video in the series gives the four questions that decide it.
2. **A named owner.** A person, on both sides, plus a deputy. Not a team mailbox.
3. **An alert on the data, not only the platform.** Queue depth, errors, lag or silence, from the table above.
4. **A key with an expiry.** One integration user per partner, an API key with an expiry date, and a rotation plan that does not need an outage.
5. **A regression test.** A small, repeatable test that runs after every Manage update and every partner release, including at least one failure case.

> **Diagram for the illustrator:** a single catalogue card, like an index card, with five labelled slots filling in one by one: route, owner, alert, key, test. A green tick appears when all five are filled.

## 7. Why "test it all at the end" fails

The usual plan puts integration testing in the last month. The tests themselves can run then. The fixes cannot. A partner may need six to twelve weeks to change an authentication method, a URL and a certificate, because their own release and change processes apply. If the inventory starts when testing starts, Go-Live waits for the slowest partner.

Plan each partner as a small migration of its own, with four dates: old route documented, test route available, new route proven, switch date agreed. Put the slowest partner on the critical path from the first week.

## 8. The series map

| Episode | The problem it solves | One thing you will take away |
|---|---|---|
| MIF, REST API or MxLoader: who waits? | Choosing the route for each interface | Read every item of a bulk response; HTTP 200 is not success. MxLoader (by Bruno Portaluri) still works on Maximo Application Suite 9 with an API key and an authorised object structure |
| Integration patterns that hold up | Designing for failure: partner down, bad message, duplicates, order | Retries need idempotency, and Kafka retention must outlast your worst outage |
| Secure data exchange | Keys, certificates, integration users, gateways | A key that never expires is a password nobody remembers issuing |
| Lightweight integration governance | Knowing what you run, and who owns it | One catalogue row per interface and a 30-minute board people attend |
| What breaks in the move | The assessment, rework and cutover plan | The caller nobody listed is found in the access logs, not in the documents |

Watch them in order. Each builds on the inventory from section 4.

## 9. Template to download

**Idea for a downloadable template: "Day-one inventory workbook" (spreadsheet).** Sheet 1 pastes the output of the five queries in section 4.1. Sheet 2 pastes the three log searches in section 4.2 (source address, path, call count). Sheet 3 reconciles both into one list, with a "found by" column (configuration, logs, people) and the five answers from section 6 as columns: route and reason, owner and deputy, data alert, key expiry, regression test. Blank cells are highlighted, so the gap is visible on the first day. The same workbook becomes the catalogue that the governance episode builds on.

## 10. Starter checklist

- [ ] Run the inventory queries in section 4.1 and save the output with a date.
- [ ] Search access logs for `/maxrest/`, `_lid=`, `_lpwd=` and the JSON API; list every source address.
- [ ] Reconcile both lists; every unknown caller gets an owner or a shutdown date.
- [ ] For each interface, record whether it needs strict order. If not, consider a continuous queue.
- [ ] Add the four monitoring signals in section 5 for every interface marked critical.
- [ ] Write to each partner now with the changes in section 2 that affect them, and ask for their earliest change window.
- [ ] Decide who may move a failed message aside, and how fast.
- [ ] Add the MCP server, if you plan to use it, to the catalogue as its own integration user.

## Sources

- IBM, Maximo REST API documentation, bulk operations: https://ibm-maximo-dev.github.io/maximo-restapi-documentation/crud/bulk
- IBM, "Introducing Maximo Application Suite 9.2" (announcement, 25 June 2026; MCP server for agent integration): https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2
- IBM Docs, Integration by using Apache Kafka (Manage): https://www.ibm.com/docs/SSLPL8_latest/com.ibm.mif.doc/kafka/c_kafka_overview.html
- IBM Support, Maximo Manage outbound continuous queue support (modified 24 June 2026): https://ibm.com/support/pages/maximo-manage-outbound-continuous-queue-support
- IBM Support, IBM Maximo Manage transition to Java 25, Maximo Application Suite 9.2 support announcement (April 2026): https://www.ibm.com/support/pages/ibm-maximo-manage-transition-java-25-maximo-application-suite-92-support-announcement
- IBM Docs, What's new in Maximo Manage 9.1: https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mam.doc/overview/c_wn_manage_91.html
- IBM Community, discussion "Alternatives for using MAXAUTH in API calls in MAS9": https://community.ibm.com/community/user/discussion/alternatives-for-using-maxauth-in-api-calls-in-mas9
- IBM Community blog, "Maximo Integrations in MAS 9.1 and 9.2: What Really Changed" (December 2026), community.ibm.com
- The Maximo Guys, "MAS 9.2 upgrade watch-list" (August 2026; practitioner source for the 9.2 user-API removals): https://themaximoguys.ai/blog/mas-92-upgrade-watchlist
- Bruno Portaluri, MxLoader change log: https://bportaluri.com/mxloader/mxloader-changelog

## Disclaimer

This guide is general information, not advice for a specific system. All organisations, figures and scenarios are synthetic. SQL, commands and thresholds are illustrative: confirm table names, properties and behaviour against IBM documentation for your exact release, and test in a non-production environment. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.
