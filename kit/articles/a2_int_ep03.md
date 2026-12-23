---
title: Secure Data Exchange for Maximo Application Suite 9: Keys, Certificates and Users
lead: Close the most common security gaps in Maximo integrations before a review finds them. You will learn how to manage API keys from request to revocation, change them without an outage, fix certificate failures, and give each partner and AI agent only the access it needs.
theme: maximo
photo: network
---
## The Key Nobody Owns

:::case
{"title":"A Four-Year-Old Key, Used Every Night","what":"A security review finds an API key that never expires. It belongs to an administrator and is used at 02:00 every night, from two addresses. Nobody can identify one of them.","why":"A reporting project created the key and pasted it into a script on a shared server. The project ended, the person moved on, and the script kept running.","fix":"The team narrowed the access, revoked the old key and gave every remaining key an owner. This finding is very common."}
:::

Because the key belonged to an administrator, it could read and change anything. Treat an unknown address as a possible breach: keep the logs, check what the key read or changed, and tell your security and data protection leads at once. Legal reporting periods can be short. The first 48 hours of the technical response are a good template.

:::fig steps
{"title":"The First 48 Hours","alt":"Five steps after finding an unknown key. List every key with its user, creation date, expiry and last use. Keep the logs and block the unknown address at the network edge. Issue a new key on a narrow integration user. Revoke the old key and watch what breaks. Write down an owner for every key that remains.","items":[["list-checks","List every key, its user and last use"],["shield","Keep the logs, block the address"],["key","Issue a new key on a narrow user"],["x","Revoke the old key, watch what breaks"],["user","Name an owner for every key left"]],"hot":3,"hotlabel":"finds hidden users","cols":5}
:::

The list also needs the creation date and the expiry date of each key. In this example, three more keys had no owner. Two were dead. One fed an office dashboard, which went blank and showed the team exactly who to call.

## Find the Callers That Still Send Passwords

Older clients often send a `MAXAUTH` header with `user:password` in Base64. Base64 is an encoding, not encryption. Anyone can read it:

```bash
$ echo 'aW50dXNlcjpTdW1tZXIyMDIx' | base64 -d
intuser:Summer2021        # invented example
```

Maximo Application Suite 9 does not accept MAXAUTH or basic authentication for API calls. Practitioners in the IBM Community confirm that callers must move to API keys. The caller sends the key in a header:

```http
GET /maximo/api/os/mxapiasset?lean=1&oslc.select=assetnum,status&oslc.pageSize=50
apikey: <integration user key>
```

:::fig change
{"title":"From a Password to a Key","alt":"Four differences between Maximo 7.6.1 and Maximo Application Suite 9. The MAXAUTH header becomes the apikey header. Proof of a password becomes possession of a key linked to one user. To stop access, changing the password everywhere becomes revoking one key. Expiry by password policy, if any, becomes a date on the key.","left":"Maximo 7.6.1 (typical)","right":"Maximo Application Suite 9","rows":[["file-code","MAXAUTH header, Base64","file-code","apikey header"],["user","Proves a person's password","key","Proves a key bound to one user"],["repeat","Change the password everywhere","x","Revoke one key"],["hourglass","Password policy, if any","calendar","An expiry date on the key"]]}
:::

Most access logs do not record request headers. You have two ways to find the old callers. Have the proxy record only whether a MAXAUTH or Authorization header is present, never its value, for a short, approved time. Or ask every partner in writing how they authenticate. Also search the logs for credentials in web addresses (`_lid=`, `_lpwd=`). They end up in every proxy log on the way. Change every password that you find there.

## Give Every Key a Beginning and an End

An API key works like cash: anyone who holds it acts as that Manage user.

