# Episode 2 content v2.0: Maximo and Maximo Application Suite Integration Patterns That Hold Up.
# Source: long-video script v2.0 for the article "Maximo and Maximo Application Suite Integration Patterns That Hold Up" (scaitechs.com, Insights).
# Narration = captions. Presenter-free: presenter lines are narration, challenger questions are spoken by the narrator and shown as cards.
# All examples are synthetic.

EP = {
 "name": "Episode02_v2.0", "narration": "Episode02_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
 "title": "Maximo and Maximo Application Suite Integration Patterns That Hold Up",
 "series_line": "Maximo Application Suite 9 Integration, Episode 2 of 5.",
 "source": "Episode 2 script v2.0, from the article 'Maximo and Maximo Application Suite Integration Patterns That Hold Up' (scaitechs.com, Insights)",
 "hold": 20.0,
 "sections": [
  {"id": "00", "chapter": "Title", "narration":
   "Maximo Application Suite 9 Integration. Episode two: integration patterns that hold up.",
   "visual": {"kind": "title", "kicker": "Maximo Application Suite 9 Integration · Episode 2 of 5",
              "title": "Maximo and Maximo Application Suite Integration Patterns That Hold Up",
              "subtitle": "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture"},
   "notes": "Title card (house style): series and episode number, title, company. Narrator reads the title."},

  {"id": "01", "chapter": "Two interfaces, one estate", "bar": "Two interfaces, one estate", "narration":
   "Picture two interfaces in the same Maximo estate. One has run quietly for years. The other raises a ticket every week. "
   "Same platform, same team, same partner technology. "
   "The difference is rarely the technology. It is whether the pattern matched the need, and whether failure was designed in from the start. "
   "The integration framework concepts carry over from Maximo 7.6.1: object structures, publish channels, enterprise services and end points. "
   "What changes in Maximo Application Suite 9 is the plumbing underneath: queues, network paths, certificates and authentication. "
   "A question we often hear: if the concepts are the same, can't we just lift the interfaces across as they are? "
   "You can lift them. But anything that only worked because nobody tested its failure path tends to fail in the first week.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Same estate, two very different interfaces", "end": "The integration framework concepts", "spot": False, "items": [
        {"t": "INT-007", "b": "4 years, no incidents", "s": "green", "at": "One has run quietly"},
        {"t": "INT-019", "b": "1 ticket a week", "s": "red", "at": "The other raises a ticket"},
        {"t": "Not the technology", "b": "Did the pattern match the need? Was failure designed in?", "s": "navy", "at": "The difference is rarely"}],
        "note": "Synthetic example"},
      {"kind": "cards", "heading": "Same concepts, new plumbing", "start": "The integration framework concepts", "end": "A question we often hear", "cols": 2, "spot": False, "items": [
        {"t": "Carries over", "b": "Object structures, publish channels, enterprise services, end points", "s": "green", "at": "The integration framework concepts"},
        {"t": "Changes underneath", "b": "Queues, network paths, certificates, authentication", "s": "amber", "at": "What changes in Maximo Application Suite 9"}]},
      {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "spot": False, "items": [
        {"t": "Can't we just lift the interfaces across?", "b": "The concepts are the same", "s": "blue", "at": "can't we just lift"},
        {"t": "You can lift them", "b": "But an untested failure path tends to fail in the first week", "s": "navy", "at": "You can lift them"}]}]}},

  {"id": "02", "chapter": "Four questions before any tool", "bar": "Four questions", "narration":
   "Before anyone picks REST, a queue or a file, ask four questions for each interface. "
   "First: who starts the exchange? A partner, Manage itself, or a person running a load? "
   "Second: if the receiver is down, can the sender simply resend, or must the message wait somewhere safe? "
   "Third: does the sender need an answer inside its own transaction? "
   "And fourth: does order matter? For example, a status change that must not arrive before the record it changes. "
   "The answers usually point clearly to one pattern. A partner that cannot resend points to a queue. "
   "A sender that needs an answer now points to synchronous REST. "
   "Order that matters points to a sequential queue, or to the receiver ordering by change date. "
   "When the answers point two ways, the interface is usually doing two jobs, such as a real-time update and a nightly reconciliation. "
   "Split it into two interfaces, with one pattern each, and give each its own catalogue entry.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Four questions for every interface", "end": "The answers usually point", "items": [
        {"t": "1. Who starts it?", "b": "A partner, Manage itself, or a person running a load", "at": "who starts the exchange"},
        {"t": "2. Receiver down?", "b": "Can the sender resend, or must the message wait somewhere safe?", "at": "if the receiver is down"},
        {"t": "3. Answer needed now?", "b": "Inside the sender's own transaction", "at": "does the sender need an answer"},
        {"t": "4. Does order matter?", "b": "A status change must not arrive before its record", "at": "does order matter"}]},
      {"kind": "cards", "heading": "The answers point to a pattern", "start": "The answers usually point", "end": "When the answers point two ways", "cols": 3, "items": [
        {"t": "Cannot resend", "b": "A queue", "s": "blue", "at": "A partner that cannot resend"},
        {"t": "Needs an answer now", "b": "Synchronous REST", "s": "blue", "at": "A sender that needs an answer now"},
        {"t": "Order matters", "b": "Sequential queue, or receiver orders by change date", "s": "blue", "at": "Order that matters"}]},
      {"kind": "cards", "heading": "Pointing two ways? Split it", "start": "When the answers point two ways", "spot": False, "items": [
        {"t": "Real-time update", "b": "One pattern", "s": "blue", "at": "such as a real-time update"},
        {"t": "Nightly reconciliation", "b": "Another pattern", "s": "blue", "at": "a nightly reconciliation"},
        {"t": "Two interfaces", "b": "One pattern and one catalogue entry each", "s": "navy", "at": "Split it into two interfaces"}]}]}},

  {"id": "03", "chapter": "Inbound patterns", "narration":
   "Inbound, there are five patterns. Synchronous REST: the partner calls the REST and JSON API and gets the result at once. "
   "Simple, fast and easy to test. But the partner owns retries, and maintenance windows or pod restarts show up as partner errors. "
   "Notice the key travels in a header, never in the URL, where it would end up in proxy logs. "
   "The queued enterprise service: the partner posts a message, and Manage processes it from an inbound queue. "
   "The queue absorbs outages, and operators can correct and resubmit failed records. "
   "File-based: files land in a controlled location and are loaded through a file service or the REST import action, "
   "provided you add secure transfer and duplicate detection. "
   "Interface tables: for partners that can only read and write database tables. "
   "And bulk loads, with REST bulk, import file, or MxLoader, Bruno Portaluri's Excel workbook, for cutover and one-off corrections. "
   "A question we often hear: we run an MxLoader sheet every Monday. Is that an interface? "
   "If it runs every Monday, yes. Give it an owner, a schedule and monitoring, or replace it with a proper interface.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "window", "title": "Synchronous REST call (synthetic)", "end": "The queued enterprise service", "rows": [
        {"t": "GET /maximo/api/os/INT_WO_READ?lean=1", "b": "oslc.where=changedate > \"…\"", "at": "Synchronous REST"},
        {"t": "Header  apikey: <vault>", "b": "The key travels in a header", "s": "green", "at": "the key travels in a header"},
        {"t": "✗  ...?apikey=... in the URL", "b": "Ends up in proxy logs", "s": "red", "at": "never in the URL"}],
        "side": [
        {"t": "Simple, fast, testable", "b": "Result at once", "s": "green", "at": "Simple, fast and easy to test"},
        {"t": "Partner owns retries", "b": "Maintenance windows and pod restarts show up as partner errors", "s": "amber", "at": "the partner owns retries"}]},
      {"kind": "cards", "heading": "Inbound patterns", "start": "The queued enterprise service", "end": "A question we often hear", "cols": 2, "items": [
        {"t": "Queued enterprise service", "b": "Inbound queue absorbs outages; operators correct and resubmit", "at": "The queued enterprise service"},
        {"t": "File-based", "b": "Controlled location; secure transfer and duplicate detection", "at": "File-based"},
        {"t": "Interface tables", "b": "For partners that only read and write tables", "at": "Interface tables"},
        {"t": "Bulk loads", "b": "REST bulk, import file, MxLoader (by Bruno Portaluri)", "at": "And bulk loads"}]},
      {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "spot": False, "items": [
        {"t": "An MxLoader sheet every Monday: an interface?", "b": "", "s": "blue", "at": "we run an MxLoader sheet"},
        {"t": "If it runs every Monday, yes", "b": "Owner, schedule and monitoring, or a proper interface", "s": "navy", "at": "If it runs every Monday"}]}]}},

  {"id": "04", "chapter": "Outbound patterns", "narration":
   "Outbound has five as well. The event-driven publish channel: a change on the channel's main object creates a message "
   "that is filtered, transformed and delivered through a queue to an end point. "
   "This is the standard way for Manage to tell other systems about change. "
   "Partner pull: the partner queries the REST API on a schedule, with a change date filter. "
   "Easy to start, but it puts polling load on Manage, and every partner writes its own delta logic. "
   "The invocation channel: Manage calls another system during a transaction and waits. "
   "Keep those calls short, and design what the user sees when the other system is down. "
   "A Kafka business topic, which we'll come to. "
   "And a reporting copy for analytics, instead of paging through the transactional API every night. "
   "One tip pays for itself. Filter publish channels tightly. "
   "A channel that fires on every save of a work order, whether or not a mapped field changed, multiplies traffic and hides the real events.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Outbound patterns", "end": "One tip pays for itself", "cols": 3, "items": [
        {"t": "Publish channel", "b": "Event-driven: filtered, transformed, queued to an end point", "at": "The event-driven publish channel"},
        {"t": "Partner pull", "b": "Scheduled REST query by change date; polling load on Manage", "at": "Partner pull"},
        {"t": "Invocation channel", "b": "Manage calls and waits: keep it short, design the down case", "at": "The invocation channel"},
        {"t": "Kafka business topic", "b": "Coming up in this episode", "at": "A Kafka business topic"},
        {"t": "Reporting copy", "b": "For analytics, not nightly API paging", "at": "a reporting copy"}]},
      {"kind": "flow", "heading": "Filter publish channels tightly", "start": "One tip pays for itself", "nodes": [
        {"t": "20 saves", "b": "Every save of a work order", "s": "amber", "at": "fires on every save"},
        {"t": "Filter", "b": "Only mapped fields changed?", "s": "blue", "at": "whether or not a mapped field changed"},
        {"t": "3 events", "b": "The real events, not the noise", "s": "green", "at": "hides the real events"}]}]}},

  {"id": "05", "chapter": "Queues in Maximo Application Suite 9", "bar": "Queues in Maximo Application Suite 9", "narration":
   "Now the plumbing. In Maximo 7.6.1, most estates used the WebSphere service integration bus. That's gone. "
   "Manage runs on Liberty, inside OpenShift. "
   "IBM documents two main routes: a Liberty server that supports JMS messaging, and Kafka as an external message provider. "
   "Many estates also use an external JMS provider; confirm that for your release and licence. "
   "With Kafka, a few behaviours differ. Consumption is managed by cron tasks. "
   "Processed messages are not deleted; they expire with the topic's retention period. "
   "The message size limit in Manage must match the broker. And a failed message cannot be deleted from Manage. "
   "An operator skips it in Message Reprocessing to release the queue. "
   "Then choose queue behaviour. A sequential queue stops at a failed message until someone fixes, reprocesses or skips it. "
   "That protects order, but one bad record can hold up a whole partner. "
   "A continuous queue sets the failure aside and carries on, so later messages can overtake earlier ones. "
   "A question we often hear: which one should be the default? "
   "Neither. Decide per interface, write the reason down, and put an alert on queue depth and on the age of the oldest message.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Queue providers", "end": "With Kafka, a few behaviours differ", "cols": 3, "items": [
        {"t": "WebSphere bus", "b": "Gone: Manage runs on Liberty, inside OpenShift", "s": "grey", "at": "That's gone"},
        {"t": "Liberty JMS", "b": "A Liberty server that supports JMS messaging", "at": "a Liberty server"},
        {"t": "Kafka", "b": "External message provider", "at": "Kafka as an external message provider"}],
        "note": "External JMS providers: confirm for your release and licence"},
      {"kind": "cards", "heading": "Kafka as queue provider: what differs", "start": "With Kafka, a few behaviours differ", "end": "Then choose queue behaviour", "items": [
        {"t": "Consumption", "b": "Managed by cron tasks", "at": "Consumption is managed"},
        {"t": "After processing", "b": "Not deleted; expires with topic retention", "at": "Processed messages are not deleted"},
        {"t": "Message size", "b": "Manage limit must match the broker", "at": "The message size limit"},
        {"t": "Bad message", "b": "Cannot delete: skip it in Message Reprocessing", "s": "amber", "at": "a failed message cannot be deleted"}]},
      {"kind": "cards", "heading": "Sequential or continuous?", "start": "Then choose queue behaviour", "cols": 3, "items": [
        {"t": "Sequential", "b": "Stops at a failed message: protects order, can hold up a partner", "s": "amber", "at": "A sequential queue stops"},
        {"t": "Continuous", "b": "Sets the failure aside: later messages can overtake", "s": "blue", "at": "A continuous queue sets"},
        {"t": "Default? Neither", "b": "Decide per interface; alert on queue depth and oldest message age", "s": "navy", "at": "Neither"}]}]}},

  {"id": "06", "chapter": "Kafka: two roles", "narration":
   "Kafka appears in two quite different roles, and mixing them up causes long, confusing design reviews. "
   "First, Kafka as the queue provider. Manage uses topics as its own integration queues. Partners never see them. "
   "That's platform configuration, owned by the team that runs Maximo Application Suite. "
   "Second, Kafka as a business end point. A publish channel with a Kafka handler writes to a topic that other systems subscribe to. "
   "That is an interface, and it deserves its own contract: topic name, message key, schema, retention, and who may consume it. "
   "Key by site and work order number, so all events for one work order stay in order on one partition.",
   "visual": {"kind": "window", "title": "Kafka business topic contract (synthetic)", "rows": [
      {"t": "Topic  eam.workorder.status.v1", "b": "Topic name", "at": "its own contract"},
      {"t": "Key  siteid + wonum", "b": "All events for one work order on one partition", "s": "green", "at": "Key by site and work order number"},
      {"t": "Schema  INT_WOSTATUS_OUT v1 · retention 7 days", "b": "Schema and retention", "at": "schema, retention"},
      {"t": "Named consumers only", "b": "Who may consume it", "at": "who may consume it"}],
      "side": [
      {"t": "Queue provider", "b": "Platform configuration; partners never see the topics", "s": "blue", "at": "First, Kafka as the queue provider"},
      {"t": "Business end point", "b": "An interface: it needs a contract", "s": "navy", "at": "Second, Kafka as a business end point"}]}},

  {"id": "07", "chapter": "Errors, reprocessing and idempotency", "bar": "Errors and idempotency", "narration":
   "Error handling is a design decision, not something you add after the first incident. "
   "For each interface, record each class of error, who is told, and who may reprocess. "
   "For queued traffic, Message Reprocessing and Message Tracking remain the operator's tools. "
   "For REST traffic, Manage keeps no queue of failures for you. "
   "The caller needs its own error store, with the payload, the BMXAA code, the HTTP status and a correlation ID. "
   "And never retry a four hundred error in a loop. Retry time-outs and server errors, with back-off. "
   "A business validation error needs a person, not a faster retry. "
   "A question we often hear: who should be allowed to edit a payload before reprocessing? "
   "Named roles only, and every edit logged. It's sometimes the fastest fix, which is exactly why it needs control. "
   "Finally, duplicates. Messages will occasionally arrive twice, after a time-out or a retry. Design receivers so a repeat does no harm. "
   "Use a stable business key, such as work order number and site, and apply a change only if its change date is newer than what you already hold. "
   "Same message twice, same result once. That's idempotency in practice.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Error handling is a design decision", "end": "And never retry", "cols": 3, "items": [
        {"t": "Per interface", "b": "Each error class, who is told, who may reprocess", "s": "navy", "at": "For each interface, record"},
        {"t": "Queued traffic", "b": "Message Reprocessing and Message Tracking", "at": "For queued traffic"},
        {"t": "REST traffic", "b": "Caller's own error store: payload, BMXAA code, HTTP status, correlation ID", "at": "For REST traffic"}]},
      {"kind": "cards", "heading": "Retry rules by HTTP status", "start": "And never retry", "end": "Finally, duplicates", "items": [
        {"t": "400", "b": "Do not retry: a person fixes the data", "s": "red", "at": "never retry a four hundred error"},
        {"t": "Time-outs and 5xx", "b": "Retry with back-off", "s": "green", "at": "Retry time-outs and server errors"},
        {"t": "Business validation", "b": "Needs a person, not a faster retry", "s": "amber", "at": "A business validation error"},
        {"t": "Editing a payload?", "b": "Named roles only, every edit logged", "s": "navy", "at": "Named roles only"}]},
      {"kind": "flow", "heading": "Idempotency in practice", "start": "Finally, duplicates", "nodes": [
        {"t": "Arrives twice", "b": "After a time-out or a retry", "s": "amber", "at": "arrive twice"},
        {"t": "Stable business key", "b": "Work order number + site (synthetic)", "at": "Use a stable business key"},
        {"t": "Newer change only", "b": "Apply only if the change date is newer than held", "at": "apply a change only"},
        {"t": "Same result once", "b": "Same message twice", "s": "green", "at": "Same message twice, same result once"}]}]}},

  {"id": "08", "chapter": "Patterns we steer away from", "bar": "Patterns to avoid", "narration":
   "Five patterns we steer away from. Chains of synchronous calls, where Manage calls middleware that calls a third system that calls back into Manage. "
   "Every link adds delay and a failure point. Desktop tools as production interfaces, which work until their owner is on holiday. "
   "Aggressive polling, which costs capacity and hides failures in normal noise. "
   "One object structure for every partner, so any change affects all of them and every partner sees every field. Give each interface its own structure. "
   "And mapping logic scattered across layers, which turns every change into a three-team investigation. "
   "Decide where mapping lives for each interface, and keep it there. "
   "In one synthetic example, a sequential queue stopped on a Saturday on a single closed finance account. "
   "By Monday, more than two thousand messages were waiting. Monitoring watched pod health, not queue age.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Patterns we steer away from", "end": "In one synthetic example", "cols": 3, "items": [
        {"t": "Chains of synchronous calls", "b": "Every link adds delay and a failure point", "s": "red", "at": "Chains of synchronous calls"},
        {"t": "Desktop tools in production", "b": "Work until their owner is on holiday", "s": "red", "at": "Desktop tools as production"},
        {"t": "Aggressive polling", "b": "Costs capacity, hides failures in noise", "s": "red", "at": "Aggressive polling"},
        {"t": "One object structure for all", "b": "Give each interface its own structure", "s": "red", "at": "One object structure for every partner"},
        {"t": "Scattered mapping logic", "b": "Decide where mapping lives, keep it there", "s": "red", "at": "And mapping logic scattered"}]},
      {"kind": "flow", "heading": "One closed account, one quiet weekend", "start": "In one synthetic example", "nodes": [
        {"t": "Saturday", "b": "Sequential queue stops on one closed finance account", "s": "red", "at": "stopped on a Saturday"},
        {"t": "Monday", "b": "More than 2,000 messages waiting", "s": "amber", "at": "By Monday"},
        {"t": "Why nobody knew", "b": "Monitoring watched pod health, not queue age", "s": "navy", "at": "Monitoring watched pod health"}]}]}},

  {"id": "09", "chapter": "Design checklist", "bar": "Checklist", "narration":
   "Let's bring it together. Here's what we'd want written down for every interface before build starts. "
   "Four questions answered. One pattern, with a reason. One object structure, with only the fields it needs. "
   "Queue provider and behaviour agreed. Error classes, owners and reprocessing rights. A REST error store with correlation IDs. "
   "Idempotent receivers. Filtered publish channels. Alerts on queue depth and age. "
   "And failure tests, partner down, bad data, expired key and duplicate delivery, run before go-live and after every update. "
   "A question we often hear: if I could only do one thing this month? "
   "Test one failure path per interface. You'll learn more from that than from any design document.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "check", "heading": "Written down before build starts", "end": "A question we often hear", "items": [
        {"t": "Four questions answered", "at": "Four questions answered"},
        {"t": "One pattern, with a reason", "at": "One pattern, with a reason"},
        {"t": "One object structure, only the fields it needs", "at": "One object structure, with only"},
        {"t": "Queue provider and behaviour agreed", "at": "Queue provider and behaviour"},
        {"t": "Error classes, owners, reprocessing rights", "at": "Error classes, owners"},
        {"t": "REST error store with correlation IDs", "at": "A REST error store"},
        {"t": "Idempotent receivers · filtered publish channels", "at": "Idempotent receivers"},
        {"t": "Alerts on queue depth and age", "at": "Alerts on queue depth"},
        {"t": "Failure tests before go-live and after every update", "at": "And failure tests"}]},
      {"kind": "cards", "heading": "Only one thing this month?", "start": "A question we often hear", "cols": 2, "spot": False, "items": [
        {"t": "If I could only do one thing?", "b": "", "s": "blue", "at": "if I could only do one thing"},
        {"t": "Test one failure path per interface", "b": "You learn more than from any design document", "s": "navy", "at": "Test one failure path"}]}]}},

  {"id": "10", "chapter": "Close", "narration":
   "Pattern before tool. Design failure in. Same message twice, same result once. "
   "The full article, with every comparison table and request example, is at scaitechs.com, in Insights. "
   "Next in the series, episode three: secure data exchange for Maximo and Maximo Application Suite. "
   "Thanks for watching. The voice in this video is AI-generated. "
   "Examples are synthetic; always validate with the vendor's documentation and your own testing.",
   "visual": {"kind": "end", "title": "Integration Patterns That Hold Up",
              "subtitle": "Read the full article at www.scaitechs.com/insights · MxLoader by Bruno Portaluri",
              "next": "Episode 3: Secure Data Exchange for Maximo and Maximo Application Suite"},
   "notes": "End card: title, article link, next episode, author block (Flavio Negri, Director and Chief Architect, SCAITECHS LTD). Disclaimer spoken. 20 s hold for YouTube end-screen elements."},
 ]}
