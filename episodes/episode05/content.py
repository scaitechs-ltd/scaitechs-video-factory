# Episode 5 content v2.0: What Breaks in Integrations from Maximo 7.6.1.2 to Maximo Application Suite 9.
# Source: long-video script v2.0 for the article "What Breaks in Integrations from Maximo 7.6.1.2 to Maximo Application Suite 9" (scaitechs.com, Insights).
# Narration = captions. Presenter-free: presenter lines are narration, challenger questions are spoken by the narrator and shown as cards.
# All examples are synthetic.

EP = {
 "name": "Episode05_v2.0", "narration": "Episode05_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
 "title": "What Breaks in Integrations from Maximo 7.6.1.2 to Maximo Application Suite 9",
 "series_line": "Maximo Application Suite 9 Integration, Episode 5 of 5.",
 "source": "Episode 5 script v2.0, from the article 'What Breaks in Integrations from Maximo 7.6.1.2 to Maximo Application Suite 9' (scaitechs.com, Insights)",
 "hold": 20.0,
 "sections": [
  {"id": "00", "chapter": "Title", "narration":
   "Maximo Application Suite 9 Integration. Episode five: what breaks in integrations, from Maximo 7.6.1.2 to Maximo Application Suite 9.",
   "visual": {"kind": "title", "kicker": "Maximo Application Suite 9 Integration · Episode 5 of 5",
              "title": "What Breaks in Integrations from Maximo 7.6.1.2 to Maximo Application Suite 9",
              "subtitle": "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture"},
   "notes": "Title card (house style). Narrator reads the title."},

  {"id": "01", "chapter": "Why integrations take longest", "bar": "Why integrations take longest", "narration":
   "When teams plan the move to Maximo Application Suite 9, integrations are rarely first on the list. "
   "They often turn out to be the longest piece of work. And the reason surprises people. "
   "The integration framework itself carries across well. Object structures, channels, enterprise services and processing logic all move. "
   "Almost every change happens at the edge of an interface. And every edge has a partner, with its own priorities and its own release calendar. "
   "A question we often hear: if Manage barely changes, why can't we just test it the week before go-live? "
   "Because the rework sits with partners, and a partner's firewall change alone can take six weeks. Let's walk through what actually breaks.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Manage barely changes; the edges do", "end": "A question we often hear", "cols": 2, "spot": False, "items": [
        {"t": "Carries across", "b": "Object structures, channels, enterprise services, processing logic", "s": "green", "at": "The integration framework itself carries"},
        {"t": "Changes at the edge", "b": "Every edge has a partner, with its own release calendar", "s": "amber", "at": "Almost every change happens at the edge"}]},
      {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "spot": False, "items": [
        {"t": "Test it the week before go-live?", "b": "If Manage barely changes", "s": "blue", "at": "why can't we just test it"},
        {"t": "The rework sits with partners", "b": "A partner's firewall change alone can take six weeks", "s": "navy", "at": "Because the rework sits with partners"}]}]}},

  {"id": "02", "chapter": "The front door: keys and URLs", "bar": "Keys and URLs", "narration":
   "The front door changes for almost every partner. In Maximo 7.6.1.2, headless clients often sent a MAXAUTH header, "
   "used basic authentication, or held a session. In Maximo Application Suite 9, those options are not available for API calls. "
   "Integration calls use a Manage API key in a request header, and for REST, OIDC is also documented. "
   "And here's the line people miss. IBM's Manage FAQ states that inbound HTTP and SOAP integration needs an API key too. "
   "So \"we only use SOAP, so we're not affected\" is exactly the assumption that breaks on day one. "
   "The message body usually stays the same. The authentication, the host and the path change. "
   "The URLs change as well. Manage is reached through a route built from the workspace and the suite domain, not a fixed application server. "
   "Partner configurations, DNS entries, firewall rules and documentation all need updating. "
   "Three client types need a rewrite, not a setting. Legacy REST clients under /maxrest move to the JSON API under /maximo/api. "
   "RMI clients are not supported, and IBM recommends the REST API instead. "
   "And partners that wrote straight into JMS queues need a new route, because the JMS provider now runs inside the cluster. "
   "A question we often hear: how do I find the old callers if nobody documented them? "
   "Search your web server logs for /maxrest, for MAXAUTH, and for login parameters in the URL. "
   "It's often the most valuable hour of the whole assessment.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "window", "title": "Same call, two platforms (synthetic)", "end": "The URLs change as well", "rows": [
        {"t": "Maximo 7.6.1.2:  GET ... with a maxauth header", "b": "Or basic authentication, or a session", "s": "red", "at": "sent a MAXAUTH header"},
        {"t": "Maximo Application Suite 9:  GET /maximo/api/os/mxapiasset", "b": "Header  apikey: <vault>", "s": "green", "at": "Integration calls use a Manage API key"},
        {"t": "\"API Key authentication is required for inbound HTTP/SOAP-based integration to Manage.\"", "b": "IBM Maximo Manage FAQ", "s": "navy", "at": "IBM's Manage FAQ states"}],
        "side": [
        {"t": "\"We only use SOAP\"", "b": "The assumption that breaks on day one", "s": "red", "at": "we only use SOAP"},
        {"t": "Body stays the same", "b": "Authentication, host and path change", "s": "amber", "at": "The message body usually stays"}]},
      {"kind": "cards", "heading": "New URLs, and three clients to rewrite", "start": "The URLs change as well", "end": "A question we often hear", "items": [
        {"t": "New URLs", "b": "<workspace>.manage.<suite-domain>/maximo: confirm with your platform team", "s": "navy", "at": "The URLs change as well"},
        {"t": "/maxrest", "b": "Rewrite to the JSON API under /maximo/api", "s": "amber", "at": "Legacy REST clients"},
        {"t": "RMI", "b": "Not supported: rewrite to REST", "s": "red", "at": "RMI clients are not supported"},
        {"t": "Direct JMS producer", "b": "HTTP, REST API or Kafka instead", "s": "amber", "at": "wrote straight into JMS queues"}]},
      {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "spot": False, "items": [
        {"t": "How do I find undocumented callers?", "b": "", "s": "blue", "at": "how do I find the old callers"},
        {"t": "Search the web server logs", "b": "/maxrest, MAXAUTH, login parameters in the URL", "s": "navy", "at": "Search your web server logs"}]}]}},

  {"id": "03", "chapter": "Inside Manage: Java and queues", "bar": "Java and queues", "narration":
   "Inside Manage, custom Java used by integrations, such as user exits, processing classes and handlers, no longer goes into an EAR on an application server. "
   "It's packaged in a customisation archive, a zip that mirrors the SMP folder, referenced in the Manage configuration. "
   "Every change means a rebuild. So review each class, and move simple mapping logic into automation scripts, "
   "which travel in Migration Manager packages without a rebuild. "
   "The WebSphere service integration bus is gone. Queues now come from the built-in Liberty JMS provider, an external provider such as IBM MQ, or Kafka. "
   "Recreate the queue configuration, and review how sequential and continuous queues behave, because a sequential queue still stops at the first error. "
   "If you choose Kafka, the operations team needs to learn its differences. "
   "Processed messages aren't deleted; they leave the topic when the retention time is exceeded. "
   "A failed message is skipped through Message Reprocessing. So set retention against your service levels, not the default.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Custom Java: redeploy becomes rebuild", "end": "The WebSphere service integration bus", "cols": 3, "items": [
        {"t": "Before", "b": "EAR on WebSphere, redeploy", "s": "grey", "at": "no longer goes into an EAR"},
        {"t": "Now", "b": "Customisation archive mirroring the SMP folder: rebuild", "s": "amber", "at": "packaged in a customisation archive"},
        {"t": "Simpler", "b": "Mapping logic in automation scripts, moved by Migration Manager", "s": "green", "at": "move simple mapping logic"}]},
      {"kind": "cards", "heading": "Queue providers", "start": "The WebSphere service integration bus", "cols": 2, "items": [
        {"t": "WebSphere service integration bus", "b": "Gone", "s": "grey", "at": "is gone"},
        {"t": "Liberty JMS", "b": "Built-in provider", "at": "the built-in Liberty JMS provider"},
        {"t": "External JMS, for example IBM MQ", "b": "Sequential queues still stop at the first error", "at": "an external provider"},
        {"t": "Kafka", "b": "Not deleted when processed; skip failures in Message Reprocessing; set retention", "s": "amber", "at": "If you choose Kafka"}]}]}},

  {"id": "04", "chapter": "The platform edges", "narration":
   "Then the platform edges. Certificates first. Partner chains move from the WebSphere trust store to PEM certificates, "
   "imported in the Manage workspace configuration, each with a unique alias, followed by apply changes. "
   "Collect every chain, import it, and test every outbound end point with a real call. "
   "Files. File end points and the global directory move from a server disk to a persistent volume. "
   "A partner can no longer drop a file on a shared drive. "
   "Most file interfaces need a new design: an integration layer or managed file transfer, reading from SFTP and calling Manage. "
   "Outbound network. Calls now leave from OpenShift worker nodes or an egress address. "
   "Partners must update their allow-lists, and in many organisations that's a formal change with a long lead time. Raise it first. "
   "Integration users are administered through the suite and Manage, and the model has changed between releases, "
   "so confirm it for your exact fix pack. It's also the moment to replace shared or powerful accounts with one least-privilege user per partner. "
   "Finally, cron tasks run in a cron bundle, and monitoring moves to OpenShift and forwarded pod logs. "
   "The habit of someone watching a console has no equivalent until alerts are rebuilt.",
   "visual": {"kind": "cards", "heading": "The platform edges", "cols": 3, "items": [
      {"t": "Certificates", "b": "PEM in the workspace configuration, unique alias, apply changes; test every end point", "at": "Certificates first"},
      {"t": "Files", "b": "Persistent volume: SFTP, integration layer, REST file import", "at": "Files. File end points"},
      {"t": "Outbound network", "b": "New egress addresses: partners update allow-lists. Raise it first", "s": "amber", "at": "Outbound network"},
      {"t": "Integration users", "b": "Model changed across 9.0, 9.1 and 9.2: confirm for your release", "s": "amber", "at": "Integration users are administered"},
      {"t": "Scheduling and monitoring", "b": "Cron bundle, OpenShift, forwarded pod logs; rebuild alerts", "at": "cron tasks run in a cron bundle"}]}},

  {"id": "05", "chapter": "Inventory and impact rating", "bar": "Inventory and impact", "narration":
   "Now the assessment. Five steps, and the first two decide whether your cutover date is realistic. "
   "Step one: build the inventory from the configuration in each environment, not from documentation. "
   "Every client, channel, service, end point, queue, script, cron task and integration user. "
   "The catalogue from episode four gives it a ready structure. "
   "Step two: rate the impact. Score nine areas from nought to three: authentication, URL, legacy REST or RMI, custom Java, queues, "
   "certificates, files, network path, and user. An interface that only needs a new key and URL scores low. "
   "One with a legacy client, a file drop and a partner on old firmware scores high, and becomes a project of its own. "
   "The high scores usually set your critical path. "
   "A question we often hear: what's the most common surprise at this stage? "
   "An interface nobody listed, found in the gateway logs during the first test cycle. Better found now than on cutover weekend.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "check", "heading": "Step one: inventory from configuration", "end": "Step two", "items": [
        {"t": "From the configuration in each environment", "at": "build the inventory"},
        {"t": "Clients, channels, services, end points, queues", "at": "Every client, channel"},
        {"t": "Scripts, cron tasks, integration users, gateway logs", "at": "cron task and integration user"},
        {"t": "Structure: the catalogue from episode four", "s": "navy", "at": "The catalogue from episode four"}]},
      {"kind": "window", "title": "Impact matrix: nine areas, scored 0 to 3 (synthetic)", "start": "Step two", "rows": [
        {"t": "Areas", "b": "Authentication · URL · legacy REST or RMI · custom Java · queues · certificates · files · network · user", "at": "Score nine areas"},
        {"t": "Work order status to mobile partner: 3", "b": "New key and URL only: low", "s": "green", "at": "scores low"},
        {"t": "Fleet telematics, legacy REST: 11", "b": "High: a project of its own", "s": "red", "at": "scores high"},
        {"t": "Stores RMI batch: 11", "b": "High: sets the critical path", "s": "red", "at": "The high scores"}],
        "side": [{"t": "Most common surprise", "b": "An interface nobody listed, found in the gateway logs", "s": "navy", "at": "An interface nobody listed"}]}]}},

  {"id": "06", "chapter": "Partners, tests and the drain plan", "bar": "Partners, tests, drain plan", "narration":
   "Step three: agree a rework plan with each partner. Most of the work sits outside Manage, so each partner gets one page: "
   "the new URLs, the new authentication with the key handed over through a vault, never by email, the source addresses to allow, "
   "certificate changes, test dates and a rollback point. Partners with long release cycles go first. "
   "Step four: prove it in test. A regression suite of REST calls and MIF messages for every interface, including the negative cases: "
   "an old MAXAUTH call that must be refused, a revoked key, bad data, a partner that's down. "
   "Run it again at peak volume, and keep it as the smoke test after every update. "
   "Step five: rehearse the cutover. Hold inbound messages, drain the outbound queues to zero, confirm they're empty, "
   "then enable the new channels and release what was held. "
   "Smoke test within thirty minutes, reconcile tier one interfaces within two hours, and time every rehearsal, so the real window is based on evidence.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Step three: one page per partner", "end": "Step four", "cols": 3, "items": [
        {"t": "New URLs", "b": "Per environment", "at": "the new URLs"},
        {"t": "Key through a vault", "b": "Never by email", "s": "green", "at": "handed over through a vault"},
        {"t": "Addresses to allow", "b": "Egress addresses", "at": "the source addresses to allow"},
        {"t": "Certificate changes", "b": "", "at": "certificate changes"},
        {"t": "Test dates, rollback point", "b": "", "at": "test dates and a rollback point"},
        {"t": "Long release cycles first", "b": "", "s": "navy", "at": "Partners with long release cycles"}]},
      {"kind": "check", "heading": "Step four: regression suite", "start": "Step four", "end": "Step five", "items": [
        {"t": "Valid message for every interface", "at": "A regression suite"},
        {"t": "Old MAXAUTH call refused", "at": "an old MAXAUTH call"},
        {"t": "Revoked key refused", "at": "a revoked key"},
        {"t": "Invalid data · partner down", "at": "bad data"},
        {"t": "Peak volume, then smoke test after every update", "at": "Run it again at peak volume"}]},
      {"kind": "flow", "heading": "Step five: the drain plan", "start": "Step five", "nodes": [
        {"t": "T-4h", "b": "Hold inbound", "at": "Hold inbound messages"},
        {"t": "T-3h", "b": "Drain outbound to zero", "at": "drain the outbound queues"},
        {"t": "T-2h", "b": "Confirm queues empty", "at": "confirm they're empty"},
        {"t": "T0", "b": "Enable channels, release held", "at": "enable the new channels"},
        {"t": "T+30m / T+2h", "b": "Smoke tests, tier one reconciliation", "s": "green", "at": "Smoke test within thirty minutes"}]}]}},

  {"id": "07", "chapter": "Three scenarios", "narration":
   "Three synthetic scenarios. A bus operator listed eleven interfaces. A log search for /maxrest found a twelfth: "
   "a telematics box posting odometer readings every night, with basic authentication and firmware updated twice a year. "
   "Found in week one, it got a small integration layer in front of Manage to buy time. "
   "A housing provider's purchase order queue ran six years without an error. In the first test cycle, one unknown supplier code stopped it, "
   "and forty-one orders waited overnight. That test became a permanent regression case, with an alert on the age of the oldest message. "
   "And a logistics company's finance partner needed six weeks to allow the new egress addresses. "
   "Because the rework pack went out on day one, the change landed two weeks before cutover.",
   "visual": {"kind": "cards", "heading": "Three synthetic scenarios", "cols": 3, "items": [
      {"t": "Bus operator", "b": "11 interfaces listed; a 12th found in the logs. Firmware on a 6-month cycle", "s": "amber", "at": "A bus operator"},
      {"t": "Housing provider", "b": "Six years without an error; one unknown supplier code; 41 orders waiting", "s": "red", "at": "A housing provider"},
      {"t": "Logistics company", "b": "Firewall change, six-week lead time: rework pack on day one", "s": "green", "at": "a logistics company"}],
      "note": "Synthetic scenarios"}},

  {"id": "08", "chapter": "The checklist", "bar": "Checklist", "narration":
   "The checklist for the plan. Inventory from configuration and logs, with owners. MAXAUTH, basic and legacy REST clients flagged. "
   "Keys per partner and per environment. New URLs, DNS and firewall changes raised. Custom Java scripted or packaged. "
   "Queues configured, and a drain plan rehearsed. Certificates imported and tested. File interfaces redesigned. Allow-lists updated. "
   "Kafka retention set. Regression suite passed at peak. Monitoring rebuilt. And the release notes read for your exact fix pack. "
   "A question we often hear: if I only had time for one thing this month? "
   "Send every partner its rework pack. Their calendar, not yours, sets the date.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "check", "heading": "The checklist for the plan", "end": "A question we often hear", "items": [
        {"t": "Inventory from configuration and logs, with owners", "at": "Inventory from configuration"},
        {"t": "MAXAUTH, basic and legacy REST clients flagged", "at": "legacy REST clients flagged"},
        {"t": "Keys per partner and per environment", "at": "Keys per partner"},
        {"t": "New URLs, DNS and firewall changes raised", "at": "New URLs, DNS"},
        {"t": "Custom Java scripted or packaged", "at": "Custom Java scripted"},
        {"t": "Queues configured, drain plan rehearsed", "at": "Queues configured"},
        {"t": "Certificates imported and tested", "at": "Certificates imported"},
        {"t": "File interfaces redesigned · allow-lists updated", "at": "File interfaces redesigned"},
        {"t": "Kafka retention set · regression suite passed at peak", "at": "Kafka retention set"},
        {"t": "Monitoring rebuilt · release notes read", "at": "Monitoring rebuilt"}]},
      {"kind": "cards", "heading": "Only one thing this month?", "start": "A question we often hear", "cols": 2, "spot": False, "items": [
        {"t": "If I only had time for one thing?", "b": "", "s": "blue", "at": "if I only had time"},
        {"t": "Send every partner its rework pack", "b": "Their calendar, not yours, sets the date", "s": "navy", "at": "Send every partner"}]}]}},

  {"id": "09", "chapter": "Close", "narration":
   "Manage barely changes; the edges do. API keys for REST, HTTP and SOAP alike. And partners first, then tests, then the date. "
   "The full article, with the impact matrix, the rework pack and the drain plan, is at scaitechs.com, in Insights. "
   "That completes the series; every episode is in the playlist. "
   "Thanks for watching. The voice in this video is AI-generated. "
   "Examples are synthetic; always validate with the vendor's documentation and your own testing.",
   "visual": {"kind": "end", "title": "What Breaks in Integrations from Maximo 7.6.1.2 to Maximo Application Suite 9",
              "subtitle": "Read the full article at www.scaitechs.com/insights",
              "next": "Watch the whole series in the playlist, from Episode 0"},
   "notes": "End card: title, article link, playlist pointer, author block. Disclaimer spoken. 20 s hold for YouTube end-screen elements."},
 ]}