:::fig chain
{"title":"The Life of an API Key","alt":"Five stations in the life of a key: request, create, bind, rotate and revoke. A request names owners, purpose, object structures and expiry. The key is created for an integration user. It gets an expiry date and, if needed, a certificate. It is rotated before expiry with a second user. It is revoked on the day the purpose ends, and the revocation is tested.","items":[["file-text","Request","owners, purpose, end date"],["user-cog","Create","for an integration user"],["calendar","Bind","expiry and certificate"],["repeat","Rotate","before it expires"],["x","Revoke","and prove it"]],"key":3,"good":"**Old key returns 401.** It is really closed.","bad":"**Expiry set to -1.** The key never ends."}
:::

- **Request.** Name an owner on both sides, the purpose, the object structures needed and the expiry date.
- **Create.** Use an integration user, never a person and never an administrator. System properties can stop administrators from creating keys for powerful system accounts.
- **Bind.** Since Manage 9.1, a key can have an expiry date and time, and an X.509 certificate.
- **Store.** Keep keys only in a vault, never in Git, email, tickets or spreadsheets. Keep encryption of stored keys switched on.

You can create keys on screen or through the API. Community examples use the `MXAPIAPIKEY` object structure with `x-method-override: SYNC`.

:::warn
Many examples set `"expiration": -1`, which means never. Do not copy that line. Set a real expiry date, in the format that your release expects.
:::

### Change a Key Without an Outage

IBM's REST API documentation describes one API key for each user. So keep two integration users for each partner, A and B, with the same rights.

| Week | Action | Partner uses |
|---|---|---|
| 0 | The partner runs on user A | A |
| 1 | Create a key for user B | A |
| 2 | The partner switches in its own change window. Both keys work | B |
| 3 | Revoke the key of user A | B |
| Next cycle | Go the other way | A |

### Prove That the Old Key Is Dead

After you revoke a key, send one request with it. You want HTTP 401 and an entry in the logs. If the key still works, something keeps it in a cache, or you revoked the wrong key.

```bash
curl -s -o /dev/null -w '%{http_code}\n' -H "apikey: $OLD_KEY" \
  'https://<manage route>/maximo/api/os/mxapiasset?lean=1&oslc.select=assetnum&oslc.pageSize=1'
# expect 401; keep the output and timestamp as evidence in the key register
```

Our short tip on [API keys](/tips-mas-api-keys) has more practical notes.

## Fix the Certificate That Fails on Monday

A partner renews its server certificate on Friday. On Monday, every call from Manage to that partner fails with a TLS handshake error. The usual cause is a missing intermediate certificate, the one that signed the partner's own. Browsers often find it themselves. Server-to-server clients do not.

The WebSphere trust store of Maximo 7.6 no longer exists. In the suite you import certificates in PEM format into the Manage configuration of the workspace.

Check from an approved administration host:

```bash
openssl s_client -connect partner.example.net:443 \
  -servername partner.example.net -showcerts </dev/null
# Look at "Certificate chain": is the issuing intermediate present?
# "Verify return code: 21 (unable to verify the first certificate)" usually means it is not.
```

:::checklist
{"title":"Keep certificates healthy","items":[["network","Ask the partner to send the full certificate chain"],["import","Import the issuing chain into the trusted certificates of the Manage workspace, not only the partner's own"],["bell","Record every expiry date, with an alert 30 to 60 days before"],["scan-search","Test a renewed certificate before the partner switches production"],["lock","Use TLS 1.2 or higher on every hop, also inside the company network"]]}
:::

:::warn
Never use a “trust all” setting in a script to make a certificate error disappear. It removes the protection that TLS gives you.
:::

### Bind Important Keys to a Certificate

From Manage 9.1, a key can carry the caller's certificate. A stolen key alone is then useless. An IBM Community article on the 9.1 and 9.2 integration changes adds three points:

- The Manage workspace must trust the chain of the client certificate.
- The route must pass the client certificate through to Manage.
- The key stops working at the first of the two expiry dates: its own or the certificate's.

**To confirm:** the article names a `certPassthroughRoute: true` setting in the ManageWorkspace resource. We could not find it in IBM's public documentation. Check it in the reference for your release, or with IBM Support, before you rely on it.

