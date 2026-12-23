---
title: What Breaks in Integrations When Maximo 7.6 Moves to Maximo Application Suite 9
lead: Find every interface before the move does. This article gives you log searches that reveal forgotten callers, a break list with a test for each item, a plan built around your partners’ calendars, and a timed plan for cutover night.
theme: maximo
photo: network
---
## The Twelfth Interface Was in the Logs

The migration plan listed eleven interfaces. One search through a year of access logs found twelve. The twelfth logged in with a password in the URL, every fifteen minutes, from handheld scanners in the stores. Nobody had mentioned them. On the new platform they would have failed on the first morning.

Documents list intentions, but logs list callers. Search copies of the access logs of the old front end. They can contain passwords, so restrict access and delete the copies after the search. Change any exposed password as soon as its caller can take the new one. Cover at least a year, so that month-end and year-end jobs appear.

```bash
# 1. Callers of the legacy REST path
grep -h "/maxrest/" access*.log | awk '{print $1}' \
  | sort | uniq -c | sort -rn

# 2. Credentials in the URL
grep -hE "_lid=|_lpwd=" access*.log | awk '{print $1}' \
  | sort | uniq -c | sort -rn

# 3. Callers of the JSON API, SOAP and HTTP services
grep -hE "/maximo/(oslc|api)/|/meaweb/" access*.log | awk '{print $1}' \
  | sort | uniq -c | sort -rn
```

Adjust the field position to your log format. Behind a load balancer, the first field is often the balancer: use the forwarded client address, if it is logged. Request headers, including MAXAUTH, are usually not logged. So send every partner a written question as well: how do you authenticate to Maximo today?

In this invented case, the scanners appeared in searches 1 and 2, with about 35,000 calls a year. Their vendor supported API keys in a newer release, and upgraded the devices in week nine. That worked only because someone asked in week one.

## Eight Things That Break

The integration framework itself changes little. Object structures, channels and processing logic carry over. Almost every change is at the edge of an interface.

:::fig change
{"title":"The Same Interface, New Surroundings","alt":"Six changes from Maximo 7.6.1.x to Maximo Application Suite 9. Partners call a server name, then a route into the OpenShift cluster. Passwords or MAXAUTH become an API key. An external queue on the application server becomes built-in JMS, an external provider or Kafka. Server folders become a persistent volume or object storage. A fixed server address becomes cluster egress addresses. The trust store of the application server becomes the Manage workspace.","left":"Maximo 7.6.1.x","right":"Maximo Application Suite 9","rows":[["server","Server host name","cloud","Route into the cluster"],["lock","Password or MAXAUTH","key","API key"],["layers","Queue on the app server","network","Built-in JMS, external or Kafka"],["hard-drive","Server folders","database","Persistent volume or object storage"],["map-pin","Fixed server address","route","Cluster egress addresses"],["shield","App server trust store","shield-check","Manage workspace"]]}
:::

| What breaks | What to do | Pass when |
|---|---|---|
| **Password headers and basic authentication** are not accepted for API calls | One integration user and API key per partner, in the `apikey` header | The same request with a key returns JSON |
| **Legacy REST** `/maxrest` does not accept API keys (community reports) | Move callers to `/maximo/api/os/...` | The partner’s main query, rewritten, returns the same rows |
| **Object structure security**: `mxe.int.enableosauth` is on by default | Authorise each structure for the user’s security group. In 9.2, use the suite’s security group pages | No not-authorised errors for any integration user |
| **Custom Java** must match the Java level of the release | Rebuild, upgrade libraries, deploy in a customisation archive | Every class loads and processes real messages |
| **Queues** on the old application server are gone | Built-in JMS (the `standalonejms` server bundle), a registered external provider, or Kafka | A message goes in and out, and an error reaches Message Reprocessing |
| **Certificates** move to the Manage workspace | Import partner chains, intermediate and root, in PEM format | Every outbound HTTPS call connects |
| **Outbound addresses** are now cluster egress addresses | Fix them, and ask partners to allow them | Each partner’s firewall accepts the call |
| **Files** move to shared or object storage | Map every import and export folder | One import and one export work in the new location |

IBM’s Manage FAQ states that inbound HTTP and SOAP integration also needs an API key. Interfaces that never used REST are affected too.

**On custom Java.** IBM states that Manage runs on Java 25 only, with no compatibility mode, from the April 2026 release in the 9.2 cycle. Review, rebuild and retest all custom code. Prefer automation scripts for new logic, because they need no rebuild.

