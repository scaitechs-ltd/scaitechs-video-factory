# MIF, REST API or MxLoader in Maximo Application Suite 9: Choosing the Route by Who Waits

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

A building-management platform sends 300 meter readings to Manage every night in one bulk REST call. The call returns HTTP 200 every night. For thirty nights, three readings a night are rejected, and nobody notices until a service charge is billed on estimates. Nothing was wrong with the platform, the API or Manage. The caller read the status code and stopped there.

This guide shows how to pick the route for each interface (REST, an integration framework queue, a file import, or MxLoader as a client of the REST API), and how to avoid the six traps that make a working interface lose or duplicate data. Every trap comes with the request that shows it and the test that proves you have handled it.

## 1. Three doors, one funnel

Data enters Manage through three doors:

- **The REST API** (`/maximo/api/os/<object structure>`): the caller sends a request and waits for the answer.
- **An integration framework queue**: an enterprise service accepts the message at once and processes it later, in turn.
- **A file import**: a flat or XML file of rows, posted to the REST API with the import action, optionally processed in the background.

Kafka is a fourth transport for queued work at high volume, and the series covers it in the patterns episode. MxLoader, the free Excel-based tool by Bruno Portaluri, is not a door of its own: it is a client that uses the REST API.

All doors lead to the same funnel: an **object structure**, and behind it the business objects with their validation, status rules and security. A record that breaks a rule is refused at every door. That is why the choice of door is mostly a decision about timing and failure handling, not about data.

IBM ships ready-made object structures for the REST API whose names start with `MXAPI` (for example `MXAPIWODETAIL`, `MXAPIASSET`). Queued enterprise services often use their own structures. On Maximo Application Suite 9, object structure security is enforced for integration by default (the property `mxe.int.enableosauth` is on), so the structure must be authorised for the integration user's security group whatever the door.

> **Diagram for the illustrator:** three doors on the left (REST in blue, queue in amber, file in slate), arrows converging into a funnel labelled "object structure", which feeds a stack labelled "business objects: rules, validation, security". MxLoader appears as a small spreadsheet icon standing in front of the REST door, labelled "client".

## 2. Four questions that pick the route

Ask these in order. The first answer that forces a route usually decides it.

1. **Is a person or a system waiting for the answer?** If a user must see a new service request number, or a partner needs a yes/no to continue, the call is synchronous: REST.
2. **How many records, and in what window?** A few hundred a day fits any route. Hundreds of thousands overnight wants a file import or a queue, not thousands of individual calls.
3. **Does the order matter?** If a status change arriving before the create is a failure, you need ordering: a sequential queue, or Kafka with the record's key as the message key, so each record's events land on one partition and stay in order.
4. **When one record fails, who fixes it, and where do they look?** If nobody can answer, the interface is not ready for any tool. The answer also tells you who should hold the retry: with REST the caller retries; with a queue Manage keeps the message and Message Reprocessing lets an analyst fix and resubmit it.

### Worked example: five interfaces

| Interface (synthetic) | Waits? | Volume | Order? | Route |
|---|---|---|---|---|
| Mobile service request from a tenant portal | Yes | Low | No | REST, single create |
| Nightly meter readings from a building-management platform | No | Medium | No | Bulk REST, or a file import |
| Approved purchase orders to finance | No | Medium | Yes | Sequential queue (publish channel) |
| Asset refresh from a condition survey (40,000 rows) | No | High | No | Asynchronous file import |
| Sensor events from plant equipment | No | Very high | Per asset | Kafka, keyed by asset |

Most estates end up hybrid, and that is healthy. The mistake is choosing one route for everything because the team knows it.

## 3. Trap one: HTTP 200 is not success in a bulk call

The REST API's bulk feature lets one POST carry many records. Each item has its own action (Add, Update or Delete).

```http
POST /maximo/api/os/mxapimeterdata?lean=1          (object structure name illustrative)
apikey: <integration user key>
x-method-override: BULK
Content-Type: application/json

[
  {"_data": {"assetnum": "AHU-0101", "siteid": "S1", "metername": "KWH", "newreading": 48211}, "_action": "Add"},
  {"_data": {"assetnum": "AHU-0141", "siteid": "S1", "metername": "KWH", "newreading": 39702}, "_action": "Add"}
]
```

