# Episode 5 content: What Breaks in Integrations from Maximo 7.6 to Maximo Application Suite 9.
# Source of truth: the live article https://www.scaitechs.com/insights-maximo-integration-upgrade-impact (full text, public + members part).
# Narration = captions. Nothing beyond what the article says; all examples are synthetic.

EP = {
 "name": "Episode05_v1.4", "narration": "Episode05_Narration_v1.2", "version": "1.4", "date": "11 December 2026",
 "title": "What Breaks in Integrations from Maximo 7.6 to Maximo Application Suite 9",
 "series_line": "Maximo Application Suite 9 Integration, Episode 5 of 5.",
 "source": "the article 'What breaks in integrations from Maximo 7.6 to Maximo Application Suite 9' (scaitechs.com, Insights)",
 "hold": 20.0,
 "sections": [
  {"id": "00", "chapter": "Title", "narration":
   "Maximo Application Suite 9 Integration, episode five: what breaks in integrations from Maximo 7.6 to Maximo Application Suite 9.",
   "visual": {"kind": "title", "kicker": "Maximo Application Suite 9 Integration · Episode 5 of 5",
              "title": "What Breaks in Integrations from Maximo 7.6 to Maximo Application Suite 9",
              "subtitle": "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture"}},

  {"id": "01", "chapter": "Hook", "narration":
   "When organisations plan the move from Maximo 7.6 to Maximo Application Suite 9, integrations are rarely the first item on the list. "
   "They often take the longest. Not because the integration framework changes much: object structures, channels and logic carry across. "
   "It is because almost every change happens at the edge of an interface, and every edge has a partner with its own release calendar.",
   "visual": {"kind": "flow", "heading": "Rarely first on the list. Often the longest", "w": 360, "nodes": [
      {"t": "Integration framework", "b": "Object structures, channels and logic carry across", "s": "green", "at": "Not because the integration framework"},
      {"t": "The edge", "b": "Almost every change happens here", "s": "amber", "at": "almost every change happens"},
      {"t": "The partner", "b": "Own priorities and release calendar", "s": "red", "at": "every edge has a partner"}]}},

  {"id": "02", "chapter": "The front door: authentication and URLs", "bar": "Authentication and URLs", "narration":
   "The front door is the change that touches the most partners. In Maximo 7.6, headless clients commonly sent a MAXAUTH header, used basic authentication, or held a session. "
   "In Maximo Application Suite 9, those options are not available for API calls. Users are managed by the suite, "
   "and integration calls use a Manage API key in a header, with OIDC tokens also documented for REST. "
   "IBM's Manage FAQ states that inbound HTTP and SOAP integration also needs an API key, so even interfaces that never used REST are affected. "
   "The URLs change too. Manage is reached through a host name built from the workspace and the suite domain, rather than a fixed application server. "
   "Partner configurations, DNS entries, firewall rules and documentation all need updating, so confirm the exact host names with the platform team. "
   "Clients still using the legacy REST API under /maxrest must be rewritten to the current JSON API at /maximo/api. "
   "Clients using RMI are not supported, and also need rewriting. Flag both early, because the rework sits with the partner.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Authentication: the change that touches the most partners", "end": "The URLs change too", "cols": 2, "items": [
        {"t": "Maximo 7.6", "b": "MAXAUTH header, basic authentication or a session", "s": "grey", "at": "In Maximo 7.6, headless clients"},
        {"t": "Maximo Application Suite 9", "b": "A Manage API key in a header; OIDC tokens also documented for REST", "s": "blue", "at": "integration calls use a Manage API key"},
        {"t": "HTTP and SOAP too", "b": "Inbound integration needs an API key even without REST", "s": "amber", "at": "inbound HTTP and SOAP"}]},
      {"kind": "cards", "heading": "URLs and legacy clients", "start": "The URLs change too", "items": [
        {"t": "New host names", "b": "Workspace and suite domain: partner configuration, DNS, firewalls, documentation", "at": "The URLs change too"},
        {"t": "Legacy /maxrest", "b": "Rewrite to the JSON API at /maximo/api", "s": "red", "at": "Clients still using the legacy"},
        {"t": "RMI clients", "b": "Not supported: rewrite", "s": "red", "at": "Clients using RMI"}]}]}},

  {"id": "03", "chapter": "Inside Manage: custom Java and queues", "bar": "Custom Java and queues", "narration":
   "Inside Manage, custom Java used by integrations, such as processing classes, user exits and handlers, no longer goes into an EAR on an application server. "
   "In Maximo Application Suite, it is packaged in a customisation archive referenced in the Manage configuration, and every change means an operator-driven rebuild. "
   "Review each class, and move the logic to automation scripts where that is practical, which removes the rebuild from future changes. "
   "The WebSphere service integration bus is gone. Queues come from the built-in Liberty JMS provider, an external JMS provider such as IBM MQ, or Kafka. "
   "Recreate the queue configuration, and review how sequential and continuous queues behave. "
   "Then make a plan to drain the old queues at cutover, so that no message is lost or processed twice. "
   "If Kafka is chosen, the operations team needs to learn its differences: messages expire with topic retention rather than being deleted, "
   "and failed messages are skipped through Message Reprocessing.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "flow", "heading": "Custom Java: from EAR to customisation archive", "end": "The WebSphere service integration bus", "w": 360, "nodes": [
        {"t": "Maximo 7.6", "b": "Classes, user exits and handlers in an EAR", "s": "grey", "at": "no longer goes into an EAR"},
        {"t": "Customisation archive", "b": "Every change: an operator-driven rebuild", "s": "amber", "at": "packaged in a customisation archive"},
        {"t": "Automation scripts", "b": "Where practical: no rebuild for future changes", "s": "green", "at": "move the logic to automation scripts"}]},
      {"kind": "cards", "heading": "Queues: the bus is gone", "start": "The WebSphere service integration bus", "items": [
        {"t": "New providers", "b": "Liberty JMS, IBM MQ or Kafka", "s": "blue", "at": "The WebSphere service integration bus"},
        {"t": "Recreate and review", "b": "Queue configuration; sequential and continuous behaviour", "at": "Recreate the queue configuration"},
        {"t": "Drain plan", "b": "No message lost or processed twice at cutover", "s": "amber", "at": "make a plan to drain"},
        {"t": "If Kafka", "b": "Retention instead of deletion; skip failed messages", "at": "If Kafka is chosen"}]}]}},

  {"id": "04", "chapter": "The platform edges", "narration":
   "Then the platform edges. Certificates: partner certificate chains move from the WebSphere trust store to PEM files imported into the Manage workspace configuration. "
   "Collect every chain, import it, and test each outbound endpoint. "
   "Files: file endpoints and the integration global directory move from a server disk to a persistent volume. File-based interfaces usually need redesigning, "
   "with an integration layer or managed file transfer moving files between SFTP and Manage. "
   "Outbound network: calls now leave from OpenShift worker nodes or an egress address, so partners must update their allow-lists, and proxy settings need checking. "
   "Integration users are managed by the suite, stored in the Manage database from version 9.2, and may need a licence entitlement. It is a good moment to replace powerful or shared accounts. "
   "And scheduling and monitoring: cron tasks run in a cron bundle on OpenShift, and monitoring moves from the WebSphere console to OpenShift monitoring and forwarded pod logs, "
   "so alerts and dashboards have to be rebuilt.",
   "visual": {"kind": "cards", "heading": "The platform edges", "cols": 3, "items": [
      {"t": "Certificates", "b": "PEM chains in the Manage workspace; test each endpoint", "at": "Certificates:"},
      {"t": "Files", "b": "Persistent volume: file interfaces usually redesigned", "s": "amber", "at": "Files:"},
      {"t": "Outbound network", "b": "New source addresses: partner allow-lists and proxies", "at": "Outbound network:"},
      {"t": "Integration users", "b": "Managed by the suite, maybe licensed: replace shared accounts", "at": "Integration users are managed"},
      {"t": "Scheduling", "b": "Cron tasks in a cron bundle on OpenShift", "at": "And scheduling and monitoring"},
      {"t": "Monitoring", "b": "Alerts and dashboards rebuilt on the new platform", "s": "amber", "at": "monitoring moves"}]}},

  {"id": "05", "chapter": "Step 1: build the inventory", "bar": "Build the inventory", "narration":
   "Now the assessment, in five steps. Step one: build the inventory. List every client, channel, enterprise service, endpoint, queue, script, cron task and integration user, "
   "from the configuration in each environment, rather than from documentation. "
   "Gateway and web server logs reveal callers that nobody remembers, especially old REST and SOAP clients. "
   "The catalogue fields from episode four are a good structure for it.",
   "visual": {"kind": "window", "title": "Interface inventory (generic mock-up)", "rows": [
      {"t": "INT-004 · Finance purchase orders", "b": "Publish channel · queued · owner named", "at": "List every client"},
      {"t": "INT-011 · Portal service requests", "b": "REST · API key · owner named", "at": "from the configuration in each environment"},
      {"t": "INT-017 · Supplier price file", "b": "File · SFTP · owner named", "at": "rather than from documentation"},
      {"t": "INT-??? · Unknown caller", "b": "Found in gateway logs: old SOAP client", "s": "red", "at": "Gateway and web server logs"}],
      "side": [
        {"t": "Configuration, not documents", "b": "Every environment", "s": "navy", "at": "from the configuration"},
        {"t": "Read the logs", "b": "They reveal callers nobody remembers", "s": "amber", "at": "callers that nobody remembers"}],
      "note": "Synthetic example: invented interface IDs"}},

  {"id": "06", "chapter": "Step 2: rate the impact", "bar": "Rate the impact", "narration":
   "Step two: rate the impact. For each interface, mark which areas apply: authentication method, URL dependency, legacy REST or RMI, custom Java, "
   "queue behaviour, certificates, files, network path and user. "
   "An interface that only needs a new key and URL is low effort. One with custom Java, a file drop and a partner on an old client library is a project of its own.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Nine areas to rate for every interface", "end": "An interface that only needs", "cols": 3, "spot": False, "items": [
        {"t": "Authentication method", "at": "authentication method"}, {"t": "URL dependency", "at": "URL dependency"},
        {"t": "Legacy REST or RMI", "at": "legacy REST or RMI"}, {"t": "Custom Java", "at": "custom Java,"},
        {"t": "Queue behaviour", "at": "queue behaviour"}, {"t": "Certificates", "at": "certificates, files"},
        {"t": "Files", "at": "files, network"}, {"t": "Network path", "at": "network path"}, {"t": "User", "at": "and user"}]},
      {"kind": "cards", "heading": "From low effort to a project of its own", "start": "An interface that only needs", "cols": 2, "spot": False, "items": [
        {"t": "Low effort", "b": "A new key and a new URL", "s": "green", "at": "An interface that only needs"},
        {"t": "A project of its own", "b": "Custom Java + a file drop + an old partner client library", "s": "red", "at": "a project of its own"}]}]}},

  {"id": "07", "chapter": "Steps 3 to 5: partners, tests, rehearsal", "bar": "Partners, tests, rehearsal", "narration":
   "Step three: agree a rework plan with each partner. Most of the work sits outside Manage, so each partner needs a clear list: "
   "new URL, new authentication method with key handover through a vault, new source addresses to allow, certificate changes and test dates. "
   "Partners with long release cycles go first. "
   "Step four: prove it in test. Build a regression suite of REST calls and MIF messages for every interface, including negative cases such as bad data, a wrong key and a partner that is down. "
   "Run it on the upgraded test environment, then again at peak volumes, and keep it: it becomes the smoke test after every later update. "
   "Step five: rehearse the cutover. Decide how queues are drained before the switch, how messages arriving during the window are held, "
   "and whether any interface runs in parallel for a period. Agree a rollback point with each partner, and time the rehearsal, so the real cutover window is based on evidence.",
   "visual": {"kind": "flow", "heading": "Five steps, before the date is fixed", "w": 300, "nodes": [
      {"t": "1. Inventory", "b": "From configuration and logs", "s": "green"},
      {"t": "2. Impact rating", "b": "Nine areas per interface", "s": "green"},
      {"t": "3. Partner plans", "b": "URL, key via vault, addresses, certificates, test dates", "at": "Step three"},
      {"t": "4. Prove in test", "b": "Regression suite with negative cases, then peak volume", "at": "Step four"},
      {"t": "5. Rehearse cutover", "b": "Drain, hold, parallel run, rollback point, timed", "s": "navy", "at": "Step five"}]}},

  {"id": "08", "chapter": "Where the effort usually lands", "bar": "Where the effort lands", "narration":
   "In our experience, the Manage-side changes are rarely the largest part of the work. Creating integration users, issuing keys, importing certificates and recreating queues are well understood tasks. "
   "The effort lands in three places. Partner rework: every partner that used MAXAUTH, basic authentication or the legacy REST API has to change and test its client, on its own timetable. "
   "File-based interfaces, which often need a new transfer design rather than a configuration change. "
   "And custom Java, where each class has to be rewritten as a script, or packaged and rebuilt, and then regression tested. "
   "Some surprises come up repeatedly. Interfaces nobody listed appear in gateway logs during the first test cycle. A partner's allow-list change needs a change request that takes weeks. "
   "A sequential queue that never had errors blocks on the first bad message in test, because error handling was never designed. "
   "And monitoring that used to be someone looking at a console has no equivalent, until alerts are built on the new platform.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Where the effort usually lands", "end": "Some surprises come up", "items": [
        {"t": "Partner rework", "b": "Every MAXAUTH, basic authentication or legacy REST client, on its own timetable", "s": "amber", "at": "Partner rework"},
        {"t": "File-based interfaces", "b": "A new transfer design, not a configuration change", "s": "amber", "at": "File-based interfaces"},
        {"t": "Custom Java", "b": "Rewritten as scripts, or packaged and rebuilt, then regression tested", "s": "amber", "at": "And custom Java"}]},
      {"kind": "cards", "heading": "Surprises that come up repeatedly", "start": "Some surprises come up", "items": [
        {"t": "Unlisted interfaces", "b": "Appear in gateway logs in the first test cycle", "s": "red", "at": "Interfaces nobody listed"},
        {"t": "Slow allow-lists", "b": "A partner change request that takes weeks", "s": "red", "at": "A partner's allow-list"},
        {"t": "Blocked sequential queue", "b": "Error handling was never designed", "s": "red", "at": "A sequential queue"},
        {"t": "Monitoring gap", "b": "No console to look at until alerts are built", "s": "red", "at": "And monitoring"}]}]}},

  {"id": "09", "chapter": "A checklist for the plan", "bar": "The checklist", "narration":
   "A checklist for the plan. Inventory complete for every environment, with owners named. Authentication known for every client, with MAXAUTH, basic and legacy REST clients flagged. "
   "API keys planned per partner, with expiry and rotation. New URLs communicated, and DNS and firewall changes raised. "
   "Custom Java converted to scripts or packaged. Queue provider configured, and a drain plan written. Certificate chains imported and tested. "
   "File interfaces redesigned. Egress addresses agreed, and allow-lists updated. Unsupported clients rewritten. "
   "Tracking, reprocessing and purge settings reapplied. Regression suite passed, including at peak volume. Monitoring rebuilt. "
   "And rollback and parallel-run plans agreed with each partner. "
   "Check IBM's release notes for the exact fix pack you are targeting, too. Fix packs change details, and the release notes are the authority.",
   "visual": {"kind": "check", "heading": "A checklist for the plan", "items": [
      {"t": "Inventory, owners named", "at": "Inventory complete"},
      {"t": "Authentication known; old clients flagged", "at": "Authentication known"},
      {"t": "API keys per partner, expiry, rotation", "at": "API keys planned"},
      {"t": "URLs communicated; DNS, firewalls raised", "at": "New URLs communicated"},
      {"t": "Custom Java converted or packaged", "at": "Custom Java converted"},
      {"t": "Queue provider configured; drain plan", "at": "Queue provider configured"},
      {"t": "Certificate chains imported and tested", "at": "Certificate chains"},
      {"t": "File interfaces redesigned", "at": "File interfaces redesigned"},
      {"t": "Egress agreed; allow-lists updated", "at": "Egress addresses"},
      {"t": "Unsupported clients rewritten", "at": "Unsupported clients"},
      {"t": "Tracking, reprocessing, purge reapplied", "at": "Tracking, reprocessing"},
      {"t": "Regression suite passed at peak volume", "at": "Regression suite passed"},
      {"t": "Monitoring rebuilt", "at": "Monitoring rebuilt"},
      {"t": "Rollback and parallel runs agreed", "at": "And rollback"}]}},

  {"id": "10", "chapter": "Running old and new side by side", "bar": "Parallel runs", "narration":
   "For high-risk interfaces, a short parallel run reduces the pressure on the cutover weekend. "
   "Outbound, a publish channel on the new platform can send to a partner's test endpoint while the Maximo 7.6 system still serves production, "
   "so the partner sees real message shapes and volumes before the switch. "
   "Inbound, a partner can point a copy of its client at the upgraded test environment with production-like data, and compare results record by record. "
   "Neither replaces the regression suite, but both catch mapping and authentication problems that synthetic tests miss.",
   "visual": {"kind": "cards", "heading": "Running old and new side by side", "cols": 2, "items": [
      {"t": "Outbound parallel run", "b": "New publish channel to the partner's test endpoint while Maximo 7.6 serves production", "s": "blue", "at": "Outbound, a publish channel"},
      {"t": "Inbound parallel run", "b": "A copy of the partner client against upgraded test, compared record by record", "s": "blue", "at": "Inbound, a partner"},
      {"t": "Not a replacement", "b": "The regression suite still runs", "s": "grey", "at": "Neither replaces"},
      {"t": "What it catches", "b": "Mapping and authentication problems synthetic tests miss", "s": "green", "at": "both catch mapping"}]}},

  {"id": "11", "chapter": "How we approach it", "bar": "Our approach", "narration":
   "We run the inventory and impact rating early, ideally before the upgrade plan is fixed, because the partner rework list often sets the critical path. "
   "We then agree the rework plan with each partner, build the regression suite on the first upgraded test environment, and use each rehearsal to shorten the cutover window. "
   "By the time the date is booked, every interface has a known owner, change, test and fallback.",
   "visual": {"kind": "check", "heading": "By the time the date is booked", "items": [
      {"t": "Inventory and impact rating, before the plan is fixed", "at": "We run the inventory"},
      {"t": "A rework plan and test date per partner", "at": "agree the rework plan"},
      {"t": "A regression suite on the first upgraded test environment", "at": "build the regression suite"},
      {"t": "Every interface: owner, change, test and fallback", "s": "navy", "at": "every interface has a known owner"}]}},

  {"id": "12", "chapter": "Next", "narration":
   "The full article, with the assessment checklist, is at scaitechs.com, in Insights. That completes the series. "
   "Every episode is in the playlist, starting from episode zero. Subscribe for the next series. Thanks for watching.",
   "visual": {"kind": "end", "title": "What Breaks in Integrations from Maximo 7.6 to Maximo Application Suite 9",
              "subtitle": "Read the full article at www.scaitechs.com/insights",
              "next": "Watch the whole series in the playlist, from Episode 0"}},
 ]}
