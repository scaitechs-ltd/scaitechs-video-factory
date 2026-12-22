# What Breaks in Integrations from Maximo 7.6.1.x to Maximo Application Suite 9: the Break List, the Partner Calendar and the Drain Plan

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

The migration plan listed eleven interfaces. One search through a year of access logs found twelve. The twelfth logged in with a password in the URL, every fifteen minutes, from handheld scanners in the stores that nobody had mentioned. On the new platform it would have failed on the first morning. This guide gives you the searches that find callers like that, the break list of what changes for integrations between Maximo 7.6.1.x and Maximo Application Suite 9 with a test for each item, a way to score impact and assign the work, a plan built around partner calendars, a timed drain plan for cutover night, and hypercare rules for the first two weeks.

## 1. Start with the logs

Documents list intentions; logs list callers. On copies of the old front end's access logs, covering at least a year so that month-end and year-end jobs appear:

```bash
# 1. Callers of the legacy REST path
grep -h "/maxrest/" access*.log | awk '{print $1}' | sort | uniq -c | sort -rn

# 2. Credentials in the URL
grep -hE "_lid=|_lpwd=" access*.log | awk '{print $1}' | sort | uniq -c | sort -rn

# 3. Callers of the JSON API
grep -hE "/maximo/(oslc|api)/" access*.log | awk '{print $1}' | sort | uniq -c | sort -rn
```

Adjust the field position to your log format. Request headers, including MAXAUTH, are usually not logged, so pair the searches with a written question to every partner: *how do you authenticate to Maximo today?*

In the synthetic case, the scanner application turned up in searches 1 and 2 with about 35,000 calls a year. The vendor still existed, supported API keys in a newer release, and upgraded the handhelds in week nine, but only because someone asked in week one.

## 2. The break list

| # | What breaks | Why | What to do | Test (pass when) |
|---|---|---|---|---|
| 1 | Password headers and basic authentication | Not accepted for API calls on Maximo Application Suite 9 | API key per integration user, sent in the `apikey` header | The same request with a key returns JSON data |
| 2 | Legacy REST path `/maxrest` | Does not accept API keys (community reports); legacy context | Move callers to the JSON API `/maximo/api/os/...` | The partner's main query, rewritten, returns the same rows |
| 3 | Object structure authorisation | `mxe.int.enableosauth` is on by default | Authorise each object structure for the integration user's security group (9.2: suite security group pages) | Each integration user's calls run with no not-authorised errors |
| 4 | Custom Java (integration exits, handlers, processing classes) | Must match the Manage release's Java level; IBM states Java 25 only, with no compatibility mode, from the April 2026 release in the 9.2 cycle | Rebuild, upgrade conflicting libraries, deploy in a customisation archive; prefer automation scripts for new logic | Every custom class loads and processes real messages correctly |
| 5 | Queues | External JMS on the old application server is gone | Built-in JMS (the `standalonejms` server bundle), an external provider registered through External Systems, or Kafka | A message goes in and out; an error lands in Message Reprocessing |
| 6 | Certificates | Trust moves from the application server's store to the Manage workspace | Import partner chains (intermediate and root) into the workspace | Every outbound HTTPS call completes the handshake |
| 7 | Outbound addresses | Calls leave from cluster egress addresses | Fix egress addresses; partners allow-list them | Each partner's firewall accepts the call |
| 8 | Files | Server folders become shared (persistent volume) or object storage | Map every import/export folder to its new location | An import and an export round-trip through the new location |

**Also on the list, if they apply:**

- **RMI clients**: not supported on Maximo Application Suite 9; replace with REST.
- **Partners reading or writing the database directly**: the database now sits behind the cluster; review and usually replace.
- **User provisioning scripts**: in 9.2, user data lives in the relational database, and practitioner reports say the user creation, workspace assignment and role assignment API families deprecated in 9.1 are removed, together with the user synchronisation cron task. Rewrite provisioning against the supported method for your release.
- **Encrypted endpoint passwords**: survive only if the encryption keys come with the database; otherwise re-enter them. Check in the first rehearsal.

