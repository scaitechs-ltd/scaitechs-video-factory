# Who Holds the Key? Connecting Your Own AI Agents to Maximo Through the MCP Server: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server") by the TTS lexicon. Read at about 150 words a minute. Text is identical to the spoken lines in scenecues.md (generated from it).

Spoken words: 1905. Estimated runtime at 150 wpm: 12:42 plus a 20 s end card.

## Part 1 (98 words, about 0.7 min)

### Hook

**NARRATION:** IBM just gave every AI agent in your company a door into Maximo.

The door works. The question is whose key turns the lock.

**ADA:** I'm Ada, an AI-generated presenter.

Last time we looked at the assistant inside Maximo.

Today it's the other direction: your own agents, from outside, calling Maximo through the MCP server that ships with nine point two.

### What you'll get

**ADA:** Six stops. The protocol in one minute.

What's inside IBM's server.

The seven zones your data crosses.

The identity decision that shapes everything.

Why a hint is not a control.

And the ten agentic risks, mapped to Maximo.

## Part 2 (542 words, about 3.6 min)

### MCP in a minute

**ADA:** MCP, the Model Context Protocol, is a published standard that lets an AI application talk to outside systems in one common way.

Its own analogy is a universal port for AI: one plug, many devices.

Your company's AI platform can plug into Maximo, the HR system and the document store the same way.

The AI application is the host.

The host runs a client, and each client holds one connection to one server.

The server publishes tools: named actions, each with a description and a list of inputs.

The model picks a tool by reading those descriptions, the way you'd skim a menu. That's worth pausing on. The description is code now. It steers behaviour.

Here's a simulated tool. A name, a description, an input schema,

and annotations, such as read only or destructive. A host may look at them before it asks you to approve something. Keep the word hint in mind.

**ADA:** And remember that the protocol under all of this is young, and still changing quickly.

The protocol itself is moving. The revision dated the twenty-eighth of July twenty twenty-six made it stateless.

No sessions, no start-up handshake, the protocol version carried on every request, and a new discover call.

It also deprecated dynamic client registration in favour of client metadata documents.

So ask two questions: which revision does IBM's server speak in your build, and which does your host speak?

A mismatch shows up as a clean error at best, and as a half-working connection at worst.

### Inside the Maximo MCP server

**ADA:** What IBM says is short. External agents and tools can work with Maximo's own agents and tools through the server, using actions like changing status and creating follow-up work.

A partner walkthrough from November fills in the detail. IBM's server is a separate pod, sitting next to Manage on the same OpenShift cluster.

Hosts connect to one route with one header: an API key for integrations, or an access token when the agent acts for different people.

Manage is the source of truth for the tool list,

and the server picks up changes about every ten minutes by default. Restart the pod if you can't wait, and check what's published with the list tools API.

Then take three questions to IBM for your build.

Which protocol revision does the server support? Which authentication modes are supported in production? And which tool types are documented, rather than reported by partners?

There are five tool types. AI Service models, like data retrieval. Single operations cut from object structures, like change status.

Automation scripts, non-interactive workflows, and API routes.

Scripts deserve a second look. A script that one launch point calls today could be called by an agent tomorrow, with inputs nobody planned for.

Before you publish one, write down its side effects, whether it's safe to run twice, and who owns it.

Underneath, every tool is a Maximo REST call, so security groups and status rules still apply.

And there are gaps. The same partner notes no Monitor or Predict tools in nine point two.

**CHALLENGER:** So does the server work out when Maximo should be involved?

**ADA:** No. The server publishes tools and runs them. It doesn't decide which agent may call which tool, when, or for whom. That's orchestration, and it's yours to design.

## Part 3 (241 words, about 1.6 min)

### Seven zones

**ADA:** Before anyone draws a single arrow, draw the fences. There are seven zones. First, the user.

The AI host, which holds the credentials for Maximo.

Then the model provider. It reads prompts and tool results, and it must never be given a Maximo credential.

The network edge, where you limit who reaches the server, and how often.

A sensible starting point is a cap per agent per minute, set well below what a person could do by hand.

The MCP server. Manage itself, the last line of control.

And the other systems the same agent can call.

Most designs forget that third zone. Anything a tool hands back can end up there, inside the next prompt.

So if work logs contain names, phone numbers or home addresses, those leave too, unless the design stops them.

The cheapest control is upstream. Publish a narrow object structure that simply doesn't carry free text, rather than filtering afterwards.

Then put it on paper: each field allowed to leave, the region that processes it, and the number of days it's retained.

Picture an electricity network that found customer phone numbers in its work logs. It didn't stop the project.

Its team published a slim object structure with no free-text fields, made it read only, and agreed how long the model provider could keep anything.

Its data protection officer signed the data-flow record in a week, because the answer to "what leaves?" fitted on one line.

## Part 4 (238 words, about 1.6 min)

### Whose identity?

**ADA:** Next comes the choice everything else depends on. When the agent calls Maximo, who is it, as far as Maximo can tell?

