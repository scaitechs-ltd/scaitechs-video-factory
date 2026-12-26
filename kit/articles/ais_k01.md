---
title: Palantir Foundry in Plain English: What It Is and What It Is Not
lead: You hear the name in meetings, in the news and in job adverts, and few people explain it. This article tells you in simple words what Palantir Foundry does, what it does not do, and which questions to ask before anybody signs a contract.
theme: other
updated: 24 December 2026
photo: fiber
---
## The Short Answer

Palantir Foundry is a **data and application platform**. It brings data from many systems into one place, gives that data a shared meaning, and lets people build applications on top of it. A sister platform, AIP, adds the AI.

In its annual report for 2025, the company calls it "a central operating system" for a customer's data, logic and actions. That is the vendor's own phrase. It does not mean an operating system like Windows or Linux.

:::tip
This article is independent. SCAITECHS LTD is not a partner of Palantir. Palantir, Foundry and AIP are names and trademarks of their owner.
:::

There is a public debate about the company and some of its public projects. For example, members of the UK House of Commons debated an NHS platform on 16 April 2026. This article takes no side. A later article is planned on that debate.

## Five Parts That Work Together

The descriptions below come from Palantir's own documentation, read in December 2026. They say what the product is designed to do. They do not prove a result.

:::fig stack
{"title":"Foundry and AIP in Five Layers","alt":"Five layers, from top to bottom in the order of the work. Data integration: connect to other systems. Pipelines: prepare and join the data. Shared model, called the Ontology: assets, sites and work orders with their links. Applications: screens where people work. AI, through the second platform AIP: assistants that use the model. The result is a decision or an action by a person.","layers":[["plug","Data integration: connect to your systems","blue"],["workflow","Pipelines: prepare and join the data","teal"],["network","Shared model: assets, sites, work orders","purple"],["monitor","Applications: screens where people work","green"],["lightbulb","AI, through AIP: assistants","yellow"]],"out":["user","A person decides","And can act from the same screen"],"note":"Our own simplified drawing, based on the vendor's public documentation."}
:::

- **Data integration** means copying or reading data from other systems, such as databases, files and business applications.
- **A pipeline** is a chain of steps that runs again and again: take the data, prepare it, join it, store the result.
- **The shared model** is called the **Ontology**. Instead of tables and columns, people see things that they know: a pump, a site, a work order. The article on [the Ontology](/insights-palantir-foundry-ontology-asset-example) explains it step by step.
- **Applications** are screens that a team builds with little code or with normal code. A user can also start an action, and the platform can send the change back to another system.
- **AI** comes through a second platform, AIP, which connects language models to the data and the actions. See [Foundry and AIP](/insights-palantir-foundry-and-aip-difference).

## One Pump, Three Systems

Here is an invented example. Pump P-101 stands at Site North. The maintenance system knows its work orders. A sensor system knows its temperature. A spreadsheet knows who holds the spare parts.

:::fig flow
{"title":"Pump P-101 Before and After the Join","alt":"Invented example in three groups from left to right. Group one, the systems that stay: maintenance system with work orders, sensor system with temperature, spreadsheet with spare parts. Group two, the platform: pipelines join the data and the shared model shows one pump. Group three, the people: a planner sees one screen and approves a new work order.","groups":[{"title":"Systems that stay","icon":"server","color":"blue","items":[["wrench","Work orders"],["thermometer","Temperature"],["file-spreadsheet","Spare parts"]]},{"title":"Platform","icon":"network","color":"purple","items":[["workflow","Pipelines join the data"],["box","One pump, one record"]]},{"title":"People","icon":"users","color":"green","items":[["monitor","One screen for the planner"],["circle-check","The planner approves the work"]]}],"note":"Invented example."}
:::

The planner opens one screen and sees that the pump is hot, that a repair is late and that the part is in stock. She approves a work order, and it goes back to the maintenance system. That system remains the official record.

## What It Is Not