Check first which certificate authority the partner will use: many public ones are ending certificates for client authentication, so a private one may be needed. Start with partners that carry money or personal data, and with callers outside your network. Keep both expiry dates in a register.

The other direction is harder. If a partner wants Manage to present a client certificate, we know of no simple setting for each endpoint. Hold that certificate in the gateway or integration layer.

## Build Each Integration User From Zero

The second most common finding is the **copied administrator**. An interface needs only stock balances, but its user is a copy of an administrator. Its key can read every labour rate and change anything.

:::fig stack
{"title":"Three Layers Limit What a Partner Sees","alt":"Three layers of access control. Security group: which object structures the user may read or write, one narrow group per partner, read-only by default. Object structure: which fields leave Manage. Site and organisation: whose data the user can reach. Together they give the partner only the data it needs.","layers":[["users","Security group: what it may read or write","blue"],["filter","Object structure: which fields leave Manage","teal"],["map-pin","Site and organisation: whose data","purple"]],"out":["shield-check","Only what is needed","One narrow group for each partner"]}
:::

On Maximo Application Suite 9, the property `mxe.int.enableosauth` is on by default. Security groups must therefore authorise the object structures used for integration. In 9.2 you manage these permissions on the security group pages of the suite.

**Start from no access in a test environment.** Run the partner's own regression test and grant only what fails, one object structure at a time. Give read access only, unless the test proves that a write is needed. Plan about an afternoon for each partner.

- Give no access to API keys, users, security groups or system properties.
- Leave out pay rates, personal data and free text that the partner does not need.
- Review access every quarter, and at once when a partner relationship ends.
- Integration users may need AppPoints. Confirm the entitlement type with the licence owner first.

:::fig bars
{"title":"One Clean-Up in Six Weeks: What Was Removed","alt":"Bar chart of an invented six-week clean-up without outages. Before the clean-up there were 19 keys without an expiry date, 7 integration users with administrator rights and 3 integration users shared by several partners. After the clean-up all three numbers were zero.","items":[["Keys with no expiry",19,"19",true],["Administrator rights",7,"7",true],["Shared users",3,"3",true]],"why":"All three findings went to zero, with no outage.","note":"Illustrative figures."}
:::

## Look Where Secrets Hide

1. **Automation scripts** with passwords in the code. Move them into endpoint properties, which Manage stores encrypted, or into the secret store of the platform.
2. **Partner code** that still sends MAXAUTH, or keeps your key in a configuration file. Ask each partner in writing where they keep it.
3. **Web addresses** with credentials. Every proxy and server log copies them.
4. **The encryption keys themselves.** Encrypted values, such as endpoint passwords, depend on the encryption keys of the original environment.

:::warn
If the new environment does not have the same encryption keys, Manage cannot read those values and you must enter them again. IBM support notes describe this problem after migration. Check it in the first rehearsal, not on the night of the cutover.
:::

Platform credentials for the database, Kafka and storage are OpenShift secrets. Keep a list for each interface: what the secret is, where it lives, who owns it and how often it changes.

## Send Less Data

TLS protects data on the way. It does not decide what you send, or who holds the key at each end. Service requests often carry names, phone numbers and sometimes health notes. A contractor needs the location and the fault, not the caller's mobile number.

Remove personal fields in the object structure. It is the cheapest data protection control you will ever build. Record the legal basis and the retention period for any personal data. Mask message content in logs, and never copy production data into a test environment without masking it.

## Control the Paths and the Files

:::fig flow
{"title":"With a Gateway, Partners Never Reach Manage Directly","alt":"Reference architecture in three groups. Partners connect with OAuth or certificates, or by SFTP. The edge has a gateway with quotas and address lists, and an integration layer for files, mapping and retries. Manage has narrow integration users, one inbound route and message tracking. The database is never reachable by partners.","groups":[{"title":"Partners","icon":"building-2","color":"grey","items":[["key","OAuth or certificate"],["files","SFTP with key login"]]},{"title":"The edge","icon":"shield-check","color":"blue","items":[["gauge","Gateway: quotas, address lists"],["shuffle","Integration layer: files, mapping"],["file-text","Central logs"]]},{"title":"Manage","icon":"server","color":"teal","items":[["route","One inbound route"],["user-cog","One narrow user for each partner"],["database","Database: never open to partners"]]}]}
:::

