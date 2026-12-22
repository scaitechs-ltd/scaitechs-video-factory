# Where Should Maximo Application Suite 9.2 Run? Self-Managed, ARO, ROSA or as a Service

*By Flavio Negri, SCAITECHS LTD*

A managed OpenShift is not a managed Maximo. A managed OpenShift service takes over the cluster, its machines and its upgrades. It does not install Maximo Application Suite, apply its catalog updates, back up its database or answer for a failed cron task. Draw that responsibility line first, and most platform debates become short.

This guide covers the four places Maximo Application Suite 9.2 can run, where the line falls in each, the constraints to apply before any scoring, a weighted method you can show a steering group (including what happens when one weight moves), the reasons that sound good and decide badly, the two-region pattern, and the questions to put in writing. The database engine is a separate decision, covered in the Azure and AWS database guides.

---

## 1. Two decisions, not one

Most debates mix two decisions:

| Decision | Typical owner | Covered in |
|---|---|---|
| Where OpenShift runs | Platform / infrastructure | This guide |
| Which database engine Maximo Manage uses | DBA / data platform | Database on Azure, Database on AWS |

They have different costs and risks. Score them separately, then combine. One constraint links them: the upgrade to Maximo Manage keeps your database engine, so a move to DB2 is a project with its own timing, decided by discovery.

The suite is the same software everywhere. What changes is who runs which layer and what you may change. Because the suite, its data and its configuration travel, moving between options later is possible, provided custom resources and customisations are kept in order.

---

## 2. Four places to run

| Option | What it is | Suits |
|---|---|---|
| Self-managed, your data centre | Your OpenShift on your hardware | Strict residency, existing OpenShift estate, strong platform team |
| Self-managed, cloud VMs | Your OpenShift on cloud virtual machines | Cloud hosting with full control, or needs a managed service cannot meet |
| Managed OpenShift | Azure Red Hat OpenShift (ARO) or Red Hat OpenShift Service on AWS (ROSA), jointly operated by the cloud provider and Red Hat | Most cloud deployments where the team wants less cluster work |
| Maximo Application Suite as a Service | IBM runs the platform and the suite | Light customisation, few on-premises integrations, small IT team |

On Azure, Microsoft's reference architecture names ARO as the preferred platform for the suite, with self-managed OpenShift only where ARO cannot meet a requirement. On AWS, Red Hat's Cloud Experts publish a walkthrough for the suite on ROSA.

**Self-managed in your data centre** also means hardware refresh and a storage layer that serves both single-writer and shared volumes (often OpenShift Data Foundation, which needs its own nodes).

**A managed cluster still needs your network design.** Microsoft's guidance for the suite on ARO suggests a /16 virtual network where the landing zone allows it, at least /24 for each of the control-plane and worker subnets, /27 or larger for private endpoints and external databases, and a private connection back to the corporate network for integrations that stay on premises.

---

## 3. Where the responsibility line falls

| Layer | Self-managed | Managed OpenShift | As a Service |
|---|---|---|---|
| Machines and network | You | Provider | IBM |
| Cluster and its upgrades | You | Provider and Red Hat (you schedule) | IBM |
| Operators and suite updates | You | **You** | IBM |
| Database, MongoDB, Kafka, backups | You | **You** | IBM |
| Certificates for your domain, suite monitoring | You | **You** | Shared |
| Maximo configuration, data, processes | You | You | You |

**Diagram for the illustrator (responsibility stack):** five columns of eight stacked layers from "machines" to "Maximo configuration". A bright horizontal line crosses each column at a different height; layers above the line are amber ("you"), below it grey ("provider" or "IBM"). Column 2 (managed OpenShift) shows the line just above the cluster layer, with four amber layers above.

**As a service is not "no project".** It limits what you can change. Direct database access for outside readers, some forms of custom Java, and file drops on servers you control all need a different design. IBM applies updates on its cadence, so your testing follows it.

### Effort, not just price (synthetic estimate, hours per month)

| Layer | Self-managed | Managed OpenShift | As a Service |
|---|---|---|---|
| Cluster | 60 | 15 | 0 |
| Suite | 40 | 40 | 5 |
| Database | 30 | 30 | 0 |

If a business case shows all three rows falling for a managed OpenShift, ask which layer it assumed would disappear.

---

## 4. Constraints first

A constraint is pass or fail. Apply constraints before scores; only the survivors are scored.

| Constraint (yes/no) | Source of the answer |
|---|---|
| Data may be hosted in the option's region and jurisdiction | Data protection officer |
| Every integration is reachable at acceptable latency | Network architect, with a test of the busiest interface |
| An OpenShift release supported by IBM for your suite version and applications is available in the region | IBM compatibility reports, provider documentation |
| The chosen database engine is supported in the option | Database guides; IBM in writing |
| GPU nodes available if you use Maximo Visual Inspection | Provider |
| Skills exist or can be hired | Resource manager |

**OpenShift release.** Microsoft's guidance prefers even-numbered releases for production because they carry Extended Update Support, chosen from releases IBM lists for your suite version and every application you run. Newest is not the same as supported.