Pass a token for the signed-in person, and Maximo sees that person. Every change in the audit trail carries their own user name.

In practice that's a short-lived token, issued for one person, that the host passes with each call.

Give the agent a user of its own, and the trail shows the agent, never the human who made the request.

And with a reused integration account, you get broad batch rights, and no idea who asked for what.

**CHALLENGER:** But one API key is so much simpler.

**ADA:** It is, for read-only use by a narrow group.

Once it can write, today's shortcut becomes the hole your auditors find next year.

Picture a port that connected its agent with the key of an old interface user.

Nine hundred changes later, a crane inspection was cancelled by mistake, and nobody could say who'd asked.

So anything that writes runs on per-person tokens. And under any pattern, the agent never holds a right the requester lacks.

An agent that can do more than the supervisor who asked is a side door around your own security model.

Store keys in the host's vault, not in a file on someone's laptop.

Rotate them on a schedule. Let only the host's addresses reach the route. And put a name against every key.

## Part 5 (304 words, about 2.0 min)

### Hints aren't controls

**ADA:** Back to that word. Hint.

In Maximo's tool set, the destructive hint is the flag that makes the built-in assistant ask for approval.

The read-only hint is broader than you'd expect. The partner reports it's ticked for tools that don't edit data, or whose edits are reversible, such as a status change.

The protocol's own meaning of read only is stricter: no change at all.

Now connect an external host that runs read-only tools without asking. A status change just went through with no approval.

**ADA:** Nobody broke a rule. Two systems simply used the same words for different things.

So test what the host actually does with each hint, and write tool descriptions like contracts. One job.

Clear limits, such as which statuses count as open.

Named inputs, and what comes back. The model chooses tools by reading them.

The same thinking applies to workflows. Only non-interactive workflows can be published, which is a useful boundary.

If a step needs a person's judgement, it stays with a person, and the agent hands over rather than deciding.

### Test it like an integration

**ADA:** Before Go-Live, treat the connection as an interface, not a chat window.

Keep a fixed set of tests, and rerun it whenever Manage, the MCP server, the AI Service or the host's model changes.

Does a count match the saved query? Is a site without access refused? Is a planted instruction ignored?

Do fifty quick create requests run into the rate limit? Is a destructive call blocked without approval?

Is a revoked key refused cleanly? And after a protocol or host upgrade, does everything still connect?

Then join the two logs every week. The host records each conversation, tool call and approval. Maximo records each change and who made it.

Any Maximo change without a matching approval in the host log is an incident, however small it looks.

## Part 6 (366 words, about 2.4 min)

### Ten risks, mapped to Maximo

**ADA:** OWASP published a top ten for agentic applications in December twenty twenty-five. It gives security teams and Maximo teams a shared vocabulary. Five bite hardest here.

Goal hijack: a work log line that tries to redirect the agent.

Text inside a record is content, never a command, and your tests should plant some to prove it.

Remember that anyone who can type in a work log can now write to the agent's prompt.

Tool misuse: an agent that should only look at work ends up closing it. Publish a handful of tools, each with a narrow scope.

Identity and privilege abuse: a single broad key shared by everything. That's the port story again.

Supply chain: someone connects an unvetted community server next to Maximo, with broad credentials, because a blog post said it was handy.

Keep an approved server list, and treat a new MCP server like any new integration: reviewed, owned, and logged.

And cascading failures. Picture a facilities company whose agent raised follow-up work for open defects, then read its own new work orders as defects.

Twelve minutes later there were three hundred and forty duplicate work orders, every one of them valid.

The fix sat outside Maximo: a write cap per conversation, a rate limit at the edge, and an alert.

Two more from the list. Rogue agents: an agent that keeps running after its owner has left.

Keep an inventory of agents and keys, each with an owner, reviewed every quarter.

And human-agent trust exploitation: people approving whatever the agent proposes, because it's usually right.

Watch the time people take per approval. When it falls from forty seconds to three, they've stopped reviewing.

That's a design signal, and the next video shows how one team fixed it.

**ADA:** Most estates watching this are still on seven point six, which raises the obvious question.

**CHALLENGER:** We're still on Maximo seven point six. What can we do now?

**ADA:** Plenty. Inventory your integrations and API keys.

Tidy your object structures.

Catalogue your automation scripts, with side effects and owners, because any of them could become a tool.

And appoint one owner for AI governance. Every one of those jobs helps the upgrade, whatever you decide about agents.

## Part 7 (116 words, about 0.8 min)

### Recap and next

**ADA:** Three things to keep. Identity first: per-user tokens for anything that writes.

Hints are not controls: test what your host really does with them.

And the protocol only connects things; it doesn't decide anything. Orchestration, governance and testing remain your design, and they're where most of the project's effort belongs.

Next, we take all of this into a depot at six in the morning.

A governed pilot, sixteen weeks, six tools, thirty tests, and the three things that went wrong in rehearsal.

The guide for this video, with the trust map and the checklist, is on the Sky Tecks website.

**NARRATION:** Thanks for watching. Always validate with IBM's documentation for your release, and with your own testing.
