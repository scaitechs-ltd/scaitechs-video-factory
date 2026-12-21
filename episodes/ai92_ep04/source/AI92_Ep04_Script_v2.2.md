---
peer_review: PeerReview_AI92_Ep04_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.2 supersedes v2.1; changes listed in the peer-review file
clearance: public
title: AI92_Ep04 long-video script v2.2
episode: AI92_Ep04
version: v2.2
supersedes: AI92_Ep04_Script_v2.0.md | 10qOBpSfotgMKRm0JjK9UFmhGuSax-ApE
source_article: Maximo Condition Insight and the Maximo AI Service Explained, enriched edition v2.0
author: Flavio Negri
date: 2026-12-20
review: R01 conversion; close no longer says the series is complete (series Maximo Application Suite 9.2 and AI has seven episodes; next is episode five); lengthened by deepening prerequisites, evaluation loop and data readiness from the v2.0 article. Gemini, please check that every dated release and prerequisite matches the v2.0 article and that unconfirmed items say confirm for your release.
---
# Maximo Condition Insight and the Maximo AI Service Explained, for Maximo Application Suite 9.2

WORDS: 1868

## 01 Pieces of evidence, one explanation
BAR: One explanation
NARRATION:
I'm Ada, an AI-generated presenter, and welcome to Maximo Application Suite 9.2 and AI. Most maintenance teams already have the evidence they need, but it sits in five different places. Meter readings are in one place and inspections in another. Failure history lives in work orders, reliability analysis in spreadsheets, and alerts somewhere else again.
With release 9.2, IBM positions Maximo Condition Insight as the capability that reads them together and explains what they mean, in plain language.
QUESTION: Isn't that what health scores already do?
Not quite, and the difference matters. A score tells you how an asset is. Condition Insight aims to tell you why, and what to do next. In this episode we'll unpack what it is, the Maximo AI Service behind it, the controls you'd want, and the data work that decides whether any of it is right.
SCREEN: cards
HEADING: Evidence in five places
- Scattered evidence | Meters, inspections, work orders, spreadsheets, alerts | it sits in five different places
- One explanation | Read together, explained in plain language | explains what they mean
- Why, not how | A score says how; insight aims at why | aims to tell you why

## 02 What Condition Insight is
BAR: What Condition Insight is
NARRATION:
IBM introduced Condition Insight in December 2025 as an agentic AI capability within Maximo Asset Performance Management, powered by watsonx. The 9.2 announcement describes it bringing together work orders, inspections, meter readings and reliability strategies to find patterns and recommend what to do next.
The inputs IBM names are work orders, meter readings, time-series data, alerts, failure mode and effects analysis, inspections and reliability strategies. The outputs are a plain-language explanation of condition, emerging trends, and recommended corrective actions.
There's one phrase to read carefully. IBM says these capabilities will soon be able to create or update work orders automatically, and soon is a future tense. Check the documentation for your release before you plan around it.
Users meet condition insights as a built-in tool of the Maximo Assistant, and a partner reports it can be published as a tool for external agents too. One community tracker, writing in October, still listed Condition Insight as announced rather than documented. So confirm which entitlement and which application deliver it in your release, before you write it into a business case.
SCREEN: flow
HEADING: Inputs to outputs
- Inputs | Work orders, meters, time series, alerts, FMEA, inspections | The inputs IBM names
- Outputs | Plain-language condition, trends, recommended actions | recommended corrective actions
- Future tense | Automatic work orders: confirm for your release | soon is a future tense

## 03 Score, probability, explanation
BAR: Score and explanation
NARRATION:
There are three capabilities here, and each answers a different question. Maximo Health answers how this asset is, with a number. A community post on the 9.2 industry models describes transparent health scores from zero to a hundred, with effective age and end of life, for more than thirty asset types. Maximo Predict, where licensed, answers how likely failure is, and when. And Condition Insight aims to answer why, and what we should do, in words a planner can act on.
They stack like a pyramid. Data capture is at the bottom, with reliability content above it, then scores and predictions, then the AI Service, then Condition Insight, and the assistant and dashboards on top. Weak data at the base weakens every layer, and no amount of work at the top can make up for it. If a meter feed stops, the health score drifts, the prediction loses its signal, and the explanation fills the gap with whatever evidence is left.
An eloquent explanation built on missing meter readings is still wrong. It's simply wrong more convincingly, which makes it more dangerous than a blank score. That's why the second half of this episode spends so long on data.
SCREEN: window
HEADING: Three questions
- Maximo Health | How is this asset? Score 0 to 100 | answers how this asset is
- Maximo Predict | How likely is failure, and when? | how likely failure is
- Condition Insight | Why, and what should we do? | aims to answer why