**Latency.** Integrations with plant systems, finance and stores often stay on premises and some are chatty. Measure the round trip from the cloud region and test the busiest interface at that latency.

---

## 5. Scoring you can show

Agree criteria and weights in a workshop **before** anyone sees the options scored, and record who agreed them.

### Worked example (synthetic weights and scores, 1 to 5)

| Criterion | Weight | Self-managed (cloud) | Managed OpenShift | As a Service |
|---|---|---|---|---|
| Operating effort | 30 | 2 | 4 | 5 |
| Control and customisation | 25 | 5 | 4 | 2 |
| Integration fit | 20 | 4 | 4 | 2 |
| Cost over five years | 15 | 3 | 3 | 3 |
| Exit options | 10 | 4 | 4 | 2 |
| **Weighted total** | 100 | **3.50** | **3.85** | **3.05** |

Arithmetic for the managed OpenShift column: (4×30 + 4×25 + 4×20 + 3×15 + 4×10) / 100 = 385 / 100 = 3.85.

### Sensitivity: move one weight

Raise control and customisation from 25 to 40, taking the weight from operating effort (30 to 15):

| | Self-managed | Managed OpenShift | As a Service |
|---|---|---|---|
| Total | **3.95** | 3.85 | 2.60 |

Self-managed now leads. The steering group can see exactly which belief decides the answer (how much control is worth) and argue about that, not about the spreadsheet.

**Cost over five years** includes compute, storage, the OpenShift subscription or service fee, network and data transfer, support contracts and, above all, people, including hiring and training. Suite licences are usually similar across options and rarely decide.

### Three organisations, three answers (synthetic)

| Organisation | Decisive factor | Outcome |
|---|---|---|
| Regional bus operator, small IT team, cloud-first policy | Operating effort weighted highest; cannot hire platform engineers | Managed OpenShift |
| Manufacturer with strict residency rules and a strong platform team | Two options failed residency before scoring | Self-managed in own data centre |
| Property services firm, light customisation, few integrations | Little the service would forbid; control worth little | As a Service |

If your scorecard gives the vendor's answer for every organisation you try, the weights are doing the vendor's work.

---

## 6. Reasons that sound good and decide badly

| Reason | Problem | Better question |
|---|---|---|
| "It comes with our cloud contract" | Credits don't run the suite | What is the five-year cost of the whole stack, people included? |
| "We are cloud-first" | Most policies have exceptions for residency, latency, regulated data | Which exceptions apply to us? |
| "We'll take the newest OpenShift release" | May not be supported for your suite version; odd releases have shorter support | Which release do IBM's compatibility reports list, with extended support? |
| "We'll lift and shift our servers" | Works for Maximo 7.6.1 on cloud VMs (buys time, not support); the suite only runs on OpenShift | Is this a hosting move or the upgrade? |
| "As a service means no work" | Customisation limits, update cadence, integration redesign | What would the service forbid in our discovery backlog? |

---

## 7. Two regions

If Maximo must survive the loss of a whole region, Microsoft describes a pattern with cluster management across two clusters (Red Hat Advanced Cluster Management) and a global traffic manager in front. Persistent volumes must be migrated at failover, and the database needs its own replication.

**Cluster backup is not database recovery.** The database, MongoDB and any in-cluster Kafka each need their own recovery method with a tested recovery time. Agree targets with the business first (how much data may be lost, how long Maximo may be down): a four-hour recovery target and a 24-hour one lead to very different designs and bills.

**Diagram for the illustrator:** two regions side by side, each with a cluster; a traffic manager above both; a management link between clusters; a red arrow labelled "volumes migrated at failover"; a separate blue arrow for database replication.

---

## 8. Questions to put in writing

1. Which OpenShift releases are supported for our suite version and applications?
2. What may we customise in each option (custom Java, automation scripts, direct database readers, file interfaces)?
3. Who applies suite updates, and on what notice?
4. How is the database recovered, and how quickly?
5. What does exit look like?

Keep the answers, dated, with a one-page decision record: constraints and who confirmed them, weights and who agreed them, scores, sensitivity result, chosen option.

---

## 9. The one-page decision record (template)

| Section | Content |
|---|---|
| Decision | "Maximo Application Suite 9.2 will run on …" |
| Constraints | Each yes/no with the person who confirmed it and the date |
| Options scored | The survivors only |
| Weights | Agreed in workshop on (date), by (names or roles) |
| Scores and totals | Table with arithmetic |
| Sensitivity | Which weight change alters the winner, and by how much |
| Written answers | From IBM and the platform provider, dated |
| Review date | When the decision is revisited (e.g. at each major release) |

---

## 10. Common questions

**Can we start self-managed and move to a managed service later?** Yes, the suite and its configuration travel. Keep custom resources in version control and customisations buildable from source to make the move straightforward.

**Is the as-a-service option cheaper?** Sometimes, especially for small IT teams. Compare five-year cost with people included, and check what the service would forbid in your discovery backlog before comparing prices.

**Does the choice affect licensing?** Suite licensing is usually similar across options. The OpenShift subscription or service fee, cloud consumption and staffing are what differ.

