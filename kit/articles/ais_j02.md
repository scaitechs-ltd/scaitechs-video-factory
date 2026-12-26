---
title: Chatbot, Assistant, Agent: What Is the Difference?
lead: Three words, and suppliers do not always mean the same thing. The name on the box does not tell you what the tool can do in your systems. This article gives you one question that separates them, a simple example with a work order, and four checks before you connect anything.
theme: other
updated: 24 December 2026
photo: plant
---
## Ask What It Can Do, Not What It Is Called

We found no single official definition of these three words, and suppliers use them freely. The UK's data protection regulator, the Information Commission (until 30 September 2026 the Information Commissioner's Office, ICO), has noticed it too: the name "agent" is sometimes given to a chatbot with no connection to other tools.

So use one plain question: **does it talk, does it help, or does it act?**

:::fig columns
{"title":"Talk, Help or Act","alt":"Three columns with simple working definitions. Chatbot: it talks; you ask and it answers; it changes nothing in your systems. Assistant: it helps inside your work; it can see the document or record that you open to it, and it prepares a draft; you decide and save. Agent: it acts; you give it a goal, it chooses the steps and uses other systems; it can change real data.","cols":[{"title":"Chatbot","icon":"message-circle","color":"blue","fit":"It talks","points":[["-","You ask, it answers"],["-","Changes nothing in your systems"]]},{"title":"Assistant","icon":"user","color":"teal","fit":"It helps","points":[["-","Sees the work you open to it"],["-","Makes a draft, you save it"]]},{"title":"Agent","icon":"workflow","color":"purple","fit":"It acts","points":[["-","You give a goal, it picks steps"],["-","Can change real data"]]}]}
:::

These are our working definitions for beginners, not legal terms. One product can be all three. It may start as a chatbot, and become an agent on the day when somebody switches on a connection.

## One Request, Three Different Results

Here is an invented example. A technician types: "The pump in the basement is noisy again." The company keeps its assets and repairs in Maximo, a maintenance system. A **work order** is the record of one repair job.

:::fig matrix
{"title":"The Noisy Pump, Three Times","alt":"An invented example with the same request. The chatbot lists common causes of a noisy pump; if it is wrong, the technician reads a bad tip. The assistant reads the pump's history and drafts a work order; if it is wrong, the draft is wrong until a person corrects it. The agent creates the work order, chooses a date and orders a part; if it is wrong, a wrong order is already in the system.","heads":["What it does","If it is wrong"],"rows":[{"icon":"message-circle","label":"Chatbot","color":"blue","cells":["Lists common causes","You read a bad tip"]},{"icon":"user","label":"Assistant","color":"teal","cells":["Reads the history, drafts a work order","You correct the draft"]},{"icon":"workflow","label":"Agent","color":"purple","cells":["Creates the order, books a date, orders a part","The wrong order already exists"]}],"note":"Invented example. A competent person decides about the pump itself."}
:::

Look at the last column. What changes is **how far a mistake travels** before a person sees it.

## A Chatbot Can Do Good, and It Can Cost Money

**A careful public example.** GOV.UK Chat answers questions about UK government services in the GOV.UK app. Its own team has called it an AI assistant. By our question it talks: its launch text describes answers, not actions.

It offers links back to the official guidance and shows when users should check there. In March 2026 the team reported that accuracy in its tests had risen from 76% to 90%. So some answers were still wrong.

**A public example that went wrong.** In 2022, the chatbot on Air Canada's website told a customer that he could ask for a reduced fare after his trip. The airline's own page said the opposite. In February 2024, a tribunal in British Columbia, Canada, ordered the airline to pay about 812 Canadian dollars. It did not accept that the chatbot was something separate from the company.

The lesson: "it only talks" does not mean "it cannot hurt". People act on what they read.

## How an Agent Works, Step by Step

A normal program follows a path that a developer fixed. An agent uses a language model, the engine behind many chat tools, to choose its own path.

:::fig chain
{"title":"The Working Loop of an Agent","alt":"Four boxes in a row, simplified. A person gives a goal. The agent plans the steps. It uses a tool, for example a database, an email system or a work order system. It checks the result and may plan again. The third box is highlighted, because this is where real data can change. The good way: small rights and approval by a person before important steps. The bad way: full access from the first day.","items":[["target","Goal","A person says what"],["route","Plan","The agent picks the steps"],["plug","Tool","It reads, writes or sends"],["search","Check","It looks at the result"]],"key":2,"loop":"Plan again until the goal is reached","good":"Small rights, approval for important steps","bad":"Full access from the first day","note":"Simplified."}
:::

