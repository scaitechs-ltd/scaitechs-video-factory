# A Billion Tokens, Ten AppPoints: What the Maximo AI Service Runs, Costs and Still Calls a Preview

*By Flavio Negri, SCAITECHS LTD*

Every AI feature in Maximo Manage, from problem-code suggestions to the agentic assistant, calls one platform component: the **Maximo AI Service**. It handles model configuration, training, inference and health checks through an integration with IBM watsonx.ai. It is metered in content tokens, at a rate IBM publishes. It needs real infrastructure if you run it yourself, and it gets a new release about once a month. It also sits behind Maximo Condition Insight, which IBM's own AI Service documentation still lists as a feature-channel capability.

This guide sets out what the service runs and on which models, what Condition Insight's status really is, the English-only rule, the prerequisites and deployment rules, how the cost works (with a worked month), and an evaluation routine that keeps up with the release cadence.

## Six templates, two models

IBM's AI Service documentation maps each feature to a model template:

| Template | Feature | Model (from IBM Docs' migration note, checked 22 Dec 2026) |
|---|---|---|
| `pcc` | Problem code recommendations for work orders | gpt-oss-120b |
| `mcc` | Field value recommendations | gpt-oss-120b |
| `nl2oslc` | AI assistant (natural language to Maximo query) | gpt-oss-120b |
| `fmea` | Recommendations in Reliability Strategies | gpt-oss-120b |
| `similarity` | Similar work orders | Slate 125m embedding model (Watson NLP) |
| `insightsgenerator` | AI insights into asset condition | **Feature channel** (see below) |

**The model moved.** IBM's page does not print a model next to each template; it tells users of **Granite 3.2 8B Instruct** to move to **gpt-oss-120b** for the `pcc`, `mcc`, `fmea` and `nl2oslc` templates. A third-party tracker reports that gpt-oss-120b reached the software-as-a-service offering in January 2026 and customer-managed installations with 9.2 general availability. Older blog posts and decks that pair each feature with a Granite model are out of date.

**Why it matters.** The model affects answer quality, sizing and where data is processed. When a recommendation changes behaviour after an update, the first question will be which model was running. Record the model per feature, per build, with the release notes.

## Maximo Condition Insight: the real status

**What IBM announced.** On 5 December 2025 IBM announced Maximo Condition Insight as an agentic AI capability within Maximo Asset Performance Management, powered by watsonx. It draws on work orders, meter readings, time-series data, metrics, alerts and FMEA data. The 9.2 announcement (25 June 2026) adds inspections and reliability strategies. It produces a plain-language explanation of asset condition, emerging trends and recommended actions. IBM says it will **soon** be able to create or update work orders automatically.

**What the documentation says today.** In IBM's AI Service documentation, the `insightsgenerator` template (AI insights into asset condition) is marked as available in the **feature channel**:

| | Customer-managed | Software as a service |
|---|---|---|
| Access | Feature channel | Feature channel |
| Use | Preview on **non-production** instances | Can be used directly |
| Practical stance | Don't plan production use until it is documented for your release | Confirm commercial terms and data processing |

Consequences:

- "We're on 9.2" doesn't tell you whether you have Condition Insight. Ask which channel and which environment.
- "Soon" is a future tense. Automatic work-order creation is direction, not a date. Keep creation manual.
- The assistant's built-in **condition insights tool** is a different thing. It summarises condition from what Manage holds. Keep the two names apart in every document.

**Where it sits.** Maximo Health gives a score (how is this asset?). Maximo Predict, where licensed, gives a probability (how likely is failure, and when?). Condition Insight aims at the explanation (why, and what next?). All three rest on the same records. Weak data at the bottom weakens all three, and a fluent explanation makes weak data more convincing, not less.

Every input on IBM's list is something maintenance teams already record. Readiness for Condition Insight is therefore maintenance-data work, and it can start on Maximo 7.6 today. Our companion guide on getting pump data ready covers it with SQL.

## English only

IBM's documentation states that model inferencing and training support only English, and that non-English data cannot be processed or used to generate output.

For a multinational estate, work logs, long descriptions and inspection remarks in Spanish, Italian or Polish are invisible to every template above. Decide before any pilot:

| Choice | Cost | Coverage | Risk |
|---|---|---|---|
| Translate at entry | Ongoing effort, or a translation step in the mobile app | Full | Translation quality |
| Exclude those sites from the pilot | None | Reduced | Pilot results don't transfer |
| Accept and document the gap | None | Partial | A calm summary of an unread log gets mistaken for a calm asset |

## What you need to run it

On the software-as-a-service offering, IBM runs the AI Service. For customer-managed estates, IBM's deployment guide lists:

| Prerequisite | Requirement |
|---|---|
| watsonx.ai | An instance, on premises or as a service (see deployment rule 2 below) |
| Red Hat OpenShift | **4.16 or later** for the AI Service. The suite release you install may need a newer OpenShift: check IBM's compatibility matrix for your 9.2 patch level, and size the platform to the higher of the two |
| Nodes (single user and tenant minimum) | **3 primary** nodes, each 8 vCPU / 32 GB; **6 secondary** nodes, each 4 vCPU / 32 GB |
| Object storage | MinIO in the same cluster, or Amazon S3 |
| Database | IBM DB2 (existing, or installed with the deployment) |
| Licensing and metering | Suite License Service; IBM Data Reporter Operator |

Added up, the minimum is **9 nodes, 48 vCPU and 288 GB of memory**, before the first user. More users, tenants and training workloads need more.

**Deployment rules from the documentation:**

1. **One tenant ID per environment.** Enable development, test and production separately.
2. **Mixing deployment models changes the bill.** An on-premises AI Service can use watsonx.ai as a service, but watsonx.ai then can't use AppPoints and is paid for separately. Ask IBM before planning a hosted AI Service with on-premises watsonx.ai.
3. **AppPoints** for watsonx.ai apply only when both use the same deployment model.
4. **Manage connects** through three system properties: `mxe.int.aibrokerapiurl`, `mxe.int.aibrokerapikey` and `mxe.int.aibrokertenantid`. The names still carry the old "AI broker" label.

Earlier installation notes for 9.0 included MariaDB. Third-party sources report it is no longer needed from 9.1; check your installation for leftovers.

### The refresh trap

Refresh a test system from production and it keeps production's three properties. Test prompts then count against production usage and mix evaluation data with live data. Add the three properties to your refresh runbook, next to the email, integration and URL settings you already reset.

```sql
-- After a refresh: confirm which AI Service tenant this Manage points to
SELECT propname, propvalue
FROM   maxpropvalue
WHERE  propname IN ('mxe.int.aibrokerapiurl', 'mxe.int.aibrokertenantid');
-- the API key property is encrypted; check it in System Properties
```

### Hosted or self-managed?

| | Hosted AI Service | Self-managed |
|---|---|---|
| Infrastructure | IBM's | At least 9 nodes of yours |
| Feature-channel capabilities | Documentation allows direct use | Non-production preview |
| watsonx.ai | Hosted (ask IBM about on-premises) | On premises, or hosted and paid for separately |
| Data processing location | Contract question | Your cluster only if watsonx.ai is on premises too |

For many estates the deciding question is not cost. It is where work-order text may be processed. Answer that with your data protection lead first, and the architecture usually follows.

**Can we bring our own model?** Not in the documented design: the AI Service is built on watsonx.ai, and IBM's limited-use licence for watsonx.ai is part of the cost. Bring-your-own-model belongs outside, as an external agent calling Maximo through the MCP server.

## What it costs

IBM's licensing document for Maximo Application Suite 9.1 describes AI Service usage as measured in **content tokens**, the units of input and output text (words and word fragments) consumed by features such as the assistant. It gives the conversion as **1 billion content tokens per month = 10 AppPoints**. Entitlements must cover the **highest** calendar month. The same document lists the AI Service at 10 AppPoints in its installation allocation. IBM's AI Service page also notes that 9.1 includes a limited-use licence to watsonx.ai, with an additional AppPoint cost.

### A worked month (synthetic)

| Feature | Assumption | Tokens per month |
|---|---|---|
| Assistant | 150 users × 15 questions/day × 21 days × 8,000 tokens | 378 million |
| Problem codes | 2,000 work orders/day × 21 days × 1,000 tokens | 42 million |
| Similar work orders | Embeddings, small | negligible here |
| **Total** | | **≈ 420 million** |
| **AppPoints at the published rate** | 0.42 × 10 | **≈ 4.2** |

Notes on the sum:

- **Tokens per question is the unknown.** A question returning fifty long work logs can cost ten times a short one. Measure it in the first month.
- **Plan for the peak, not the pilot.** A pilot of twenty tells you cost per question. Rolling out to five hundred multiplies it, and the highest month is usually the first month after rollout.
- **Rounding, how usage combines with the 10 installation AppPoints, and what your contract already includes** are questions for IBM or your business partner.

### Where to watch the meter

The sources conflict. IBM's AI Service page says AI Service AppPoint usage **cannot** be tracked in the suite licensing dashboards. A third-party tracker reports that the 9.2 AI configuration application adds **Actions > Check AppPoints**, which opens the licensing dashboards. Check which applies to your build. If neither works, count tokens at the host or in your own logs from week one.

## Controls for advice you can trust

1. **Advice, with evidence.** Show each recommendation with the records it used, and let an engineer decide.
2. **Manual work creation** until automatic creation is documented and tested for your release.
3. **Never the only input** to deferring a safety-critical inspection.
4. **Model recorded per build**, and a **data-flow record** approved by your data protection lead.
5. **Access by role**: only people who act on recommendations can see them.

## A service that changes every month

| Date | Release (IBM Support unless noted) |
|---|---|
| 25 Jun 2026 | AI Service 9.2.0, with the suite |
| 5 Oct 2026 | IBM security bulletin: 23 CVEs, including a code-injection flaw in the AI Service's own code (CVE-2026-90920, CVSS 9.8) and several third-party library flaws also rated 9.8; fix level 9.2.3 or later, no workaround |
| 29 Oct 2026 | AI Service 9.2.4 |
| 7 Dec 2026 | AI Service 9.2.6 (bundled in suite patch 9.2.11 on 9 Dec 2026; still the newest level we found on 22 Dec 2026) |

That is about one release a month, with security fixes in the same stream. Make "latest fix level, evaluation passed" a release criterion.

### An evaluation you can run in an hour

1. Pick **twenty assets** from two critical classes whose history you know.
2. **Write down the expected recommendation** for each before switching anything on.
3. After every update: record the fix level and the model per feature, rerun the twenty, explain every difference, and compare token use with last month.
4. If two of twenty answers change after an update, investigate before the update reaches production.
5. **Keep engineers' rejections, with a reason** from a short list: stale data, wrong strategy, unclear wording. Each reason has a different owner. After three months the list shows where to spend.

## Worked example: a decision record (synthetic)

```yaml
ai_service_record:
  deployment: self-managed
  openshift: "4.16+"
  nodes: {primary: 3, secondary: 6}
  ai_service_fix_level: "9.2.6"
  watsonx_ai: on-premises
  tenants: {dev: "t-dev", test: "t-test", prod: "t-prod"}
  models:
    pcc: gpt-oss-120b
    mcc: gpt-oss-120b
    nl2oslc: gpt-oss-120b
    fmea: gpt-oss-120b
    similarity: slate-125m
  condition_insight: "feature channel; preview in test only"
  language: "English sites only; Spanish sites excluded from pilot"
  tokens_month1_measured: 0.31e9
  app_points_peak_plan: 8   # token use only; confirm with IBM how the 10 installation AppPoints combine
  evaluation_set: "20 assets, pumps and air handling"
  owner: "<named person>"
```

## Questions to put to IBM or your business partner

1. Which channel delivers Condition Insight (`insightsgenerator`) for our deployment model, and when is production use documented for customer-managed estates?
2. Which model backs each template in our exact build, and how are we told when it changes?
3. How are AI Service content tokens counted for each feature, how are partial blocks of AppPoints rounded, and what does our contract already include?
4. Where can we see AI Service AppPoint usage for our build: the AI configuration application, the licensing dashboards, or neither?
5. Where are prompts and results processed and kept for the hosted service, and for watsonx.ai as a service?
6. What is the current fix level, and which security bulletins apply to our AI Service version?

## What to tell the business, in one paragraph

"The AI features in Maximo run on a separate service that IBM updates roughly monthly. Most of them are available now, on IBM's current model. The headline asset-condition feature is still a preview for estates that host Maximo themselves, and it reads English only. We pay in AppPoints for the busiest month of use. Token use for our pilot is estimated at around four to five AppPoints a month. IBM also lists 10 AppPoints for installing the AI Service; we'll confirm with IBM how the two combine, and measure real use in the first month. The value depends on our meter and failure data, so the first spend is on data, not on AI."

## Checklist

- [ ] Model per template recorded for the build
- [ ] Condition Insight status confirmed for our channel and environment
- [ ] Language decision documented per site
- [ ] Hosted vs self-managed decided with the data protection lead
- [ ] Prerequisites sized (self-managed): 9 nodes minimum, OpenShift 4.16+
- [ ] One tenant per environment; refresh runbook updated with the three properties
- [ ] Token budget estimated; first-month measurement planned; peak month planned
- [ ] Evaluation set of 20 assets with expected answers
- [ ] Rejection reasons captured
- [ ] Latest fix level and security bulletins checked

## Template to download

**AI Service cost and evaluation worksheet (spreadsheet).** Tab 1, the token sum: users, questions per day, working days, tokens per question, plus one row per recommendation feature, converting to AppPoints at 1 billion tokens = 10, with a "peak month" column. Tab 2, the decision record from this guide (fix level, model per template, channel, tenant per environment). Tab 3, the twenty-asset evaluation: expected answer, answer after each update, difference explained (yes/no). Tab 4, rejection reasons by owner (stale data, wrong strategy, unclear wording), counted monthly.

## Diagrams for the illustrator

1. **Hero: odometer to gauge.** A mechanical odometer rolls to 1,000,000,000; a gauge needle swings to 10 AppPoints; a "highest month counts" banner.
2. **Machine-room cutaway.** Six intake pipes (templates) feed two engines (gpt-oss-120b, Slate embeddings); the `insightsgenerator` pipe is dashed amber with a "feature channel" tag.
3. **Nine-node cluster.** Three large and six small nodes snapping into an OpenShift base; storage and DB2 blocks docking.
4. **Release ribbon 2026.** Pins at 9.2.0, 9.2.3 (shield), 9.2.4, 9.2.6, stamped "checked 22 Dec 2026".
5. **Score, probability, explanation.** Three stacked layers (Health, Predict, Condition Insight) on a data base layer.

## Sources

- IBM Docs, Maximo AI Service (templates, models, feature channel, English only, tenants, properties): https://www.ibm.com/docs/SSRHPA_cd/appsuite/admin/c_ctr_ai_integrattion_manage.html
- IBM Docs, Deploying Maximo AI Service (prerequisites): https://ibm.com/docs/SSRHPA_cd/appsuite/admin/configure_ai_service.html
- IBM Docs, Maximo Application Suite 9.1 licensing (content tokens to AppPoints): https://www.ibm.com/docs/en/SSRHPA_cd/pdf/mas_licensing_91.pdf
- IBM, Maximo Condition Insight announcement (5 Dec 2025): https://www.ibm.com/new/announcements/maximo-condition-insight
- IBM, "Introducing Maximo Application Suite 9.2" (25 Jun 2026): https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2
- IBM Support, AI Service 9.2.0: https://www.ibm.com/support/pages/ibm-maximo-application-suite-ai-service-component-release-920 ; 9.2.4 (29 Oct 2026): https://www.ibm.com/support/pages/node/7293006 ; 9.2.6 (7 Dec 2026): https://www.ibm.com/support/pages/node/7296474
- IBM Security Bulletin, Maximo AI Service (5 Oct 2026; CVE-2026-90920, CVSS 9.8; fixed in 9.1.19 / 9.2.3 or later): https://www.ibm.com/support/pages/node/7290833
- TheMaximoGuys, Maximo Assistant capabilities 2026 (third party; gpt-oss dates, Check AppPoints, security fix levels): https://themaximoguys.ai/blog/mas-assist-current-capabilities-2026

Checked 22 December 2026. Models, channels and fix levels change monthly. Recheck before relying on them.

---

*General information only, not professional advice. The cost example and decision record are synthetic. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. Validate with IBM's documentation for your release and with your contract.*
