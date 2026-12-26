---
title: UK and EU Side by Side: AI Rules for One IT Project
lead: One support tool, two places, two sets of rules. This article follows an invented project that sorts tickets for sites in the UK and in an EU country. You see both rulebooks in separate columns, and which small design changes can move the project into a stricter group.
theme: other
updated: 24 December 2026
photo: network
---
## The Project: A Tool That Sorts Tickets

This project is invented. A company has offices in the UK and in one EU country. Both use the same service desk.

The company wants an AI tool that reads each new ticket. It suggests a category, a priority and a team. A person at the service desk accepts or changes the suggestion.

:::fig flow
{"title":"The Invented Ticket Tool in One Picture","alt":"Three groups from left to right. First, people: staff at UK sites and staff at EU sites write tickets. Second, the AI tool: it reads the text, and suggests a category, a priority and a team. Third, the service desk: a person accepts or changes the suggestion, and the choice is logged.","groups":[{"title":"Who writes","icon":"users","color":"navy","items":[["building-2","Staff at UK sites"],["building","Staff at EU sites"]]},{"title":"AI tool","icon":"cpu","color":"purple","items":[["file-text","Reads the ticket text"],["lightbulb","Suggests category and priority"],["route","Suggests a team"]]},{"title":"Service desk","icon":"headphones","color":"teal","items":[["user-cog","A person accepts or changes"],["archive","The choice is logged"]]}],"note":"Invented example."}
:::

Tickets can contain names, phone numbers and sometimes health details.

## Two Rulebooks, Two Columns

Read one column at a time. We read the sources on 23 December 2026.

