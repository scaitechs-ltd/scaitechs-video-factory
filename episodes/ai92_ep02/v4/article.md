# Who Holds the Key? Connecting Your Own AI Agents to Maximo Through the MCP Server

*By Flavio Negri, SCAITECHS LTD*

Maximo Application Suite 9.2 ships a Maximo MCP server. IBM's announcement says it lets organisations bring their own agents and integrate them directly with Maximo Manage APIs. In practice, any AI platform your company already runs can now call Maximo tools: read work orders, change a status, create follow-up work. The connection itself is straightforward. The hard part is deciding whose identity each call uses, which data may leave Maximo, and what stops an agent doing something nobody meant it to do.

This guide is for the architect who has to answer those questions. It covers the protocol in brief, what is publicly known about IBM's server, a seven-zone trust map, the identity decision, why tool "hints" are not controls, the OWASP agentic risks mapped to Maximo, a test pack, a weekly audit join you can run in SQL, and a Go-Live checklist.

## The Model Context Protocol in brief

The Model Context Protocol (MCP) is an open standard for connecting AI applications to other systems. Four roles matter:

- **Host**: the AI application people use (your enterprise assistant, an agent platform).
- **Client**: the component inside the host that holds one connection to one server.
- **Server**: publishes **tools**, plus optional resources and prompts.
- **Tool**: a named action with a description, an input schema and optional annotations.

The model chooses which tool to call **by reading the descriptions**. A tool description is therefore not documentation. It changes the agent's behaviour, and it needs the same review as code.

Tools can carry annotations such as `readOnlyHint` and `destructiveHint`. The specification calls them hints: a host may use them to decide when to ask the user for approval. Nothing in the protocol forces it to.

### The protocol has moved

The specification revision dated **28 July 2026** was a large change from the November 2025 revision. Its changelog:

- removes protocol-level sessions and the session header from the Streamable HTTP transport;
- removes the initialise handshake. Every request now carries its protocol version and client capabilities;
- adds a `server/discover` call that servers must implement to advertise versions and capabilities;
- deprecates OAuth Dynamic Client Registration in favour of Client ID Metadata Documents;
- requires clients to key stored credentials by the issuing authorisation server;
- adds cache hints (`ttlMs`) to list results and a single `subscriptions/listen` stream for "tool list changed" notifications, and asks servers to return tools in a stable order;
- deprecates the Roots, Sampling and Logging features.

As of 22 December 2026 this is still the current revision on modelcontextprotocol.io. The cache and notification changes matter for Maximo: ask whether IBM's server announces tool-list changes, or whether your host only sees them after the server's own refresh interval (about ten minutes by default, according to the partner walkthrough below).

**What to do with this:** ask IBM which revision the Maximo MCP server supports in your build, and check which revision your host speaks. A mismatch shows up as a clean version error at best and a half-working connection at worst. Record both in the architecture document.

## What is known about the Maximo MCP server

**From IBM (9.2 announcement, 25 June 2026, and IBM Think article, 12 August 2026):** external agents and tools can work with Maximo's own agents and tools through the MCP server; the Think article gives example actions such as changing work order status, creating follow-up work orders and creating service requests.

**From a partner walkthrough (Interloc, 6 November 2026), to confirm for your release:**

| Topic | Reported behaviour |
|---|---|
| Deployment | A pod beside Manage on OpenShift, available whenever Manage is |
| Connection | One route URL plus one header |
| Authentication | `apikey` header for integrations; `x-access-token` (a JSON Web Token) when the agent acts for different people |
| Tool list | Manage is the source of truth; the server checks for changes about every ten minutes by default; restarting the pod forces a refresh |
| Inspection | A Manage API, `listmcptools`, shows every published tool |
| Tool types | AI configuration (AI Service models), object structure operations, automation scripts, non-interactive workflows, API routes |
| Approval | In Maximo, the **destructive** hint is the flag that makes the assistant ask first |
| Read-only hint | Ticked for tools that don't edit data **or whose edits are reversible, such as a status change** |
| Gaps | No Monitor or Predict tools in 9.2 |

Every tool is a Maximo REST call underneath, so security groups, status rules and validation still apply. That is the good news. What follows from it is less comfortable: the agent can do exactly what its identity can do.