:::warn
**A clean recompile is not proof.** Practitioners report typical breaks: packages that changed names (javax to jakarta), libraries that need an upgrade, stricter TLS defaults, and APIs removed from Java itself. Test every class against real messages.
:::

Also check for these six:

- **Kafka works differently.** Messages expire with the retention time of the topic. Failed messages are set aside in Message Reprocessing while the others continue. Train operations before you choose it.
- **RMI clients** are not supported. Rewrite them to use the REST API.
- **Partners that read or write the database directly.** The database now sits behind the cluster. Review these routes, and usually replace them.
- **Scripts that create users.** In 9.2, user data is in the Manage database. Practitioners report that the user, workspace and role APIs deprecated in 9.1 are removed, with the user synchronisation task. Use the supported method for your release.
- **Encrypted endpoint passwords** survive only if the encryption keys come with the database. Otherwise enter them again. Check in the first rehearsal.
- **Storage access mode.** In 9.2, a persistent volume uses ReadWriteMany or ReadWriteOnce, chosen when it is created. Agree it before file interfaces move, because a later change means losing data.

## HTTP 200 Can Be a Login Page

:::case
{"title":"The Green Test That Was Not a Test","what":"A partner’s call returned HTTP 200 and passed three rounds of testing. It failed on the first real day.","why":"The call used a browser session cookie, not a key. The body was the single sign-on login page, and the session expired overnight.","fix":"Every test now checks the status, the content type and the body."}
:::

```http
GET /maximo/api/os/mxapiinventory?lean=1
Cookie: <browser session>

HTTP/1.1 200 OK
Content-Type: text/html
<!DOCTYPE html><html><head><title>Sign in</title> ...
```

This check needs `curl` and `jq`. Run it with the partner’s real key, from the partner’s network, not from your own administration host.

```bash
URL='https://<manage route>/maximo/api/os/mxapiinventory'
URL="$URL?lean=1&oslc.select=itemnum,status&oslc.pageSize=5"
CODE_TYPE=$(curl -s -o body.json \
  -w '%{http_code} %{content_type}' -H "apikey: $APIKEY" "$URL")
echo "$CODE_TYPE"      # expect: 200 application/json...
case "$CODE_TYPE" in
  200\ application/json*) ;;
  *) echo "FAIL: status or content type"; exit 1;;
esac
jq -e '.member | type == "array"' body.json >/dev/null \
  && echo PASS \
  || { echo "FAIL: body is not the expected JSON"; exit 1; }
```

## One Query, Before and After

```http
# Maximo 7.6.1.x (typical legacy caller)
GET http://maximo-app01:9080/maxrest/rest/os/MXINVENTORY
    ?_lid=storeuser&_lpwd=********&location=CENTRAL

# Maximo Application Suite 9
GET https://<manage route>/maximo/api/os/mxapiinventory?lean=1
    &oslc.select=itemnum,location,status
    &oslc.where=location="CENTRAL"
apikey: <integration user key>
```

Four things change: the address, the path, the login and the named fields. Most partners can make the change in one day and test it in another. Getting those two days into their calendar is the hard part.

If a partner truly cannot change in time, a gateway can sometimes help. It maps the old path to the new one, and swaps a stored key for the old login. This keeps an insecure pattern alive. Treat it as temporary, with an owner, an end date and a catalogue entry.

## Most of the Work Sits With Partners

Put the interfaces down the side and the eight break areas across the top. Mark each cell that applies, and note who does the work.

| Break area | Partner (person-days) | Your team (person-days) |
|---|---|---|
| Authentication | 16 | 3 |
| Legacy path | 12 | 2 |
| Object structure security | 0 | 4 |
| Custom Java | 0 | 10 |
| Queues | 2 | 8 |
| Certificates | 5 | 2 |
| Outbound addresses | 7 | 1 |
| Files | 1 | 5 |

:::fig bars
{"title":"Your End Date Is in Other Hands","alt":"Bar chart of the effort in the example. Partners carry 43 person-days and your own team carries 35, out of a total of 78.","items":[["Partners",43,"43",true],["Your team",35,"35"]],"why":"More people on your side do not make partner work faster.","note":"Illustrative figures, in person-days. Total: 78."}
:::

Fix in this order: the highest business impact first, then the longest partner lead time, then the rest. Most interfaces had two or three marks. The scanners had six.

## Put Partners on the Calendar in Week One

