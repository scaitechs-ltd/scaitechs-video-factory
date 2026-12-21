---
peer_review: "v2.3 (21 Dec 2026): trimmed for the 15:00 cap, peer review in two cycles (see CHANGES). v2.2: Peer review P3b, 21 Dec 2026 (three independent reviews R1 facts, R2 house style and confidentiality, R3 video quality; see PeerReview_MAS92_Ep07_v1.0.md). Supersedes MAS92_Ep07_Script_v2.1.md (1wq2zNpuaoISWOu2HAOePvjWZVJxOu7Sk). Narration changes are listed in the peer review file; presenter is Mark (Gemini Charon)."
clearance: public
title: MAS92_Ep07 long-video script v2.3
episode: MAS92_Ep07
version: v2.3
supersedes: MAS92_Ep07_Script_v2.2.md | 1oNuw4vQrZx3CvgOr3S3bpXhvjPk8e4R4 (kept in source/_deprecated)
source_article: Guide 07 v2.1, Choosing the Right Platform for Maximo Application Suite 9.2
author: Flavio Negri
date: 2026-12-21
review: R01 conversion; subscriber download promise removed (R13); source cited as Guide 07 v2.1; Profile B is Kestrel Moor Networks; lengthened from Guide 07 v2.1 sections 3A, 6.2, 6.5, 7, 10 and 10A. Gemini, please check the weighted-score arithmetic (H2 3.60, Northbrook O3 4.00, Kestrel Moor O1 4.40, Calder Vale O5 3.90) and that no patch number or bulletin date is stated.
---
# Choosing the Right Platform for Maximo Application Suite 9.2: Database, Hosting and a Weighted Scoring Method

WORDS: 1886

## 01 Two decisions, not one
BAR: Two decisions, not one
NARRATION:
I'm Mark, an AI-generated presenter, and this is Moving to Maximo Application Suite 9.2. Most platform debates go wrong in the first five minutes, because people argue about one decision when there are really two. The first is which database engine runs Maximo Manage. The second is where Red Hat OpenShift runs, and who operates it.
The two choices interact, but carry different costs and risks. So we score each one on its own first, and only then score the short-listed combinations. In this episode we'll build the option space, draw the line of responsibility, and run a weighted scoring method on three synthetic organisations.
QUESTION: Isn't this just a cloud strategy question, so if we're Azure first, surely that decides it?
A cloud strategy is a strong signal, and it belongs in the integration and cost scores. It isn't the answer on its own. Later we'll meet an organisation where a cloud first policy, read without its exceptions, points the wrong way.
SCREEN: cards
HEADING: Two decisions, scored separately
- Database engine | DB2, ORACLE or SQL SERVER for Maximo Manage | which database engine runs
- Hosting model | Where OpenShift runs and who operates it | where Red Hat OpenShift runs
- Combine last | Score each alone, then the short-listed combinations | score the short-listed combinations

## 02 The database options
BAR: The database options
NARRATION:
Maximo Manage supports three database families: DB2, ORACLE and SQL SERVER. DB2 can run inside the OpenShift cluster through IBM's operator, or on virtual machines. Microsoft's Azure guidance lists Azure SQL Managed Instance as tested and supported with IBM, and states that Azure SQL Database is not supported. An IBM idea for Amazon RDS for ORACLE with Manage is marked as delivered. For every managed database service, the exact versions still need written confirmation from IBM, so confirm for your release.
Put the two decisions together and you get a combination matrix. The rows are the database options, and the columns are the hosting options, from on premises to the IBM-managed offerings. Green means a public vendor source describes the combination. It doesn't mean every version is supported at your scale. Amber means you ask IBM in writing, and file the answer with the decision.
Manage isn't the whole suite. Maximo Monitor and the IoT applications use DB2 Warehouse, so an organisation that keeps Manage on ORACLE or SQL SERVER, and plans those applications, will run DB2 as well. List every application and add-on you expect to use in the next three years before settling the engine.
SCREEN: check
HEADING: Database options for Maximo Manage
- DB2 | In the cluster through IBM's operator, or on VMs | DB2 can run inside
- Azure SQL | Managed Instance supported; Azure SQL Database not supported | Azure SQL Database is not supported
- Matrix colours | Green documented; amber means ask IBM in writing | you ask IBM in writing
- Rest of the suite | Monitor and IoT use DB2 Warehouse | use DB2 Warehouse

