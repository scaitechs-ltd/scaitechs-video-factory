---
title: The UK Rules in Five Minutes
lead: You want to use AI at work in the UK, and you do not want to read a law book. Here are the main rules in plain English, with IT examples, the important dates, and a clear line between what is in force and what is only planned.
theme: other
updated: 24 December 2026
photo: plant
---
## There Is No Single AI Law

The UK has no general AI Act. In November 2026, the government answered a committee of Parliament that had asked for an AI bill. It did not promise one, and it did not exclude one. On 10 December the committee asked again.

Meanwhile, older laws already cover what people do with a computer, and they also count when AI helps.

:::fig hub
{"title":"Five Rules That Meet Your AI Task","alt":"An AI task in the centre with five rules around it. Personal data: UK GDPR and the Data Protection Act 2018. Decisions about people: new rules since 5 February 2026. Equal treatment: the Equality Act 2010 in Great Britain, and separate laws in Northern Ireland. Computer access: the Computer Misuse Act 1990. Your promises: contract and confidentiality.","center":["cpu","Your AI task"],"items":[["user","Personal data","UK GDPR, Data Protection Act"],["scale","Decisions","New rules since February 2026"],["users","Equal treatment","Equality Act 2010 and others"],["key","Computer access","Computer Misuse Act 1990"],["file-text","Your promises","Contract, confidentiality"]]}
:::

This is a short selection, not a full list. Copyright and employment law, for example, can matter too.

## Rule One: Take Care With Personal Data

**Personal data** is information about a person who can be identified. A name in a support ticket is personal data. So is a user name in a log, if it leads to a person.

In short, the law asks for a lawful reason, only the data that is needed, openness with people, and good security. The regulator is the Information Commission. It took over from the Information Commissioner's Office (ICO) on 30 September 2026, and its guidance is still on the ICO website.

Before AI uses such data, there is often a written risk check: the **data protection impact assessment**, or DPIA. The law requires it when a high risk to people is likely. The ICO's AI guidance, in a version of March 2023, expects that most uses of AI with personal data will need one. If yours does not, record the reason.

Buying a tool does not make this disappear. Responsibility depends on who really decides why and how the data is used.

:::tip
**The easiest way to lower this risk:** use invented data. "Customer A, 10 broken printers" is enough to learn a formula.
:::

## Rule Two: A Person Must Be Able to Step In

Some systems decide about people alone. A score refuses a loan, or a filter removes a job applicant. The UK changed the rules for this, and the new ones have applied in full since 5 February 2026. The ICO published its final guidance on 9 December 2026.

They cover decisions that have a legal or similarly significant effect on a person and are made without a real human part. Then the organisation needs a lawful reason for using the data, and four safeguards. The other data protection rules still apply, so the four alone are not a permission.

:::fig quad
{"title":"Four Safeguards for the Person","alt":"Four safeguards in Article 22C of the UK GDPR. Tell: the person learns about the decision. Listen: the person can give their view. Human: the person can ask for somebody to step in. Challenge: the person can contest the decision.","items":[["mail","Tell","The person learns about the decision","blue"],["message-circle","Listen","They can give their view","teal"],["user-cog","Human","They can ask for a person","purple"],["flag","Challenge","They can contest the result","coral"]],"note":"Simplified from Article 22C of the UK GDPR."}
:::

Clicking "Approve" without looking is not a real human part. For sensitive data, such as health, the limits are stricter. To build such a system, read [Automated Decisions: What the New UK Guidance Means for System Design](/insights-ai-rules-uk-automated-decisions-design).

## Rules Three, Four and Five in Short

