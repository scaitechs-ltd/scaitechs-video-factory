# Episode 2 content: Maximo and Maximo Application Suite Integration Patterns That Hold Up.
# Source of truth: the live article https://www.scaitechs.com/insights-maximo-integration-design-patterns (full text, public + members part).
# Narration = captions. Nothing here goes beyond what the article says; all examples are synthetic.

EP = {
 "name": "Episode02_v1.3", "narration": "Episode02_Narration_v1.1", "version": "1.3", "date": "11 December 2026",
 "title": "Maximo and Maximo Application Suite Integration Patterns That Hold Up",
 "series_line": "Maximo Application Suite 9 Integration, Episode 2 of 5.",
 "source": "the article 'Maximo and Maximo Application Suite integration patterns that hold up' (scaitechs.com, Insights)",
 "hold": 20.0,
 "sections": [
  {"id": "00", "chapter": "Title", "narration":
   "Maximo Application Suite 9 Integration, episode two: integration patterns that hold up.",
   "visual": {"kind": "title", "kicker": "Maximo Application Suite 9 Integration · Episode 2 of 5",
              "title": "Maximo and Maximo Application Suite Integration Patterns That Hold Up",
              "subtitle": "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture"},
   "notes": "Title card (house style): series and episode number, title, company. Narrator reads the title."},

  {"id": "01", "chapter": "Hook", "narration":
   "Two interfaces in the same Maximo estate. One has run quietly for years. The other raises a ticket every week. "
   "The difference is rarely the technology. It is whether the pattern matched the need, and whether failure was designed in.",
   "visual": {"kind": "cards", "heading": "Same estate, two very different interfaces", "spot": False, "items": [
      {"t": "Interface A", "b": "Runs quietly for years", "s": "green", "at": "One has run quietly"},
      {"t": "Interface B", "b": "Raises a ticket every week", "s": "red", "at": "The other raises a ticket"},
      {"t": "Not the technology", "b": "Was the pattern chosen for the need, and was failure designed?", "s": "navy", "at": "The difference is rarely"}],
      "note": "Synthetic example"},
   "notes": "Cold open after the title card: two interface cards, green and red, then the navy 'not the technology' card."},

  {"id": "02", "chapter": "Start from the need, not the tool", "narration":
   "Before anyone picks REST, a queue or a file, ask four questions for each interface. "
   "Who starts the exchange: a partner, Manage, or a person running a load? "
   "What happens if the receiver is down: can the sender resend, or must the message wait somewhere safe? "
   "Does the sender need an answer inside its own transaction? "
   "And does order matter, for example a status change that must not arrive before the record it changes? "
   "The answers usually point clearly to one pattern. When they do not, the interface is often doing two jobs, "
   "such as a real-time update and a nightly reconciliation, and is better split into two interfaces with one pattern each.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Four questions for every interface", "end": "The answers usually point", "items": [
        {"t": "1. Who starts it?", "b": "A partner, Manage, or a person running a load", "at": "Who starts the exchange"},
        {"t": "2. Receiver down?", "b": "Can the sender resend, or must the message wait somewhere safe?", "at": "What happens if the receiver is down"},
        {"t": "3. Answer needed now?", "b": "Inside the sender's own transaction", "at": "Does the sender need an answer"},
        {"t": "4. Does order matter?", "b": "A status change must not arrive before its record", "at": "does order matter"}]},
      {"kind": "cards", "heading": "One interface, two jobs? Split it", "start": "The answers usually point", "spot": False, "items": [
        {"t": "Real-time update", "b": "One pattern", "s": "blue", "at": "such as a real-time update"},
        {"t": "Nightly reconciliation", "b": "Another pattern", "s": "blue", "at": "a nightly reconciliation"},
        {"t": "Two interfaces", "b": "One pattern each", "s": "navy", "at": "better split into two"}]}]}},

  {"id": "03", "chapter": "Inbound patterns", "narration":
   "Inbound, there are four patterns. Synchronous REST: the partner calls the REST and JSON API and gets the result at once. "
   "It is simple, fast and easy to test, but the partner owns retries and must handle Manage maintenance windows. "
   "The queued enterprise service: the partner posts a message over HTTP, SOAP or a queue, and Manage processes it from an inbound queue. "
   "The queue absorbs outages, sequential queues preserve order, and Message Reprocessing lets operators correct and resubmit failed records. "
   "It suits partners that fire and forget. "
   "File-based: CSV or XML files land in a controlled location and are loaded through a file enterprise service or the REST import file action. "
   "It remains common with older partners, provided you add secure transfer and duplicate detection. "
   "And bulk loads: REST bulk, import file and MxLoader, for cutover and one-off migration loads, "
   "where preview, error files and reloads matter more than real-time behaviour.",
   "visual": {"kind": "cards", "heading": "Inbound patterns", "items": [
      {"t": "Synchronous REST", "b": "Result at once. The partner owns retries and copes with maintenance", "at": "Synchronous REST"},
      {"t": "Queued enterprise service", "b": "Inbound queue absorbs outages; operators correct and resubmit", "at": "The queued enterprise service"},
      {"t": "File-based", "b": "CSV or XML in a controlled location; secure transfer and duplicate detection", "at": "File-based"},
      {"t": "Bulk loads", "b": "REST bulk, import file, MxLoader: for cutover and one-off migrations", "at": "And bulk loads"}]}},

  {"id": "04", "chapter": "Outbound patterns", "narration":
   "Outbound has four as well. The event-driven publish channel: a change on the channel's main object creates a message that is filtered, "
   "transformed and delivered through a queue to an end point. This is the standard way for Manage to tell other systems about changes. "
   "Partner pull: the partner queries the REST API on a schedule using a change date filter. "
   "Simple to start, but it puts polling load on Manage, and every partner implements its own delta logic. "
   "The invocation channel or script: Manage calls another system during a transaction, for example to validate an address or fetch a price, and waits for the answer. "
   "Keep these calls fast, and design what the user sees when the other system is down. "
   "And the reporting copy: for analytics and high-volume reads, replicate to a reporting store rather than paging through the transactional API every night.",
   "visual": {"kind": "cards", "heading": "Outbound patterns", "items": [
      {"t": "Publish channel", "b": "Event on the main object, filtered and transformed, delivered through a queue", "s": "blue", "at": "The event-driven publish channel"},
      {"t": "Partner pull", "b": "Scheduled REST queries with a change date filter; polling load on Manage", "at": "Partner pull"},
      {"t": "Invocation channel or script", "b": "Manage waits for the answer: keep it fast, design the 'down' case", "at": "The invocation channel or script"},
      {"t": "Reporting copy", "b": "Replicate for analytics instead of paging the transactional API", "at": "And the reporting copy"}]}},

  {"id": "05", "chapter": "Synchronous or queued", "narration":
   "Synchronous designs are easier to reason about: the caller knows immediately whether it worked. Their weakness is coupling. "
   "If Manage is slow or unavailable, the caller is slow or failing too, and during a Maximo Application Suite update or a pod restart "
   "that can mean a burst of failures on the partner side. "
   "Queued designs decouple the two sides. Messages wait during outages, can be throttled, and failures are visible in one place. "
   "The cost is operational: someone has to watch queue depth and error counts, decide whether a failure blocks the queue, and reprocess. "
   "Choose queued designs when the sender cannot resend, when volumes arrive in bursts, or when order matters. "
   "Choose synchronous REST when the partner is a modern application that already handles retries well.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Synchronous or queued", "end": "Choose queued designs when", "cols": 2, "items": [
        {"t": "Synchronous", "b": "Immediate answer. Tight coupling: a slow Manage means a slow caller", "s": "blue", "at": "Synchronous designs are easier"},
        {"t": "Queued", "b": "Messages wait, can be throttled; failures visible in one place", "s": "green", "at": "Queued designs decouple"},
        {"t": "Risk: bursts of failures", "b": "During an update or a pod restart", "s": "red", "at": "a burst of failures"},
        {"t": "Cost: operations", "b": "Watch queue depth and errors, decide blocking, reprocess", "s": "amber", "at": "The cost is operational"}]},
      {"kind": "cards", "heading": "When to choose which", "start": "Choose queued designs when", "cols": 2, "spot": False, "items": [
        {"t": "Queued", "b": "The sender cannot resend · volumes arrive in bursts · order matters", "s": "green", "at": "Choose queued designs when"},
        {"t": "Synchronous REST", "b": "A modern partner application that already handles retries well", "s": "blue", "at": "Choose synchronous REST"}]}]}},

  {"id": "06", "chapter": "Publish channels in Maximo Application Suite 9", "bar": "Publish channels", "narration":
   "The outbound model in Maximo Application Suite 9 is unchanged. An event on the main object of a publish channel's object structure creates a message, "
   "the external system routes it through an outbound queue, and an end point handler delivers it. What changes is the plumbing underneath. "
   "The WebSphere service integration bus is gone. Queues come from the built-in Liberty JMS provider, available since Maximo Application Suite 8.8, "
   "from an external JMS provider such as IBM MQ, or from Kafka. "
   "End point handlers include HTTP for JSON or XML, Kafka, JMS, file and web service, and automation scripts can act as handlers. "
   "Outbound calls now leave from OpenShift pods, so firewall rules, proxies and the source addresses partners allow-list all need revisiting. "
   "Partner certificates for outbound HTTPS are imported into the Manage workspace configuration. "
   "And filter publish channels tightly. A channel that fires on every save of a work order, whether or not a mapped field changed, multiplies traffic. "
   "Skip rules or scripts that compare the changed fields with the mapped ones are worth the effort.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "flow", "heading": "Publish channels: same model, new plumbing", "end": "The WebSphere service integration bus", "nodes": [
        {"t": "Event", "b": "On the main object of the object structure", "at": "An event on the main object"},
        {"t": "Publish channel", "b": "Creates the message", "at": "creates a message"},
        {"t": "Outbound queue", "b": "Routed by the external system", "at": "routes it through an outbound queue"},
        {"t": "End point handler", "b": "Delivers it", "s": "navy", "at": "an end point handler delivers it"}]},
      {"kind": "cards", "heading": "What changes underneath", "start": "The WebSphere service integration bus", "end": "And filter publish channels", "items": [
        {"t": "Queues", "b": "Liberty JMS (since Maximo Application Suite 8.8), IBM MQ or Kafka", "at": "The WebSphere service integration bus"},
        {"t": "Handlers", "b": "HTTP, Kafka, JMS, file, web service, automation scripts", "at": "End point handlers include"},
        {"t": "Network", "b": "Calls leave from OpenShift pods: firewalls, proxies, allow-lists", "s": "amber", "at": "Outbound calls now leave"},
        {"t": "Certificates", "b": "Imported into the Manage workspace configuration", "at": "Partner certificates"}]},
      {"kind": "cards", "heading": "Filter publish channels tightly", "start": "And filter publish channels", "spot": False, "cols": 2, "items": [
        {"t": "Fires on every save", "b": "Whether or not a mapped field changed: traffic multiplies", "s": "red", "at": "A channel that fires on every save"},
        {"t": "Skip rules or scripts", "b": "Compare the changed fields with the mapped ones", "s": "green", "at": "Skip rules or scripts"}]}]}},

  {"id": "07", "chapter": "Kafka in Maximo Application Suite 9: queue or event stream", "bar": "Kafka: queue or event stream", "narration":
   "Kafka appears in two quite different roles, and mixing them up causes confusion in design reviews. "
   "First, Kafka as the queue provider. Manage can use Kafka topics as its integration queues, inbound and outbound, in place of JMS. "
   "Each topic behaves as a point-to-point queue, cron tasks consume the messages, and partners never see these topics. "
   "A few behaviours differ from JMS. Messages are not deleted after processing but expire with the topic's retention period. "
   "The message size limit in Manage must match the broker setting. "
   "And a failed message cannot be deleted from Manage. Instead, an operator skips it in Message Reprocessing to release the queue. "
   "Second, Kafka as a business end point. A publish channel whose end point uses the Kafka handler publishes to a topic that other systems subscribe to. "
   "This is an event streaming interface, and it deserves its own contract: topic name, message key, schema, retention, and who may consume it. "
   "Treat the first as platform configuration, owned by the team that runs Maximo Application Suite. Treat the second as an interface, with a specification like any other.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Role 1: Kafka as the queue provider", "end": "Second, Kafka as a business end point", "items": [
        {"t": "Topics as queues", "b": "Inbound and outbound, in place of JMS; partners never see them", "s": "blue", "at": "First, Kafka as the queue provider"},
        {"t": "Retention, not deletion", "b": "Messages expire with the topic's retention period", "at": "Messages are not deleted"},
        {"t": "Size limits match", "b": "Manage message size = broker setting", "at": "The message size limit"},
        {"t": "Skip, don't delete", "b": "Failed messages are skipped in Message Reprocessing", "s": "amber", "at": "a failed message cannot be deleted"}]},
      {"kind": "cards", "heading": "Role 2: Kafka as a business end point", "start": "Second, Kafka as a business end point", "spot": False, "cols": 2, "items": [
        {"t": "Event streaming interface", "b": "Publish channel with the Kafka handler; other systems subscribe", "s": "blue", "at": "Second, Kafka as a business end point"},
        {"t": "Its own contract", "b": "Topic name · message key · schema · retention · who may consume", "s": "navy", "at": "it deserves its own contract"},
        {"t": "Role 1 = platform configuration", "b": "Owned by the team that runs Maximo Application Suite", "at": "Treat the first as platform"},
        {"t": "Role 2 = an interface", "b": "With a specification like any other", "at": "Treat the second as an interface"}]}]}},

  {"id": "08", "chapter": "Error handling and reprocessing", "narration":
   "Error handling is a design decision, not something to add after the first incident. "
   "For each interface, record how each error class is handled, who is told, and who may reprocess. "
   "For queued traffic, Message Reprocessing and Message Tracking remain the operator's tools. "
   "For REST traffic, the caller needs its own error store, holding the payload, the BMXAA code and a correlation ID. "
   "Two choices deserve explicit agreement. First, whether a failed message must block the queue, which is sequential, "
   "or can be set aside while later messages continue, which is continuous. "
   "A blocked queue protects order, but can hold up a whole partner for one bad record. "
   "Second, who may edit a payload before reprocessing. Editing is sometimes the fastest fix, but limit it to named roles, and log it.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Error handling is a design decision", "end": "Two choices deserve", "cols": 3, "items": [
        {"t": "Per interface", "b": "How each error class is handled, who is told, who may reprocess", "s": "navy", "at": "For each interface, record"},
        {"t": "Queued traffic", "b": "Message Reprocessing and Message Tracking", "at": "For queued traffic"},
        {"t": "REST traffic", "b": "Caller's own error store: payload, BMXAA code, correlation ID", "at": "For REST traffic"}]},
      {"kind": "cards", "heading": "Two choices to agree explicitly", "start": "Two choices deserve", "cols": 2, "items": [
        {"t": "Block or set aside?", "b": "Sequential protects order but one bad record can hold up a partner. Continuous keeps flowing", "s": "amber", "at": "First, whether a failed message"},
        {"t": "Who may edit a payload?", "b": "Sometimes the fastest fix: named roles only, and logged", "s": "amber", "at": "Second, who may edit"}]}]}},

  {"id": "09", "chapter": "Ordering, duplicates and idempotency", "bar": "Ordering and idempotency", "narration":
   "Messages will occasionally be delivered twice, after a time-out or a retry. Design receivers so that a repeated message does no harm. "
   "Use a stable business key, such as work order number and site, and apply a change only if its change date is newer than what is already held. "
   "For outbound events, include enough of the record that the receiver can act on the latest state, rather than replaying a sequence of partial changes. "
   "That is what idempotent means in practice: the same message twice, and the same result once.",
   "visual": {"kind": "flow", "heading": "Ordering, duplicates and idempotency", "w": 360, "nodes": [
      {"t": "Delivered twice", "b": "After a time-out or a retry", "s": "amber", "at": "delivered twice"},
      {"t": "Stable business key", "b": "Work order number + site (synthetic)", "at": "Use a stable business key"},
      {"t": "Newer change only", "b": "Apply only if the change date is newer than what is held", "at": "apply a change only"},
      {"t": "Latest state", "b": "Outbound events carry enough of the record", "s": "green", "at": "For outbound events"}],
      "band": {"t": "Idempotent in practice", "b": "The same message twice, the same result once", "s": "navy", "at": "That is what idempotent means"}}},

  {"id": "10", "chapter": "Patterns we steer away from", "bar": "Patterns to avoid", "narration":
   "Five patterns we steer away from. Chains of synchronous calls, where Manage calls a middleware service that calls a third system that calls back into Manage. "
   "Every link adds latency and a failure point. Break the chain with a queue where an answer is not needed straight away. "
   "Desktop tools as production interfaces. A spreadsheet macro run by one person every Monday works until that person is away. "
   "If a load is regular, give it an owner, a schedule and monitoring, or replace it with a proper interface. "
   "Aggressive polling. A partner querying every minute for changes that happen a few times a day costs capacity and hides failures inside normal noise. "
   "One object structure for every partner, so any change affects them all and every partner sees every field. Give each interface its own structure. "
   "And mapping logic scattered across layers, which makes every change a three-team investigation. Decide where mapping lives for each interface, and keep it there.",
   "visual": {"kind": "cards", "heading": "Patterns we steer away from", "cols": 3, "items": [
      {"t": "Chains of synchronous calls", "b": "Break the chain with a queue", "s": "red", "at": "Chains of synchronous calls"},
      {"t": "Desktop tools in production", "b": "Owner, schedule, monitoring, or a proper interface", "s": "red", "at": "Desktop tools as production"},
      {"t": "Aggressive polling", "b": "Costs capacity, hides failures in noise", "s": "red", "at": "Aggressive polling"},
      {"t": "One object structure for all", "b": "Give each interface its own structure", "s": "red", "at": "One object structure for every partner"},
      {"t": "Scattered mapping logic", "b": "Decide where mapping lives, keep it there", "s": "red", "at": "And mapping logic scattered"}]}},

  {"id": "11", "chapter": "How we approach pattern design", "bar": "Our approach", "narration":
   "Our approach is a short workshop per interface group. We answer the four questions, and record the chosen pattern with its reason in the interface catalogue. "
   "We design error classes, queue behaviour and reprocessing rights before build starts. "
   "And we test failure paths as carefully as the happy path: partner down, bad data, expired key and duplicate delivery. "
   "The output is a pattern and a reason for each interface, a queue and error handling design, "
   "and a set of failure tests that run before go-live and after every upgrade.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "flow", "heading": "How we approach pattern design", "end": "The output is", "nodes": [
        {"t": "Workshop", "b": "Per interface group: the four questions", "at": "a short workshop"},
        {"t": "Catalogue", "b": "Pattern and reason recorded", "at": "record the chosen pattern"},
        {"t": "Design failure", "b": "Error classes, queue behaviour, reprocessing rights", "at": "We design error classes"},
        {"t": "Test failure paths", "b": "Partner down · bad data · expired key · duplicate", "s": "green", "at": "we test failure paths"}]},
      {"kind": "check", "heading": "What good looks like", "start": "The output is", "items": [
        {"t": "A pattern and a reason for each interface", "at": "a pattern and a reason"},
        {"t": "A queue and error handling design", "at": "a queue and error handling design"},
        {"t": "Failure tests before go-live and after every upgrade", "at": "a set of failure tests"}]}]}},

  {"id": "12", "chapter": "Next", "narration":
   "The full article, with the inbound and outbound comparisons, is at scaitechs.com, in Insights. "
   "Next in the series, episode three: secure data exchange for Maximo and Maximo Application Suite. Subscribe to follow the series. Thanks for watching.",
   "visual": {"kind": "end", "title": "Integration Patterns That Hold Up",
              "subtitle": "Read the full article at www.scaitechs.com/insights",
              "next": "Episode 3: Secure Data Exchange for Maximo and Maximo Application Suite"},
   "notes": "End card (renderer v3): title, article link, 'Next in this series', author block with LinkedIn, website, email and phone. Right and lower areas clear for YouTube end-screen elements; 20 s hold follows."},
 ]}
