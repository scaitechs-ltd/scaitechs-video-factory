---
title: Personal Data in Prompts, Logs and Test Systems: The UK View
lead: Most teams protect the live database well. Then a real record travels into a prompt, a log file or a test copy, and nobody watches it. Here is what UK guidance says about these three places, and how to do the same work with less real data.
theme: other
updated: 24 December 2026
photo: fiber
---
## One Record, Four Places

Think of a fault report in a maintenance system: a name, a phone number, a room and a note. It starts in one table, with access rights and backups. Then normal IT work begins to copy it.

:::fig chain
{"title":"How One Record Leaves the Safe Place","alt":"Four boxes in order, for an invented fault report. The live database holds the record with access control. The test copy holds the same record with weaker control. The log file holds parts of it in error messages. The AI prompt holds a pasted part of the log. The test copy is highlighted, because it often holds every record.","items":[["database","Live system","Access is controlled"],["layers-2","Test copy","Every record, weaker control"],["file-text","Log file","Names inside error lines"],["message-circle","AI prompt","A pasted piece of the log"]],"key":1,"good":"One record, one owner, one deletion date","bad":"Four copies, and nobody knows them all"}
:::

The law does not see four technical objects. It sees personal data, four times.

## Is It Still Personal Data?

Many IT teams remove the name and feel safe. Often that is not enough.

**Anonymous** means that people can no longer be identified. **Pseudonymised** means that a code replaces the name, and extra information can lead back to the person.

The UK data protection regulator is now the Information Commission. It took over from the Information Commissioner's Office (ICO) on 30 September 2026, and its guidance is still on the ICO website, so this article says ICO.

The ICO says that pseudonymised data is still personal data for whoever holds that extra information. For somebody without it, the answer can be different. That is a question for your data protection lead, not a reason to share the file.

:::fig quad
{"title":"Four Fields That Look Harmless","alt":"Four invented examples of fields that can identify a person. A user ID: another table gives the name. Free text notes: people write names, illness and phone numbers there. A room and a time: only one person worked there that night. A file name: it can hold a surname.","items":[["key","User ID","Another table gives the name","blue"],["pencil","Free text notes","Names, illness, phone numbers","coral"],["map-pin","Room and time","Only one person was there","yellow"],["file-text","File name","It can hold a surname","purple"]],"note":"Invented examples."}
:::

Free text is the hardest one. A script can clear a phone column in a second. It cannot know what somebody typed in a note.

## Prompts: Send the Question, Not the Person

Two ideas from Article 5 of the UK GDPR help here. The first is **data minimisation**: use only the personal data that you need for the purpose. The second is **purpose limitation**: data collected for one reason is not free for every other reason.

A person gave a phone number so that an engineer could call. Would that person expect it in an AI tool? If you want to reuse the data, the ICO guidance of March 2026 lists points to weigh: the link between the old and new purpose, the context, the type of data, the effect on people, and safeguards. A lawful reason is also needed.

This list is not a permission, and the organisation decides, not one engineer.

Most technical questions need no person at all.

| Task | Instead of this | Try this |
|---|---|---|
| Fix a date error | The full ticket | The error line and an invented date |
| Improve a query | Ten real rows | The table structure and invented rows |
| Classify tickets | The complete export | Categories and short invented texts |

Read the error line before you paste it: it can hold a name, a server address or a password. A table structure can be confidential too, so check that your employer or client agrees. For more, see [ten things never to paste](/insights-ai-never-paste).

If the task truly needs real records, it is no longer a quick question. It is a small project, with an approved tool, a contract and the data protection lead. In a small company, that lead may be a director or an outside adviser.

Ask also where the supplier is. UK GDPR has extra rules when personal data goes to a separate organisation outside the UK. The ICO explains that giving remote access can count too, for example to a support team abroad.

## Logs: Useful, and Full of People

Here two good aims pull in different directions.

The National Cyber Security Centre (NCSC) wrote in December 2025 that teams who build AI systems should log enough to notice an attack. This may include the full input and output of the AI. But a full log of prompts can also become a large collection of personal data.

