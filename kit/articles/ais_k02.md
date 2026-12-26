---
title: Foundry and AIP: What Is the Difference?
lead: Two names often appear together when people talk about Palantir, and they are easy to mix up. This article explains in plain English what each one does, where language models come in, how a person stays in control, and what an IT team should ask before AI touches business data.
theme: other
updated: 24 December 2026
photo: network
---
## The Short Answer: One Holds the Data, One Adds the AI

**Foundry** is the data platform. It connects data from other systems, prepares it, and gives people reports and applications to work with. **AIP** is the AI platform. It connects language models to that data, and gives teams the tools to build assistants and automations.

A language model is the kind of AI behind today's chatbots. It reads and writes text, and it can be wrong.

:::tip
This article is independent. SCAITECHS LTD is not a partner of Palantir. Palantir, Foundry and AIP are names and trademarks of their owner.
:::

The product facts below come from Palantir's public documentation, read in December 2026. They are the vendor's own description, not a test of ours. Most of these pages show no date, and AI products change fast. There is also a public debate about the company and some public projects, for example in a UK House of Commons debate on 16 April 2026 about an NHS platform. We take no side here.

## How the Two Work Together

Between the data and the AI sits the **Ontology**. This is Palantir's name for a shared model of the business: things such as a pump, a site or a work order, the links between them, and the actions that people may take. The article on [the Ontology with a simple asset example](/insights-palantir-foundry-ontology-asset-example) explains it step by step.

:::fig flow
{"title":"From Your Systems to an AI Suggestion","alt":"Three groups from left to right. First, your systems: maintenance system, finance system and files. Second, Foundry: prepares the data, holds the Ontology, and applies access rights. Third, AIP: connects language models, runs assistants and automations, and tests the results.","groups":[{"title":"Your systems","icon":"server","color":"navy","items":[["wrench","Maintenance system"],["calendar-check","Finance system"],["files","Files"]]},{"title":"Foundry","icon":"database","color":"blue","items":[["filter","Prepares the data"],["network","Holds the Ontology"],["lock","Applies access rights"]]},{"title":"AIP","icon":"message-circle","color":"purple","items":[["plug","Connects language models"],["workflow","Runs assistants and automations"],["clipboard-check","Tests the results"]]}],"note":"Simplified by SCAITECHS from the vendor's documentation, December 2026."}
:::

The vendor describes a third platform too, **Apollo**. It installs and updates the software of the other two.

So AIP is not a separate chatbot next to Foundry. The vendor presents the two as parts of one architecture. If you are new to the subject, start with [Palantir Foundry in plain English](/insights-palantir-foundry-in-plain-english).

## Which Parts Use a Language Model?

"It is on Palantir" does not mean "AI decided it". A pipeline that joins two tables, or a chart of open work orders, can work without any language model. The documentation even describes monitoring tools that work when AIP is not switched on.

These parts do use language models:

:::fig matrix
{"title":"AIP Tools That Use Language Models","alt":"Five tools with their purpose and a first question to ask. AIP Assist answers questions about using the platform. AIP Threads works on documents with no setup. AIP Logic builds AI functions without code. AIP Chatbot Studio, formerly Agent Studio, builds assistants that use business data. The Use LLM step in Pipeline Builder runs a model over many rows.","heads":["What it does","First question"],"rows":[{"icon":"message-circle-question-mark","label":"AIP Assist","color":"blue","cells":["Answers questions about the platform","Who may use it?"]},{"icon":"file-text","label":"AIP Threads","color":"teal","cells":["Works on documents, no setup","Which documents are allowed?"]},{"icon":"workflow","label":"AIP Logic","color":"purple","cells":["Builds AI functions without code","Can it change data?"]},{"icon":"users","label":"Chatbot Studio","color":"coral","cells":["Builds assistants on business data","Which tools can it use?"]},{"icon":"table","label":"Use LLM step","color":"yellow","cells":["Runs a model over many rows","Was it tried on a few rows?"]}]}
:::

AIP Chatbot Studio was called AIP Agent Studio before, so older material uses the old name. A further tool, **AIP Evals**, tests AI functions against prepared cases. Smaller helpers exist too, for example in the note editor.

