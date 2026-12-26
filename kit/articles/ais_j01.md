---
title: What Is AI? The Five-Minute Answer for IT People
lead: You work with software every day, but "AI" is on every slide and nobody explains it. This article gives you one clear sentence, a simple test to see what is AI and what is not, and three small steps to try today. You need no mathematics.
theme: other
updated: 24 December 2026
photo: network
---
## AI in One Sentence

**AI is software that works out its answer from patterns, not only from rules that a person wrote.**

That is our short version. The official one comes from the OECD, an international organisation. The UK government uses it too, in its AI Playbook. It describes a machine that receives an input and infers how to produce an output: a prediction, a text, a recommendation or a decision. "Infers" means that it draws a conclusion from what it has seen.

AI is not new. The name goes back to a workshop in 1956. What is new is how easy it is to use: today you type a normal sentence, and it answers.

## Rule or Pattern? The Simple Test

Think of junk email. You can stop it in two ways.

:::fig change
{"title":"Two Ways to Stop Junk Email","alt":"A comparison. Fixed rule, which is normal software: a person writes the rule, for example move the email if the title contains the word prize; the same input gives the same result; a new trick needs a new rule. Learned pattern, which is AI: the software studies many emails marked as junk or not junk; it gives a probability; it can catch an email that nobody described, and it can also be wrong.","left":"Fixed rule: normal software","right":"Learned pattern: AI","rows":[["pencil","A person writes the rule","graduation-cap","It learns from marked examples"],["check","Yes or no","chart-line","How likely is it?"],["plus","New trick, new rule","search","May catch a new trick"],["bug","Wrong if the rule is wrong","triangle-alert","Can be wrong without warning"]]}
:::

So ask one question about any tool: **did a person write every rule, or did the software learn from examples?** This is a first test, not a legal one. The EU definition also covers some systems that draw conclusions from knowledge written down by people.

The European Commission uses a similar line in its 2025 guidelines on the EU AI Act. A junk mail filter that learned from examples is AI. A database that sorts and filters is not. A dashboard, a screen with charts and totals, is not AI if it only shows data.

Two names in the next table: **SQL** is a language for asking a database questions, and **Power BI** is a Microsoft tool for reports.

:::fig matrix
{"title":"Is It AI? Five Things From an IT Office","alt":"Five common tools. A SQL query with a filter: not AI, because a person wrote the rule. A Power BI page with totals: not AI, because it only shows data. An alert when a repair job is late: not AI, because it is a fixed condition. A model that estimates which pump may fail: AI, because it learned from past data. A chat tool that writes a text: AI, because it learned from a very large amount of text.","heads":["Is it AI?","Why"],"rows":[{"icon":"database","label":"SQL query with a filter","color":"grey","cells":["No","A person wrote the rule"]},{"icon":"chart-column","label":"Power BI page with totals","color":"grey","cells":["No","It only shows data"]},{"icon":"bell","label":"Late repair job alert","color":"grey","cells":["No","A fixed condition"]},{"icon":"gauge","label":"Pump failure estimate","color":"teal","cells":["Yes, if it learned","Patterns in past data"]},{"icon":"message-circle","label":"Chat tool that writes","color":"teal","cells":["Yes","Patterns in a lot of text"]}],"note":"General examples. One product can contain both kinds."}
:::

For a total, a date or a legal deadline, a fixed rule is often the better choice.

## Four Words You Will Hear Every Week

Each one is a smaller part of the one before it. The last, LLM, means **large language model**.

:::fig stack
{"title":"Four Words, From Wide to Narrow","alt":"Four layers from the widest to the narrowest. Artificial intelligence is the whole field. Machine learning is the part that learns from data. Generative AI is the part that creates text, pictures or code. A large language model, or LLM, is the kind that works with language, and it is the engine inside many chat tools.","layers":[["layers-2","**AI:** the whole field","navy"],["graduation-cap","**Machine learning:** learns from data","blue"],["pencil","**Generative AI:** creates content","teal"],["message-circle","**LLM:** works with language","green"]],"note":"Simplified. Real products often mix several kinds."}
:::

