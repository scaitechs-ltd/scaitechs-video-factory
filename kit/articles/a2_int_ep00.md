---
title: Maximo Integration After the Move to Maximo Application Suite 9: Start Here
lead: Every server is green, but no purchase order has reached finance since Saturday night. Learn why integrations fail in silence after the move, what changes for each partner, and which queries, log searches and alerts to run before any design work starts.
theme: maximo
photo: plant
---
## Nothing Crashed, So Nothing Alerted

A mid-sized organisation moves Manage to Maximo Application Suite 9 over a weekend. The checks pass on Saturday afternoon. Users log in, work orders open, and the team goes home.

At 21:12 that evening, a partner system sends one purchase order with an unexpected currency code. The message sits on a **sequential** queue, which processes messages in strict order. By design, it stops at the first error until someone deals with it. Everything sent after 21:12 waits behind that one message.

:::fig chain
{"title":"One Message Stops a Weekend","alt":"A chain of four events in the example. Saturday 21:12: one order arrives with an unexpected currency code. The sequential queue stops at the first error. By Monday 08:00 about 1,400 messages wait. A supplier who is chasing a payment is the first to notice.","items":[["mail","Saturday, 21:12","one unexpected currency code"],["octagon-alert","The queue stops","strict order, first error"],["layers","Monday, 08:00","about 1,400 messages wait"],["phone","A supplier calls","chasing a payment"]],"key":1,"good":"**Watched:** servers, routes and CPU.","bad":"**Not watched:** queue depth and errors.","note":"Illustrative figures."}
:::

Three things would have made this a small event:

1. An alert on queue depth and on new entries in Message Reprocessing, sent to a named person and not to a shared mailbox.
2. A runbook that says who may set a failed message aside, and how quickly.
3. A design decision about whether that interface needs strict order. Many do not. A continuous queue would have carried on past the bad message.

## The Framework Stays, Its Surroundings Change

The integration framework of Maximo 7.6 survives the move almost unchanged. Object structures still define the shape of the data. Enterprise services still receive, publish channels still send, and invocation channels still call out. Most mapping logic, processing rules and automation scripts carry over. What changes is everything around them.

| Area | Maximo 7.6.1.x (typical) | Maximo Application Suite 9 |
|---|---|---|
| Login for API calls | MAXAUTH header, basic authentication or a session | API key in the `apikey` header. MAXAUTH and basic authentication are not accepted |
| REST address | `/maxrest/rest/...` (legacy) and `/maximo/oslc/...` | `/maximo/api/...` (the JSON API). Test legacy REST case by case |
| Object structure security | Optional | `mxe.int.enableosauth` is on by default. Authorise each object structure through security groups |
| Queues | External JMS on the application server, often IBM MQ | Built-in JMS in the cluster (the `standalonejms` server bundle), an external provider registered through External Systems, or Kafka |
| Certificates | Trust store of the application server | Imported into the Manage workspace |
| Outbound network | Fixed server addresses | Calls leave from cluster egress addresses, which partners must allow again |
| Custom Java | Built for the Java level of 7.6 | Rebuilt for the Java level of your release. IBM states Java 25 only, with no compatibility mode, from the April 2026 release in the 9.2 cycle |
| User management APIs | Custom scripts against Maximo | In 9.2, user data is in the relational database. The deprecated user, workspace and role APIs are reported as removed. Confirm in IBM’s 9.2 documentation |

Almost every external caller needs at least one change: a new address, a header, a certificate or a firewall rule. Those changes belong to the partners, and each partner works to its own release calendar.

## Data Reaches Manage Through Five Doors

:::fig hub
{"title":"Five Doors Into Manage","alt":"Manage in the centre with five ways in. REST API: the caller needs an answer now. Integration framework queues: the work can wait its turn. Kafka topics: high volume and many consumers. File import: periodic loads and spreadsheets. MCP server, new in version 9.2: AI agents that read and act.","center":["database","Manage"],"items":[["code","REST API","the caller needs an answer now"],["layers","Framework queues","the work can wait its turn"],["network","Kafka topics","high volume, many consumers, replay"],["file-spreadsheet","File import","periodic loads and spreadsheets"],["cpu","MCP server (new in 9.2)","AI agents that read and act"]]}
:::

Each door has its own trap.

