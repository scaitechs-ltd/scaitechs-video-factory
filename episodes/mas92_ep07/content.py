# Episode 7 content: Choosing the Right Platform for Maximo Application Suite 9.2.
# Source of truth: Guide07_Neutral_Platform_Choice_MAS92 v1.1 (scaitechs.com, Guides).
# Narration = captions. Items the guide marks "to be confirmed" are left out or phrased as "confirm with IBM".
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec, fits_visual

EP = ep_meta(7, "Guide 07 'Choosing the Right Platform for Maximo Application Suite 9.2' v1.1 (scaitechs.com, Guides)", version="1.2", narration="1.1")
EP["sections"] = [
 title_sec(7),

 {"id": "01", "chapter": "Hook", "narration":
  "Platform decisions for Maximo are often made for the wrong reasons. We have always used it. It comes free with the suite. The vendor said so. "
  "Each of those may contain a truth, but none is enough on its own. "
  "This episode is vendor-neutral. It gives you a method to choose the database and the hosting for Maximo Application Suite 9.2, and to defend that choice.",
  "visual": {"kind": "cards", "heading": "Decisions made for the wrong reasons", "items": [
     {"t": "“We have always used it”", "b": "Familiarity is real, but not enough", "s": "amber", "at": "We have always used it"},
     {"t": "“It comes free”", "b": "An entitlement is not zero cost", "s": "amber", "at": "It comes free with the suite"},
     {"t": "A method you can defend", "b": "Vendor-neutral, with evidence", "s": "navy", "at": "This episode is vendor-neutral"}]}},

 {"id": "02", "chapter": "Where This Episode Fits", "bar": "Where it fits", "narration":
  "Here is where this episode fits. On the left is on-premises Maximo 7.6. In the middle is the migration path, which starts with assessing and choosing the database and hosting. "
  "On the right is Maximo Application Suite 9.2 on Red Hat OpenShift. "
  "This episode covers that first choice, which shapes everything after it.",
  "visual": fits_visual(1, "This episode: choosing database and hosting", "Option space · constraints · ten criteria · weighted scoring · steering group questions",
                        "On the left is on-premises Maximo 7.6", "In the middle is the migration path", "On the right is Maximo Application Suite 9.2", "This episode covers that first choice")},

 {"id": "03", "chapter": "Two Decisions, Not One", "bar": "Two decisions", "narration":
  "The first key message: there are two decisions, not one. The database engine for Maximo Manage, and the place where Red Hat OpenShift runs. "
  "They interact, but score them separately before you combine them. "
  "For the database, Manage supports three families: DB2, Oracle and SQL Server. "
  "For hosting, the options are on-premises OpenShift, Azure Red Hat OpenShift, Red Hat OpenShift Service on AWS, and OpenShift on IBM Cloud. "
  "Add self-managed OpenShift on a public cloud, or the IBM-run software as a service. "
  "Remember too that the rest of the suite has its own needs. Maximo Monitor, for example, uses DB2 Warehouse.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Two decisions, not one", "end": "For hosting, the options are", "items": [
       {"t": "Database engine", "b": "DB2 · Oracle · SQL Server", "s": "blue", "at": "The database engine for Maximo Manage"},
       {"t": "Hosting", "b": "Where Red Hat OpenShift runs", "s": "blue", "at": "the place where Red Hat OpenShift runs"},
       {"t": "Score separately", "b": "Then combine the short list", "s": "navy", "at": "score them separately"}]},
     {"kind": "cards", "heading": "Hosting options", "start": "For hosting, the options are", "cols": 3, "items": [
       {"t": "On-premises OpenShift", "b": "You run it", "at": "on-premises OpenShift"},
       {"t": "Azure Red Hat OpenShift", "b": "Microsoft and Red Hat", "at": "Azure Red Hat OpenShift"},
       {"t": "ROSA", "b": "AWS and Red Hat", "at": "Red Hat OpenShift Service on AWS"},
       {"t": "OpenShift on IBM Cloud", "b": "Managed by IBM Cloud", "at": "OpenShift on IBM Cloud"},
       {"t": "Self-managed on a cloud", "b": "You run it", "at": "Add self-managed OpenShift"},
       {"t": "IBM-run SaaS", "b": "IBM runs everything", "s": "navy", "at": "the IBM-run software as a service"}]}]}},

 {"id": "04", "chapter": "Constraints Before Scoring", "bar": "Constraints", "narration":
  "Before scoring, understand four constraints. The upgrade keeps the database platform, so any engine change is a separate project. "
  "DB2's Oracle compatibility mode does not remove the rewrite. IBM has stated it is not officially supported for Manage. "
  "Every piece of Oracle-specific code around Maximo must therefore be inventoried and rewritten, including SQL inside Maximo itself. The same applies to SQL Server code when moving away from SQL Server. "
  "Support windows set the clock: an out-of-support source shortens every timeline. "
  "And entitlements are contract-specific. DB2 and OpenShift entitlements depend on your own contract, so have the licence team check it.",
  "visual": {"kind": "cards", "heading": "Four constraints to understand first", "cols": 2, "items": [
     {"t": "The upgrade keeps the platform", "b": "An engine change is a separate project", "s": "red", "at": "The upgrade keeps the database platform"},
     {"t": "Compatibility mode is no shortcut", "b": "Not officially supported for Manage: rewrite", "s": "red", "at": "Oracle compatibility mode does not remove"},
     {"t": "Support windows set the clock", "b": "Out-of-support sources shorten timelines", "s": "amber", "at": "Support windows set the clock"},
     {"t": "Entitlements are contract-specific", "b": "Check DB2 and OpenShift terms", "s": "amber", "at": "entitlements are contract-specific"}]}},

 {"id": "05", "chapter": "Ten Criteria and Their Weights", "bar": "Ten criteria", "narration":
  "The method uses ten criteria, with default weights that add up to one hundred. "
  "IBM support and roadmap alignment, fifteen. Licensing and five-year total cost, fifteen. Migration effort and risk, fifteen. "
  "Skills and operating model, ten. High availability, disaster recovery and recovery objectives, ten. "
  "Performance and latency, five. Security, compliance and data residency, ten. "
  "Reporting and analytics, five. Exit and lock-in, five. And timeline, ten. "
  "Raise a weight when it matters more to you. For example, raise security for public sector work, or timeline when a support end date is close. Whatever weights you choose, agree them before anyone scores.",
  "visual": {"kind": "cards", "heading": "Ten criteria, default weights (total 100)", "cols": 5, "items": [
     {"t": "IBM support · 15", "b": "Roadmap alignment", "s": "blue", "at": "IBM support and roadmap alignment"},
     {"t": "Five-year cost · 15", "b": "Licensing and TCO", "s": "blue", "at": "Licensing and five-year total cost"},
     {"t": "Migration · 15", "b": "Effort and risk", "s": "blue", "at": "Migration effort and risk"},
     {"t": "Skills · 10", "b": "Operating model", "at": "Skills and operating model"},
     {"t": "Resilience · 10", "b": "HA, DR, RPO and RTO", "at": "High availability, disaster recovery"},
     {"t": "Performance · 5", "b": "Latency", "at": "Performance and latency"},
     {"t": "Security · 10", "b": "Compliance, residency", "at": "Security, compliance and data residency"},
     {"t": "Reporting · 5", "b": "Analytics ecosystem", "at": "Reporting and analytics"},
     {"t": "Exit · 5", "b": "Lock-in", "at": "Exit and lock-in"},
     {"t": "Timeline · 10", "b": "Deadlines", "at": "And timeline"}]}},

 {"id": "06", "chapter": "The Weighted Scoring Method", "bar": "Weighted scoring", "narration":
  "The scoring method has six steps. Agree the options, typically three to six combinations of database and hosting. "
  "Agree the weights before anyone scores. Score each option from one to five on each criterion, with the evidence recorded next to the score. "
  "Calculate the weighted score, which gives a number between one and five. "
  "Test sensitivity: move each of the top three weights by five points, and see whether the ranking changes. "
  "Then record the decision, with a review date. "
  "One rule comes first. Some conditions should remove an option, not lower its score. "
  "No support route from IBM, a failed security control, a missed legal date, or a licence term you cannot change. Apply these hard constraints before scoring.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "The weighted scoring method", "end": "One rule comes first", "w": 320, "nodes": [
       {"t": "1. Options", "b": "Three to six combinations", "at": "Agree the options"},
       {"t": "2. Weights", "b": "Agreed before scoring", "s": "amber", "at": "Agree the weights before"},
       {"t": "3. Score 1 to 5", "b": "Evidence beside each score", "at": "Score each option"},
       {"t": "4. Weighted score", "b": "Between 1 and 5", "at": "Calculate the weighted score"},
       {"t": "5. Sensitivity", "b": "Top three weights ± 5 points", "at": "Test sensitivity"},
       {"t": "6. Record", "b": "With a review date", "s": "green", "at": "record the decision"}]},
     {"kind": "cards", "heading": "Hard constraints: pass or fail first", "start": "One rule comes first", "cols": 2, "items": [
       {"t": "No IBM support route", "b": "Remove the option", "s": "red", "at": "No support route from IBM"},
       {"t": "Failed security control", "b": "Remove the option", "s": "red", "at": "a failed security control"},
       {"t": "Missed legal date", "b": "Remove the option", "s": "red", "at": "a missed legal date"},
       {"t": "Fixed licence term", "b": "Remove the option", "s": "red", "at": "a licence term you cannot change"}]}]}},

 {"id": "07", "chapter": "What the Worked Example Shows", "bar": "Worked example", "narration":
  "The guide's worked example scores three synthetic organisations: a water utility, a defence logistics operator and a facilities services company. "
  "From the same ten criteria, they reach three different first choices. "
  "The weights did most of the work, which is why weights must reflect each organisation's real priorities. "
  "In one profile, two options tied near the top. A tie like that needs discussion, not a coin toss. "
  "And every first choice still carried an open item to confirm with IBM. The method does not remove that need. It shows exactly where it is.",
  "visual": {"kind": "cards", "heading": "Three synthetic organisations, three answers", "cols": 3, "items": [
     {"t": "Three different first choices", "b": "Same ten criteria", "s": "blue", "at": "they reach three different first choices"},
     {"t": "Weights did the work", "b": "Real priorities, agreed first", "s": "navy", "at": "The weights did most of the work"},
     {"t": "Ties need discussion", "b": "Not a coin toss", "s": "amber", "at": "A tie like that"},
     {"t": "IBM items remain", "b": "The method shows where", "s": "amber", "at": "every first choice still carried"}],
     "note": "Synthetic profiles only"}},

 {"id": "08", "chapter": "Questions for the Steering Group", "bar": "Steering group", "narration":
  "The guide lists twenty questions for a steering group. Here are six. "
  "Which exact versions and hosting service have we chosen, and where is the compatibility report extract that shows support? "
  "Does the plan change the database engine, and if so, is that a separate project with its own budget? "
  "How many database objects and engine-specific queries have we counted, and who will rewrite them? "
  "Has a full-size copy of production been migrated in a trial, and how long did it take? "
  "What recovery objectives has the business agreed, and have we demonstrated them? "
  "And if we needed to leave this platform in five years, what would it take? "
  "If more than three questions have no evidence-based answer, the decision is not ready for sign-off.",
  "visual": {"kind": "check", "heading": "Six of the twenty questions", "items": [
     {"t": "Exact versions, hosting and SPCR evidence?", "at": "Which exact versions"},
     {"t": "Engine change as a separate, funded project?", "at": "Does the plan change the database engine"},
     {"t": "Objects and queries counted; who rewrites?", "at": "How many database objects"},
     {"t": "Full-size trial migration, timed?", "at": "Has a full-size copy"},
     {"t": "Recovery objectives demonstrated?", "at": "What recovery objectives"},
     {"t": "Exit in five years: what would it take?", "at": "leave this platform in five years"},
     {"t": "More than three unanswered: not ready", "s": "red", "at": "If more than three questions"}]}},

 {"id": "09b", "chapter": "Bad Reasons to Avoid", "bar": "Bad reasons", "narration":
  "The guide also lists common bad reasons for choosing a platform. Our cloud strategy says so: strategies usually have exception processes, so use the strategy as a weight, not as the answer. "
  "The vendor said it is the best fit: every vendor has a commercial interest, so ask for evidence and references. "
  "We will sort out the database after go-live: valid only if that later migration is planned and funded from the start. "
  "Compatibility mode will handle the PL/SQL: for Manage on DB2, Oracle compatibility mode is not officially supported. "
  "It worked for another organisation: their weights, skills and constraints are not yours. "
  "And it is the cheapest in year one, which leads straight to our next point.",
  "visual": {"kind": "cards", "heading": "Bad reasons to avoid", "cols": 3, "items": [
     {"t": "\u201cOur cloud strategy says so\u201d", "b": "A weight, not the answer", "s": "amber", "at": "Our cloud strategy says so"},
     {"t": "\u201cThe vendor said so\u201d", "b": "Ask for evidence and references", "s": "amber", "at": "The vendor said it is the best fit"},
     {"t": "\u201cDatabase after go-live\u201d", "b": "Only if planned and funded", "s": "amber", "at": "We will sort out the database"},
     {"t": "\u201cCompatibility mode will cope\u201d", "b": "Not officially supported", "s": "red", "at": "Compatibility mode will handle"},
     {"t": "\u201cIt worked elsewhere\u201d", "b": "Their weights are not yours", "s": "amber", "at": "It worked for another organisation"},
     {"t": "\u201cCheapest in year one\u201d", "b": "Model five years", "s": "red", "at": "cheapest in year one"}]}},

 {"id": "09", "chapter": "Five-Year Cost", "narration":
  "Year one hides migration, exit and growth costs, so model five years. "
  "Count only future costs. Licences you already bought are sunk, unless they can be repurposed. "
  "Check whether any entitlement is being paid for twice, for example OpenShift or database fees on top of suite entitlements. "
  "And remember that managed services remove infrastructure tasks, not database ownership. Query tuning, indexes, data quality, security and restore testing remain yours.",
  "visual": {"kind": "cards", "heading": "Five-year cost, honestly", "cols": 2, "items": [
     {"t": "Five years, not one", "b": "Migration, exit and growth included", "s": "navy", "at": "so model five years"},
     {"t": "Future costs only", "b": "Sunk licences do not decide", "at": "Count only future costs"},
     {"t": "Paid twice?", "b": "Managed fees on top of entitlements", "s": "amber", "at": "paid for twice"},
     {"t": "Managed is not DBA-free", "b": "Tuning, indexes, quality, security, restores", "s": "amber", "at": "managed services remove infrastructure tasks"}]}},

 {"id": "10", "chapter": "Top Risks and Tips", "bar": "Risks and tips", "narration":
  "The top risks are a combination that IBM does not support, hidden engine-specific code, and two migrations squeezed into one window. "
  "Latency between OpenShift and the database, untested disaster recovery, and a skills gap follow close behind. "
  "Some practical tips help. Run the scoring workshop with someone independent of the vendors, and record who scored what. "
  "Generate the compatibility report on the day you decide, and file it with the decision. "
  "Ask IBM three written questions for each short-listed combination. Is it supported for our exact versions? How are support cases handled on this hosting? What database does the IBM-managed offering use? "
  "Do a full-size trial migration of the leading option before final sign-off. "
  "And keep the workbook alive: re-score at each major release and contract renewal. "
  "Applied honestly, this method will sometimes confirm the decision you already made, and sometimes overturn it. Either way, you will know why.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Top risks", "end": "Some practical tips help", "cols": 3, "items": [
       {"t": "Unsupported combination", "b": "Written IBM confirmation first", "s": "red", "at": "a combination that IBM does not support"},
       {"t": "Hidden engine code", "b": "Automated inventory early", "s": "red", "at": "hidden engine-specific code"},
       {"t": "Two migrations, one window", "b": "Separate them", "s": "red", "at": "two migrations squeezed"},
       {"t": "Latency", "b": "Co-locate and measure", "s": "amber", "at": "Latency between OpenShift"},
       {"t": "Untested DR", "b": "Timed failover test", "s": "amber", "at": "untested disaster recovery"},
       {"t": "Skills gap", "b": "Skills plan and cover", "s": "amber", "at": "a skills gap"}]},
     {"kind": "cards", "heading": "Practical tips", "start": "Some practical tips help", "cols": 3, "items": [
       {"t": "Independent facilitator", "b": "Record who scored what", "at": "someone independent of the vendors"},
       {"t": "SPCR on decision day", "b": "Filed with the decision", "at": "Generate the compatibility report"},
       {"t": "Three written questions", "b": "Versions · support cases · managed database", "s": "navy", "at": "Ask IBM three written questions"},
       {"t": "Full-size trial", "b": "Before final sign-off", "s": "green", "at": "full-size trial migration"},
       {"t": "Keep it alive", "b": "Re-score at releases and renewals", "at": "keep the workbook alive"}]}]}},

 end_sec("11", 7,
  "Read the full guide, with the scoring scales and the total cost model, at www.scaitechs.com, in Guides. "
  "Next in the series, episode eight: sizing Maximo Application Suite 9.2 on Azure. Subscribe to follow the series. Thanks for watching.",
  title="Choosing the Right Platform"),
]

# sequential section ids
for _k, _s in enumerate(EP["sections"]):
    _s["id"] = f"{_k:02d}"
add_disclaimer(EP)