**Should the platform team or the Maximo team own the decision?** Neither alone. The sponsor owns it, the platform team owns the cluster constraints, the Maximo team owns the suite constraints.

---

## 11. Worked example: from constraints to decision (synthetic regional bus operator)

**Constraints.** Data must stay in the UK (pass for UK cloud regions and own data centre); three depot integrations remain on premises and need under 20 ms round trip (pass for the nearest region, measured at 9 ms); IBM supports the chosen OpenShift release in the region (pass); the team has two Maximo administrators and no platform engineers (self-managed passes only if engineers are hired).

**Scores.** As in section 5: managed OpenShift 3.85, self-managed cloud 3.50, as a service 3.05. The service lost points on integration fit: two of the depot interfaces read Maximo tables directly.

**Sensitivity.** Control would need to outweigh operating effort for self-managed to win; the operator cannot staff it, so the board accepted the managed service.

**Written answers.** IBM confirmed the OpenShift release for the suite version and applications; the provider confirmed the update notice period. Both filed with the record.

**Follow-up.** The two depot interfaces that read tables directly were moved onto the integration framework before go-live, which also removed the blocker for the service option at the next review.

---

## Glossary

| Term | Meaning in this guide |
|---|---|
| ARO | Azure Red Hat OpenShift: a managed OpenShift service run jointly by Microsoft and Red Hat |
| ROSA | Red Hat OpenShift Service on AWS: the AWS equivalent |
| As a Service | Maximo Application Suite run by IBM; you configure and use it, IBM operates it |
| Responsibility line | The layer at which the provider's duties end and yours begin |
| Constraint | A pass-or-fail condition applied before scoring |
| Criterion and weight | What is scored, and how much it counts; agreed before scoring |
| Sensitivity test | Moving one weight to see whether the winner changes |
| Extended Update Support (EUS) | The longer support window Red Hat gives even-numbered OpenShift releases |

---

## Key takeaways

1. Draw the responsibility line before comparing prices: a managed OpenShift is not a managed Maximo.
2. Apply constraints as yes/no gates before any scoring.
3. Agree weights before seeing scores, and show what happens when one weight moves.
4. Price five years including people.
5. Design database recovery separately from cluster backup.
6. File IBM's and the provider's answers, dated, with a one-page decision record.

**Where this fits in the series.** Discovery produces the evidence; the ORACLE to DB2 and reports guides convert what you have; the guide on what 9.2 really changes and the OpenShift guide cover the upgrade and the new operating model; the platform, database and sizing guides turn decisions into a design you can build and defend.

---

## Copy-ready test and the template

**Latency test for the network constraint.** From a temporary test pod inside the candidate cluster, time the connection to each on-premises interface, twenty samples each, at a busy hour:

```sh
for i in $(seq 20); do
  curl -s -o /dev/null -w "%{time_connect} %{time_total}\n" https://<interface-host>:<port>/<health-path>
done
```

Record the median and the worst sample per interface in the constraint table. A chatty interface that makes fifty calls per transaction multiplies whatever you measure here by fifty.

**Template to copy: the platform scoring sheet** (suggested file name `maximo-platform-scoring.xlsx`).

| Cell | Content |
|---|---|
| A2:A6 | The five criteria |
| B2:B6 | Weights, agreed in the workshop; B7 `=SUM(B2:B6)` must show 100 |
| C2:E6 | Scores 1 to 5 for each surviving option |
| C7:E7 | `=SUMPRODUCT($B$2:$B$6,C2:C6)/$B$7`, copied across |
| Sheet 2 | A copy with one weight moved, for the sensitivity test |
| Sheet 3 | The one-page decision record from section 9 and the dated written answers |

Lock the weight cells once the workshop has agreed them, so later edits are visible.

---

## Sources

- Microsoft Learn, "Deploy IBM Maximo Application Suite on Azure" (ARO preference, network sizing, OpenShift version guidance, two-region pattern; updated 18 August 2026): https://learn.microsoft.com/en-us/azure/architecture/example-scenario/apps/deploy-ibm-maximo-application-suite
- Red Hat Cloud Experts, "Maximo Application Suite on ROSA": https://cloud.redhat.com/experts/rosa/mas/
- Red Hat Cloud Experts, "Maximo Application Suite on ARO": https://cloud.redhat.com/experts/aro/mas/
- IBM Software Product Compatibility Reports (SPCR) for Maximo Application Suite: https://www.ibm.com/software/reports/compatibility/clarity/
- AWS / IBM, "Modernize EAM with Maximo Application Suite as a Service on AWS" (AWS Partner Network blog), aws.amazon.com/blogs

---

*Disclaimer: this article gives general information only, not professional advice. All organisations, weights, scores and effort figures are synthetic; use your own. Service scopes and support statements change; confirm them in writing with IBM and the platform provider. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. IBM and Maximo are trademarks of IBM. Red Hat and OpenShift are trademarks of Red Hat, Inc. Azure is a trademark of Microsoft. AWS is a trademark of Amazon.com, Inc. or its affiliates.*
