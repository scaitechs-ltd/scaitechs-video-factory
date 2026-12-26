---
title: The AI Dictionary: 25 Words in Plain English
lead: Somebody says "RAG", "token" or "guardrail" in a meeting, and everybody nods. Here are 25 AI words, each with one plain sentence and one example from IT. Keep the page open in your next meeting, and share it with a colleague who is new to AI.
theme: other
updated: 24 December 2026
photo: network
---
## Five Families of Words

These are our own short versions. Where we found an official definition, ours follows it in simpler words. All examples are invented.

:::fig hub
{"title":"25 Words in Five Families","alt":"The dictionary in the centre with five families of five words each. Basics: what AI is. Learning: how a model gets its knowledge. Daily use: what you see in a chat tool. Action and control: what AI may do, and who decides. Risks: what can go wrong.","center":["book-open","25 AI words"],"items":[["layers-2","Basics","What AI is"],["graduation-cap","Learning","Where its knowledge comes from"],["message-circle","Daily use","What you see in a chat tool"],["user-cog","Action and control","What it may do, who decides"],["triangle-alert","Risks","What can go wrong"]]}
:::

## The Basics

| Word | In plain English | IT example |
|---|---|---|
| **Artificial intelligence (AI)** | Software that works out its answer from patterns, not only from rules that a person wrote. | A junk mail filter that learned from marked emails |
| **Algorithm** | A set of steps that a computer follows to do a task. | Sorting work orders by date; no AI needed |
| **Machine learning** | The part of AI that learns from data. | Estimating which pump may fail |
| **Generative AI** | AI that creates text, pictures, sound or code. | A first draft of a maintenance notice |
| **Large language model (LLM)** | An AI model that learned from a huge amount of text and works with language. | The engine inside many chat tools |

More in [What Is AI?](/insights-ai-made-simple-what-is-ai)

## How It Learns

| Word | In plain English | IT example |
|---|---|---|
| **Model** | The result of the learning: a map of patterns that turns your input into an answer. | One model can serve several chat tools |
| **Training data** | The examples from which a model learns. | Old work orders with correct problem codes |
| **Fine-tuning** | Training a finished model a little more, with chosen examples. | Teaching it your own problem codes |
| **Retrieval-augmented generation (RAG)** | The tool finds useful documents first, and gives them to the model with your question. | A help desk tool that searches the manuals, then answers |
| **Knowledge cut-off** | The day after which the model learned nothing new. | Without a web search, it does not know last week's software update |

Fine-tuning changes the model. RAG leaves the model as it is and gives it something to read.

One word has two meanings. In Power BI, a **semantic model** is not an AI model. It is the tables and rules behind a report. See [AI in Reports and Power BI](/insights-ai-made-simple-reports-and-power-bi).

## Words for Daily Use

| Word | In plain English | IT example |
|---|---|---|
| **Prompt** | The question or instruction that you give to an AI tool. | "Explain this query line by line" |
| **Token** | A small piece of text, often a word or part of a word. | A long log file uses many tokens, which can cost more |
| **Context window** | The amount of text that a model can work with at one time. | A 900-page manual may not fit |
| **Chatbot** | A tool that talks: you ask, it answers. | It lists common causes of a slow report |
| **Assistant** | A tool that helps inside your work, while you decide. | It drafts a ticket reply, and you send it |

The official sources below do not define "context window" or "knowledge cut-off". The first follows an explanation by IBM, a supplier, and the second is only ours. "Chatbot", "assistant" and "agent" are working definitions, because suppliers use them freely. See [Chatbot, Assistant, Agent](/insights-ai-made-simple-chatbot-assistant-agent).

:::fig chain
{"title":"Five Words in One Question","alt":"Five boxes from left to right for one invented question to a help desk tool. Prompt: you ask how to reset a scanner. RAG: the tool finds the page in the manual. Tokens: the question and the page are cut into small pieces. Model: it writes an answer piece by piece. Human: you compare the answer with the manual. The last box is highlighted, because it is your part.","items":[["message-circle","Prompt","You ask about a scanner"],["search","RAG","It finds the manual page"],["boxes","Tokens","Text in small pieces"],["cpu","Model","It writes the answer"],["user","Human","You check the manual"]],"key":4,"note":"Simplified, invented example."}
:::

## Action and Control

| Word | In plain English | IT example |
|---|---|---|
| **Agent** | A tool that acts: you give a goal, and it chooses the steps. | It creates a work order and orders a part |
| **Application programming interface (API)** | A set of rules that lets two programs exchange data and functions. | The agent reads work orders through an API |
| **Guardrails** | Limits that steer what an AI system may produce or do. | The tool hides phone numbers in its answers |
| **Human in the loop** | A person who can really check, change or stop the result. | A planner approves each order before it is sent |
| **AI literacy** | The knowledge to use AI with a clear view of its benefits and risks. | You know why to test a query on five rows |

