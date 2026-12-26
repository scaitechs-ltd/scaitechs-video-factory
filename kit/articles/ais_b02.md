---
title: 505,000 Staff: The NHS Copilot Rollout for IT People
lead: The NHS in England is giving an AI assistant to 505,000 people. Most of us will never run a project of that size, but the questions are the same for 50 users. This article shows what is known, what is not, and what an IT team can prepare before the first licence.
theme: other
updated: 24 December 2026
photo: plant
---
## What Happened, With Dates

In June 2026, NHS England announced that 505,000 clinicians and support staff would get access to Microsoft 365 Copilot. This is an AI assistant inside Word, Excel, Outlook and Teams. It can write a draft, summarise a meeting or search your documents.

The announcement is about office work: letters, rotas, minutes, board papers, HR, finance and purchasing. Each NHS trust (a local health organisation) gets licences according to its number of staff, typically about 2,000 to begin with.

:::fig steps
{"title":"From the Trial to the Rollout","alt":"Four dates in order. 21 October 2025: the government publishes the result of a trial with more than 30,000 workers in 90 NHS organisations. March 2026: date of the NHS template for a data protection assessment. June 2026: the rollout to 505,000 people is announced. October 2026: the date by which NHS England expected more than 500,000 staff to have it. The last step is highlighted, because we found no public confirmation in December 2026.","items":[["users","21 Oct 2025: result of the trial"],["shield-check","Mar 2026: privacy template"],["rocket","Jun 2026: rollout announced"],["calendar","Oct 2026: expected date"]],"hot":3,"hotlabel":"No public count found","cols":4}
:::

## Same Project, Two Sets of Dates

The customer and the vendor both described the plan. They give different milestones.

:::fig columns
{"title":"Two Descriptions of One Plan","alt":"Two columns. NHS England: access for 505,000 people, and more than 500,000 expected by October 2026. Microsoft, the vendor: access for 505,000 people, a 12-month onboarding plan, and 200,000 users within the first six months. Both give the same number of people. The milestones are different.","cols":[{"title":"NHS England","icon":"building-2","color":"blue","fit":"The customer","points":[["y","505,000 people"],["-","Over 500,000 by October 2026"]]},{"title":"Microsoft","icon":"package","color":"purple","fit":"The vendor","points":[["y","505,000 people"],["-","A 12-month plan"],["-","200,000 in the first six months"]]}]}
:::

Perhaps one text speaks about access and the other about real use. That is only our guess. We looked in December 2026 and found no public number of active users.

**The lesson for a small project:** "licence assigned", "person trained" and "person uses it" are three different numbers. Report all three.

## The 43 Minutes: Known and Not Known

The government's press release of October 2025 says that the assistant "could save" 43 minutes a day for each person on average. The June announcement repeats the number.

**Not known:** the release does not explain how the minutes were counted. It gives no method and no number of answers. The head of Microsoft UK, quoted in the same release, calls it a "reported" saving.

A technology website, Office Watch, wrote in September 2026 that the figure came from 86 case studies in which people estimated their own time. It repeats a magazine report about a freedom of information request. We have not seen the original answer. So this point is not confirmed, may be wrong and must be checked carefully.

The cost of the contract is not in the two announcements either.

## Why It Matters: Access Comes Before AI

Copilot answers with the information that the user is already allowed to open. NHS England's guidance says so, and it adds a warning: the tool may show people data that they should not see, if the access rights are wrong.

:::fig chain
{"title":"Where an Old Access Mistake Appears","alt":"Four boxes in a row. A person asks a question. Copilot searches everything that this person may open. The answer can include a file with wrong access rights. A person checks the answer before using it. The second box is highlighted: the access rights decide what the tool can find.","items":[["message-circle","Question","A person asks"],["search","Search","All that this person may open"],["file-text","Answer","It can include old files"],["user-cog","Check","A person decides"]],"key":1,"good":"Right access: a useful answer","bad":"Wrong access: a private file appears"}
:::