:::checklist
{"title":"The partner letter, one page","items":[["list-checks","What changes for them, from the break list"],["map-pin","The new base URL and API path"],["key","The login header, and how the key arrives (never by plain email)"],["network","Your new outbound addresses to allow"],["shield-check","The certificate chain you present, and the one you need"],["flag","The test environment, how to reach it, and their test key"],["calendar","The deadline to prove the change in test"],["user","A named contact on your side"]]}
:::

:::fig timeline
{"title":"Twelve Weeks for Twelve Partners","alt":"Timeline in weeks for an example with twelve partners. Week 1: letters sent and contacts confirmed. Week 3: test environment ready with partner keys. Weeks 4 to 10: partner change windows, each proven in test. Week 11: the last partner is proven. Week 12: cutover.","total":12,"items":[["Letters sent, contacts confirmed",1,1,"blue"],["Test environment and keys ready",3,3,"teal"],["Partner change windows",4,10,"purple"],["Last partner proven",11,11,"coral"],["Cutover",12,12,"green"]],"note":"Weeks. Illustrative figures."}
:::

The cutover date follows the last partner proven, not the other way round. If you ask in week ten, the answer is next quarter.

For high-risk interfaces, run old and new side by side for a short time. A channel on the new platform can send to a partner’s test endpoint while Maximo 7.6 still serves production. A partner can also point a copy of its client at your test environment. Agree a rollback point with each partner.

## Empty the Queues on a Timetable

Anything left in the old queues at the switch is lost or sent twice. Each step is a gate: do not start the next one until the evidence is written down.

| Time | Step | Evidence |
|---|---|---|
| T+00:00 | Partners stop sending. Users are out, and jobs that create messages are stopped (not the queue consumers) | Confirmations logged |
| T+00:15 | Inbound queues are empty | Queue depth from 214 to 0 |
| T+00:20 | Outbound queues have delivered everything | Queue depth from 96 to 0 |
| T+00:35 | Every Message Reprocessing entry is decided: correct, resubmit or drop | From 3 to 0, with a decision log |
| T+00:47 | Counts are compared on both sides for each interface | Count sheet signed |
| T+00:50 | Switch. On the old system, cron tasks and interfaces stay off | |
| Then | Reopen partners one at a time, the most trusted first | First message confirmed by each partner |

“Empty” means a count of zero read from the queue, not an estimate. A sequential queue stops at a failed message, so clear that error first. Read every queue again just before the switch.

:::warn
**If a partner cannot stop sending**, hold its messages outside both systems, in a gateway or a holding queue. Replay them after the switch. This works only if messages carry a unique key, so that the replay cannot create duplicates.
:::

Rehearse twice with real partners on their test systems, and time every step. A copy of production still holds the live endpoint addresses. Keep users and cron tasks off it until every endpoint points to a test system.

:::fig bars
{"title":"The Second Rehearsal Proves the Plan","alt":"Bar chart in minutes. The plan was 50 minutes. The first rehearsal took 90 minutes, because one partner could not pause and one outbound queue was invisible to the operations team. The second rehearsal took 48 minutes.","items":[["The plan",50,"50 min"],["First rehearsal",90,"90 min",true],["Second rehearsal",48,"48 min"]],"why":"One partner could not pause, and one queue was invisible to operations.","note":"Illustrative figures.","bg":"ice"}
:::

## Watch Closely for Two Weeks

:::fig matrix
{"title":"Tighter Rules After Go-Live","alt":"Normal service compared with the first two weeks after go-live. Response to an integration alert: 30 minutes normally, 10 minutes in the first two weeks. Message Reprocessing review: daily, then every two hours. Daily counts: critical interfaces, then all interfaces. Partner check-in: on request, then daily for ten minutes.","heads":["Normal","First two weeks"],"rows":[{"icon":"bell","label":"Alert response","color":"coral","cells":["30 minutes","10 minutes"]},{"icon":"wrench","label":"Failed messages","color":"blue","cells":["Reviewed daily","Every two hours"]},{"icon":"scale","label":"Daily counts","color":"teal","cells":["Critical interfaces","All interfaces"]},{"icon":"phone","label":"Partner check-in","color":"purple","cells":["On request","Daily, ten minutes"]}]}
:::

Most issues are differences, not failures: a field that is now empty, a date in another time zone, a status that arrives minutes later. Keep the old system read-only for the two weeks, so that anyone can compare a record.

Close the period formally. Explain or correct every difference. Confirm the end date of every temporary gateway. Revoke the old keys and users, and update the catalogue. Take a final backup, test that it restores, and then switch the old system off.

## The Scanners, From Search to Go-Live

