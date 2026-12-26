---
title: UK First: What IT Teams Can and Cannot Do With AI Today
lead: Your team wants to use AI for code, tickets and reports, and somebody asks, "Are we allowed?" In the UK the answer depends on the task, the data and the person affected. This article sorts common IT tasks into three groups: usually possible, check first, and stop.
theme: other
updated: 24 December 2026
photo: plant
---
## There Is No Single AI Law to Look Up

The UK has no general AI Act. A committee of Parliament asked for an AI bill in 2026, and by December the government had not committed to one. General laws still apply when a team uses it: data protection, equality, computer misuse, copyright and contract.

This is good news and bad news. We found no general UK ban on AI for everyday IT work. That is not a permission. There is also no official list that says "this tool is allowed".

So start with three questions. What goes **into** the tool? What does the tool **do** with the result? **Who** could be harmed if it is wrong?

:::fig columns
{"title":"Three Groups of IT Tasks","alt":"Three columns. Usually possible, if your employer and client agree: explain a public error message, draft a script with invented data, improve the text of a user guide. Check first: summarise real tickets, connect AI to a database, score or rank people. Stop: test or enter systems without permission, identify people in data that was made anonymous, let AI alone refuse people without the legal safeguards.","cols":[{"title":"Usually possible","icon":"circle-check","color":"green","fit":"If employer and client agree","points":[["y","Explain a public error message"],["y","Draft a script with invented data"],["y","Improve the text of a user guide"]]},{"title":"Check first","icon":"message-circle-question-mark","color":"yellow","fit":"Data, access or people involved","points":[["q","Summarise real tickets"],["q","Connect AI to a database"],["q","Score or rank people"]]},{"title":"Stop","icon":"octagon-alert","color":"red","fit":"A law draws a hard line","points":[["n","Enter systems without permission"],["n","Re-identify people in protected data"],["n","AI alone refuses people, no safeguards"]]}],"note":"A simple guide for a first discussion, not a legal test."}
:::

## What Is Usually Possible

Work with public or invented content usually brings fewer legal questions, but the terms of the tool still count. You can ask for an explanation of a public error message, a first draft of a SQL query for an invented table, or a clearer sentence for a manual.

Two limits stay. Your employer or client can still say no, and that decision comes first. And a person must be able to check the result before anybody uses it.

If nobody has given you a rule, ask. There are [five messages to copy](/insights-ai-ask-permission) for that.

## What Needs a Check First

Here are five invented examples from one IT team. Each uses AI, but the risk is very different.

:::fig matrix
{"title":"Five Requests, Five Different Answers","alt":"A table with five invented requests. Explain a public error code: low risk, check the answer. Suggest code inside a company repository: check who owns the code and the terms of the tool. Summarise user tickets: personal data, ask the data protection lead. Rank job applicants: a decision about people, ask legal and HR before building. An agent that can change records: access risk, limit its rights and keep a log.","heads":["What makes it sensitive","First step"],"rows":[{"icon":"search","label":"Public error code","color":"green","cells":["Very little","Check the answer"]},{"icon":"code","label":"Company code","color":"blue","cells":["Ownership and secrets","Read the contract and tool terms"]},{"icon":"message-circle","label":"User tickets","color":"yellow","cells":["Personal data","Ask the data protection lead"]},{"icon":"users","label":"Ranking applicants","color":"coral","cells":["A decision about people","Ask legal and HR before you build"]},{"icon":"cpu","label":"Agent that edits records","color":"purple","cells":["Access and errors","Limit its rights, keep a log"]}],"note":"Invented examples."}
:::

### Personal Data

**Personal data** is information about a person who can be identified. The UK regulator for it has a new name. On 30 September 2026 the Information Commission took over from the Information Commissioner's Office (ICO). Its guidance is still on the ICO website, so this article says ICO.

In this article, the **data protection lead** is the person who answers for this subject in your organisation. In a small company, this may be a director or an outside adviser.

UK GDPR requires a written risk check, called a **data protection impact assessment** (DPIA), when a use of personal data is likely to be high risk for people. The ICO's list of examples includes new technology such as AI, if it is combined with another risk factor.

Do not decide alone that you can skip the check: ask the data protection lead. The ICO calls a DPIA good practice even when the risk looks lower. Its AI advice of November 2022, an older text, expects one in most cases where AI uses personal data.

Buying the tool does not move the responsibility to the supplier. The same advice says so.