**About item 4.** A clean recompile is not proof. Practitioners report typical breaks at this jump: packages that changed names (the javax to jakarta move), libraries that need upgrading, stricter TLS defaults, and APIs removed from Java itself. Test every class against real messages.

## 3. The 200 that was a login page

A partner's test call returns HTTP 200 and is marked green. The body is the single sign-on login page: the call was sent with a browser session cookie instead of a key, and the identity provider redirected it. It passed three rounds of partner testing and failed on the first real day, when the session expired overnight.

```http
GET /maximo/api/os/mxapiinventory?lean=1
Cookie: <browser session>

HTTP/1.1 200 OK
Content-Type: text/html
<!DOCTYPE html><html><head><title>Sign in</title> ...
```

Every test in the break list therefore checks three things: the status code, that the content type is `application/json`, and that the body parses into the expected structure. A copy-ready check (illustrative; needs `curl` and `jq`):

```bash
URL='https://<manage route>/maximo/api/os/mxapiinventory?lean=1&oslc.select=itemnum,curbal&oslc.pageSize=5'
CODE_TYPE=$(curl -s -o body.json -w '%{http_code} %{content_type}' -H "apikey: $APIKEY" "$URL")
echo "$CODE_TYPE"                                    # expect: 200 application/json...
case "$CODE_TYPE" in 200\ application/json*) ;; *) echo "FAIL: status or content type"; exit 1;; esac
jq -e '.member | type == "array"' body.json >/dev/null && echo PASS || { echo "FAIL: body is not the expected JSON"; exit 1; }
```

Run it with the partner's real key, from the partner's network, not from your administration host.

## 4. Before and after: one query

```http
# Maximo 7.6.1.x (typical legacy caller)
GET http://maximo-app01:9080/maxrest/rest/os/MXINVENTORY?_lid=storeuser&_lpwd=********&location=CENTRAL

# Maximo Application Suite 9
GET https://<manage route>/maximo/api/os/mxapiinventory?lean=1
    &oslc.select=itemnum,location,curbal
    &oslc.where=location="CENTRAL"
apikey: <integration user key>
```

Four changes: address, path, authentication, and named fields. Most partners can make them in a day and test them in another. Getting those two days into their calendar is the hard part.

**Can a gateway translate the old address?** Sometimes, for a partner who truly cannot change in time: a gateway can map the old path to the new one and swap a stored key for the old login. It keeps an insecure pattern alive, so treat it as temporary, with an owner, an end date and a catalogue entry.

## 5. The architecture, before and after

| Element | Maximo 7.6.1.x | Maximo Application Suite 9 |
|---|---|---|
| Address partners call | Server host name | Route into the OpenShift cluster |
| Queues | External queue manager on the application server | Built-in JMS, registered external provider, or Kafka |
| Files | Server disk folders | Persistent volume or object storage |
| Outbound source | Fixed server address | Cluster egress addresses |
| Trust store | Application server | Manage workspace |
| Custom code | Deployed to the server | Customisation archive, rebuilt for the release's Java |

> **Diagram for the illustrator:** an animated morph. Left: an application server box with an external queue manager, a file share and partners calling "maximo-app01". Each element morphs in turn into the right-hand picture: a route icon at the cluster edge, an in-cluster queue or Kafka block, a storage cylinder labelled "shared or object storage", and an egress gate with new addresses.

## 6. Scoring the impact and assigning the work

Cross the lists: interfaces down the side, the eight break areas across the top. Mark each cell where the break applies, then colour each mark by who does the work: the partner or your team.

**Synthetic result, effort in person-days:**

| Break area | Partner | Your team |
|---|---|---|
| Authentication | 16 | 3 |
| Legacy path | 12 | 2 |
| Object structure authorisation | 0 | 4 |
| Custom Java | 0 | 10 |
| Queues | 2 | 8 |
| Certificates | 5 | 2 |
| Egress addresses | 7 | 1 |
| Files | 1 | 5 |
| **Total** | **43** | **35** |