- **Equal treatment.** The Equality Act 2010 protects people from discrimination, for example because of age, sex, race or disability, also when a system causes it. [Its main rules](https://www.legislation.gov.uk/ukpga/2010/15/section/217) cover England, Wales and Scotland. Northern Ireland has its own equality laws.
- **Computer access.** The Computer Misuse Act 1990 makes unauthorised access to computer material an offence. If an AI tool finds an open door in a system, that is not an invitation.
- **Your promises.** Your contract, and your company's agreement with a client, may forbid AI or ask for approval. "The law allows it" does not cancel a promise.

## In Force, Planned, or Open

Check which of the three you are reading about.

:::fig columns
{"title":"Where the UK Rules Stand in December 2026","alt":"Three columns. In force: data protection, equality and computer misuse laws; the new rules on automated decisions since 5 February 2026. Planned: a code of practice on AI and automated decisions, which the regulator has to prepare, with no date in the regulations. Open: a general AI bill, which the government has neither promised nor excluded.","cols":[{"title":"In force","icon":"circle-check","color":"green","fit":"Applies now","points":[["y","Data, equality, misuse laws"],["y","Automated decisions, 5 Feb 2026"]]},{"title":"Planned","icon":"hourglass","color":"yellow","fit":"Not a duty today","points":[["-","Code of practice, no date in law"]]},{"title":"Open","icon":"message-circle-question-mark","color":"grey","fit":"No decision","points":[["q","A general AI bill"]]}]}
:::

The **code of practice** will be practical guidance from the ICO on AI, personal data and automated decisions. Regulations in force since 12 May 2026 tell the ICO to prepare it. They set no deadline.

## One Good Example and One Bad One

:::case
{"title":"Good: One Question First","what":"A support analyst wanted AI to group 2,000 old tickets by subject.","why":"The tickets held names, phone numbers and a few notes about illness.","fix":"She asked her data protection contact first. They agreed on an approved tool, removed the names, phone numbers and health notes, and wrote down the reason."}
:::

:::case
{"title":"Bad: The Quiet Filter","what":"An IT team added an AI score to a form for internal jobs. People with a low score got an automatic refusal.","why":"The team called it a small technical change. Nobody told the applicants, and nobody could correct a mistake.","fix":"The filter was switched off. HR and the data protection contact joined the project, and a trained person now reads every application."}
:::

## Outside the UK

This article covers the UK only. The European Union has a separate GDPR and its own AI Act, with other dates. Many other countries have their own rules. If your users or clients are abroad, start with the guide [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world).

For more IT examples from the UK, read [What IT Teams Can and Cannot Do With AI Today](/insights-ai-rules-uk-it-teams-today).

We read the sources in December 2026, and rules change. This is general information, not legal advice. For a real case, ask a qualified person.

:::checklist
{"title":"Try it now","items":[["user","Think of one AI task. Is there personal data in it?"],["scale","Does the result decide something about a person?"],["message-circle","Yes or not sure? Ask your data protection contact first"]]}
:::

**Next in this series:** The EU Rules in Five Minutes

## Sources

- [UK legislation, Data (Use and Access) Act 2025, section 80, in full force since 5 February 2026](https://www.legislation.gov.uk/ukpga/2025/18/section/80)
- [UK legislation, SI 2026/425, code of practice on AI and automated decisions, in force since 12 May 2026](https://www.legislation.gov.uk/uksi/2026/425/made)
- [UK legislation, Computer Misuse Act 1990](https://www.legislation.gov.uk/ukpga/1990/18/contents)
- [ICO, automated decision-making, including profiling, final guidance, 9 December 2026](https://cy.ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/automated-decision-making/)
- [ICO, accountability and governance in AI, version of 15 March 2023](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/guidance-on-ai-and-data-protection/what-are-the-accountability-and-governance-implications-of-ai/)
- [ICO, fairness, bias and discrimination in AI, no date shown](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/guidance-on-ai-and-data-protection/how-do-we-ensure-fairness-in-ai/what-about-fairness-bias-and-discrimination/)
- [UK Parliament, the government's response on human rights and AI, 20 November 2026](https://publications.parliament.uk/pa/jt5902/jtselect/jtrights/844/report.html)
- [UK Parliament, Joint Committee on Human Rights, letter to the AI minister, 10 December 2026](https://committees.parliament.uk/publications/56331/standard/pdf)
- [GOV.UK, Information Commission succeeds the ICO, 30 September 2026](https://www.gov.uk/government/news/information-commission-succeeds-the-ico-as-uks-data-protection-regulator)
