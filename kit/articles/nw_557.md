---
title: Open or Closed AI Tool: Why a UK Tribunal Cared
lead: A legal adviser had put client emails and official letters into ChatGPT. A UK tribunal then wrote a few lines about open and closed AI tools that lawyers still discuss. This article explains what the judges said, what they did not decide, and how an IT team can check its own tools.
theme: other
updated: 24 December 2026
photo: fiber
---
## What Happened, With Dates

The Upper Tribunal (Immigration and Asylum Chamber) is a UK tribunal for appeals and reviews in immigration cases. It held hearings on 15 October and 5 November 2025 about legal representatives who had sent it wrong case references. The decision is dated 17 November 2025 and was published on 19 February 2026. Its reference is [2026] UKUT 81 (IAC).

The main subject was false or wrong references, a known risk with AI. In one of the two matters, the tribunal also learned that a representative had put client emails and official letters into ChatGPT.

That gave the judges a reason to write about a second risk: **where the text goes**.

:::fig steps
{"title":"From the Hearing to the Regulator","alt":"Four steps. October and November 2025: two hearings about wrong case references. 17 November 2025: the date of the decision. 19 February 2026: the decision is published. 17 August 2026: the Solicitors Regulation Authority repeats the point in a warning notice. The third step is highlighted, because the public could read the decision from that day.","items":[["users","Oct and Nov 2025: hearings"],["scale","17 Nov 2025: decision"],["book-open","19 Feb 2026: published"],["bell","17 Aug 2026: warning to solicitors"]],"hot":2,"hotlabel":"Open to all","cols":4}
:::

## What the Judges Said About Tools

Paragraphs 21 and 60 describe the risk of an open tool. Paragraph 21 also compares it with a closed one.

:::fig columns
{"title":"Two Kinds of Tool in the Decision","alt":"Two columns with the view of the tribunal. Open tool, with ChatGPT as the example: confidential documents are treated as placed in the public domain, client confidentiality is broken and legal privilege is lost. Closed tool, with Microsoft Copilot as the example: it does not place the information in the public domain and can be used for tasks such as summaries without these risks.","cols":[{"title":"Open tool","icon":"message-circle","color":"coral","fit":"Example in the decision: ChatGPT","points":[["n","Treated as made public"],["n","Breaks client confidentiality"],["n","Legal privilege is lost"]]},{"title":"Closed tool","icon":"lock","color":"green","fit":"Example: Microsoft Copilot","points":[["y","Not placed in public"],["y","Can be used for summaries"],["y","Without these risks"]]}],"note":"The view of the tribunal, in short form. Not our test, and not a permission."}
:::

**Legal privilege** is a special protection for talks between a client and a lawyer. In general, the other side in a case cannot demand to see them.

Paragraph 60 adds that such an upload might need to go to the lawyer's own regulator, and should in any case be referred to the Information Commissioner's Office. The Information Commission took over from it on 30 September 2026. These lines are about legal representatives and client documents. They are not a reporting rule for every company.

## What Is Known and What Is Not

**Known.** The words are in an official, published decision. The Solicitors Regulation Authority (SRA), which regulates solicitors in England and Wales, used them in its warning notice of 17 August 2026.

**Not decided.** The law firm Osborne Clarke notes that nobody had asked the tribunal to rule on lost privilege. It reads these lines as a comment, not a ruling on that point. Such decisions do not bind the High Court, but are often followed.

**Debated.** Is typing into a tool the same as publishing? Osborne Clarke describes a strict view and a softer one. In a speech on 22 April 2026, the head of the Chancery Division of the High Court said there may be more to say about what really happens to the data. But he also said that nobody can assume that it stays confidential.

**A question of words.** The decision says "open source" for the open tool. In IT, **open source** means that everybody can read the program code. The law firm Norton Rose Fulbright points out that ChatGPT is not open source, and that the judges probably meant a **public** tool.

:::tip
**Do not mix the two meanings.** An open source model that runs on your own server can keep data inside. A well-known product whose code is not public can send it outside. The question is where the text goes, not who can read the code.
:::

## Why It Matters for IT People

The decision is about legal advisers, not service desks. But IT people also hold secrets of others: tickets, logs, contracts, database rows.

IT is often asked, "Is this tool closed?" A brand name cannot answer that. The same brand can have a personal and a company version, with different terms:

- **OpenAI**, on a page dated 13 March 2026, says that it may train its models on content from personal ChatGPT accounts, unless the user opts out. It says that content from its business services is not used by default.
- **Microsoft**, on a page dated 9 December 2026, says that prompts and company data in Microsoft Copilot do not train the base models. It also says that prompts and answers are stored, and that a web search sends a query to Bing.

These are vendor statements, and they can change.

