---
title: MIF, REST API or MxLoader: Choose the Route by Who Waits
lead: Choose the right route into and out of Maximo Application Suite 9 with four short questions. Then avoid the traps that make a working interface lose, duplicate or delete data. Each trap comes with an example and a test that proves you are safe.
theme: maximo
photo: fiber
---
## Thirty Green Nights, Ninety Lost Readings

:::case
{"title":"The Call That Always Said OK","what":"A system sends 300 meter readings to Manage every night in one bulk REST call. For thirty nights, three readings a night are rejected. Nobody notices until a bill is based on estimates.","why":"The call returned HTTP 200 every night. The caller read that status code and stopped there.","fix":"Read the result of every item, and send an alert when one fails."}
:::

The platform, the API and Manage all worked as designed. The interface did not. This article shows how to pick the route, and how to prove that it works.

## Three Doors Lead to the Same Rules

:::fig flow
{"title":"Every Door Ends at the Object Structure","alt":"Flow from left to right. Three doors into Manage: the REST API where the caller waits, a queue of the integration framework that accepts now and processes later, and a file import that can run in the background. All lead to an object structure, and behind it to the business objects with validation, status rules and security. MxLoader is a client of the REST door.","groups":[{"title":"The door","icon":"route","color":"blue","items":[["code","REST API: the caller waits"],["layers","Queue: accepted, processed later"],["file-spreadsheet","File import: can run in background"]]},{"title":"Object structure","icon":"boxes","color":"purple","items":[["list-checks","Objects and fields"],["lock","Authorised by group"]]},{"title":"Business objects","icon":"shield-check","color":"green","items":[["check","Validation"],["workflow","Status rules"],["shield","Security"]]}],"note":"MxLoader is a client that uses the REST door."}
:::

- **The REST API** has the address `/maximo/api/os/<object structure>`.
- **A queue** belongs to the Maximo Integration Framework (MIF). An enterprise service accepts the message at once and processes it in turn. Kafka is another transport for queued work at high volume.
- **A file import** posts a flat or XML file of rows to the REST API with the import action.
- **MxLoader** is the free Excel-based tool by Bruno Portaluri. It is a client, not a door.

A record that breaks a rule is refused at every door. So the choice is mostly about timing and failures, not about data.

IBM ships object structures for the REST API with names that start with `MXAPI`, such as `MXAPIWODETAIL` and `MXAPIASSET`. On Maximo Application Suite 9, the property `mxe.int.enableosauth` is on by default. The structure must be authorised for the security group of the integration user, whatever the door.

:::warn
**Partners can no longer write to JMS queues directly.** The built-in JMS server is not visible outside the cluster. A Maximo 7.6 partner that did this needs a new way in: HTTP, the REST API or Kafka.
:::

## Who Waits, and Who Repairs a Failure?

**Synchronous** means that the caller waits on one connection for the result or the error. **Asynchronous** means that the message is stored first and processed later.

:::fig matrix
{"title":"Two Models, Two Places for the Risk","alt":"Synchronous and asynchronous processing compared. Result: the caller sees it at once, or gets only an acknowledgement. An outage: both sides must be up, or the queue absorbs it. Errors: the caller retries, or an analyst uses Message Reprocessing. Speed: milliseconds to a few seconds, or seconds to minutes. Main risk: a partner outage becomes your outage, or a silent backlog that nobody notices.","heads":["Synchronous","Asynchronous"],"rows":[{"icon":"eye","label":"Result","color":"blue","cells":["The caller sees it at once","Only an acknowledgement"]},{"icon":"plug","label":"Outage","color":"purple","cells":["Both sides must be up","The queue absorbs it"]},{"icon":"wrench","label":"Errors","color":"teal","cells":["The caller retries","Message Reprocessing"]},{"icon":"timer","label":"Speed","color":"green","cells":["Milliseconds to a few seconds","Seconds to minutes"]},{"icon":"triangle-alert","label":"Main risk","color":"coral","cells":["Their outage becomes yours","A silent backlog"]}]}
:::

The product name does not decide the model. REST can run a file import in the background. MIF has invocation channels that wait.

Ask these four questions in order. The first answer that forces a route usually decides.

1. **Is a person or a system waiting for the answer?** If a user must see a new request number, use REST.
2. **How many records, and in what time?** A few hundred a day fits any route. Hundreds of thousands overnight need a file import or a queue, not thousands of single calls.
3. **Does the order matter?** If a status change must not arrive before its record, use a sequential queue. Or use Kafka with the record’s key as the message key.
4. **When one record fails, who repairs it, and where do they look?** If nobody can answer, the interface is not ready for any tool.

