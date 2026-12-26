---
title: The EU Rules in Five Minutes
lead: You work in the EU, or your users do, and you want to use AI in an IT job. Two laws matter most. Here they are in plain English, with everyday IT examples, and a clear line between what is in force, what has a date, and what is only proposed.
theme: other
updated: 24 December 2026
photo: network
---
## Two Laws, Two Different Questions

The European Union (EU) makes laws for its member countries. Two of them meet your AI task most often.

- The **GDPR**, the General Data Protection Regulation, asks: what do you do with information about people?
- The **AI Act** asks: what is the AI system used for, and how much harm could it do to people?

A tool can be harmless for one law and a problem for the other.

:::fig matrix
{"title":"One Task, Two Questions","alt":"Three invented IT tasks and two questions. Explaining a public error message: no personal data, and minimal risk under the AI Act. Summarising support tickets with names: personal data, so the GDPR applies, and probably minimal risk under the AI Act. Sorting job applications: personal data, so the GDPR applies, and a listed high-risk use under the AI Act.","heads":["GDPR: about people?","AI Act: which risk?"],"rows":[{"icon":"terminal","label":"Public error message","color":"green","cells":["No personal data","Minimal"]},{"icon":"message-circle","label":"Tickets with names","color":"yellow","cells":["Yes, the GDPR applies","Probably minimal"]},{"icon":"users","label":"Job applications","color":"coral","cells":["Yes, the GDPR applies","Listed as high-risk"]}],"note":"Invented examples, our own reading. Not a legal classification."}
:::

## Law One: The GDPR Protects People

**Personal data** is any information about a living person who can be identified. A name is an easy example. The European Commission also lists email addresses and IP addresses, the numbers that identify a device on a network. A log file can be full of them.

Replacing "Anna" with "User 17" is not always enough. If somebody can still find out who User 17 is, the data stays personal.

Four GDPR ideas help with almost every prompt, the text that you give to an AI tool:

:::fig quad
{"title":"Four Ideas to Remember Before You Paste","alt":"Four ideas from the principles of the GDPR, in simple words. Purpose: use the data only for the reason it was collected. Less: use only what the task needs. Time: do not keep it longer than needed. Safe: protect it from the wrong eyes.","items":[["target","Purpose","Why was this data collected?","blue"],["filter","Less","Does the task need every column?","teal"],["hourglass","Time","When will the copy be deleted?","purple"],["lock","Safe","Who else could see it?","coral"]],"note":"Simplified selection from the GDPR principles."}
:::

These four ideas are not a permission. The GDPR also asks for a legal reason to use the data, and your company decides which tools you may use.

The GDPR is also strict when a computer decides alone about something serious, such as a loan. Article 22 of the GDPR names three cases in which this can be allowed: a contract needs it, a law allows it, or the person gives explicit consent. The person can normally ask for a human and challenge the result. For sensitive data, such as health, the limits are stricter.

## Law Two: The AI Act Looks at the Use

The AI Act sorts AI by risk. The same technology can land in different groups, because the use decides.

:::fig stack
{"title":"Four Groups in the AI Act","alt":"Four layers from the highest to the lowest risk. Banned: for example social scoring, or reading the emotions of staff at work in most cases. High risk: for example sorting CVs for a job. Transparency: for example a chatbot, which has to say that it is a machine. Minimal: for example a spam filter, with no special duties in the AI Act.","layers":[["octagon-alert","Banned: social scoring","red"],["triangle-alert","High risk: sorting CVs","coral"],["eye","Transparency: a chatbot","yellow"],["circle-check","Minimal: a spam filter","green"]],"out":["scale","The use decides","Not the name of the tool"]}
:::

The special rules for uses such as sorting CVs start later, as the dates below show. This is not a free period: the GDPR and other laws, for example on equal treatment, already apply.

What does this mean for a beginner in IT?

- **You help to run a chatbot.** People should learn from the start that they are talking to a machine, unless it is obvious. The provider of the system has this duty. That can be your own company, if it built the chatbot, or had it built, and runs it under its own name. You can check that the notice works.
- **You use AI to write code.** The Commission says that source code does not need the special AI mark that AI-made pictures, sound and many texts need. Your company's own rules still count.
- **You are new to AI.** The AI Act asks organisations that provide or use AI to support the AI knowledge of their staff. So asking for training is normal.

