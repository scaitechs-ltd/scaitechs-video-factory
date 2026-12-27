---
title: Where Should Maximo Application Suite 9.2 Run? Self-Managed, ARO, ROSA or as a Service
lead: A managed OpenShift is not a managed Maximo. This guide shows who does the work in each option, which conditions to check before you score anything, and how to give a steering group a decision that it can understand, test and defend.
theme: maximo
photo: network
---
## Know the Four Places It Can Run

Maximo Application Suite runs only on Red Hat OpenShift, the platform that runs its programs in containers. The suite is the same software everywhere. What changes is who runs each layer, and what you may change.

:::fig columns
{"title":"Four Options and Who They Suit","alt":"Four options. Your data centre: your OpenShift on your hardware, for strict data location rules and a strong platform team. Cloud servers: your OpenShift on virtual machines, for full control in the cloud. Managed OpenShift, ARO on Azure or ROSA on AWS: for most cloud projects, with less cluster work. As a Service: IBM runs everything, for light customisation and a small IT team.","cols":[{"title":"Data centre","icon":"building","color":"navy","fit":"You run all of it","points":[["-","Strict data location rules"],["-","Existing OpenShift"],["-","Strong platform team"]]},{"title":"Cloud servers","icon":"server","color":"sky","fit":"You run OpenShift","points":[["-","Cloud with full control"],["-","Needs a managed service cannot meet"]]},{"title":"Managed","icon":"cloud-cog","color":"green","fit":"ARO or ROSA","points":[["-","Most cloud projects"],["-","Less cluster work"]]},{"title":"As a Service","icon":"cloud","color":"purple","fit":"IBM runs it","points":[["-","Light customisation"],["-","Few local integrations"],["-","Small IT team"]]}]}
:::

**ARO** is Azure Red Hat OpenShift, run by Microsoft and Red Hat. **ROSA** is Red Hat OpenShift Service on AWS, the equivalent run with AWS. Microsoft names ARO as the preferred platform for the suite on Azure, and self-managed OpenShift only where ARO cannot meet a need. Red Hat publishes a guide for the suite on ROSA.

Your own data centre also means replacing hardware. You need storage for single-writer and shared volumes too. This is often OpenShift Data Foundation, which needs extra capacity on at least three nodes. They can be separate nodes or shared workers.

You can move later, because the suite, its data and its configuration travel. Keep custom resources in version control, and make sure that customisations can be built from source.

## Draw the Line Between Their Work and Yours

:::fig matrix
{"title":"Who Does the Work?","alt":"Table of six layers and three options. Machines and network: you when self-managed; the provider with managed OpenShift, but you design the network; IBM as a Service. Cluster upgrades: you; provider and Red Hat, you schedule; IBM. Suite updates: you; you; IBM. Database, MongoDB, Kafka and backups: you; you; IBM. Certificates and monitoring: you; you; shared. Maximo configuration and data: you in all three.","heads":["Self-managed","Managed OpenShift","As a Service"],"rows":[{"icon":"server","label":"Machines, network","color":"navy","cells":["You","Provider; you design the network","IBM"]},{"icon":"layers","label":"Cluster upgrades","color":"blue","cells":["You","Provider and Red Hat; you schedule","IBM"]},{"icon":"refresh-cw","label":"Suite updates","color":"teal","cells":["You","**You**","IBM"]},{"icon":"database","label":"Databases, backups","color":"green","cells":["You","**You**","IBM"]},{"icon":"key","label":"Certificates, monitoring","color":"purple","cells":["You","**You**","Shared"]},{"icon":"settings","label":"Maximo setup, data","color":"coral","cells":["You","You","You"]}]}
:::

A managed OpenShift service runs the machines and the cluster. It does not install the suite, apply its updates, back up its database or answer for a failed cron task. The databases include MongoDB and Kafka.

:::fig bars
{"title":"Monthly Hours for Your Team","alt":"Bar chart of invented monthly hours. Self-managed: 130 hours, made of 60 for the cluster, 40 for the suite and 30 for the database. Managed OpenShift: 85 hours, made of 15, 40 and 30. As a Service: 5 hours, all for the suite.","items":[["Self-managed",130,"130 h"],["Managed OpenShift",85,"85 h"],["As a Service",5,"5 h"]],"why":"Managed OpenShift cuts cluster work from 60 to 15 hours. Suite and database stay at 70.","note":"Illustrative figures for cluster, suite and database work."}
:::

If a business case shows less suite and database work with a managed OpenShift, ask which layer it expects to disappear.

:::warn
**“As a Service” does not mean “no project”.** Direct database access for other tools, some custom Java, and files dropped on your servers all need a different design. IBM applies updates on its own schedule, and your tests must follow it.
:::