:::fig columns
{"title":"What to Put in the Log of an AI Tool","alt":"Three columns for an invented AI support tool. Keep: time, tool, action, result and failed calls. Limit: full prompts and answers, with a short storage time and few readers. Keep out: passwords and keys, health details, and whole records copied for convenience.","cols":[{"title":"Keep","icon":"circle-check","color":"green","fit":"Needed to run and protect","points":[["y","Time, tool, action, result"],["y","Failed calls"]]},{"title":"Limit","icon":"timer","color":"yellow","fit":"Useful, but sensitive","points":[["q","Full prompts and answers"],["q","Few readers, short storage"]]},{"title":"Keep out","icon":"circle-x","color":"red","fit":"High harm, little use","points":[["n","Passwords and keys"],["n","Health details, whole records"]]}],"bg":"purple","note":"Our starting point for a discussion, not an official list."}
:::

A user ID in a log can be personal data as well. Tell the people who use the tool what is logged, and why.

How long may you keep a log? The ICO's guide to the principles gives no fixed number of days. The organisation sets a period that fits the purpose, and can explain it. The guide adds that offline copies still count. If data is deleted from the live system, the backups need attention too.

A sentence such as "we keep prompt logs for 30 days to investigate faults, then a job deletes them" is clearer than "we keep everything". The 30 days are only an invented example, not a safe limit.

## Test Systems: Start Without Real People

In the ICO pages that we read, we found no separate rule for test databases. The general principles apply. Another page may say more, so please check. Ask also whether your own test needs a DPIA, a written check of the risks to people.

:::fig scale
{"title":"Four Kinds of Test Data","alt":"Four options, from safest to riskiest, with two qualities from 0 to 4: privacy and realism. Invented data: privacy 4, realism 2. Masked copy with free text removed: privacy 3, realism 3. Copy with codes in place of names: privacy 2, realism 3. Full live copy: privacy 0, realism 4. Invented data is highlighted as the place to start.","heads":["Option","What it is","Privacy","Realism"],"rows":[["Invented data","Made by a script, no real person",4,2],["Masked copy","Fields replaced, free text removed",3,3],["Coded copy","A code replaces each name",2,3],["Full live copy","Every real record",0,4]],"key":0,"note":"Our own simple ranking, for discussion. Check each case."}
:::

Invented data has a weakness. It is often too clean. Add strange cases on purpose: very long names, empty dates, accents, duplicate records.

### If You Mask, Mask Before the Copy Arrives

A masking script that runs in the test system comes too late, because the real data is already there. Run it in a protected step between the two systems, and never on the live system: it overwrites every row, and only a backup can bring the old values back. This short SQL SERVER sample shows the idea, with an invented table:

```sql
-- CHANGES DATA: overwrites every row. Never run it on the live database
-- Run in the protected staging area, before the copy reaches test
UPDATE dbo.Reporter
SET FullName = CONCAT('Person ', ReporterID),
    Email    = CONCAT('person', ReporterID, '@example.com'),
    Phone    = NULL,
    Notes    = NULL;
```

:::warn
**This sample does not make the data anonymous.** `ReporterID` still leads back to the person in the live system. Attachments, history tables and other columns can still hold real names. The staging area holds real data too, so protect it and empty it. Test the script, and ask your data protection lead to look at the result.
:::

Also check the outgoing email of the test system. A test run can send real messages to real people if real addresses are still there.

## A Real Case: The Forgotten Test Website

In May 2016, the UK retailer Kiddicare told customers about a data breach. The data came from a test version of its website, created in November 2015. Up to 794,000 people may have been affected. Names, addresses, emails and phone numbers were involved. The company said that no payment details were included. It reported the case to the ICO, apologised and said that it had increased security.

New Zealand's privacy regulator uses the case in its advice: make invented data where possible, and mask real data if you cannot avoid it.

The case is older than today's AI tools. The lesson has not aged: a test copy can hurt the same people as the live system.

:::case
{"title":"The Test Copy and the New Assistant","what":"A team connected an AI assistant to a test database to try it safely. The database was a full copy of the live system, with staff phone numbers.","why":"The word \"test\" made everybody relax. Nobody asked where the rows came from.","fix":"They disconnected the assistant, informed the data protection lead, and built a small set of invented records for the trial."}
:::

