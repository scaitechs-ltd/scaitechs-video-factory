# Maximo Application Suite 9.2 and AI, Episode 4: Maximo Condition Insight and the Maximo AI Service Explained (remake v2.0, presenter-free narration).
# Source: long-video script v2.0 of the article "Maximo Condition Insight and the Maximo AI Service Explained", enriched edition v2.0 (scaitechs.com, Insights). Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec
from series_ai92 import cards


def N(t, b="", at=None, s=None):
    d = {"t": t}
    if b: d["b"] = b
    if at: d["at"] = at
    if s: d["s"] = s
    return d


def ask(q, at, start=None, end=None):
    v = cards("A Question We Often Hear", [(q, "", at, "amber")], cols=1)
    if start: v["start"] = start
    if end: v["end"] = end
    return v


EP = ep_meta("AI92", 4, "Article 'Maximo Condition Insight and the Maximo AI Service Explained', enriched edition v2.0, long-video script v2.0 (scaitechs.com, Insights)", version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["summary"] = "What IBM has published about Maximo Condition Insight and the Maximo AI Service in Maximo Application Suite 9.2: inputs and outputs, how it differs from Maximo Health and Maximo Predict, AI Service features, prerequisites and monthly releases, controls for trustworthy advice, data readiness, three invented scenarios and a checklist."
EP["article_url"] = "https://www.scaitechs.com/insights-mas92-condition-insight-ai-service"
EP["tags"] = "#Maximo #MaximoApplicationSuite #IBMMaximo #ConditionBasedMaintenance #APM #AssetManagement"
EP["sections"] = [
 title_sec("AI92", 4),

 {"id": "01", "chapter": "Pieces of Evidence, One Explanation", "bar": "Evidence to explanation", "narration":
  "Most maintenance teams already have the evidence. It is just in five different places. "
  "Meter readings in one place. Inspections in another. Failure history in work orders. Reliability analysis in spreadsheets. Alerts somewhere else. "
  "With 9.2, IBM positions Maximo Condition Insight as the capability that reads them together and explains what they mean, in plain language. "
  "A question we often hear: isn't that what health scores already do? Not quite. A score tells you how an asset is. This aims to tell you why, and what to do next. Let's unpack the difference.",
  "visual": {"kind": "multi", "scenes": [
     cards("Five Places, One Question", [
       ("Meters", "", "Meter readings in one place", "blue"),
       ("Inspections", "", "Inspections in another"),
       ("Work orders", "Failure history", "Failure history in work orders"),
       ("FMEA spreadsheets", "Reliability analysis", "Reliability analysis in spreadsheets"),
       ("Alerts", "", "Alerts somewhere else"),
       ("Why, and what next?", "Maximo Condition Insight", "reads them together", "green")], cols=3, end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("Isn't that what health scores already do?", "", "isn't that what health scores already do", "amber"),
       ("Score: how. Insight: why, and what next", "", "This aims to tell you why", "blue")], cols=1, start="A question we often hear")]}},

 {"id": "02", "chapter": "What Condition Insight Is", "bar": "Condition Insight", "narration":
  "IBM introduced Condition Insight in December 2025 as an agentic AI capability within Maximo Asset Performance Management, powered by watsonx. "
  "The 9.2 announcement describes it bringing together work orders, inspections, meter readings and reliability strategies to find patterns and recommend what to do next. "
  "The inputs IBM names are work orders, meter readings, time-series data, alerts, FMEA, inspections and reliability strategies. "
  "The outputs are a plain-language explanation of condition, emerging trends, and recommended corrective actions. "
  "One phrase to read carefully. IBM says these capabilities will soon be able to create or update work orders automatically. Soon. Check the documentation for your release before you plan around it. "
  "Users meet condition insights as a built-in tool of the Maximo Assistant, and a partner reports it can be published as a tool for external agents too. "
  "One community tracker, writing in October, still listed Condition Insight as announced rather than documented. "
  "So confirm which entitlement and which application deliver it in your release, before you write it into a business case.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "An Agentic AI Capability Within Maximo APM (IBM, 5 December 2025)", "end": "One phrase to read carefully", "nodes": [
       N("Inputs", "Work orders, meters, time-series, alerts, FMEA, inspections, reliability strategies", "The inputs IBM names", "blue"),
       N("Condition Insight", "Powered by watsonx", "Maximo Asset Performance Management", "navy"),
       N("Outputs", "Plain-language condition, trends, recommended actions", "The outputs are", "green")]},
     cards("Read Carefully", [
       ("\u201cWill soon be able to create or update work orders automatically.\u201d", "Future tense: confirm for your release", "will soon be able to create", "amber"),
       ("Where users meet it", "Built-in tool of the Maximo Assistant; external agent tool (partner report)", "built-in tool of the Maximo Assistant", "blue"),
       ("Announced or documented?", "Confirm entitlement and application before the business case", "announced rather than documented", "red")], cols=1, start="One phrase to read carefully")]}},

 {"id": "03", "chapter": "Score, Probability, Explanation", "bar": "Score, probability, explanation", "narration":
  "Three capabilities, three questions. Maximo Health answers how is this asset, with a number. "
  "A community post on the 9.2 industry models describes transparent health scores from zero to a hundred, with effective age and end of life, for more than thirty asset types. "
  "Maximo Predict, where licensed, answers how likely failure is, and when. And Condition Insight aims to answer why, and what should we do, in words a planner can act on. "
  "They stack. Good data at the bottom, reliability content above it, scores and predictions above that, and the explanation on top. Weak data at the base weakens every layer. "
  "An eloquent explanation built on missing meter readings is still wrong. It is just wrong more convincingly, which makes it more dangerous than a blank score.",
  "visual": {"kind": "multi", "scenes": [
     cards("Three Capabilities, Three Questions", [
       ("Maximo Health", "How is this asset? Score 0 to 100", "Maximo Health answers", "blue"),
       ("Maximo Predict", "How likely is failure, and when?", "Maximo Predict, where licensed", "navy"),
       ("Condition Insight", "Why, and what should we do?", "Condition Insight aims to answer why", "green")], end="They stack"),
     {"kind": "check", "heading": "They Stack (Top to Bottom)", "start": "They stack", "items": [
       N("Assistant and dashboards", s="blue"),
       N("Condition Insight: the explanation", at="the explanation on top", s="green"),
       N("AI Service", s="blue"),
       N("Health and prediction", at="scores and predictions above that", s="blue"),
       N("Reliability content", at="reliability content above it", s="blue"),
       N("Data capture: weak data weakens every layer", at="Weak data at the base", s="red")]}]}},

 {"id": "04", "chapter": "The Maximo AI Service", "bar": "Maximo AI Service", "narration":
  "Behind all of this sits one platform component: the Maximo AI Service. "
  "IBM's deployment guide lists the features it delivers: problem code recommendations, field value recommendations, the assistant's natural-language queries, similar work order search, and recommendations in Reliability Strategies. "
  "Each has a model template, and the guide pairs each with an IBM Granite model. Community sources report that default models changed during 2026. Record which model sits behind each feature in the build you install. "
  "For customer-managed estates, the prerequisites are real. A watsonx.ai instance. OpenShift 4.16 or later. A published minimum of three primary and six secondary nodes, even for one tenant. "
  "Object storage, DB2, and IBM's licensing services. Manage connects through three system properties, for the service address, its key and the tenant, followed by a live refresh. "
  "You then check health in the AI configuration application. Community sources add that each environment needs its own tenant, so plan development, test and production separately. "
  "A question we often hear: and what does it cost to run? Community sources report usage metered in AppPoints by tokens consumed. "
  "Confirm commercial terms with IBM or your business partner, and monitor usage from day one.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Maximo AI Service features (deployment guide)", "end": "For customer-managed estates", "rows": [
       N("Problem code recommendations", "Template: pcc", "problem code recommendations"),
       N("Field value recommendations", "Template: mcc", "field value recommendations"),
       N("AI assistant queries", "Template: nl2oslc", "natural-language queries"),
       N("Similar work orders", "Template: similarity", "similar work order search"),
       N("Reliability Strategies recommendations", "Template: fmea", "recommendations in Reliability Strategies")],
      "side": [N("Granite", "Model may differ by build: record it", "IBM Granite model", "amber")]},
     cards("Prerequisites (Customer-Managed)", [
       ("watsonx.ai", "On-premises or SaaS", "A watsonx.ai instance", "blue"),
       ("OpenShift 4.16 or later", "", "OpenShift 4.16 or later"),
       ("3 primary + 6 secondary nodes", "Minimum, even for one tenant", "three primary and six secondary nodes", "amber"),
       ("Object storage and DB2", "Plus License Service and Data Reporter", "Object storage, DB2"),
       ("Connect Manage", "Three system properties, live refresh, check health", "three system properties"),
       ("One tenant per environment", "Development, test, production", "each environment needs its own tenant", "green")], cols=3, start="For customer-managed estates", end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("And what does it cost to run?", "", "what does it cost to run", "amber"),
       ("Metered in AppPoints by tokens (reported)", "Confirm terms; monitor from day one", "metered in AppPoints", "blue")], cols=1, start="A question we often hear")]}},

 {"id": "05", "chapter": "A Platform That Moves Every Month", "bar": "Monthly releases", "narration":
  "The AI Service has its own release stream. A feature release in December 2025, 9.2.0 with the suite in June, and by early December, 9.2.6. "
  "The June release notes listed support for DB2 12, Java 25, and a move to Red Hat OpenShift AI, among other changes. "
  "Treat it as a living platform. Security fixes arrive in the same stream, so the fix level becomes a release criterion. And because models and prompts can change, re-run your evaluation after every update. "
  "A question we often hear: monthly updates on top of Manage updates? That is a lot of testing. It is, which is why the evaluation should be small and fixed: "
  "a set of known assets, known evidence and expected recommendations. Run it in an hour, not a week. Automate what you can, and keep the results with each release.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Maximo AI Service Releases (IBM Support, 20 December 2026)", "end": "Treat it as a living platform", "nodes": [
       N("Feature release", "24 December 2025", "A feature release in December 2025", "blue"),
       N("9.2.0", "25 June 2026", "9.2.0 with the suite in June"),
       N("9.2.1", "30 July 2026"),
       N("9.2.4", "29 October 2026"),
       N("9.2.6", "7 December 2026", "by early December, 9.2.6", "green")],
      "band": {"t": "June notes: DB2 12, Java 25, Red Hat OpenShift AI", "at": "The June release notes"}},
     cards("A Living Platform", [
       ("Fix level is a release criterion", "Security fixes in the same stream", "the fix level becomes a release criterion", "red"),
       ("Re-evaluate after every update", "Models and prompts can change", "re-run your evaluation", "blue"),
       ("Small, fixed evaluation", "Known assets, evidence, expected recommendations: one hour", "small and fixed", "green")], start="Treat it as a living platform")]}},

 {"id": "06", "chapter": "Controls for Advice You Can Trust", "bar": "Controls", "narration":
  "Here are the controls we would want. Show recommendations as advice, with the evidence they used, and let an engineer decide. "
  "Keep work creation manual until automatic creation is documented, tested and approved. Record the model per build. Know where data is processed and kept. "
  "Give access through role-based security groups. Keep the AI Service patched. Watch usage. And never let an insight be the only input to a safety-critical deferral. "
  "Then measure honestly. Track which recommendations are accepted, adjusted or rejected. Rejections are useful: they show where the data or the strategies need work. "
  "Check that explanations cite the right evidence. Measure lead time before failures, coverage of critical assets, and planner time. "
  "A question we often hear: what if engineers just ignore it? Then your rejection data will tell you why, if you collect it. Ignored advice is a finding, not a failure.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Controls", "end": "Then measure honestly", "items": [
       N("Advice, not decision", at="let an engineer decide"),
       N("Work creation stays manual", at="Keep work creation manual"),
       N("Model per build recorded", at="Record the model per build"),
       N("Data-flow record", at="Know where data is processed"),
       N("Role-based access", at="role-based security groups"),
       N("Patched AI Service", at="Keep the AI Service patched"),
       N("Usage monitoring", at="Watch usage"),
       N("Never the only input for safety", at="safety-critical deferral", s="red")]},
     cards("Measure Honestly", [
       ("Accepted / adjusted / rejected", "Rejections show where to work", "Track which recommendations", "blue"),
       ("Evidence quality", "Right evidence cited", "cite the right evidence"),
       ("Lead time, coverage, planner time", "", "Measure lead time"),
       ("Ignored advice is a finding", "Not a failure", "Ignored advice is a finding", "amber")], cols=2, start="Then measure honestly")]}},

 {"id": "07", "chapter": "Data Readiness", "bar": "Data readiness", "narration":
  "Condition insight is only as good as the records it reads. Make meters trustworthy: retire duplicates, standardise units, and check reading gaps, "
  "because a model cannot see a trend in a meter read twice in three years. Fix failure reporting: what share of closed corrective work carries failure class, problem, cause and remedy? "
  "Move inspections out of free text into structured results. Clean the asset hierarchy. And bring FMEA studies out of spreadsheets into Reliability Strategies. "
  "And if your work logs are in several languages, test early. Community sources report English-only inferencing in 9.2. "
  "None of this work is wasted if your AI plans change. Clean meters and complete failure codes make every report, every health score and every migration better. "
  "That is why we treat data readiness as part of the upgrade, not as an AI side project.",
  "visual": cards("Data Readiness", [
     ("Meters", "Retire duplicates, standardise units, check gaps", "Make meters trustworthy", "blue"),
     ("Failure reporting", "Class, problem, cause, remedy", "Fix failure reporting"),
     ("Inspections", "Structured results, not free text", "Move inspections"),
     ("Asset hierarchy", "", "Clean the asset hierarchy"),
     ("FMEA content", "Into Reliability Strategies", "bring FMEA studies"),
     ("Language", "English-only inferencing reported: test early", "English-only inferencing", "amber"),
     ("Never wasted", "Part of the upgrade, not an AI side project", "None of this work is wasted", "green")], cols=4)},

 {"id": "08", "chapter": "Three Invented Scenarios", "bar": "Three scenarios", "narration":
  "Three invented scenarios. A fictional rail maintainer piloted insights on four hundred traction motors, and got vague answers. "
  "Thirty-five percent of temperature meters had no reading in a year, after a gateway swap. Once the feeds were fixed, insights began citing temperature trends and earlier bearing failures. "
  "The first quarter's best output was a list of broken data feeds. "
  "A fictional airport held its conveyor FMEA studies in two engineers' spreadsheets. Insights could not link symptoms to failure modes. "
  "Eight weeks loading one conveyor family into Reliability Strategies, and accepted recommendations rose from twenty-two to sixty-four percent. "
  "A fictional water company kept automatic work creation off for critical pumps. Its rule was simple: insights can draft, engineers decide, "
  "and automatic creation is considered only for low-criticality assets after six months of evaluation data. "
  "When an AI Service update changed how recommendations were ranked, its evaluation loop caught it within a week, and nothing had been raised automatically.",
  "visual": cards("Three Invented Scenarios (Synthetic)", [
     ("DEMO Rail", "35% of motor temperature meters silent: first output was a list of broken feeds", "A fictional rail maintainer", "red"),
     ("DEMO Airport", "Accepted recommendations 22% to 64%", "A fictional airport", "green"),
     ("DEMO Water South", "Insights draft, engineers decide; evaluation loop caught a ranking change", "A fictional water company", "blue")])},

 {"id": "09", "chapter": "Checklist", "bar": "Checklist", "narration":
  "The checklist. Confirm which entitlement delivers Condition Insight in your release. Size or subscribe to the AI Service. Check its fix level and record the model per feature. "
  "Connect Manage and check health. Pick two or three critical asset classes with good data. Profile meters, failure codes, inspections and hierarchy. Load FMEA content. "
  "Set up the evaluation loop. Approve the data flow. Monitor usage. And update the safety procedure. "
  "A question we often hear: where would you start on Monday? With one critical asset class and its meters. If the readings are not there, nothing above them can be right.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Checklist", "end": "A question we often hear", "items": [
       N("Confirm the entitlement for Condition Insight", at="Confirm which entitlement"),
       N("Size or subscribe to the AI Service", at="Size or subscribe"),
       N("Fix level and model per feature", at="Check its fix level"),
       N("Connect Manage and check health", at="Connect Manage"),
       N("Two or three critical asset classes", at="Pick two or three"),
       N("Profile meters, failure codes, inspections, hierarchy", at="Profile meters"),
       N("Load FMEA content", at="Load FMEA content"),
       N("Evaluation loop", at="Set up the evaluation loop"),
       N("Approve the data flow; monitor usage", at="Approve the data flow"),
       N("Update the safety procedure", at="update the safety procedure")]},
     cards("Where to Start on Monday", [
       ("One critical asset class and its meters", "If the readings are not there, nothing above them can be right", "one critical asset class", "amber")], cols=1, start="A question we often hear")]}},

 {"id": "10", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Score, probability, explanation. A platform that moves every month. Data first, then insight. The full article has every table and dated source. "
  "The voice in this video is AI-generated. Examples are synthetic, and features, models and dates change often: always validate with IBM's documentation for your release and your own testing.",
  "visual": cards("Three Takeaways", [
     ("Score, probability, explanation", "Health, Predict, Condition Insight", "Score, probability, explanation", "blue"),
     ("A platform that moves monthly", "Fix level and evaluation every update", "moves every month", "amber"),
     ("Data first, then insight", "", "Data first, then insight", "green")])},

 end_sec("AI92", 4),
]
