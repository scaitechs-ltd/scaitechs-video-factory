---
title: The Ontology Explained With a Simple Asset Example
lead: In Palantir Foundry, the ontology turns tables into things that people know, such as a pump or a work order. This article explains it with one small invented example. You will see what to map, what to clean first, who should approve a change, and what to ask about leaving.
theme: other
updated: 24 December 2026
photo: factory
---
## Start With a Pump, Not With a Table

A planner asks, "Which open jobs does this pump have, and who is on them?" The answer sits in three tables. The planner thinks about a pump, not about joins.

An **ontology**, in Foundry, is a layer that shows data as real things and their relations. Palantir's documentation calls it an operational layer. It sits above the data sets, virtual tables and models already in the platform.

:::tip
This article is independent. SCAITECHS LTD is not a partner of Palantir. Palantir, Foundry and AIP are names and trademarks of their owner.
:::

The product facts below come from the vendor's own documentation, read in December 2026. The product can change. There is also a public debate about the company and some public projects. This article takes no side and explains only the technique.

:::fig chain
{"title":"One Pump and Its Neighbours","alt":"Invented example with five linked objects from left to right. Site North contains building B2. Building B2 contains pump P-101, which is highlighted. Pump P-101 has work order 5001. Work order 5001 is assigned to technician T-17.","items":[["map-pin","Site","North"],["building-2","Building","B2, in site North"],["droplets","Pump","P-101, in building B2"],["clipboard-list","Work order","5001, for this pump"],["user-cog","Technician","T-17, does job 5001"]],"key":2,"note":"Invented example. Each arrow is a link."}
:::

## Learn Four Words: Object, Property, Link, Action

:::fig quad
{"title":"The Four Parts of the Example","alt":"Four parts. Object: one real thing, for example pump P-101. Property: one fact about it, for example its status is running. Link: a relation between two objects, for example pump P-101 has work order 5001. Action: a controlled change, for example assign technician T-17.","items":[["box","Object","One thing: pump P-101","blue"],["list-checks","Property","One fact: status is Running","teal"],["cable","Link","A relation: P-101 has job 5001","yellow"],["zap","Action","A controlled change: assign T-17","coral"]],"note":"Invented example."}
:::

You define the **type** once: "a pump has a number, a name and a status". Each real pump is then one object of that type.

If you know tables, you know half of it already. Think of a data set as the object type, a row as the object, a column as the property, and a join as the link. The fourth part, the action, has no simple twin in a table.

## Map the Source Tables, One by One

Our invented maintenance system has five tables. This is the mapping on one page.

| Source table | Key of the object | Object type | Properties | Link |
|---|---|---|---|---|
| `SITES` | `SITE_CODE` | Site | Name, region | None |
| `BUILDINGS` | `SITE_CODE` + `BLDG_NO` | Building | Name, floors | To Site |
| `EQUIPMENT` | `SITE_CODE` + `EQUIP_NO` | Pump | Name, status | To Building |
| `JOBS` | `JOB_NO` | Work order | Status, due date | To Pump |
| `STAFF` | `TECH_ID` | Technician | Name, team | From Work order |

Three details matter:

- `EQUIPMENT` also holds fans and boilers. Filter the pumps into their own data set first, or create a wider type called Asset. The documentation says that one data source can back only one object type.
- `EQUIPMENT` must also hold `BLDG_NO`, and `JOBS` must hold `SITE_CODE`, `EQUIP_NO` and `TECH_ID`. Without them, there is nothing to build the links from.
- Technician names are personal data, on any platform. Load only what the planner needs, and decide who may see it. See [AI at Work and the Law](/guides-ai-at-work-laws-uk-eu-world).

Write the meaning too. Does "closed" mean that the work is done, or that the cost is approved? A mapping without this answer only moves the confusion. A [single source for mappings](/insights-dq-mapping-single-source) helps.

## Know What Is Different From Other Models

This comparison is our own reading, not a statement by Palantir.