## 04 The Maximo AI Service
BAR: The Maximo AI Service
NARRATION:
Behind all of this sits one platform component, the Maximo AI Service. IBM's deployment guide lists the features it delivers: problem code recommendations, field value recommendations, the assistant's natural-language queries, similar work order search, and recommendations in Reliability Strategies.
Each feature has a model template, and the guide pairs each with an IBM Granite model. Community sources report that default models changed during 2026. So record which model sits behind each feature in the build you install, and keep that record with the release notes. When a recommendation changes behaviour after an update, that record is the first thing you'll look for.
QUESTION: And what does it cost to run?
Community sources report usage metered in app points by tokens consumed. That's a community report, not an IBM price list, so confirm the commercial terms with IBM or your business partner. Then monitor usage from day one, so you know your real consumption before the first renewal conversation rather than after it.
SCREEN: cards
HEADING: Features of the Maximo AI Service
- Recommendations | Problem codes, field values, Reliability Strategies | problem code recommendations
- Assistant and search | Natural-language queries, similar work orders | similar work order search
- Record the model | Model per feature, per build | record which model sits behind each feature

## 05 Prerequisites and connection
BAR: Prerequisites
NARRATION:
For customer-managed estates, the prerequisites are real. You need a watsonx.ai instance, on premises or as a service, and OpenShift 4.16 or later. The guide publishes a minimum of three primary and six secondary nodes, even for one tenant. Add object storage, DB2, and IBM's licensing services.
Manage connects through three system properties, for the service address, its key and the tenant, followed by a live refresh. You then check health in the AI configuration application. Community sources add that each environment needs its own tenant, so plan development, test and production separately, and confirm that for your release.
Treat the connection like any other integration. Record which tenant each Manage environment points to, who holds the key, and how the key is rotated. When a test environment is refreshed from production, check that it hasn't quietly kept production's connection. A test system calling the production tenant mixes evaluation data with live usage, and makes both harder to trust.
SCREEN: check
HEADING: Before you connect
- Platform | watsonx.ai and OpenShift 4.16 or later | OpenShift 4.16 or later
- Nodes | Three primary and six secondary, even one tenant | three primary and six secondary nodes
- Connection | Three properties, live refresh, health check | three system properties
- Tenants | One per environment; check after refreshes | each environment needs its own tenant

## 06 A platform that moves every month
BAR: Monthly release stream
NARRATION:
The AI Service has its own release stream. There was a feature release in December 2025, then 9.2.0 with the suite in June 2026, and by early December, 9.2.6.
Treat it as a living platform. Security fixes arrive in the same stream, so the fix level becomes a release criterion. And because models and prompts can change, re-run your evaluation after every update.
QUESTION: Monthly updates on top of Manage updates, isn't that a lot of testing?
It is, which is why the evaluation should be small and fixed. Use a set of known assets, known evidence and expected recommendations. Run it in an hour, not a week. Automate what you can, such as loading the evidence and comparing the answers, and keep the results with each release, so you can compare one month with the next and see drift as soon as it starts.
SCREEN: flow
HEADING: Release stream, verified 20 December 2026
- Feature release | December 2025 | a feature release in December 2025
- With the suite | 9.2.0 in June 2026 | 9.2.0 with the suite in June 2026
- Fix level | A release criterion; re-evaluate after updates | the fix level becomes a release criterion

## 07 Controls for advice you can trust
BAR: Controls you can trust
NARRATION:
Here are the controls we'd want. Show recommendations as advice, with the evidence they used, and let an engineer decide. Keep work creation manual until automatic creation is documented, tested and approved for your release. Record the model per build. Know where data is processed and kept, and write it into a data-flow record that your data protection lead has approved.
Give access through role-based security groups, so only the people who act on recommendations can see them. Keep the AI Service patched, and watch usage, with an alert when consumption jumps after an update or a new group of users is given access. A sudden rise is usually a configuration change, and it is cheaper to find it in the first week than at the first invoice. And never let an insight be the only input to a safety-critical deferral, because a deferred inspection on a critical asset needs a named engineer's judgement, not just a recommendation.
SCREEN: check
HEADING: Controls
- Advice, not decision | Show evidence and let an engineer decide | let an engineer decide
- Manual work creation | Until automatic creation is documented and approved | Keep work creation manual
- Safety | Never the only input to a safety deferral | the only input to a safety-critical deferral
- Data flow | Where data is processed and kept, approved | a data-flow record