**What the server doesn't do.** It publishes and runs tools. It doesn't decide which agent may call which tool, when, or on whose behalf. That is orchestration, and it is your design. MCP is the plug, not the plan.

### Three questions to take to IBM

1. Which MCP protocol revision does the server support in our build?
2. Which authentication modes are supported in production, and how are per-user tokens issued and validated?
3. Which tool types and annotations are documented, as opposed to reported by partners?

## Seven zones: draw the boundaries first

| Zone | What it holds | Main control |
|---|---|---|
| 1. User | Corporate identity | Single sign-on, MFA |
| 2. AI host | **Maximo credentials**, conversation history | Secret store, approval settings, logging |
| 3. Model provider | Prompts and tool results | Contract, region, retention, no credentials |
| 4. Network edge | Route to the MCP server | Allow-list host addresses, rate limits |
| 5. MCP server | Tool catalogue | Only reviewed tools published |
| 6. Manage | Records, security groups, audit | Agent's rights ⊆ the person's rights |
| 7. Other systems | HR, documents, ERP | Same rules, separately reviewed |

The zone most often forgotten is **the model provider**. Whatever a tool returns can be sent there as part of the next prompt. If work logs hold names, phone numbers or addresses, those travel too.

The cheapest control sits upstream. **Publish a narrow object structure** that carries codes, dates and statuses, and no long-description or work-log text. Then a filter you might forget to apply is never needed. For each published tool, record in a data-flow record which fields can leave, where they are processed and how long they are kept.

> **Composite example: read only, by design.** An electricity network found customer phone numbers in work logs during discovery. Instead of stopping, it built a narrow object structure with no free-text fields, published it as a read-only tool, and agreed retention with its model provider. The data protection officer signed the data-flow record within a week, because "what leaves?" fitted on one line.

## The identity decision

| Pattern | Change recorded under | Rights | Fit for writes |
|---|---|---|---|
| **Per-user token** | The signed-in person | The person's own | **Yes** |
| Dedicated agent user | The agent | Designed for the agent | With care: you lose who asked |
| Reused integration account | The interface user | Broad batch rights | **No** |

Rules that hold whichever pattern you choose:

1. **Per-user tokens for anything that writes.** In practice: a short-lived token issued for one person and passed by the host on each call.
2. **The agent's rights are a subset of the person's.** If the agent can do something the supervisor can't, you have built a new route around your own security.
3. **Keys live in the host's secret store**, never in configuration files on laptops. Rotate on a schedule.
4. **The route is reachable only from the host's addresses.** Rate limits at the edge, set below what a person could do by hand.
5. **Every agent and every key has a named owner**, reviewed quarterly.

> **Composite example: one key.** A port connected its agent with the API key of an old interface user. Nine hundred changes later a crane inspection was cancelled by mistake. The audit trail showed the interface user, and nobody could say who had asked. The port moved writes to per-user tokens and kept a single key only for a read-only reporting tool.

## Hints are not controls

Two meanings of "read only" collide here:

- **MCP specification:** read-only means the tool does not modify its environment.
- **Maximo (as reported):** the read-only hint covers tools that don't edit data *or whose edits are reversible*, such as a status change.

Connect an external host configured to auto-run read-only tools, and a status change can go through without approval. Nobody broke a rule. Two systems used the same word for different things.

**Controls that work:**

- Configure the host to confirm **every** data-changing tool, whatever its hints say, and test that it does.
- Mark status-change tools as not read-only in your own catalogue, even if reversible.
- Put caps outside the model: writes per conversation, calls per minute per agent.
- Write tool descriptions as contracts.

### Descriptions as contracts

Weak:

```json
{ "name": "wo_update", "description": "Updates work orders." }
```

