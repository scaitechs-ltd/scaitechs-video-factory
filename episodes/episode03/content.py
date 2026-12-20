# Episode 3 content v2.0: Secure Data Exchange for Maximo and Maximo Application Suite.
# Source: long-video script v2.0 for the article "Secure Data Exchange for Maximo and Maximo Application Suite" (scaitechs.com, Insights).
# Narration = captions. Presenter-free: presenter lines are narration, challenger questions are spoken by the narrator and shown as cards.
# All keys, hosts and examples are synthetic.

EP = {
 "name": "Episode03_v2.0", "narration": "Episode03_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
 "title": "Secure Data Exchange for Maximo and Maximo Application Suite",
 "series_line": "Maximo Application Suite 9 Integration, Episode 3 of 5.",
 "source": "Episode 3 script v2.0, from the article 'Secure Data Exchange for Maximo and Maximo Application Suite' (scaitechs.com, Insights)",
 "hold": 20.0,
 "sections": [
  {"id": "00", "chapter": "Title", "narration":
   "Maximo Application Suite 9 Integration. Episode three: secure data exchange.",
   "visual": {"kind": "title", "kicker": "Maximo Application Suite 9 Integration · Episode 3 of 5",
              "title": "Secure Data Exchange for Maximo and Maximo Application Suite",
              "subtitle": "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture"},
   "notes": "Title card (house style). Narrator reads the title."},

  {"id": "01", "chapter": "The findings are never exotic", "bar": "Never exotic", "narration":
   "When we review the security of an integration estate, the findings are almost never exotic. "
   "An integration user copied from an administrator. A key that never expires. A certificate nobody tracks. A file left on a shared drive. "
   "Integrations move critical asset data under accounts nobody signs in with, which makes them easy to forget. "
   "And moving to Maximo Application Suite 9 changes almost every mechanism they rely on: authentication, certificates, network paths, logs and file locations. "
   "A question we often hear: isn't security the platform team's job? "
   "The platform team secures the platform. Who each interface runs as, what it can reach, and where its key lives: that's an integration design decision.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "The findings are almost never exotic", "end": "A question we often hear", "cols": 4, "spot": False, "items": [
        {"t": "Copied administrator", "b": "Integration user that can reach everything", "s": "red", "at": "An integration user copied"},
        {"t": "Key never expires", "b": "No rotation, no owner", "s": "red", "at": "A key that never expires"},
        {"t": "Untracked certificate", "b": "Nobody knows when it runs out", "s": "red", "at": "A certificate nobody tracks"},
        {"t": "File on a shared drive", "b": "Data left in the open", "s": "red", "at": "A file left on a shared drive"}],
        "note": "Synthetic examples"},
      {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "spot": False, "items": [
        {"t": "Isn't security the platform team's job?", "b": "", "s": "blue", "at": "isn't security the platform team's job"},
        {"t": "An integration design decision", "b": "Who each interface runs as, what it can reach, where its key lives", "s": "navy", "at": "Who each interface runs as"}]}]}},

  {"id": "02", "chapter": "The reference picture", "narration":
   "The principle is simple. Partners never reach Manage directly. An API gateway handles partner authentication, quotas and allow-lists. "
   "An integration layer handles file transfer, mapping and retries. Manage sees a small number of well-defined integration users. "
   "Outbound calls leave through a known path. And every component sends its logs to one place. "
   "Each control in this episode is simple on its own. The value comes from applying all of them, consistently, to every interface.",
   "visual": {"kind": "flow", "heading": "Partners never reach Manage directly", "w": 320, "nodes": [
      {"t": "Partner", "b": "Never calls Manage directly", "s": "grey", "at": "Partners never reach Manage"},
      {"t": "API gateway", "b": "Authentication, quotas, allow-lists", "s": "blue", "at": "An API gateway handles"},
      {"t": "Integration layer", "b": "File transfer, mapping, retries", "s": "blue", "at": "An integration layer handles"},
      {"t": "Manage", "b": "A few well-defined integration users", "s": "navy", "at": "Manage sees a small number"}],
      "band": {"t": "One known outbound path · every log in one place", "b": "Apply every control, consistently, to every interface", "s": "dashed", "at": "Outbound calls leave through"}}},

  {"id": "03", "chapter": "TLS and certificate trust", "bar": "TLS and certificates", "narration":
   "Every hop should use TLS 1.2 or higher, including connections that never leave the corporate network. "
   "Inbound, TLS terminates at the OpenShift route, or at a gateway in front of it, with certificates the platform team manages. "
   "Outbound is where teams get caught. The WebSphere trust store of Maximo 7.6.1 no longer exists. "
   "Instead, IBM documents importing trusted certificates through the Manage tile of the workspace configuration. "
   "The format must be PEM, and each alias must be unique within the workspace. "
   "Import the full chain the partner presents: intermediate and root, as well as the leaf. "
   "In one synthetic example, a team imported only the leaf. The partner renewed under a new intermediate over a weekend, "
   "and every outbound call failed on Monday morning. "
   "Name each alias for whose it is and when it expires, record the expiry in the interface catalogue, and alert thirty to sixty days ahead. "
   "A question we often hear: when a script throws a certificate error, can we just trust everything for now? "
   "Never. Trust-all code removes the very protection TLS exists to provide. Fix the chain instead.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "flow", "heading": "Outbound trust in Maximo Application Suite 9", "end": "Import the full chain", "nodes": [
        {"t": "Suite administration", "b": "Workspaces", "at": "IBM documents importing"},
        {"t": "Manage tile", "b": "Update configuration", "at": "the Manage tile"},
        {"t": "Imported certificates", "b": "Add alias, paste PEM", "at": "The format must be PEM"},
        {"t": "Apply changes", "b": "Each alias unique in the workspace", "s": "green", "at": "each alias must be unique"}],
        "band": {"t": "TLS 1.2 or higher on every hop", "b": "Including connections that never leave the corporate network", "s": "dashed", "at": "Every hop should use"}},
      {"kind": "cards", "heading": "Import the full chain", "start": "Import the full chain", "end": "A question we often hear", "cols": 3, "items": [
        {"t": "Leaf only", "b": "Partner renews under a new intermediate: Monday 06:00, handshake failed", "s": "red", "at": "a team imported only the leaf"},
        {"t": "Full chain", "b": "Leaf, intermediate and root", "s": "green", "at": "intermediate and root"},
        {"t": "Track expiry", "b": "Alias names owner and expiry; alert 30 to 60 days ahead", "s": "navy", "at": "Name each alias"}],
        "note": "Synthetic example"},
      {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "spot": False, "items": [
        {"t": "Trust everything for now?", "b": "When a script throws a certificate error", "s": "blue", "at": "can we just trust everything"},
        {"t": "Never", "b": "Trust-all code removes the protection TLS exists to provide. Fix the chain", "s": "red", "at": "Never. Trust-all code"}]}]}},

  {"id": "04", "chapter": "API keys and rotation", "bar": "API keys and rotation", "narration":
   "In Maximo Application Suite, the Manage API is usually called with an API key. "
   "It's a bearer secret: anyone holding it acts as that user, with that user's permissions. "
   "IBM's documentation says keys are encrypted at storage by default, can be sent as a header or a query parameter, "
   "and recommends the header for security reasons. Expiry is set when the key is created, and minus one means it never expires. "
   "Four rules apply. One integration user and one key per partner and purpose, never shared. "
   "An expiry on every key, with the rotation date in the operations calendar. "
   "Storage only in a vault: never in Git, email, tickets or spreadsheets. "
   "And a written revocation runbook: delete the key, confirm a 401, issue a new key, and tell the partner. "
   "Here's the catch. Each user can have only one key, so rotating in place leaves a gap while the partner switches. "
   "Avoid it with two integration users per partner, identical in security, and alternate between them. "
   "In one synthetic example, a partner used a single key that never expired, for four years. "
   "It sat in a configuration file and an old email. When the partner changed supplier, nobody could say who still held it. "
   "The fix took an afternoon: revoke, confirm the 401, and move the partner behind the gateway with two rotating users. "
   "A question we often hear: what about keys passed in the URL? They're easier to test. "
   "They're also easier to leak. URLs end up in proxy logs and monitoring tools. Header only.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Four rules for API keys", "end": "Here's the catch", "items": [
        {"t": "One user, one key", "b": "Per partner and purpose, never shared", "at": "One integration user and one key"},
        {"t": "Expiry on every key", "b": "Rotation date in the operations calendar", "at": "An expiry on every key"},
        {"t": "Vault only", "b": "Never in Git, email, tickets or spreadsheets", "at": "Storage only in a vault"},
        {"t": "Revocation runbook", "b": "Delete, confirm 401, issue new key, tell the partner", "s": "navy", "at": "a written revocation runbook"}],
        "note": "Keys: bearer secrets, encrypted at storage, header recommended, expiry -1 = never expires"},
      {"kind": "flow", "heading": "Zero-gap rotation with two users", "start": "Here's the catch", "end": "In one synthetic example", "nodes": [
        {"t": "D-14", "b": "Create key for user B", "at": "Each user can have only one key"},
        {"t": "D-7", "b": "Gateway switches to user B", "at": "two integration users per partner"},
        {"t": "D", "b": "Delete key of user A, check 401", "s": "amber", "at": "identical in security"},
        {"t": "D+1", "b": "Record, set next date", "s": "green", "at": "alternate between them"}]},
      {"kind": "cards", "heading": "One key, no expiry, four years", "start": "In one synthetic example", "cols": 3, "items": [
        {"t": "The finding", "b": "One key, never expired, in a config file and an old email", "s": "red", "at": "a single key that never expired"},
        {"t": "The fix", "b": "Revoke, confirm 401, gateway with two rotating users", "s": "green", "at": "The fix took an afternoon"},
        {"t": "Keys in the URL?", "b": "Easier to leak: proxy logs, monitoring tools. Header only", "s": "navy", "at": "keys passed in the URL"}],
        "note": "Synthetic example"}]}},

  {"id": "05", "chapter": "Least-privilege integration users", "bar": "Least privilege", "narration":
   "Integration users created by copying an administrator can read and change everything, at every site. "
   "Instead, create a security group per interface or partner. Grant only the object structures and actions it needs, restricted to the relevant sites. "
   "Use object structure authorisation, so you can grant read, insert or save on that structure without exposing any application. "
   "No access to administrative object structures such as API keys, users, security groups or system properties. "
   "Data restrictions on sensitive fields the integration must never read. No user interface access where it can be avoided. "
   "And a quarterly access review, plus an immediate one when a partner relationship ends. "
   "One more point: how integration users count for licensing depends on your terms, so confirm with the licence owner before creating them in bulk. "
   "In another synthetic review, a helpdesk integration user had been copied from an administrator to get it working. "
   "A test call with its key read labour pay rates, and created a security group. "
   "The new design granted two object structures, two sites and nothing administrative, and ran in parallel for a week before the old user was disabled.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Copied administrator or least privilege?", "end": "No access to administrative", "cols": 2, "items": [
        {"t": "Copied from MAXADMIN", "b": "All applications · all sites", "s": "red", "at": "Integration users created by copying"},
        {"t": "INT_PARTA", "b": "2 object structures · 2 sites · object structure authorisation", "s": "green", "at": "create a security group per interface"}]},
      {"kind": "check", "heading": "Least-privilege checklist", "start": "No access to administrative", "end": "In another synthetic review", "items": [
        {"t": "No administrative object structures", "at": "No access to administrative"},
        {"t": "Data restrictions on sensitive fields", "at": "Data restrictions"},
        {"t": "No user interface access", "at": "No user interface access"},
        {"t": "Quarterly access review", "at": "a quarterly access review"},
        {"t": "Licensing: confirm with the licence owner", "s": "amber", "at": "how integration users count for licensing"}]},
      {"kind": "flow", "heading": "A helpdesk integration user (synthetic)", "start": "In another synthetic review", "nodes": [
        {"t": "Copied admin", "b": "To get it working", "s": "red", "at": "copied from an administrator to get it working"},
        {"t": "Test call", "b": "Read pay rates, created a security group", "s": "red", "at": "A test call with its key"},
        {"t": "New design", "b": "Two structures, two sites, nothing administrative", "s": "green", "at": "The new design granted"},
        {"t": "Parallel week", "b": "Then the old user disabled", "s": "navy", "at": "ran in parallel for a week"}]}]}},

  {"id": "06", "chapter": "OAuth, gateways and secrets", "bar": "OAuth, gateways, secrets", "narration":
   "Partners increasingly ask for OAuth or mutual TLS. The cleanest answer is to let the gateway speak their language, and speak API keys to Manage. "
   "With a gateway, the partner gets short-lived tokens from your identity provider. "
   "The gateway checks the token and the quota, then calls Manage with that partner's key from its own vault. "
   "The Manage key never leaves your control, and you can revoke one partner without touching the others. "
   "When a partner presents a client certificate, validate it at the gateway too. "
   "Secrets drift. End point passwords end up in scripts, SFTP keys on shared drives. "
   "Store each secret once and inject it where it's needed. Mark end point password properties as encrypted. "
   "Platform credentials are OpenShift secrets managed by the operators, often synchronised from an external vault. "
   "And keep a secrets inventory per interface.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Where does the Manage key live?", "end": "Secrets drift", "cols": 3, "items": [
        {"t": "Partner holds the key", "b": "Key lives with the partner", "s": "amber", "at": "speak API keys to Manage"},
        {"t": "Gateway with OAuth", "b": "Short-lived tokens; key in the gateway vault", "s": "green", "at": "short-lived tokens"},
        {"t": "Gateway with mutual TLS", "b": "Client certificate validated; key in the gateway vault", "s": "green", "at": "presents a client certificate"}]},
      {"kind": "cards", "heading": "Secrets drift: store once, inject where needed", "start": "Secrets drift", "items": [
        {"t": "Drift", "b": "End point passwords in scripts, SFTP keys on shared drives", "s": "red", "at": "End point passwords end up"},
        {"t": "Store once, inject", "b": "End point password properties encrypted", "at": "Store each secret once"},
        {"t": "Platform credentials", "b": "OpenShift secrets, often synchronised from a vault", "at": "Platform credentials"},
        {"t": "Secrets inventory", "b": "Per interface", "s": "navy", "at": "keep a secrets inventory"}]}]}},

  {"id": "07", "chapter": "Payloads, files and logs", "bar": "Payloads, files and logs", "narration":
   "Object structures copied from the shipped ones expose far more than a partner needs, often names, phone numbers or labour rates. "
   "Build interface-specific structures with only the fields required, and classify each field. "
   "Mask payloads in logs, and never copy production data to test without masking it. "
   "For files, use SFTP with key-based authentication and a separate account per partner. "
   "Encrypt and sign confidential files with PGP outside Manage, check a checksum, detect duplicates, and quarantine failures. "
   "In Maximo Application Suite, file end points use a persistent volume, so an integration layer usually moves files between SFTP and Manage. "
   "And logs. Pod logs vanish on restart unless they're forwarded. "
   "Set up forwarding before go-live, use a correlation ID on every REST call, and switch on Message Tracking where a dispute is likely.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "window", "title": "Field classification (synthetic)", "end": "For files, use SFTP", "rows": [
        {"t": "wonum", "b": "Internal", "s": "green", "at": "Object structures copied"},
        {"t": "actual labour cost", "b": "Confidential", "s": "amber", "at": "classify each field"},
        {"t": "reported-by phone", "b": "Personal: mask in logs", "s": "amber", "at": "Mask payloads in logs"},
        {"t": "pay rate", "b": "Excluded from the structure", "s": "red", "at": "only the fields required"}],
        "side": [{"t": "Never copy production to test", "b": "Without masking it", "s": "navy", "at": "never copy production data"}]},
      {"kind": "flow", "heading": "Secure file transfer", "start": "For files, use SFTP", "end": "And logs", "nodes": [
        {"t": "Partner SFTP", "b": "Key-based, one account per partner", "at": "For files, use SFTP"},
        {"t": "Integration layer", "b": "PGP decrypt, verify, checksum, duplicate check", "at": "Encrypt and sign"},
        {"t": "Persistent volume", "b": "File end points", "at": "persistent volume"},
        {"t": "Manage", "b": "Failures quarantined", "s": "green", "at": "an integration layer usually moves files"}]},
      {"kind": "cards", "heading": "Logs that survive a restart", "start": "And logs", "cols": 3, "items": [
        {"t": "Forward pod logs", "b": "Set up before go-live", "s": "red", "at": "Pod logs vanish"},
        {"t": "Correlation ID", "b": "On every REST call", "at": "a correlation ID"},
        {"t": "Message Tracking", "b": "Where a dispute is likely", "s": "navy", "at": "switch on Message Tracking"}]}]}},

  {"id": "08", "chapter": "Anti-patterns we find most often", "bar": "Anti-patterns", "narration":
   "The anti-patterns we find most often. An administrator account, or a named person's account, used by an interface. "
   "One key shared by several partners, so you can't revoke one without stopping the others. Keys in URLs. Keys with no expiry and no owner. "
   "Retrying authentication failures in a loop, which floods logs and can look like an attack. "
   "Plain FTP or shared drives for operational or personal data. And production data in test without masking. "
   "None of these needs new technology to fix. Each needs an owner and a routine.",
   "visual": {"kind": "cards", "heading": "Anti-patterns we find most often", "cols": 4, "items": [
      {"t": "Admin or personal account", "b": "Used by an interface", "s": "red", "at": "An administrator account"},
      {"t": "One key, many partners", "b": "Cannot revoke one alone", "s": "red", "at": "One key shared"},
      {"t": "Keys in URLs", "b": "", "s": "red", "at": "Keys in URLs"},
      {"t": "No expiry, no owner", "b": "", "s": "red", "at": "Keys with no expiry"},
      {"t": "Auth retries in a loop", "b": "Floods logs, looks like an attack", "s": "red", "at": "Retrying authentication failures"},
      {"t": "Plain FTP, shared drives", "b": "For operational or personal data", "s": "red", "at": "Plain FTP"},
      {"t": "Unmasked production data in test", "b": "", "s": "red", "at": "production data in test"},
      {"t": "The fix", "b": "An owner and a routine", "s": "navy", "at": "Each needs an owner"}]}},

  {"id": "09", "chapter": "Security review checklist", "bar": "Checklist", "narration":
   "Let's bring it together. Here's the checklist we'd run against every interface in the catalogue. "
   "A dedicated least-privilege user. One key per partner, with an expiry, in a vault, in the header. Two users for zero-gap rotation. "
   "A rehearsed revocation runbook. Partner authentication at the gateway. TLS on every hop, full chains imported, expiry alerts set. "
   "Known egress paths. Masked payloads, forwarded logs, correlation IDs. Secure file transfer. And a quarterly access review. "
   "A question we often hear: where would you start on Monday? "
   "List every key, who holds it and when it expires. Most estates can't answer that on the first day.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "check", "heading": "Security review checklist", "end": "A question we often hear", "items": [
        {"t": "Dedicated least-privilege user", "at": "A dedicated least-privilege user"},
        {"t": "One key per partner: expiry, vault, header", "at": "One key per partner"},
        {"t": "Two users for zero-gap rotation", "at": "Two users for zero-gap"},
        {"t": "Rehearsed revocation runbook", "at": "A rehearsed revocation runbook"},
        {"t": "Partner authentication at the gateway", "at": "Partner authentication at the gateway"},
        {"t": "TLS on every hop, full chains, expiry alerts", "at": "TLS on every hop"},
        {"t": "Known egress paths", "at": "Known egress paths"},
        {"t": "Masked payloads, forwarded logs, correlation IDs", "at": "Masked payloads"},
        {"t": "Secure file transfer", "at": "Secure file transfer"},
        {"t": "Quarterly access review", "at": "And a quarterly access review"}]},
      {"kind": "cards", "heading": "Where to start on Monday", "start": "A question we often hear", "cols": 2, "spot": False, "items": [
        {"t": "Where would you start?", "b": "", "s": "blue", "at": "where would you start on Monday"},
        {"t": "List every key", "b": "Who holds it and when it expires", "s": "navy", "at": "List every key"}]}]}},

  {"id": "10", "chapter": "Close", "narration":
   "Partners never reach Manage directly. Every key has an owner and an expiry. Import the full chain. "
   "The full article, with the rotation runbook and the review checklist, is at scaitechs.com, in Insights. "
   "Next in the series, episode four: lightweight integration governance. "
   "Thanks for watching. The voice in this video is AI-generated. "
   "Examples are synthetic; always validate with the vendor's documentation and your own testing.",
   "visual": {"kind": "end", "title": "Secure Data Exchange",
              "subtitle": "Read the full article at www.scaitechs.com/insights",
              "next": "Episode 4: Lightweight Integration Governance"},
   "notes": "End card: title, article link, next episode, author block. Disclaimer spoken. 20 s hold for YouTube end-screen elements."},
 ]}
