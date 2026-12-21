---
clearance: public
title: EVO_Ep09 long-video script v2.0
episode: EVO_Ep09
version: v2.0
supersedes: "v1.3 factory text (no v2 in Drive)"
source_article: C06_Article_Client_Reporting_Portals_Reach_v1.1.md (article v1.1)
author: Flavio Negri
date: 2026-12-20
review: New R01 script v2.0 from article v1.1, enriched with client-question mapping, a synthetic launch with baseline metrics, pitfalls and a checklist. Gemini to check that every MRI Evolution Reach claim stays within MRI Software public material (request logging, progress tracking, authorised reports and documents, Reach Dashboard named in v7 blog) and that nothing reads as a real client or engagement.
---
# Client Portals With MRI Evolution Reach: Visibility for FM Clients Without Extra Workload

WORDS: 1821

## 01 The phone call nobody needs
BAR: The call nobody needs
NARRATION:
It's ten past four on a Thursday. A site contact rings the helpdesk for the third time this week. The question is always the same: has anyone been out yet?

The helpdesk operator opens the job, reads the notes, and says an engineer attended this morning and parts are on order. The call takes four minutes. Nobody learns anything new, and the operator is not answering the next caller, who might have a real problem.

Multiply that by every site and every client, and you have one of the largest sources of avoidable helpdesk traffic in facilities management.

A client portal sits between the client and the provider. Clients see what is happening at their buildings without phoning. Providers show their performance without spending days assembling a monthly pack.

In this episode we look at MRI Evolution Reach, using only what MRI Software says about it publicly, and then at the design work that decides whether a portal builds trust or simply generates new questions.
QUESTION: Isn't a portal just a website with a login?
Technically, yes. Practically, it's a promise. Everything the client sees becomes a commitment, so the preparation matters more than the screens.
SCREEN: cards
HEADING: Why a portal at all
- Status chasing | Repeated calls asking whether anyone has attended | has anyone been out yet
- Helpdesk time | Four minutes per call with nothing new learned | The call takes four minutes
- A promise | Everything the client sees becomes a commitment | it's a promise

## 02 What MRI says about Reach
BAR: What MRI says about Reach
NARRATION:
Let's be precise about the product. MRI Software's public resource page describes MRI Evolution Reach as a client engagement portal for facilities management.

According to that page, clients can log maintenance requests themselves, review the progress of their requests, and access authorised reports and documentation. MRI frames the aim as driving efficiencies and customer satisfaction, while freeing the helpdesk to focus on client experience.

MRI's public blog on MRI Evolution version seven also lists a Reach Dashboard among the modules it highlights, without giving detail.

That's the extent of the public description. Specific dashboards, configuration options, licensing and editions should all be confirmed with MRI Software for your release. When we talk about design in the rest of this episode, we are describing good practice for client portals in general, and it applies whichever platform holds the data.
SCREEN: check
HEADING: Publicly described capabilities
- Log requests | Clients log maintenance requests themselves | log maintenance requests themselves
- Track progress | Clients review the progress of their requests | review the progress of their requests
- Reports and documents | Access to authorised reports and documentation | authorised reports and documentation
- Everything else | Dashboards, configuration, licensing: confirm for your release | confirmed with MRI Software for your release

## 03 Three jobs a portal must do
BAR: Three jobs of a portal
NARRATION:
A portal earns its place if it does three jobs.

First, it reduces avoidable contact. If clients can see the status of their request, a large share of status-chasing calls simply disappear.

Second, it builds confidence through transparency. A client who can see that statutory tasks are done, and that reactive jobs are attended on time, is far more likely to trust the provider during a difficult conversation, such as a missed target or a budget overrun.

Third, it becomes a single source for documents. Certificates, inspection reports and contract reports sit in one place, instead of being scattered across a dozen email threads and a shared drive that only one person understands.

If a portal does none of these, it is decoration. If it does one badly, for example showing stale statuses, it actively damages trust. So before configuring anything, decide which of the three jobs matters most to each client, and design for that first.
SCREEN: cards
HEADING: What a portal is for
- Fewer calls | Status visible, so status-chasing calls disappear | reduces avoidable contact
- Transparency | Clients see statutory and reactive performance | builds confidence through transparency
- One document source | Certificates and reports in one place | a single source for documents

## 04 Start with the client's questions
BAR: The client's questions
NARRATION:
The best portal projects start with a list of questions, not a list of screens. Write down what each client audience actually asks.