| Question | UK sites | EU sites |
|---|---|---|
| **Is there a general AI law?** | No. Existing laws apply | Yes, the AI Act, in stages |
| **Which law covers personal data?** | UK GDPR and Data Protection Act 2018 | EU GDPR, plus national law |
| **Who supervises?** | The Information Commission for data (until 30 September 2026 the Information Commissioner's Office, ICO) | The national data protection authority, and national authorities for the AI Act |
| **Fully automated, serious decisions about people?** | Articles 22A to 22D, in force since 5 February 2026. Possible with four safeguards, and stricter for sensitive data | Article 22. Possible only for a contract, by law, or with explicit consent, and with safeguards. Stricter for sensitive data |
| **AI knowledge of staff?** | No separate AI duty that we found. The ICO expects trained reviewers | Article 4 of the AI Act: take measures to support it. In force |
| **A chatbot in front of the tool?** | No general AI label law. Privacy information is still needed | Article 50: people are told that it is a machine. In force since 2 August 2026 |
| **Tools that judge or select staff?** | Data protection and equality law | Listed high-risk use. Main duties from 2 December 2027 |

### What the UK Column Means for This Project

The ICO asks three questions about a decision. Does the system decide about a person? Is the effect serious? Is there no real human part? A suggested category for a broken printer normally has no serious effect on anybody.

Ordinary data protection duties remain: a legal ground, only the data that is needed, security and clear information. The ICO also says that a data protection impact assessment is a must where a high risk to people is likely.

Equality law also has borders inside the UK. The Equality Act 2010 is mainly law in England, Wales and Scotland. Only a few sections cover Northern Ireland, which has its own equality laws.

### What the EU Column Means for This Project

First ask whether the AI Act applies. It covers companies in the EU that use AI in their work. It can also cover a company outside the EU if the result of its system is used in the EU. In our example, tickets from the EU site are sorted there, so the team starts from the idea that it is covered and asks for legal advice.

Then ask for the group. Sorting tickets by their text is probably not high-risk. This is our own reading: it may be wrong and must be checked carefully. A Commission page puts AI for trouble tickets outside that group, but it speaks about critical digital infrastructure, not an ordinary service desk. It also refers to draft guidelines. We found no final version on 23 December 2026.

## The Small Change That Alters Everything

After three months, a manager asks for “one small improvement”. The tool should give each ticket to a named technician, based on past speed and customer ratings.

Now the tool judges people, so both places need a new check.

:::fig columns
{"title":"Version Two: Tickets Shared Out by Speed and Ratings","alt":"Two separate columns for version two of the invented tool. UK sites: ask the three questions about automated decisions again; pay or career effects can make it serious; check for unfair results under equality law; a real person must be able to change the result, or four safeguards apply. EU sites: sharing out tasks by behaviour is a listed high-risk use; main duties from 2 December 2027; workers are informed before use; logs are kept for at least six months.","bg":"navy","cols":[{"title":"UK sites","icon":"scale","color":"blue","fit":"UK GDPR and equality law","points":[["q","Ask the three questions again"],["q","Could it affect pay or career?"],["q","Is any group treated worse?"],["-","Real human review, or four safeguards"]]},{"title":"EU sites","icon":"scale","color":"purple","fit":"AI Act and EU GDPR","points":[["n","Likely a listed high-risk use"],["-","Main duties: 2 December 2027"],["-","Workers informed before use"],["-","Logs: at least six months"]]}],"note":"Invented example, our reading. Not a legal classification."}
:::

The AI Act is not the only check at the EU sites. The EU GDPR rule on automated decisions, equality law and national employment law can apply as well. Ask also whether the EU GDPR calls for a data protection impact assessment, a written check of the risks to people.

The Commission's draft guidelines of May 2026 help to see the line. Neutral facts, such as who is available, who is near, or who holds a required certificate, are treated as outside this group. Punctuality, reaction time and ratings are treated as inside. We read only a part, and it does not mention IT tickets.

:::tip
**A simpler design may lower the risk.** Share out tickets by shift, location and required certificate. The work is still divided, and nobody is scored. Test the idea with your legal team before you rely on it.
:::

### An Exception With a Limit

Article 6 of the AI Act has an exception for some listed uses, for example a narrow, procedural task. It does not help a system that builds profiles of people. A listed system that does this always stays in the high-risk group. A provider who uses the exception writes down the reasons and registers the system.

## Data That Crosses the Border

Each direction has its own rule.

:::fig chain
{"title":"Three Places Where Ticket Data Can Travel","alt":"Three boxes. UK site: its data can go to the EU under UK rules, because the UK accepts EU countries as adequate. EU site: its data can come to the UK under an EU decision that runs until 27 December 2031. AI supplier: it may process the data in another country, so ask where. The third box is highlighted, because it is often forgotten. Good: a data map with every country. Bad: only the two offices are on the map.","items":[["building-2","UK site","UK rules accept EU countries"],["building","EU site","EU decision for the UK, to 27 December 2031"],["cloud","AI supplier","In which country?"]],"key":2,"good":"A data map with every country on it","bad":"Only the two offices are on the map"}
:::

- **From the UK to the EU.** The ICO lists all EU countries as covered by adequacy rules. The UK accepts their protection as good enough. The ICO marks this guidance page as under review because of the new UK act.
- **From the EU to the UK.** On 19 December 2025 the European Commission renewed its decision for the UK. It ends on 27 December 2031, unless it is extended.
- **To the AI supplier.** Neither rule covers a supplier in another part of the world. Ask where the model runs, what is stored, and who can read it.

These rules answer only one question: may the data travel? The legal ground, the contract with the supplier and clear information for staff are separate checks.

## Build One Core and Two Thin Layers

One common core can work, with a small set of settings for each place.

:::fig stack
{"title":"One Tool, With Settings for Each Place","alt":"Three layers. At the top, UK settings: privacy text, review rules and contact for the UK. In the middle, EU settings: privacy text, AI notice, worker information and log period for the EU country. At the bottom, the common core: little data, a person who decides, a log with versions, and a switch to turn the AI off. Result: a change in one law touches one layer.","layers":[["file-text","UK settings: privacy text, review rules, contact","blue"],["file-text","EU settings: privacy text, AI notice, log period","purple"],["shield-check","Common core: little data, human choice, log, off switch","teal"]],"out":["git-branch","Change one layer","When one law changes"],"bg":"ice"}
:::

Four habits for the core:

1. **Use less data.** Remove names and phone numbers before the text goes to the model, if the sorting works without them.
2. **Let a person choose.** The suggestion is visible, and changing it takes one click.
3. **Log the version.** Store the model version, the suggestion and the final choice. Do not use this log to judge the service desk staff, because that would be a new purpose.
4. **Keep an off switch.** The desk can then work by hand.

Test with invented tickets first. A copy of last year's real tickets is still personal data.

## One Good Example and One Bad One

:::case
{"title":"The Good One: Two Pages, Not One","what":"The project team wrote one page for the UK sites and one page for the EU site. Each page had its own laws, dates and contact person.","why":"A first draft had said \"GDPR compliant in UK and EU\". Nobody could explain what that sentence covered.","fix":"Each page was checked by a person who knew that place. When a date changed, only one page had to be corrected."}
:::

:::case
{"title":"The Bad One: Silent Scoring","what":"A second team turned on a \"best technician\" option in its ticket tool, for all sites, on a Friday.","why":"It was a tick box in an update. The team saw a feature, not a decision about people.","fix":"The option was turned off the same week. The team told the technicians, asked HR and the data protection lead, and added new AI options to its change process."}
:::

:::checklist
{"title":"Before the project starts, in both places","items":[["target","Write one sentence: what does the tool decide?"],["map","Draw where the ticket text travels, supplier included"],["users","Ask whether anybody is scored, ranked or watched"],["user-cog","Name the person who can change a result"],["refresh-cw","Repeat the check for every new AI option"]]}
:::

National rules can add more, for example the rights of a works council in some EU countries. Other parts of the world need their own column. The guide [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world) is a starting point. This is general information, not legal advice.

## Sources

**United Kingdom**

- [UK legislation, Data (Use and Access) Act 2025, section 80, in full force since 5 February 2026](https://www.legislation.gov.uk/ukpga/2025/18/section/80)
- [ICO, automated decision-making, final guidance, 9 December 2026](https://cy.ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/automated-decision-making/)
- [ICO, countries covered by UK adequacy rules, under review, read on 23 December 2026](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/international-transfers/adequacy-regulations/is-the-restricted-transfer-covered-by-adequacy-regulations)
- [UK legislation, Equality Act 2010, section 217, where the Act applies](https://www.legislation.gov.uk/ukpga/2010/15/section/217)

**European Union**

- [EU, Regulation (EU) 2026/1744 of 8 July 2026, which amends the AI Act](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng/xhtml)
- [European Commission, AI Act timeline, undated, read on 23 December 2026](https://ai-act-service-desk.ec.europa.eu/en/ai-act/eu-ai-act-implementation-timeline)
- [European Commission, Article 2 of the AI Act, who is covered](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-2)
- [European Commission, Article 6 of the AI Act, high-risk rules and exceptions](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-6)
- [European Commission, Article 26 of the AI Act, duties of deployers](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-26)
- [European Commission, critical infrastructure examples, based on draft guidelines, undated](https://ai-act-service-desk.ec.europa.eu/en/critical-infrastructure)
- [European Commission, draft guidelines on high-risk AI, 19 May 2026, updated 23 July 2026; we read part of a public copy of the PDF](https://digital-strategy.ec.europa.eu/en/library/draft-commission-guidelines-classification-high-risk-ai-systems)
- [EU GDPR, Regulation (EU) 2016/679, see Article 22 on automated decisions](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- [EU, Implementing Decision (EU) 2025/2574 of 19 December 2025, on UK data protection](https://eur-lex.europa.eu/eli/dec_impl/2025/2574/oj)
- [GOV.UK, Information Commission succeeds the ICO, 30 September 2026](https://www.gov.uk/government/news/information-commission-succeeds-the-ico-as-uks-data-protection-regulator)