:::fig change
{"title":"Four Common Ideas, Corrected","alt":"Four pairs, idea on the left and correction on the right. It is a database: it is a platform that works with data from databases. It replaces the maintenance system: it normally works next to it. It cleans our data: people write the rules and correct the source. It is magic AI: it needs data, design and people.","left":"What people say","right":"What is closer to the truth","rows":[["database","It is a database","layers","A platform on top of data"],["wrench","It replaces our EAM","handshake","It can work next to it"],["filter","It cleans our data","list-checks","People write the rules"],["zap","It is magic AI","users","It needs design and people"]]}
:::

- **Not a database product, in our reading.** It stores data, but you would not normally buy it as a simple replacement for DB2, ORACLE or SQL SERVER under your applications.
- **Not a maintenance system.** An EAM or CAFM system manages assets, buildings, work orders and contracts with ready functions. Foundry gives you tools to build applications. That is a different starting point.
- **Not an automatic cleaner.** The documentation describes checks that can warn you or stop a load. Somebody must still decide what "correct" means. If two systems give the same pump two names, a person must settle it. Our article on [data quality rules as code](/insights-dq-rules-as-code) shows the idea with simple tools.
- **Not magic.** In the risk section of its annual report, Palantir says that implementation can be complex and lengthy, and that customers often need training. Other large platforms need time and training too.

## When It May Help, and When a Simpler Tool Is Enough

Start with the problem, not with the product name.

:::fig columns
{"title":"Which Size of Tool Fits the Problem?","alt":"Three columns. Reports only: one or two sources, people read and do not write back; a reporting tool such as Power BI may be enough. Move and store data: several sources and regular loads; a data factory or a lakehouse may be enough. Decide and act: many systems, shared objects and actions that go back; a platform such as Foundry may be worth a comparison.","cols":[{"title":"Read","icon":"chart-column","color":"green","fit":"A reporting tool may be enough","points":[["y","One or two sources"],["y","People need charts and lists"],["n","No action goes back"]]},{"title":"Move and store","icon":"database","color":"blue","fit":"A data platform may be enough","points":[["y","Several sources"],["y","Regular loads and history"],["-","Reports come on top"]]},{"title":"Decide and act","icon":"network","color":"purple","fit":"Compare larger platforms","points":[["y","Many systems, many teams"],["y","Actions go back to the source"],["q","Budget and skills for years"]]}],"note":"A starting point for discussion, not a rule."}
:::

A simpler tool can do a lot. Microsoft says that Power BI connects to more than 100 data sources and can combine them in one model. If you need a weekly report on late work orders, start with [a good reporting model](/insights-cafm-star-schema-power-bi). If you need to move and store data, one place to start is [Azure Data Factory and Microsoft Fabric](/insights-azure-data-factory-fabric-maximo).

Other vendors have similar tools. For a large platform, compare at least two suppliers on the same task. Your EAM or CAFM system may also have a function that nobody has switched on.

:::case
{"title":"The Platform for One Report","what":"A manager asked for a large data platform. The only clear need was a monthly list of late work orders from one system.","why":"The name was famous, and nobody had written down the decision that the data should support.","fix":"The team wrote one page: who decides, what, how often, with which data. A report in the existing tool was enough. They kept the page for the next, larger need."}
:::

## A Public Example With Two Sides

NHS England says that its Federated Data Platform is based on Foundry. Its public explanation says that data can be exported at any time, that patient record systems stay the main clinical record, and that the contract covers a move to another supplier.

The National Audit Office reported on 11 December 2026. It wrote that this NHS platform had shown some potential to support operational management, but at significantly increased cost. NHS England explains the higher spending by faster take-up than expected, the report says. The report looks at an NHS programme. It is not a test of the product.

The same report also covers electronic patient records. For digital systems in general, it calls installation only the first step: hospital trusts also need better data and the capacity to work in new ways.

The lesson for any product: ask about cost, data quality and exit at the start.