When people say "AI" in a meeting, they often mean only the last one. Ask which kind they mean.

## How a Chat Tool Writes an Answer

An LLM does not look up a finished answer in a table. It cuts your text into small pieces, called **tokens**. It turns them into numbers. Then it works out which piece is likely to come next, adds it, and starts again.

The UK government's explanation, updated in August 2026, makes the limit clear: such a model has no human understanding of the meaning, and nobody guarantees that its answer is correct. Some tools also search documents or the web first. That can help, but you still check.

:::tip
**Remember this:** a smooth sentence tells you that the model writes well. It does not tell you that the fact is true. The UK's National Cyber Security Centre (NCSC) warns that these models can present something false as a fact.
:::

## One Good Use and One Bad Use

:::case
{"title":"Good: A First Draft","what":"A support analyst must explain a planned database stop to people outside IT.","why":"His draft is full of technical words, and nobody understands it.","fix":"He asks an approved AI tool for a simpler version, without names or secret details. He corrects one wrong time and sends it himself."}
:::

:::case
{"title":"Bad: A Total Without a Check","what":"An analyst pastes a long list of public prices into a chat tool and asks for the total.","why":"The answer looks exact, so she puts it in a report. Two lines are missing from the sum.","fix":"Use a formula or a SQL query for the total. Ask the AI to explain the formula, not to replace it."}
:::

In the first case a person checked the result. In the second, nobody looked.

## You Are Not Late

In June 2026, about 35% of UK businesses with 10 or more employees said that they used at least one type of AI. In September 2023 it was about 12%. The figures come from the Office for National Statistics (ONS), and the survey leaves out some sectors, such as finance, public health services and public education.

So use is growing, but most of these businesses had not reported any. A calm, careful start now is a good start.

## What the Law Says: UK, EU, World

- **United Kingdom.** There is no general AI Act. Existing laws still apply, for example data protection law when you type personal data (information about a person) into a tool.
- **European Union.** The AI Act, Regulation (EU) 2024/1689, has its own definition of an AI system. It leaves out software that only follows rules written by people. The Commission's guidelines help to read it, but they are not binding.
- **Rest of the world.** Some countries have an AI law, and others use older laws.

Dates and official texts are in [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This section describes the position on 23 December 2026. This is general information, not legal advice.

:::checklist
{"title":"Try it now","items":[["list-checks","Write down three tools that you used today"],["message-circle-question-mark","For each one, ask: rule or pattern?"],["users","Explain AI to a colleague in one sentence"]]}
:::

**Next in this series:** Chatbot, Assistant, Agent: What Is the Difference?

## Sources

- [OECD.AI, updated definition of an AI system, 29 November 2023](https://oecd.ai/en/wonk/ai-system-definition-update)
- [GOV.UK, AI Playbook for the UK Government, 10 February 2025](https://www.gov.uk/government/publications/ai-playbook-for-the-uk-government/artificial-intelligence-playbook-for-the-uk-government-html)
- [GOV.UK, AI Insights: Generative AI, updated 3 August 2026](https://www.gov.uk/government/publications/ai-insights/ai-insights-generative-ai-html)
- [NCSC, AI and cyber security: what you need to know, 13 February 2024](https://www.ncsc.gov.uk/sites/default/files/2026-07/AI-and-cyber-security-what-you-need-to-know_5.pdf)
- [ONS, artificial intelligence in UK businesses 2023 to 2026, 20 July 2026](https://www.ons.gov.uk/businessindustryandtrade/business/businessservices/articles/artificialintelligenceinukbusinesses/2023to2026)
- [European Commission, EU AI Act, recital 12](https://ai-act-service-desk.ec.europa.eu/en/ai-act/recital-12)
- [European Commission, guidelines on the definition of an AI system, 29 July 2025](https://ai-act-service-desk.ec.europa.eu/sites/default/files/2025-08/commission_guidelines_on_the_definition_of_an_artificial_intelligence_system_established_by_regulation_eu_20241689_ai_actenglish_nf2skcqfrtjdfggjavcodopcwz4_112455.PDF)