:::fig matrix
{"title":"Four Models, Four Different Jobs","alt":"Table comparing four models. A database data model stores records correctly; it has tables and keys; applications change the data. A star schema helps people to count and compare; it has facts and dimensions; it is normally only read. A knowledge graph connects facts and meaning; it has nodes and relations; changes depend on the tool. The Foundry ontology helps people to see and act; it has objects, links and actions; changes go through actions.","heads":["Data model","Star schema","Knowledge graph","Foundry ontology"],"rows":[{"icon":"target","label":"Main job","color":"blue","cells":["Store records correctly","Count and compare","Connect facts and meaning","See things and act"]},{"icon":"boxes","label":"Parts","color":"teal","cells":["Tables and keys","Facts and dimensions","Nodes and relations","Objects, links, actions"]},{"icon":"pencil","label":"Changes","color":"purple","cells":["By applications","Normally read only","Depends on the tool","Through actions"]}],"note":"Our own simplified view, not the vendor's."}
:::

**Star schema.** Microsoft's guidance divides the tables into two groups. Dimensions describe things and let you filter and group. Facts record events and let you add up. This is good for "How many pump jobs were late last month?" The ontology is better for "Show me this pump and let me assign somebody." You may need both. See our [star schema for CAFM](/insights-cafm-star-schema-power-bi).

**Knowledge graph.** This is the wider idea. A well-known survey by 18 researchers describes it as a graph: the nodes are things and the edges are relations between them.

"Ontology" is also an older word in this field. OWL 2, a W3C standard with a second edition from 2012, is a language for ontologies with a formal meaning, so software can draw logical conclusions. Foundry uses the same word for a product layer. Do not assume that one works like the other, or that they exchange files.

## Put Keys, Duplicates and Owners Right First

A friendly screen does not repair weak data. It shows the weakness to more people.

- **Keys.** The vendor's guide wants a primary key that is unique and stays the same at each build. If it changes, user edits can be lost and links can disappear. So do not use a row number or a random value.
- **Duplicates.** In the newer object storage, repeated keys make the build fail. In the older one, the update can look successful and still cause surprises.
- **Owners.** This is our advice, not a product rule: give each object type one named person who decides what it means.

This query finds equipment that shares a key. An empty result is what you want.

```
SELECT SITE_CODE, EQUIP_NO, COUNT(*) AS ROWS_FOUND
FROM EQUIPMENT
GROUP BY SITE_CODE, EQUIP_NO
HAVING COUNT(*) > 1;
```

It does not find one real pump with two different numbers. A person who knows the site must help there. Read more on [who decides about data](/insights-dq-stewardship-decisions).

:::case
{"title":"Two Pumps With One Number","what":"A team used EQUIP_NO alone as the key. Site North and site South both had a pump P-101.","why":"The number was unique only inside each site. Nobody had asked the site teams.","fix":"They joined the site code and the number into one key, ran the duplicate query again, and named an owner for the pump list."}
:::

## Decide Who Approves an Action That Writes Back

A new job, 5002, has no technician yet. An action can change that. "Write back" can mean two things, so ask which one is meant:

1. The change is saved in Foundry only.
2. The change is also sent to the maintenance system.

For the second case, Foundry can call the other system through a webhook, which is an automatic message from one system to another.

:::fig steps
{"title":"Assign a Technician, Step by Step","alt":"Invented design in five steps. First, the planner selects job 5002 and technician T-17. Second, the rules check the planner's group and that the technician is active. Third, the supervisor approves; this step is highlighted as a team decision. Fourth, the maintenance system receives the change. Fifth, the ontology shows the new technician.","items":[["user","Planner picks job and person"],["shield-check","Rules check group and status"],["user-cog","Supervisor approves"],["server","Maintenance system is updated"],["box","Ontology shows the change"]],"hot":2,"hotlabel":"Your decision","cols":5,"note":"Invented design, not a standard product flow."}
:::

**Who may press the button?** Foundry has "submission criteria": conditions that must be true before an action is accepted. For example, the user belongs to the planners' group.

**Is there a second yes?** We read three of the vendor's pages, on submission criteria, action permissions and approvals. None describes a second person who approves a normal action. We cannot confirm that no such function exists, so ask the supplier. If you want one, design it, for example as a separate "approve" action for supervisors, and test it. Keep a record of who approved what, and when.

**What if one side fails?** With the "writeback" type of webhook, the outside system is called first. If that call fails, nothing changes in Foundry. The opposite can still happen: the call succeeds, then the Foundry change fails. Plan a daily [reconciliation](/insights-dq-reconciliation-automation).

:::warn
**An edit can hide newer source data.** By default, a property that a user edited keeps the user's value, even when the source changes later. In the newer object storage, another setting lets the most recent value win. It needs a time stamp in the source. Choose for each data source, and write down why.
:::