IBM's REST documentation is explicit about the behaviour: the overall response is 200 when the request is well formed, even if items fail business validation. Each item in the response array carries its own result. Successful items return response metadata with a status such as 201. Failed items return a `_responsedata` block with an error object naming the message and the attribute.

```json
[
  {"_responsemeta": {"status": "201"}},
  {"_responsedata": {"Error": {"reasonCode": "BMXAA....E",
                               "message": "BMXAA....E - illustrative: asset AHU-0141 is not at the location given",
                               "statusCode": "400"}}}
]
```

You will still see 4xx or 5xx codes, but only when the whole request fails: a missing or revoked key, malformed JSON, or Manage unavailable.

**Count failures in one line** (illustrative; `response.json` is the saved bulk response):

```bash
jq '[.[] | select(._responsedata.Error)] | length' response.json          # number of failed items
jq -c 'to_entries[] | select(.value._responsedata.Error)
       | {position: .key, reason: .value._responsedata.Error.reasonCode}' response.json
```

**What to do.** Loop through every item. For each failure, log the item's position, its business key and the reason code, write it to a retry list, and alert when the list is not empty. Those three fields let a support analyst fix the record without reading the original request.

**All or nothing.** By default each item commits on its own and failures are reported alongside successes. With the header `allornothing: 1`, any failure cancels the whole request. Use it when a batch must land together (for example, a header record and its lines). Use the default for independent records, and retry only the failures.

**Test that proves it:** send a bulk request containing one deliberately invalid item. Pass if the other items are saved (or none, with `allornothing`), the failure appears in the retry list within one run, and the alert fires.

## 4. Trap two: the duplicate after a timeout

A help-desk portal creates a service request through REST. Manage is under load and commits after 31 seconds. The portal's HTTP client gave up at 30 seconds, assumed failure, and retried. Two service requests now exist, two technicians are dispatched, and one tenant is confused.

A retry without an idempotency key is duplication. Make every create safe to repeat:

1. The caller generates its own reference for each business event and sends it with every create.
2. Manage stores it in a field that must be unique. Use an existing external reference field if the object has one; otherwise add one with a unique index before Go-Live.
3. On retry, the caller first looks the reference up, or uses a create-or-update call keyed on it, so the second attempt changes nothing. Test the exact upsert behaviour on your release before relying on it.
4. Set the caller's timeout above Manage's worst measured response time under load, not its average. Measure it in a load test, not in a quiet test environment.

**Test that proves it:** create a record, kill the caller exactly at its timeout (a proxy that delays the response is enough), let it retry, and count the records with that reference. Pass if the count is one.

## 5. Trap three: PATCH that deletes child records

A field app adds one safety task to a work order that already has four tasks:

```http
POST /maximo/api/os/mxapiwodetail/<resource id>?lean=1
apikey: <integration user key>
x-method-override: PATCH
Content-Type: application/json

{"woactivity": [ {"taskid": 50, "description": "Isolate supply before access"} ]}
```

With a plain PATCH, the API treats a child array in the payload as the complete set of children. After the call, the work order has one task; tasks 10 to 40 are deleted. Nothing in the response warns you, because that is exactly what a plain patch is defined to do.

Add the header `patchtype: MERGE` and the new child is merged with the existing ones.

| Child records | Plain PATCH | PATCH with `patchtype: MERGE` |
|---|---|---|
| Child included in payload | Updated | Updated |
| Child not in payload | **Deleted** | Kept |
| New child in payload | Added | Added |

Partners often copy code from old examples that omit the header, so make it part of the interface specification.

**Test that proves it:** patch one child on a record with several children. Pass if the others survive.

## 6. Trap four: reads that break on the next release

Synchronous reads cause as many incidents as writes. Four habits prevent most of them:

```http
GET /maximo/api/os/mxapiwodetail?lean=1
    &oslc.select=wonum,siteid,status,changedate
    &oslc.where=siteid="S1" and status in ["APPR","INPRG"] and changedate>"2026-12-21T02:00:00"
    &oslc.pageSize=200
apikey: <integration user key>
```