## 03 Five hosting models
BAR: Five hosting models
NARRATION:
Most steering groups short-list five hosting models. H1 is IBM-managed: IBM runs the platform and the suite, and you consume it as a service. H2 is Azure Red Hat OpenShift, where Microsoft and Red Hat run the cluster and you run the suite. H3 is Red Hat OpenShift Service on AWS, the same idea on AWS. H4 is OpenShift in your own data centres, where you run everything. And H5 is partner-hosted, where a partner operates it for you under contract.
Three differences decide most cases. The IBM-managed service is user interface and API driven, so custom Java and direct database integrations don't carry over. Only on premises gives you a fully disconnected, air-gapped installation. And in the partner model, your control is contractual, not technical, so the exit clause matters as much as the service levels.
Every customer-managed model also puts you on a treadmill. OpenShift minor releases arrive roughly three times a year, each with its own end-of-life date, and suite patches are frequent. Plan for at least two OpenShift upgrades and several suite patches a year, each with a regression test.
QUESTION: And what happens if we fall behind on those upgrades?
On Azure Red Hat OpenShift, a cluster outside support loses proactive monitoring and the service level agreement, and is patched only on a best-effort basis. So plot both release calendars across twenty-four months before you sign anything.
SCREEN: flow
HEADING: Five hosting models
- H1 IBM-managed | IBM runs platform and suite as a service | consume it as a service
- H2 and H3 | Managed OpenShift on Azure or AWS; you run the suite | you run the suite
- H4 on premises | You run everything; fully disconnected is possible | fully disconnected, air-gapped installation
- H5 partner-hosted | Control is contractual; check the exit clause | your control is contractual

## 04 Who owns what
BAR: Who owns what
NARRATION:
Here's the line that surprises steering groups most. A managed OpenShift service is not a managed Maximo Application Suite.
Both Microsoft and AWS publish responsibility matrices for their managed OpenShift services. Both leave applications, third-party operators and customer data with the customer. The suite and its DB2 operator sit on your side of that line. So do backups: you back up and restore your own data, and test the restore. Every model claims backups, but only a timed restore of a full-size copy, in the target model, proves your recovery point and recovery time objectives.
Upgrades are a shared job as well. On one service you initiate them, on the other you schedule them, and on both you test. Budget the people accordingly, because one platform engineer is a key-person risk, not a team.
And a UK region tells you where the primary data sits, not where backups, logs, disaster recovery copies and support access sit. Ask for each location in writing. Turn the responsibility table into your own RACI chart, agreed with the provider, before scoring starts.
SCREEN: cards
HEADING: The responsibility line
- Not the suite | Managed OpenShift does not manage Maximo Application Suite | not a managed Maximo Application Suite
- Backups are yours | Prove recovery with a timed full-size restore | only a timed restore
- Upgrades are shared | You initiate or schedule, and you always test | on both you test
- UK region | Ask where backups, logs and support access sit | Ask for each location in writing

## 05 Constraints before scores
BAR: Constraints before scores
NARRATION:
Some facts can't be weighted away. IBM documents that the upgrade to Maximo Manage keeps the database platform. You can't upgrade an IBM Maximo 7.6.1.2 deployment on ORACLE straight into a DB2 Manage deployment. An engine change is a separate project, before or after the upgrade, with its own test cycle and budget.
And DB2's ORACLE compatibility mode isn't a shortcut. IBM has said it is not officially supported for Manage. So every piece of PL/SQL around Maximo must be counted and rewritten if you leave ORACLE. Count procedures, triggers, views, saved queries and integration SQL, because each one becomes a line in the estimate.
Then apply the hard constraints, before anyone scores. Remove any option that is not supported for your release with no written route to support. Remove any option that fails a mandatory security or residency control, can't meet a legally or contractually fixed date, or breaches a licence term you can't renegotiate. Typical removals are the IBM-managed service when custom Java must be kept, and the hyperscaler services when data must stay in your own accredited data centres. Skip this step and a high score elsewhere can quietly compensate for a failure that should have been final.
SCREEN: check
HEADING: Fixed constraints and pass or fail rules
- Same platform | The upgrade keeps the database platform | keeps the database platform
- No shortcut | Compatibility mode not officially supported for Manage | not officially supported for Manage
- Hard constraints | Remove failing options before any scoring | before anyone scores