Most of the work (43 of 78 person-days) sits with partners: keys, paths, addresses and certificates. Your own team carries the Java rebuild, the queues and the storage. So most of your end date is in other people's hands, and partner work cannot be sped up by adding people on your side. Fix in this order: highest business impact first, then longest partner lead time, then the rest. Most interfaces had two or three marks; the scanner had six.

## 7. The partner calendar is the critical path

**The partner letter (one page, week one):**

1. What changes for them (from the break list).
2. The new base URL and API path.
3. The authentication header, and how the key will be delivered (never by plain email).
4. Your new outbound addresses to allow-list.
5. The certificate chain you will present, and the chain you need from them.
6. The test environment, how to reach it, and their test key.
7. The deadline for proving the change in test.
8. A named contact on your side.

**Timeline (synthetic, twelve partners):**

| Week | Milestone |
|---|---|
| 1 | Letters sent; partner contacts confirmed |
| 3 | Test environment reachable with partner keys |
| 4–10 | Partner change windows; each proven in test before its window closes |
| 11 | Last partner proven (here, the scanner vendor) |
| 12 | Cutover |

The cutover date follows the last partner proven, not the other way round. Ask in week ten and the answer is next quarter.

## 8. The drain plan for cutover night

Anything left in the old system's queues at the switch is lost or sent twice. Drain on a timetable:

| Time (synthetic) | Step | Evidence |
|---|---|---|
| T+00:00 | Partners stop sending at the agreed minute | Partner confirmations logged |
| T+00:15 | Inbound queues drained to zero | Queue depth 214 → 0 |
| T+00:20 | Outbound queues deliver everything | Queue depth 96 → 0 |
| T+00:35 | Every Message Reprocessing entry decided: fix, resubmit or drop, decision written down | 3 → 0, decision log |
| T+00:47 | Counts compared on both sides per interface | Count sheet signed |
| T+00:50 | Switch | — |
| Then | Reopen partners one at a time, starting with the one you trust most | First message confirmed per partner |

**If a partner cannot stop sending:** hold its messages outside both systems (a gateway or holding queue) and replay them into the new system after the switch. This only works if messages carry idempotency keys, so the replay cannot create duplicates.

Each row is a gate: do not start the next step until the evidence for the current one is written down. "Drained" means a count of zero read from the queue, not an estimate.

**Rehearse twice.** Run the drain in two full dress rehearsals with real partners on their test systems, timing every step. The first finds problems (a partner who cannot pause, a queue nobody can see, counts that do not match); the second proves the fixes. In the synthetic case, the first rehearsal took 90 minutes against a 50-minute plan, because one partner could not pause and one outbound queue was invisible to the operations team; the second took 48 minutes. On the night, nothing should happen for the first time.

## 9. Hypercare: the first two weeks

| | Normal | Hypercare |
|---|---|---|
| Integration alert to response | 30 minutes | 10 minutes |
| Message Reprocessing reviewed | Daily | Every two hours |
| Daily counts compared | Critical interfaces | All interfaces |
| Partner check-in | On request | Daily, ten minutes |

Most hypercare issues are differences, not failures: a field that is now empty, a date in a different time zone, a status that arrives minutes later than before. Keep the old system read-only for the two weeks so anyone can compare a record before and after.

**Closing hypercare:** every difference explained or fixed; every temporary shim's end date confirmed; old keys and integration users revoked on the old system; the interface catalogue updated with new routes, users and expiry dates. Then switch the old system off.

## 10. Worked example: the scanner, end to end (synthetic)