## Keep the Database Decision Separate

Where OpenShift runs is one decision, usually for the platform team. Which database engine Manage uses is another, usually for the database team. They have different costs and risks. Score them separately, then combine them.

One fact links them. The upgrade keeps your database engine, so a move to DB2 is a project with its own time plan. See the database guides for [Azure](/insights-mas92-maximo-database-azure) and [AWS](/insights-mas92-maximo-database-aws).

## Remove the Options That Cannot Work

A constraint is a condition that an option passes or fails. Check constraints first, and score only the options that pass all of them.

| Pass or fail | Who confirms it |
|---|---|
| Data may be hosted in this region and country | Data protection officer |
| Every integration is reachable, fast enough | Network architect, with a test |
| IBM supports an OpenShift release available there, for your suite version and applications | IBM compatibility reports, provider documentation |
| The chosen database engine is supported | IBM, in writing |
| GPU nodes are available, if you use Visual Inspection | Provider |
| The skills exist or can be hired | Resource manager |

**OpenShift release.** Microsoft prefers even-numbered releases for production, because Red Hat gives them a longer support window, Extended Update Support. Choose one that IBM lists for your suite version and every application. The newest release is not always supported.

**Response time.** Integrations with plant, finance and stores systems often stay on premises, and some send many small messages. From a test pod in the candidate cluster, time twenty connections to each interface at a busy hour:

```sh
for i in $(seq 20); do
  curl -s -o /dev/null --max-time 10 -w "%{http_code} %{time_connect} %{time_total}\n" \
    https://<interface-host>:<port>/<health-path>
done
```

A line that starts with 000 is a failed connection, so do not count it as a fast one. Record the middle value and the worst value for each interface. If an interface makes fifty calls for one transaction, the delay is multiplied by fifty.

**Network.** A managed cluster still needs your network design. For ARO, Microsoft suggests a /16 virtual network where possible, and at least /24 for each of the control-plane and worker subnets. Private endpoints and external databases need /27 or larger. You also need a private connection to the corporate network.

## Agree the Weights Before Anyone Sees a Score

Choose the criteria and their weights in a workshop, and record who agreed them. Then score each option from 1 to 5.

| Criterion | Weight | Self-managed, cloud | Managed OpenShift | As a Service |
|---|---|---|---|---|
| Operating effort | 30 | 2 | 4 | 5 |
| Control and customisation | 25 | 5 | 4 | 2 |
| Integration fit | 20 | 4 | 4 | 2 |
| Cost over five years | 15 | 3 | 3 | 3 |
| Exit options | 10 | 4 | 4 | 2 |
| **Weighted total** | 100 | **3.50** | **3.85** | **3.05** |

For managed OpenShift: (4×30 + 4×25 + 4×20 + 3×15 + 4×10) / 100 = 3.85. All weights and scores here are invented.

**Cost over five years** includes compute, storage, the OpenShift subscription or service fee, network, support contracts and people, with hiring and training. Suite licences are usually similar where you run the suite yourself. The price of As a Service also includes the platform and its operation, so compare the totals. Ask IBM what happens to the licences you already own.

### Move One Weight and Look Again

Now raise control from 25 to 40 and lower operating effort from 30 to 15.

:::fig change
{"title":"One Weight Changes the Winner","alt":"Weighted totals before and after moving 15 points from operating effort to control. Self-managed rises from 3.50 to 3.95 and now wins. Managed OpenShift stays at 3.85. As a Service falls from 3.05 to 2.60.","left":"Effort 30, control 25","right":"Effort 15, control 40","rows":[["server","Self-managed: 3.50","award","Self-managed: 3.95, the winner"],["award","Managed: 3.85, the winner","cloud-cog","Managed: 3.85"],["cloud","As a Service: 3.05","cloud","As a Service: 2.60"]],"base":{"icon":"scale","title":"The real question","text":"How much is control worth to us?"},"note":"Illustrative figures."}
:::

This is called a **sensitivity test**. The steering group sees which belief decides the answer, and can discuss that instead of the spreadsheet.

### Expect Different Answers for Different Organisations

| Invented organisation | What decided | Result |
|---|---|---|
| Small IT team, cloud-first policy | It cannot hire platform engineers | Managed OpenShift |
| Strict data location rules, strong platform team | Two options failed before scoring | Own data centre |
| Light customisation, few integrations | The service forbids little that it needs | As a Service |

If your scorecard gives the same vendor's answer for every organisation you try, check the weights.

## Follow One Decision From Start to Finish

This is an invented example. An organisation has two Maximo administrators and no platform engineers. Its data must stay in the UK. Three local integrations need a round trip under 20 milliseconds.

