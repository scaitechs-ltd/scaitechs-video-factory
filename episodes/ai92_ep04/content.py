# Maximo Application Suite 9.2 and AI, Episode 4: Maximo Condition Insight and the Maximo AI Service.
# Source of truth: scaitechs.com article "Maximo Condition Insight and the Maximo AI Service 9.2.0 Explained for IBM Maximo 7.6 Teams". Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec
from series_ai92 import cards

EP = ep_meta("AI92", 4, "Article 'Maximo Condition Insight and the Maximo AI Service 9.2.0 Explained for IBM Maximo 7.6 Teams' (scaitechs.com, Insights)", version="1.0")
EP["date"] = "13 December 2026"
EP["summary"] = "What IBM has published about Maximo Condition Insight and the Maximo AI Service in Maximo Application Suite 9.2: inputs, outputs, features, prerequisites, how it relates to Maximo Health, and the data readiness work IBM Maximo 7.6 teams can start now."
EP["article_url"] = "https://www.scaitechs.com/insights-mas92-condition-insight-ai-service"
EP["tags"] = "#Maximo #MaximoApplicationSuite #IBMMaximo #ConditionBasedMaintenance #APM #AssetManagement"
EP["sections"] = [
 title_sec("AI92", 4),

 {"id": "01", "chapter": "Condition Data in Pieces", "bar": "Introduction", "narration":
  "Condition-based maintenance has been a goal in most asset-intensive organisations for years. The data usually exists in pieces: meter readings in one place, inspection results in another, failure history in work orders, and reliability analysis in spreadsheets. "
  "With Maximo Application Suite 9.2, IBM positions Maximo Condition Insight as the capability that brings those pieces together and explains what they mean. "
  "In this episode we summarise IBM's public announcements and documentation on Condition Insight and the Maximo AI Service, and the preparation IBM Maximo 7.6 teams can start now. Our own interpretation is marked as such.",
  "visual": cards("Condition Data Lives in Pieces", [
     ("Meter readings", None, "meter readings in one place", "blue"),
     ("Inspection results", None, "inspection results in another"),
     ("Failure history", "In work orders", "failure history in work orders"),
     ("Reliability analysis", "In spreadsheets", "reliability analysis in spreadsheets", "amber")], cols=4)},

 {"id": "02", "chapter": "What Maximo Condition Insight Is", "bar": "What it is", "narration":
  "IBM introduced Maximo Condition Insight in an announcement dated 5 December 2025, describing it as an agentic AI capability within Maximo Asset Performance Management, built on IBM watsonx. "
  "In the 9.2 announcement of 25 June 2026, IBM explains that it combines work orders, inspections, meter readings and reliability strategies to spot patterns in asset behaviour and recommend next steps. "
  "Across the two announcements, the inputs IBM names are work orders and work history, meter readings and time-series data, metrics and alerts, inspections, and failure mode and effects analysis data with reliability strategies. "
  "The outputs are plain-language condition summaries, trends in asset behaviour, and recommended corrective or maintenance actions mapped from condition to failure modes. "
  "IBM also says these capabilities are expected to create or update work orders automatically. In the December 2025 announcement that is described as a future capability.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Inputs to Outputs", "end": "IBM also says", "nodes": [
       {"t": "Work orders", "b": "And work history", "at": "the inputs IBM names are work orders"},
       {"t": "Meters", "b": "Readings and time series", "at": "meter readings and time-series data"},
       {"t": "Inspections and FMEA", "b": "With reliability strategies", "at": "failure mode and effects analysis"},
       {"t": "Condition Insight", "s": "blue", "at": "The outputs are"},
       {"t": "Summaries · trends · actions", "s": "green", "at": "recommended corrective or maintenance actions"}]},
     cards("Future-Dated", [
       ("Automatic work order creation", "Described by IBM as a future capability", "described as a future capability", "amber")], start="IBM also says")]}},

 {"id": "03", "chapter": "What the Maximo AI Service Is", "bar": "AI Service", "narration":
  "Maximo AI Service is the platform component that delivers AI features to Maximo Application Suite applications. IBM's support pages record a 9.2.0 feature release on 24 December 2025, a 9.2.0 release on 25 June 2026, and 9.2.1 on 30 July 2026, so check the exact build you install. "
  "The June release summary mentions Meta-Agent functionality, document abstraction for real estate and facilities and for IT licence management, FISMA compliance, and technical updates including DB2 12 support and a move to Red Hat OpenShift AI. "
  "IBM's deployment guide lists five AI features, each with an IBM Granite model: problem code recommendations, field value recommendations, the AI assistant, locating similar work orders, and asset boundary and failure list recommendations in Reliability Strategies. "
  "Condition Insight is not named in that list. Our inference is that it draws on several of these services and on performance management data, but we found no public document mapping it to a specific template, so confirm it with IBM.",
  "visual": cards("AI Service Features (IBM Deployment Guide)", [
     ("Problem code recommendations", "Granite", "problem code recommendations", "blue"),
     ("Field value recommendations", "Granite", "field value recommendations"),
     ("AI assistant", "Natural language to OSLC queries", "the AI assistant, locating"),
     ("Similar work orders", "Granite", "locating similar work orders"),
     ("Reliability Strategies", "Asset boundary and failure lists", "asset boundary and failure list", "navy"),
     ("Condition Insight?", "Not in the list: confirm with IBM", "Condition Insight is not named", "amber")], cols=3)},

 {"id": "04", "chapter": "Prerequisites", "bar": "Prerequisites", "narration":
  "For customer-managed deployment, IBM's guide lists an IBM watsonx.ai instance, on-premises or SaaS; Red Hat OpenShift 4.16 or later; a minimum, for one user and one tenant, of three primary nodes with 8 CPUs and 32 gigabytes each and six secondary nodes with 4 CPUs and 32 gigabytes each; the Suite License Service and the IBM Data Reporter Operator; object storage; and DB2. "
  "Maximo Manage connects to the service through three system properties followed by a live refresh, and health can be checked in the AI configuration application. "
  "Those are significant numbers for a customer-managed estate, which is why we suggest sizing early.",
  "visual": {"kind": "check", "heading": "Customer-Managed Prerequisites", "items": [
     {"t": "IBM watsonx.ai, on-premises or SaaS", "at": "an IBM watsonx.ai instance"},
     {"t": "Red Hat OpenShift 4.16 or later", "at": "Red Hat OpenShift 4.16 or later"},
     {"t": "3 primary + 6 secondary nodes minimum", "at": "three primary nodes"},
     {"t": "Suite License Service and Data Reporter Operator", "at": "the Suite License Service"},
     {"t": "Object storage and DB2", "at": "object storage; and DB2"},
     {"t": "Manage system properties, then live refresh", "at": "three system properties"}]}},

 {"id": "05", "chapter": "Condition Insight and Maximo Health", "bar": "Health vs Insight", "narration":
  "Maximo Health in 9.2 continues to provide health scoring. An IBM community post on the 9.2 industry scoring models describes a health score from zero to one hundred, end of life and effective age, using meter readings and inspection data with parent-child hierarchies, for more than thirty asset types. "
  "Our reading, which is interpretation rather than an IBM statement: health scores tell you how an asset is doing with a number, while Condition Insight aims to explain why, and what to do next, in language a planner can act on. Both depend on the same data.",
  "visual": cards("Two Questions, One Data Set", [
     ("Maximo Health", "How is this asset? A score from 0 to 100", "health scores tell you how", "blue"),
     ("Maximo Condition Insight", "Why, and what next? In plain language", "Condition Insight aims to explain why", "green"),
     ("Same underlying data", None, "Both depend on the same data", "amber")])},

 {"id": "06", "chapter": "Data Readiness on Maximo 7.6", "bar": "Data readiness", "narration":
  "Condition Insight is only as good as the records it reads. Our recommendations for teams still on IBM Maximo 7.6 come in six steps. "
  "Make meters trustworthy: remove duplicate and retired meters, check reading frequency and gaps, and confirm units of measure. A trend cannot be seen in a meter read twice in three years. "
  "Fix failure reporting: check how many closed corrective work orders carry a failure class, problem, cause and remedy, and rationalise hierarchies that grew site by site. "
  "Connect inspections to assets, moving from free text in work logs to structured results. "
  "Clean the asset hierarchy, because orphaned assets and wrong locations weaken every result. "
  "Prepare reliability content, mapping FMEA studies held in spreadsheets. "
  "And size the platform early, as part of the upgrade business case.",
  "visual": cards("Six Readiness Steps", [
     ("Make meters trustworthy", "Duplicates · gaps · units", "Make meters trustworthy", "blue"),
     ("Fix failure reporting", "Class · problem · cause · remedy", "Fix failure reporting", "blue"),
     ("Connect inspections to assets", "Structured, not free text", "Connect inspections to assets"),
     ("Clean the asset hierarchy", None, "Clean the asset hierarchy"),
     ("Prepare reliability content", "FMEA studies", "Prepare reliability content", "navy"),
     ("Size the platform early", "Part of the business case", "size the platform early", "green")], cols=3)},

 {"id": "07", "chapter": "Measuring Value and Our View", "bar": "Our view", "narration":
  "Agree measures before a pilot: the share of high-criticality assets with complete meter data, the share of corrective work with full failure codes, planner time on condition reviews, and recommendations accepted, adjusted or rejected. Rejected recommendations are useful, because they show where data or strategies need work. "
  "Condition Insight is a clear statement of direction. The technology is the easier part. The harder part, and the part IBM Maximo 7.6 teams can start today, is getting meters, failure codes, inspections and hierarchies into a state any AI can trust. All IBM facts in this episode come from the public sources listed in the article.",
  "visual": cards("Measure Before You Pilot", [
     ("Complete meter data", "High-criticality assets", "complete meter data", "blue"),
     ("Full failure codes", "On corrective work", "full failure codes"),
     ("Planner time", "On condition reviews", "planner time on condition reviews"),
     ("Accepted · adjusted · rejected", "Rejections show where to improve", "Rejected recommendations are useful", "green")], cols=2)},

 end_sec("AI92", 4),
]