Before AI, a forgotten folder was hard to find. Now one normal question can bring it to the screen. The AI did not break the rule. It made an old mistake visible.

:::case
{"title":"The Folder From 2019","what":"In one company, a planner asked the assistant for \"all notes about the boiler contract\". The answer quoted a private staff review.","why":"A project folder had been open to everybody since 2019, and nobody had noticed.","fix":"The planner reported it the same day. IT closed the folder, checked the other open folders, and only then gave out more licences."}
:::

## A Good Way to Do It

The NHS published guidance and a template for a data protection impact assessment (DPIA). A DPIA is a document that asks: which personal data, which risk, which protection? You can copy the idea at any size.

:::fig quad
{"title":"Four Jobs Before the First Licence","alt":"Four jobs. Access: check who can open which folders and sites. Rule: write one page about allowed and forbidden uses. Assessment: write down the personal data, the risks and the protection. Training: show real tasks, and how to check an answer.","items":[["key","Access","Who can open what?","blue"],["file-text","Rule","One page: allowed, not allowed","teal"],["shield-check","Assessment","Data, risks, protection","purple"],["graduation-cap","Training","Real tasks and real checks","green"]]}
:::

- **Say what it is not for.** The NHS guidance excludes clinical decisions. In your team, it could be payments or changes to a live database.
- **Remember the records.** The guidance says that questions and answers are saved in the user's mailbox. Decide how long you keep them.
- **Keep the human check.** The guidance describes each answer as a draft. The user accepts it or refuses it.
- **Check again later.** It recommends regular audits of access, retention and use.

Microsoft says that NHS bodies can also build agents: small AI helpers that do several steps alone. Treat each agent like a new application, with an owner, its own limited rights and an end date.

## Three Small Steps

:::checklist
{"title":"This week","items":[["search","List the five shared folders that most people can open"],["user-cog","Name one owner for each of them"],["message-circle","Tell staff how to report a file that they should not see"]]}
:::

## What the Law Says: UK, EU, World

- **United Kingdom.** Data protection law covers the whole UK. There is no general AI Act. Article 35 of the UK GDPR asks for a DPIA when a high risk to people is likely. The NHS guidance recommends one when Copilot processes personal data. This rollout is for England; Scotland, Wales and Northern Ireland run their own health services.
- **European Union.** The EU GDPR has its own Article 35. Article 4 of the EU AI Act asks organisations to take measures to support the AI knowledge of staff.
- **Rest of the world.** Rules on health data differ by country.

More dates are in the guide [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This is general information, not legal advice.

## Sources

We read these pages in December 2026. The article uses only public pages and describes no project of ours.

- [NHS England, 500,000 NHS staff to get new AI tools, June 2026](https://www.england.nhs.uk/news/500000-nhs-staff-to-get-new-artificial-intelligence-tools-to-help-free-up-more-time-for-patients/)
- [Microsoft UK (the vendor), NHS England and Microsoft 365 Copilot, 7 June 2026](https://ukstories.microsoft.com/features/nhs-england-accelerates-ai-adoption-with-microsoft-365-copilot-to-improve-service-delivery-reduce-costs-and-create-more-time-for-care/)
- [GOV.UK, press release on the NHS trial, 21 October 2025](https://www.gov.uk/government/news/major-nhs-ai-trial-delivers-unprecedented-time-and-cost-savings)
- [NHS England, information governance guidance on Microsoft 365 Copilot, read in December 2026](https://digital.nhs.uk/data-and-information/information-governance/guidance/microsoft-365-copilot)
- [NHS England Digital, template for a Copilot DPIA, page edited 20 May 2026](https://digital.nhs.uk/data-and-information/information-governance/templates/microsoft-365-copilot-template-dpia)
- [Office Watch, article on the 43 minutes, 2 September 2026](https://office-watch.com/2026/copilot-43-minutes-a-day-nhs-claim/)