## 06 The weighted scoring method
BAR: Weighted scoring method
NARRATION:
The method has six steps. Agree the options, then agree the weights before anyone scores, adding up to a hundred. Score each option from one to five in a workshop, with the evidence on screen. Calculate the totals, test sensitivity, and record the decision with a review date.
For hosting there are seven criteria: control, cost profile, skills, compliance, upgrade cadence, integration and data residency. The default weights are fifteen each, except upgrade cadence at ten, because it overlaps with skills. Here they are, scored for a generic mid-sized organisation. Multiply each weight by its score, add them up, and divide by a hundred. For Azure Red Hat OpenShift, the products add up to three hundred and sixty, so the score is 3.60. On premises edges ahead at 3.65. The honest result is almost a tie.
QUESTION: So the method doesn't actually pick a winner?
Not for a generic organisation, and that's the point. Your own weights and constraints break the tie. The two hyperscaler services score identically here, because at this level they are equivalent services. What separates them is your landing zone, identity, analytics platform and commercial agreements, which you score under integration and cost.
Then test sensitivity: move each of the top three weights by five points either way. If the ranking changes, the decision depends on that weight, and the steering group should discuss it.
SCREEN: window
HEADING: Baseline hosting matrix, illustrative only
- H2 arithmetic | Sum of weight times score 360, divided by 100 | three hundred and sixty
- Near tie | H4 3.65, H2 and H3 3.60 | The honest result is almost a tie
- Sensitivity | Move top three weights five points either way | move each of the top three weights

## 07 Three organisations, three answers
BAR: Three organisations
NARRATION:
Now the full ten criteria, on three synthetic organisations, with five combined options.
Northbrook Water runs ORACLE, with about nine hundred users, several thousand lines of PL/SQL feeding regulatory returns, three experienced ORACLE administrators, and nine months to go live. With the default weights, keeping ORACLE on OpenShift in a public cloud scores 4.00, well clear of the rest, because it avoids a rewrite on the critical path. Its support score is only three, because the exact ORACLE hosting service on Azure still needs a written IBM position. A sensible plan is to upgrade on ORACLE now and re-run the scoring in two years.
Kestrel Moor Networks is an invented regulated energy network operator with about six hundred users, already on DB2. Its data must stay in its own accredited data centres, with vetted administrators. Security is raised to a weight of twenty-five, and DB2 in its own cluster on premises scores 4.40. The two public cloud options tie lower down, at 3.05, and that's where sensitivity testing earns its keep. This is the organisation where a cloud first policy points the wrong way.
Calder Vale Facilities has about two hundred and fifty users and two people in IT, with no database administrator. Skills weigh twenty and timeline fifteen. The IBM-managed service comes first at 3.90, with SQL SERVER on a Microsoft-managed database a credible fallback at 3.50.
QUESTION: Three different winners, so which one is right?
All three are right, each for its own organisation. And every first choice still carried an open item that needed written confirmation from IBM.
SCREEN: cards
HEADING: Three synthetic organisations
- Northbrook Water | Keep ORACLE: 4.00, open item on Azure hosting | Northbrook Water runs ORACLE
- Kestrel Moor Networks | Regulated energy network operator; DB2 on premises 4.40 | Kestrel Moor Networks is an invented
- Calder Vale Facilities | Two-person IT team; IBM-managed first at 3.90 | Calder Vale Facilities has

## 08 Bad reasons and pitfalls
BAR: Bad reasons and pitfalls
NARRATION:
Some reasons for choosing a platform come up often, and none is sufficient on its own. We have always used it is a real advantage, and it scores on skills and migration, but it doesn't replace scoring the rest. It comes free with the suite confuses an entitlement with a zero cost, because operating, skilling and recovery all cost money, and entitlements carry conditions in your contract.
Managed services mean no database administrator is another. Managed services remove infrastructure tasks, not database ownership. Query tuning, indexes, data quality, security and restore testing remain yours.
After sign-off, the same pitfalls keep surfacing. Teams choose the IBM-managed service without a customisation inventory. They put the database in a data centre and OpenShift in a public cloud, and only then measure the round-trip latency. They leave non-production out of the cost model, which flatters the customer-managed options. Each is cheap to prevent before signing.
SCREEN: check
HEADING: Reasons that are not enough
- Familiarity | Scores on skills and migration, nothing more | it scores on skills and migration
- Free with the suite | An entitlement is not a zero cost | entitlements carry conditions
- No DBA needed | Tuning, indexes and restore tests remain yours | restore testing remain yours
- Latency | Measure round trips before splitting sites | measure the round-trip latency