## In Force, Dated, or Only Proposed

In July 2026 the EU changed the AI Act and moved some dates. Older pages can be wrong.

:::fig columns
{"title":"Where the EU Rules Stand in December 2026","alt":"Three columns. In force: the GDPR; the AI Act bans, AI literacy and transparency rules. Fixed for later: high-risk uses such as hiring from 2 December 2027, and AI inside regulated products such as lifts from 2 August 2028. Only proposed: changes to the GDPR, on which Parliament and Council have not agreed.","cols":[{"title":"In force","icon":"circle-check","color":"green","fit":"Applies now","points":[["y","GDPR"],["y","AI Act: bans, literacy"],["y","AI Act: transparency"]]},{"title":"Fixed for later","icon":"calendar-check","color":"yellow","fit":"In the law, with a date","points":[["-","Hiring and other listed uses: 2 December 2027"],["-","AI in products such as lifts: 2 August 2028"]]},{"title":"Only proposed","icon":"message-circle-question-mark","color":"grey","fit":"Not a rule today","points":[["q","Changes to the GDPR"]]}]}
:::

The proposed GDPR changes come from a package of November 2025, called the **Digital Omnibus**. Its AI part became law in July 2026. The GDPR part is still a proposal. The Council, where the member states sit, agreed its position on 21 October 2026. Reports from that month say that the European Parliament still needed its own position before the talks. Today's GDPR applies until a change is in force.

The full calendar, with roles and duties, is in [The EU AI Act for IT Teams: Now, 2027 and 2028](/insights-ai-rules-eu-ai-act-it-teams).

## One Good Example and One Bad One

:::case
{"title":"Good: The Smaller File","what":"A junior analyst wanted AI to find patterns in 500 tickets.","why":"The export had 22 columns, with names, email addresses and IP addresses. The question needed only three columns.","fix":"He asked first which tool was approved. Then he kept category, date and priority, and checked that no name was left in them."}
:::

:::case
{"title":"Bad: The Silent Assistant","what":"A team put an AI chat on its support page and called it \"Sophie from IT\".","why":"The notice about AI was hidden on another page. Users thought that Sophie was a colleague, and told her private things.","fix":"The first line now says, \"I am an AI assistant.\" A button leads to a person."}
:::

## The Country Still Matters

National rules on work can add steps, for example a talk with staff representatives before a new tool starts. Italy also has its own AI law.

The EU rules can reach companies outside the EU too. The GDPR covers some of them, for example when they offer goods or services to people there.

The United Kingdom is separate. It has its own data protection law and no general AI Act. Start with [The UK Rules in Five Minutes](/insights-ai-made-simple-uk-rules-five-minutes). For single countries and the wider world, see the guide [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world).

We read the sources in December 2026, and rules change. This is general information, not legal advice. For a real case, ask a qualified person.

:::checklist
{"title":"Try it now","items":[["file-text","Open one log or ticket. Count the details that point to a person"],["filter","Which columns does your task really need?"],["eye","Open a chatbot at work. Does it say that it is a machine?"]]}
:::

**Next in this series:** The Rest of the World in Five Minutes

## Sources

- [EU GDPR, Regulation (EU) 2016/679, of 27 April 2016](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- [European Commission, data protection explained, no date shown](https://commission.europa.eu/law/law-topic/data-protection/data-protection-explained_en?prefLang=fr)
- [EU AI Act, Regulation (EU) 2024/1689, text as changed on 27 July 2026](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf)
- [European Commission, AI Act overview, updated 27 November 2026](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)
- [European Commission, questions on transparency under Article 50, updated 24 July 2026](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act)
- [European Parliament, the Digital Omnibus proposal, no date shown](https://www.europarl.europa.eu/legislative-train/theme-a-new-plan-for-europe-s-sustainable-prosperity-and-competitiveness/file-digital-package)
- [IAPP, association of privacy professionals, on the Council's position, 22 October 2026](https://iapp.org/news/a/eu-member-states-finalize-digital-omnibus-negotiating-stance)
- [Addleshaw Goddard, the Council agrees its position on the Digital Omnibus, 26 October 2026](https://www.addleshawgoddard.com/en/insights/insights-briefings/2026/data-protection/eu-digital-omnibus-european-council-adopts-its-position/)
