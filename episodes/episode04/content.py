# Episode 4 content v2.0: Lightweight Integration Governance for Maximo and Maximo Application Suite.
# Source: long-video script v2.0 for the article "Lightweight Integration Governance for Maximo and Maximo Application Suite" (scaitechs.com, Insights).
# Narration = captions. Presenter-free: presenter lines are narration, challenger questions are spoken by the narrator and shown as cards.
# All examples are synthetic.

EP = {
 "name": "Episode04_v2.0", "narration": "Episode04_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
 "title": "Lightweight Integration Governance for Maximo and Maximo Application Suite",
 "series_line": "Maximo Application Suite 9 Integration, Episode 4 of 5.",
 "source": "Episode 4 script v2.0, from the article 'Lightweight Integration Governance for Maximo and Maximo Application Suite' (scaitechs.com, Insights)",
 "hold": 20.0,
 "sections": [
  {"id": "00", "chapter": "Title", "narration":
   "Maximo Application Suite 9 Integration. Episode four: lightweight integration governance, for Maximo and Maximo Application Suite.",
   "visual": {"kind": "title", "kicker": "Maximo Application Suite 9 Integration · Episode 4 of 5",
              "title": "Lightweight Integration Governance for Maximo and Maximo Application Suite",
              "subtitle": "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture"},
   "notes": "Title card (house style). Narrator reads the title."},

  {"id": "01", "chapter": "Why light governance", "narration":
   "Quick question: how many interfaces does your Maximo run? If the honest answer is about twenty, the real number is usually higher. "
   "Some were never documented. Some were changed by a partner without telling anyone. "
   "And some still run under the account of a person who left years ago. "
   "The fix is not a forty-page governance manual that is read once and then forgotten. "
   "It's a handful of artefacts and habits, light enough that teams use them every single time: "
   "a catalogue, a specification, naming and versioning rules, service levels, a runbook, and a review board that takes thirty minutes. "
   "A question we often hear: isn't governance exactly what slows delivery down? "
   "Heavy governance does, because it sits outside the work. Light governance sits inside it. "
   "Every stage of an interface's life updates the same record, so the record stays current because people need it, not because an auditor asks.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "About twenty interfaces? Usually more", "end": "The fix is not", "cols": 3, "spot": False, "items": [
        {"t": "Never documented", "b": "", "s": "red", "at": "never documented"},
        {"t": "Changed without notice", "b": "By a partner", "s": "red", "at": "changed by a partner"},
        {"t": "Running as a leaver", "b": "Under the account of someone who left", "s": "red", "at": "still run under the account"}]},
      {"kind": "cards", "heading": "A handful of artefacts and habits", "start": "The fix is not", "end": "A question we often hear", "cols": 3, "items": [
        {"t": "Catalogue", "b": "", "at": "a catalogue"},
        {"t": "Specification", "b": "", "at": "a specification"},
        {"t": "Naming and versioning", "b": "", "at": "naming and versioning rules"},
        {"t": "Service levels", "b": "", "at": "service levels"},
        {"t": "Runbook", "b": "", "at": "a runbook"},
        {"t": "30-minute review board", "b": "", "s": "navy", "at": "a review board"}]},
      {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "spot": False, "items": [
        {"t": "Doesn't governance slow delivery?", "b": "Heavy governance sits outside the work", "s": "blue", "at": "isn't governance exactly"},
        {"t": "Light governance sits inside it", "b": "Every stage updates the same record", "s": "navy", "at": "Light governance sits inside it"}]}]}},

  {"id": "02", "chapter": "The lifecycle and the catalogue", "bar": "Lifecycle and catalogue", "narration":
   "Every interface moves through the same nine stages, from propose to retire. And every stage updates the catalogue. "
   "Propose creates the row and names the business owner. Design adds the pattern and volumes. Review adds the approval and any conditions. "
   "Operate sets the status to live, with service levels. Retire records the date, and the keys that were revoked. "
   "Keep one catalogue, with one row per interface. A spreadsheet or a wiki table is enough to start; an architecture tool can come later. "
   "Group the fields in eight blocks. Identity and status. Parties and owners. Pattern and trigger. "
   "Manage artefacts, from object structures to integration users. Data, with classification and volumes. "
   "Security, with key and certificate expiry. Operations, with the service level tier and alert route. "
   "And lifecycle, with review dates and planned retirement. "
   "Here's one synthetic row. Interface zero zero one sends work order costs to finance through a publish channel on a sequential queue. "
   "It's tier one. The alert fires on any error older than fifteen minutes. "
   "In one line, you know what it is, who owns it, and when to worry. "
   "A question we often hear: where do I get the first version from? "
   "From what is running, never from memory. External systems, channels, end points, scripts, cron tasks, API keys, "
   "and the gateway logs, which reveal callers nobody remembers.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "flow", "heading": "Nine stages, one record", "end": "Keep one catalogue", "w": 300, "nodes": [
        {"t": "Propose", "b": "Row created, business owner named", "at": "Propose creates the row"},
        {"t": "Design", "b": "Pattern and volumes", "at": "Design adds"},
        {"t": "Review", "b": "Approval and conditions", "at": "Review adds"},
        {"t": "Build", "b": ""}, {"t": "Test", "b": ""}, {"t": "Promote", "b": ""},
        {"t": "Operate", "b": "Live, with service levels", "s": "green", "at": "Operate sets the status"},
        {"t": "Change", "b": ""},
        {"t": "Retire", "b": "Date and revoked keys", "s": "grey", "at": "Retire records the date"}]},
      {"kind": "cards", "heading": "One catalogue, eight blocks", "start": "Keep one catalogue", "end": "Here's one synthetic row", "cols": 4, "items": [
        {"t": "Identity", "b": "And status", "at": "Identity and status"},
        {"t": "Parties", "b": "And owners", "at": "Parties and owners"},
        {"t": "Pattern", "b": "And trigger", "at": "Pattern and trigger"},
        {"t": "Manage artefacts", "b": "Object structures to integration users", "at": "Manage artefacts"},
        {"t": "Data", "b": "Classification, volumes", "at": "Data, with classification"},
        {"t": "Security", "b": "Key and certificate expiry", "at": "Security, with key"},
        {"t": "Operations", "b": "Tier and alert route", "at": "Operations, with the service level"},
        {"t": "Lifecycle", "b": "Review dates, retirement", "at": "And lifecycle"}]},
      {"kind": "window", "title": "Interface catalogue (synthetic extract)", "start": "Here's one synthetic row", "rows": [
        {"t": "INT-001  Work order costs to finance", "b": "Publish channel · sequential queue", "s": "navy", "at": "Interface zero zero one"},
        {"t": "Tier 1", "b": "Alert: any error older than 15 minutes", "s": "amber", "at": "It's tier one"},
        {"t": "First version", "b": "From what is running, never from memory", "s": "green", "at": "From what is running"}],
        "side": [
        {"t": "Where do I get the first version?", "b": "", "s": "blue", "at": "where do I get the first version"},
        {"t": "Gateway logs", "b": "Reveal callers nobody remembers", "s": "navy", "at": "the gateway logs"}]}]}},

  {"id": "03", "chapter": "One specification template", "bar": "Specification template", "narration":
   "Use the same specification template for every interface, so reviewers always know where to look. Ours has sixteen headings. "
   "Three of them are the ones most often left thin, and they matter most once the interface is live. "
   "Error handling should say which errors retry, how often, and what happens after that. "
   "Transport errors, such as a time-out, retry on a schedule. Business errors, such as an unknown cost centre, never retry. "
   "They go to Message Reprocessing, and a named person is alerted. "
   "Ordering and idempotency should name the business key the receiver uses, and say what happens to duplicates and late arrivals. "
   "For a purchase order interface, that might be the order number, the revision and the site. "
   "A lower revision is logged and ignored, and the same revision twice changes nothing. "
   "And monitoring should state a threshold someone can act on, such as any error on a critical interface for more than fifteen minutes. "
   "Keep the field mapping as a table attached to the specification, never as prose: source field, target field, rule, and an example.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Sixteen headings: three most often left thin", "end": "Transport errors", "cols": 3, "items": [
        {"t": "Error handling", "b": "Which errors retry, how often, what then", "s": "amber", "at": "Three of them"},
        {"t": "Ordering and idempotency", "b": "Business key, duplicates, late arrivals", "s": "amber", "at": "most often left thin"},
        {"t": "Monitoring", "b": "A threshold someone can act on", "s": "amber", "at": "they matter most"}]},
      {"kind": "window", "title": "Specification extracts (synthetic)", "start": "Transport errors", "rows": [
        {"t": "Transport errors retry 3 times: 5, 15, 45 minutes", "b": "Such as a time-out", "at": "Transport errors"},
        {"t": "Business errors never retry", "b": "Message Reprocessing, named owner alerted", "s": "amber", "at": "Business errors"},
        {"t": "Receiver key: PONUM + REVISIONNUM + SITEID", "b": "Lower revision: log and ignore. Same revision twice: no-op", "at": "the order number, the revision and the site"},
        {"t": "Alert: any error on a critical interface > 15 minutes", "b": "Monitoring threshold", "s": "navy", "at": "monitoring should state"}],
        "side": [{"t": "Field mapping as a table", "b": "Source, target, rule, example. Never prose", "s": "green", "at": "Keep the field mapping"}]}]}},

  {"id": "04", "chapter": "Names and versions", "narration":
   "Naming next. Use a short organisation prefix, and never the prefixes reserved for product objects, such as MX. "
   "Enterprise services, publish channels and invocation channels share one stem, with a suffix of ES, PC or IC. "
   "End points keep the same name in every environment; only the values differ. "
   "Integration users take an INT prefix, with A and B versions if you rotate keys between two accounts. "
   "Agree the versioning rules before the first change request arrives. "
   "A new optional field is a minor version, and consumers must ignore fields they don't recognise. "
   "A removed or renamed field, a changed meaning, or a new mandatory field is a major version: "
   "a new object structure or topic, run in parallel, with a retirement date in the catalogue. "
   "A question we often hear: what about a small change to a status mapping? "
   "That's the dangerous one. Nothing fails, and the numbers quietly move. Treat any mapping change as breaking. Always.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "window", "title": "Naming rules (synthetic prefix ACM)", "end": "Agree the versioning rules", "rows": [
        {"t": "Prefix  ACM, never MX", "b": "Short organisation prefix", "at": "a short organisation prefix"},
        {"t": "ACMFINWO_ES · ACMFINWO_PC · ACMFINWO_IC", "b": "One stem, suffix ES, PC or IC", "at": "share one stem"},
        {"t": "End point: same name in every environment", "b": "Only the values differ", "at": "End points keep the same name"},
        {"t": "INTFINA · INTFINB", "b": "INT prefix, A and B for key rotation", "at": "Integration users take an INT prefix"}],
        "side": [
        {"t": "MXWO_COPY2", "b": "Avoid", "s": "red", "at": "never the prefixes reserved"},
        {"t": "ACMFINWO", "b": "Use", "s": "green", "at": "share one stem"}]},
      {"kind": "cards", "heading": "Versioning rules", "start": "Agree the versioning rules", "cols": 3, "items": [
        {"t": "Minor", "b": "New optional field; consumers ignore unknown fields", "s": "green", "at": "A new optional field"},
        {"t": "Major", "b": "Removed, renamed, changed meaning, new mandatory: new structure or topic, in parallel", "s": "amber", "at": "is a major version"},
        {"t": "Mapping change", "b": "Nothing fails, numbers quietly move: always breaking", "s": "red", "at": "Treat any mapping change as breaking"}]}]}},

  {"id": "05", "chapter": "Service levels and monitoring", "bar": "Service levels and monitoring", "narration":
   "A service level is only useful if you can measure it from a signal you already collect. Three tiers cover most landscapes. "
   "Tier one, such as costs to finance: data fresh within fifteen minutes, errors handled within fifteen minutes, an on-call alert route, "
   "and a daily reconciliation of counts and totals. Tier two, within four hours. Tier three, by the next working day. "
   "Then decide, interface by interface, what is watched and who gets the alert. "
   "Errors in Message Reprocessing. Stuck messages in Message Tracking. "
   "For Kafka, consumer lag, and whether the consuming cron tasks are running. "
   "For REST, error rates per partner key, where a spike in 401 responses can mean an expired or misused key. "
   "And expiry alerts at sixty and thirty days. "
   "One Kafka detail deserves a governance decision. Messages leave the topic when the retention time is exceeded, "
   "and Message Reprocessing is how you skip a failed one. So set retention against your service levels, not against the default.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Three service level tiers", "end": "Then decide, interface by interface", "cols": 3, "items": [
        {"t": "Tier 1", "b": "Fresh and handled within 15 minutes · on-call · daily reconciliation", "s": "navy", "at": "Tier one"},
        {"t": "Tier 2", "b": "Within 4 hours", "s": "blue", "at": "Tier two"},
        {"t": "Tier 3", "b": "Next working day", "s": "grey", "at": "Tier three"}]},
      {"kind": "cards", "heading": "What is watched, who is alerted", "start": "Then decide, interface by interface", "end": "One Kafka detail", "cols": 3, "items": [
        {"t": "Message Reprocessing", "b": "Errors", "at": "Errors in Message Reprocessing"},
        {"t": "Message Tracking", "b": "Stuck messages", "at": "Stuck messages"},
        {"t": "Kafka", "b": "Consumer lag, cron tasks running", "at": "consumer lag"},
        {"t": "REST", "b": "Error rate per partner key; 401 spikes", "at": "error rates per partner key"},
        {"t": "Expiry", "b": "Keys and certificates at 60 and 30 days", "at": "expiry alerts"}]},
      {"kind": "cards", "heading": "A Kafka governance decision", "start": "One Kafka detail", "cols": 2, "items": [
        {"t": "Processed messages are not deleted", "b": "They leave when retention expires; skip failures in Message Reprocessing", "s": "amber", "at": "Messages leave the topic"},
        {"t": "Set retention", "b": "Against your service levels, not the default", "s": "navy", "at": "set retention against"}]}]}},

  {"id": "06", "chapter": "The error-handling runbook", "bar": "Error-handling runbook", "narration":
   "Every interface gets a runbook. One or two pages, written before go-live, not during the first incident. "
   "It covers how to check the interface's health, the known errors and what to do about each, how to restart a stopped sequential queue, "
   "how to rotate the key and renew certificates, and which role to call on the partner side. "
   "The heart of it is one decision. Transport errors retry automatically, then become an incident. "
   "Business errors need a person: correct the data in Maximo and reprocess. "
   "And if it can't be corrected, the business owner decides whether to hold or skip, and the skip is recorded with the message ID. "
   "A question we often hear: who actually presses the button? "
   "The reprocessing owner, named on the catalogue row. That's the next chapter.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "check", "heading": "One runbook per interface", "end": "The heart of it", "items": [
        {"t": "Health check", "at": "how to check the interface's health"},
        {"t": "Known errors and actions", "at": "the known errors"},
        {"t": "Restart a stopped sequential queue", "at": "how to restart"},
        {"t": "Key rotation and certificate renewal", "at": "how to rotate the key"},
        {"t": "Partner contacts by role", "at": "which role to call"}]},
      {"kind": "flow", "heading": "A failed message: one decision", "start": "The heart of it", "nodes": [
        {"t": "Transport error", "b": "Automatic retry, then incident", "s": "blue", "at": "Transport errors retry automatically"},
        {"t": "Business error", "b": "A person corrects the data and reprocesses", "s": "amber", "at": "Business errors need a person"},
        {"t": "Cannot correct", "b": "Business owner: hold or skip, recorded with message ID", "s": "red", "at": "if it can't be corrected"},
        {"t": "Who presses the button?", "b": "The reprocessing owner on the catalogue row", "s": "navy", "at": "The reprocessing owner"}]}]}},

  {"id": "07", "chapter": "Owners and the 30-minute board", "bar": "Owners and the board", "narration":
   "Two roles are missing more often than any other. The business owner, who decides data rules and accepts the risk of a workaround. "
   "And the reprocessing owner, who decides whether a failed message is fixed, resubmitted or skipped. "
   "Without them, errors sit in queues until a user complains. "
   "A light review board keeps standards without slowing delivery. "
   "The integration lead chairs it, with platform, security and the business owner, and a quorum of three. "
   "Thirty minutes, weekly or fortnightly. It looks only at new interfaces, breaking changes, new partners, new authentication methods, "
   "and exceptions to policy. Minor additive changes need peer review only. "
   "Its inputs are the catalogue row, the specification and a twelve-point checklist. Is the route decision recorded? Are both owners named? "
   "Is there one integration user per partner, with key expiry and rotation? Are the retry rules, the idempotency key and the alert thresholds written down? "
   "Is there a regression collection with negative cases? "
   "And keep the board honest: hold every condition as an open item on the row, so the next review starts by closing it.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "The two roles most often missing", "end": "A light review board", "cols": 2, "items": [
        {"t": "Business owner", "b": "Decides data rules, accepts workaround risk", "s": "navy", "at": "The business owner"},
        {"t": "Reprocessing owner", "b": "Fix, resubmit or skip a failed message", "s": "navy", "at": "the reprocessing owner"}],
        "note": "RACI: business owner, technical owner, reprocessing owner, integration lead, platform team, partner"},
      {"kind": "cards", "heading": "A 30-minute review board", "start": "A light review board", "end": "Its inputs are", "cols": 3, "items": [
        {"t": "Chair and quorum", "b": "Integration lead; platform, security, business owner; quorum of three", "at": "The integration lead chairs"},
        {"t": "30 minutes", "b": "Weekly or fortnightly", "at": "Thirty minutes"},
        {"t": "Scope", "b": "New interfaces, breaking changes, new partners, new authentication, exceptions", "at": "It looks only at"}]},
      {"kind": "check", "heading": "From the twelve-point checklist", "start": "Its inputs are", "items": [
        {"t": "Route decision recorded", "at": "Is the route decision recorded"},
        {"t": "Both owners named", "at": "Are both owners named"},
        {"t": "One integration user per partner, key expiry and rotation", "at": "one integration user per partner"},
        {"t": "Retry rules, idempotency key, alert thresholds", "at": "Are the retry rules"},
        {"t": "Regression collection with negative cases", "at": "regression collection"},
        {"t": "Conditions held as open items on the row", "s": "navy", "at": "hold every condition"}]}]}},

  {"id": "08", "chapter": "Three scenarios and how we start", "bar": "Scenarios and how to start", "narration":
   "Three synthetic scenarios. A rail depot operator believed it ran twenty interfaces. "
   "The catalogue, built from configuration and logs, found thirty-four, and six were running under the account of someone who had left. "
   "A university estates team changed one status mapping. Nothing failed, and month-end commitments dropped by a fifth. "
   "A daily reconciliation would have caught it the next morning. "
   "And a food manufacturer's Kafka consumer stopped on a bank holiday Friday. By Tuesday, Friday's readings had expired from the topic. "
   "The fix was governance: a lag alert, and retention longer than the longest holiday. "
   "So how do you start? Not with policy. Build the catalogue in three days, name owners and tiers, write five worked specifications, "
   "publish the one-page rules, and hold the first board on day ten.",
   "visual": {"kind": "multi", "scenes": [
      {"kind": "cards", "heading": "Three synthetic scenarios", "end": "So how do you start", "cols": 3, "items": [
        {"t": "Rail depot operator", "b": "20 interfaces believed, 34 found, 6 running as a leaver", "s": "red", "at": "A rail depot operator"},
        {"t": "University estates team", "b": "One status mapping changed: commitments down by a fifth, no error", "s": "amber", "at": "A university estates team"},
        {"t": "Food manufacturer", "b": "Kafka consumer stopped on a bank holiday; readings expired", "s": "amber", "at": "a food manufacturer"}],
        "note": "Synthetic scenarios"},
      {"kind": "flow", "heading": "A ten-day start", "start": "So how do you start", "nodes": [
        {"t": "Days 1 to 3", "b": "Build the catalogue", "at": "Build the catalogue"},
        {"t": "Days 4 to 5", "b": "Owners and tiers", "at": "name owners and tiers"},
        {"t": "Days 6 to 8", "b": "Five worked specifications", "at": "five worked specifications"},
        {"t": "Day 9", "b": "One-page rules", "at": "publish the one-page rules"},
        {"t": "Day 10", "b": "First board", "s": "green", "at": "hold the first board"}]}]}},

  {"id": "09", "chapter": "Close", "narration":
   "One catalogue, updated at every stage. A named reprocessing owner for every interface. And mapping changes treated as breaking. "
   "The full article, with the templates and checklists from this video, is at scaitechs.com, in Insights. "
   "Next in the series: what breaks in integrations, from Maximo 7.6.1.2 to Maximo Application Suite 9. "
   "Thanks for watching. The voice in this video is AI-generated. "
   "Examples are synthetic; always validate with the vendor's documentation and your own testing.",
   "visual": {"kind": "end", "title": "Lightweight Integration Governance",
              "subtitle": "Read the full article at www.scaitechs.com/insights",
              "next": "Episode 5: What Breaks in Integrations from Maximo 7.6.1.2 to Maximo Application Suite 9"},
   "notes": "End card: title, article link, next episode, author block. Disclaimer spoken. 20 s hold for YouTube end-screen elements."},
 ]}