| Week | What happened |
|---|---|
| 1 | The logs show the calls. The stores manager confirms the scanners. The vendor gets the partner letter |
| 2 | Impact is scored 5, because parts cannot be issued without it. Six of the eight break areas apply |
| 3 | The vendor confirms a release with API keys and the JSON API. The team creates users `INT_STORES_A` and `INT_STORES_B`, which read inventory and write only issues and returns |
| 4 to 8 | The vendor builds and tests. The first test returns HTTP 200 with the login page. The check of the body catches it |
| 9 | The scanners are upgraded over two evenings. Two spare devices keep the old release |
| 11 | The full rehearsal passes. The stores learn to stop scanning at cutover until their connection is reopened |
| 12 | Cutover. Both sides confirm the first parts issue on Monday at 06:10. Old credentials are revoked after the two weeks |

The six areas were login, legacy path, object structure security, certificates, outbound addresses and files. The last two came from a nightly list of items and bins that a publish channel sent to the vendor’s server.

## Your Plan Is Ready When

:::checklist
{"items":[["search","A year of logs is searched, and partners have answered in writing"],["list-checks","Every interface is scored against the eight areas and the extra checks"],["code","Every custom Java class is rebuilt and tested with real messages"],["mail","Letters go out in week one, and test keys are ready by week three"],["clipboard-check","Every test checks status, content type and body"],["layers","The queue plan is rehearsed twice, with every step timed"],["bell","Monitoring, tracking and purge settings are rebuilt on the new platform"],["archive","The old system stays read-only for two weeks"]]}
:::

Each integration user needs a user record. In 9.0, the suite copies it to Manage. In 9.1, the copy runs mainly from Manage to the suite, and some changes still go to Manage. From 9.2, users are stored in the Manage database only. They may need a licence entitlement. Check IBM’s release notes for your exact fix pack too, because fix packs change details.

Read also about [upgrade paths](/insights-mas92-upgrade-path), [attachments and sign-in](/insights-mas92-integrations-attachments), [Java 25](/insights-mas92-java25-customisations) and the [interface catalogue](/insights-maximo-integration-governance).

## Sources

- [IBM Support: Maximo Manage transition to Java 25 (April 2026)](https://www.ibm.com/support/pages/ibm-maximo-manage-transition-java-25-maximo-application-suite-92-support-announcement)
- [IBM Support: Maximo Manage transition to Java 17 in 9.1](https://www.ibm.com/support/pages/ibm-maximo-manage-transition-java-17-maximo-application-suite-91-support-announcement)
- [IBM Docs: Integrating with external systems when upgrading from Maximo 7.6](https://www.ibm.com/docs/SSRHPA_cd/appsuite/upgrade_eam_to_mas/t_integration.html)
- [IBM: Maximo Manage FAQ, authentication for REST, HTTP and SOAP](https://ibm-mas-manage.github.io/faq)
- [IBM Docs: Importing trusted certificates into Manage](https://www.ibm.com/docs/en/SSLPL8_cd/com.ibm.mbs.doc/admin_pod/t_add_certs_mas.html)
- [IBM Docs: The Manage customisation archive](https://ibm.com/docs/SSLPL8_cd/com.ibm.mam.doc/manage_deploy/c_mas_man_customization_archive.html)
- [IBM Docs: Integration by using Apache Kafka in Manage](https://www.ibm.com/docs/SSLPL8_latest/com.ibm.mif.doc/kafka/c_kafka_overview.html)
- [IBM, release notes of Maximo Manage 9.2.0](https://ibm-mas.github.io/cli/catalogs/packages/ibm-mas-manage/9.2.0/)
- [IBM: Maximo REST API guide](https://ibm-maximo-dev.github.io/maximo-restapi-documentation/)
- [IBM Community: Alternatives for MAXAUTH in API calls](https://community.ibm.com/community/user/discussion/alternatives-for-using-maxauth-in-api-calls-in-mas9)
- [IBM Community: Legacy REST clients after the move](https://community.ibm.com/community/user/discussion/query-data-from-mas9-using-legacy-rest-api)
- IBM Community blog on what changed for Maximo integrations in 9.1 and 9.2 (December 2026), community.ibm.com
- [The Maximo Guys: 9.2 upgrade watch-list (August 2026, practitioner source)](https://themaximoguys.ai/blog/mas-92-upgrade-watchlist)
- [Bruno Portaluri, MaximoDev: How MIF, OSLC, REST and the JSON API relate](https://bportaluri.com/blog/2026/02/mif-oslc-rest-json-api/)