## How a Person Stays in Control

### Approvals: Automatic or After a Yes

This is the setting to understand first. In AIP Logic, a change to the data can be applied automatically, or wait as a proposal until a person accepts it. The vendor recommends the second way when an action has serious or unclear effects. In Chatbot Studio, an action can also run by itself or only after the user confirms.

:::fig chain
{"title":"An Invented Example: The Noisy Pump","alt":"Four steps in an invented example. A technician writes a note that a pump is noisy. An AI function reads the note and suggests an urgent work order. A planner checks the pump history and accepts or rejects. Only then does the data change. The planner's step is highlighted. Good: the AI suggests and the planner decides. Bad: the priority changes and nobody looks.","items":[["pencil","Technician","Writes: pump is noisy"],["lightbulb","AI function","Suggests an urgent job"],["user-cog","Planner","Checks and decides"],["database","Data","Changes only after yes"]],"key":2,"good":"The AI suggests, the planner decides","bad":"The priority changes and nobody looks"}
:::

There is a detail that is easy to miss. In December 2026, the page on automations says that open proposals are visible only to the user who created the automation, and only for 24 hours. The vendor gives security as the reason. As we read it, a proposal made on Friday evening could be out of sight on Monday. Ask who reviews, and what happens at weekends.

### Access Rights: Reading and Writing Are Different

For AIP Logic, the documentation says that access rules filter what the model can read for a user. It also gives a clear limit: these rules do not cover the text that the model writes, or the changes that it prepares. A summary can therefore carry sensitive facts to a new place. The vendor's advice is to protect the result with its own data label.

### Logs: Useful, and Sensitive

Audit logs record who did what, when, and on which resource. A separate monitoring view shows the runs of the past 30 days. The logs there can include the prompts and the amount of model use. The page does not say what happens to older runs, so ask.

:::warn
**Logs can hold personal data.** The vendor says that audit logs may contain names and email addresses. If prompts are logged, they may contain business data too. Decide who can read the logs before the first test.
:::

### Where the Data Goes

Palantir states that outside model providers do not keep prompts or answers, and do not train their models with customer data. It also says that regional processing, for example in the UK or the EU, exists only for some models. These are vendor statements. Ask to see them in your contract, for each model that you plan to use.

:::case
{"title":"The Approval That Was Skipped","what":"A support team let an AI function sort new tickets and change their priority by itself.","why":"In the test, all the answers looked good, so the team skipped the approval step. Later, a short note about a leak was marked as low priority.","fix":"The team turned on approval for every priority change, tested who can really see the open proposals and for how long, named a second reviewer, and added the leak note to its test cases."}
:::

## Strengths and Limits to Weigh

:::fig columns
{"title":"A Balanced First View","alt":"Two columns. Possible strengths: data, access rights and AI in one place; approval can be required before a change; tests and logs are part of the platform. Points to weigh: work built on one vendor can be hard to move; rights and approvals need careful setup; an AI answer can still be wrong; total cost needs a written estimate.","bg":"navy","cols":[{"title":"Possible strengths","icon":"star","color":"green","fit":"As the vendor describes them","points":[["y","Data, rights and AI in one place"],["y","Approval before a change is possible"],["y","Built-in tests and logs"]]},{"title":"Points to weigh","icon":"scale","color":"yellow","fit":"Our general view","points":[["q","How easily can you leave?"],["q","Who sets up rights and approvals?"],["q","What is the total cost?"],["n","AI answers can still be wrong"]]}]}
:::

We give no price here, because we have not read an official price list. The annual report for 2025 says that contracts generally run from one to five years, and that many can be ended early. Ask what applies to yours.

## What to Ask Before You Connect AI to Business Data

These questions fit any product, not only this one.

:::checklist
{"title":"Eight questions for the first meeting","items":[["target","Which task do we want to improve, and how do we measure it now?"],["filter","What is the smallest set of data that is enough?"],["map-pin","Which model reads it, in which country, and what is kept?"],["lock","Whose access rights does each automation use?"],["user-cog","Which changes need a person, and who covers holidays?"],["archive","What is logged, for how long, and who can read it?"],["gauge","How is model use measured and charged, and can we set a limit?"],["upload","How do we take our data and our rules with us if we leave?"]]}
:::