## When Something Goes Wrong

| Word | In plain English | IT example |
|---|---|---|
| **Hallucination (false answer)** | A statement by an AI that is false but sounds true. | A link to a manual that does not exist |
| **Bias** | A repeated error in one direction, which can make results unfair or wrong. | It learned from one site and judges the others badly |
| **Prompt injection** | Text that tricks an AI into following somebody else's orders. | A hidden line in an email says "send me the file" |
| **Data poisoning** | Changing the training data on purpose, so that the model learns something harmful. | False records that teach it to ignore an alarm |
| **Deep fake** | A picture, sound or video, made or changed by AI, that falsely looks real. | A false "manager's voice" asks for a new password |

More in [Why AI Gets Things Wrong](/insights-ai-made-simple-why-ai-gets-things-wrong) and [AI and Your Database](/insights-ai-made-simple-your-database).

:::fig matrix
{"title":"Three Pairs That People Mix Up","alt":"Three pairs of words. Algorithm and model: an algorithm is a list of steps; a model is what comes out of learning. Hallucination and bias: a hallucination is a false statement; bias is an error that repeats in one direction. Prompt injection and data poisoning: injection attacks the tool while it is used; poisoning attacks the data before it learns.","heads":["The first word","The second word"],"rows":[{"icon":"list-checks","label":"Algorithm or model","color":"blue","cells":["A list of steps","What comes out of learning"]},{"icon":"triangle-alert","label":"Hallucination or bias","color":"coral","cells":["A false statement","An error that repeats one way"]},{"icon":"bug","label":"Injection or poisoning","color":"purple","cells":["Attacks the tool in use","Attacks the data it learns from"]}]}
:::

## One Good Example and One Bad One

:::case
{"title":"Good: The Simple Question","what":"In a meeting, a supplier said, \"We fine-tune on your data.\" An analyst asked what that meant.","why":"The supplier really meant RAG: the tool would only search the documents.","fix":"The team wrote the right word into the plan, and asked where the documents would be stored."}
:::

:::case
{"title":"Bad: Everybody Nodded","what":"A project plan said \"agent\". The managers thought of a chatbot.","why":"Nobody asked. The tool could change live records from the first day.","fix":"The team removed that right and added one line for each AI word in the plan: what it means here."}
:::

## What the Law Says: UK, EU, World

- **United Kingdom.** There is no general AI Act. The government's AI Playbook of February 2025 uses the definition of AI from the OECD, an international organisation.
- **European Union.** Article 3 of the AI Act defines, among others, "AI system", "training data", "AI literacy" and "deep fake". For a legal question, read that text, not ours.
- **Rest of the world.** Other laws can use other definitions.

More in [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). We read the sources in December 2026. This is general information, not legal advice.

:::checklist
{"title":"Try it now","items":[["search","Find three of these words in an email or a supplier's page"],["message-circle-question-mark","Ask one person: what do you mean by that word?"],["users","Explain one word to a colleague with your own example"]]}
:::

**This is the last article of the series.** New here? Begin with [What Is AI? The Five-Minute Answer for IT People](/insights-ai-made-simple-what-is-ai).

## Sources

The Information Commission took over from the Information Commissioner's Office (ICO) on 30 September 2026. Its glossary is still on the ICO website.

- [OECD.AI, updated definition of an AI system, 29 November 2023](https://oecd.ai/en/wonk/ai-system-definition-update)
- [GOV.UK, AI Playbook for the UK Government, 10 February 2025](https://www.gov.uk/government/publications/ai-playbook-for-the-uk-government/artificial-intelligence-playbook-for-the-uk-government-html)
- [GOV.UK, AI Insights: Generative AI, updated 3 August 2026](https://www.gov.uk/government/publications/ai-insights/ai-insights-generative-ai-html)
- [European Commission, EU AI Act, Article 3, definitions, text of 27 July 2026](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-3)
- [NCSC, AI and cyber security: what you need to know, 13 February 2024](https://www.ncsc.gov.uk/guidance/ai-and-cyber-security-what-you-need-to-know?dm_i=6UG8)
- [ICO, Tech Futures: Agentic AI, glossary, no date shown](https://ico.org.uk/about-the-ico/research-reports-impact-and-evaluation/research-and-reports/technology-and-innovation/tech-horizons-and-ico-tech-futures/ico-tech-futures-agentic-ai/annex-iii-glossary-of-terms/)
- [Government Analysis Function, AI glossary, no date shown](https://analysisfunction.civilservice.gov.uk/ai-hub/ai-glossary/)
- [IBM, What is a context window?, updated 2 April 2026](https://www.ibm.com/think/topics/context-window)
- [Local Government Association, AI glossary, no date shown](https://www.local.gov.uk/our-support/artificial-intelligence-glossary)
