---
title: Client Portals With MRI Evolution Reach: Design for Trust
lead: Give clients the answers they now phone for, and give your helpdesk its hours back. This guide shows how to plan a portal around real questions, keep its status honest, protect each client's data and measure whether it works.
theme: evolution
photo: network
---
## The Call a Portal Should Replace

Ten past four on a Thursday. A site contact rings the helpdesk for the third time this week: has anyone been out yet? The operator reads the notes aloud. Four minutes pass and nobody learns anything new. The next caller, who might have a leak, waits. At 300 such calls a month, that is twenty hours of helpdesk time.

A client portal can make that call unnecessary. It can also create new ones, because clients will ask about every number they can see.

## Know What Reach Is

MRI Software describes **MRI Evolution Reach** as a client engagement portal for facilities management. Clients log requests, follow their progress and open the reports and documents they are allowed to see. MRI's announcement of version 7, in March 2026, lists the **Reach Dashboard** among its expanded modules. MRI also describes **Agora Gateway**, a central page with single sign-on for its applications.

Two cautions. Reach is a licensed module, so confirm what your edition includes. And a portal does not replace account management: it changes what the account manager talks about.

A portal makes four promises. Your own processes keep them, not the software.

:::fig hub
{"title":"Four Promises, Four Habits","alt":"A client portal in the centre with four promises and the habit that keeps each one. You can see your job: field staff tap statuses in real time. You can find your certificate: documents are named, filed and current. You only see your data: segregation is tested with every client login. Our numbers are right: one written definition for each measure.","center":["monitor","Client portal"],"items":[["eye","“You can see your job”","statuses tapped in real time"],["file-text","“You can find your certificate”","documents named, filed and current"],["lock","“You only see your data”","tested with every client login"],["scale","“Our numbers are right”","one definition for each measure"]]}
:::

## Start From the Client's Questions

List questions before you design screens. Collect them in a short meeting with each group.

:::fig quad
{"title":"Three Groups, Three Sets of Questions","alt":"Three client groups and their questions. Site contacts ask how to report a problem, whether anyone has been, and when they are coming. Client facilities managers ask what is open and overdue, whether they are compliant and where the latest certificate is. Senior stakeholders ask whether they get what they pay for and which way the trend goes.","items":[["map-pin","Site contacts","How do I report it? Has anyone been? When?","blue"],["building","Facilities managers","What is overdue? Are we compliant? Where is the certificate?","teal"],["trending-up","Senior stakeholders","Do we get what we pay for? What is the trend?","purple"]]}
:::

The lists differ by contract. A fixed-price client asks about compliance. A client who pays by cost asks about spend.

Every screen should answer a listed question. Every question should have a screen, a report or a phone number. If you show everything, you must answer for everything: internal codes, half-finished notes and statuses that nobody outside understands.

In one invented example, used through this guide, the launch list had eleven questions and version one answered eight. “Has anyone been?” had the request page with the latest client note. “Where is the gas certificate?” had the documents page, filtered by site and asset. “Are we compliant?” had one dashboard tile with its definition underneath. The other three waited for evidence that people needed them.

## Make a Request Arrive in Good Shape

A badly logged request costs more than a phone call, because someone must chase the missing detail.

:::fig chain
{"title":"From “Too Cold” to the Right Priority","alt":"A chain of four boxes. The client picks too cold for Meeting Room 3. The portal maps this to the internal type loss of heating. The criticality of the location is applied. The job is created as P2 with its targets, the same priority a helpdesk operator would give.","items":[["user","“Too cold”","Meeting Room 3"],["shuffle","Loss of heating","internal problem type"],["map-pin","Location","criticality applied"],["target","P2","with its targets"]],"key":3,"good":"**Same result** as a trained helpdesk operator."}
:::

- **Use plain words.** In the example, sixty internal problem types became 22 client choices, such as “toilet not flushing”. Each maps to an internal type and its default priority.
- **Fill in the location.** Start from the requester's own building, so they pick a room and not a site code.
- **Accept a photo.** One picture of a stained ceiling tile answers three questions.
- **Return a reference.** Clients can quote it later.

:::warn
**Emergencies go by phone.** Gas smells, trapped people and flooding must never wait in a queue. Show in red on the first screen which number to phone for each: the gas emergency line for a gas smell, 999 for danger to life, the helpdesk for the rest. Keep it on every page. Ask a new user to show how they would report an emergency, without making the call, and watch what they do.
:::

Watch the share logged as “Other”. If it rises above about 3%, read those requests every month. They usually point to one or two missing choices.

**Train people briefly.** Give the site contacts of each building a fifteen-minute walkthrough. Add a one-page guide: how to report, how to check progress and when to phone. In the example, buildings with the walkthrough sent twice as many portal requests in the first month.

## Show a Status Clients Can Trust

Clients do not need your internal statuses. Show five and keep the detail inside.