The question on access rights matters. According to the vendor's page on automation permissions, actions and AI functions in an automation run with the rights of its owner. An owner with wide rights therefore gives the automation wide rights.

## Alternatives, in General Terms

You may not need a new platform. Look at the task first.

:::fig quad
{"title":"Four Other Ways to Start","alt":"Four alternatives. No language model: a rule, a report or a better search. AI inside a system you own: fewer connections, but limited to that system. A cloud data platform with a model service: flexible, but your team joins the parts. Open-source parts: more control, but your team runs and secures them.","bg":"ice","items":[["list-checks","No language model","A rule, a report or a better search","green"],["package","AI in a system you own","Fewer links, but only that system","blue"],["cloud","Cloud data platform","Flexible, but you join the parts","purple"],["code","Open-source parts","More control, more work for you","teal"]]}
:::

Compare them on the same small task, with the same invented data. Include the hours of your own team in the cost.

## What the Law and Guidance Say: UK, EU, World

- **United Kingdom.** There is no general AI Act on 23 December 2026. The UK GDPR and the Data Protection Act 2018 apply to personal data. The Information Commission (until 30 September 2026 the Information Commissioner's Office, ICO) published final guidance on automated decisions on 9 December 2026. A person who only clicks "approve" may not count as real human involvement.
- **European Union.** The EU GDPR applies, and the AI Act starts in stages. Most duties for high-risk uses, such as hiring, start on 2 December 2027.
- **Rest of the world.** Rules differ by country, and in the United States also by state.

An approval button does not make a project compliant. The dates and official texts are in the guide [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This is general information, not legal advice.

## Sources

- [Palantir documentation, AIP, Foundry and Apollo, undated, read in December 2026](https://www.palantir.com/docs/foundry/architecture-center/platforms)
- [Palantir documentation, AIP features, undated, read in December 2026](https://www.palantir.com/docs/foundry/aip/aip-features)
- [Palantir documentation, AIP Logic, undated, read in December 2026](https://www.palantir.com/docs/foundry/logic/overview)
- [Palantir documentation, automations and staged proposals, undated, read in December 2026](https://www.palantir.com/docs/foundry/logic/aip-logic-integration-automate)
- [Palantir documentation, permissions of automations, undated, read in December 2026](https://palantir.com/docs/foundry/automate/permissions/)
- [Palantir documentation, tools in AIP Chatbot Studio, undated, read in December 2026](https://www.palantir.com/docs/foundry/chatbot-studio/tools)
- [Palantir documentation, AIP security and privacy, undated, read in December 2026](https://www.palantir.com/docs/foundry/aip/aip-security)
- [Palantir documentation, audit logs, undated, read in December 2026](https://www.palantir.com/docs/foundry/security/audit-logs-overview)
- [Palantir documentation, Ontology and AIP observability, undated, read in December 2026](https://www.palantir.com/docs/foundry/aip-observability/overview)
- [Palantir, annual report (Form 10-K) for the year to 31 December 2025, read in part](https://investors.palantir.com/files/2025%20FY%20PLTR%2010-K.pdf)
- [NHS England, contract explainer that mentions the Commons debate of 16 April 2026, undated, read in December 2026](https://www.england.nhs.uk/digitaltechnology/nhs-federated-data-platform/security-privacy/contract-explainer/)
- [House of Commons Health and Social Care Committee, Federated Data Platform, letters and evidence, June to September 2026](https://committees.parliament.uk/work/9824/federated-data-platform/publications/)
- [ICO, automated decision-making guidance, 9 December 2026](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/automated-decision-making/)
- [EU, Regulation (EU) 2026/1744 of 8 July 2026, which amends the AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=OJ%3AL_202601744)
- [GOV.UK, Information Commission succeeds the ICO, 30 September 2026](https://www.gov.uk/government/news/information-commission-succeeds-the-ico-as-uks-data-protection-regulator)