More detail is in [Personal Data in Prompts, Logs and Test Systems](/insights-ai-rules-uk-personal-data-prompts-logs-tests).

### Decisions About People

New UK rules on automated decisions have been in force since 5 February 2026. They are Articles 22A to 22D of the UK GDPR, added by section 80 of the Data (Use and Access) Act 2025. The ICO published its final guidance on 9 December 2026.

The rules cover important decisions made with no meaningful human part, for example in recruitment or credit. An IT team cannot simply switch such decisions on. The organisation needs a lawful reason under data protection law, and it needs safeguards: tell people, let them give their view, offer a human review, and let them challenge the result.

IT teams should look for hidden cases. Law firm Lewis Silkin reports the regulator's concern: many organisations may use such decisions without knowing it, for example to score, rank or prioritise people.

### Tools That Can Act

An **agent** is an AI tool that can do things, such as send an email or change a record. Its access rights matter more than its writing style.

The National Cyber Security Centre (NCSC) explained one reason in December 2025. Text that the tool reads can hide instructions. This is called **prompt injection**, and the NCSC says that it may never be fully solved.

:::fig change
{"title":"Give an Agent Fewer Rights, Not More Trust","alt":"A comparison for an invented support agent. Risky design: it uses an administrator account, it reads outside emails and can also change data, a line in the prompt tells it to behave, and there is no record of its actions. Safer design: it has its own limited account, reading outside emails is separated from changing data, fixed controls outside the AI block actions, and inputs and actions are logged.","left":"Risky design","right":"Safer design","rows":[["key","Administrator account","lock","Own account, few rights"],["mail","Reads outside mail and edits data","layers-2","Reading and editing are separate"],["message-circle","\"Please behave\" in the prompt","shield-check","Fixed controls outside the AI"],["circle-x","No record of actions","clipboard-list","Inputs and actions are logged"]],"note":"Invented design, based on NCSC advice of 8 December 2025."}
:::

If the system cannot accept the risk that remains, the NCSC suggests that this kind of AI may be the wrong choice.

## Where the Law Draws a Hard Line

These points are not about company policy. They come from general laws, not from an AI act.

- **Access without permission.** The Computer Misuse Act 1990 makes unauthorised access to computer material an offence. An AI tool that finds a weak password does not give you permission to use it.
- **Finding out who is behind protected data.** Under section 171 of the Data Protection Act 2018, it can be an offence to re-identify people in de-identified data without the consent of the organisation responsible for it. There are defences only for the cases that the law lists. Security testing has its own strict conditions, so take advice before you start, not after.
- **Automated decisions with very sensitive data.** Health data is one example. Article 22B of the UK GDPR restricts important decisions made only by a system. The few exceptions, such as explicit consent, have conditions of their own. The law firm Lewis Silkin notes that consent is hard to rely on at work.
- **Discrimination.** In England, Wales and Scotland, the Equality Act 2010 can also apply when software helped to produce a discriminatory result. Northern Ireland has its own equality laws.

:::warn
**"The AI did it" is not a safe defence to plan on.** An organisation chooses the tool, the data and the use. If a task comes near one of these lines, stop and ask a qualified adviser.
:::

## One Good Example and One Bad One

:::case
{"title":"The Helpful Priority Score","what":"A service desk added an AI score that moved some users to the end of the queue. The score used old tickets with notes about sick leave.","why":"The team saw it as a small technical change. Nobody asked what the score used, or who could be treated unfairly.","fix":"They switched it off, called the data protection lead, and sorted tickets by business impact in place of the person."}
:::

**A good one, also invented.** Another team wanted AI help with slow reports. The manager and the client agreed first. The team copied the table structure, changed the names, and used no real rows. A developer tested each suggestion on a test database. The manager wrote down the tool, the purpose and the person who checks.

## In Force, Coming, or Only Proposed

:::fig steps
{"title":"UK Rules for AI and IT: Where They Stand","alt":"Four steps in time. Already in force: data protection, equality and computer misuse laws. 5 February 2026: new rules on automated decisions in force. 9 December 2026: final ICO guidance on automated decisions. Spring 2027, planned: consultation on an ICO code of practice for AI and automated decisions. The last step is highlighted because it is only planned.","items":[["scale","In force: data, equality, misuse laws"],["calendar-check","5 Feb 2026: automated decision rules"],["book-open","9 Dec 2026: final ICO guidance"],["hourglass","Spring 2027: consultation on a code"]],"hot":3,"hotlabel":"Planned, not in force","cols":4}
:::

