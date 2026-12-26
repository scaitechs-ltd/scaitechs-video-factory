---
title: AI in Maximo and CAFM: The Basics
lead: Your maintenance system may already offer AI, or your supplier says that it will. What does that mean in daily work? This article explains what IBM and MRI Software publish about it, which questions to ask, and which data to clean before you switch anything on.
theme: other
updated: 24 December 2026
photo: factory
---
## First, Three Simple Words

A company with many buildings or machines must know what it owns and who repairs it. Two kinds of software help:

- **Maximo** is IBM's system for assets, such as pumps, lifts and vehicles. The current family is called Maximo Application Suite.
- **CAFM** means computer-aided facilities management: software for looking after buildings. MRI Evolution, from MRI Software, is one example.

Both keep **work orders**. A work order is the record of one repair job: what is broken, where, who fixed it and how.

These records are what the AI reads. That is why this article is half about AI and half about tidy data.

## What IBM Publishes About Maximo

We read IBM's pages in December 2026. They are the vendor's own description, and we did not test the features. The table explains five of them in simple words.

:::fig matrix
{"title":"Five AI Features That IBM Describes","alt":"Five features described by IBM. Problem code suggestion: proposes the type of fault for a work order; it needs past work orders with good codes. Field value suggestion: proposes what to put in a field; it needs fields that people filled in well. Similar work orders: finds jobs that look alike; it needs clear descriptions. Maximo Assistant: answers questions in normal language and, in version 9.2 with the Maximo MCP server, can also change some records; it needs correct records and correct access rights. Condition Insight: describes the state of an asset; it needs work orders, inspections and meter readings.","heads":["What it does","What it depends on"],"rows":[{"icon":"list-checks","label":"Problem code","color":"blue","cells":["Suggests the type of fault","Past jobs with good codes"]},{"icon":"pencil","label":"Field value","color":"sky","cells":["Suggests what to fill in","Fields filled in well before"]},{"icon":"search","label":"Similar work orders","color":"teal","cells":["Finds jobs that look alike","Clear descriptions"]},{"icon":"message-circle","label":"Maximo Assistant","color":"purple","cells":["Answers, and can change some records","Right data, right access"]},{"icon":"activity","label":"Condition Insight","color":"coral","cells":["Describes the state of an asset","Repairs, inspections, readings"]}],"note":"Left: IBM's description, simplified. Right: our explanation."}
:::

Three details matter for beginners:

- **AI can act, not only answer.** In August 2026, IBM wrote about Maximo Application Suite 9.2. With a request in normal language, a user can change the status of a work order, or create follow-up work orders and service requests. This uses a connection called the Maximo MCP server. The page does not say whether a person must confirm each change, so ask.
- **English only, in the documentation that we read.** IBM says this about Maximo AI Service, the service behind these features. It cannot process notes in Polish or Italian.
- **Versions differ.** That page still names version 9.1 of the service. For companies that run Maximo themselves, it lists the asset condition feature as a preview on test systems only. Ask IBM what applies to your version.

IBM also claims benefits such as less time to assign jobs. Its June 2026 announcement gives no figures for this, so treat it as a **vendor claim**.

## What MRI Software Publishes About MRI Evolution

The public pages that we read say less here. That is not a criticism. It only means that you need to ask more.

:::fig columns
{"title":"MRI Evolution: Published, and Still to Ask","alt":"Two columns. MRI publishes: the product page calls the software AI-powered and names predictive maintenance; the version 7 page of March 2026 presents an Agora Assistant that answers questions; in June 2026 MRI launched Agora Intelligence and Agora Orchestrator, with facilities management among the sectors of its platform. Ask MRI: which features are in our version, does the June launch cover MRI Evolution, which data does each feature read, and does a person approve each action.","cols":[{"title":"MRI publishes","icon":"book-open","color":"teal","fit":"Vendor claims, 2026","points":[["-","\"AI-powered\", predictive maintenance"],["-","Version 7: an Agora Assistant"],["-","June: Agora Intelligence and Orchestrator"]]},{"title":"Ask MRI","icon":"message-circle-question-mark","color":"yellow","fit":"Before you plan","points":[["q","What is in our version?"],["q","Does the June launch cover us?"],["q","Which data does it read?"],["q","Who approves each action?"]]}]}
:::

**Agora** is MRI's name for its AI platform. **Predictive maintenance** means estimating when a machine may fail, so that you can repair it before that.

The June 2026 announcement names facilities management as a sector of the platform. But its list of clients who can use the two new tools does not mention facilities management, and the text does not name MRI Evolution. We cannot confirm from it that these tools work with MRI Evolution today.

## Why Poor Data Gives Confident Wrong Answers

IBM's page on problem codes contains a useful warning. If the past data is incomplete or not varied enough, and the pass mark (the lowest score that is accepted) is set low, the accuracy score can be high while the suggestions are wrong.

