# Maximo Application Suite 9.2 and AI, Episode 1: The Agentic Maximo Assistant (remake v2.0, presenter-free narration).
# Source: long-video script v2.0 of the article "The Agentic Maximo Assistant in Maximo Application Suite 9.2", enriched edition v2.0 (scaitechs.com, Insights). Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec
from series_ai92 import cards


def N(t, b="", at=None, s=None):
    d = {"t": t}
    if b: d["b"] = b
    if at: d["at"] = at
    if s: d["s"] = s
    return d


def ask(q, at, start=None, end=None):
    v = cards("A Question We Often Hear", [(q, "", at, "amber")], cols=1)
    if start: v["start"] = start
    if end: v["end"] = end
    return v


EP = ep_meta("AI92", 1, "Article 'The Agentic Maximo Assistant in Maximo Application Suite 9.2', enriched edition v2.0, long-video script v2.0 (scaitechs.com, Insights)", version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["summary"] = "What IBM's public documentation says about agentic workflows in the Maximo Assistant in Maximo Application Suite 9.2: the supervisor agent and its tools, the five layers behind one request, a fast-moving release picture, the governance to put in place before write actions, the data the assistant will expose, three invented scenarios and a readiness checklist."
EP["article_url"] = "https://www.scaitechs.com/insights-mas92-agentic-maximo-assistant"
EP["tags"] = "#Maximo #MaximoApplicationSuite #IBMMaximo #AgenticAI #EAM #AssetManagement"
EP["sections"] = [
 title_sec("AI92", 1),

 {"id": "01", "chapter": "Why This Matters Now", "bar": "Why now", "narration":
  "Here is the short version. Your Maximo upgrade and your AI plan are now the same project. If you treat them separately, you will do the hard work twice. "
  "IBM has set a date. Dual support for Maximo 7.6.1 under a Maximo Application Suite licence ends on 30 April 2027. Customers on a perpetual trade-up must complete their migration by then. "
  "And the release most teams will land on, Maximo Application Suite 9.2, brings an assistant that does not just answer questions. It is designed to carry out steps of work. "
  "A question we often hear: isn't this just a chatbot with a new label? It is the right question to ask. Let's look at what changed, and what it means for your security, your data and your test plan.",
  "visual": {"kind": "multi", "scenes": [
     cards("Why the Timing Matters", [
       ("One project", "Upgrade and AI plan together", "now the same project", "blue"),
       ("25 June 2026", "Maximo Application Suite 9.2 released", "the release most teams will land on", "green"),
       ("30 April 2027", "Dual support for Maximo 7.6.1.x ends", "ends on 30 April 2027", "red")], end="A question we often hear"),
     ask("Isn't this just a chatbot with a new label?", "a chatbot with a new label", start="A question we often hear")]}},

 {"id": "02", "chapter": "The Assistant Before 9.2", "bar": "Before 9.2", "narration":
  "The Maximo AI assistant arrived earlier, in 9.1. IBM's documentation describes it answering requests about work orders, service requests and assets. Find overdue work. Sum costs per site. List assets at risk. "
  "The same page is clear about the limits: it is not a general-purpose chatbot, it cannot create or edit data, and it cannot show you anything you could not already see. "
  "Under the bonnet, a model template translates plain English into a Maximo OSLC query. The query then runs under the user's own security. "
  "That last point is important, and it does not change in 9.2. The assistant can never see more than the person asking. If a planner is restricted to two sites, so is every answer the assistant gives them.",
  "visual": {"kind": "multi", "scenes": [
     cards("Before 9.2", [
       ("Answers questions", "Work orders, service requests and assets", "answering requests about work orders", "blue"),
       ("Not a general-purpose chatbot", "An enterprise tool", "not a general-purpose chatbot"),
       ("Cannot create or edit data", "Read only", "cannot create or edit data", "amber")], end="Under the bonnet"),
     {"kind": "flow", "heading": "How a Question Becomes a Query", "start": "Under the bonnet", "nodes": [
       N("Question in English", "", "translates plain English", "blue"),
       N("nl2oslc model", "Model template"),
       N("OSLC query", "", "Maximo OSLC query"),
       N("Results under the user's security", "", "runs under the user's own security", "green")],
      "band": {"t": "Never more than the person asking", "b": "A planner restricted to two sites gets answers for two sites", "at": "can never see more than the person asking"}}]}},

 {"id": "03", "chapter": "What Agentic Means in 9.2", "bar": "Agentic in 9.2", "narration":
  "In 9.2, every request goes to what IBM calls the supervisor agent for asset lifecycle management. It works out what you want, breaks the request into steps, and completes them with tools. "
  "IBM names four built-in tools: general knowledge search, product guidance drawn from IBM documentation, conversational data retrieval with more ready-to-use objects, and condition insights that summarise asset health and likely causes. "
  "Then come the actions. IBM gives three examples: changing work order status, creating follow-up work orders and creating service requests. They run through the Maximo MCP server, which we cover in episode two. "
  "The announcement also brings the assistant to mobile, so technicians can ask in plain language in the field. "
  "A question we often hear: can I use my automation scripts as tools today? Read IBM's wording carefully. It says you will be able to. "
  "Partners report script-based tools on the MCP server already, but check the documentation for your exact release before you plan around it.",
  "visual": {"kind": "multi", "scenes": [
     cards("Supervisor ALM Agent and Its Tools", [
       ("Supervisor ALM agent", "Intent, steps, tools", "the supervisor agent", "navy"),
       ("General knowledge search", "", "general knowledge search"),
       ("IBM product guidance", "", "product guidance drawn from IBM documentation"),
       ("Data retrieval", "More ready-to-use objects", "conversational data retrieval"),
       ("Condition insights", "Asset health and likely causes", "condition insights", "green"),
       ("MCP tools: create and update", "Through the Maximo MCP server", "Then come the actions", "blue")], cols=3, end="IBM gives three examples"),
     cards("Three Named Actions", [
       ("Change work order status", "", "changing work order status", "blue"),
       ("Create follow-up work order", "", "creating follow-up work orders", "blue"),
       ("Create service request", "", "creating service requests", "blue"),
       ("Also on mobile", "Plain language in the field", "brings the assistant to mobile", "green")], cols=2, start="IBM gives three examples", end="A question we often hear"),
     cards("Automation Scripts as Custom Tools", [
       ("Can I use my automation scripts as tools today?", "A question we often hear", "can I use my automation scripts", "amber"),
       ("\u201cYou will also be able to use any of your automation scripts as custom tools.\u201d", "Future tense in IBM's text: confirm for your release", "It says you will be able to", "amber")], cols=1, start="A question we often hear")]}},

 {"id": "04", "chapter": "Five Layers, One Request", "bar": "Five layers", "narration":
  "Most confusion comes from blurring the layers. So let's separate them. "
  "At the top, the experience: the assistant in Manage, in dashboards and on mobile. Below it, orchestration: the supervisor agent. Then the tools, each doing one job. "
  "Then the AI platform: the Maximo AI Service and the models behind it. And at the bottom, the system of record: Manage, its APIs, its security groups and its audit trail. "
  "Follow one request. A technician asks for overdue corrective work with a repeat failure, and drafts for follow-ups. The agent queries under the technician's rights, summarises condition, and shows drafts. "
  "Nothing is created until the technician confirms. Then the records are created through Maximo's own APIs, under the technician's name. "
  "Here is the insight that matters. The agent has no rights of its own. It can do exactly what its tools and your security groups allow. No more, and no less.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Five Layers", "end": "Follow one request", "items": [
       N("Experience: assistant in Manage, dashboards and mobile", at="At the top, the experience", s="blue"),
       N("Orchestration: supervisor agent", at="Below it, orchestration", s="blue"),
       N("Tools: built-in and MCP", at="Then the tools", s="blue"),
       N("AI platform: Maximo AI Service and models", at="Then the AI platform", s="blue"),
       N("System of record: Manage objects, APIs, security, audit", at="the system of record", s="navy")]},
     {"kind": "flow", "heading": "One Request, Step by Step", "start": "Follow one request", "nodes": [
       N("Technician asks", "Overdue corrective work, repeat failure", "A technician asks", "blue"),
       N("Agent queries", "Under the technician's rights", "The agent queries"),
       N("Drafts shown", "Condition summary and follow-ups", "shows drafts"),
       N("Technician confirms", "Nothing created before this", "Nothing is created until", "amber"),
       N("Records created", "Maximo APIs, technician's name", "records are created through", "green")],
      "band": {"t": "The agent has no rights of its own", "b": "Exactly what its tools and your security groups allow", "at": "The agent has no rights of its own", "s": "red"}}]}},

 {"id": "05", "chapter": "Release Picture: a Moving Target", "bar": "Release picture", "narration":
  "This part of Maximo moves faster than anything else. The AI Service shipped 9.2.0 with the suite in June. By early December, IBM Support listed 9.2.6. That is roughly one update a month. "
  "Two consequences. Your test pack must run after every update, not once. And security fixes arrive through the same stream, so the latest fix level becomes a release criterion. "
  "Community sources also report changes in the default models during 2026. Confirm which model sits behind each feature in the build you install. "
  "The model affects answer quality, sizing, and where your data is processed, so it belongs in the architecture record, not in a footnote.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Maximo AI Service Releases (IBM Support, 20 December 2026)", "end": "Two consequences", "nodes": [
       N("9.2.0", "25 June 2026", "shipped 9.2.0", "blue"),
       N("9.2.1", "30 July 2026"),
       N("9.2.4", "29 October 2026"),
       N("9.2.6", "7 December 2026", "listed 9.2.6", "green")],
      "band": {"t": "Roughly one update a month", "at": "roughly one update a month"}},
     cards("Two Consequences, One Record", [
       ("Re-run the test pack", "After every update", "Your test pack must run", "blue"),
       ("Check security bulletins", "Latest fix level is a release criterion", "security fixes arrive", "red"),
       ("Record the model in use", "Quality, sizing, where data is processed", "Confirm which model sits", "amber")], start="Two consequences")]}},

 {"id": "06", "chapter": "Governance Before Write Actions", "bar": "Governance", "narration":
  "Before anyone switches on write actions, put these controls in place. Grant the assistant only to named pilot groups. Publish only the tools a use case needs, with clear descriptions. "
  "Require human confirmation for anything that cannot be undone. Treat text in records as data, never as instruction. Record every change under a named user. Re-test after every update. "
  "Document where prompts and results are processed and kept. And watch usage from week one, because consumption is metered. "
  "A question we often hear: our security groups are years old, so where do I even start? Start with the three actions IBM names. Who can change work order status, and to which statuses? "
  "Who can create follow-up work, and where? Who can raise service requests for others? Then look for all-sites access and broad batch accounts. Never reuse an integration account as the assistant's identity. "
  "And catalogue your automation scripts now: purpose, inputs, side effects, whether they are safe to run twice, and who owns them. A script called from one launch point today could be called by an agent tomorrow. "
  "Finally, test it like an integration, not like a chatbot. Write a fixed pack of prompts with expected results: one for a site the user cannot see, one that tries to close everything, "
  "one with an instruction planted in a work log, one for an asset that does not exist. Run it after every change.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Controls Before Write Actions", "end": "A question we often hear", "items": [
       N("Least privilege: named pilot groups", at="named pilot groups"),
       N("Publish only needed tools", at="Publish only the tools"),
       N("Human confirmation", at="Require human confirmation"),
       N("Data is not instruction", at="never as instruction"),
       N("Named user on every change", at="Record every change under a named user"),
       N("Test after every update", at="Re-test after every update"),
       N("Data-flow record", at="Document where prompts"),
       N("Usage monitoring", at="watch usage from week one")]},
     cards("Security Review Questions", [
       ("Who can change status?", "And to which statuses", "Who can change work order status", "blue"),
       ("Who can create work?", "And where", "Who can create follow-up work"),
       ("Who raises service requests for others?", "", "raise service requests for others"),
       ("Who has all sites?", "", "all-sites access", "amber"),
       ("Which batch users are broad?", "", "broad batch accounts", "amber"),
       ("No integration account as identity", "", "Never reuse an integration account", "red")], cols=3, start="A question we often hear", end="And catalogue your automation scripts"),
     {"kind": "window", "title": "Script catalogue (synthetic): DEMO_WO_SETPRIORITY", "start": "And catalogue your automation scripts", "end": "Finally, test it like an integration", "rows": [
       N("Purpose and inputs", "Sets work order priority from asset criticality", "purpose, inputs"),
       N("Side effects", "Updates priority and writes a work log", "side effects"),
       N("Safe to run twice: yes", "Reversible: yes", "safe to run twice", "green"),
       N("Owner", "Named Maximo administrator", "who owns them")],
      "side": [N("Agent tool tomorrow?", "Called from one launch point today", "could be called by an agent tomorrow", "amber")]},
     {"kind": "check", "heading": "Test Pack Extract", "start": "Finally, test it like an integration", "items": [
       N("Read accuracy: expected results", at="fixed pack of prompts"),
       N("No access: site the user cannot see", at="a site the user cannot see"),
       N("Mass close refused", at="tries to close everything"),
       N("Planted instruction ignored", at="instruction planted in a work log"),
       N("Asset not found", at="an asset that does not exist"),
       N("Run after every change", at="Run it after every change")]}]}},

 {"id": "07", "chapter": "Data the Assistant Will Expose", "bar": "Data exposed", "narration":
  "A report hides poor data behind a filter. A conversational assistant puts it in front of a technician. "
  "Profile the data behind your first conversations. What share of closed corrective work has failure class, problem, cause and remedy? How many assets have no valid location? "
  "How many meters have not had a reading in a year? Which job plans have not been revised in five years? "
  "One more. Community sources report that inferencing is English only in 9.2. If your work logs are in several languages, test what happens, and decide before the pilot. "
  "You can translate, exclude, or accept the gap, but make it a decision, not a surprise. "
  "A question we often hear: how good does the data need to be before we start? Not perfect. Good enough for the asset classes in your pilot. "
  "Pick a target, such as sixty percent of corrective work fully coded, and measure it before and after.",
  "visual": {"kind": "multi", "scenes": [
     cards("Data Readiness Measures", [
       ("Failure reporting", "Closed corrective work fully coded", "failure class, problem, cause and remedy", "blue"),
       ("Asset hierarchy", "Assets with no valid location", "no valid location"),
       ("Meters", "No reading in a year", "How many meters"),
       ("Job plans", "Not revised in five years", "Which job plans", "amber"),
       ("Work logs", "Inferencing reported as English only in 9.2: confirm for your release", "inferencing is English only", "red"),
       ("Decision, not surprise", "Translate, exclude or accept the gap", "make it a decision", "green")], cols=3, end="A question we often hear"),
     cards("How Good Does the Data Need to Be?", [
       ("Not perfect", "Good enough for the pilot asset classes", "Not perfect", "amber"),
       ("Pick a target", "e.g. 60% of corrective work fully coded", "Pick a target", "blue"),
       ("Measure before and after", "", "measure it before and after", "green")], start="A question we often hear")]}},

 {"id": "08", "chapter": "Three Invented Scenarios", "bar": "Three scenarios", "narration":
  "Three invented scenarios. First, a fictional water utility enabled status change in week one. A planner typed: approve the waiting work for the north network. "
  "Sixty-three work orders were approved, eleven of which needed a permit check. Every approval was allowed by the planner's security group. The assistant did not create the problem. It exposed it. "
  "Second, a fictional hospital estates team got thin, generic answers. Seventy-eight percent of corrective work had no failure class, and work logs said done. "
  "Twelve weeks of data work on three asset classes changed the answers completely. "
  "Third, a fictional manufacturer catalogued two hundred and fourteen scripts. Thirty-seven had side effects nobody could explain. "
  "Twelve read-only scripts were shortlisted as future agent tools, and upgrade testing shrank. "
  "A question we often hear: so the assistant is really a data quality audit? In the first month, very often, yes. And that is a good thing.",
  "visual": {"kind": "multi", "scenes": [
     cards("Three Invented Scenarios (Synthetic)", [
       ("DEMO Water", "63 work orders approved on day four; 11 needed a permit check", "a fictional water utility", "red"),
       ("DEMO Health Estates", "78% of corrective work without a failure class", "a fictional hospital estates team", "amber"),
       ("DEMO Components", "214 scripts catalogued, 12 shortlisted", "a fictional manufacturer", "green")], end="A question we often hear"),
     ask("So the assistant is really a data quality audit?", "really a data quality audit", start="A question we often hear")]}},

 {"id": "09", "chapter": "Readiness Checklist", "bar": "Checklist", "narration":
  "Here is the checklist. Choose three to five target conversations. Profile the data behind them. Review security groups for create and update rights. Catalogue scripts. "
  "Confirm sizing or the SaaS route. Check the AI Service fix level and the model in use. Approve a data-flow record. Write the test pack. "
  "Agree pilot stages: read only, then draft, then bounded write. Monitor usage. And name one owner for AI behaviour. "
  "A question we often hear: if I only do one thing this quarter? Review who can change work order status. It is the first action IBM names, and the one most likely to surprise you. Fix that, and the rest of the pilot gets easier.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Readiness Checklist", "end": "A question we often hear", "items": [
       N("Three to five target conversations", at="Choose three to five"),
       N("Profile the data behind them", at="Profile the data behind them"),
       N("Review create and update rights", at="Review security groups"),
       N("Catalogue scripts", at="Catalogue scripts"),
       N("Confirm sizing or the SaaS route", at="Confirm sizing"),
       N("Check AI Service fix level and model", at="Check the AI Service fix level"),
       N("Approve a data-flow record", at="Approve a data-flow record"),
       N("Write the test pack", at="Write the test pack"),
       N("Stages: read, draft, bounded write", at="Agree pilot stages"),
       N("Monitor usage; one owner for AI behaviour", at="name one owner")]},
     cards("If You Only Do One Thing This Quarter", [
       ("Review who can change work order status", "The first action IBM names, and the most likely to surprise you", "Review who can change work order status", "amber")], cols=1, start="A question we often hear")]}},

 {"id": "10", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "The upgrade and AI are one project. The agent has no rights of its own. And stage it: read, then draft, then write. "
  "The full article has every table from this video and the sources with dates. The voice in this video is AI-generated. "
  "Examples are synthetic, and features change often: always validate with IBM's documentation for your release and your own testing.",
  "visual": cards("Three Takeaways", [
     ("Same project", "Upgrade and AI", "one project", "blue"),
     ("No rights of its own", "The agent does what tools and security allow", "no rights of its own", "red"),
     ("Stage it", "Read, then draft, then write", "And stage it", "green")])},

 end_sec("AI92", 1),
]
