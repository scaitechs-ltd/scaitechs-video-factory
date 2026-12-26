---
title: Why the UK's Cyber Experts Say You May Never Fully Fix Prompt Injection
lead: SQL injection has a well-known cure. In December 2025, the UK's National Cyber Security Centre warned that the same comfort may never exist for AI. This article explains the reason in plain English, and shows how to limit the damage when the model is fooled.
theme: other
updated: 24 December 2026
photo: network
---
## What Happened, With Dates

The National Cyber Security Centre (NCSC) is the UK's official cyber security body. On 8 December 2025 it published a technical blog post about **prompt injection**. This is an attack in which text that an AI model reads works as an order, against the wish of the owner.

SQL injection can be prevented by good code. For prompt injection, the post sees a real possibility that no such complete cure will arrive. A news release followed on 10 December 2025.

The NCSC is not alone. On 22 December 2025, OpenAI, a vendor of AI models, wrote that the problem is unlikely ever to be fully solved. OWASP, a non-profit security community, puts prompt injection first in its 2025 list of risks for applications built on language models.

## Why the SQL Cure Does Not Work Here

SQL injection happens when a value typed into a form becomes part of a database command. The cure is well known: a **parameterised query**. The command travels in one place and the value in another. The database then treats the value as data, never as a command.

A language model has no such second place. Your rules, the user's question and the document all arrive as one stream of text. The model then predicts the next piece of text.

:::fig columns
{"title":"Two Injections, Two Different Problems","alt":"Two columns. SQL injection: the database can keep command and value apart, parameterised queries stop the attack where they are used, and the fix is in the code. Prompt injection: the model reads rules and data as one text, filters and markers only lower the chance, and some risk stays with today's models.","cols":[{"title":"SQL injection","icon":"database","color":"green","fit":"A bug with a cure","points":[["y","Command and value kept apart"],["y","Parameterised queries stop it"],["y","The fix is in the code"]]},{"title":"Prompt injection","icon":"message-circle","color":"coral","fit":"A risk to manage","points":[["n","Rules and data are one text"],["q","Filters lower the chance"],["n","Some risk stays today"]]}]}
:::

## Think of a Helper Who Can Be Fooled

The NCSC prefers an older idea from security: the **confused deputy**. A deputy is a helper with more rights than the person who asks. If a stranger can persuade the helper, the stranger borrows those rights.

:::fig chain
{"title":"How a Stranger Borrows Your Rights","alt":"Four boxes in a row. A stranger writes a text and has no rights in your system. The AI model reads the text and may be confused. A tool with strong rights receives the request from the model. Your data is read or changed. The third box is highlighted, because the rights of the tool decide how large the damage can be.","items":[["user","Stranger","Writes a text, has no rights"],["message-circle","AI model","Reads it, may be confused"],["key","Tool","Acts with your rights"],["database","Data","Read or changed"]],"key":2,"good":"Weak tool: a wrong summary","bad":"Strong tool: a changed database"}
:::

This changes the question in a design meeting. Do not ask only "How do we stop bad text?" Ask "What is the worst thing that can happen if the model believes it?"

## What Is Known and What Is Not

**Known.** The weakness comes from how today's models work. It is not a bug of one product. The NCSC lists research that lowers the risk, such as training models to put the owner's instructions first.

**Not known.** Nobody has shown that a full cure is impossible for all time. The NCSC chose careful words: "may never", not "impossible". OWASP also says that it is unclear whether a perfect protection exists. The NCSC fears a wave of breaches like the one that SQL injection caused, but this is a warning, not a measured number.

## Why It Matters for IT People

Your systems hold much text from outside: ticket descriptions, supplier documents, survey comments, log lines. When a model reads that text **and** can use a tool, your old text fields become a possible way in for an attacker.

:::case
{"title":"The Work Order Helper With Too Many Keys","what":"A team connected an AI helper to its work order system. It read requests from an open web form. It used an administrator account, because that was quicker to set up.","why":"In a security test, a sentence in one request made the helper close other people's orders. The team had only blocked a list of bad phrases, and the sentence was not on the list.","fix":"The helper got its own account. It can read one request and suggest a priority from a fixed list. A person accepts the suggestion. The same test then produced only a wrong suggestion."}
:::

