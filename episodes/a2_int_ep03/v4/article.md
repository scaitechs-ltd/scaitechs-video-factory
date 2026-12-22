# Secure Data Exchange for Maximo Application Suite 9: Keys, Certificates, Users and the New AI Door

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

During a security review, an organisation finds an API key that is four years old, never expires, belongs to an administrator account and is used every night at 02:00. Nobody can say who holds it. This is the most common integration security finding in Maximo estates, and it is entirely preventable. This guide covers how keys should live and die, how to rotate them without an outage, why outbound certificates fail on Monday mornings, how to give an integration user only what it needs, where secrets hide, and how to treat the AI agents that Maximo Application Suite 9.2 lets into Manage.

## 1. The key nobody owns (a synthetic case)

Years ago a reporting project needed data out of Maximo. Someone created an API key for an administrator account, with no expiry, and pasted it into a script on a shared server. The project ended; the person moved on; the script kept running. When the review finally looked, the key had been used from two addresses: the old reporting server, and one nobody could identify. Because the key belonged to an administrator, it could read and change anything.

What they did in the first 48 hours is a good template:

1. **List every key** with its user, creation date, expiry and last use.
2. **Block the unknown address** at the network edge.
3. **Issue a new key** to the reporting server, on a narrow integration user.
4. **Revoke the old key** and watch what breaks; whatever breaks was using it.
5. **Write down an owner** for every surviving key.

Three more keys turned up with no owner. Two were dead. One fed a dashboard in the facilities office, which went blank and told them exactly who to call.

## 2. What the new platform refuses

Older clients often send a `MAXAUTH` header containing `user:password` encoded in Base64. Base64 is an encoding, not encryption:

```bash
$ echo 'aW50dXNlcjpTdW1tZXIyMDIx' | base64 -d
intuser:Summer2021        # synthetic
```

Maximo Application Suite 9 does not accept MAXAUTH or basic authentication for API calls; IBM Community practitioners confirm that callers must move to API keys. The caller sends the key in a header:

```http
GET /maximo/api/os/mxapiasset?lean=1&oslc.select=assetnum,status&oslc.pageSize=50
apikey: <integration user key>
```

| | Maximo 7.6.1.x (typical) | Maximo Application Suite 9 |
|---|---|---|
| Header | `MAXAUTH` (user:password, Base64) | `apikey` |
| What it proves | Knowledge of a person's password | Possession of a key bound to one user |
| To revoke | Change the password everywhere it is used | Revoke one key |
| Expiry | Password policy, if any | A date on the key |

**Finding the old callers.** Most access logs do not record request headers. Either enable header logging at the proxy for a short, approved window, or ask every partner in writing how they authenticate today. Also search logs for credentials in URLs (`_lid=`, `_lpwd=`), which end up in every proxy log on the way.

## 3. The key lifecycle

> **Diagram for the illustrator (hero):** a ring with five stations: Request → Create → Bind → Rotate → Revoke. A key token travels round. Beside "Bind", two small icons: a calendar (expiry) and a certificate. Beside "Revoke", a red 401 badge.

1. **Request.** Names an owner on both sides, the purpose, the object structures needed, and an expiry date.
2. **Create.** For an integration user, never a person, never an administrator. IBM's REST API documentation describes one API key per user.
3. **Bind.** Since Manage 9.1, a key can carry an expiry as a date and time and can have an X.509 certificate attached (see section 5).
4. **Rotate.** Before expiry, using two users (below).
5. **Revoke.** On the day the purpose ends, and prove it.

**Creating keys through the API.** Keys can be created on screen or through the API (community examples use the `MXAPIAPIKEY` object structure with `x-method-override: SYNC`). Many examples set `"expiration": -1`, meaning never. Do not copy that line; set a real expiry in the format your release expects.

**Rotation without an outage: users A and B.** Because each user has one key, keep two integration users per partner with identical rights:

| Week | Action | Partner uses |
|---|---|---|
| 0 | Partner runs on user A | A |
| 1 | Create a key for user B | A |
| 2 | Partner switches to B in its own change window; both keys work | B |
| 3 | Revoke A's key | B |
| Next cycle | Reverse the direction | A |

**Prove the revocation.** After revoking, send one request with the old key. You want HTTP 401 in the response and an entry in the logs. If it still works, something is caching it, or the wrong key was revoked. A copy-ready check (illustrative):

```bash
curl -s -o /dev/null -w '%{http_code}\n' -H "apikey: $OLD_KEY" \
  'https://<manage route>/maximo/api/os/mxapiasset?lean=1&oslc.select=assetnum&oslc.pageSize=1'
# expect 401; keep the output and timestamp as evidence in the key register
```

## 4. Outbound trust: why certificates fail on Monday

A partner renews its server certificate on Friday. On Monday every call from Manage to that partner fails with a TLS handshake error. The usual cause: the partner now serves its own certificate without the intermediate certificate that signed it. Browsers often fetch missing intermediates themselves; server-to-server clients do not.

Check from an approved administration host:

```bash
openssl s_client -connect partner.example.net:443 -servername partner.example.net -showcerts </dev/null
# Look at "Certificate chain": is the issuing intermediate present?
# "Verify return code: 21 (unable to verify the first certificate)" usually means it is not.
```

**Certificate hygiene:**

- Ask the partner to serve the full chain.
- Import the issuing chain (intermediate and root as required) into the Manage workspace's trusted certificates, not only the partner's own certificate.
- Record every partner certificate's expiry in the interface catalogue, with an alert 30 days before.
- Test the renewed certificate in your test environment before the partner switches production.

## 5. Certificate-bound keys: two factors for machines

From Manage 9.1 a key can have the caller's certificate attached (IBM's *What's new in Maximo Manage 9.1* confirms the expiry date-time and the certificate option). A stolen key alone is then useless; the caller must also present the matching certificate. According to an IBM Community write-up on 9.1 and 9.2 integration changes:

- the client certificate's chain must be trusted in the Manage workspace;
- the route must pass the client certificate through to Manage; the write-up names a `certPassthroughRoute: true` setting in the ManageWorkspace custom resource. We could not find this setting in IBM's public documentation, so confirm it against the ManageWorkspace reference for your release (or with IBM Support) before relying on it;
- the key stops working at whichever expiry comes first: the key's or the certificate's.

Use binding first for partners that carry money or personal data, and for any caller outside your own network. Keep a register of bound keys, their certificates and both expiry dates, because now two dates can stop an interface.

## 6. Least-privilege integration users

The second most common finding is the **copied administrator**: an interface that only needs stock balances runs on a copy of an administrator user, so its key can read every labour rate and change anything.

Least privilege works in three layers:

| Layer | What it restricts | Practical rule |
|---|---|---|
| Security group | Which object structures the user may use, and whether to read or write | One narrow group per partner; read-only by default |
| Object structure | Which fields leave Manage at all | Exclude pay rates, personal data and free text the partner does not need |
| Site and organisation | Whose data the user can reach | Only the sites the partner serves |

On Maximo Application Suite 9 the property `mxe.int.enableosauth` is on by default, so object structures used for integration must be authorised through security groups; in 9.2 these permissions are managed from the suite's security group pages.

**Build the group the boring way.** In a test environment, start from no access. Run the partner's own regression test. Grant only what fails, one object structure at a time, and only read access unless the test proves a write is needed. About an afternoon per partner.

**Synthetic clean-up result (six weeks, no outages):**

| Finding | Before | After |
|---|---|---|
| Integration users with administrator rights | 7 | 0 |
| Shared integration users (several partners) | 3 | 0 |
| Keys without an expiry | 19 | 0 |

## 7. Where secrets hide

1. **Automation scripts** with passwords typed into the code. Move them into endpoint properties, which Manage stores encrypted, or into the platform's secret store.
2. **Partner code** still sending MAXAUTH, or holding your key in a configuration file. Ask each partner in writing where they keep it.
3. **URLs** carrying credentials in the query string, copied into every proxy and server log.
4. **The encryption keys themselves.** Encrypted values in Manage (endpoint passwords, for example) depend on the encryption keys of the original environment. If the new environment does not carry the same keys, those values cannot be decrypted and must be re-entered. Check this in the first rehearsal, not on cutover night; IBM support notes describe this crypto key mismatch after migration.

## 8. TLS protects the pipe, not the choice

Encrypt in transit, always. But TLS does not decide what goes into the pipe or who holds the key at each end. **Minimise payloads**: service requests often carry names, phone numbers and sometimes health notes about the person who reported them. A contractor who needs the location and the fault does not need the caller's mobile number. Remove personal fields in the object structure and the question of what the partner does with them never arises. It is the cheapest data-protection control you will implement.

## 9. Network paths and files

| Path | Rule |
|---|---|
| Inbound | One route into Manage; partner addresses allow-listed at the edge (gateway, firewall or router configuration) |
| Outbound | Fixed egress addresses, so partners can allow-list you; record them in the catalogue |
| Database | Never reachable from partner networks, whatever an old interface-table design assumed |

**Files.** Use SFTP with key-based logins, not plain FTP. Delete import and export files once processed; a forgotten export folder is a breach waiting for a date. If attachments hold sensitive documents, Manage's secured attachment setting (`mxe.doclink.securedAttachment`) checks access before serving them; confirm its behaviour on your release.

## 10. Gateways

Larger estates put an API gateway in front of Manage:

- partners authenticate to the gateway, often with OAuth tokens that expire in minutes;
- the gateway holds one Manage key per partner, so Manage still knows who is calling;
- the gateway adds request quotas, central logs and address allow-lists.

A gateway is not required. Without one, the same principles apply through narrow users, expiring keys and network allow-lists.

## 11. The new door: AI agents through the MCP server

