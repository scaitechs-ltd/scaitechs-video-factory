# Client Portals With MRI Evolution Reach: Design for Trust

*By Flavio Negri, SCAITECHS LTD*

Ten past four on a Thursday. A site contact rings the helpdesk for the third time this week with the same question: has anyone been out yet? The operator reads the notes aloud (attended this morning, parts on order). Four minutes pass, nobody learns anything new, and the next caller, who might have water coming through a ceiling, listens to hold music. At 300 such calls a month, that is twenty hours of helpdesk time.

A client portal can make that call unnecessary, or it can create new ones, because every number a client can see is a number they will ask about. This guide covers how to design a portal on MRI Evolution Reach that earns trust: what Reach is, the client's questions, a request form that arrives in good shape, status a client can trust, documents and segregation, one definition per number, and a measured launch. All organisations and figures are synthetic; portal screens described here are illustrative, not copies of the product.

## 1. What Reach is, and what it promises

MRI Software's public material describes **MRI Evolution Reach** as a client engagement portal for facilities management: clients log maintenance requests themselves, follow their progress, and open the reports and documents they are authorised to see. MRI's v7 announcement (March 2026) lists the **Reach Dashboard** among the expanded modules. MRI's G-Cloud 15 service definition describes self-service portals for customers and supply chains, and **Agora Gateway**, a central single sign-on landing page for MRI applications.

Two cautions: Reach is a licensed module, so confirm what your edition includes; and a portal does not replace account management, it changes what the account manager talks about.

A portal is a promise. Each promise is kept by your processes, not by the software:

| Promise to the client | What it needs from you |
|---|---|
| "You can see your job" | Statuses tapped in real time in the field |
| "You can find your certificate" | Documents named, filed and current |
| "You only see your data" | Segregation tested with every client login |
| "Our numbers are right" | One written definition per measure |

## 2. Start from the client's questions

Start with a list of questions, not screens. Collect them in a short meeting with each audience:

| Audience | They ask |
|---|---|
| Site contacts | How do I report it? Has anyone been? When are they coming? |
| Client FM managers | What is open and overdue? Are we compliant? Where is the latest certificate? |
| Senior stakeholders | Are we getting what we pay for? Which way is the trend going? |

Expect lists to differ by contract: a fixed-price client asks about compliance, a cost-plus client about spend.

Every screen should answer a listed question, and every question should have a screen, a report or a phone number. Showing everything means answering for everything: internal codes, half-finished notes, sub-statuses nobody outside understands.

**Synthetic example.** The launch list had eleven questions; version one answered eight:

| Question | Answered by |
|---|---|
| Has anyone been? | Request page with the latest client-facing note |
| Where is the gas certificate? | Documents page filtered by site and asset |
| Are we compliant? | One Reach Dashboard tile with its definition printed underneath |

The other three waited for evidence that people needed them.

## 3. A request form that arrives in good shape

A badly logged portal request costs more than a phone call, because someone has to chase the missing detail.

- **Plain-language choices.** Sixty internal problem types became 22 client choices ("toilet not flushing", "too cold"), each mapped behind the scenes to an internal type and its default priority, so a portal request lands with the priority a helpdesk operator would have given it.
- **Location defaults** to the requester's own building; they pick a room, not a site code.
- **Photo attachment.** One picture of a stained ceiling tile answers three questions.
- **Emergencies by phone.** Gas smells, trapped people and flooding must never wait in a queue. The portal's first screen shows the emergency number in red. Test it by asking a new user to report an emergency and watching what they do.

**Worked mapping.** "Too cold", Meeting Room 3 → internal type *loss of heating* → location criticality applied → P2 with its targets.

Watch the share of requests logged as "Other". Above about 3%, read those requests monthly; they cluster around one or two choices the list forgot.

**Train briefly.** A fifteen-minute walkthrough for each building's site contacts and a one-page guide (how to report, how to check progress, what to phone about instead). In the synthetic launch, buildings that had the walkthrough sent twice as many requests through the portal in the first month.