- **Inbound.** Use one route into Manage, with partner addresses allowed at the edge. Settings added directly to routes that the suite's operators manage may not survive, so a gateway or load balancer is usually safer. Keep administration paths off the public internet.
- **Outbound.** Use fixed addresses, so partners can add them to their allow list. List every external host that Manage may call.
- **Files.** Use SFTP with key-based logins, not plain FTP, and a separate account for each partner. Delete import and export files after processing, or keep originals only in a protected archive for the agreed period. A forgotten export folder is a breach waiting to happen.
- **Confidential files.** Encrypt and sign them with PGP outside Manage. Refuse any file that fails the check, and process each file only once.
- **Attachments.** The setting `mxe.doclink.securedAttachment` checks access before Manage serves a file. Confirm how it behaves on your release.

A gateway is not required, but it helps larger estates. Partners sign in to it, often with OAuth tokens that expire in minutes. It holds one Manage key for each partner, so Manage still knows who is calling. Without a gateway, narrow users, expiring keys and network allow lists do the same work.

## Treat Every AI Agent Like a Partner

Maximo Application Suite 9.2 adds a Model Context Protocol (MCP) server, so AI agents can read from Manage and act in it. IBM announced it on 25 June 2026. The IBM Community article says that agents sign in with an API key or an access token. Confirm the options for your build.

:::fig quad
{"title":"Four Rules for an AI Agent","alt":"Four rules for AI agents that use Manage. Own identity: its own integration user and key with an expiry. Narrow access: few object structures, read-only until there is a reason to write. Human approval: a person approves anything that closes, cancels or pays. Visible work: logs that someone reads and an entry in the interface catalogue.","items":[["key","Own identity","Its own user and key, with an expiry","blue"],["filter","Narrow access","Read-only until a write is justified","teal"],["user","Human approval","For anything that closes, cancels or pays","coral"],["eye","Visible work","Logs that someone reads, and a catalogue entry","purple"]]}
:::

When an agent must write, for example to raise a service request, open exactly that structure and nothing more.

## Answer Who Did What in Minutes

- Every change through an integration carries the name of the integration user. This is one more reason never to share one.
- Turn on message tracking for the interfaces that matter, with a rule for deleting old records.
- Keep gateway and route logs for as long as your policy requires. Pod logs disappear on restart unless you forward them, so set this up before go-live.
- Do not retry failed logins in a loop. It fills the logs and can look like an attack.
- Run a weekly report of keys by last use.

Keep these routines with your interface catalogue, as described in [lightweight integration governance](/insights-maximo-integration-governance). For the change in sign-in itself, see [moving from MIF to the REST API](/insights-maximo-mif-to-rest-api-sync-async).

:::fig bars
{"title":"Keys by Last Use, in One Weekly Report","alt":"Bar chart of an invented weekly report of keys by last use: 22 keys used this week, 6 used 8 to 30 days ago, 3 used 31 to 90 days ago, and 4 unused for more than 90 days. The last group is revoked after a check with the owner.","items":[["This week",22,"22"],["8 to 30 days ago",6,"6"],["31 to 90 days ago",3,"3"],["Over 90 days ago",4,"4",true]],"why":"Ask the owner, then revoke any key unused for 90 days.","bg":"ice","note":"Illustrative figures."}
:::

## Secure One Interface From Start to Finish

In this invented example, a partner reads stock balances every 30 minutes and writes delivery dates on purchase orders. It ran on a copied administrator with a key that never expired. The partner's certificate chain was incomplete.