:::fig change
{"title":"One Job, Two Views","alt":"Five internal helpdesk statuses on the left and what the client sees on the right. Logged and triaged P3 becomes Logged. Dispatched to engineer 14 becomes Assigned. Attended 09:20 and made safe becomes Attended. Awaiting parts with purchase order raised becomes In progress. Fixed with closure pending becomes Completed.","left":"Helpdesk sees","right":"Client sees","rows":[["phone","Logged, triaged P3","circle-check","Logged"],["truck","Dispatched to engineer 14","user","Assigned"],["shield-check","Attended 09:20, made safe","map-pin","Attended"],["package","Awaiting parts, order raised","refresh-cw","In progress"],["wrench","Fixed, closure pending","check","Completed"]]}
:::

**Keep it current.** A portal is only as fresh as the last tap in the field. Measure how many statuses your field team enters in real time. Open the portal only above about 80%.

**Set a silent-gap rule.** In this example, any open urgent job with no update for six hours is flagged to the contract supervisor. The supervisor posts a note, even if it only says “parts due tomorrow morning”.

**Write notes for the client.** Agree a short style rule with supervisors and check ten notes a week.

| For the engineer | For the client |
|---|---|
| “TRV seized, req new, PO pending” | “Radiator valve faulty. Part ordered, fitting Thursday.” |
| “NFF, monitor” | “No fault found today. We will check again on Monday.” |

:::tip
**Ring the client before they ring you.** With a live portal, the client can see a missed target before your account manager does. A short call that starts “we have seen it, and here is what we are doing” protects the relationship.
:::

Without this discipline, the portal only changes the question. “Has anyone been?” becomes “Why does the portal say nobody has been?”

## File Documents So Anyone Can Find Them

Use one naming rule for every document:

```text
<SITE>_<ASSET>_<DOCTYPE>_<YYYY-MM-DD>.pdf
LKS-B04_BLR-02_GAS-SAFETY_2026-09-14.pdf
```

A client or an auditor then finds the gas certificate for boiler 2 in seconds.

| Document | Filed by | When |
|---|---|---|
| Photos and job sheets | Engineers, from site | At job completion |
| Contractor certificates: gas, lifts, fire alarm | One named person | Within 5 working days of receipt |
| Old certificates | Marked superseded, never deleted | When the new one is filed |

## Build Walls Between Clients

Clients must see only their own sites and data. MRI describes data segregation by facility, contract or region. Confirm how this applies to Reach in your set-up.

:::warn
**Test with a real login for every client**, before launch and after every change to contracts or roles. Where two clients share a building, decide who owns each document type before you file anything. One document in the wrong portal can end a contract.
:::

Walls also wear out from the client's side. People change jobs and nobody tells you. In one example, the first quarterly review found that 31 of 180 accounts (17%) belonged to people who had left or moved site.

:::fig steps
{"title":"The Quarterly Access Review","alt":"Four steps each quarter. Send each client its active users with last login dates. Ask the client to confirm, change or remove each one. Disable accounts unused for 90 days until they are confirmed. When a contract ends, close every account for that client on the last day and keep the audit trail.","items":[["mail","Send users and last logins"],["user-cog","Client confirms, changes or removes"],["lock","Disable accounts unused for 90 days"],["archive","At contract end, close all accounts"]],"cols":4}
:::

Close the accounts on the last day of the contract and keep the audit trail. If you use Agora Gateway, check how accounts are disabled there as well.

These illustrative SQL SERVER queries run on a reporting copy. Table and column names vary by release and configuration.

```sql
-- Silent gap: open urgent jobs with no client-visible update for six hours
SELECT j.job_ref, j.site_code, j.priority, MAX(n.created_at) AS last_update
FROM   jobs j
LEFT JOIN job_notes n
       ON n.job_id = j.job_id AND n.client_visible = 1
WHERE  j.is_open = 1
  AND  j.priority IN ('P1', 'P2')
GROUP BY j.job_ref, j.site_code, j.priority, j.logged_at
HAVING COALESCE(MAX(n.created_at), j.logged_at)
       < DATEADD(hour, -6, SYSDATETIME());

-- Access review: portal accounts not used for 90 days
-- never used: count from the day the account was created
SELECT u.client_code, u.user_name, u.created_at, u.last_login
FROM   portal_users u
WHERE  u.is_active = 1
  AND  COALESCE(u.last_login, u.created_at)
       < DATEADD(day, -90, SYSDATETIME())
ORDER BY u.client_code, u.last_login;
```

## Print One Definition Under Every Number

Some clients combine your data with their own in Power BI. The two can then disagree, and the next meeting is about arithmetic.

| Item | Portal | Client's Power BI |
|---|---|---|
| Suspended tasks | Left out | Counted as missed |
| Month boundary | Local time | UTC |
| Statutory compliance | **96%** | **94%** |

Both are right by their own rules. Agree one written calculation for each measure, use it everywhere and print it under the number. For example: “Statutory tasks completed on time this month. Suspended tasks are left out; their number and reasons are shown beside this figure. The month ends at midnight UK time.” A suspended statutory task can still be due in law, so never hide it.