## Ask About Cost, Skills and Exit

We found no official price list, so this article gives no price. The documentation says that computing work, storage and the size of the shared model are measured. The annual report mentions subscription and usage pricing, and contracts that generally run from one to five years.

:::fig matrix
{"title":"Nine Questions Before You Sign","alt":"A table with three subjects and three questions each. Cost: what is measured; what happens if use doubles; who pays for the build and support. Skills: who builds after the supplier leaves; how long is the training; who owns the data rules. Exit: in which format do we get the data; what happens to the applications and logic; how long and how much is the move.","heads":["First question","Second question","Third question"],"rows":[{"icon":"gauge","label":"Cost","color":"blue","cells":["What exactly is measured?","What if our use doubles?","Who pays for build and support?"]},{"icon":"graduation-cap","label":"Skills","color":"teal","cells":["Who builds when the supplier leaves?","How long is the training?","Who owns the data rules?"]},{"icon":"key","label":"Exit","color":"coral","cells":["In which format do we get data?","What happens to applications and logic?","How long is a move, at what cost?"]}]}
:::

The exit question has two halves. **Data** can often leave: the documentation lists open file formats and standard interfaces. **Applications and rules** are usually harder in our view, because they were built with the tools of one platform. The shared model can be exported as a file, but another product may not understand it. Ask for a small export test during the trial.

This is not only a Palantir question. UK government guidance on cloud lock-in, updated in September 2026, says that some lock-in cannot be avoided, that missing skills are a common cause, and that a business case should include the time needed to leave.

## What the Law Says: UK, EU, World

- **United Kingdom.** Data protection law applies to personal data on any platform, including names in work orders. The cloud guidance above is written for the public sector. It is advice, not a law.
- **European Union.** The Data Act has applied since 12 September 2025. It has rules on switching between cloud services, and charges for switching end on 12 January 2027. Ask a legal adviser if and how it covers your contract.
- **Rest of the world.** Rules differ by country. Ask where the data is stored and who can see it.

For AI, see [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This is general information, not legal advice.

:::checklist
{"title":"Before the first demo","items":[["target","Write down one decision that must become better"],["database","List the systems and owners of the data"],["search","Ask if a tool that you own can do it"],["key","Put cost, skills, security and exit on the agenda"]]}
:::

## Sources

- [Palantir, Foundry platform overview, vendor documentation, read December 2026](https://palantir.com/docs/foundry/platform-overview/overview/)
- [Palantir, Foundry platform summary, vendor documentation, read December 2026](https://www.palantir.com/docs/foundry/getting-started/foundry-platform-summary-llm/)
- [Palantir, usage types, vendor documentation, read December 2026](https://palantir.com/docs/foundry/resource-management/usage-types/)
- [Palantir, annual report (Form 10-K) for the year 2025](https://investors.palantir.com/files/2025%20FY%20PLTR%2010-K.pdf)
- [National Audit Office, Digital patient records and NHS productivity, 11 December 2026](https://www.nao.org.uk/reports/digital-patient-records-and-nhs-productivity/)
- [National Audit Office, summary of the same report (PDF), December 2026](https://www.nao.org.uk/wp-content/uploads/2026/12/digital-patient-records-and-nhs-productivity-summary.pdf)
- [NHS England, Federated Data Platform contract explainer, undated, mentions the Commons debate, read December 2026](https://www.england.nhs.uk/digitaltechnology/nhs-federated-data-platform/security-privacy/contract-explainer/)
- [GOV.UK, Managing technical lock-in in the cloud, updated 3 September 2026](https://www.gov.uk/guidance/managing-technical-lock-in-in-the-cloud)
- [European Commission, Data Act explained, updated 27 November 2026](https://digital-strategy.ec.europa.eu/en/factpages/data-act-explained)
- [Microsoft Learn, Power BI overview, updated 24 March 2026](https://learn.microsoft.com/power-bi/power-bi-overview)
