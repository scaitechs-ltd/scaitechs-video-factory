---
title: Maximo, CAFM and Foundry: Ways to Connect Them, Pros and Cons
lead: Your maintenance system holds the work orders, and somebody wants them in Palantir Foundry. This article compares four ways to connect the two, shows who should own each record, explains the risks of writing back, and lists the licence questions to ask before you build.
theme: other
updated: 24 December 2026
photo: network
---
## First Decide What Must Travel, and Where

An asset system such as IBM Maximo, or a CAFM system such as MRI Evolution, runs the daily work: assets, jobs and people. Palantir Foundry joins data from many systems and lets teams build applications on it. If you are new to it, read [Foundry in plain English](/insights-palantir-foundry-in-plain-english) first.

:::tip
This article is independent. SCAITECHS LTD is not a partner of Palantir. Palantir, Foundry and AIP are names and trademarks of their owner.
:::

In our invented example, pump P-101 stands at Site North, and job 5001 is open. A planner wants to see the pump, its jobs and its sensor values on one screen.

- **Reading only:** data goes from the maintenance system to Foundry. This is the simpler case.
- **Writing back:** a decision in Foundry changes job 5001 in the maintenance system. This needs more care, more tests and perhaps more licences.

The product facts are the vendors' own descriptions, read in December 2026. Check them in your own system. There is also a public debate about Palantir and some public projects, and we take no side.

## Four Ways to Connect

:::fig columns
{"title":"Four Ways, Four Different Costs","alt":"Four columns. Files: simple and easy to check, but late. Database link: good for large volumes, but it skips the business rules and is for reading only. API: uses the rules and rights of the application, but large extracts are slow. Events: fast and only what changed, but there are more parts to watch.","cols":[{"title":"Files","icon":"files","color":"green","fit":"Daily or weekly data","points":[["y","Simple, easy to check"],["n","Always some hours old"]]},{"title":"Database link","icon":"database","color":"blue","fit":"Large volumes, reading only","points":[["y","History and big tables"],["n","No business rules"]]},{"title":"API","icon":"plug","color":"purple","fit":"Few records, writing back","points":[["y","Rules and rights apply"],["n","Slow for large extracts"]]},{"title":"Events","icon":"zap","color":"yellow","fit":"Fast news of a change","points":[["y","Only what changed"],["n","More parts to watch"]]}],"note":"Our general view. Measure with your own volumes."}
:::

**Files.** The maintenance system writes a file, and Foundry collects it. Both sides can keep a copy, so a problem is easy to study. Agree what happens when a file is late, empty or sent twice.

**Database link.** Foundry reads tables or, better, prepared views. Use a copy of the database if you can, so that a heavy query does not slow down the users. A new version of the application can change the tables, so test the link at each upgrade. A variant, **change data capture**, reads the changes from the log of the database.

**API.** An API is a door for programs. One system asks, and the other answers. The application normally checks the rights and the rules, as it does for a person. Test this with your own set-up.

**Events.** When a job changes, the maintenance system sends a message. The receiver must handle messages that arrive twice or in the wrong order.

Many teams mix them: a bulk load for history, then events or an API for the changes. Our article on [choosing an integration approach](/insights-integration-approach-decision) helps you to compare.

## What the Vendors Document

:::fig matrix
{"title":"What Each Vendor Describes","alt":"Table with four ways and three products. Files: Maximo exports and imports files; MRI Evolution lists CSV and XML; Foundry lists SFTP and other file sources. Database: Maximo has interface tables, and IBM's SaaS page describes optional read-only access; for MRI Evolution ask the supplier; Foundry lists DB2, ORACLE and SQL SERVER. API: Maximo has REST and SOAP; MRI Evolution lists SOAP; Foundry lists REST APIs and webhooks. Events: Maximo has queues and Kafka; for MRI Evolution ask the supplier; Foundry lists Kafka and other streams.","heads":["IBM Maximo","MRI Evolution","Foundry"],"rows":[{"icon":"files","label":"Files","color":"green","cells":["Export and import","CSV and XML","SFTP and others"]},{"icon":"database","label":"Database","color":"blue","cells":["Interface tables","Ask the supplier","DB2, ORACLE, SQL SERVER"]},{"icon":"plug","label":"API","color":"purple","cells":["REST and SOAP","SOAP is listed","REST and webhooks"]},{"icon":"zap","label":"Events","color":"yellow","cells":["Queues and Kafka","Ask the supplier","Kafka and others"]}],"note":"Public pages, read in December 2026. Your version may differ."}
:::