Building users and site contacts ask: how do I report a problem, what is happening with the issue I reported, and when will someone attend?

Client facilities managers ask: what is open at my sites and what is overdue, are we compliant on statutory maintenance, and where is the latest certificate for a given asset?

Senior stakeholders ask: is the contract performing against its service levels, what are the trends in reactive volumes and costs, and where are the risks?

Each audience needs a different depth. A site contact wants a simple form and a status. A senior stakeholder wants a handful of trend lines, not a job list.
QUESTION: Can one portal really serve all three audiences?
It can, if access and content are designed by audience from day one. Map each question to a page, a report or a document, and anything without an owner waits for phase two.
SCREEN: flow
HEADING: Three audiences, three depths
- Site contacts | Report a problem, see status, know attendance | how do I report a problem
- Client FM managers | Open work, overdue, compliance, certificates | are we compliant on statutory maintenance
- Senior stakeholders | Service levels, trends and risks | a handful of trend lines

## 05 Designing the request form
BAR: Designing the request form
NARRATION:
Self-service requests only help if they arrive in good shape. A badly logged request costs the helpdesk more than a phone call, because someone has to chase the missing detail.

Use plain-language problem types. A client should pick "toilet not flushing", not an internal trade code. Map the plain-language list to your internal problem types behind the scenes. Keep the list short, because a list of sixty options ends with everyone choosing "other".

Make location selection easy, limited to the client's own sites and buildings, with rooms only where they matter.

Let requesters attach a photograph. A picture of a dripping valve often saves a wasted visit with the wrong parts.

Route emergencies clearly. Safety-critical issues must be phoned in, and the emergency number should be on every page. A leak logged on a portal at six on a Friday evening needs a phone call, not a queue.

Finally, every request should return a reference the client can quote.
SCREEN: check
HEADING: A request that arrives ready
- Plain language | Client-friendly problem types mapped to internal codes | Use plain-language problem types
- Own locations | Only the client's sites, rooms where relevant | limited to the client's own sites
- Photographs | A picture often saves a wasted visit | attach a photograph
- Emergencies by phone | Number on every page, never queued | Route emergencies clearly

## 06 Status clients can trust
BAR: Status clients can trust
NARRATION:
Status is where portals most often disappoint. If internal statuses are technical, or updated late, the client sees confusing or stale information, and the phone starts ringing again.

Show a simplified status set. Logged, assigned, attended, completed and closed is usually enough. Internal sub-statuses, such as awaiting quote approval or awaiting parts, can stay internal or be grouped under a single client-friendly label.

Keep statuses current. The portal is only as good as the discipline of engineers and planners in updating jobs. If an engineer completes a job at ten and updates it at four, the client spends six hours believing nothing happened.

Decide which notes are client-visible, and train staff to write those notes for a client audience. "Isolated, parts ordered, return Tuesday" helps. Internal shorthand, or a frustrated comment about access, does not.
QUESTION: Should we fix status discipline before launch or after?
Before. Measure how quickly jobs are updated today. If the answer is days rather than hours, fix that first, or the portal will publish the problem to your client.
SCREEN: flow
HEADING: A client-facing status set
- Logged | Request received and referenced | Logged, assigned, attended
- Simplified | Internal sub-statuses stay internal or grouped | can stay internal
- Current | Updated when work happens, not hours later | Keep statuses current
- Client notes | Written for a client audience | Isolated, parts ordered, return Tuesday

## 07 Reports, documents and boundaries
BAR: Documents and boundaries
NARRATION:
MRI's public description mentions access to authorised reports and documentation. Three practical points.

Control what each client sees. Clients must only see their own sites and their own data, with no exceptions. MRI's product page describes data segregation by facility, contract or region. Confirm with MRI Software how that applies to the portal in your configuration, and test it with a real login for each client before launch.

Name documents consistently. A certificate called "Gas Safety Certificate, DEMO Riverside House, Boiler 2, November 2026" can be found in seconds. A file called "Scan underscore zero zero four two" cannot.

Agree a publishing routine. Who uploads the document, who checks it, and how many working days after the visit it must appear. Without a routine, the document library is complete for a month and then quietly decays.