Imagine 1,000 closed work orders. This example is invented.

:::fig bars
{"title":"What Can the AI Learn From 1,000 Jobs?","alt":"Three bars with invented figures for 1,000 closed work orders. 420 have the code Other. 180 have no code. Only 400 have a useful code, so the AI can learn the type of fault from fewer than half of the jobs.","items":[["Code is \"Other\"",420,"420",true],["No code at all",180,"180",true],["Useful code",400,"400"]],"why":"Fewer than half of the jobs teach the AI anything about the fault","note":"Illustrative figures."}
:::

An AI that learns from this list may suggest "Other" very often. It copies the habit of the past.

## What to Clean First

You do not have to clean everything. Start with what the AI reads and what people trust. This order is our own suggestion. Plan it with your system administrator: make a backup and try each change on a test system first. Do not delete old assets or codes that past jobs still use. Ask how to make them inactive.

:::fig steps
{"title":"Clean in This Order","alt":"Five steps. First, one record for each asset, with no duplicates. Second, every asset has the right location. Third, problem codes: a short list, and less use of Other. Fourth, closing notes that say what was done, not only done. Fifth, dates and status: finished jobs are closed. The third step is highlighted because code suggestions learn from it.","items":[["database","One record for each asset"],["map-pin","The right location"],["list-checks","A short list of problem codes"],["file-text","Notes that say what was done"],["calendar-check","Finished jobs are closed"]],"hot":2,"hotlabel":"Code suggestions learn from this","cols":5}
:::

:::warn
**Look for people in the notes.** Work orders can hold names, phone numbers, door codes or a sentence about somebody's health. Find out what is there, and ask your data protection contact, before any AI reads it.
:::

A competent person still decides about safety. No AI suggestion should open, close or delay a safety job alone. For dangerous work in Great Britain, see the official guidance on [permit to work systems](https://www.hse.gov.uk/humanfactors/topics/ptw.htm).

## One Good Example and One Bad One

:::case
{"title":"Good: Suggest, Then Decide","what":"A team wanted AI to suggest problem codes for new work orders.","why":"In a check of 100 old jobs, 45 had the code \"Other\". The suggestions would have copied that.","fix":"The team cut the list from 90 codes to 25 and corrected one year of jobs. Now the AI suggests a code, and the planner accepts or changes it."}
:::

:::case
{"title":"Bad: Switched On for Everybody","what":"Another team gave an assistant to all users on the first day.","why":"Half of the old pumps were still marked as active. The assistant counted them, and a manager planned the budget with that number.","fix":"They limited the assistant to five users, corrected the asset list, and compared its answers with a normal report."}
:::

## What the Law Says: UK, EU, World

- **United Kingdom.** There is no general AI Act. UK data protection law applies when work orders contain information about a person, such as a technician or a tenant. Take extra care if anybody wants to use them to judge a technician.
- **European Union.** The EU has its own GDPR and an AI Act that applies in stages. Check both if you have sites or users there.
- **Rest of the world.** Rules differ, and the country where the data is processed can matter.

Dates and official texts are in [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This is general information, not legal advice.

:::checklist
{"title":"Try it now","items":[["search","Open ten closed work orders. Can you see what was wrong?"],["list-checks","Count how often the code is \"Other\" or empty"],["message-circle-question-mark","Ask your supplier which AI features your version has"]]}
:::

**Next in this series:** AI in Reports and Power BI: The Basics

## Sources

The IBM and MRI pages were read in December 2026. They are the vendors' own descriptions.

- [IBM, Introducing Maximo Application Suite 9.2, 25 June 2026](https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2)
- [IBM, agentic workflows in Maximo Assistant, 12 August 2026](https://www.ibm.com/think/perspectives/working-smarter-agentic-workflows-maximo-assistant)
- [IBM Documentation, AI features in Maximo Manage, no date shown](https://www.ibm.com/docs/SSRHPA_cd/appsuite/admin/c_ctr_ai_integrattion_manage.html)
- [IBM Documentation, problem code recommendations, no date shown](https://www.ibm.com/docs/en/SSRHPA_cd/appsuite/admin/t_ai_config_prob_code.html)
- [MRI Software, MRI Evolution product page, changed in September 2026](https://www.mrisoftware.com/uk/products/evolution/)
- [MRI Software, MRI Evolution version 7, 31 March 2026](https://www.mrisoftware.com/ae/blog/mri-evolution-v7-your-key-to-a-connected-ecosystem/)
- [MRI Software, launch of Agora Intelligence and Agora Orchestrator, 25 June 2026](https://www.mrisoftware.com/news/mri-software-launches-agora-intelligence-and-agora-orchestrator-delivering-ai-powered-recommendations-and-workflow-execution-for-real-estate/)
- [HSE, permit to work systems (Great Britain)](https://www.hse.gov.uk/humanfactors/topics/ptw.htm)
