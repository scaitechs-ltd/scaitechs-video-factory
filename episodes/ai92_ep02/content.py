# Maximo Application Suite 9.2 and AI, Episode 2: Connecting External AI Agents Through the Maximo MCP Server.
# Source of truth: scaitechs.com article "Connecting External AI Agents to Maximo Application Suite 9.2 Through the Maximo MCP Server". Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec
from series_ai92 import cards

EP = ep_meta("AI92", 2, "Article 'Connecting External AI Agents to Maximo Application Suite 9.2 Through the Maximo MCP Server' (scaitechs.com, Insights)", version="1.0")
EP["date"] = "13 December 2026"
EP["summary"] = "What the Model Context Protocol is, what IBM has said publicly about the Maximo MCP server in Maximo Application Suite 9.2, where it sits in an architecture, and the identity, permission, audit and testing questions to settle before any agent touches production."
EP["article_url"] = "https://www.scaitechs.com/insights-mas92-maximo-mcp-server-external-agents"
EP["tags"] = "#Maximo #MaximoApplicationSuite #IBMMaximo #MCP #AIAgents #Integration"
EP["sections"] = [
 title_sec("AI92", 2),

 {"id": "01", "chapter": "The Short Version", "bar": "The short version", "narration":
  "With Maximo Application Suite 9.2, IBM ships a Maximo MCP server. According to IBM's announcement, it lets organisations bring their own AI agents and connect them to Maximo Manage APIs, and IBM's article on Maximo Assistant adds that external agents and tools can be combined with Maximo's own agents and tools through it. "
  "For integration and data teams, this is the most architecturally significant part of the 9.2 AI story, because it changes how AI tools from outside the Maximo estate can reach asset and work data. "
  "In this episode: what MCP is, what IBM has said publicly, where the server sits, and the questions our architects ask before any agent goes near production data.",
  "visual": cards("The Maximo MCP Server in One Slide", [
     ("Bring your own agents", "Connected to Maximo Manage APIs", "bring their own AI agents", "blue"),
     ("Works with Maximo's agents", "External and built-in tools together", "combined with Maximo's own agents", "navy"),
     ("Why it matters", "A new route to asset and work data", "most architecturally significant", "amber")])},

 {"id": "02", "chapter": "What MCP Is, in Plain Terms", "bar": "What MCP is", "narration":
  "The Model Context Protocol, or MCP, is an open-source standard for connecting AI applications to external systems. Its own documentation compares it to a USB-C port for AI applications: one standard plug, many devices. "
  "An MCP server exposes capabilities: tools that perform actions, and resources that provide data. "
  "An MCP client sits inside an AI application, such as a chat assistant, a code editor or an enterprise agent platform, and connects to one or more servers. "
  "The AI application decides, from the user's request, which tools to call and with what inputs. "
  "That breadth is the point: a system that offers an MCP server can be reached by many AI clients without a bespoke connector for each.",
  "visual": {"kind": "flow", "heading": "MCP in Plain Terms", "nodes": [
     {"t": "AI application", "b": "Decides which tools to call", "s": "blue", "at": "The AI application decides"},
     {"t": "MCP client", "b": "Inside the AI application", "at": "An MCP client sits inside"},
     {"t": "MCP server", "b": "Tools and resources", "s": "navy", "at": "An MCP server exposes capabilities"},
     {"t": "One plug, many clients", "b": "No bespoke connector each time", "s": "green", "at": "without a bespoke connector"}]}},

 {"id": "03", "chapter": "What IBM Has Said Publicly", "bar": "What IBM has said", "narration":
  "From IBM's public announcement and articles for 9.2, four points. The server lets organisations connect their own agents to Maximo Manage APIs, across EAM, ERP and IoT platforms. "
  "External agents and tools can work alongside Maximo's own. "
  "AI-assisted create and update actions are described, including changing work order status, creating follow-up work orders and creating service requests. "
  "And IBM's 9.2 solution brief explains that MCP server capabilities and Maximo APIs together let organisations plug in their own agents, external AI frameworks and orchestration tools. "
  "An IBM community blog adds useful framing: the server exposes business capabilities rather than raw REST endpoints, the existing REST APIs remain the foundation, and the server does not itself solve orchestration across systems. That is a community post, so we treat it as context, not specification. "
  "At the time of writing we have not found a public IBM document listing the full set of MCP tools or the authentication model. Read the product documentation for your exact release.",
  "visual": {"kind": "multi", "scenes": [
     cards("IBM's Public Statements", [
       ("Your agents to Manage APIs", "Across EAM, ERP and IoT", "connect their own agents to Maximo Manage APIs", "blue"),
       ("Alongside Maximo's own", None, "External agents and tools can work alongside"),
       ("Create and update actions", "Status · follow-up work · service requests", "AI-assisted create and update actions", "navy"),
       ("Frameworks and orchestration", "From the 9.2 solution brief", "solution brief explains", "green")], cols=2, end="An IBM community blog"),
     cards("Context, Not Specification", [
       ("Business capabilities", "Not raw REST endpoints", "exposes business capabilities", "blue"),
       ("REST stays the foundation", None, "REST APIs remain the foundation"),
       ("Orchestration is elsewhere", None, "does not itself solve orchestration", "amber"),
       ("Not yet public", "Full tool list · authentication model", "have not found a public IBM document", "red")], cols=2, start="An IBM community blog")]}},

 {"id": "04", "chapter": "Where the Server Sits", "bar": "Architecture", "narration":
  "Here is our own illustration of a typical pattern; it is not an IBM reference architecture. A user talks to an AI application or agent platform. Its MCP client calls the Maximo MCP server, which is governed by Maximo security, and the server works through the Maximo Manage APIs on work orders, assets and service requests. "
  "Three observations follow. The agent is outside Maximo: its reasoning happens outside the Maximo boundary, and the quality of its decisions depends on its model, its prompts and its other tools. "
  "Maximo security is the last line of control: the identity the agent uses, and the security groups behind it, define what it can actually do. "
  "And orchestration is a separate design decision. If an agent must check an ERP purchase order, read a sensor platform and then raise a work order, something has to coordinate those steps, handle errors and keep an audit trail. That is integration architecture, not a feature of the MCP server.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "A Typical Pattern (Our Illustration)", "end": "Three observations follow", "nodes": [
       {"t": "User", "at": "A user talks to"},
       {"t": "AI application", "b": "Agent platform with MCP client", "s": "blue", "at": "Its MCP client calls"},
       {"t": "Maximo MCP server", "b": "Governed by Maximo security", "s": "navy", "at": "governed by Maximo security"},
       {"t": "Maximo Manage APIs", "b": "Work orders · assets · service requests", "s": "green", "at": "works through the Maximo Manage APIs"}]},
     cards("Three Observations", [
       ("The agent is outside Maximo", "Model, prompts, other tools", "The agent is outside Maximo", "amber"),
       ("Security is the last line", "Identity and groups define the limits", "Maximo security is the last line of control", "blue"),
       ("Orchestration is separate", "Integration architecture", "orchestration is a separate design decision", "navy")], start="Three observations follow")]}},

 {"id": "05", "chapter": "Design Questions We Ask", "bar": "Design questions", "narration":
  "Five design questions. One: whose identity does the agent use? Acting as the signed-in user keeps audit trails honest and respects existing access. A shared service identity is simpler but tends to gather broad rights, and reusing old Maximo 7.6 integration accounts for agents would be a mistake in our view. "
  "Two: which actions are allowed, and in what order? We recommend stages: read-only first, then draft actions that a person confirms, then bounded write actions within a limited site or asset class, each stage with its own success and rollback criteria. "
  "Three: how is every call audited? Maximo's audit covers the record side; the agent platform must cover the reasoning side, and joining the two is a design task. "
  "Four: what protects against bad instructions? General risks for any MCP deployment include an agent misled by text inside data it reads, overly broad tool permissions, and careless credentials in client configuration. These are general concerns, not issues reported against the Maximo MCP server. "
  "Five: how do we test it? Behaviour is not fully deterministic, so keep a fixed set of test prompts with expected outcomes, run on synthetic data, after every model or configuration change.",
  "visual": cards("Five Design Questions", [
     ("1 · Whose identity?", "Signed-in user, not a shared account", "whose identity does the agent use", "blue"),
     ("2 · Which actions, in what order?", "Read-only · draft · bounded write", "which actions are allowed", "navy"),
     ("3 · How is every call audited?", "Record side plus reasoning side", "how is every call audited"),
     ("4 · What stops bad instructions?", "Data is not instructions", "what protects against bad instructions", "amber"),
     ("5 · How do we test it?", "Fixed prompts, synthetic data, every change", "how do we test it", "green")], cols=3)},

 {"id": "06", "chapter": "What Maximo 7.6 Teams Can Do Today", "bar": "Groundwork today", "narration":
  "IBM Maximo 7.6 does not include the MCP server, but much of the groundwork is the same as for any good integration. "
  "Inventory current integrations: every Maximo Integration Framework publish channel, enterprise service, object structure and REST consumer. Agents will join this landscape, not replace it. "
  "Review API keys and integration users: Maximo 7.6.1 already has an API keys application, so check who holds keys and what each mapped user can do. "
  "Tidy object structures, removing unused ones and documenting the rest. "
  "Define the first agent use cases now, choosing low-risk, high-value ones. "
  "And agree an AI governance owner, which is easier before the upgrade than after.",
  "visual": {"kind": "check", "heading": "Groundwork You Can Do on Maximo 7.6", "items": [
     {"t": "Inventory current integrations", "at": "Inventory current integrations"},
     {"t": "Review API keys and integration users", "at": "Review API keys and integration users"},
     {"t": "Tidy object structures", "at": "Tidy object structures"},
     {"t": "Define the first agent use cases", "at": "Define the first agent use cases"},
     {"t": "Agree an AI governance owner", "at": "agree an AI governance owner"}]}},

 {"id": "07", "chapter": "Comparing Approaches and Our View", "bar": "Our view", "narration":
  "Three approaches compare. The built-in Maximo Assistant stays inside Maximo security and the user interface and is IBM-supported, but is limited to IBM's tools and roadmap. "
  "An external agent through the Maximo MCP server reuses the organisation's chosen AI platform on a consistent standard, but identity, audit and orchestration must be designed. "
  "Custom code calling REST APIs directly gives full control and works without MCP, but every AI client needs its own connector. "
  "In our view most organisations will use more than one: the built-in assistant for everyday users, and the MCP server for a small number of governed cross-system agents. "
  "The MCP server opens Maximo to the wider AI ecosystem through an open standard, and moves responsibility to identity, permissions, orchestration and testing. We approach it as integration architecture first and AI second.",
  "visual": cards("Three Approaches", [
     ("Built-in Maximo Assistant", "Inside Maximo security · IBM's roadmap", "The built-in Maximo Assistant stays inside", "blue"),
     ("External agent via MCP", "Your AI platform · design governance", "An external agent through the Maximo MCP server", "navy"),
     ("Custom REST code", "Full control · a connector per client", "Custom code calling REST APIs directly", "amber")], note="Our view: integration architecture first, AI second")},

 end_sec("AI92", 2),
]