## 09 Questions for the steering group
BAR: Steering group questions
NARRATION:
Before anyone signs, the steering group should answer these questions with evidence, not opinion. Where is the compatibility report for our exact versions, saved on the day we decided? Does the plan change the database engine, and if so, is that a separate, budgeted project? How many engine-specific objects and stored queries have we counted? Have we migrated a full-size copy in a trial, and how long did it take? Have we proved our recovery objectives in a timed test? Where does every copy of our data sit? And what would it take to leave in five years?
If more than three of those questions have no evidence-based answer, the decision isn't ready.
QUESTION: We've already chosen a platform, so is it too late to check?
It's never too late to check. Applied honestly, the method either confirms your decision or overturns it, and either way you can explain why to the board. Then give every item marked to confirm an owner and a date.
SCREEN: check
HEADING: Ready to sign?
- Evidence | Compatibility report saved on the day of decision | compatibility report for our exact versions
- Trial migration | Full-size copy migrated and timed | migrated a full-size copy
- Readiness rule | More than three unanswered means not ready | the decision isn't ready
- Owners | Every to-confirm item has an owner and date | an owner and a date

## 10 Close
BAR: Close
NARRATION:
There are two decisions, and you score them separately. Apply the constraints before the scores. Agree the weights first, and show evidence for every number. The guide Choosing the Right Platform for Maximo Application Suite 9.2 has the combination matrix, the responsibility table and every scoring example. The article on the topic page at scaitechs.com has the full detail.
This video is general information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures in the examples are synthetic. The presenter and the voice are AI-generated, so always validate with the vendor's documentation and your own testing.
SCREEN: cards
HEADING: Three takeaways
- Two decisions | Database engine and hosting, scored separately | you score them separately
- Constraints first | Remove failing options before scoring | constraints before the scores
- Weights first | Agreed before scoring, evidence for every number | evidence for every number

## SHORT
HOOK: Your cloud strategy is not your platform decision.
NARRATION:
Moving to Maximo Application Suite 9.2 means two platform decisions, not one. The first is which database engine runs Maximo Manage: DB2, ORACLE or SQL SERVER. The second is where Red Hat OpenShift runs, and who operates it. Score them separately, then score the short-listed combinations, so neither decision hides inside the other.
Start with the line that surprises steering groups most. A managed OpenShift service is not a managed Maximo Application Suite. On Azure Red Hat OpenShift or Red Hat OpenShift Service on AWS, the provider runs the cluster, but the suite, its DB2 operator, your data and your backups stay with you. You also test every upgrade.
Then apply the hard constraints before anyone scores. The upgrade keeps the database platform, so an engine change is a separate project. Remove any option that fails a mandatory residency rule or a fixed date.
Now score with seven hosting criteria, weights agreed first, each option scored from one to five with evidence. For a generic mid-sized organisation the result is almost a tie: on premises at 3.65, the two managed OpenShift services at 3.60. That is the honest answer, because your own weights and constraints break the tie.
Run the full method on three synthetic organisations and you get three different winners. A water utility with thousands of lines of PL/SQL keeps ORACLE. Kestrel Moor Networks, an invented regulated energy network operator, keeps DB2 in its own data centres. A small facilities company with no database administrator picks the IBM-managed service. Every winner still carried an open item that needed written confirmation from IBM, and that is the point of the method: it shows exactly where evidence is still missing.
The weights did the work, which is why they are agreed before scoring. The article on the topic page at scaitechs.com has the full detail. All organisations and figures are synthetic.
SCREEN: cards
HEADING: Choosing the platform
- Two decisions | Engine and hosting, scored separately | two platform decisions, not one
- Responsibility | Managed OpenShift does not manage the suite | not a managed Maximo Application Suite
- Near tie | Generic baseline: 3.65 versus 3.60 | the result is almost a tie