:::fig steps
{"title":"Two Days of Work, One Change Window","alt":"Six steps to secure a stock interface. Create users INT_STOCK_A and INT_STOCK_B in a new group. Start with no access and grant only what the partner's test needs. Create a key with a twelve-month expiry and the partner certificate. Ask the partner for the full certificate chain. Switch, then revoke the old key and record the 401. See the interface in the weekly report under its own user.","items":[["users","Two users, one new empty group"],["list-checks","Grant only what the test needs"],["key","Key for 12 months, with certificate"],["network","Partner sends the full chain"],["refresh-cw","Switch, revoke, record the 401"],["chart-line","Check the weekly report"]],"cols":3,"note":"Illustrative example."}
:::

- **Rights.** The test first failed on reading stock, so read access to a copied structure was granted. It then failed on purchase orders. Write access went to a copied structure with only the order number, line and expected delivery date. This took one afternoon.
- **Dates.** The expiry dates of the key and of the certificate went into the catalogue, with alerts at 60 and 30 days.
- **Result.** An administrator key that never expired is no longer on a partner's server.

## Run Your Own Security Review

Keep a register with one row for each key: partner, user A or B, both owners, purpose, object structures, creation date, both expiry dates, last use and the date of the 401 test. Highlight keys with no expiry, keys that expire within 60 or 30 days, and keys unused for 90 days.

:::checklist
{"title":"Security review checklist","items":[["x","No MAXAUTH, basic authentication or credentials in web addresses"],["calendar","Every key has an owner, a purpose and an expiry date"],["repeat","Every partner has two users for key rotation, and revoked keys return 401"],["user-cog","No integration user is an administrator or shared between partners"],["users","Groups start from zero, and structures leave out fields nobody needs"],["network","Certificate chains are complete, with alerts; high-value keys are bound"],["lock","No secrets in scripts; endpoint passwords checked after migration"],["route","Network paths are limited; files use SFTP and are then deleted"],["cpu","AI agents are in the catalogue, with narrow and mostly read-only access"],["chart-line","A weekly key report exists, and someone acts on it"]]}
:::

## Sources

- [IBM, Maximo REST API documentation](https://ibm-maximo-dev.github.io/maximo-restapi-documentation/)
- [IBM, REST API guide: API keys](https://ibm-maximo-dev.github.io/maximo-restapi-documentation/authentication/apikey)
- [IBM, Introducing Maximo Application Suite 9.2](https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2)
- [IBM Docs, what's new in Maximo Manage 9.1](https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mam.doc/overview/c_wn_manage_91.html)
- [IBM Docs, adding trusted certificates to Manage](https://www.ibm.com/docs/en/SSLPL8_cd/com.ibm.mbs.doc/admin_pod/t_add_certs_mas.html)
- [IBM Docs, API Keys application and system properties](https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mif.doc/gp_intfrmwk/c_api_keys_comp.html)
- [IBM, Maximo Manage FAQ](https://ibm-mas-manage.github.io/faq)
- [IBM Support, creating and using REST API keys](https://www.ibm.com/support/pages/creating-and-using-rest-api-keys-secure-application-server-environment)
- [IBM Community, alternatives to MAXAUTH in API calls](https://community.ibm.com/community/user/discussion/alternatives-for-using-maxauth-in-api-calls-in-mas9)
- [IBM Community, creating API keys by program in 9.1](https://community.ibm.com/community/user/question/how-to-generate-maximo-manage-api-key-programmatically-in-mas-91-using-api)
- [IBM Community, client certificates and mutual TLS](https://community.ibm.com/community/user/discussion/mas-9-interface-client-certificate-authentication-mutual-tls)
- IBM Community blog on what really changed in Maximo integrations in 9.1 and 9.2 (December 2026), community.ibm.com
- [Bruno Portaluri, API key authentication for MxLoader](https://bportaluri.com/2021/10/api-key-authentication-mxloader.html)
- [OpenSSL documentation, s_client](https://docs.openssl.org/master/man1/openssl-s_client/)
