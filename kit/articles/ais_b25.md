---
title: EchoLeak: An Email That Nobody Had to Open
lead: In June 2025, researchers showed that one email could have made Microsoft 365 Copilot give away company data, without a click. Microsoft had already repaired it, and no victim is known. This article tells the story in simple words, and gives an IT team a short plan for the next one.
theme: other
updated: 24 December 2026
photo: fiber
---
## What Happened, With Dates

Microsoft 365 Copilot is an AI assistant that can search your emails and files to answer a question. Aim Labs, then the research team of a security company, found a way to abuse that search. It reported the problem to Microsoft privately and named it **EchoLeak**.

:::fig steps
{"title":"From a Private Report to a Public Record","alt":"Four dates in order. January 2025: the researchers find the problem and report it to Microsoft. April 2025: Microsoft tries a first repair and reserves a record number. May 2025: more problems are found, and Microsoft repairs its own servers. 11 June 2025: the public record CVE-2025-32711 appears. The third step is highlighted, because customers had nothing to install.","items":[["search","Jan 2025: found and reported"],["wrench","Apr 2025: first repair tried"],["cloud-cog","May 2025: more found, servers repaired"],["file-text","11 Jun 2025: made public"]],"hot":2,"hotlabel":"Nothing to install","cols":4,"note":"January to May: from a press report and a university paper. Only the paper dates the final repair."}
:::

The public record has the number CVE-2025-32711. A CVE is an entry in the world's shared list of security weaknesses. Microsoft wrote this one itself. It says that an unauthorised attacker could make Copilot disclose information over a network.

## How It Worked, Without the Recipe

We leave out the technical details on purpose. The idea is enough to defend yourself.

:::fig chain
{"title":"The Path, in Four Steps","alt":"Four boxes in a row, simplified. An email from outside arrives in the mailbox. Later the user asks Copilot a normal question. Copilot searches the mailbox, finds the email and treats part of it as an order. Internal data could then leave the company. The third box is highlighted, because outside text and internal data meet there.","items":[["mail","Email","Arrives from outside"],["message-circle","Question","The user asks something normal"],["shuffle","Mix","Outside text meets internal data"],["upload","Exit","Data could leave the company"]],"key":2,"note":"Simplified. No attack detail is shown."}
:::

The user did not open the email or click on anything. But one human action was in the chain: a normal question to the assistant.

Several protections stood in the way, among them a filter for harmful instructions and a rule about external links. The researchers reported a way around each one, before the repair.

## What Is Known and What Is Not

**Known.** The researchers say that they know of no affected customer, and that Microsoft confirmed this. Microsoft also said that customers did not need to do anything. A US government note of 14 June 2025 in the record gives "none" for exploitation.

**Not known to us.** We found no public description of how this was checked. That does not mean that something happened.

**One opinion to read with care.** The researchers wrote that no setting by an administrator could have prevented the attack. Their company sold protection for AI, so this is also a vendor's statement. We found no public answer from Microsoft, but there may be one.

The two published scores are different:

:::fig bars
{"title":"One Weakness, Two Severity Scores","alt":"Two bars on a scale from 0 to 10. Microsoft gave 9.3, called critical. The US National Institute of Standards and Technology, which runs a national database of weaknesses, gave 7.5, called high.","items":[["Microsoft",9.3,"9.3",true],["NIST (US)",7.5,"7.5"]],"why":"Microsoft counts an effect beyond the first system","note":"CVSS 3.1, scale 0 to 10. Source: the CVE record, read in December 2026."}
:::

If your process says "critical first", write down **whose** score you use.

## Why It Matters for IT People

**A cloud repair is easy to miss.** Microsoft published a notice, but there was no patch to install. A team that follows only patches may not have seen it.

**The inbox is now a data source.** Before, an unread email was usually harmless. Now an assistant may read it for you. This is true for any tool that searches outside text and internal data together, for example a helper that reads tickets with attachments. The researchers said that other AI products could have similar problems.

:::case
{"title":"Two Teams Read the Same News","what":"Two service desks heard about a weakness in their AI assistant. The first one saw \"fixed by the vendor\" and closed the ticket after one minute.","why":"Nobody asked what the assistant could reach. It could still search an old shared mailbox with copies of passports.","fix":"The second team also saw \"fixed\", but used the news for a one-hour check. It removed two old mailboxes from the search, saved the vendor's notice and named a contact for the next case."}
:::

## A Good Way: Keep Outside and Inside Apart

Microsoft has added more options since then. These two texts are the vendor's own description, read in December 2026.