## 4. Status a client can trust

Internal statuses are technical; clients do not need them. Show a simple set and fold the rest:

| Client sees | Helpdesk sees |
|---|---|
| Logged | Logged; triaged P3 |
| Assigned | Dispatched to engineer 14 |
| Attended | Attended 09:20; made safe |
| In progress | Awaiting parts; PO raised |
| Completed | Fixed; closure pending |

**Keep it current.** A portal is only as fresh as the last tap in the field. Measure the field team's real-time status rate before launch and open the portal only when it is above about 80%.

**The six-hour silent-gap rule** (synthetic). Any open urgent job with no update for six hours is flagged to the contract supervisor, who posts a note, even if it only says "parts due tomorrow morning".

**Write notes for the client.**

| Written for the engineer | Written for the client |
|---|---|
| "TRV seized, req new, PO pending" | "Radiator valve faulty. Part ordered, fitting Thursday." |
| "NFF, monitor" | "No fault found today. We will check again on Monday." |

Agree a short style rule with supervisors and spot-check ten notes a week.

With a live portal, the client can see a breach before your account manager does. Ring them first: a short call that starts "we've seen it, here's what we're doing" protects a relationship that a silent breach would damage. Without status discipline, a portal only moves the phone call from "has anyone been?" to "why does the portal say nobody's been?".

## 5. Documents and walls

### Naming

Use one convention for every document:

```text
<SITE>_<ASSET>_<DOCTYPE>_<YYYY-MM-DD>.pdf
LKS-B04_BLR-02_GAS-SAFETY_2026-09-14.pdf
```

A client (or an auditor) looking for the gas safety certificate for boiler 2 then finds it in seconds.

### Filing responsibilities

| Document | Filed by | Deadline |
|---|---|---|
| Photos and job sheets | Engineers, from site | At job completion |
| Specialist contractor certificates (gas, lifts, fire alarm) | One named person | Within 5 working days of receipt |
| Superseded certificates | Marked superseded, never deleted | When the new one is filed |

### Walls between clients

Clients must only see their own sites and data. MRI's product material describes segregating data by facility, contract or region; confirm how that applies to Reach in your configuration, then **test with a real login for every client** before launch and after every change to contracts or roles.

Watch **shared buildings**: where two clients occupy one building, decide for each document type whose it is before anything is filed. A single document in the wrong portal can end a contract.

### Quarterly access review

Walls also need maintaining from the client's side: site contacts change jobs and nobody tells the provider. **Synthetic example:** the first quarterly review found 31 of 180 portal accounts (17%) belonged to people who had left the client or moved site. Every quarter, send each client its active users with last-login dates and ask them to confirm, change or remove; disable accounts unused for 90 days pending confirmation; close every account for a client on the contract's last day and keep the audit trail. Where Agora Gateway single sign-on is used, check how accounts are disabled there as well.

## 6. One definition

Some clients want analysis combining facilities data with their own property, energy or finance data, often in Power BI. The risk:

| Item | Portal | Client's Power BI |
|---|---|---|
| Suspended tasks | Excluded | Counted as missed |
| Month boundary | Local time | UTC |
| Statutory compliance, last month | **96%** | **94%** |

Both are right by their own rules, and the next meeting is about arithmetic instead of buildings. Agree one written calculation per measure, use it in the portal, the Reach Dashboard and any Power BI report, and print it under every number, for example: *statutory tasks completed on time this month; suspended tasks excluded with a recorded reason; month ends at midnight UK time.* Make the Reach Dashboard the default for everyday questions and keep Power BI for analyses that genuinely need data from outside Evolution.

## 7. A launch, measured

**Synthetic example: 24 office buildings.**

Before launch:

- Baseline: ~300 status-chasing calls a month; ~40 document requests by email a month.
- 22 plain-language choices mapped; silent-gap rule live; segregation tested per client login; emergency number on every page; real-time status rate above 80%.

After 12 weeks:

| Measure | Before | After |
|---|---|---|
| Status-chasing calls a month | 300 | 110 |
| Document requests by email a month | 40 | 6 |
| Requests arriving via the portal | 0% | 55% |
| Requests logged as "Other" | — | 2.5% |

190 fewer calls × ~4 minutes = 760 minutes, about **13 hours a month** of helpdesk time returned to callers with real problems.

One thing did not work: senior stakeholders rarely logged in. They now receive a one-page monthly email summary built from the same definitions, with a link to the portal.

**Feedback.** MRI's v7 announcement lists an expanded Customer Satisfaction module; a one-question survey after completion shows whether the portal helps. Decide in advance how unanswered surveys count, and read the comments, not just the score.

**Ownership and waves.** Give the portal a named owner for choices, documents, training, definitions and feedback; without one, every portal drifts back to the phone. Roll out in waves of a few buildings so early lessons reach later buildings.

## An eight-week launch plan

| Week | Work | Done when |
|---|---|---|
| 1 | Question meetings with site contacts, client FM managers and senior stakeholders; baseline calls and document emails | Question list signed by the client |
| 2 | Plain-language choices drafted and mapped to internal types and priorities; emergency wording agreed | Mapping table reviewed by the helpdesk lead |
| 3 | Status folding and note style agreed; silent-gap rule configured as a report or alert | Supervisors briefed; first weekly note spot check done |
| 4 | Naming convention applied to existing documents for the first wave; filing owner named | Every statutory certificate for wave-one buildings findable by name |
| 5 | Segregation tests with a real login per client and per shared building; Agora Gateway sign-in tested | Test log signed by the CAFM administrator |
| 6 | Measure definitions written and printed under each dashboard tile; Power BI (if any) aligned | Portal, dashboard and report show the same figure for last month |
| 7 | Wave one: walkthroughs for site contacts; one-page guide issued | Every wave-one site contact has logged one test request |
| 8 | Review wave one ("Other" share, notes, silent gaps, feedback); fix; plan wave two | Changes agreed before wave two starts |

The plan assumes field status discipline is already in place. If the real-time status rate is below about 80%, fix that first; a portal will only expose the gap.

## Measuring the portal every month

| Measure | Why it matters | Synthetic value at week 12 |
|---|---|---|
| Status-chasing calls | The cost the portal exists to remove | 110 (from 300) |
| Requests via the portal | Adoption | 55% |
| "Other" share | Whether the choice list still fits | 2.5% |
| Urgent jobs with a silent gap over 6 hours | Status discipline as clients experience it | 4 |
| Certificates filed within 5 working days | Document promise kept | 96% |
| Segregation test passed after changes | Wall integrity | 100% |
| Portal vs dashboard vs report variance | One definition | 0 |
| Post-completion survey response rate and score | Whether clients feel the difference | 31% responding; 4.3/5 |

Review these with the client every quarter. When adoption stalls, the cause is usually local (a building that never had a walkthrough, or a supervisor whose notes are unreadable) rather than the product.

## Questions to ask MRI before launch

1. Which Reach features and Reach Dashboard tiles are included in our licence and release?
2. How is client data segregation configured for Reach in our set-up (by contract, site or region), and how do we test it?
3. Which job fields and notes are visible to client users, and can we control that per contract?
4. How are documents exposed: by site, by asset, by type? Can superseded documents be hidden but kept?
5. Does Reach sign-in use Agora Gateway in our environment, and how are client accounts created and removed?
6. What usage statistics can we see (logins, requests, page views) to measure adoption?

Keep the answers with the portal's design notes; they define what the portal can promise.

## Portal checklist