- **Name the fields** in `oslc.select`. Selecting everything means a new attribute in a later release can break a strict parser on the partner's side.
- **Page** the results. A few hundred rows per page keeps memory and response times predictable.
- **Pull the delta**: filter on the change date since the last successful run, and keep that watermark on the caller's side, moved forward only after the page set is fully processed.
- **Filter on every stored status value.** The STATUS field stores the value your site uses, which may be a synonym of a built-in status (for example a site value that maps to APPR). Check SYNONYMDOMAIN for every value that maps to the internal status you want and list them all in the filter, or a renamed status will silently drop records from the extract.

## 7. Big loads: the asynchronous file import

For volume, post a file to the object structure with the import action:

```http
POST /maximo/api/os/mxapiasset?action=importfile&lean=1
apikey: <integration user key>
filetype: FLAT
preview: 1
Content-Type: text/plain

<file body: header row with object structure attribute names, then data rows>
```

1. **Preview first.** The `preview: 1` header validates without saving. Fix what it reports.
2. **Load asynchronously.** Add `async=1` and a load name to the query string. The call returns at once with a location you can poll; a cron task processes the file in the background (IBM documents the `API_FILE` cron task for this, from 7.6.1.1).
3. **Read the error file.** When the load finishes, an error file contains only the rows that failed, in the same format, ready to correct and resubmit.

In a synthetic asset refresh, 10,000 rows were sent, 9,962 loaded on the first pass, and 38 came back in the error file, all with a location code that did not exist. The corrected 38 loaded on the second pass. Nobody sat watching a progress bar, and the load name made it easy to find the run later.

**Test that proves it:** import a file with exactly three bad rows. Pass if the error file holds three rows and the rest are loaded.

## 8. Queued routes: sequential, continuous and Kafka

| | Sequential queue | Continuous queue | Kafka topic |
|---|---|---|---|
| Order | Kept | Not kept | Kept per partition |
| On error | Stops until the message is handled | Carries on; the failed message goes to Message Reprocessing | Skip the failed message through Message Reprocessing |
| After processing | Removed | Removed | **Kept until the topic's retention expires** |
| Typical use | Financial postings, anything where order matters | High-volume independent records | Very high volume, many consumers, replay |

Two facts are worth knowing exactly. IBM's support pages state that continuous queues for outbound work were officially supported from Manage 8.7. And IBM's Kafka documentation states that processed messages are not deleted; they leave the topic only when the retention time passes, and Manage consumes them through cron tasks rather than message-driven beans. A consumer that stops for longer than the retention period loses messages with no error. The patterns episode builds its whole design around that clock.

## 9. Going out: publish or invoke

Outbound has two shapes:

- **Publish channel**: fires on an event (for example, a work order status change), places a message on an outbound queue, and an endpoint delivers it. Nobody waits. Use for notifications and postings.
- **Invocation channel**: Manage calls a partner and waits for the reply, which can be written back into the record (for example, an address or tax check). Use sparingly; while Manage waits, so does the user who triggered it.

On Maximo Application Suite 9 both leave from cluster egress addresses, which partners must allow-list, and HTTPS endpoints need the partner's certificate chain in the Manage workspace. Ask partners for both early; their change processes are usually slower than yours.

## 10. MxLoader on Maximo Application Suite 9

MxLoader is a free tool written and maintained by **Bruno Portaluri** (bportaluri.com). It loads and extracts Maximo data from Excel and remains one of the most useful utilities in the Maximo world. According to its change log, release 8.6 (October 2026) added REST saved query support and made REST the default protocol, and 8.5 (January 2026) added binary file upload and download through the REST service. Check the change log for the current release before you start.

It works on Maximo Application Suite 9 when three things are right:

1. **REST protocol with an API key.** MAXAUTH and basic authentication are not accepted for API calls on Maximo Application Suite 9. MxLoader has supported API key authentication for several releases.
2. **An authorised object structure.** With object structure security on by default, the structure used must be authorised for the user's security group. If it is not, the call fails with a not-authorised message naming the object structure (IBM Community users report BMXAA9301E). In 9.2 these permissions are managed from the suite's security group pages.
3. **Your own copies of API structures.** Do not edit IBM's `MXAPI` structures. Copy them and give the copy its own authorisation name; community reports note that a copy can otherwise inherit the original's authorisation name, which is hard to remove once a group uses it.