## REEL
HOOK: Three organisations, one method, three different winners.
NARRATION:
Choosing a platform for Maximo Application Suite 9.2 is two decisions: the database engine, and where OpenShift runs. Score them separately, then combine. For a generic organisation the weighted scores come out almost tied, at 3.65 and 3.60, and that is honest. Your own weights break the tie. A water utility with heavy PL/SQL keeps ORACLE. An invented energy network operator keeps DB2 in its own data centres. A two-person IT team picks the IBM-managed service. Agree the weights before anyone scores, and apply the hard constraints first. The article on the topic page at scaitechs.com has the full method.
SCREEN: cards
HEADING: Weights decide
- Two decisions | Database engine and OpenShift hosting | the database engine, and where OpenShift runs
- Weights first | Agreed before anyone scores | Agree the weights before anyone scores

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
scaitechs.com | Sky Tecks dot com
Maximo Application Suite 9.2 | Maximo Application Suite nine point two
IBM Maximo 7.6.1.2 | I B M Maximo seven point six point one point two
DB2 | D B two
ORACLE | ORR-uh-kul
SQL SERVER | sequel server
Azure SQL | Azure sequel
PL/SQL | P L sequel
RDS | R D S
AWS | A W S
IoT | I O T
API | A P I
RACI | racy
H1, H2, H3, H4, H5 | H one, H two, H three, H four, H five
3.60, 3.65, 3.10, 3.15 | three point six oh, three point six five, three point one oh, three point one five
4.00, 4.40, 3.05, 3.90, 3.50 | four point oh oh, four point four oh, three point oh five, three point nine oh, three point five oh
Guide 07 v2.1 | guide oh seven, version two point one
Kestrel Moor Networks | Kestrel Moor Networks

## CHANGES
- v2.3 (21 Dec 2026): trimmed for length (v2.2 measured 15:01 with Azure Ollie, over the 15:00 cap). About 107 spoken words abbreviated without changing any figure, public-source statement, caution, disclaimer or AI-presenter notice: dropped the spoken pointer to the next video (the end card still names it), the repeated "weights did most of the work" line (the close keeps "agree the weights first"), the "one more point" lead-in and the "every step of the arithmetic" aside; shortened the combination-matrix column list (the matrix shows every column), the green-cell legend, the partner-hosted line, the differences lead-in, the tie-breaker sentence, the sensitivity line, the bad-reasons lines, the steering-group lead-in, the too-late answer and the close's opening; a cloud first policy now "points the wrong way" in both places. Scene cues re-placed in scene plan v3.2. Peer review, cycle 1: restored "you expect to use", made the hyperscaler sentence end on "equivalent services" and the tie-breaker clause read "which you score under integration and cost"; cycle 2: approved; independent review (coordinator): APPROVE with three fixes, applied: "can quietly compensate", the S65 checklist item "Engine change: a separate, budgeted project?", and "tie lower down, at 3.05, and that's where sensitivity testing earns its keep" (no figure, source statement, caution, disclaimer, AI notice or anchor lost; builder and word-for-word check pass). The review was run by the trimming agent itself, as no separate reviewer agent was available.
- Converted to R01 format: ten chapters with BAR, NARRATION, QUESTION lines and one SCREEN each; SHORT and REEL added.
- Removed the subscriber workbook download promise (R13); the close now points to the article on the topic page at scaitechs.com.
- Source citation updated from Guide 07 v2.0 to Guide 07 v2.1.
- Profile B named Kestrel Moor Networks, an invented regulated energy network operator, consistent with Guide 07 v2.1; scores unchanged (O1 4.40, O2 and O3 3.05).
- Lengthened from about 1,500 to 1,993 spoken words with material already in Guide 07 v2.1: seven hosting criteria and default weights, workshop scoring, hard-constraint removals, Northbrook support score and re-score plan, and a new chapter on bad reasons and hosting pitfalls (sections 10 and 10A).
- Close now carries the full disclaimer and names episode eight as next.
- Gemini Guide07 v2.1 reviews: no patch release number, security bulletin date or AWS announcement date is cited in the script, so those points need no script change; the two style points concern guide citations not used in the script.
- Stand-alone one to four word sentences removed from narration.