- **REST API** (`/maximo/api/os/<object structure>`): a bulk call returns HTTP 200 even when single items fail. Read the response of each item.
- **Framework queues:** a sequential queue stops on the first error. A continuous queue does not keep the order.
- **Kafka topics:** messages are not deleted after processing. They expire with the retention time of the topic, whether they were read or not.
- **File import** (REST `importfile`, flat or XML): preview before you load. The error file holds only the rows that failed.
- **MCP server:** MCP is the Model Context Protocol, a standard way for AI agents to use tools. An agent with a key is an integration user. It needs an owner, limits and an audit trail.

IBM announced the MCP server with Maximo Application Suite 9.2 on 25 June 2026. An IBM Community article describes agents that authenticate with an API key or an access token. Treat an agent as a new partner: its own user, its own key, access only to the object structures it needs, and logs that you can read.

## Make the Inventory on Day One

Most plans start from a spreadsheet that someone remembers. Start from the system instead. These queries are read-only, for a Maximo 7.6.1.x source. Check the table and column names in your own database first.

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

-- Endpoints and targets (do NOT select password properties)
-- DESTJNDINAME = JMS destination
SELECT endpointname, property, value
FROM   maxendpointdtl
WHERE  property IN ('URL', 'ENDPOINTURL', 'HOST', 'DESTJNDINAME', 'FILEDIR')
ORDER  BY endpointname;

-- Integration cron tasks: queue, interface table and file consumers
-- Continuous queues can use message-driven beans, which are not listed here
SELECT crontaskname, instancename, active, schedule
FROM   crontaskinstance
WHERE  crontaskname LIKE '%CONS%' OR crontaskname LIKE 'JMS%' OR crontaskname LIKE '%KAFKA%';
```

The framework does not know who calls REST. The logs of your web server or proxy do.

```bash
# Who calls the legacy REST and SOAP addresses, and how often?
grep -hE "/maxrest/|/meaweb/" access*.log | awk '{print $1}' \
  | sort | uniq -c | sort -rn | head -20

# Credentials passed in the URL (should never happen, often does)
grep -hE "_lid=|_lpwd=" access*.log | awk '{print $1}' | sort | uniq -c

# Callers of the JSON API by source address
grep -hE "/maximo/(oslc|api)/" access*.log | awk '{print $1}' \
  | sort | uniq -c | sort -rn
```

:::warn
**MAXAUTH callers are usually invisible in access logs**, because request headers are not written there. For a short, approved time, let the proxy record only whether a `MAXAUTH` or `Authorization` header is present, never its value, because the value contains a password. Or ask each partner how they authenticate. Do not assume.
:::

Finally, ask the business owner of each partner system three questions. What do you send or receive? How often? What happens on your side if it stops for a day? The third answer sets the priority.

:::fig bars
{"title":"The Gap Between the List and Reality","alt":"Bar chart from an example. The configuration of the framework listed 20 interfaces. Access logs and interviews brought the total to 34. The 14 extra ones were reports, spreadsheets with web queries, a mobile add-on and two scripts on a shared server.","items":[["In the configuration",20,"20"],["After logs and interviews",34,"34",true]],"why":"The 14 extra: reports, spreadsheets, a mobile add-on and two scripts.","note":"Illustrative figures."}
:::

## Watch the Data, Not Only the Servers

OpenShift monitoring tells you whether Manage is running. It does not tell you whether data is moving. Add four signals, each with an owner and a limit.

| Signal | Where it comes from | First limit, to adjust |
|---|---|---|
| Queue depth for each enterprise service | JMS provider metrics, or a scheduled count of messages in error and in progress | It grows for 15 minutes with no processing |
| New Message Reprocessing entry | A scheduled query or automation script on the table behind the application | The first new error on a critical interface |
| Kafka consumer lag for each topic | `kafka-consumer-groups.sh --describe --group <group>`, LAG column, or provider metrics | Lag time reaches half of the topic’s retention |
| Silence | Last successful message in Message Tracking (switch tracking on for that interface first) | A daily interface has not delivered by its expected time |

IBM’s documentation states that Manage does not delete Kafka messages after processing. They leave the topic when the retention time passes, or earlier if the topic has a size limit (`retention.bytes`).

:::warn
**A Kafka consumer that falls too far behind loses messages it never read**, with no error at all. Check the retention time of each topic.
:::

```bash
kafka-configs.sh --bootstrap-server <broker:port> \
  --command-config client.properties \
  --describe --all --entity-type topics --entity-name <topic>
