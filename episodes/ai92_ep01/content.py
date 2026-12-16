# Maximo Application Suite 9.2 and AI, Episode 1: The Agentic Maximo Assistant.
# Source of truth: scaitechs.com article "The Agentic Maximo Assistant in Maximo Application Suite 9.2: What IBM Maximo 7.6 Teams Should Know". Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec
from series_ai92 import cards

EP = ep_meta("AI92", 1, "Article 'The Agentic Maximo Assistant in Maximo Application Suite 9.2: What IBM Maximo 7.6 Teams Should Know' (scaitechs.com, Insights)", version="1.0")
EP["date"] = "13 December 2026"
EP["summary"] = "What IBM's public documentation says about agentic workflows in the Maximo Assistant in Maximo Application Suite 9.2, how the assistant, the Maximo AI Service and the Maximo MCP server fit together, and a readiness checklist for IBM Maximo 7.6 teams."
EP["article_url"] = "https://www.scaitechs.com/insights-mas92-agentic-maximo-assistant"
EP["tags"] = "#Maximo #MaximoApplicationSuite #IBMMaximo #AgenticAI #EAM #AssetManagement"
EP["sections"] = [
 title_sec("AI92", 1),

 {"id": "01", "chapter": "Why This Matters Now", "bar": "Why now", "narration":
  "Many organisations still run IBM Maximo 7.6 and are planning the move to Maximo Application Suite. "
  "IBM's support pages state that dual support for Maximo Asset Management 7.6.1 under a Maximo Application Suite licence ends on 30 April 2027, and that customers on a perpetual trade-up must complete their migration by that date. "
  "So for most IBM Maximo 7.6 teams, the question is now when to upgrade, not whether. "
  "Maximo Application Suite 9.2, released by IBM on 25 June 2026, adds a new reason to look closely at the target platform: AI that sits inside the flow of work, rather than beside it. "
  "The most visible part of that is the Maximo Assistant, which in 9.2 gains agentic workflows. "
  "In this episode we summarise what IBM's public documentation says, how the pieces fit together, and what IBM Maximo 7.6 teams can do now. Where we give our own view, we say so.",
  "visual": cards("Why the Timing Matters", [
     ("30 April 2027", "Dual support for Maximo 7.6.1 ends", "30 April 2027", "red"),
     ("25 June 2026", "Maximo Application Suite 9.2 released", "released by IBM on 25 June 2026", "blue"),
     ("AI in the flow of work", "Agentic workflows in the Maximo Assistant", "gains agentic workflows", "green")])},

 {"id": "02", "chapter": "The Assistant Before 9.2", "bar": "Before 9.2", "narration":
  "The Maximo AI assistant was already available from Maximo Application Suite 9.1, in Maximo Manage, Maximo Health, the Operational Dashboard and asset dashboards. "
  "IBM's documentation describes it answering requests about work orders, service requests and assets: finding overdue work orders, summing costs per site, or listing assets at risk. "
  "The same documentation is clear about its limits in that form. It is an enterprise tool, not a general chat assistant. It could find and retrieve data, but it could not automate tasks or create or change records. "
  "And it never returns data that the user does not already have access to.",
  "visual": cards("The Assistant in 9.1", [
     ("Where it ran", "Manage · Health · Operational Dashboard · asset dashboards", "Maximo Manage, Maximo Health"),
     ("What it did", "Find and retrieve: overdue work, costs per site, assets at risk", "finding overdue work orders", "blue"),
     ("What it could not do", "Automate tasks or change records", "could not automate tasks", "amber"),
     ("Security", "Only data the user can already see", "does not already have access to", "green")], cols=2)},

 {"id": "03", "chapter": "What Is New in 9.2", "bar": "What is new", "narration":
  "In its article on Maximo Assistant, IBM presents agentic workflows as the biggest change to the assistant since launch. Summarised in our words, there are five points. "
  "First, a supervisor agent receives each request, works out the user's intent, breaks it into logical steps, and completes them with the tools available to the assistant. "
  "Second, multistep tasks from one request: IBM's examples include technician work planning, status updates, issue reporting, follow-up tasks, and supervisor backlog and escalation handling. "
  "Third, why, how and what-next questions, answered with context rather than lists of records. "
  "Fourth, built-in tools: knowledge search on asset lifecycle topics, product guidance from IBM Maximo documentation, conversational data retrieval, and condition insights that summarise asset health and likely causes. "
  "Fifth, create and update actions through the Maximo MCP server, such as changing work order status, creating follow-up work orders and raising service requests. "
  "IBM's 9.2 announcement also brings the assistant to mobile, so technicians can find asset information, check history and complete work by asking in plain language.",
  "visual": {"kind": "multi", "scenes": [
     cards("Agentic Workflows: Five Points", [
       ("Supervisor agent", "Intent · steps · tools", "a supervisor agent", "blue"),
       ("Multistep tasks", "One request, several steps", "multistep tasks from one request"),
       ("Why, how, what next", "Answers with context", "why, how and what-next questions"),
       ("Built-in tools", "Knowledge · guidance · data · condition insights", "built-in tools"),
       ("Create and update", "Through the Maximo MCP server", "create and update actions", "green")], end="IBM's 9.2 announcement also"),
     cards("Maximo Assistant on Mobile", [
       ("Field technicians", "Find asset information, check history, complete work in plain language", "brings the assistant to mobile", "blue")], start="IBM's 9.2 announcement also")]}},

 {"id": "04", "chapter": "What Is Still Future-Dated", "bar": "Future-dated", "narration":
  "One point needs care. IBM's article says that automation scripts will become usable as custom tools for advanced multistep tasks, with the example of looking up which breakdown codes an asset supports when reporting downtime. "
  "The wording is in the future tense. Our reading is simple: confirm it in the current IBM documentation for your exact release before you plan work that depends on it.",
  "visual": cards("Check Before You Plan", [
     ("Automation scripts as custom tools", "Described by IBM in the future tense", "automation scripts will become usable", "amber"),
     ("Our advice", "Confirm in the documentation for your exact release", "confirm it in the current IBM documentation", "green")])},

 {"id": "05", "chapter": "How the Pieces Fit Together", "bar": "Three layers", "narration":
  "It helps to separate three layers, because they are often blurred in conversation. "
  "The Maximo Assistant is the user-facing experience in Maximo Manage and on mobile, orchestrated in 9.2 by the supervisor agent. "
  "Maximo AI Service is the platform service underneath. IBM's deployment guide lists its features: the AI assistant, which turns natural language into Maximo OSLC queries, problem code recommendations, field value recommendations, similar work order search, and recommendations for asset boundaries and failure lists in Reliability Strategies, each paired with an IBM Granite model. "
  "The Maximo MCP server is the bridge that lets external agents and tools work with Maximo. That is the subject of the next episode. "
  "IBM's product page adds an important principle: AI works under the same governance the organisation already applies. Role-aware access means the assistant works within existing Maximo security, not around it.",
  "visual": {"kind": "flow", "heading": "Three Layers", "nodes": [
     {"t": "Maximo Assistant", "b": "User experience in Manage and on mobile", "s": "blue", "at": "The Maximo Assistant is the user-facing"},
     {"t": "Maximo AI Service", "b": "Platform service · IBM Granite models", "at": "Maximo AI Service is the platform service"},
     {"t": "Maximo MCP server", "b": "Bridge for external agents and tools", "s": "navy", "at": "The Maximo MCP server is the bridge"},
     {"t": "Maximo security", "b": "Same governance, role-aware access", "s": "green", "at": "Role-aware access"}]}},

 {"id": "06", "chapter": "What This Means for Maximo 7.6 Teams", "bar": "Our analysis", "narration":
  "From here on, this is our own analysis, not IBM's. Four points stand out. "
  "Data quality becomes visible to everyone. An assistant that answers what to do next draws on work history, asset records, failure codes and procedures. A report hides poor data in a filter; a conversational assistant may show it in front of a technician. So plan data cleansing with AI use in mind, not only the target schema. "
  "Security groups need a fresh review. Because the assistant respects user access, the quality of its answers depends on how groups, sites and organisations are set up. Check who can change work order status, create work orders and raise service requests, because those are exactly the actions IBM lists as AI-assisted. "
  "Automation scripts gain a second life. A script that was only ever called by a known launch point might one day be called by an agent on behalf of a user. Catalogue them now: purpose, inputs, side effects, owner, and whether they are safe to run repeatedly. "
  "And infrastructure and licensing need early attention. IBM's deployment guide lists Red Hat OpenShift 4.16 or later, an IBM watsonx.ai instance, object storage and DB2 among the prerequisites. We have not found public pricing for the agentic features, so confirm commercial terms with IBM or your business partner.",
  "visual": cards("Our Analysis: Four Points", [
     ("Data quality becomes visible", "Plan cleansing with AI use in mind", "Data quality becomes visible", "amber"),
     ("Review security groups", "Who can change status, create work, raise requests", "Security groups need a fresh review", "blue"),
     ("Catalogue automation scripts", "Purpose · inputs · side effects · owner", "Automation scripts gain a second life"),
     ("Size and license early", "OpenShift · watsonx.ai · storage · DB2", "infrastructure and licensing need early attention", "navy")], cols=2)},

 {"id": "07", "chapter": "A Practical Readiness Checklist", "bar": "Readiness checklist", "narration":
  "Here is the readiness checklist our team suggests for IBM Maximo 7.6 teams that want to use the agentic assistant soon after the upgrade. "
  "Pick three to five target conversations, such as showing overdue corrective work at a site and drafting follow-up tasks, and use them to decide which data matters most. "
  "Profile the data behind those conversations: failure codes, problem codes, asset hierarchy, meters and work logs. "
  "Review security groups for create and update rights. "
  "Inventory automation scripts, with a short risk note for each. "
  "Size the AI Service platform against IBM's published prerequisites, or confirm the SaaS route. "
  "Plan a controlled pilot: read-only first, then write actions under review. "
  "And agree success measures in advance, such as time to find asset history.",
  "visual": {"kind": "check", "heading": "Readiness Checklist", "items": [
     {"t": "Pick three to five target conversations", "at": "Pick three to five target conversations"},
     {"t": "Profile the data behind them", "at": "Profile the data behind those conversations"},
     {"t": "Review create and update rights", "at": "Review security groups for create and update rights"},
     {"t": "Inventory automation scripts", "at": "Inventory automation scripts"},
     {"t": "Size the AI Service platform", "at": "Size the AI Service platform"},
     {"t": "Pilot: read-only first, then writes", "at": "Plan a controlled pilot"},
     {"t": "Agree success measures in advance", "at": "agree success measures in advance"}]}},

 {"id": "08", "chapter": "Our View", "bar": "Our view", "narration":
  "The agentic Maximo Assistant is a real change in intent: from an assistant that answers questions to one designed to carry out steps of work. "
  "For IBM Maximo 7.6 teams, the practical lesson is that the upgrade project and AI readiness are now the same project. Clean data, sensible security and well-understood automation make the assistant useful; their absence makes it risky. "
  "We review readiness the way we approach any data migration: profile first, decide second, automate last. Every fact in this episode comes from IBM's public announcements and documentation, listed in the sources of the article.",
  "visual": {"kind": "flow", "heading": "Profile, Decide, Automate", "nodes": [
     {"t": "Profile first", "s": "blue", "at": "profile first"},
     {"t": "Decide second", "at": "decide second"},
     {"t": "Automate last", "s": "green", "at": "automate last"}]}},

 end_sec("AI92", 1),
]