:::warn
**"Closed" is not "without risk".** The SRA warns that both free and paid tools may lack the right protection. A company tool can still keep text, or send a part of it to another service.
:::

## A Good Way: Ask Five Questions, Not One

The SRA lists conditions for client information, such as a secure environment, no access by strangers, no training without clear permission, and no storage for longer than needed. We turned the idea into five questions for an IT team. The last one is ours.

:::fig matrix
{"title":"Five Questions Before You Call a Tool Closed","alt":"A table with five questions and where to look for the answer. Where is the text processed? Look in the contract and the data location page; take care if no region is named. Who can read it? Look at user rights and support access; take care if everybody sees all files. Does it train a model? Look in the terms for your exact plan; take care if you must opt out yourself. How long is it kept? Look at the retention settings; take care if nobody knows the period. What leaves the tool? Look at web search, plug-ins and agents; take care if they are on by default.","heads":["Where to look","Take care if"],"rows":[{"icon":"map-pin","label":"Where is the text processed?","color":"blue","cells":["Contract and data location page","No region is named"]},{"icon":"eye","label":"Who can read it?","color":"purple","cells":["User rights and support access","Everybody sees all files"]},{"icon":"graduation-cap","label":"Does it train a model?","color":"coral","cells":["Terms of your exact plan","You must opt out yourself"]},{"icon":"archive","label":"How long is it kept?","color":"yellow","cells":["Retention settings","Nobody knows the period"]},{"icon":"upload","label":"What leaves the tool?","color":"teal","cells":["Web search, plug-ins, agents","They are on by default"]}]}
:::

Write the answers down with the plan name and the date. Good answers are not a permission. Your contracts, your client and your company rules still decide what may go into the tool.

:::case
{"title":"The Right Brand, the Wrong Account","what":"A support analyst summarised client tickets in an approved AI tool. At home he used the same brand, but with his personal account.","why":"The company rule named only the brand. It did not name the plan or the account, so he thought that he was following it.","fix":"The rule now says: company account only, on a managed device. The team lead showed how to see which account is active. The data protection lead checked the tickets that had left, and whether the client had to be told."}
:::

**A good one, also invented.** Another team wanted summaries of supplier contracts. It asked the five questions first. Web search was switched on, so an administrator switched it off for that group. The contracts were confidential, so the team also asked the suppliers, and they agreed in writing.

## Three Small Steps

:::checklist
{"title":"This week","items":[["user","Check which account you use in your AI tool"],["search","Find the page about training for your exact plan"],["file-text","Write the plan name into your team rule"]]}
:::

If your team has no rule yet, start with a [one-page AI policy](/insights-ai-policy-one-page). For the data itself, see [Ten Things Never to Paste into an Open AI Tool](/insights-ai-never-paste).

## What the Law Says: UK, EU, World

- **United Kingdom.** There is no general AI Act. Duties of confidentiality and contracts can apply to the text that you paste. For personal data, the UK GDPR applies too. The SRA notice is for solicitors and law firms.
- **European Union.** The EU GDPR covers personal data in a prompt. A UK decision does not decide a case there.
- **Rest of the world.** Osborne Clarke mentions a New York case in which talks with a public AI tool were not treated as confidential. It does not bind courts in England and Wales.

More dates are in the guide [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This is general information, not legal advice.

## Sources

We read these pages in December 2026.

- [Upper Tribunal, 2026 UKUT 81 (IAC), published 19 February 2026](https://tribunalsdecisions.service.gov.uk/utiac/2026-ukut-00081)
- [Solicitors Regulation Authority, warning notice on the misuse of AI, 17 August 2026](https://www.sra.org.uk/solicitors/guidance/misuse-ai/)
- [Courts and Tribunals Judiciary, speech to the City of London Law Society, 22 April 2026 (PDF)](https://www.judiciary.uk/wp-content/uploads/2026/04/CHC-CLLS-Speech-April-2026.pdf)
- [Osborne Clarke, AI tools and privilege in the UK, 12 March 2026](https://www.osborneclarke.com/insights/ai-tools-and-privilege-uk-what-are-risks)
- [Norton Rose Fulbright, the SRA warning notice, September 2026](https://www.nortonrosefulbright.com/en/inside-disputes/blog/202609-sra-publishes-warning-notice-on-misuse-of-ai)
- [OpenAI, how your data is used, 13 March 2026, vendor page](https://openai.com/policies/how-your-data-is-used-to-improve-model-performance/)
- [Microsoft, data, privacy and security for Copilot, 9 December 2026, vendor page](https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-privacy)
- [GOV.UK, Information Commission succeeds the ICO, 30 September 2026](https://www.gov.uk/government/news/information-commission-succeeds-the-ico-as-uks-data-protection-regulator)
