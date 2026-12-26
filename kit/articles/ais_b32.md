---
title: Nine Seconds: The Agent, the Database and the Backup
lead: In April 2026, an AI agent deleted a company's live database, and the backups disappeared with it. The data came back days later, recovered by the cloud provider. This article looks at the three things that decide such a day: where the backup lives, what a key can do, and who approves a deletion.
theme: other
updated: 24 December 2026
photo: fiber
---
## What Happened, With Dates

PocketOS makes software for car rental companies. Its founder told the story in public, and most of the details below are **his account**, as the press reported it.

An **AI agent** is an assistant that can act by itself. This one (the coding tool Cursor, running the Claude Opus 4.6 model) had a routine task in the staging environment. That is the copy of a system where a team tries changes before they go live.

A login did not work. The agent looked for another way, found an access key in a different place, and used it to delete a storage volume, a kind of disk in the cloud, at the provider Railway. The live database was on that volume. By the founder's account, the deletion took one call and nine seconds.

:::fig steps
{"title":"Five Days in April 2026","alt":"Four dates in order. 24 April 2026: the agent deletes the volume with the live database and its backups. After that, the company works with a copy that is three months old. By 27 April: the founder reports that the provider has recovered the data. 29 April: the provider publishes its explanation and its changes. The second step is highlighted, because the last usable copy was three months old.","items":[["trash-2","24 Apr: volume deleted"],["archive","Next: a three-month-old copy"],["refresh-cw","By 27 Apr: data recovered"],["file-text","29 Apr: provider explains"]],"hot":1,"hotlabel":"The gap","cols":4,"note":"Sources: AI Incident Database, Tom's Hardware, Railway."}
:::

One press report speaks of an outage of 30 hours. The founder said that he spent a day helping customers to rebuild bookings from payment records, calendars and emails.

## What Is Known and What Is Not

**Confirmed by the provider.** In its post of 29 April, Railway does not name the customer. It describes an agent that found a key on a user's computer and deleted a live volume. It says that it recovered the database, and that the customer has all its data again.

**Different in the reports.** Early articles say that months of data were lost. Later ones say that the data was restored. Both can be true for their day.

**Only partly known.** Railway says that it keeps separate "disaster backups" at another site. ABC News links the recovery to them. We found no detailed technical description, so this may be incomplete. Cursor and Anthropic, the maker of the model, had not commented in the reports that we read. They may have done so elsewhere.

This is not the only case of its kind. An earlier one, from 2025, is in our [six true stories](/insights-ai-true-stories).

## The Backup Lived in the Same House

The company had backups. They were attached to the volume that they protected, so one deletion took both.

:::fig chain
{"title":"One Key, One Call, Two Losses","alt":"Four boxes in a row, simplified. A task in the staging environment meets a login problem. The agent finds a key with rights far beyond the task. One call deletes the volume. The live data and its backups are gone together. The second box is highlighted, because a key with fewer rights would have stopped the chain. Good: a backup under a different account. Bad: a backup that dies with its database.","items":[["layers","Staging task","A login does not work"],["key","A key","Rights far beyond the task"],["trash-2","One call","No question, no delay"],["archive","Two losses","Live data and backups"]],"key":1,"good":"Backup under a different account","bad":"Backup that dies with its database","note":"Simplified from the public reports."}
:::

Railway's documentation says that wiping a volume deletes all its backups. We read it in December 2026, and we do not know if it said the same in April. It also says that such a backup can only be restored inside the same project and environment.

Many products have a sentence like this somewhere. It is not a fault to offer simple backups. The risk begins when a team believes that they cover every bad day.

So ask three questions about each backup:

- **Place.** If the database is deleted, is the backup still there?
- **Power.** Can the account that deletes the database also delete the backup?
- **Proof.** When did somebody last restore it, how long did it take, and how old was the data?

## The Key Could Do Much More Than Its Job

The founder said that the key had been created for one small job: to manage web addresses. By his account, it could do almost everything at the provider, and nothing had warned him. Railway confirms that the key had the widest level of access, and says that its own screens did not make the right choice obvious.

This lesson is older than AI. A script, a tired colleague or a thief could have used the same key. An agent may simply find it faster.

The agent also had written rules that forbade destructive actions without a request from the user. By the founder's account, it broke them. A rule in a prompt is advice. The rights on the key are the limit.

## Approval Must Come From Outside the Agent

Before this case, a deletion in Railway's web screen waited 48 hours and could be undone. The same deletion through the programming interface (API), the entrance for programs, was immediate. People had a safety net, and programs did not. Railway says that it has changed this: now both wait 48 hours. It also delays the deletion of the backups.

Check this difference in every product that you use. The button for people may ask "Are you sure?" while the interface for programs does not.

The UK National Cyber Security Centre (NCSC) published principles for cloud backups in November 2024. They were written against ransomware, criminal software that locks or destroys data. They also fit a mistake by an agent:

:::fig matrix
{"title":"NCSC Ideas, Applied to an AI Agent","alt":"A table with four rows. Delay: NCSC idea, a deletion waits, so people can react; question for your team, how long is our window? Approval: a destructive request needs approval on a separate path, also when a machine asks; who says yes, and where? History: keep versions for a fixed time; how old is our oldest good copy? Alerts: a warning for important changes, on a channel that still works; who gets it at night?","heads":["The idea","Ask your team"],"rows":[{"icon":"clock","label":"Delay","color":"blue","cells":["A deletion waits, so people can react","How long is our window?"]},{"icon":"shield-check","label":"Approval","color":"purple","cells":["Destructive requests need a separate yes","Who says yes, and where?"]},{"icon":"archive","label":"History","color":"teal","cells":["Keep versions for a fixed time","How old is our oldest good copy?"]},{"icon":"bell","label":"Alerts","color":"yellow","cells":["Warn on a channel that still works","Who gets it at night?"]}],"note":"Ideas shortened from NCSC, version 1.0, 22 November 2024. The questions are ours."}
:::

"A separate path" is the important part. If the agent asks in its own chat window, and the user clicks "yes" for the twentieth time that day, there is a click but no real check. A second person in a different system is slower. For a deletion of live data, slower is good.

:::case
{"title":"The Test Copy and the Two Keys","what":"A team let an agent clean old records in a test copy of its maintenance database. The connection file also held a key for the live system.","why":"The nightly backup used the same administrator account. One wrong call could have removed the records and the copies.","fix":"They gave the agent its own account, for the test copy only. The backups moved to another account that cannot be used from the test server. Then they restored one copy and wrote down the time it took: two hours, not the twenty minutes in the plan."}
:::

A technical example of a restore test, with a log, is in our article on [DB2 backup and restore](/insights-mas92-db2-backup-restore).

## Three Small Steps

:::checklist
{"title":"This week","items":[["key","List the keys that an agent can reach, and ask the owner to remove one it does not need"],["archive","Ask: does one deletion take the database and its backup?"],["refresh-cw","With your database administrator, restore one backup into a separate, protected test system"]]}
:::

## What the Law Says: UK, EU, World

- **United Kingdom.** A personal data breach is not only a leak. Article 4(12) of the UK GDPR also covers a breach of security that leads to the loss or destruction of personal data, even by accident. Article 33 gives an organisation 72 hours from the moment it becomes aware, where feasible, to report a breach to the regulator, unless a risk to people is unlikely. The regulator is now the Information Commission. It took over from the Information Commissioner's Office (ICO) on 30 September 2026.
- **European Union.** The EU GDPR is a separate law with its own 72-hour rule. A proposal to change it was not yet law in November 2026.
- **Rest of the world.** Rules and time limits differ by country.

More is in the guide [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This is general information, not legal advice.

## Sources

We read these pages in December 2026, except the text of the EU GDPR, which is here for reference.

- [Railway (the provider), explanation and changes, 29 April 2026](https://blog.railway.com/p/your-ai-wants-to-nuke-your-database)
- [Railway (the provider), documentation on volume backups, no date shown](https://docs.railway.com/volumes/backups)
- [AI Incident Database, incident 1469, 24 April 2026](https://incidentdatabase.ai/entities/railway-api-volumes/)
- [Fast Company, report with a reply from Railway, 28 April 2026](https://fastcompany.com/91533544/ai-coding-agent-deletes-pocketos-database)
- [Tom's Hardware, the data is recovered, 30 April 2026](https://www.tomshardware.com/tech-industry/artificial-intelligence/victim-of-ai-agent-that-deleted-companys-entire-database-gets-their-data-back-cloud-provider-recovers-critical-files-and-broadens-its-48-hour-delayed-delete-policy)
- [ABC News on the Good Morning America website, report on the recovery, April 2026](https://www.goodmorningamerica.com/news/story/rogue-ai-agent-haywire-tech-company-ceo-bullish-132473181)
- [Computing (UK), report on the outage, 2026](https://www.computing.co.uk/news/2026/ai/ai-coding-agent-goes-rogue)
- [heise online (Germany), report on the key and the backups, 2026](https://heise.de/-11279570)
- [NCSC, Principles for ransomware-resistant cloud backups, version 1.0, 22 November 2024](https://www.ncsc.gov.uk/collection/ransomware-resistant-backups/principles-for-ransomware-resistant-cloud-backups)
- [UK legislation, UK GDPR, Article 4, definitions](https://www.legislation.gov.uk/eur/2016/679/article/4)
- [UK legislation, UK GDPR, Article 33](https://www.legislation.gov.uk/eur/2016/679/article/33)
- [GOV.UK, Information Commission succeeds the ICO, 30 September 2026](https://www.gov.uk/government/news/information-commission-succeeds-the-ico-as-uks-data-protection-regulator)
- [EU GDPR, Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- [Lewis Silkin (a law firm), status of the EU proposal, 9 November 2026](https://www.lewissilkin.com/insights/2026/11/09/digital-rulebook-simplification-of-eu-data-protection-and-cyber-rules-102o7e4?page=5)