1. **Constraints.** UK cloud regions and its own data centre pass. The nearest region answers in 9 milliseconds. IBM supports the chosen OpenShift release. Self-managed passes only if engineers are hired.
2. **Scores.** The result is the table above, with managed OpenShift first. As a Service lost points because two local interfaces read Maximo tables directly.
3. **Sensitivity.** Self-managed wins only if control matters more than operating effort. The organisation cannot staff that, so the board accepted the managed service.
4. **Written answers.** IBM confirmed the OpenShift release, and the provider confirmed the notice period for updates.
5. **Follow-up.** The two interfaces moved to the integration framework before go-live. This also removed the obstacle to As a Service at the next review.

The sponsor owns the decision. The platform team owns the cluster constraints, and the Maximo team owns the suite constraints.

## Question the Reasons That Sound Good

| You hear | The problem | Ask instead |
|---|---|---|
| “It comes with our cloud contract” | Credits do not run the suite | What does everything cost for five years, with people? |
| “We are cloud-first” | Most policies have exceptions for data location, delay or regulated data | Which exceptions apply to us? |
| “We take the newest OpenShift” | It may not be supported; odd releases have shorter support | Which release does IBM list, with extended support? |
| “We lift and shift our servers” | This can work for 7.6.1, but it does not extend support or your right to use it. Dual support ends on 30 April 2027; check your licence terms | Is this a hosting move or the upgrade? |
| “As a Service means no work” | Limits, update schedule, new integration design | What would it forbid in our backlog? |

## Plan for the Loss of a Region

If Maximo must survive the loss of a whole region, Microsoft describes a design with two clusters. Red Hat Advanced Cluster Management controls both, and a global traffic manager sends users to the right one.

:::fig flow
{"title":"Two Regions, Two Separate Recoveries","alt":"Three groups from left to right. Users reach a global traffic manager. The main region runs a cluster, its volumes and its database. The second region has its own cluster, volumes that are copied there in advance, and a database fed by its own replication. Cluster recovery and database recovery are separate.","groups":[{"title":"Entry","icon":"users","color":"navy","items":[["route","Global traffic manager"]]},{"title":"Main region","icon":"map-pin","color":"blue","items":[["layers","Cluster"],["hard-drive","Volumes"],["database","Database"]]},{"title":"Second region","icon":"map-pin","color":"green","items":[["layers","Second cluster"],["hard-drive","Volumes copied in advance"],["database","Database by own replication"]]}]}
:::

:::warn
**A cluster backup does not recover the database.** The database, MongoDB, Kafka in the cluster and the volumes with attachments each need their own recovery method, with a tested time. Keep a safe copy of the encryption keys of Manage too.
:::

Agree two targets with the business first: how much data you may lose, and how long Maximo may be down. Four hours and 24 hours lead to very different designs and bills.

## Get the Answers in Writing

:::checklist
{"title":"Questions for IBM and the provider","items":[["layers","Which OpenShift releases are supported for our suite version and applications?"],["code","What may we customise: custom Java, scripts, database readers, file interfaces?"],["calendar","Who applies suite updates, and with how much notice?"],["database","How is the database recovered, and how quickly?"],["route","What does leaving look like?"]]}
:::

Then write one page for the decision:

- the chosen option, and the date to review it, for example at each major release;
- each constraint, with who confirmed it and when;
- the weights and who agreed them, with scores and arithmetic;
- the change of weight that alters the winner;
- the written answers, with dates.

### Build the Scoring Sheet

A file such as `maximo-platform-scoring.xlsx` needs only a few formulas. Lock the weights after the workshop, so that later changes are visible.

| Cells | Content |
|---|---|
| A2:A6 | The five criteria |
| B2:B6 | Weights; B7 `=SUM(B2:B6)` must show 100 |
| C2:E6 | Scores from 1 to 5 |
| C7:E7 | `=SUMPRODUCT($B$2:$B$6,C2:C6)/$B$7`, copied across |
| Sheet 2 | A copy with one weight moved |
| Sheet 3 | The decision page and the written answers |

## Sources

- [Microsoft Learn, Deploy IBM Maximo Application Suite on Azure](https://learn.microsoft.com/en-us/azure/architecture/example-scenario/apps/deploy-ibm-maximo-application-suite) (updated 18 August 2026)
- [Red Hat Cloud Experts, Maximo Application Suite on ROSA](https://cloud.redhat.com/experts/rosa/mas/)
- [Red Hat Cloud Experts, Maximo Application Suite on ARO](https://cloud.redhat.com/experts/aro/mas/)
- [IBM Software Product Compatibility Reports](https://www.ibm.com/software/reports/compatibility/clarity/)
- AWS Partner Network blog, Modernize EAM with Maximo Application Suite as a Service on AWS