This is useful for work with many small steps. It is also why the UK's National Cyber Security Centre (NCSC) gave a warning in May 2026: more freedom makes these systems more useful and more hazardous. It advises small pilots (first tests with few users) with tight limits, few access rights, monitoring and real human oversight.

It also asks a good question for every project: do you need AI here at all, or would a simpler automation do the job with less risk?

## Four Questions Before You Connect Anything

:::fig quad
{"title":"Four Questions for Your Supplier or IT Team","alt":"Four questions. What can it read? Ask for the list of systems and data. What can it change? Ask if it can write, send or delete. Who approves? Ask which steps wait for a person. How do we stop it? Ask for the log and the off switch.","items":[["eye","What can it read?","Ask for the list of systems","blue"],["pencil","What can it change?","Write, send, delete?","coral"],["user-cog","Who approves?","Which steps wait for a person?","teal"],["octagon-alert","How do we stop it?","Log and off switch","purple"]]}
:::

A **log** is the record of everything that the tool did. If nobody can answer the four questions, it is too early to connect the tool to live data, the real data that people work with. A test copy with invented records is a better place to learn.

:::case
{"title":"The Assistant That Became an Agent","what":"A team used an AI assistant to draft replies to support tickets. A colleague switched on an option to send them automatically.","why":"Nobody saw it as a new tool, so nobody asked who approves. On the first evening, 40 customers received an answer about the wrong system.","fix":"The team switched back to drafts, wrote to the customers, and made a rule: every new right for the tool needs a named owner and a test."}
:::

## What the Law Says: UK, EU, World

- **United Kingdom.** The Competition and Markets Authority published guidance on AI agents and consumer law in March 2026, updated in October. It says that a business answers for its agent as it does for an employee, even if another company built it. If the agent uses personal data (information about a person), data protection law applies too.
- **European Union.** Since 2 August 2026, the AI Act requires providers to design systems so that people know when they are talking directly to an AI. There are exceptions.
- **Rest of the world.** Rules differ. The Canadian case above is one tribunal's decision, not a rule for other countries.

More in [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This section describes the position on 23 December 2026. This is general information, not legal advice.

:::checklist
{"title":"Try it now","items":[["search","Choose one AI tool that your company allows"],["message-circle-question-mark","Decide: does it talk, help or act?"],["key","Ask its owner what it can change"]]}
:::

**Next in this series:** What Is a Prompt? Write Your First Good One

## Sources

- [ICO, Tech Futures: Agentic AI, introduction, read in December 2026](https://ico.org.uk/about-the-ico/research-reports-impact-and-evaluation/research-and-reports/technology-and-innovation/tech-horizons-and-ico-tech-futures/ico-tech-futures-agentic-ai/introduction/)
- [GOV.UK, AI Insights: Agentic AI, updated 3 August 2026](https://www.gov.uk/government/publications/ai-insights/ai-insights-agentic-ai-html)
- [NCSC, Thinking carefully before adopting agentic AI, 15 May 2026](https://www.ncsc.gov.uk/blogs/thinking-carefully-before-adopting-agentic-AI)
- [Competition and Markets Authority, consumer law and AI agents, updated 30 October 2026](https://www.gov.uk/government/publications/complying-with-consumer-law-when-using-ai-agents/complying-with-consumer-law-when-using-ai-agents)
- [European Commission, transparency rules of the AI Act, 20 July 2026](https://europa.eu/newsroom/ecpc-failover/pdf/ip-26-1653_en.pdf)
- [Government Digital Service, GOV.UK Chat launches, 14 May 2026](https://gds.blog.gov.uk/2026/05/14/gov-uk-chat-launches/)
- [Inside GOV.UK, five things learned testing GOV.UK Chat, 16 March 2026](https://insidegovuk.blog.gov.uk/2026/03/16/5-things-we-learned-testing-gov-uk-chat-an-ai-assistant-for-government)
- [Civil Resolution Tribunal, British Columbia, 2024 BCCRT 149, 14 February 2024](https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do)