The planned code is called **statutory**, because a law tells the ICO to write it. The dates come from Lewis Silkin, not from an official page that we read: consultation in spring 2027, final code in the first half of 2028. Plans like this can move.

Some ICO pages are also under review because of the Data (Use and Access) Act 2025. Look for the date and the notice at the top of each page.

## The EU and the Rest of the World

**European Union.** The EU has its own AI Act, in force since August 2024. It works in stages: many rules apply now, and the main high-risk rules follow on 2 December 2027 and 2 August 2028. It can also reach a company outside the EU, for example when the result of its AI system is used there. Check this early if your project has users in the EU.

**Rest of the world.** Some countries have a general AI law, others have rules for single uses. A server or a user in another country can add more rules.

The guide [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world) has the dates and the official texts. This article describes what we read on 23 December 2026. This is general information, not legal advice.

:::checklist
{"title":"Five questions for your next team meeting","items":[["list-checks","Which AI tools do we already use?"],["user","Does personal data go into any of them?"],["users","Does any tool score or rank people?"],["key","What can each tool open or change?"],["user-cog","Who checks the result, by name?"]]}
:::

Write the answers on one page. It can become the start of a [one-page AI policy](/insights-ai-policy-one-page).

## Sources

- [UK legislation, Data (Use and Access) Act 2025, section 80, automated decisions](https://www.legislation.gov.uk/ukpga/2025/18/section/80)
- [UK legislation, SI 2026/82, regulation 2, in force on 5 February 2026](https://www.legislation.gov.uk/uksi/2026/82/regulation/2/made)
- [UK legislation, Data Protection Act 2018, section 171](https://www.legislation.gov.uk/ukpga/2018/12/section/171)
- [ICO, Automated decision-making, including profiling, final guidance, 9 December 2026](https://cy.ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/automated-decision-making/)
- [ICO, Examples of processing likely to result in high risk, no date shown](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/data-protection-impact-assessments-dpias/examples-of-processing-likely-to-result-in-high-risk)
- [ICO, How to use AI and personal data appropriately and lawfully, 8 November 2022](https://ico.org.uk/media2/migrated/4022261/how-to-use-ai-and-personal-data.pdf)
- [ICO, Pseudonymisation, with section 171 of the Data Protection Act 2018, under review](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-sharing/anonymisation/pseudonymisation/)
- [ICO, One year on from the Data (Use and Access) Act, 23 June 2026](https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/06/one-year-on-marking-the-12-month-commencement-of-the-data-use-and-access-act/)
- [ICO, Fairness, bias and discrimination in AI, with the Equality Act 2010, no date shown](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/guidance-on-ai-and-data-protection/how-do-we-ensure-fairness-in-ai/what-about-fairness-bias-and-discrimination/)
- [UK Parliament, Joint Committee on Human Rights, letter to the AI minister, 10 December 2026](https://committees.parliament.uk/publications/56331/standard/pdf)
- [Burges Salmon, the UK government's answer on an AI bill, 23 November 2026](https://www.burges-salmon.com/articles/102oane/uk-ai-specific-legislation-government-responds-to-human-rights-committee-report)
- [European Commission, AI Act and its timeline, updated 27 November 2026](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)
- [European Commission, AI Act, Article 2 on scope](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-2)
- [NCSC, Prompt injection is not SQL injection, 8 December 2025](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection)
- [UK legislation, Computer Misuse Act 1990](https://www.legislation.gov.uk/ukpga/1990/18/contents)
- [UK legislation, Equality Act 2010, section 217, where the Act applies](https://www.legislation.gov.uk/ukpga/2010/15/section/217)
- [Lewis Silkin, the ICO's final guidance on automated decisions, 17 December 2026](https://www.lewissilkin.com/insights/2026/12/17/automated-decision-making-under-the-uk-gdpr-icos-final-guidance-102of3y)
- [ITPro, ICO guidance on automated decision-making, 10 December 2026](https://www.itpro.com/cybersecurity/data-protection/ico-issues-guidance-on-automated-decision-making-tech-amid-mounting-data-protection-concerns)
- [GOV.UK, Information Commission succeeds the ICO, 30 September 2026](https://www.gov.uk/government/news/information-commission-succeeds-the-ico-as-uks-data-protection-regulator)
