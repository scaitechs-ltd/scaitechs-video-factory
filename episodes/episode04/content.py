# Episode 4 content: Lightweight Integration Governance for Maximo and Maximo Application Suite.
# Source of truth: the live article https://www.scaitechs.com/insights-maximo-integration-governance (full text, public + members part).
# Narration = captions. Nothing beyond what the article says; all examples are synthetic.

EP = {
 "name": "Episode04_v1.3", "narration": "Episode04_Narration_v1.1", "version": "1.3", "date": "11 December 2026",
 "title": "Lightweight Integration Governance for Maximo and Maximo Application Suite",
 "series_line": "Maximo Application Suite 9 Integration, Episode 4 of 5.",
 "source": "the article 'Lightweight integration governance for Maximo and Maximo Application Suite' (scaitechs.com, Insights)",
 "hold": 20.0,
 "sections": [
  {"id": "00", "chapter": "Title", "narration":
   "Maximo Application Suite 9 Integration, episode four: lightweight integration governance.",
   "visual": {"kind": "title", "kicker": "Maximo Application Suite 9 Integration · Episode 4 of 5",
              "title": "Lightweight Integration Governance for Maximo and Maximo Application Suite",
              "subtitle": "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture"}},

  {"id": "01", "chapter": "Hook", "narration":
   "Most organisations running Maximo have more interfaces than anyone can list. "
   "Some were never documented. Some were changed by a partner without telling anyone. "
   "Some still run under the account of someone who left years ago. "
   "The fix is not a thick governance manual. It is a small set of artefacts and habits, light enough that teams use them every time.",
   "visual": {"kind": "cards", "heading": "More interfaces than anyone can list", "spot": False, "cols": 3, "items": [
      {"t": "Never documented", "b": "Built for a project, then forgotten", "s": "red", "at": "never documented"},
      {"t": "Changed quietly", "b": "By a partner, without telling anyone", "s": "red", "at": "changed by a partner"},
      {"t": "Orphaned account", "b": "Runs as a person who left years ago", "s": "red", "at": "the account of someone"},
      {"t": "Not a thick manual", "b": "", "s": "grey", "at": "The fix is not"},
      {"t": "Light artefacts and habits", "b": "Used every time", "s": "green", "at": "a small set of artefacts"}],
      "note": "Synthetic example"}},

  {"id": "02", "chapter": "The lifecycle and the catalogue", "bar": "The catalogue", "narration":
   "Every interface moves through the same stages, and every stage updates the catalogue. That is what keeps the catalogue current: "
   "nobody has to audit it separately, because it is the working record. "
   "Keep one catalogue, with one row per interface. A spreadsheet or a wiki table is enough to start; an architecture tool helps later. We group the fields in eight blocks. "
   "Identity and status. Parties and owners. Pattern and trigger. "
   "Manage artefacts, from object structures to integration users. Data classification and volumes. "
   "Security and certificate expiry. Operations, with service levels and alerts. And lifecycle, with review dates and planned retirement. "
   "The catalogue is also the starting point for any upgrade impact assessment.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "flow", "heading": "Every stage updates the catalogue", "end": "Keep one catalogue", "w": 300, "nodes": [
        {"t": "Proposed", "b": "Catalogue row created", "at": "Every interface moves"},
        {"t": "Live", "b": "Specification, owners, monitoring", "at": "every stage updates"},
        {"t": "Deprecated", "b": "Retirement date planned", "at": "keeps the catalogue current"},
        {"t": "Retired", "b": "Row kept as history", "s": "grey", "at": "it is the working record"}]},
      {"kind": "cards", "heading": "One row per interface: eight blocks of fields", "start": "Keep one catalogue", "cols": 4, "items": [
        {"t": "Identity", "b": "ID, name, status, version", "at": "Identity and status"},
        {"t": "Parties", "b": "Systems, owners, partner contact", "at": "Parties and owners"},
        {"t": "Pattern", "b": "Direction, mechanism, trigger", "at": "Pattern and trigger"},
        {"t": "Manage artefacts", "b": "Structures, channels, users", "at": "Manage artefacts, from"},
        {"t": "Data", "b": "Classification, volumes", "at": "Data classification"},
        {"t": "Security", "b": "Auth, key and certificate expiry", "at": "Security and certificate"},
        {"t": "Operations", "b": "Service levels, alerts, reprocessing", "at": "Operations, with"},
        {"t": "Lifecycle", "b": "Review, dependencies, retirement", "at": "And lifecycle, with"}]}]}},

  {"id": "03", "chapter": "One specification template", "bar": "Specification template", "narration":
   "Use the same specification template for every interface, so reviewers know where to look. Ours uses sixteen headings, covering identity, owners, pattern, mapping and payload, security, error handling, ordering and idempotency, monitoring, audit, testing, versioning and sign-off. "
   "Three sections are the ones most often left thin, and they matter most in operation. "
   "Error handling should say which errors are retried, how many times, and what happens after that. "
   "Ordering and idempotency should name the business key the receiver uses, and how it treats duplicates and late messages. "
   "Monitoring should state the alert thresholds, for example any error on a critical interface for more than fifteen minutes. "
   "And keep field mappings as a table attached to the specification, rather than in prose.",
   "visual": {"kind": "cards", "heading": "Sixteen headings, three that are often thin", "items": [
      {"t": "Error handling", "b": "Which errors are retried, how many times, then what", "s": "amber", "at": "Error handling should say"},
      {"t": "Ordering and idempotency", "b": "The business key; duplicates and late messages", "s": "amber", "at": "Ordering and idempotency should"},
      {"t": "Monitoring", "b": "Alert thresholds, e.g. any error on a critical interface for 15 minutes", "s": "amber", "at": "Monitoring should state"}]}},

  {"id": "04", "chapter": "Naming conventions", "narration":
   "Use a short organisation prefix, and avoid the prefixes reserved for product objects, such as MX. "
   "Object structures take the prefix, the system and the object, with a version suffix only when two major versions run in parallel. "
   "Enterprise services, publish channels and invocation channels use the same stem, with a suffix of ES, PC or IC. "
   "End points are named by system and handler type, with the same name in every environment, and only the values differing. "
   "Business Kafka topics carry domain, entity, event and major version. "
   "Integration users and security groups take an INT prefix with the system and purpose, plus A and B suffixes if you rotate keys between two accounts. "
   "And check the field lengths for these names in your own configuration before fixing the convention.",
   "visual": {"kind": "window", "title": "Naming convention (synthetic prefix ACME)", "rows": [
      {"t": "ACME_FIN_PO", "b": "Object structure: prefix, system, object", "at": "Object structures take"},
      {"t": "ACME_FIN_PO_ES · _PC · _IC", "b": "Enterprise service, publish channel, invocation channel", "at": "Enterprise services, publish channels"},
      {"t": "FIN_HTTP", "b": "End point: system and handler type, same name in every environment", "at": "End points are named"},
      {"t": "assets.workorder.changed.v1", "b": "Business Kafka topic: domain, entity, event, major version", "at": "Business Kafka topics"},
      {"t": "INT_FIN_PO_A · INT_FIN_PO_B", "b": "Integration users for key rotation", "at": "Integration users and security groups"}],
      "side": [
        {"t": "Short prefix", "b": "Never the product prefix MX", "s": "navy", "at": "Use a short organisation prefix"},
        {"t": "Check field lengths", "b": "Before fixing the convention", "s": "amber", "at": "check the field lengths"}],
      "note": "Synthetic names"}},

  {"id": "05", "chapter": "Versioning and backward compatibility", "bar": "Versioning", "narration":
   "Agree the versioning rules before the first change request arrives. "
   "An additive change, such as a new optional field, is a minor version, and consumers must ignore fields they do not recognise. "
   "A breaking change, such as a removed or renamed field, a changed type or meaning, or a new mandatory field, is a new major version: "
   "a new object structure or topic, run in parallel while consumers move, with a retirement date in the catalogue. "
   "Never change the meaning of a status mapping quietly. Treat it as breaking. "
   "REST consumers that use explicit field lists are protected from new fields appearing, "
   "and JSON schemas generated from the object structure can be kept under version control, next to the specification.",
   "visual": {"kind": "cards", "heading": "Versioning and backward compatibility", "cols": 2, "items": [
      {"t": "Minor version", "b": "Additive: a new optional field. Consumers ignore unknown fields", "s": "green", "at": "An additive change"},
      {"t": "Major version", "b": "Breaking: removed, renamed, changed meaning or a new mandatory field. Run in parallel, retire on a date", "s": "amber", "at": "A breaking change"},
      {"t": "Status mappings", "b": "A changed meaning is always breaking", "s": "red", "at": "Never change the meaning"},
      {"t": "Contracts under control", "b": "Explicit field lists; JSON schemas versioned next to the specification", "s": "blue", "at": "REST consumers that use explicit"}]}},

  {"id": "06", "chapter": "Promotion, environments and test data", "bar": "Promotion and environments", "narration":
   "Manage integration artefacts, such as object structures, channels, services, end points, scripts, security groups and cron task instances, "
   "move through Migration Manager packages, as they did in Maximo 7.6. Store each exported package in version control with the interface ID and version. "
   "End point values and credentials are set per environment after import, never shipped in the package. "
   "Custom Java for integration now goes into a customisation archive and needs a rebuild, which is a good reason to prefer automation scripts. Platform configuration, such as Kafka, the JMS bundle and certificates, belongs to the platform team's change process. "
   "Interfaces need the same environment ladder as the rest of the system: development, test, pre-production and production. "
   "Partners often have fewer environments than you. Agree early how your environments pair up, and provide a simple mock service where they cannot match yours. A mock that accepts a request and logs it is enough for most Manage-side tests. "
   "Nothing that grants access is shared between environments, so a key leaked from test can never reach production data. Test data should be masked or synthetic. "
   "And keep a regression collection for every live interface, and run it after each Maximo Application Suite update.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "flow", "heading": "Promotion through the environment ladder", "end": "Partners often have fewer", "w": 310, "nodes": [
        {"t": "Development", "b": "Migration Manager package, in version control", "at": "move through Migration Manager"},
        {"t": "Test", "b": "Values and credentials set after import", "at": "End point values"},
        {"t": "Pre-production", "b": "User acceptance", "at": "the same environment ladder"},
        {"t": "Production", "b": "Own users, keys and certificates", "s": "navy", "at": "development, test, pre-production"}],
       "band": {"t": "Prefer automation scripts", "b": "Custom Java goes into a customisation archive and needs a rebuild", "s": "dashed", "at": "Custom Java for integration"}},
      {"kind": "cards", "heading": "Environments and test data", "start": "Partners often have fewer", "items": [
        {"t": "Pair the environments", "b": "Theirs to yours; a mock service where they have none", "at": "Partners often have fewer"},
        {"t": "Nothing shared", "b": "A key leaked from test never reaches production", "s": "green", "at": "Nothing that grants access"},
        {"t": "Regression collection", "b": "For every live interface, after every update", "s": "blue", "at": "keep a regression collection"}]}]}},

  {"id": "07", "chapter": "Monitoring that someone watches", "bar": "Monitoring", "narration":
   "Decide for each interface what is watched, and who gets the alert. For queued traffic, error counts in Message Reprocessing and stuck messages in Message Tracking. "
   "For Kafka queues, consumer lag, and whether the consuming cron tasks are running. For JMS, watch queue depth that grows without consumption. "
   "For REST, gateway dashboards showing volumes, latency and error rates per partner key, where a spike in 401 responses can mean a misused or expired key. "
   "Add certificate and key expiry alerts at 60 and 30 days, and a daily reconciliation of counts between source and target, wherever silent loss would hurt.",
   "visual": {"kind": "cards", "heading": "Monitoring that someone watches", "cols": 3, "items": [
      {"t": "Queued traffic", "b": "Errors in Message Reprocessing; stuck messages in Message Tracking", "at": "For queued traffic"},
      {"t": "Kafka queues", "b": "Consumer lag; consuming cron tasks running", "at": "For Kafka queues"},
      {"t": "JMS", "b": "Queue depth growing without consumption", "at": "For JMS"},
      {"t": "REST", "b": "Volumes, latency, errors per key; watch 401 spikes", "at": "For REST"},
      {"t": "Expiry alerts", "b": "Certificates and keys at 60 and 30 days", "s": "amber", "at": "certificate and key expiry"},
      {"t": "Daily reconciliation", "b": "Counts between source and target", "s": "green", "at": "a daily reconciliation"}]}},

  {"id": "08", "chapter": "Ownership and documentation", "bar": "Ownership and documentation", "narration":
   "Two roles are most often missing. The business owner, who decides data rules and accepts the risk of a workaround. "
   "And a named reprocessing owner, who decides whether a failed message is fixed, resubmitted or skipped. Without them, errors sit in queues until a user complains. "
   "Keep documentation short and in one place: a catalogue row and a specification for every interface, with version history. "
   "Use the same diagram notation everywhere: source, mechanism, queue or topic, target. Scripts carry a header with the interface ID, purpose and change history, and never any credentials. "
   "And each interface has a runbook of a page or two: how to check its health, reprocess a failed message, rotate its key and certificates, and who to call on the partner side.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "The two roles most often missing", "end": "Keep documentation short", "cols": 2, "items": [
        {"t": "Business owner", "b": "Decides data rules, accepts the risk of a workaround", "s": "navy", "at": "The business owner"},
        {"t": "Reprocessing owner", "b": "Fix, resubmit or skip a failed message", "s": "navy", "at": "a named reprocessing owner"}]},
      {"kind": "check", "heading": "Documentation standards", "start": "Keep documentation short", "items": [
        {"t": "A catalogue row and a specification, with version history", "at": "a catalogue row and a specification"},
        {"t": "One diagram notation: source, mechanism, queue or topic, target", "at": "the same diagram notation"},
        {"t": "Script headers: interface ID, purpose, history, no credentials", "at": "Scripts carry a header"},
        {"t": "A one or two page runbook per interface", "at": "a runbook"}]}]}},

  {"id": "09", "chapter": "A review board that takes 30 minutes", "bar": "A 30-minute review board", "narration":
   "A light review board keeps standards without slowing delivery. The board includes the integration lead as chair, platform and security representatives, "
   "the business owner, and the partner's technical lead when relevant, with a quorum of three. "
   "It meets for 30 minutes, weekly or fortnightly, and takes urgent items by email against the same checklist. "
   "Its inputs are the catalogue row, the specification and a completed checklist. Its outcomes are approved, approved with conditions recorded in the catalogue, or returned. "
   "It looks at new interfaces, breaking changes, new partners, new authentication methods and exceptions to policy. Minor additive changes only need peer review. "
   "And keep the board honest by tracking its conditions. An approval with conditions is only useful if someone checks, before go-live, that the conditions were met. Hold them as open items on the catalogue row, so the next review of that interface starts by closing them.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "A review board that takes 30 minutes", "end": "It looks at new interfaces", "cols": 3, "items": [
        {"t": "Members", "b": "Integration lead (chair), platform, security, business owner, partner lead · quorum of three", "at": "The board includes"},
        {"t": "Rhythm", "b": "30 minutes, weekly or fortnightly; urgent items by email", "at": "It meets for 30 minutes"},
        {"t": "Outcomes", "b": "Approved · approved with conditions · returned", "s": "navy", "at": "Its outcomes are"}]},
      {"kind": "cards", "heading": "What the board looks at", "start": "It looks at new interfaces", "cols": 2, "spot": False, "items": [
        {"t": "Board review", "b": "New interfaces · breaking changes · new partners · new authentication · exceptions", "s": "blue", "at": "It looks at new interfaces"},
        {"t": "Peer review only", "b": "Minor additive changes", "s": "green", "at": "Minor additive changes"},
        {"t": "Conditions tracked", "b": "Open items on the catalogue row, checked before go-live", "s": "amber", "at": "keep the board honest"}]}]}},

  {"id": "10", "chapter": "How we start", "bar": "Our approach", "narration":
   "We do not begin by writing policy. We build the catalogue from what is actually running, using the external systems, channels, end points, scripts, cron tasks and integration users in each environment. "
   "Then we fill the template for the five interfaces that matter most. That gives the team worked examples, and the review board can start the following week. "
   "The output is a populated interface catalogue, a specification template with worked examples, naming and versioning rules, "
   "a promotion checklist, an alert list, and a one-page terms of reference for the review board.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "flow", "heading": "How we start", "end": "The output is", "w": 380, "nodes": [
        {"t": "What is running", "b": "Catalogue built from each environment's configuration", "at": "We build the catalogue"},
        {"t": "Five that matter", "b": "Template filled as worked examples", "at": "fill the template"},
        {"t": "Board starts", "b": "The following week", "s": "green", "at": "the review board can start"}]},
      {"kind": "check", "heading": "What good looks like", "start": "The output is", "items": [
        {"t": "A populated interface catalogue", "at": "a populated interface catalogue"},
        {"t": "A specification template with worked examples", "at": "a specification template"},
        {"t": "Naming and versioning rules · a promotion checklist", "at": "naming and versioning rules"},
        {"t": "An alert list · one-page board terms of reference", "at": "an alert list"}]}]}},

  {"id": "11", "chapter": "Next", "narration":
   "The full article is at scaitechs.com, in Insights. Next in the series, episode five: what breaks in integrations from Maximo 7.6 to Maximo Application Suite 9. "
   "Subscribe to follow the series. Thanks for watching.",
   "visual": {"kind": "end", "title": "Lightweight Integration Governance",
              "subtitle": "Read the full article at www.scaitechs.com/insights",
              "next": "Episode 5: What Breaks in Integrations from Maximo 7.6 to Maximo Application Suite 9"}},
 ]}