One more boundary to agree: what happens when a client leaves, or a site moves to another provider. Decide in advance which documents stay available, for how long, and who removes access. It's much easier to agree that at the start than during an exit.
SCREEN: cards
HEADING: Documents clients can find
- Segregation | Each client sees only their own sites and data | only see their own sites
- Test logins | One real test login per client before launch | test it with a real login
- Naming | Type, site, asset and date in every file name | Name documents consistently
- Routine | Who uploads, who checks, by when | Agree a publishing routine

## 08 When to add Microsoft Power BI
BAR: When to add Power BI
NARRATION:
Some clients want richer analysis than a portal provides, for example combining facilities data with their own property, energy or finance data. Microsoft Power BI is commonly used for that. Two cautions.

Keep one set of definitions. If the portal says ninety-six per cent compliance and the Microsoft Power BI report says ninety-four, trust erodes immediately, and the next meeting is about arithmetic instead of buildings. Agree one calculation for each measure, write it down, and use it in both places.

Respect data boundaries. Row-level security in Microsoft Power BI can restrict each client to their own data, but only if it is designed and tested properly. Test every role before sharing anything.

Our view: for most clients, a well-run portal covering requests, status and documents, plus a concise monthly performance report, meets the need. An external reporting layer adds most value for large or multi-provider clients.
QUESTION: What if we run more than one platform across our contracts?
Then align status sets, service-level definitions and document naming across platforms, so every client gets comparable visibility whichever system holds their data.
SCREEN: window
HEADING: Portal plus external reporting
- One definition | Same calculation in portal and report | Keep one set of definitions
- Row-level security | Each client restricted to their own data | Row-level security in Microsoft Power BI
- Mixed platforms | Align statuses, definitions and naming | align status sets

## 09 A synthetic launch, measured
BAR: A synthetic launch
NARRATION:
Here's a synthetic example. DEMO Brightfield Services, a fictional provider, launches a portal for its fictional client DEMO Larkspur Estates, with twenty-four office buildings.

Before launch, the team takes a baseline. No requests arrive through a portal, because there isn't one. The helpdesk takes about three hundred status-chasing calls a month. Document requests arrive by email around forty times a month.

They prepare first. Sixty internal problem types become twenty-two plain-language options. Status updates are measured, and engineers on two contracts move from end-of-day updates to updating on completion.

Twelve weeks after launch, in this synthetic example, forty-six per cent of requests arrive through the portal. Status-chasing calls fall to about one hundred and seventy a month. Re-triage of portal requests drops from eighteen per cent in the first fortnight to seven per cent, after the problem list is trimmed again. Document emails fall to under ten.

None of these figures describes a real product or client. The point is the method: baseline first, then measure the same things after launch.
SCREEN: cards
HEADING: Synthetic results after 12 weeks
- Portal share | 46 per cent of requests logged through the portal | forty-six per cent of requests
- Status calls | Down from about 300 to 170 a month | about one hundred and seventy a month
- Re-triage | From 18 to 7 per cent after trimming | drops from eighteen per cent
- Baseline first | Measure before launch, then the same after | baseline first

## 10 Pitfalls and checklist
BAR: Pitfalls and checklist
NARRATION:
Four pitfalls appear again and again.

Launching before status discipline is in place, so clients see stale jobs and lose confidence in week one. Too many problem types, so clients give up and pick "other". Unclear emergency routing, so a safety issue waits in a queue. And no owner, because someone must own portal content, training and feedback, or the portal drifts.

Now the checklist. Client questions listed by audience. Plain-language problem types mapped to internal codes. Locations limited to each client's own sites. Emergency number on every page. A simplified status set, with update discipline measured. Client-visible notes defined and staff trained. Segregation tested with one login per client. Document naming and a publishing routine agreed. One definitions sheet shared with any external report. A baseline taken before launch, and a named portal owner.

If you can tick every line, launch with one friendly client first, collect their feedback for a month, and only then roll out to the rest.
SCREEN: check
HEADING: Portal launch checklist
- Questions by audience | Site contacts, FM managers, senior stakeholders | Client questions listed by audience
- Status discipline | Simplified set, update speed measured | update discipline measured
- Segregation tested | One test login per client | one login per client
- Owner and baseline | Named owner, metrics taken before launch | a named portal owner

## 11 Close
BAR: Close
NARRATION:
To sum up. MRI Evolution Reach is publicly described as a client engagement portal for logging requests, tracking progress and accessing authorised reports and documents. Its value depends on preparation: plain-language request forms, a simplified and current status set, strict data segregation, well-named documents, and one set of definitions shared with any external report.