Maximo Application Suite 9.2 adds a model context protocol (MCP) server so AI agents can read from and act in Manage (IBM's 9.2 announcement, 25 June 2026), authenticated with an API key or an access token (IBM Community write-up on 9.1 and 9.2 integration changes; confirm the options for your build). Treat every agent exactly like a partner:

- its own integration user and its own key, with an expiry;
- the narrowest object structures that do the job, read-only until there is a reason to write;
- when it must write (for example, raising a service request), exactly that structure, with a person approving anything that closes, cancels or pays;
- logs that someone reads, and an entry in the interface catalogue.

## 12. The audit trail

You should be able to answer "who did what, with which key?" in minutes:

- every change made through an integration is stamped with the integration user, which is another reason never to share one;
- enable message tracking on interfaces that matter;
- keep gateway and route logs for as long as your policy requires;
- run a weekly report of keys by last use, and revoke any key unused for 90 days after checking with its owner.

Synthetic weekly report: 22 keys used this week, 6 used 8–30 days ago, 3 used 31–90 days ago, 4 unused for over 90 days (revoked after owner check).

## 13. Worked example: securing one interface end to end (synthetic)

**The interface.** A stock-replenishment partner reads inventory balances every 30 minutes and writes back expected delivery dates on purchase orders. Before the review it ran on a copied administrator user, with a key set never to expire, sent from a partner server whose certificate chain was incomplete.

**Step 1, identity.** Two integration users created, `INT_STOCK_A` and `INT_STOCK_B`, each in a new security group `INT_STOCK`. The partner continues on the old user while the new set-up is tested.

**Step 2, least privilege.** In test, the group starts empty. The partner's regression collection is run; it fails on reading inventory (not authorised). Read access to a copied inventory structure is granted. It then fails on updating purchase orders. Write access is granted to a copied purchase order structure that exposes only the PO number, line, and expected delivery date. Labour, pay and personal fields are absent from both structures. Total time: one afternoon.

**Step 3, keys.** A key is created for `INT_STOCK_A` with a twelve-month expiry and the partner's client certificate attached; the certificate's chain is added to the workspace trust store. The expiry dates of both the key and the certificate go into the catalogue, with alerts at 60 and 30 days.

**Step 4, outbound trust.** The partner is asked to serve its full certificate chain; `openssl s_client -showcerts` confirms the intermediate is now present.

**Step 5, cut over.** The partner switches to `INT_STOCK_A` in its change window. The old administrator key is revoked the next morning; a request with it returns 401, which is logged as evidence.

**Step 6, audit.** The weekly key-usage report now shows the stock interface under its own user, with a known source address and a known owner on both sides.

**Effort.** About two days of your team's time and one partner change window. **Risk removed.** An administrator-level, never-expiring credential on a third-party server.

## 14. Template to download

**Idea for a downloadable template: "Integration key and certificate register" (spreadsheet).** One row per key: partner, integration user (A or B of the rotation pair), owner on both sides, purpose, object structures, created, expires, last used, bound certificate and its expiry, the earlier of the two expiries (calculated), and the date the revocation test returned 401. Conditional formatting flags any key with no expiry, any expiry within 60 and 30 days, and any key unused for 90 days. A second sheet holds the 48-hour response plan from section 1 as a tick list.

## 15. Security review checklist

- [ ] No integration uses MAXAUTH, basic authentication or credentials in URLs.
- [ ] Every key has an owner, purpose and expiry date; none is set to never expire.
- [ ] Every partner has two integration users (A/B) for rotation.
- [ ] Revocation is tested: the old key returns 401.
- [ ] No integration user is an administrator or shared between partners.
- [ ] Security groups are built from zero against the partner's regression test.
- [ ] Object structures exclude fields the partner does not need, especially personal data.
- [ ] Partner certificate chains are complete and their expiries are in the catalogue with 30-day alerts.
- [ ] High-value partners use certificate-bound keys.
- [ ] No secrets in automation scripts; endpoint passwords re-entered or verified after migration.
- [ ] Inbound, outbound and database paths are documented and restricted.
- [ ] File transfers use SFTP; processed files are deleted.
- [ ] AI agents are catalogued integration users with narrow, mostly read-only access.
- [ ] A weekly key-usage report exists and someone acts on it.

## Sources

- IBM, Maximo REST API documentation (authentication, API keys): https://ibm-maximo-dev.github.io/maximo-restapi-documentation/
- IBM, "Introducing Maximo Application Suite 9.2" (announcement, 25 June 2026): https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2
- IBM Docs, What's new in Maximo Manage 9.1: https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mam.doc/overview/c_wn_manage_91.html
- IBM Community, discussion "Alternatives for using MAXAUTH in API calls in MAS9": https://community.ibm.com/community/user/discussion/alternatives-for-using-maxauth-in-api-calls-in-mas9
- IBM Community, question "How to generate Maximo Manage API key programmatically in MAS 9.1 using API": https://community.ibm.com/community/user/question/how-to-generate-maximo-manage-api-key-programmatically-in-mas-91-using-api
- IBM Community blog, "Maximo Integrations in MAS 9.1 and 9.2: What Really Changed" (December 2026), community.ibm.com
- OpenSSL documentation, s_client: https://docs.openssl.org/master/man1/openssl-s_client/

## Disclaimer

General information only. All organisations, keys, users, addresses, certificates and figures are synthetic. Commands and settings are illustrative: confirm behaviour against IBM documentation for your exact release and test in a non-production environment. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.