| Interface (invented) | Waits? | Volume | Order? | Route |
|---|---|---|---|---|
| Service request from a portal | Yes | Low | No | REST, single create |
| Nightly meter readings | No | Medium | No | Bulk REST or file import |
| Approved purchase orders to finance | No | Medium | Yes | Sequential queue |
| Asset refresh, 40,000 rows | No | High | No | File import in the background |
| Sensor events | No | Very high | Per asset | Kafka, keyed by asset |
| Budget check before approval | Yes | Low | No | Invocation channel, short timeout |

Most estates end up with a mix, and that is healthy. The mistake is one route for everything because the team knows it. Leave a stable queued interface on MIF until a partner change gives you a reason to move it. When you do move one, run both routes and compare the results before you retire the old one.

## Trap: HTTP 200 Hides Failed Items

One bulk POST carries many records. Each item has its own action: Add, Update or Delete. The object structure name here is illustrative.

```http
POST /maximo/api/os/mxapimeterdata?lean=1
apikey: <integration user key>
x-method-override: BULK
Content-Type: application/json

[
  {"_data": {"assetnum": "AHU-0101", "siteid": "S1",
             "metername": "KWH", "newreading": 48211}, "_action": "Add"},
  {"_data": {"assetnum": "AHU-0141", "siteid": "S1",
             "metername": "KWH", "newreading": 39702}, "_action": "Add"}
]
```

IBM’s REST documentation is clear. The overall response is 200 when the request is well formed, even if items fail validation. Each item in the response carries its own result.

```json
[
  {"_responsemeta": {"status": "201"}},
  {"_responsedata": {"Error": {
      "reasonCode": "BMXAA....E",
      "message": "BMXAA....E - illustrative: asset AHU-0141 is not at the location given",
      "statusCode": "400"}}}
]
```

Codes of 4xx or 5xx appear only when the whole request fails: a missing or revoked key, bad JSON, or Manage not available. Save the response, and count the failures:

```bash
# Number of failed items
jq '[.[] | select(._responsedata.Error)] | length' response.json
# Position and reason of each failure
jq -c 'to_entries[] | select(.value._responsedata.Error)
  | {position: .key, reason: .value._responsedata.Error.reasonCode}' \
  response.json
```

For each failure, log the position, the business key and the reason code. Write it to a retry list, and alert when the list is not empty.

By default, each item is saved on its own. The header `allornothing: 1` cancels the whole request if one item fails. Use it when a batch must land together, such as a header with its lines.

## Trap: A Timeout Creates a Duplicate

:::fig chain
{"title":"One Second Too Early","alt":"A chain of four events. The portal sends a create request. At 30 seconds the portal gives up. At 31 seconds Manage saves the record. The portal tries again, and a second service request exists. The way out is a unique reference sent with every create.","items":[["mail","Portal sends","create a service request"],["timer","30 seconds","the portal gives up"],["database","31 seconds","Manage saves the record"],["refresh-cw","Portal retries","a second request exists"]],"key":2,"good":"**With a unique reference:** the retry finds the first record.","bad":"**Without it:** two requests, two technicians."}
:::

Make every create safe to repeat.

1. The caller creates its own reference for each business event, and sends it with every create.
2. Manage stores it in a field that must be unique. Use an existing external reference field, or add one with a unique index before go-live. Records made by hand have no reference, and on DB2 and SQL SERVER a unique index on one column normally accepts only one empty value. Test that several records without a reference can still be saved.
3. On a retry, the caller first looks up the reference, and creates only if nothing is found. If the first call lands late, the unique index refuses the copy. A create-or-update call normally matches on the primary keys. It finds the first record only if the object structure uses the reference as its alternate key. Test this on your release before you rely on it.
4. Set the caller’s timeout above the worst response time of Manage under load, not the average. Measure it in a load test.

## Trap: PATCH Deletes Child Records

A field app adds one safety task to a work order that already has four tasks.

```http
POST /maximo/api/os/mxapiwodetail/<resource id>?lean=1
apikey: <integration user key>
x-method-override: PATCH
Content-Type: application/json

{"woactivity": [
  {"taskid": 50, "description": "Isolate supply before access"}
]}
```

A plain PATCH treats the child list in the message as the complete set. After the call, the work order has one task. Tasks 10 to 40 are deleted, and nothing in the response warns you.

:::fig columns
{"title":"What Happens to the Children","alt":"Plain PATCH compared with PATCH and the header patchtype MERGE. In both, a child in the message is updated and a new child is added. With plain PATCH, a child that is not in the message is deleted. With MERGE, it is kept.","cols":[{"title":"Plain PATCH","icon":"trash-2","color":"red","fit":"The list replaces all children","points":[["y","Child sent: updated"],["y","New child: added"],["n","Child not sent: **deleted**"]]},{"title":"With patchtype: MERGE","icon":"git-merge","color":"green","fit":"The list is added to the rest","points":[["y","Child sent: updated"],["y","New child: added"],["y","Child not sent: kept"]]}]}
:::

