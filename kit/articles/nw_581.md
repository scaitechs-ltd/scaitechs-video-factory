---
title: Pipelines, Checks and Lineage: Trust the Data Before the AI
lead: An AI assistant can give a clear and polite answer from wrong data. This article shows how Palantir Foundry moves data, tests it and shows where it came from. You will also see which rules to write first, who should own them, and when a simpler tool is enough.
theme: other
updated: 24 December 2026
photo: fiber
---
## A Good Sentence From a Bad Table

Here is an invented example. A manager asks an AI assistant, "How many open jobs does pump P-101 have?" It answers, "None." The sentence is perfect. The answer is wrong, because last night only half of the work orders arrived.

The assistant did not break. The load did, and nobody saw it. Three things help to prevent this:

- **A pipeline** moves and prepares the data, in the same way every time.
- **A check** tests the data against a rule.
- **Lineage** shows where a value came from, and what depends on it.

:::tip
This article is independent. SCAITECHS LTD is not a partner of Palantir. Palantir, Foundry and AIP are names and trademarks of their owner.
:::

The product facts come from Palantir's own documentation, read in December 2026. They are the vendor's description, so check them in your own system. There is also a public debate about the company and some public projects. We take no side here.

## Follow One Pump Through the Pipeline

:::fig steps
{"title":"From the Source System to the AI","alt":"Invented example with five steps. First, copy the work orders from the maintenance system. Second, clean the codes and the dates. Third, check the rules; this step is highlighted as the gate. Fourth, join the jobs to pump P-101. Fifth, people and the AI read the result.","items":[["download","Copy the work orders"],["filter","Clean codes and dates"],["shield-check","Check the rules"],["git-merge","Join jobs to pump P-101"],["users","People and AI read it"]],"hot":2,"hotlabel":"The gate","cols":5,"note":"Invented example."}
:::

In Foundry, the main tool for this is **Pipeline Builder**. The vendor describes a drawing board with forms, made for people who write code and people who do not. A pipeline can end in a clean table. It can also feed the **Ontology**, the shared model of pumps, sites and jobs. Our [simple asset example](/insights-palantir-foundry-ontology-asset-example) explains that model.

Our advice for any tool: keep the raw copy as it arrived, and clean it in a later step. If a rule was wrong, you can run the steps again.

## Choose: Stop the Load, or Send a Warning

The documentation describes two kinds of checks, and the difference matters.

:::fig columns
{"title":"Two Kinds of Checks","alt":"Two columns. Data expectation: a rule tested while the data is being built; it can stop the job, or let it continue with a warning; example, no work order without a pump. Health check: a watch on data and schedules, normally after the job; it sends messages in the platform and by email; example, no new data for 26 hours.","cols":[{"title":"Data expectation","icon":"shield-check","color":"coral","fit":"Tested during the job","points":[["y","Can stop the job"],["y","Or continue with a warning"],["-","Example: every job has a pump"]]},{"title":"Health check","icon":"activity","color":"blue","fit":"Normally looks after the job","points":[["y","Sends a message or an email"],["n","Most need a finished job first"],["-","Example: no new data for 26 hours"]]}],"note":"Based on the vendor's documentation, December 2026. Examples are ours."}
:::

A **data expectation** is a rule on the data that goes into a step or comes out of it. The team decides what happens when it fails: stop, or go on with a warning. If a rule on the incoming data stops the job, only the new result is not made. The incoming table is already there.

A **health check** watches the status, age, size, content or structure of the data. The vendor says that most of these need a finished job before they can give a result. So use a health check as the alarm, and a data expectation as the gate.

How do you choose? Ask one question: "What is worse, old data or wrong data?" If wrong data could send a person to the wrong pump, stop. If a phone number is missing, a warning may be enough. Work on a real pump still needs the site's own safety checks by a competent person.

:::warn
**Ask what readers see after a stop.** Do screens and AI assistants keep yesterday's data, and do they show its date? The pages that we read do not explain this clearly. Test it with one failed load before you go live.
:::

## Write Five Rules First

The vendor's own guide warns that too many checks create noise. These five are our starting point for the invented example.

| Rule | Plain words | If it fails |
|---|---|---|
| Unique key | One row for each site and job number | Stop |
| Known parent | Every job belongs to a known pump | Stop |
| Complete load | The number of rows matches the source, within an agreed margin | Stop |
| Allowed values | The status is on the agreed list | Warn |
| Fresh data | The newest row is less than 26 hours old | Warn |

This query tests the second rule. An empty result is what you want.

```
SELECT J.JOB_NO, J.SITE_CODE, J.EQUIP_NO
FROM JOBS J
LEFT JOIN EQUIPMENT E
  ON E.SITE_CODE = J.SITE_CODE AND E.EQUIP_NO = J.EQUIP_NO
WHERE E.EQUIP_NO IS NULL;
```

Two details from the documentation are easy to miss:

- **"Updated" does not always mean "new".** An update that carries no data still counts, so an old table can look fresh. For the input tables, the guide advises a setting that ignores empty updates.
- **A new name is a new check.** If you rename an expectation, its history and its alarm settings are lost.

Not every rule needs 100%. The UK Government Data Quality Framework asks what is good enough for a purpose. In its example, about dates of birth, the target could be 98%. That is an example, not a standard for your data. See [data quality rules as code](/insights-dq-rules-as-code).

## Use Lineage in Both Directions

Lineage is a map. Each line says, "This was made from that."