## 08 Measuring honestly
BAR: Measuring honestly
NARRATION:
Once the controls are in place, measure honestly. Track which recommendations are accepted, adjusted or rejected. Rejections are useful, because they show where the data or the strategies need work. Check that explanations cite the right evidence, and not just plausible evidence. Measure lead time before failures, coverage of critical assets, and planner time saved or spent.
A simple way to start is a fixed evaluation set. Pick perhaps twenty assets from two critical classes, where you already know the history and what a good engineer would recommend. Write the expected answer down before you switch anything on. Then compare what the service says with what you expected, and record why each difference happened.
QUESTION: What if engineers just ignore it?
Then your rejection data will tell you why, if you collect it. Ignored advice is a finding, not a failure. It may mean the explanation is unclear, the evidence is stale, or the strategy behind it is wrong, and each of those has a different owner.
SCREEN: window
HEADING: Evaluation loop
- Outcomes | Accepted, adjusted or rejected | accepted, adjusted or rejected
- Evidence quality | Right evidence, not just plausible evidence | cite the right evidence
- Fixed set | Known assets, expected answers written first | a fixed evaluation set

## 09 Data readiness
BAR: Data readiness
NARRATION:
Condition insight is only as good as the records it reads. Make meters trustworthy: retire duplicates, standardise units, and check reading gaps, because a model can't see a trend in a meter read twice in three years.
The next job is failure reporting. Ask what share of closed corrective work carries failure class, problem, cause and remedy, and profile that by asset class, because averages hide the classes that matter. Move inspections out of free text into structured results. Clean the asset hierarchy, so a pump's history doesn't sit under the wrong system. And bring failure mode and effects analysis studies out of spreadsheets into Reliability Strategies.
If your work logs are in several languages, test early. Community sources report English-only inferencing in 9.2, so confirm for your release.
None of this work is wasted if your AI plans change. Clean meters and complete failure codes make every report, every health score and every migration better. That's why we treat data readiness as part of the upgrade, not as an AI side project.
SCREEN: check
HEADING: Data readiness
- Meters | Retire duplicates, standardise units, check gaps | Make meters trustworthy
- Failure codes | Class, problem, cause and remedy, by asset class | failure class, problem, cause and remedy
- Language | English-only inferencing reported: confirm | English-only inferencing

## 10 Three invented scenarios
BAR: Three invented scenarios
NARRATION:
Here are three invented scenarios. A fictional rail maintainer piloted insights on four hundred traction motors, and got vague answers. Thirty-five per cent of temperature meters had no reading in a year, after a gateway swap. Once the feeds were fixed, insights began citing temperature trends and earlier bearing failures. The first quarter's best output was a list of broken data feeds, and the maintenance team valued it more than any recommendation, because it fixed reporting for everyone.
A fictional airport held its conveyor failure mode studies in two engineers' spreadsheets, so insights couldn't link symptoms to failure modes. After eight weeks loading one conveyor family into Reliability Strategies, accepted recommendations rose from twenty-two to sixty-four per cent.
A fictional water company kept automatic work creation off for critical pumps. Its rule was simple: insights can draft, and engineers decide. Automatic creation would be considered only for low-criticality assets after six months of evaluation data. When an AI Service update changed how recommendations were ranked, its evaluation loop caught it within a week, and nothing had been raised automatically.
SCREEN: cards
HEADING: Synthetic scenarios
- DEMO Rail | 35 per cent of temperature meters silent | a list of broken data feeds
- DEMO Airport | Accepted recommendations 22 to 64 per cent | from twenty-two to sixty-four per cent
- DEMO Water South | Insights draft, engineers decide | insights can draft, and engineers decide

## 11 Checklist and close
BAR: Checklist and close
NARRATION:
Here's the checklist to work through before go-live. Confirm which entitlement delivers Condition Insight in your release. Size or subscribe to the AI Service, check its fix level and record the model per feature. Connect Manage and check health. Pick two or three critical asset classes with good data, and profile their meters, failure codes, inspections and hierarchy. Load the failure mode content, set up the evaluation loop, approve the data flow, monitor usage, and update the safety procedure.
If you start on Monday, start with one critical asset class and its meters, because if the readings aren't there, nothing above them can be right.
The article on the topic page at scaitechs.com has every table and dated source. Next in the series Maximo Application Suite 9.2 and AI: getting Maximo 7.6.1.2 pump data ready for Condition Insight.
This video is general information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures in the examples are synthetic. Features, models and dates change often, so validate with IBM's documentation for your release. The presenter and the voice are AI-generated.
SCREEN: check
HEADING: Checklist
- Entitlement | Which application delivers Condition Insight | Confirm which entitlement delivers
- Start small | Two or three critical asset classes | two or three critical asset classes
- Monday | One asset class and its meters | one critical asset class and its meters
- Next | Pump data ready for Condition Insight | pump data ready for Condition Insight

