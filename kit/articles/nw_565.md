---
title: What Is a Prompt? Write Your First Good One
lead: A prompt is what you type to an AI tool. A vague prompt usually brings a vague answer. This article shows five simple parts of a good prompt, two IT examples with invented data, and a template that you can copy today.
theme: other
updated: 24 December 2026
photo: network
---
## A Prompt Is a Request, Not a Magic Formula

A **prompt** is the question or instruction that you give to an AI tool. Most prompts are text. Some tools also accept a picture or your voice.

Think of a new colleague on the first day. This person is quick and willing, but knows nothing about your team. "Fix the report" is not enough. You say which report, for whom, and what is wrong with it. An AI tool needs the same help.

You do not need special words or programming. You need to say clearly what you want.

## Five Parts Make a Good Prompt

Microsoft's help page for Copilot, updated in September 2026, names four parts: goal, context, source and expectations. Only the goal is always needed. A UK government communications guide from October 2025 gives a similar list, and adds the audience and the limits.

We put these ideas into five parts that are easy to remember.

:::fig hub
{"title":"The Five Parts of a Good Prompt","alt":"A prompt in the centre with five parts around it. Task: what you want. Context: who it is for and why. Material: the text or invented data to use. Format: the length, the style and the layout. Check: ask the tool to show what it is not sure about.","center":["message-circle","Your prompt"],"items":[["target","Task","What do you want?"],["users","Context","Who is it for, and why?"],["file-text","Material","What should it use?"],["list-checks","Format","How long, which layout?"],["message-circle-question-mark","Check","What is it not sure about?"]]}
:::

A small question needs only the task. Add the other parts when the first answer is too general.

## Example One: A Message to Users

Imagine that a reporting system will be closed on Saturday morning. All details here are invented.

:::fig change
{"title":"The Same Request, Before and After","alt":"A comparison of two prompts. The weak prompt says only: write an email about maintenance. The better prompt gives the task, a short notice; the reader, office staff who are not technical; the facts, reports closed on Saturday from 8 to 11; and the format, 80 words with a clear subject line.","left":"Weak prompt","right":"Better prompt","rows":[["circle-x","Write an email","target","Write a short notice to users"],["circle-x","No reader named","users","For office staff, not technical"],["circle-x","About maintenance","calendar","Reports closed Saturday, 8 to 11"],["circle-x","No length or style","list-checks","80 words, clear subject line"]],"note":"Invented example."}
:::

With the weak prompt, the tool must guess the day, the system and the reader. It may even invent a reason for the work. With the better prompt, there is much less to guess.

## Example Two: Help With a Query

**SQL** is a language for asking a database questions. Here is a prompt with an invented fruit shop:

```
Write a SQL query for SQL SERVER.
Table: fruit_orders. Columns: order_id, order_date, fruit, boxes.
I want the total number of boxes for each fruit in January 2026.
I am a beginner, so explain each line in one sentence.
Tell me what you assumed about the data.
```

It names the database product, because SQL is a little different in each one. It gives the column names, so the tool does not have to invent them. The last line is important: it brings hidden guesses into the open.

:::warn
**Use invented data only.** Never paste real names, passwords, tickets or client tables into an open tool. Real table and column names can be confidential too. Our list of [ten things never to paste](/insights-ai-never-paste) shows what to use in their place. If your employer or client has said no to AI, invented data does not change that.
:::

The UK's National Cyber Security Centre gave the same kind of advice in March 2023: keep sensitive information out of prompts to public tools, because the provider can see them.

## Copy This Template

Replace the words in square brackets. Delete a line that you do not need.

```
Task: [Explain / Write / Compare / Shorten] [what].
Context: I am a [role]. This is for [reader], because [reason].
Material: Use only this text: [paste invented or permitted text, no names, no secrets].
Format: [number] words, as [a list / a table / an email], in plain English.
Check: Tell me what you assumed and what you are not sure about.
If something is missing, ask me before you answer.
```

The "Check" line helps, but it proves nothing. The tool can be wrong about its own mistakes too.

## The First Answer Is a Draft

A good prompt is often the second or the third one. Microsoft's page tells users to expect a conversation, not one perfect question. It also says that the same prompt can give slightly different answers.

:::fig steps
{"title":"From First Prompt to Useful Answer","alt":"Four steps. Ask with the five parts. Read the answer slowly. Correct it with one clear follow-up, for example: shorter, and without technical words. Then check the facts in another source before you use them. The last step is highlighted, because it stays with you.","items":[["message-circle","Ask with the five parts"],["eye","Read the answer slowly"],["pencil","Correct one thing"],["shield-check","Check before you use it"]],"hot":3,"hotlabel":"This step is yours","cols":4}
:::

Short follow-ups work well: "Make it shorter." "Explain line three again." "Remove the technical words."

:::case
{"title":"The Report Nobody Could Read","what":"A support analyst asked an AI tool to \"explain this error\". The answer was long and full of technical words.","why":"The prompt did not say who would read the explanation.","fix":"She added one line: for a finance manager, four sentences, no technical words. Then she checked the facts in the product manual before she sent it."}
:::

## What the Law Says: UK, EU, World

- **United Kingdom.** UK GDPR and the Data Protection Act 2018, the main data protection laws, apply to personal data (information about a person) in a prompt. Your contract and confidentiality promises apply too.
- **European Union.** The EU has its own GDPR, and the AI Act applies beside it.
- **Rest of the world.** Many countries have their own data protection law, so check the country where you work.

Details and official texts are in our guide of 23 December 2026, [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This is general information, not legal advice.

:::checklist
{"title":"Try it now","items":[["shield-check","Open a tool that you are allowed to use"],["pencil","Fill in the template for the fruit shop query"],["repeat","Change one line and compare the two answers"]]}
:::

Next in this series: Why AI Gets Things Wrong, and How to Notice.

## Sources

- [Microsoft Support, Get started writing prompts in Microsoft Copilot, updated September 2026](https://support.microsoft.com/microsoft-365-copilot/get-started-writing-prompts-in-microsoft-365-copilot)
- [Government Communications, Getting the most out of using Assist, 14 October 2025](https://www.communications.gov.uk/publications/getting-the-most-out-of-using-assist)
- [NCSC, ChatGPT and large language models: what's the risk?, 14 March 2023](https://www.ncsc.gov.uk/blog-post/chatgpt-and-large-language-models-whats-the-risk)
- [OpenAI Help Center, Prompt engineering best practices for ChatGPT, no date shown](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt)
- [UK legislation, Data Protection Act 2018](https://www.legislation.gov.uk/ukpga/2018/12/contents)
- [EU GDPR, Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