**Set-up, once:**

1. Create an integration user for loads (not a person's account).
2. Create a security group with only the object structures the loads need, and authorise them.
3. Generate an API key for the integration user, with an expiry date.
4. In MxLoader's configuration sheet, set the Manage base URL and the API key; select REST.
5. Run a two-row load in test and a deliberate failure (an invalid site) to see the error reporting.

**When not to use it.** A spreadsheet that someone runs every Monday is an interface: it has no scheduler, no retry, no monitoring and often runs with a person's credentials. Give it a catalogue entry and an owner, or replace it with a scheduled file import.

## 11. Six tests to run before Go-Live (and after every update)

| # | Trap | Test | Pass when |
|---|---|---|---|
| 1 | 200 hides failures | Bulk request with one invalid item | Failure in retry list, alert fired |
| 2 | Duplicate after timeout | Kill caller at timeout, retry | One record per reference |
| 3 | PATCH deletes children | Patch one child of several | Other children survive |
| 4 | Reads break | Add a field in test; run the partner extract | Extract unchanged |
| 5 | Import errors lost | File with three bad rows | Error file holds three rows |
| 6 | Consumer past retention | Stop a consumer in test; compare lag with retention | Alert fires before retention runs out |

Add a seventh if you use MxLoader: load with a fresh key, revoke it, and confirm the next load is refused.

## 12. Template to download

**Idea for a downloadable template: "Route decision sheet" (spreadsheet).** One row per interface with the four questions as columns (who waits, volume and window, order, who fixes a failure), a calculated suggested route, the chosen route and the reason when they differ, and tick boxes for the six traps (bulk response read per item, idempotency reference, `patchtype: MERGE`, named fields and paging, file preview and asynchronous load, MxLoader on an integration user). A second sheet holds the six tests with the date each was last run against the current Manage release.

## 13. Checklist

- [ ] Every interface has answers to the four questions, written in its specification.
- [ ] Bulk callers loop through items and log position, key and reason code.
- [ ] `allornothing` is a deliberate choice per interface, recorded.
- [ ] Every create carries a caller reference stored in a unique field.
- [ ] Caller timeouts are set from load-test maximums.
- [ ] Every PATCH touching child arrays sends `patchtype: MERGE` unless replacement is intended.
- [ ] Reads name their fields, page, and pull deltas with a stored watermark.
- [ ] Large loads are previewed, run asynchronously, and their error files are owned.
- [ ] Kafka retention is longer than your longest credible consumer outage.
- [ ] MxLoader runs with an integration user, an expiring key and authorised structures.
- [ ] Weekly spreadsheet loads have a catalogue entry and an owner.

## Sources

- IBM, Maximo REST API documentation, bulk operations: https://ibm-maximo-dev.github.io/maximo-restapi-documentation/crud/bulk
- IBM, Maximo REST API documentation, file import: https://ibm-maximo-dev.github.io/maximo-restapi-documentation/
- IBM Docs, Integration by using Apache Kafka (Manage): https://www.ibm.com/docs/SSLPL8_latest/com.ibm.mif.doc/kafka/c_kafka_overview.html
- IBM Support, Maximo Manage outbound continuous queue support (modified 24 June 2026): https://ibm.com/support/pages/maximo-manage-outbound-continuous-queue-support
- Bruno Portaluri, MxLoader change log: https://bportaluri.com/mxloader/mxloader-changelog
- Bruno Portaluri, API key authentication in MxLoader: https://bportaluri.com/2021/10/api-key-authentication-mxloader.html
- IBM Community, discussion "Alternatives for using MAXAUTH in API calls in MAS9": https://community.ibm.com/community/user/discussion/alternatives-for-using-maxauth-in-api-calls-in-mas9
- IBM Community, discussion "MxLoader with MAS 9" (March 2025), community.ibm.com

## Disclaimer

General information only. All organisations, figures and scenarios are synthetic. Requests, headers and object structure names are illustrative: confirm behaviour against IBM documentation for your exact release and test in a non-production environment. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.