## SHORT
HOOK: A health score tells you how an asset is, not why.
NARRATION:
Maximo Application Suite 9.2 brings three different questions about your assets. Maximo Health answers how an asset is, with a score from zero to a hundred. Maximo Predict, where licensed, answers how likely failure is, and when. And Maximo Condition Insight aims to answer why, and what to do next, in plain language a planner can act on.
IBM describes Condition Insight as an agentic AI capability that reads work orders, inspections, meter readings, alerts and reliability strategies together. Behind it sits the Maximo AI Service, which also delivers problem code recommendations, field value recommendations and similar work order search.
Two cautions matter before anyone writes a business case. First, IBM says automatic creation of work orders will come soon, which is a future tense, so confirm what your release actually does. Second, the AI Service has its own release stream and moves roughly every month, so the fix level becomes a release criterion, and you re-run a small, fixed evaluation after every update.
But the biggest lesson is about data. An eloquent explanation built on missing meter readings is still wrong, just more convincingly. In one invented scenario, a rail maintainer piloted insights on four hundred traction motors and got vague answers, because thirty-five per cent of temperature meters had gone silent after a gateway swap. The first quarter's best output was a list of broken feeds.
So start with one critical asset class and its meters. Retire duplicate meters, standardise units, check the reading gaps, and make sure closed corrective work carries failure class, problem, cause and remedy. Show every recommendation as advice, with its evidence, and let an engineer decide. Track what is accepted, adjusted or rejected, because rejections show you where the data still needs work. The article on the topic page at scaitechs.com has every table and dated source, and all examples are synthetic.
SCREEN: window
HEADING: Score, probability, explanation
- Health | How is this asset? | answers how an asset is
- Predict | How likely is failure, and when? | how likely failure is
- Condition Insight | Why, and what to do next? | aims to answer why

## REEL
HOOK: The first output of an AI pilot was a list of broken data feeds.
NARRATION:
A fictional rail maintainer switched on condition insights for four hundred traction motors and got vague answers. The reason had nothing to do with the AI itself. Thirty-five per cent of the temperature meters had no reading in a year, after a gateway swap. Once the feeds were fixed, the insights started citing temperature trends and earlier bearing failures. An eloquent explanation built on missing data is still wrong, just more convincingly. So before any AI pilot in Maximo Application Suite 9.2, start with one critical asset class and its meters.
SCREEN: cards
HEADING: Data first, then insight
- Silent meters | 35 per cent with no reading in a year | Thirty-five per cent of the temperature meters
- Start here | One critical asset class and its meters | start with one critical asset class

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
scaitechs.com | Sky Tecks dot com
Maximo Application Suite 9.2 | Maximo Application Suite nine point two
9.2, 9.2.0, 9.2.6 | nine point two, nine point two point zero, nine point two point six
DB2 12 | D B two twelve
watsonx | watson X
watsonx.ai | watson X dot A I
Granite | granite
AI | A I
FMEA | F M E A
OpenShift 4.16 | OpenShift four point one six
Java 25 | Java twenty-five
DEMO Rail, DEMO Airport, DEMO Water South | demo rail, demo airport, demo water south

## CHANGES
- Close corrected: no longer says the series is complete; the series Maximo Application Suite 9.2 and AI has seven episodes, and the close names episode five as next. End card pointers should be updated to match.
- Converted to R01 format: eleven chapters with BAR, NARRATION, QUESTION lines and one SCREEN each; SHORT and REEL added.
- Lengthened from 1,379 to 1,868 spoken words by deepening material already in the episode: a separate prerequisites and connection chapter (tenant per environment, key ownership, refreshed test systems), a separate evaluation chapter with a fixed evaluation set, a deeper data readiness chapter, and model records per build.
- App-point metering kept as a community report with a confirm-with-IBM instruction; English-only inferencing and tenant-per-environment marked confirm for your release.
- Close now carries the full disclaimer; stand-alone one to four word sentences removed (for example "Soon.").