Use the Reach Dashboard for everyday questions. Keep Power BI for analysis that needs data from outside Evolution. There, row-level security can limit each client to their own data, but only if they have the Viewer role or an app. Test it before you share a report.

## Measure Before and After

In this example, 24 office buildings opened the portal. The team counted calls and emails before launch, then again after 12 weeks.

:::fig bars
{"title":"Status Calls and Emails, Before and After","alt":"Monthly contacts before the launch and after twelve weeks. Status-chasing calls fell from 300 to 110. Document requests by email fell from 40 to 6.","items":[["Status calls, before",300,"300",true],["Status calls, after",110,"110"],["Document emails, before",40,"40",true],["Document emails, after",6,"6"]],"why":"190 fewer calls of four minutes return about 13 hours a month.","note":"Illustrative figures. After means 12 weeks after launch."}
:::

By then, 55% of requests arrived through the portal. One thing did not work: senior stakeholders rarely logged in. They now receive a one-page monthly email with the same definitions and a link.

Track these measures every month, and review them with the client every quarter:

| Measure | What it tells you | Example, week 12 |
|---|---|---|
| Requests through the portal | Adoption | 55% |
| Share of “Other” | Whether the choices still fit | 2.5% |
| Urgent jobs silent for over 6 hours | Status discipline | 4 |
| Certificates filed within 5 working days | Document promise | 96% |
| Segregation tests passed after changes | Safe walls | 100% |
| Difference between portal, dashboard and report | One definition | 0 |
| Survey after completion | Whether clients feel the change | 31% replied, 4.3 out of 5 |

MRI lists an expanded Customer Satisfaction module in version 7. One question after completion is enough. Decide in advance how unanswered surveys count, and read the comments as well as the score. When adoption stalls, the cause is usually local: a building without a walkthrough, or notes that nobody can read.

## Launch in Eight Weeks

:::fig timeline
{"title":"Eight Weeks to the First Wave","alt":"An eight-week plan. Week 1: question meetings and baseline counts. Week 2: plain choices mapped and emergency wording agreed. Week 3: statuses, note style and silent-gap rule. Week 4: documents named and filing owner chosen. Week 5: segregation and sign-in tests. Week 6: definitions written and figures aligned. Week 7: wave one with walkthroughs. Week 8: review, fix and plan wave two.","total":8,"items":[["Questions and baseline",1,1,"blue"],["Plain choices, emergencies",2,2,"sky"],["Statuses, notes, silent gap",3,3,"teal"],["Document names, filing owner",4,4,"green"],["Segregation and sign-in tests",5,5,"red"],["One definition for each measure",6,6,"purple"],["Wave one and walkthroughs",7,7,"yellow"],["Review, fix, plan wave two",8,8,"navy"]],"note":"Weeks from the start."}
:::

Start with a few buildings, so that early lessons reach the later ones. Each week ends with proof, for example a question list signed by the client, or a test log signed by the CAFM administrator.

By week 6, the portal, the dashboard and the report show the same figure for last month. By the end of week 7, every site contact in wave one has logged one test request, marked as a test and closed by the helpdesk.

The plan assumes that field staff already update statuses in real time. If the rate is below about 80%, fix that first. A portal will only expose the gap.

Name one owner for the choices, documents, training, definitions and feedback. Without an owner, people drift back to the phone.

## Ask MRI Six Questions First

1. Which Reach features and dashboard tiles are in our licence and release?
2. How is client data separated in our set-up, by contract, site or region, and how do we test it?
3. Which job fields and notes can clients see, and can we control that for each contract?
4. How are documents shown: by site, asset or type? Can we hide old documents but keep them?
5. Does Reach use Agora Gateway for us, and how are client accounts created and removed?
6. Which usage statistics can we see?

Keep the answers with the design notes. They define what your portal can promise.

:::checklist
{"title":"Ready to open the portal?","items":[["key","Licence confirmed and sign-in tested"],["message-circle","Each client question has a screen, report or phone number"],["shuffle","Plain choices mapped, and photos accepted"],["phone","Emergency numbers on every page, tested with a new user"],["activity","Real-time statuses above about 80%"],["bell","Silent-gap rule live and note style agreed"],["file-text","Document names, filing owners and old versions agreed"],["lock","Every client login tested, and shared buildings decided"],["scale","One definition under every number"],["user","Owner named, baseline counted, survey ready"]]}
:::

The statuses behind the portal come from the helpdesk, so read [define the clock for reactive jobs and SLAs](/insights-mri-evolution-helpdesk-slas) next.

## Sources

- [MRI Software, MRI Evolution Reach](https://www.mrisoftware.com/au/resources/mri-evolution-reach/)
- [MRI Software, MRI Evolution v7, 31 March 2026](https://www.mrisoftware.com/ae/blog/mri-evolution-v7-your-key-to-a-connected-ecosystem/)
- [MRI Evolution, G-Cloud 15 service definition, January 2026](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
- [MRI Software, MRI Evolution product page](https://mrisoftware.com/products/evolution)
- [Microsoft Learn, row-level security with Power BI](https://learn.microsoft.com/fabric/security/service-admin-row-level-security)