:::fig chain
{"title":"One Map, Two Questions","alt":"Invented example with four boxes from left to right. Maintenance system: holds the jobs. Clean jobs table: codes and dates corrected; this box is highlighted. Pump view: jobs joined to pumps. AI answer: number of open jobs. Reading to the left answers where a number comes from. Reading to the right answers what is affected by a change.","items":[["server","Maintenance system","Holds the jobs"],["table","Clean jobs","Codes corrected"],["droplets","Pump view","Jobs and pumps joined"],["message-circle","AI answer","Number of open jobs"]],"key":1,"good":"Read left: where does it come from?","bad":"No map: nobody knows what a change breaks","note":"Invented example. Read right to see what a change affects."}
:::

- **To the left:** the number looks wrong. Which step, and which source, made it?
- **To the right:** we want to change a status code. Which tables and screens will notice?

Foundry has an application for this, called **Data Lineage**. The vendor says that you can open the tables before and after a data set, see its columns, its last build and the code behind it. Colours can show tables that are out of date.

A map has limits. It shows the way that the data took. It does not say that the data is true. Copies outside the platform, such as a spreadsheet sent by email, may not be on the map at all.

## Let People Own the Rules

A tool can run a rule every night. It cannot decide what "closed" means. The same UK framework advises finding the root cause and correcting it as close to the source as possible.

:::fig matrix
{"title":"Who Does What When a Check Fails","alt":"Three roles with a task before and a task after a failed check. Data owner: agrees the rule and the target; decides if the data can be used. Pipeline team: builds and tests the check; finds the step that failed. Source team: knows how data is entered; corrects the record in the source.","heads":["Before","When it fails"],"rows":[{"icon":"user-cog","label":"Data owner","color":"purple","cells":["Agrees the rule and target","Decides: use it or wait"]},{"icon":"workflow","label":"Pipeline team","color":"blue","cells":["Builds and tests the check","Finds the step that failed"]},{"icon":"wrench","label":"Source team","color":"teal","cells":["Knows how data is entered","Corrects it in the source"]}],"note":"Our suggestion, not a product function."}
:::

Every alarm needs one name, not a mailbox that nobody reads. See [who decides about data](/insights-dq-stewardship-decisions).

:::case
{"title":"The Quiet Alarm","what":"An AI assistant told planners that a site had no late jobs. One table had been empty since Friday.","why":"The check had worked. Its warning went to a shared mailbox, together with 200 others.","fix":"The team kept five checks, made the empty table stop the load, gave each alarm to one person, and showed the date of the data next to every AI answer."}
:::

A good example, also invented: a second team wanted to change one status code. First they read the map to the right, found two reports and one assistant, and tested all three.

## Weigh It, and Look at Simpler Tools

**In favour:** in the vendor's description, moving, testing and mapping sit in one platform, close to the applications and the AI. **To weigh:** the pipelines and rules are built with the tools of one supplier, and a later move can mean building them again.

The three ideas are not special to Foundry. dbt has data tests. OpenLineage is an open project for lineage information. For one source and a few reports, a scheduled query and a page of notes may do the job.

We give no price. Ask the supplier:

1. How is the computing for pipelines and checks measured?
2. Can we export the rules and the lineage, and in which format?
3. Who writes new rules when the project team has left?

## What the Law and Guidance Say: UK, EU, World

- **United Kingdom.** The UK GDPR covers personal data in a pipeline too, such as a technician's name in a work order. Lineage can help you find where that name went. The guidelines on making government datasets ready for AI, published on 19 January 2026, recommend lineage and automatic quality monitoring. They are written for the public sector and are guidance, not a law.
- **European Union.** The EU GDPR applies to personal data. In the AI Act, most duties for stand-alone high-risk systems start on 2 December 2027. For AI in certain regulated products, the date is 2 August 2028.
- **Rest of the world.** Rules differ by country.

Read on 23 December 2026. More dates are in [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world). This is general information, not legal advice.

:::checklist
{"title":"Before an AI reads your data","items":[["list-checks","Five rules are written and have an owner"],["shield-check","You know which rules stop the load"],["bug","You broke one load on purpose, as a test"],["route","You can follow one number back to its source"],["calendar","Every answer shows the date of the data"]]}
:::

New to the subject? Start with [Foundry in plain English](/insights-palantir-foundry-in-plain-english), then read [Foundry and AIP](/insights-palantir-foundry-and-aip-difference).

## Sources

Palantir's pages are the vendor's own description and show no update date. They were read on 23 December 2026.

- [GOV.UK, Government Data Quality Framework: guidance, 3 December 2020, updated 7 January 2026](https://gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance)
- [GOV.UK, Guidelines for making government datasets ready for AI, 19 January 2026, read in part](https://www.gov.uk/government/publications/making-government-datasets-ready-for-ai/guidelines-and-best-practices-for-making-government-datasets-ready-for-ai)
- [Palantir, Pipeline Builder overview](https://palantir.com/docs/foundry/pipeline-builder/overview)
- [Palantir, Define data expectations](https://palantir.com/docs/foundry/maintaining-pipelines/define-data-expectations/)
- [Palantir, Health checks overview](https://www.palantir.com/docs/foundry/data-health/overview)
- [Palantir, Types of checks](https://www.palantir.com/docs/foundry/health-checks/check-types)
- [Palantir, Recommended health checks](https://palantir.com/docs/foundry/maintaining-pipelines/recommended-health-checks/)
- [Palantir, Data Lineage overview](https://www.palantir.com/docs/foundry/data-lineage/overview/)

For further reading:

- [dbt, Add data tests](https://docs.getdbt.com/docs/build/data-tests)
- [OpenLineage, documentation](https://openlineage.io/docs/)