## A Good Way: Put the Limits Outside the Model

The NCSC gives four groups of advice. The points about protecting logs and planning the stop are our own.

:::fig quad
{"title":"Four Groups of Advice From the NCSC","alt":"Four groups. Awareness: developers and risk owners know that some risk stays. Design: normal code, not the model, limits what the system can do. Harder: mark outside text clearly and separate it from the rules. Monitor: keep logs, and look at failed tool calls.","items":[["graduation-cap","Awareness","Risk owners know that some risk stays","blue"],["lock","Design","Normal code limits the actions","teal"],["shield","Make it harder","Mark and separate outside text","purple"],["eye","Monitor","Log inputs, outputs and tool calls","green"]]}
:::

- **Lower the rights with the reader.** When a model reads text from a stranger, give it no more rights than that stranger would have.
- **Use normal code for the limits.** A fixed list, a read-only account or a maximum amount does not change its mind. A sentence in the prompt can.
- **Do not trust a list of bad phrases.** The same order can be written in endless ways.
- **Watch failed calls.** A tool call that fails again and again can be the first sign of somebody testing the door.
- **Protect the logs too.** They can hold personal data, so decide who may read them and when they are deleted.
- **Plan the stop.** Decide now who can switch the tool off, who keeps the logs and who tells the security contact.
- **Doubt big promises.** The NCSC advises caution with a product that says it "stops" prompt injection. Ask how it lowers the risk, and what is left.

:::warn
**Sometimes the right answer is no AI.** If your system cannot accept the risk that stays, the NCSC says that a language model may be the wrong choice for that job.
:::

In August 2026 the NCSC added advice on AI agents, which are tools that act in several steps. Each agent gets its own identity and only the rights for its task. A necessary approval is enforced by technology, not only requested in a prompt.

## Three Small Steps

:::checklist
{"title":"This week","items":[["list-checks","List each AI feature that reads text from outside"],["key","Write next to it what it can change or send"],["user-cog","Pick the strongest one and remove one right, or add an approval"]]}
:::

## What the Law Says: UK, EU, World

- **United Kingdom.** There is no general AI Act. The government's Code of Practice for the Cyber Security of AI, of 31 January 2025, is **voluntary**. It names indirect prompt injection as a risk, and asks for limited permissions, testing and logs. If personal data is involved, the security duties of the UK GDPR apply.
- **European Union.** Article 15 of the AI Act asks for suitable cyber security in high-risk systems. After a change in force since 27 July 2026, the duties for the high-risk uses listed in Annex III start on 2 December 2027, and those for AI inside regulated products on 2 August 2028. An ordinary text assistant is normally not in this group, but the use decides.
- **Rest of the world.** Laws differ. The European standard ETSI EN 304 223, announced on 14 January 2026, also covers this risk, and teams anywhere can read it.

More dates are in the guide [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This is general information, not legal advice.

## Sources

We read these pages in December 2026.

- [NCSC, Prompt injection is not SQL injection, 8 December 2025](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection)
- [NCSC, news release on the same warning, 10 December 2025](https://www.ncsc.gov.uk/sites/default/files/pdfs/news/mistaking-ai-vulnerability-could-lead-to-large-scale-breaches.pdf)
- [NCSC, Managing the cyber risk of agentic AI, 20 August 2026](https://www.ncsc.gov.uk/blogs/managing-the-cyber-risk-of-agentic-AI)
- [GOV.UK, Code of Practice for the Cyber Security of AI, 31 January 2025](https://gov.uk/government/publications/ai-cyber-security-code-of-practice/code-of-practice-for-the-cyber-security-of-ai)
- [ETSI, press release on EN 304 223, 14 January 2026](https://www.etsi.org/newsroom/press-releases/2627-etsi-releases-world-leading-standard-for-securing-ai)
- [European Commission, AI Act Service Desk, Article 15](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-15)
- [CMS (a law firm), the new AI Act dates, 2026](https://cms.law/en/gbr/publication/the-eu-s-digital-omnibus-streamlined-ai-act-compliance-rules-are-now-in-force)
- [OWASP, LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [OpenAI (a vendor), on protecting its Atlas browser, 22 December 2025](https://openai.com/index/hardening-atlas-against-prompt-injection)