- [ ] Reach licence scope confirmed; Agora Gateway sign-in tested
- [ ] Questions listed by audience; each mapped to a screen, report or phone number
- [ ] Plain-language choices mapped to internal types and priorities; photo attachments on
- [ ] Emergency number on every page; emergency test with a new user
- [ ] Real-time status rate ≥ ~80% before launch; silent-gap rule live
- [ ] Client-facing note style agreed; weekly spot check
- [ ] Naming convention, filing owners and superseded-document rule in place
- [ ] Segregation tested with every client login; shared-building rules written
- [ ] One written definition per measure, printed under every number
- [ ] Baseline measured; launch in waves; owner named; feedback survey defined

## Copy-ready: the silent-gap and access-review queries

Illustrative SQL SERVER query shapes for a reporting copy; table and column names vary by release and configuration.

```sql
-- Silent gap: open urgent jobs with no client-visible update for six hours
SELECT j.job_ref, j.site_code, j.priority, MAX(n.created_at) AS last_update
FROM   jobs j
LEFT JOIN job_notes n
       ON n.job_id = j.job_id AND n.client_visible = 1
WHERE  j.is_open = 1
  AND  j.priority IN ('P1', 'P2')
GROUP BY j.job_ref, j.site_code, j.priority, j.logged_at
HAVING COALESCE(MAX(n.created_at), j.logged_at) < DATEADD(hour, -6, SYSDATETIME());

-- Quarterly access review: portal accounts not used for 90 days
SELECT u.client_code, u.user_name, u.last_login
FROM   portal_users u
WHERE  u.is_active = 1
  AND  (u.last_login IS NULL OR u.last_login < DATEADD(day, -90, SYSDATETIME()))
ORDER BY u.client_code, u.last_login;
```

## Template you can build in ten minutes: the portal launch pack

| Tab | Columns |
|---|---|
| Client questions | Audience, question, answered by (screen / report / phone), version |
| Plain choices | Plain-language choice, internal problem type, default priority, emergency (phone only) Y/N |
| Document naming | Site code, asset code, document type, inspection date, filed by, superseded by |
| Access review | Client, user, last login, client's answer (confirm / change / remove), date actioned |
| Monthly measures | Status calls, document emails, share of requests via portal, share logged as "other", silent gaps flagged |

## Related guides in this series

- Before this: *A Power BI Technician Dashboard for MRI Evolution*
- Next: *CAFM or IWMS? A Decision You Make Once a Decade*
- See also: *Helpdesk, Reactive Jobs and SLAs in MRI Evolution: Define the Clock*

## Diagrams for the illustrator

1. **The 16:10 call.** Desk phone with a lit line and a "3rd call this week" counter.
2. **Mirrored job.** The same job as two panels: client view (five plain statuses) and helpdesk view (detailed).
3. **Silent-gap timeline.** Last update 09:20; amber, then red at 15:20; a note bubble posted.
4. **Name builder.** Four segments snapping into one filename; a messy "final v2 (1).pdf" fading out.
5. **Walls between clients.** Three client portals above one Evolution, with walls and a test login bouncing off another client's data.
6. **Before/after bars.** Status calls 300 → 110; document emails 40 → 6; portal share 0% → 55%.

## Sources

- MRI Software, MRI Evolution Reach resource page: https://www.mrisoftware.com/au/resources/mri-evolution-reach/
- MRI Software, "MRI Evolution v7 – Your key to a connected ecosystem" (Reach Dashboard, Customer Satisfaction), 31 March 2026: https://www.mrisoftware.com/ae/blog/mri-evolution-v7-your-key-to-a-connected-ecosystem/
- MRI Evolution G-Cloud 15 service definition (self-service portals, Agora Gateway): https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf

## Disclaimer

This article is general information, not professional advice. All organisations and figures are synthetic; screens are illustrative. Product capabilities vary by edition and configuration; validate with MRI Software's documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. MRI Evolution and MRI Evolution Reach are products of MRI Software; SCAITECHS LTD is independent and not affiliated with MRI Software.