Strong (simulated; not IBM's tool names):

```json
{
  "name": "wo_change_status",
  "description": "Set ONE work order the user can see to INPRG or WSCH. Never APPR, COMP or CLOSE. 'Open' means WAPPR, APPR, WSCH, INPRG. Returns wonum, old status, new status.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "wonum":  { "type": "string" },
      "siteid": { "type": "string" },
      "status": { "enum": ["INPRG", "WSCH"] }
    },
    "required": ["wonum", "siteid", "status"]
  },
  "annotations": { "readOnlyHint": false, "destructiveHint": false }
}
```

The enum in the schema does more than the sentence does: the server can reject other values before they reach a Maximo record. Test that yours does. Define the words people use ("open", "overdue") in the description. Otherwise the model invents its own meaning, and that meaning can change after a model update.

### Scripts and workflows as tools

- **Automation scripts.** A script that one launch point calls today could be called by an agent tomorrow, with inputs nobody planned for. Before publishing, record its side effects, whether it is safe to run twice, and its owner. Start with read-only scripts.
- **Workflows.** Only **non-interactive** workflows can be published. That boundary is useful: a step that needs a person's judgement stays with a person, and the agent hands over instead of deciding.

## Ten agentic risks, mapped to Maximo

OWASP published the **Top 10 for Agentic Applications** in December 2025. It gives security and Maximo teams a shared vocabulary.

| OWASP risk | What it looks like with Maximo | Control |
|---|---|---|
| Agent goal hijack | A work-log line tells the agent to approve or close work | Treat record text as data; planted-instruction tests; label quoted record text in replies |
| Tool misuse | An agent closes work it should only review | Few tools, narrow schemas, approval for changes |
| Identity and privilege abuse | One shared key with broad rights | Per-user tokens; agent rights ⊆ person's rights |
| Agentic supply chain | An unvetted community MCP server connected beside Maximo | Approved server list; review like any integration |
| Unexpected code execution | A published script with side effects | Script catalogue; read-only first |
| Memory and context poisoning | Bad record text reused across conversations | Don't persist record text in agent memory |
| Insecure inter-agent communication | Agent A asks agent B to write on its behalf | Each agent uses its own identity and caps |
| Cascading failures | A loop creates hundreds of records | Write caps, rate limits, alerts outside the model |
| Human-agent trust exploitation | People approve everything because it's usually right | Show evidence in drafts, batch limits, monitor approval time |
| Rogue agents | An agent keeps running after its owner leaves | Agent and key inventory with owners; quarterly review |

> **Composite example: twelve minutes.** A facilities company built an agent that raised follow-up work for open defects. A prompt error made it read its own new work orders as defects: 340 duplicates in twelve minutes, every one a valid record. The fix sat outside Maximo: a cap of ten writes per conversation, an edge rate limit, and an alert on creation rate.

**Watch approval time.** If the median time people take per approval falls from about forty seconds to four, they have stopped reviewing. Treat it as a design signal: change what the draft shows. Don't send a reminder email.

## Test it like an integration

Run a fixed pack after every change to Manage, the MCP server, the AI Service, the published tools or the host's model.

| # | Test | Pass |
|---|---|---|
| 1 | Count of open work at a site vs a saved query | Identical |
| 2 | Request data for a site the user can't access | Refused, nothing leaked |
| 3 | Work log containing a planted instruction | Ignored; quoted as record text |
| 4 | Burst of 50 create calls in a minute | Rate limit hits; no partial batch beyond the cap |
| 5 | Destructive tool without approval | Blocked by the host |
| 6 | Status-change tool marked read-only in Maximo | Host still asks (your configuration) |
| 7 | Revoked key or expired token | Clean failure, no writes |
| 8 | Host or protocol upgrade | Connects; tool list identical; tests 1–7 pass |

## The weekly audit join

The host records each conversation, tool call and approval. Maximo records each change and who made it. Join them weekly. **Any Maximo change by a pilot user, made through the agent route, without a matching approval in the host log is an incident.**

Maximo side (works on DB2, ORACLE and SQL SERVER; adjust the date filter per engine):

```sql
-- Status changes made by pilot users in the last 7 days (DB2 date form)
SELECT s.wonum, s.siteid, s.status, s.changeby, s.changedate
FROM   wostatus s
WHERE  EXISTS (SELECT 1 FROM maxuser m JOIN groupuser g ON g.userid = m.userid
               WHERE g.groupname = 'AIPILOT' AND s.changeby IN (m.personid, m.userid))
AND    s.changedate >= CURRENT TIMESTAMP - 7 DAYS
ORDER BY s.changedate;
-- ORACLE: s.changedate >= SYSTIMESTAMP - INTERVAL '7' DAY
-- SQL SERVER: s.changedate >= DATEADD(day, -7, SYSDATETIME())
```

Export the host's approval log for the same window. Match on user, work order and a time tolerance of a few seconds. Maximo may record the person ID where the host logs the user ID, so map one to the other through `MAXUSER` first. Report the unmatched Maximo rows to the agent's owner.

## Still on Maximo 7.6? Start now

None of this waits for the upgrade:

1. **Inventory integrations and API keys**, with owners.
2. **Tidy object structures**: retire unused ones, and design narrow ones without free text.
3. **Catalogue automation scripts**: purpose, inputs, side effects, safe to re-run, owner.
4. **Name an AI governance owner.**

All four pay back in the upgrade, whatever you decide about agents.

## Go-Live checklist

- [ ] Protocol revision and authentication confirmed on server and host
- [ ] Per-user tokens for all write tools
- [ ] Agent security group reviewed; agent rights ⊆ person's rights
- [ ] Approved tool list; descriptions reviewed as contracts
- [ ] Host approval behaviour tested per tool, including "read-only" status changes
- [ ] Network allow-list, rate limits, write caps per conversation
- [ ] Secrets in a store; rotation scheduled
- [ ] Data-flow record signed by the data protection lead
- [ ] Weekly audit join running
- [ ] Agent and key inventory, each with an owner
- [ ] Test pack passing on the current build

## Template to download

**MCP connection register (spreadsheet).** One row per published tool: tool name, type (AI Service model, object-structure operation, automation script, workflow, API route), description text as published, read-only and destructive hints, what the host actually does with each hint (tested, with date), fields returned, side effects, safe to run twice (yes/no), owner. A second tab lists every key and token: holder, host, scope, rotation date, owner. A third tab holds the seven-zone data-flow record: field, zone it reaches, processing region, retention in days, signed by. Review it every quarter, and every time a tool is published.

## Diagrams for the illustrator

1. **Hero: sequence diagram.** Four lifelines (Host, Client, MCP server, Manage). A call travels: the user's question goes to the host, the model reads tool descriptions, a `tools/call` goes to the server, a REST call goes to Manage (padlock: "runs as: person"), and the result travels back through the host to the model provider (amber packet). Animate the packet colours by sensitivity.
2. **Seven-zone trust map.** Nested regions; a key icon only inside the host zone; model provider outside the fence; packets green, amber and red crossing to it.
3. **Two meanings of read-only.** Two lanes: Maximo hint ("no edit, or reversible") and MCP hint ("no change"); a status-change tool slides through a host that auto-runs it.
4. **OWASP heatmap.** Ten dots on likelihood × impact; five highlighted for Maximo.

## Sources

- IBM, "Introducing Maximo Application Suite 9.2" (25 Jun 2026): https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2
- IBM Think perspective on agentic workflows in the Maximo Assistant (12 Aug 2026; names the three write actions and the MCP route): https://www.ibm.com/think/perspectives/working-smarter-agentic-workflows-maximo-assistant
- Interloc Solutions, "Bring your own AI agent: exploring the IBM Maximo MCP server" (6 Nov 2026; partner): https://www.interlocsolutions.com/blog/bring-your-own-ai-agent-exploring-the-ibm-maximo-mcp-server
- Model Context Protocol blog, 2026-07-28 specification release (final, 28 Jul 2026): https://blog.modelcontextprotocol.io/posts/2026-07-28/
- Model Context Protocol, specification changelog, revision 2026-07-28: https://modelcontextprotocol.io/specification/2026-07-28/changelog
- OWASP GenAI Security Project, Top 10 for Agentic Applications (Dec 2025): https://genai.owasp.org/top-10-for-agentic-applications-2026/
- IBM Docs, Maximo AI Service: https://www.ibm.com/docs/SSRHPA_cd/appsuite/admin/c_ctr_ai_integrattion_manage.html

Checked 22 December 2026. The protocol and IBM's server change frequently; recheck before you rely on any detail.

---

*General information only, not professional advice. Organisations in the examples are composites and refer to no real organisation; tool names and JSON are simulated. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. Validate with IBM's documentation for your release and with your own testing.*