**Is there a ready connector for Maximo?** In the two Palantir lists that we read, we did not find Maximo by name. This does not prove that none exists, so ask. The lists do name the databases that Maximo can run on. Automatic setup of loads and of the shared model, called HyperAuto, is described for SAP only.

**Change data capture** is documented for DB2, ORACLE and SQL SERVER. It must be switched on in the source database. It starts from now: the history needs a separate load.

**Maximo as a service.** IBM's page for its SaaS offering describes read-only database access through an optional private network (VPN). Ask what your own contract includes.

**MRI Evolution.** The supplier's entry in the UK government's G-Cloud 15 catalogue says that an API with documentation exists, and that there is no API test environment. The entry is general, so your own contract may differ. Ask how you can test safely.

## Give Every Record One Master

The **master** is the system where a value may be changed. All the others hold a copy. Without this rule, two people correct the same pump in two places, and nobody knows which value is correct.

:::fig quad
{"title":"Who Is the Master in the Pump Example?","alt":"Invented example with four kinds of data. Pump and location: the master is the maintenance system, and Foundry shows a copy. Job status: the master is the maintenance system, and Foundry may ask for a change. Sensor values: the master is the sensor system. Risk score: it is calculated in Foundry, which is its master.","items":[["droplets","Pump and location","**Maintenance system.** Foundry shows a copy","blue"],["clipboard-list","Job status","**Maintenance system.** Foundry may ask for a change","teal"],["thermometer","Sensor values","**Sensor system.** Others show a copy","purple"],["gauge","Risk score","**Foundry.** It is calculated there","coral"]],"note":"Invented example. Your own list may be different."}
:::

Decide this for each field, not only for each table, and write it down. Then compare both sides every day. See [automatic reconciliation](/insights-dq-reconciliation-automation).

## Write Back Only Through the Front Door

:::fig lanes
{"title":"Two Routes to Change Job 5001","alt":"Two routes from Foundry to the maintenance system. Allowed: through the API, where the rules, rights and history of the application apply. Not allowed: straight into the database tables, where the rules are skipped and the damage is hard to repair.","left":"Foundry","right":"Maintenance system","lanes":[["Approved action","purple","API","green",1,"Rules, rights and history apply"],["Table export","purple","Tables","red",0,"Rules are skipped"]]}
:::

Foundry can send rows to an outside database. For a maintenance system, this is the dangerous route. The application may not see the change, so its checks do not run. This is true for any tool that writes into the tables, not only for Foundry. Interface tables made for this purpose are a different case.

Four risks need an answer before the first test:

- **Half a change.** One side succeeds and the other fails. Palantir describes a "writeback" webhook that calls the outside system first. If this call fails, nothing changes in Foundry. The opposite can still happen: the call works, then the Foundry change fails. A "side effect" webhook runs after the change in Foundry, and the user does not see an error if it fails.
- **Sent twice.** After a timeout, nobody knows if the first message arrived. Give each request its own number.
- **A loop.** A change goes to Maximo, comes back as an event and starts again. Mark the origin of each change.
- **A lost name.** All changes appear under one technical user. Send the name of the person who approved, if your privacy rules allow it.

If an AI assistant suggests the change, let a person approve it, as explained in [Foundry and AIP](/insights-palantir-foundry-and-aip-difference). A status on a screen does not prove that a pump is safe to work on. A competent person decides that on site.