## If Real Data Is in the Wrong Place

A **personal data breach** is wider than a hack. In the ICO guide, it also covers accidental loss and disclosure to the wrong person.

:::fig steps
{"title":"What to Do When You Find It","alt":"Five steps. Stop the copy or the sharing. Tell the data protection lead at once. Write down what, when and who. The lead decides about a report to the ICO, within 72 hours of becoming aware if one is needed. Then fix the cause. The fourth step is highlighted, because of the 72 hour limit.","items":[["octagon-alert","Stop the sharing"],["phone","Tell the data protection lead"],["pencil","Note what, when, who"],["scale","The lead decides on a report"],["wrench","Fix the cause"]],"hot":3,"hotlabel":"72 hours, if reportable","cols":5}
:::

The ICO guide says that a report is not needed when a risk to people is unlikely. The organisation still records the breach and its reasons. If a high risk to people is likely, it also tells those people without undue delay. An engineer should not make this judgement alone. If a supplier has the problem, it tells its customer without undue delay. Do not delete evidence before the lead has seen it.

## What the Law and Guidance Say: UK, EU, World

- **United Kingdom, in force.** UK GDPR and the Data Protection Act 2018 cover personal data in all three places. For the wider picture, see [what IT teams can and cannot do with AI](/insights-ai-rules-uk-it-teams-today). The ICO updated its page on data protection by design on 5 February 2026. It describes protection from the design stage and through the whole life of a system. Some other ICO pages are under review after the Data (Use and Access) Act 2025.
- **European Union, in force.** The EU GDPR, Regulation (EU) 2016/679, is a separate law with its own regulators. Do not assume that a UK answer is also the EU answer.
- **Rest of the world.** Many countries have data protection laws. A test team or a server in another country can bring in more rules.

More is in the guide [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This describes what we read on 23 December 2026. This is general information, not legal advice.

:::checklist
{"title":"Three small things to try this week","items":[["search","Check a log file you may open for names"],["database","Ask where the rows in your test database came from"],["calendar","Find the deletion date of your prompt logs"]]}
:::

## Sources

- [UK legislation, UK GDPR, Article 5, principles, latest version](https://www.legislation.gov.uk/eur/2016/679/article/5)
- [UK legislation, Data Protection Act 2018](https://www.legislation.gov.uk/ukpga/2018/12/contents)
- [EU GDPR, Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- [ICO, Pseudonymisation, no date shown, under review](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-sharing/anonymisation/pseudonymisation/)
- [ICO, Compatible reuse of personal information, 23 March 2026](https://cy.ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/compatibility-and-the-reuse-of-personal-information/what-does-data-protection-law-say-about-the-compatible-reuse-of-personal-information/)
- [ICO, A guide to the data protection principles, 19 May 2023](https://ico.org.uk/media/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles-0-0.pdf)
- [ICO, Data protection by design and by default, updated 5 February 2026](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/guide-to-accountability-and-governance/data-protection-by-design-and-by-default/)
- [ICO, Are we making a restricted transfer, no date shown](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/international-transfers/a-guide-to-international-transfers/are-we-making-a-restricted-transfer/)
- [ICO, Personal data breaches, no date shown, under review](https://ico.org.uk/for-organisations/guide-to-dp/guide-to-the-uk-gdpr/personal-data-breaches)
- [NCSC, Prompt injection is not SQL injection, 8 December 2025](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection)
- [Privacy Commissioner of New Zealand, Testing systems with real data leads to breach](https://www.privacy.org.nz/responsibilities/privacy-breaches/breach-case-notes/testing-systems-with-real-data-leads-to-breach/)
- [ITPro, Kiddicare customer details, 10 May 2016](https://www.itpro.com/hacking/26503/794000-kiddicare-customer-details-stolen-in-data-breach)
- [Retail Gazette, the Kiddicare data breach, 9 May 2016](https://www.retailgazette.co.uk/blog/2016/05/794000-affected-by-kiddicare-data-breach)
- [GOV.UK, Information Commission succeeds the ICO, 30 September 2026](https://www.gov.uk/government/news/information-commission-succeeds-the-ico-as-uks-data-protection-regulator)
