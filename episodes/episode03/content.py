# Episode 3 content: Secure Data Exchange for Maximo and Maximo Application Suite.
# Source of truth: the live article https://www.scaitechs.com/insights-maximo-secure-data-exchange (full text, public + members part).
# Narration = captions. Nothing beyond what the article says; all examples are synthetic.

EP = {
 "name": "Episode03_v1.4", "narration": "Episode03_Narration_v1.3", "version": "1.4", "date": "11 December 2026",
 "title": "Secure Data Exchange for Maximo and Maximo Application Suite",
 "series_line": "Maximo Application Suite 9 Integration, Episode 3 of 5.",
 "source": "the article 'Secure data exchange for Maximo and Maximo Application Suite' (scaitechs.com, Insights)",
 "hold": 20.0,
 "sections": [
  {"id": "00", "chapter": "Title", "narration":
   "Maximo Application Suite 9 Integration, episode three: secure data exchange.",
   "visual": {"kind": "title", "kicker": "Maximo Application Suite 9 Integration · Episode 3 of 5",
              "title": "Secure Data Exchange for Maximo and Maximo Application Suite",
              "subtitle": "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture"},
   "notes": "Title card (house style). Narrator reads the title."},

  {"id": "01", "chapter": "Hook", "narration":
   "An integration user copied from an administrator. A key that never expires. A certificate nobody tracks. A file left on a shared drive. "
   "When we review an estate, the findings are rarely exotic. Integrations move critical asset data under accounts nobody signs in with, "
   "which makes them easy to forget.",
   "visual": {"kind": "cards", "heading": "The findings are rarely exotic", "cols": 4, "spot": False, "items": [
      {"t": "Copied administrator", "b": "Integration user that can reach everything", "s": "red", "at": "An integration user copied"},
      {"t": "Key never expires", "b": "No rotation, no owner", "s": "red", "at": "A key that never expires"},
      {"t": "Untracked certificate", "b": "Nobody knows when it runs out", "s": "red", "at": "A certificate nobody tracks"},
      {"t": "File on a shared drive", "b": "Operational data left in the open", "s": "red", "at": "A file left on a shared drive"}],
      "note": "Synthetic example"}},

  {"id": "02", "chapter": "The reference picture", "narration":
   "The principle is simple: partners never reach Manage directly. An API gateway handles partner authentication, quotas and allow-lists. "
   "An integration layer handles file transfer, mapping and retries. Manage sees a small number of well-defined integration users. "
   "Outbound calls leave through a known path, and every component sends its logs to one place. "
   "Each pattern in this episode is simple on its own. The value comes from applying all of them, consistently, to every interface.",
   "visual": {"kind": "flow", "heading": "Partners never reach Manage directly", "w": 320, "nodes": [
      {"t": "Partner", "b": "Never calls Manage directly", "s": "grey", "at": "partners never reach Manage"},
      {"t": "API gateway", "b": "Authentication, quotas, allow-lists", "s": "blue", "at": "An API gateway handles"},
      {"t": "Integration layer", "b": "File transfer, mapping, retries", "s": "blue", "at": "An integration layer handles"},
      {"t": "Manage", "b": "A few well-defined integration users", "s": "navy", "at": "Manage sees a small number"}],
      "band": {"t": "One known outbound path · every log in one place", "b": "Apply every pattern, consistently, to every interface", "s": "dashed", "at": "Outbound calls leave through"}}},

  {"id": "03", "chapter": "Encryption and certificate trust", "bar": "Encryption and certificates", "narration":
   "Every hop should use TLS 1.2 or higher, including connections that stay inside a corporate network. "
   "In Maximo Application Suite, inbound TLS terminates at the OpenShift route, or at a gateway in front of it, using the suite certificates that the platform team manages. "
   "For outbound HTTPS, Manage needs to trust the partner's certificate chain. The WebSphere trust store of Maximo 7.6 no longer exists. "
   "Instead, you import certificates in PEM format into the Manage configuration of the workspace, and the operator updates the pods. "
   "Import the full chain the partner presents: intermediate and root, as well as the leaf. Give each one an alias that says whose it is and when it expires, "
   "and record the expiry date in the interface catalogue, with an alert 30 to 60 days ahead. "
   "On mutual TLS: when a partner presents a client certificate, validate it at the API gateway, and have the gateway call Manage with an API key. "
   "When a partner requires Manage to present a client certificate outbound, hold that certificate in the gateway or integration layer. "
   "Prove any custom approach with the platform team before committing to it. "
   "And never use trust-all settings in scripts to make a certificate error go away. It removes the protection TLS exists to provide.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Encryption and certificate trust", "end": "On mutual TLS", "items": [
        {"t": "TLS 1.2 or higher", "b": "On every hop, inside the corporate network too", "s": "blue", "at": "Every hop should use"},
        {"t": "Inbound", "b": "TLS ends at the OpenShift route or a gateway in front of it", "at": "inbound TLS terminates"},
        {"t": "Outbound trust", "b": "PEM certificates in the Manage workspace configuration", "at": "Instead, you import certificates"},
        {"t": "Full chain, tracked", "b": "Alias with owner and expiry · alert 30 to 60 days ahead", "s": "green", "at": "Import the full chain"}]},
      {"kind": "cards", "heading": "Mutual TLS, and one rule", "start": "On mutual TLS", "items": [
        {"t": "Partner client certificate", "b": "Validated at the API gateway; the gateway calls Manage with an API key", "at": "when a partner presents a client certificate"},
        {"t": "Manage client certificate", "b": "Held in the gateway or integration layer; prove any custom approach first", "s": "amber", "at": "When a partner requires Manage"},
        {"t": "Never trust-all", "b": "It removes the protection TLS exists to provide", "s": "red", "at": "never use trust-all"}]}]}},

  {"id": "04", "chapter": "API key lifecycle and rotation", "bar": "API keys", "narration":
   "An API key is a bearer secret: anyone holding it acts as that Manage user. Four rules apply. "
   "One integration user and one key per partner and purpose, never shared. "
   "An expiry on every key, with the rotation date in the operations calendar. "
   "Storage only in a vault, never in Git, email, tickets or spreadsheets. "
   "And a written revocation runbook: delete the key, confirm a 401, issue a new key, and notify the partner. "
   "Manage allows one key per user, so rotating a key in place means a gap while the partner switches. "
   "Avoid that with two integration users per partner, identical in security, and alternate between them. "
   "Also set the system properties that block keys for powerful system accounts, and keep key encryption at rest switched on. "
   "Only allow externally generated keys where a vault produces them under strict control.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "An API key is a bearer secret: four rules", "end": "Manage allows one key per user", "items": [
        {"t": "1. One per partner", "b": "One integration user and one key per partner and purpose", "at": "One integration user and one key"},
        {"t": "2. Always expires", "b": "Rotation date in the operations calendar", "at": "An expiry on every key"},
        {"t": "3. Vault only", "b": "Never in Git, email, tickets or spreadsheets", "at": "Storage only in a vault"},
        {"t": "4. Revocation runbook", "b": "Delete · confirm a 401 · issue new key · notify partner", "at": "a written revocation runbook"}]},
      {"kind": "cards", "heading": "Rotating without a gap", "start": "Manage allows one key per user", "items": [
        {"t": "User A", "b": "Live key", "s": "green", "at": "two integration users per partner"},
        {"t": "User B", "b": "Identical security · next key", "s": "blue", "at": "identical in security"},
        {"t": "Guard rails", "b": "No keys for system accounts · encryption at rest on · external keys only from a vault", "s": "navy", "at": "Also set the system properties"}],
       "spot": False}]}},

  {"id": "05", "chapter": "Least-privilege integration users", "bar": "Least privilege", "narration":
   "Integration users created by copying an administrator can read and change everything, at every site. "
   "Instead, create a security group per interface or partner that grants only the object structures and signature options the interface needs, "
   "restricted to the relevant sites. Enable the option to use the object structure for authorisation. "
   "You can then grant read, insert or save rights on that structure without exposing any application. "
   "No access to administrative object structures such as API keys, users, security groups or system properties. "
   "Data restrictions on sensitive fields the integration must never read. No start centre, and no user interface access where it can be avoided. "
   "And a quarterly access review, plus an immediate one when a partner relationship ends. "
   "In Maximo Application Suite, integration users are managed like any other user, and from version 9.2 they are stored in the Manage database. "
   "How they count for AppPoints depends on your licence terms, so confirm the entitlement type with the licence owner before you create them in bulk.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Least-privilege integration users", "end": "No access to administrative", "cols": 2, "items": [
        {"t": "Copied administrator", "b": "Reads and changes everything, at every site", "s": "red", "at": "Integration users created by copying"},
        {"t": "Security group per interface", "b": "Only the object structures, signature options and sites needed", "s": "green", "at": "Instead, create a security group"}]},
      {"kind": "check", "heading": "Least-privilege checklist", "start": "No access to administrative", "items": [
        {"t": "No administrative object structures (API keys, users, groups, properties)", "at": "No access to administrative"},
        {"t": "Data restrictions on sensitive fields", "at": "Data restrictions"},
        {"t": "No start centre, no user interface access", "at": "No start centre"},
        {"t": "Quarterly access review, and when a partner leaves", "at": "a quarterly access review"},
        {"t": "Confirm the licence entitlement before creating users in bulk", "s": "amber", "at": "confirm the entitlement type"}]}]}},

  {"id": "06", "chapter": "Secrets handling", "narration":
   "Credentials for outbound end points, Kafka and SFTP tend to drift into automation scripts, plain system properties or spreadsheets. "
   "Store each secret once, and inject it where it is needed. In Manage, mark end point password properties as encrypted, rather than holding them in clear text. "
   "Platform secrets, such as database, Kafka and object storage credentials, are OpenShift secrets managed by the Maximo Application Suite operators, "
   "and many organisations add an external vault synchronised into the cluster. "
   "Keep a secrets inventory per interface: what the secret is, where it lives, who owns it, and how often it rotates.",
   "visual": {"kind": "window", "title": "Secrets inventory (generic mock-up)", "rows": [
      {"t": "INT-012 · SFTP key", "b": "Vault · owner: integration lead · rotates every 90 days", "at": "Keep a secrets inventory"},
      {"t": "INT-018 · Kafka credential", "b": "OpenShift secret · owner: platform team · rotates every 180 days", "at": "what the secret is"},
      {"t": "INT-021 · End point password", "b": "Encrypted property in Manage · owner: Manage administrator", "at": "who owns it"},
      {"t": "INT-034 · Partner API key", "b": "Vault · owner: integration lead · expiry in calendar", "at": "how often it rotates"}],
      "side": [
        {"t": "Store once, inject where needed", "b": "Not in scripts, plain properties or spreadsheets", "s": "red", "at": "tend to drift"},
        {"t": "Encrypted properties", "b": "End point passwords never in clear text", "s": "navy", "at": "mark end point password"},
        {"t": "Platform secrets", "b": "OpenShift secrets, often synced from an external vault", "s": "navy", "at": "Platform secrets"}],
      "note": "Synthetic example: invented interface IDs and owners"}},

  {"id": "07", "chapter": "Payload protection and data minimisation", "bar": "Data minimisation", "narration":
   "Object structures copied from the shipped MXAPI structures expose far more fields than a partner needs, often including names, phone numbers, addresses or labour rates. "
   "Build interface-specific object structures with only the fields required, and classify each field as public, internal, confidential or personal. "
   "On REST, agree explicit field lists in the interface contract. On outbound, exclude fields in the object structure, and blank values per partner where necessary. "
   "Encrypting business fields within a payload in transit is a job for the integration layer. "
   "Record the lawful basis and retention for any personal data in the interface specification, mask payloads in logs, "
   "and never copy production data into test environments without masking it.",
   "visual": {"kind": "cards", "heading": "Send only what the partner needs", "cols": 3, "items": [
      {"t": "Copied MXAPI structure", "b": "Names, phone numbers, addresses, labour rates: far too much", "s": "red", "at": "Object structures copied"},
      {"t": "Interface-specific structure", "b": "Only the fields required", "s": "green", "at": "Build interface-specific"},
      {"t": "Classify every field", "b": "Public · internal · confidential · personal", "at": "classify each field"},
      {"t": "Explicit field lists", "b": "REST contract; outbound exclusions per partner", "at": "On REST, agree explicit"},
      {"t": "Integration layer", "b": "Encrypts business fields in transit", "at": "Encrypting business fields"},
      {"t": "Personal data", "b": "Lawful basis, retention, masked logs, masked test data", "s": "navy", "at": "Record the lawful basis"}]}},

  {"id": "08", "chapter": "Gateways and network paths", "bar": "Gateways and networks", "narration":
   "An API gateway in front of the Manage API gives you partner authentication with OAuth or mutual TLS, quotas, IP allow-lists and consistent logging, "
   "and keeps the Manage API key inside the gateway's vault, rather than at the partner. "
   "Restrict the Manage route itself to private ingress where possible, and keep administrative paths off the public internet. "
   "Agree with the platform team where allow-lists live. Settings added directly to routes that the operators manage may not survive reconciliation, "
   "so a gateway or load balancer is usually the safer place. "
   "For outbound traffic, egress rules should list every external host Manage may call, and an egress proxy or fixed IP gives partners a stable address to allow-list. "
   "Prefer private connectivity to cloud partners where the data is sensitive.",
   "visual": {"kind": "cards", "heading": "Gateways and network paths", "items": [
      {"t": "API gateway", "b": "OAuth or mutual TLS, quotas, IP allow-lists, logging; the key stays in its vault", "s": "blue", "at": "An API gateway in front"},
      {"t": "Private ingress", "b": "Administrative paths off the public internet", "at": "Restrict the Manage route"},
      {"t": "Where allow-lists live", "b": "Gateway or load balancer: route settings may not survive reconciliation", "s": "amber", "at": "Agree with the platform team"},
      {"t": "Egress", "b": "Listed hosts; proxy or fixed IP partners can allow-list", "at": "For outbound traffic"}]}},

  {"id": "09", "chapter": "Auditing and traceability", "bar": "Auditing", "narration":
   "When a partner disputes what was sent, you need evidence. Enable Message Tracking on queued interfaces that matter, with a purge policy. "
   "For REST, generate a correlation ID at the caller, log it at the gateway and the integration layer, and where useful store the partner's reference on the Manage record. "
   "Use electronic audit on business-critical attributes, and rely on the integration user's name in change history to show which changes came through an interface. "
   "Logs in Maximo Application Suite are pod logs, which vanish on restart unless forwarded to a central platform. Set up log forwarding before go-live.",
   "visual": {"kind": "flow", "heading": "Evidence when a partner disputes what was sent", "w": 300, "nodes": [
      {"t": "Caller", "b": "Generates a correlation ID", "at": "generate a correlation ID"},
      {"t": "Gateway", "b": "Logs the ID", "at": "log it at the gateway"},
      {"t": "Integration layer", "b": "Logs the ID", "at": "the integration layer"},
      {"t": "Manage", "b": "Partner reference on the record · Message Tracking · electronic audit", "s": "navy", "at": "Use electronic audit"}],
      "band": {"t": "Pod logs are lost on restart", "b": "Forward them to a central platform before go-live", "s": "amber", "at": "Logs in Maximo Application Suite are pod logs"}}},

  {"id": "10", "chapter": "Secure file transfer", "narration":
   "Many partners still exchange files. Use SFTP with key-based authentication, and a separate, restricted account per partner. "
   "Encrypt and sign confidential files with PGP outside Manage, publish a checksum or manifest per file, "
   "and reject anything that fails decryption, signature or checksum. "
   "Name files with interface, timestamp and sequence. Detect duplicates, so each file is processed once. "
   "Archive originals for the retention period, and quarantine failures. "
   "In Maximo Application Suite, file end points read and write to a persistent volume rather than a server disk, "
   "so an integration layer or managed file transfer service usually moves files between SFTP and Manage.",
   "visual": {"kind": "check", "heading": "Secure file transfer", "items": [
      {"t": "SFTP with keys · one restricted account per partner", "at": "Use SFTP with key-based"},
      {"t": "PGP encrypt and sign outside Manage · checksum or manifest", "at": "Encrypt and sign"},
      {"t": "Reject failed decryption, signature or checksum", "at": "reject anything that fails"},
      {"t": "Name by interface, timestamp, sequence · detect duplicates", "at": "Name files with interface"},
      {"t": "Archive originals · quarantine failures", "at": "Archive originals"},
      {"t": "Persistent volume: an integration layer moves the files", "s": "blue", "at": "file end points read and write"}]}},

  {"id": "11", "chapter": "Anti-patterns we find most often", "bar": "Anti-patterns", "narration":
   "The anti-patterns we find most often. An administrator account, or a named person's account, used by an interface: unlimited access, a broken audit trail, and a failure when that person leaves. "
   "One key shared by several partners, so one partner cannot be revoked without stopping the others. Keys passed in the URL, where they end up in proxy logs and monitoring tools. "
   "Keys that never expire and have no named owner. Retrying authentication failures in a loop, which floods logs and can look like an attack. "
   "Plain FTP or shared drives for files with operational or personal data. And production data copied to test without masking. "
   "None of these needs new technology to fix. Each needs an owner and a routine.",
   "visual": {"kind": "cards", "heading": "Anti-patterns we find most often", "cols": 4, "items": [
      {"t": "Admin or personal account", "b": "Unlimited access, broken audit", "s": "red", "at": "An administrator account"},
      {"t": "Shared key", "b": "Cannot revoke one partner", "s": "red", "at": "One key shared"},
      {"t": "Key in the URL", "b": "Ends up in proxy logs", "s": "red", "at": "Keys passed in the URL"},
      {"t": "Ownerless keys", "b": "Never expire", "s": "red", "at": "Keys that never expire"},
      {"t": "Auth retry loops", "b": "Flood logs, look like an attack", "s": "red", "at": "Retrying authentication"},
      {"t": "Plain FTP, shared drives", "b": "For operational or personal data", "s": "red", "at": "Plain FTP"},
      {"t": "Unmasked test data", "b": "Production copied to test", "s": "red", "at": "production data copied"},
      {"t": "The fix", "b": "An owner and a routine", "s": "green", "at": "Each needs an owner"}]}},

  {"id": "12", "chapter": "How we approach a security review", "bar": "Our approach", "narration":
   "A security review starts from the interface catalogue. We check each interface against these patterns: who the integration user is and what it can reach, "
   "where its key lives and when it expires, which certificates it depends on, what data it carries, how it reaches Manage, and where its logs go. "
   "The output is a per-interface security checklist, a remediation list ranked by exposure, "
   "and documented routines for key rotation, certificate renewal, access review and incident revocation, that the operations team can run on its own.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "A security review, interface by interface", "end": "The output is", "cols": 3, "items": [
        {"t": "Integration user", "b": "Who it is, what it can reach", "at": "who the integration user is"},
        {"t": "Key", "b": "Where it lives, when it expires", "at": "where its key lives"},
        {"t": "Certificates", "b": "Which ones it depends on", "at": "which certificates"},
        {"t": "Data", "b": "What it carries", "at": "what data it carries"},
        {"t": "Path", "b": "How it reaches Manage", "at": "how it reaches Manage"},
        {"t": "Logs", "b": "Where they go", "at": "where its logs go"}]},
      {"kind": "check", "heading": "What good looks like", "start": "The output is", "items": [
        {"t": "A security checklist for every interface", "at": "a per-interface security checklist"},
        {"t": "A remediation list ranked by exposure", "at": "a remediation list"},
        {"t": "Routines: key rotation, certificate renewal, access review, revocation", "at": "documented routines"}]}]}},

  {"id": "13", "chapter": "Next", "narration":
   "The full article is at scaitechs.com, in Insights. Next in the series, episode four: lightweight integration governance. "
   "Subscribe to follow the series. Thanks for watching.",
   "visual": {"kind": "end", "title": "Secure Data Exchange",
              "subtitle": "Read the full article at www.scaitechs.com/insights",
              "next": "Episode 4: Lightweight Integration Governance for Maximo and Maximo Application Suite"}},
 ]}