# look for retention.ms and retention.bytes
```

Silence is the signal that teams forget. An interface that normally delivers 300 messages by 07:00 and has delivered none is a failure, even though no error exists anywhere.

## Give Every Interface Five Answers

:::fig steps
{"title":"The Card for Each Interface","alt":"Five answers to write down for every interface: a route with a reason, a named owner on both sides with a deputy, an alert on the data, a key with an expiry date, and a regression test that includes a failure.","items":[["route","A route, with a reason"],["users","A named owner on both sides"],["bell","An alert on the data"],["key","A key that expires"],["clipboard-check","A test that can be repeated"]],"cols":5}
:::

- **Route:** REST, queue, Kafka, file or MCP, and one sentence on why.
- **Owner:** a person on both sides, plus a deputy. Not a team mailbox.
- **Alert:** queue depth, errors, lag or silence.
- **Key:** one integration user for each partner, an API key with an expiry date, and a rotation plan that needs no outage.
- **Test:** small, run after every Manage update and every partner release, with at least one failure case.

## Partners Decide the Date

The usual plan puts integration testing in the last month. The tests can run then, but the corrections cannot. A partner may need six to twelve weeks to change a login method, an address and a certificate. If the inventory starts when testing starts, go-live waits for the slowest partner.

:::fig quad
{"title":"Four Dates for Each Partner","alt":"Plan each partner as a small migration with four dates: the old route is documented, the test route is available, the new route is proven, and the switch date is agreed.","items":[["file-text","Old route documented","What runs today","grey"],["flag","Test route available","Address, key and certificate","blue"],["circle-check","New route proven","The partner’s own test passes","green"],["calendar-check","Switch date agreed","Both sides confirm","purple"]],"bg":"yellow"}
:::

Put the slowest partner on the critical path from the first week.

## Read the Rest in This Order

| Article | What it solves | One thing to remember |
|---|---|---|
| [MIF, REST API or MxLoader](/insights-maximo-mif-to-rest-api-sync-async) | The route for each interface | HTTP 200 is not success in a bulk call. MxLoader, by Bruno Portaluri, still works with an API key and an authorised object structure |
| [Patterns that hold up](/insights-maximo-integration-design-patterns) | Partner down, bad message, duplicates, order | Retries need a key that prevents duplicates |
| [Secure data exchange](/insights-maximo-secure-data-exchange) | Keys, certificates, users, gateways | A key that never expires is a password nobody remembers issuing |
| [Lightweight governance](/insights-maximo-integration-governance) | What you run, and who owns it | One row for each interface, and a 30-minute board |
| [What breaks in the move](/insights-maximo-integration-upgrade-impact) | Assessment, rework and cutover | The caller nobody listed is in the access logs |

:::checklist
{"title":"Start this week","items":[["database","Run the inventory queries and log searches, and save the output with a date"],["users","Give every unknown caller an owner or a shutdown date"],["list-checks","Record whether each interface needs strict order"],["bell","Add the four signals to every critical interface"],["mail","Write to each partner now, and ask for their earliest change window"],["user-cog","Decide who may set a failed message aside, and how fast"],["cpu","Put the MCP server in the catalogue, if you plan to use it"]]}
:::

## Sources

- [IBM: Maximo REST API guide, bulk operations](https://ibm-maximo-dev.github.io/maximo-restapi-documentation/crud/bulk)
- [IBM: Introducing Maximo Application Suite 9.2 (25 June 2026)](https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2)
- [IBM Docs: Integration by using Apache Kafka in Manage](https://www.ibm.com/docs/SSLPL8_latest/com.ibm.mif.doc/kafka/c_kafka_overview.html)
- [IBM Support: Outbound continuous queue support (modified 24 June 2026)](https://ibm.com/support/pages/maximo-manage-outbound-continuous-queue-support)
- [IBM Support: Maximo Manage transition to Java 25 (April 2026)](https://www.ibm.com/support/pages/ibm-maximo-manage-transition-java-25-maximo-application-suite-92-support-announcement)
- [IBM Docs: What is new in Maximo Manage 9.1](https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mam.doc/overview/c_wn_manage_91.html)
- [IBM Community: Alternatives for MAXAUTH in API calls](https://community.ibm.com/community/user/discussion/alternatives-for-using-maxauth-in-api-calls-in-mas9)
- IBM Community blog on what changed for Maximo integrations in 9.1 and 9.2 (December 2026), community.ibm.com
- [The Maximo Guys: 9.2 upgrade watch-list (August 2026, practitioner source)](https://themaximoguys.ai/blog/mas-92-upgrade-watchlist)
- [Bruno Portaluri: MxLoader change log](https://bportaluri.com/mxloader/mxloader-changelog)