The article on the topic page at scaitechs.com has the full detail and the source links. Next in the series: CAFM versus IWMS, and how to choose the right platform.

This video is general information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures are synthetic. MRI Evolution is a product of MRI Software, and Sky Tecks is independent of it. The presenter and voice are AI-generated.
SCREEN: cards
HEADING: Three takeaways
- Prepare first | Forms, statuses and segregation before launch | Its value depends on preparation
- One definition | Portal and reports must agree | one set of definitions
- Next episode | CAFM versus IWMS: choosing the right platform | CAFM versus IWMS

## SHORT
HOOK: Your client portal can damage trust faster than it builds it.
NARRATION:
Here is a question every facilities helpdesk knows: has anyone been out yet? It's one of the biggest sources of avoidable calls in facilities management, and a client portal is supposed to make it disappear.

MRI Software publicly describes MRI Evolution Reach as a client engagement portal: clients log maintenance requests themselves, review the progress of those requests, and access authorised reports and documentation. Anything beyond that, such as dashboards, configuration or licensing, you should confirm for your release.

But the portal is the easy part. Three things decide whether it works.

First, the request form. Use plain-language problem types, like "toilet not flushing", mapped to internal codes behind the scenes. Keep the list short, or everyone picks "other". Allow photographs. And put the emergency number on every page, because a leak logged at six on a Friday needs a phone call, not a queue.

Second, status. This is where most portals disappoint. Show clients a simple set: logged, assigned, attended, completed, closed. And keep it current. If an engineer finishes at ten and updates at four, your client spends six hours thinking nothing happened. Measure update discipline before you launch, not after.

Third, boundaries and definitions. Each client sees only their own sites and data, tested with a real login per client. And if the portal says ninety-six per cent compliance while a Microsoft Power BI report says ninety-four, trust is gone. One definition per measure, used everywhere.

Take a baseline before launch: portal share of requests, status-chasing calls, re-triage rate and document emails. Then measure the same things after twelve weeks. In our synthetic example, status-chasing calls fell from about three hundred a month to about one hundred and seventy, once the problem list was trimmed and engineers updated jobs on completion. And name a portal owner, because someone has to own content, training and feedback.

The full episode and the article on the topic page at scaitechs.com have the detail. General information only; all examples are synthetic.
SCREEN: check
HEADING: Three things that decide a portal
- Request form | Plain language, photos, emergencies by phone | plain-language problem types
- Current status | Simple set, updated when work happens | keep it current
- One definition | Same numbers in portal and reports | One definition per measure

## REEL
HOOK: Has anyone been out yet?
NARRATION:
That single question fills facilities helpdesks every day. A client portal such as MRI Evolution Reach, which MRI Software describes as letting clients log requests and track their progress, should make it disappear.

But only if the status is current. If an engineer finishes a job at ten and updates it at four, your client sees six hours of nothing, and the phone rings again.

So fix update discipline before launch. Show a simple status set. Put the emergency number on every page. And make sure the portal and your reports use one definition for every measure.

Full episode on the topic page at scaitechs.com. All examples synthetic.
SCREEN: cards
HEADING: Before you launch a portal
- Current status | Update when work happens | fix update discipline before launch
- Simple set | Five statuses clients understand | a simple status set
- One definition | Portal and reports agree | one definition for every measure

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
MRI Evolution | M R I Evolution
MRI Evolution Reach | M R I Evolution Reach
MRI Software | M R I Software
Microsoft Power BI | Microsoft Power B I
CAFM | caff-em
IWMS | I W M S
FM | F M
DEMO | demo
scaitechs.com | Sky Tecks dot com

## CHANGES
- New v2.0 from article v1.1 (C06); supersedes the v1.3 factory text, as no v2 script existed in Drive.
- Rebuilt in R01 format: 11 chapters with BAR, SCREEN items and verbatim anchors, SHORT, REEL and pronunciation table.
- Added an opening helpdesk scenario, an audience-to-question mapping, and challenger questions on scope, launch sequencing and mixed platforms.
- Added a synthetic launch (DEMO Brightfield Services and DEMO Larkspur Estates) with baseline and 12-week figures, all invented.
- Added a pitfalls and launch checklist chapter; Reach claims kept to MRI Software public material, everything else marked as general good practice or "confirm for your release".
- Close carries the full disclaimer, the AI presenter notice and points to the article on the topic page instead of any download area.