:::case
{"title":"The Shortcut Into the Tables","what":"A team wrote a new job status straight into the maintenance database. It was fast, and the test looked good.","why":"The application did not see the change. The history had no entry, and the closing checks did not run.","fix":"They stopped the writing, compared both systems and corrected the jobs through the application. Then they used the API, for one status only, with a supervisor's approval."}
:::

A good example, also invented: another team only read data for three months. They compared the number of open jobs each morning. They added one write-back action only after the two sides had agreed for four weeks.

## Ask Each Supplier About Licences

One technical account can stand for many people. Suppliers often look at the people behind it. This is called [indirect access](/insights-licence-integrations-indirect-access).

IBM's licensing guide for Maximo Application Suite 9.1 gives a useful picture. This is our short summary, not a licence opinion:

- Taking data out only for reporting, with no updates back, needs no user licence.
- People who use another application to update work orders or assets that Maximo owns need a licence.

The guide has exceptions, for example when another system is the master and only sends copies to Maximo. So the step from reading to writing back can change the bill. We did not check version 9.2: read the guide for your own version, and ask IBM in writing.

| Supplier | Questions to ask in writing |
|---|---|
| Maintenance system | Who counts if Foundry only reads? Who counts if it writes? Is a database link allowed and supported? |
| Database | Does our licence allow access from another product? Does change data capture need an extra option? |
| Palantir | How are loads, storage and computing measured? What does a load every five minutes cost, compared with one a day? |
| Partner or integrator | Who repairs the link after an upgrade, and how fast? |

## When Not to Connect at All

- **A contract or a security rule says no.**
- **One system, one report.** A reporting tool, or a ready function in the CAFM system, may be enough.
- **The data is not ready.** First repair the keys: see [checks and lineage](/insights-palantir-foundry-pipelines-checks-lineage).
- **The system will be replaced soon.** Wait, or use simple files.
- **No decision will change.** If nobody can say who will act differently, do not start.

## What the Law Says: UK, EU, World

- **United Kingdom.** The UK GDPR applies when work orders hold names. Send only the fields that you need.
- **European Union.** The EU GDPR applies to personal data. The Data Act, which has applied since 12 September 2025, has rules on switching cloud services. Switching charges must end on 12 January 2027.
- **Rest of the world.** Rules differ. Ask in which country each copy is stored.

More dates are in [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This is general information, not legal advice.

:::checklist
{"title":"Before you build the link","items":[["target","One decision that must become better"],["key","One master for each field"],["shield-check","Reading first, no writing into tables"],["file-text","Licence answers and an owner in writing"]]}
:::

## Sources

The vendors' own descriptions, mostly undated, read on 23 December 2026.

- [Palantir, Source types](https://palantir.com/docs/foundry/data-integration/source-type-overview/)
- [Palantir, Other source types](https://palantir.com/docs/foundry/available-connectors/other-source-types/)
- [Palantir, Data Connection core concepts](https://www.palantir.com/docs/foundry/data-connection/core-concepts/index.html)
- [Palantir, Change data capture](https://palantir.com/docs/foundry/data-integration/change-data-capture/)
- [Palantir, Webhooks in actions](https://palantir.com/docs/foundry/action-types/webhooks/)
- [IBM Docs, Integrating data with external applications](https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mif.doc/gp_intfrmwk/c_if_overview.html)
- [IBM, Maximo and TRIRIGA SaaS, security and database access](https://www.ibm.com/docs/en/SSDKWV/files/c_security.html)
- [IBM, Licensing guide for Maximo Application Suite 9.1 (PDF)](https://www.ibm.com/docs/en/SSRHPA_cd/pdf/mas_licensing_91.pdf)
- [UK Digital Marketplace, MRI Evolution, G-Cloud 15 entry written by the supplier](https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/231765895062207)
- [European Commission, Data Act explained, updated 27 November 2026](https://digital-strategy.ec.europa.eu/en/factpages/data-act-explained)
