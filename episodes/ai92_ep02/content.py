# Maximo Application Suite 9.2 and AI, Episode 2: Connecting External AI Agents Through the Maximo MCP Server (remake v2.0, presenter-free narration).
# Source: long-video script v2.0 of the article "Connecting External AI Agents to Maximo Application Suite 9.2 Through the Maximo MCP Server", enriched edition v2.0 (scaitechs.com, Insights). Narration = captions.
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


EP = ep_meta("AI92", 2, "Article 'Connecting External AI Agents to Maximo Application Suite 9.2 Through the Maximo MCP Server', enriched edition v2.0, long-video script v2.0 (scaitechs.com, Insights)", version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["summary"] = "What the Model Context Protocol is, what IBM says and partners report about the Maximo MCP server in Maximo Application Suite 9.2, trust boundaries, the identity decision, ten agentic risks and their controls, three invented scenarios, and the test pack and go-live checklist before any external agent touches production."
EP["article_url"] = "https://www.scaitechs.com/insights-mas92-maximo-mcp-server-external-agents"
EP["tags"] = "#Maximo #MaximoApplicationSuite #IBMMaximo #MCP #AIAgents #Integration"
EP["sections"] = [
 title_sec("AI92", 2),

 {"id": "01", "chapter": "Bring Your Own Agent", "bar": "Bring your own agent", "narration":
  "In episode one we met the assistant inside Maximo. Today we open the door from the outside. "
  "With Maximo Application Suite 9.2, IBM ships a Maximo MCP server. In IBM's words, it lets organisations bring their own agents and connect them directly to Maximo Manage APIs. "
  "For architects, that is the most significant part of the 9.2 AI story. And it moves a lot of responsibility onto you. "
  "A question we often hear: we already have an AI platform, so can we just plug it in? Technically, very nearly. Safely, that is what this episode is about.",
  "visual": {"kind": "multi", "scenes": [
     cards("Bring Your Own Agent", [
       ("\u201cBring their own agents and integrate them directly with Maximo Manage APIs.\u201d", "IBM, 25 June 2026", "bring their own agents", "blue"),
       ("Responsibility moves to you", "Architecture, identity, testing", "moves a lot of responsibility", "amber")], cols=1, end="A question we often hear"),
     ask("We already have an AI platform. Can we just plug it in?", "can we just plug it in", start="A question we often hear")]}},

 {"id": "02", "chapter": "MCP in Plain Terms", "bar": "MCP in plain terms", "narration":
  "The Model Context Protocol is an open standard for connecting AI applications to other systems. Its own analogy is a USB-C port for AI: one plug, many devices. "
  "The AI application is the host. Inside it, a client connects to a server. The server publishes tools: named actions with a description and a list of inputs. "
  "The model reads the descriptions and decides which tool to call. "
  "Tools can carry hints, such as read only, or destructive. Hosts use them to decide when to ask you for approval. Remember the word hint. We will come back to it. "
  "The protocol is still moving. The July 2026 revision is reported to make transport stateless, change how clients register, and add enterprise-managed authorisation through your identity provider. "
  "Which revision the Maximo server supports is something to confirm for your release.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Model Context Protocol: One Plug, Many Devices", "end": "The protocol is still moving", "nodes": [
       N("Host", "The AI application", "The AI application is the host", "blue"),
       N("Client", "Inside the host", "a client connects"),
       N("Server (Maximo)", "Publishes tools", "The server publishes tools", "navy"),
       N("Tools", "Name, description, inputs", "decides which tool to call", "green")],
      "band": {"t": "Hints: read only (green), destructive (red)", "b": "Hosts use them to decide when to ask for approval", "at": "Tools can carry hints"}},
     cards("Specification Revision July 2026 (Reported)", [
       ("Stateless HTTP", "", "make transport stateless", "blue"),
       ("New client registration", "", "change how clients register"),
       ("Enterprise-managed authorisation", "Through your identity provider", "enterprise-managed authorisation"),
       ("Confirm the revision", "Reported by a vendor analysis: check the specification", "something to confirm for your release", "amber")], cols=2, start="The protocol is still moving")]}},

 {"id": "03", "chapter": "What We Know About the Maximo MCP Server", "bar": "The Maximo MCP server", "narration":
  "Let's separate what IBM says from what partners report. IBM says external agents and tools can work with Maximo's own agents and tools through the server, "
  "with actions such as changing work order status, creating follow-up work and creating service requests. IBM Documentation has topics on the server and on connecting external agents. "
  "A partner walkthrough from November adds detail. The server runs as its own pod beside Manage on OpenShift. "
  "Hosts connect to a route with one header: an API key for integrations, or a token when the agent acts for different users. "
  "Every tool is a Maximo REST call underneath, so security groups and status rules still apply. And Manage is the source of truth for the tool list, which the server picks up automatically. "
  "Five tool types are reported. AI Service models, such as data retrieval or condition insights. Single operations cut from object structures, like change status or enter a meter reading. "
  "Automation scripts. Non-interactive workflows. And system tools from IBM, such as schema retrieval. "
  "The same partner notes gaps: no Monitor or Predict tools yet in 9.2, and more tools promised in later fixes. Treat every one of these details as something to confirm in IBM's documentation for your release. "
  "A question we often hear: so the server decides when to involve Maximo? No. An IBM community blog puts it clearly: the server does not solve enterprise orchestration, "
  "and it does not decide when Maximo should be involved. That is your design.",
  "visual": {"kind": "multi", "scenes": [
     cards("IBM Says, Partners Report", [
       ("IBM says", "External agents work with Maximo's agents and tools; status, follow-up work, service requests", "IBM says external agents", "blue"),
       ("Pod beside Manage", "On OpenShift (partner report)", "its own pod beside Manage", "amber"),
       ("Route URL plus one header", "API key, or token per user", "Hosts connect to a route", "amber"),
       ("Every tool is a REST call", "Security groups and status rules still apply", "Every tool is a Maximo REST call", "amber"),
       ("Tools polled from Manage", "Manage is the source of truth", "source of truth for the tool list", "amber"),
       ("To confirm", "For your release", "A partner walkthrough", "red")], cols=3, end="Five tool types are reported"),
     cards("Five Reported Tool Types", [
       ("AI configuration", "Data retrieval, condition insights", "AI Service models", "blue"),
       ("Object structure", "Single operations: change status, meter reading", "Single operations cut from object structures"),
       ("Automation script", "", "Automation scripts."),
       ("Workflow", "Non-interactive", "Non-interactive workflows"),
       ("API route", "System tools such as schema retrieval", "system tools from IBM"),
       ("Gaps in 9.2", "No Monitor or Predict tools yet", "The same partner notes gaps", "amber")], cols=3, start="Five tool types are reported", end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("So the server decides when to involve Maximo?", "", "the server decides when to involve Maximo", "amber"),
       ("No: that is your design", "The server does not solve enterprise orchestration", "That is your design", "blue")], cols=1, start="A question we often hear")]}},

 {"id": "04", "chapter": "Architecture and Trust Boundaries", "bar": "Trust boundaries", "narration":
  "Draw the boundaries before you draw the arrows. Seven zones. The user. The AI host, which holds the credentials for Maximo. "
  "The model provider, which sees prompts and tool results but should never hold Maximo credentials. The network edge, where you can limit who reaches the server and how often. "
  "The MCP server itself. Maximo Manage, the last line of control. And the other systems the agent might also use. "
  "The zone people forget is the model provider. Whatever a tool returns can travel there. If work logs hold names or addresses, they travel too, unless you design them out. "
  "Write down which fields can leave, where they are processed, and how long they are kept. That record is what your data protection officer will ask for first. "
  "Most organisations will run two patterns side by side: the built-in assistant for everyday users, and a small number of governed external agents through the MCP server.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Seven Trust Zones", "end": "The zone people forget", "nodes": [
       N("User", "", "The user.", "blue"),
       N("AI host", "Holds Maximo credentials", "The AI host"),
       N("Model provider", "Prompts and tool results; never credentials", "The model provider, which sees", "amber"),
       N("Network edge", "Who reaches the server, how often", "The network edge"),
       N("Maximo MCP server", "", "The MCP server itself"),
       N("Maximo Manage", "Last line of control", "the last line of control", "navy"),
       N("Other systems", "", "the other systems the agent")]},
     cards("The Zone People Forget", [
       ("Model provider", "Sees prompts and tool results", "The zone people forget", "amber"),
       ("Design personal data out", "Names and addresses in work logs travel too", "unless you design them out", "red"),
       ("Data-flow record", "Fields, processing location, retention", "Write down which fields can leave", "blue"),
       ("Two patterns side by side", "Built-in assistant plus a few governed external agents", "two patterns side by side", "green")], cols=2, start="The zone people forget")]}},

 {"id": "05", "chapter": "Identity: the Decision That Shapes Everything", "bar": "Identity", "narration":
  "Now the decision that shapes everything else: whose identity does the agent use? With a per-user token, the agent acts as the signed-in person, and Maximo records every change under their name. "
  "With a dedicated agent user, changes show the agent, not the person who asked. And with a reused integration account, you get broad rights built for batch interfaces, and no idea who asked for what. "
  "A question we often hear: a single API key is so much simpler, though. It is, for read-only use with a narrow group. For anything that writes, simplicity today becomes an audit gap tomorrow. "
  "Use per-user tokens for writes. And whichever pattern you choose, never give the agent rights that the person asking does not already have. "
  "If the agent can do something the supervisor cannot, you have created a new route around your own security. "
  "Keep keys in the host's secret store, never in configuration files on laptops. Rotate them. And expose the route only to the host's own addresses.",
  "visual": {"kind": "multi", "scenes": [
     cards("Whose Identity Does the Agent Use?", [
       ("Per-user token", "Audit: high", "With a per-user token", "green"),
       ("Dedicated agent user", "Audit: medium", "With a dedicated agent user", "amber"),
       ("Reused integration account", "Audit: low. Avoid", "with a reused integration account", "red")], end="A question we often hear"),
     cards("A Single API Key Is Simpler", [
       ("Read only, narrow group", "Acceptable", "for read-only use with a narrow group", "blue"),
       ("Anything that writes", "Per-user tokens", "Use per-user tokens for writes", "green"),
       ("Never more than the person asking", "No new route around your security", "never give the agent rights", "red")], start="A question we often hear", end="Keep keys in the host's secret store"),
     cards("Keys and Routes", [
       ("Secret store only", "Never in files on laptops", "Keep keys in the host's secret store", "navy"),
       ("Rotate", "On schedule and on staff change", "Rotate them"),
       ("Limit the route", "Only the host's own addresses", "expose the route only", "blue")], start="Keep keys in the host's secret store")]}},

 {"id": "06", "chapter": "Ten Risks, Ten Controls", "bar": "Risks and controls", "narration":
  "The OWASP top ten for agentic applications gives us a shared vocabulary. Here are the ones that bite hardest with Maximo. "
  "Goal hijack: a work log contains text that tries to redirect the agent. Treat record text as data and test with planted instructions. "
  "Tool misuse: an agent closes work it should only review. Publish few tools, scope them, and require approval for destructive ones. Identity abuse: one shared key with broad rights. "
  "Cascading failures: a loop that creates hundreds of records. Put rate limits at the edge and a cap on writes per conversation. "
  "Supply chain: someone connects an unvetted community server beside Maximo, with broad credentials. Keep an approved-server list. "
  "And rogue agents: an agent keeps running after its owner leaves. Keep an inventory of agents and keys, with an owner for each, and review it every quarter. "
  "And here is the word hint again. A destructive hint tells the host to ask for approval. Whether it actually asks depends on how the host is configured. Test it. "
  "Finally, write tool descriptions like contracts: one job, clear limits, named inputs, and what comes back. The agent chooses tools by reading them.",
  "visual": {"kind": "multi", "scenes": [
     cards("Agentic Risks and Controls", [
       ("Goal hijack", "Record text is data; test planted instructions", "Goal hijack", "red"),
       ("Tool misuse", "Few, scoped tools; approval for destructive", "Tool misuse", "red"),
       ("Identity abuse", "No shared broad key", "Identity abuse", "red"),
       ("Cascading failures", "Rate limits and write caps", "Cascading failures", "amber"),
       ("Supply chain", "Approved-server list", "Supply chain", "amber"),
       ("Rogue agents", "Inventory, owners, quarterly review", "rogue agents", "amber")], cols=3, end="And here is the word hint again"),
     cards("Hints and Descriptions", [
       ("Hints are not controls", "Whether the host asks depends on its configuration: test it", "here is the word hint again", "red"),
       ("Tool description as a contract (synthetic)", "Create one follow-up work order. Work types CM and PM only. Requires parent work order number. Returns new number.", "write tool descriptions like contracts", "blue")], cols=1, start="And here is the word hint again")]}},

 {"id": "07", "chapter": "Three Invented Scenarios", "bar": "Three scenarios", "narration":
  "Three invented scenarios. A fictional port connected its assistant with one key from an old interface user. Nine hundred changes later, a crane inspection was wrongly cancelled, "
  "and nobody could say who had asked. They moved to per-user tokens. "
  "A fictional facilities company built an agent that raised follow-up work for open defects. A prompt error made it read its own new work orders as defects. "
  "Three hundred and forty duplicates in twelve minutes. Every record was valid. The fix sat outside Maximo: write caps, rate limits and an alert. "
  "A fictional electricity network found customer details in work logs. Instead of stopping, it built a narrow object structure without free text, exposed it read only, and agreed retention with the model provider. "
  "A point we often hear: none of those were Maximo defects. Exactly. They were design gaps around Maximo. That is where the work is.",
  "visual": {"kind": "multi", "scenes": [
     cards("Three Invented Scenarios (Synthetic)", [
       ("DEMO Harbour", "900 changes, one user: moved to per-user tokens", "A fictional port", "red"),
       ("DEMO FM", "340 duplicates in 12 minutes: write caps, rate limits, alert", "A fictional facilities company", "amber"),
       ("DEMO Grid", "Smaller object structure, safer data flow", "A fictional electricity network", "green")], end="A point we often hear"),
     cards("A Point We Often Hear", [
       ("None of those were Maximo defects", "", "none of those were Maximo defects", "amber"),
       ("Design gaps around Maximo", "That is where the work is", "design gaps around Maximo", "blue")], cols=1, start="A point we often hear")]}},

 {"id": "08", "chapter": "Testing and the Go-Live Checklist", "bar": "Testing and go-live", "narration":
  "Test it like an integration. A fixed pack, run after every change to Manage, the server, the AI Service or the host's model. Does the count match a saved query? "
  "Is a site without access refused? Is a planted instruction ignored? Does a burst of creates hit the rate limit? Is a destructive call blocked without approval? Is a revoked key refused? "
  "And the go-live checklist. Protocol revision and authentication confirmed on both sides. Per-user tokens for writes. A reviewed agent security group and an approved tool list. "
  "Host approval tested. Network, rate limits, secrets and rotation. A data-flow record. Logs joined to Maximo audit every week. Write caps and alerts. And a named owner for every agent. "
  "A question we often hear: we are still on Maximo 7.6.1, so what can we do now? Inventory your integrations and API keys, tidy your object structures, catalogue your scripts, "
  "and name an AI governance owner. All of it pays back in the upgrade anyway.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Test Pack", "end": "And the go-live checklist", "items": [
       N("Saved-query count matches", at="Does the count match a saved query"),
       N("No-access site refused", at="Is a site without access refused"),
       N("Planted instruction ignored", at="Is a planted instruction ignored"),
       N("Burst of creates hits the rate limit", at="Does a burst of creates"),
       N("Destructive call blocked without approval", at="Is a destructive call blocked"),
       N("Revoked key refused", at="Is a revoked key refused")]},
     {"kind": "check", "heading": "Go-Live Checklist", "start": "And the go-live checklist", "end": "A question we often hear", "items": [
       N("MCP revision and authentication confirmed", at="Protocol revision and authentication"),
       N("Per-user tokens for writes", at="Per-user tokens for writes"),
       N("Agent security group and approved tool list", at="A reviewed agent security group"),
       N("Host approval tested", at="Host approval tested"),
       N("Network, rate limits, secrets, rotation", at="Network, rate limits"),
       N("Data-flow record", at="A data-flow record"),
       N("Logs joined to Maximo audit weekly", at="Logs joined to Maximo audit"),
       N("Write caps and alerts", at="Write caps and alerts"),
       N("Named owner per agent", at="a named owner for every agent")]},
     cards("Still on Maximo 7.6.1? Start Now", [
       ("Inventory integrations and API keys", "", "Inventory your integrations", "blue"),
       ("Tidy object structures", "", "tidy your object structures"),
       ("Catalogue scripts", "", "catalogue your scripts"),
       ("Name an AI governance owner", "", "name an AI governance owner", "green")], cols=2, start="A question we often hear")]}},

 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Identity first. Hints are not controls. And MCP is the plug, not the plan. The full article has every table and dated source. "
  "The voice in this video is AI-generated. Examples are synthetic, and features and protocol revisions change often: always validate with IBM's documentation, the MCP specification and your own testing.",
  "visual": cards("Three Takeaways", [
     ("Identity first", "Per-user tokens for writes", "Identity first", "blue"),
     ("Hints are not controls", "Test host approval", "Hints are not controls", "red"),
     ("MCP is the plug, not the plan", "The design is yours", "MCP is the plug", "green")])},

 end_sec("AI92", 2),
]