:::warn
**Put `patchtype: MERGE` in the interface specification.** Partners often copy old examples that leave the header out.
:::

## Trap: Reads Break on the Next Release

```http
GET /maximo/api/os/mxapiwodetail?lean=1
    &oslc.select=wonum,siteid,status,changedate
    &oslc.where=siteid="S1" and status in ["APPR","INPRG"]
                and changedate>"2026-12-21T02:00:00"
    &oslc.pageSize=200
apikey: <integration user key>
```

The address is split over several lines here to make it readable. In a real call it is one line, and the filter is URL-encoded.

- **Name the fields** in `oslc.select`. If you select everything, a new attribute in a later release can break a strict partner program.
- **Use pages.** A few hundred rows for each page keep memory and response times predictable.
- **Read only the changes** since the last successful run. The caller stores that point in time, and moves it forward only after all pages are processed.
- **Filter on every stored status value.** The STATUS field stores the value of your site, which may be a synonym of a built-in status such as APPR. Look in SYNONYMDOMAIN for all of them, or the extract will drop records in silence.

## Large Loads Run in the Background

```http
POST /maximo/api/os/mxapiasset?action=importfile&lean=1
apikey: <integration user key>
filetype: FLAT
preview: 1
Content-Type: text/plain

<header row with object structure attribute names, then data rows>
```

:::fig steps
{"title":"Preview, Load, Repair","alt":"Four steps of a large file import. Preview the file without saving. Load in the background with async=1 and a load name. Read the error file, which holds only the failed rows. Correct those rows and load them again.","items":[["eye","Preview, nothing is saved"],["play","Load with async=1 and a name"],["file-text","Read the error file"],["refresh-cw","Correct and load those rows"]],"cols":4,"bg":"purple"}
:::

The `preview: 1` header checks the file without saving. For the real load, add `async=1` and a load name to the query string. The call returns at once with an address that you can poll. A cron task (a scheduled job) processes the file. IBM’s documentation for Maximo 7.6.1.2 names it APIFILEIMPORT; check the name in your release.

In one example, 10,000 rows were sent and 9,962 loaded. The other 38 came back in the error file, all with a location code that did not exist. After correction, they loaded in the second pass.

## Queues Fail in Three Different Ways

| | Sequential queue | Continuous queue | Kafka topic |
|---|---|---|---|
| **Order** | Kept | Not kept | Kept in each partition |
| **On an error** | Stops until someone handles it | Carries on, and the message goes to Message Reprocessing | Skip the message through Message Reprocessing |
| **Once read** | Removed | Removed | **Kept until the retention limit** |
| **Typical use** | Financial postings | Many independent records | Very high volume, many consumers, replay |

IBM’s support pages state that continuous queues for outbound work are officially supported from Manage 8.7. Watch the depth of each queue and the age of its oldest message: a sequential queue that stops is an interface that is late in silence.

:::warn
**A Kafka consumer that stops for longer than the retention time loses messages, with no error.** Processed messages are not deleted. They leave the topic when that time ends, or earlier if the topic has a size limit (`retention.bytes`). Set the retention longer than the longest outage you can expect. Manage reads the messages through cron tasks.
:::

For traffic going out, the same choice exists. A **publish channel** reacts to an event and places a message on a queue, so nobody waits. An **invocation channel** calls a partner and waits for the reply. While Manage waits, so does the user, so use it sparingly.

Both leave from the egress addresses of the cluster, which partners must allow. HTTPS endpoints need the partner’s certificate chain in the Manage workspace. Ask for both early.

## MxLoader Works With a Key and an Authorised Structure

MxLoader, written and maintained by Bruno Portaluri, loads and extracts Maximo data from Excel. It suits cutover loads, bulk corrections, test data and extracts for reconciliation. Its change log says that release 8.6 (October 2026) made REST the default protocol and added REST saved queries. Release 8.5 (January 2026) added binary file upload and download through REST. Check the log for the current release, and the licence for commercial use.

1. Create an integration user for loads, not a person’s account.
2. Create a security group with only the object structures the loads need, and authorise them. If this is missing, the call fails with a not-authorised message (IBM Community users report BMXAA9301E). In release 9.2, you manage these permissions on the security group pages of the suite.
3. Create an API key for that user, with an expiry date. MAXAUTH and basic authentication are not accepted for API calls.
4. In the configuration sheet, set the Manage base URL and the key, and select REST.
5. Load two rows in test, and one deliberate failure, such as an invalid site.

:::tip
**Do not edit IBM’s `MXAPI` structures.** Copy them, and give each copy its own authorisation name. Community reports say that a copy can otherwise inherit the original name, which is hard to remove once a group uses it.
:::