| Week | What happened |
|---|---|
| 1 | Log search finds about 35,000 calls a year to `/maxrest` with credentials in the URL from one address. The stores manager confirms handheld scanners. The vendor is identified from the purchase records and receives the partner letter. |
| 2 | Impact scored 5 (parts cannot be issued without it). Break areas hit, six of eight: authentication and the legacy path (the handhelds' calls); object structure authorisation (the new integration user); certificates (the handhelds called over plain HTTP and must now trust the HTTPS route's chain); and, for the nightly item and bin list that a publish channel pushes to the vendor's server, egress addresses and files (the list was also dropped as a file in a server folder). |
| 3 | Vendor confirms a newer release supports API keys and the JSON API. Integration users `INT_STORES_A/B` created; a narrow group with read access to inventory and write access to issues and returns only. |
| 4–8 | Vendor builds and tests against your test environment with its own test key. First test passes with HTTP 200 but returns the login page (wrong configuration on the handheld); caught because the test checks content type and body. |
| 9 | Handhelds upgraded in the stores over two evenings; old release kept on two spare devices as fallback. |
| 11 | Proven end to end in the dress rehearsal, including the drain: stores asked to stop scanning for 20 minutes at cutover. |
| 12 | Cutover. The first parts issue on Monday at 06:10 is confirmed on both sides. Old credentials revoked after hypercare. |

Without the log search, this interface would have been found by the first storekeeper on the first morning.

## 11. Template to download

**Idea for a downloadable template: "Break matrix and partner plan" (spreadsheet).** Sheet 1: interfaces down the side, the eight break areas plus the four extras across the top, each cell a drop-down (n/a, partner, own team, both) with person-days, and totals that colour the critical partners. Sheet 2: the partner letter as a mail-merge with the eight headings in section 7. Sheet 3: the drain plan from section 8 with a column for planned time, actual time per rehearsal, and the evidence link. Sheet 4: hypercare log (difference, interface, explained or fixed, owner, date closed).

## 12. Checklist for the plan

- [ ] A year of access logs searched for `/maxrest`, credentials in URLs and JSON API callers; partners asked in writing how they authenticate.
- [ ] Every interface scored against the eight break areas, plus RMI, direct database access, provisioning APIs and encrypted passwords.
- [ ] Each mark coloured by partner or own-team effort; fix order agreed.
- [ ] Every custom Java class rebuilt for the target release and tested against real messages.
- [ ] Partner letters sent in week one; test environment and keys ready by week three.
- [ ] Every test checks status, content type and body.
- [ ] Gateway shims, if any, have an owner, an end date and a catalogue entry.
- [ ] Drain plan rehearsed twice with real partners, every step timed.
- [ ] Hypercare service levels agreed; old system read-only for two weeks.
- [ ] Hypercare closed formally; old credentials revoked; catalogue updated.

## Sources

- IBM Support, IBM Maximo Manage transition to Java 25, Maximo Application Suite 9.2 support announcement (April 2026): https://www.ibm.com/support/pages/ibm-maximo-manage-transition-java-25-maximo-application-suite-92-support-announcement
- IBM Support, IBM Maximo Manage transition to Java 17, Maximo Application Suite 9.1 support announcement: https://www.ibm.com/support/pages/ibm-maximo-manage-transition-java-17-maximo-application-suite-91-support-announcement
- IBM Docs, Integration by using Apache Kafka (Manage): https://www.ibm.com/docs/SSLPL8_latest/com.ibm.mif.doc/kafka/c_kafka_overview.html
- IBM, Maximo REST API documentation: https://ibm-maximo-dev.github.io/maximo-restapi-documentation/
- IBM Community, discussion "Alternatives for using MAXAUTH in API calls in MAS9": https://community.ibm.com/community/user/discussion/alternatives-for-using-maxauth-in-api-calls-in-mas9
- IBM Community blog, "Maximo Integrations in MAS 9.1 and 9.2: What Really Changed" (December 2026), community.ibm.com
- The Maximo Guys, "MAS 9.2 upgrade watch-list" (August 2026; practitioner source for the 9.2 user-API removals): https://themaximoguys.ai/blog/mas-92-upgrade-watchlist

## Disclaimer

General information only. All organisations, interfaces, addresses, figures and logs are synthetic. Commands, requests and timings are illustrative: confirm behaviour against IBM documentation for your exact release and test in a non-production environment. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.