:::fig matrix
{"title":"Two Newer Options for Copilot","alt":"A table with two options. Block external email, in Microsoft Purview: Copilot does not use emails from outside the company; it is in preview; it looks only at the address of the sender. Separate path for untrusted text, announced in October 2026: outside text is transformed before the main model sees it; it needs a setting, and availability can vary; it lowers the risk but does not remove it.","heads":["Block external email","Separate path"],"rows":[{"icon":"cog","label":"What it does","color":"blue","cells":["Copilot ignores emails from outside","Outside text is transformed first"]},{"icon":"clock","label":"Status","color":"purple","cells":["Preview (9 December 2026)","Needs a setting, may vary"]},{"icon":"triangle-alert","label":"Limit","color":"coral","cells":["Checks only the sender","Lowers the risk, does not end it"]}]}
:::

The first option has a gap that is easy to forget. A Microsoft employee explains in a comment under the post that if a colleague forwards an outside email, the sender is now internal, so the rule does not catch it.

The rule also has a price: Copilot can no longer summarise a customer's email. Microsoft recommends its simulation mode before you switch the rule on.

For the second option, Microsoft tells customers to enable a sender setting in Outlook.

Four habits need some time, but no new product:

- **Clean the access.** The assistant reaches what its user can reach. Fewer open folders mean a smaller loss.
- **Keep the last click human.** Let the tool write a draft, and let a person send it.
- **Follow the vendor's security notices,** also for cloud services that repair themselves.
- **Know your logs.** Find out today which records of questions and answers exist, for how long, and who may read them.

:::tip
Ask your AI supplier one question in writing: "How will you tell us about a weakness that you repaired on your side?"
:::

## Three Small Steps

:::checklist
{"title":"This week","items":[["mail","Find out if your AI assistant reads emails from outside"],["bell","Give one person the vendor's security notices"],["archive","Ask the owner of one old mailbox if the assistant still needs it"]]}
:::

## What the Law Says: UK, EU, World

A weakness is not automatically a data breach. If personal data was really exposed, the clock can start.

- **United Kingdom.** Under Article 33 of the UK GDPR, an organisation reports a personal data breach to the regulator within 72 hours of becoming aware of it, where feasible, unless a risk to people is unlikely. A supplier that processes the data tells its customer without undue delay. The regulator's guidance is under review.
- **European Union.** Article 33 of the EU GDPR has its own 72-hour rule. A proposal of 19 November 2025 would allow 96 hours and cover only high-risk breaches. It was not yet law in November 2026, so check its status.
- **Rest of the world.** Time limits and regulators differ by country.

More is in the guide [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This is general information, not legal advice.

## Sources

We read these pages in December 2026, except the last one, the official EU text, which is here for reference.

- [CVE-2025-32711, the record with Microsoft's text and both scores, first published 11 June 2025](https://db.gcve.eu/vuln/CVE-2025-32711)
- [Cato Networks, report by the former Aim Labs team, changed 1 July 2026](https://www.catonetworks.com/blog/breaking-down-echoleak/)
- [Reddy and Gujral, The George Washington University, case study of EchoLeak, 6 September 2025](https://arxiv.org/html/2509.10540v1)
- [Fortune, report on EchoLeak with dates of the repair work, 11 June 2025](https://fortune.com/2025/06/11/microsoft-copilot-vulnerability-ai-agents-echoleak-hacking/)
- [SecurityWeek, EchoLeak and Microsoft 365 Copilot, 12 June 2025](https://www.securityweek.com/echoleak-ai-attack-enabled-theft-of-sensitive-data-via-microsoft-365-copilot/)
- [Microsoft Learn (the vendor), data loss prevention for Copilot, 9 December 2026](https://learn.microsoft.com/purview/dlp-microsoft365-copilot-location-learn-about)
- [Microsoft (the vendor), blocking external email in Copilot, 8 October 2026](https://techcommunity.microsoft.com/t5/microsoft-security-community/protecting-organizations-from-external-email-risks-in-microsoft/ba-p/4562820)
- [Microsoft (the vendor), separate handling of untrusted content, October 2026](https://techcommunity.microsoft.com/t5/microsoft-copilot-blog/building-trust-aware-controls-for-ai-differentiated-handling-of/ba-p/4562160)
- [UK legislation, UK GDPR, Article 33](https://www.legislation.gov.uk/eur/2016/679/article/33)
- [ICO, Personal data breaches, no date shown, under review](https://ico.org.uk/for-organisations/guide-to-dp/guide-to-the-uk-gdpr/personal-data-breaches)
- [European Parliament, summary of the proposal to change the EU rules, 19 November 2025](https://oeil.europarl.europa.eu/oeil/en/document-summary?id=1866785)
- [Lewis Silkin (a law firm), status of that proposal, 9 November 2026](https://www.lewissilkin.com/insights/2026/11/09/digital-rulebook-simplification-of-eu-data-protection-and-cyber-rules-102o7e4?page=5)
- [EU GDPR, Regulation (EU) 2016/679, Article 33 on reporting a breach](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