A spreadsheet that someone runs every Monday is an interface. It has no scheduler, no retry and no monitoring, and often uses a person’s credentials. Give it a catalogue entry and an owner, or replace it with a scheduled file import.

## Run These Tests Before Every Release and Update

| Trap | Test | Pass when |
|---|---|---|
| 200 hides failures | Send a bulk request with one invalid item | The failure is in the retry list, and the alert fires |
| Duplicate after a timeout | Stop the caller at its timeout, then let it retry | One record exists for the reference |
| PATCH deletes children | Patch one child of several | The other children survive |
| Reads break | Add a field in test, and run the partner’s extract | The extract is unchanged |
| Import errors are lost | Load a file with three bad rows | The error file holds three rows, and the rest are loaded |
| Consumer stops too long | Stop a consumer, and compare its lag with the retention | The alert fires before the retention ends |
| MxLoader key | Load with a new key, revoke it, and load again | The second load is refused |

Run them in a test environment, not in production. Run them before go-live too, and automate them. Postman with Newman runs REST tests in a pipeline. Apache JMeter or Grafana k6 measures your real throughput. The Swagger pages in your own Manage let you explore the API.

:::checklist
{"title":"In every interface specification","items":[["message-circle-question-mark","The answers to the four questions"],["list-checks","Bulk calls read every item, and `allornothing` is a deliberate choice"],["key","Every create carries a reference stored in a unique field"],["git-merge","Every PATCH with children sends `patchtype: MERGE`, unless replacement is intended"],["filter","Reads name their fields, use pages and ask only for changes"],["user-cog","One integration user and one expiring key for each partner"],["bell","A named owner for failures, queues and error files"]]}
:::

For designs that survive an outage, continue with [integration patterns that hold up](/insights-maximo-integration-design-patterns). For a shorter comparison, see [MIF, REST and MxLoader side by side](/insights-mif-rest-mxloader-compared).

## Sources

- [IBM: Maximo REST API guide, overview and history](https://ibm-maximo-dev.github.io/maximo-restapi-documentation/overview/overview)
- [IBM: Maximo REST API guide, bulk operations](https://ibm-maximo-dev.github.io/maximo-restapi-documentation/crud/bulk)
- [IBM: Maximo REST API guide, Swagger pages](https://ibm-maximo-dev.github.io/maximo-restapi-documentation/oas)
- [IBM Docs: REST data import and export, with the APIFILEIMPORT cron task (7.6.1.2)](https://www.ibm.com/docs/SSWT9A_7.6.1.2/com.ibm.mif.doc/gp_intfrmwk/rest_api/c_export_impo_data.html)
- [IBM Docs: Integration by using Apache Kafka in Manage](https://www.ibm.com/docs/SSLPL8_latest/com.ibm.mif.doc/kafka/c_kafka_overview.html)
- [IBM Docs: What is new in Maximo Manage 8.7](https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mam.doc/overview/c_wn_manage_87.html)
- [IBM Support: Outbound continuous queue support (modified 24 June 2026)](https://ibm.com/support/pages/maximo-manage-outbound-continuous-queue-support)
- [IBM Support: Sequential and continuous queues, differences in error handling](https://www.ibm.com/support/pages/node/230137)
- [IBM Support: Asynchronous processing with JMS queues](https://www.ibm.com/support/pages/continuous-outbound-queue)
- [IBM Docs: Configuring JMS servers for Maximo Manage](https://www.ibm.com/docs/en/SSLPL8_cd/com.ibm.mam.doc/manage_deploy/t_configure_jms_server.html)
- [IBM Docs: The REST API as a replacement for RMI](https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mif.doc/gp_intfrmwk/c_rest_apikey_rmi.html)
- [IBM Community: Alternatives for MAXAUTH in API calls](https://community.ibm.com/community/user/discussion/alternatives-for-using-maxauth-in-api-calls-in-mas9)
- IBM Community discussion on MxLoader with version 9 of the suite (March 2025), community.ibm.com
- [Bruno Portaluri: MxLoader download page and licence terms](https://bportaluri.com/mxloader)
- [Bruno Portaluri: MxLoader change log](https://bportaluri.com/mxloader/mxloader-changelog)
- [Bruno Portaluri: API key authentication in MxLoader](https://bportaluri.com/2021/10/api-key-authentication-mxloader.html)
- [Bruno Portaluri: How MIF, OSLC, REST and the JSON API relate](https://bportaluri.com/blog/2026/02/mif-oslc-rest-json-api/)
- [Bruno Portaluri: Examples of Maximo REST calls](https://bportaluri.com/2017/04/maximo-rest-apis-examples.html)
- [Newman, command-line runner for Postman collections](https://github.com/postmanlabs/newman)
- [Apache JMeter](https://jmeter.apache.org/)
- [Grafana k6](https://grafana.com/oss/k6/)