## Weigh the Pros and Cons

:::fig columns
{"title":"What You Gain and What It Costs","alt":"Two columns. Good reasons: people see things they know; one meaning is shared by many screens; changes follow set rules. Reasons for care: keys and owners need work first; a second copy of data needs reconciliation; the rules and screens are hard to move to another product.","cols":[{"title":"Good reasons","icon":"circle-check","color":"green","fit":"Many systems, daily decisions","points":[["y","People see things they know"],["y","Many screens share one meaning"],["y","Changes follow set rules"]]},{"title":"Reasons for care","icon":"triangle-alert","color":"coral","fit":"One system, only reports","points":[["n","Keys and owners need work first"],["n","Two places must stay equal"],["n","Rules and screens are hard to move"]]}]}
:::

If you have one maintenance system and need only reports, a good star schema may be enough. Other products use the word "ontology" too, so compare what each one really does.

Ask the supplier for a written price for users, computing, storage, support and exit. We give no figure here.

## Ask What You Can Take With You

:::fig matrix
{"title":"What Can Leave, and What to Test","alt":"Table with three rows. Data: the vendor describes open formats such as Parquet; test a full export with keys. User edits: a materialised data set joins source data and edits; check that the edits are inside. Definitions: the ontology schema exports as JSON; keep your own mapping, because the format may change.","heads":["What the vendor describes","What you should test"],"rows":[{"icon":"database","label":"Data","color":"blue","cells":["Open formats, such as Parquet","A full export, with keys"]},{"icon":"pencil","label":"User edits","color":"teal","cells":["A data set with source and edits","Are all edits inside?"]},{"icon":"file-code","label":"Definitions","color":"purple","cells":["A JSON file of the schema","Can others read it?"]}],"note":"Vendor documentation, read in December 2026."}
:::

The JSON file is useful, but Palantir warns that its structure may change. The export page speaks about the schema. It does not say whether screens, functions or permissions are included. Another page says that the parts of the ontology can also be read through a programming interface. Plan as if you must rebuild those, and ask for the answer in writing.

The best exit plan is simple: keep the mapping table, the meanings and the approval rules in your own documents. They are worth keeping with any product. Our [data handover example](/insights-scenario-fm-contract-exit-data-handover) shows how to prepare.

:::checklist
{"title":"Before you build the first object","items":[["key","Each key is unique and stable"],["users","Each object type has an owner"],["book-open","Each status has a written meaning"],["shield-check","Each action has an approver"],["download","A test export has worked"]]}
:::

For the wider picture, read [Foundry in plain English](/insights-palantir-foundry-in-plain-english) and [the difference between Foundry and AIP](/insights-palantir-foundry-and-aip-difference).

## Sources

Palantir's pages are the vendor's own description and show no update date. They were read on 23 December 2026.

- [Palantir, Ontology overview](https://palantir.com/docs/foundry/ontology/overview/)
- [Palantir, Ontology core concepts](https://palantir.com/docs/foundry/ontology/core-concepts/)
- [Palantir, Create an object type](https://palantir.com/docs/foundry/object-link-types/create-object-type/)
- [Palantir, Submission criteria for actions](https://palantir.com/docs/foundry/action-types/submission-criteria/)
- [Palantir, Permissions for actions](https://palantir.com/docs/foundry/action-types/permissions/)
- [Palantir, Approvals overview](https://palantir.com/docs/foundry/approvals/overview/)
- [Palantir, Webhooks in actions](https://palantir.com/docs/foundry/action-types/webhooks/)
- [Palantir, How user edits are applied](https://palantir.com/docs/foundry/object-edits/how-edits-applied/)
- [Palantir, Materializations](https://palantir.com/docs/foundry/object-edits/materializations/)
- [Palantir, Export, edit and import an Ontology](https://www.palantir.com/docs/foundry/ontology-manager/export-import/)
- [Palantir, Interoperability](https://www.palantir.com/docs/foundry/architecture-center/interoperability)
- [Microsoft Learn, Star schema guidance for Power BI, 30 December 2024](https://learn.microsoft.com/en-gb/power-bi/guidance/star-schema)
- [Hogan and 17 others, Knowledge Graphs, survey, version of 11 September 2021](https://arxiv.org/abs/2003.02320v6)
- [W3C, OWL 2 overview, second edition, 11 December 2012](https://www.w3.org/TR/owl2-overview/)
