# Episode 7 content: Choosing the Right Platform for Maximo Application Suite 9.2.
# Source of truth: Guide 07 "Choosing the Right Platform for Maximo Application Suite 9.2" v2.1 (scaitechs.com, Guides); long-video script v2.0.
# Narration = captions. Presenter-free version: presenter lines are narration, challenger questions are spoken by the narrator and shown as a card.
# All organisations, scores and weights are synthetic. No prices. Items the guide marks "to confirm" stay "confirm in writing".
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec

EP = ep_meta(7, "Guide 07 'Choosing the Right Platform for Maximo Application Suite 9.2' v2.1 (scaitechs.com, Guides)", version="2.0", narration="2.0")
EP["date"] = "20 December 2026"

_t = title_sec(7)
_t["narration"] = ("Moving to Maximo Application Suite 9.2, episode seven: choosing the right platform, "
                   "the database and the hosting model, with evidence instead of preference.")


def q(text, at, sub=None, start="A question we often hear"):
    """Challenger question card: the narrator asks it, the screen shows it."""
    return {"kind": "cards", "heading": "A question we often hear", "start": start, "items": [
        {"t": text, "b": sub or "", "s": "amber", "at": at}]}


EP["sections"] = [
 _t,

 {"id": "01", "chapter": "Two Decisions, Not One", "bar": "Two decisions", "narration":
  "Most platform debates go wrong in the first five minutes, because people argue about one decision when there are two. "
  "Which database engine runs Maximo Manage. And where Red Hat OpenShift runs, and who operates it. "
  "The two choices interact, but they carry different costs and different risks. "
  "Score each one on its own first, then score the short-listed combinations. "
  "In this episode we'll build the option space, draw the responsibility line, and then run a weighted scoring method on synthetic organisations, so you can see the arithmetic. "
  "A question we often hear: isn't this just a cloud strategy question? We're Azure first, so surely that decides it. "
  "A cloud strategy is a strong signal, and it belongs in the integration and cost scores. It isn't the answer on its own. "
  "We'll see an organisation where cloud first points to exactly the wrong option.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Two decisions: interact, but score separately", "end": "A question we often hear",
      "left": {"title": "Database engine", "rows": [
        {"t": "DB2", "at": "Which database engine runs Maximo Manage"},
        {"t": "ORACLE"},
        {"t": "SQL SERVER"},
        {"t": "Score on its own first", "s": "green", "at": "Score each one on its own first"}]},
      "right": {"title": "Hosting model", "rows": [
        {"t": "H1 to H5", "b": "Where Red Hat OpenShift runs", "at": "where Red Hat OpenShift runs"},
        {"t": "Who operates it", "at": "who operates it"},
        {"t": "Different costs and risks", "s": "amber", "at": "different costs and different risks"},
        {"t": "Then score the combinations", "s": "green", "at": "then score the short-listed combinations"}]}},
     q("Isn't this just a cloud strategy question? We're Azure first.", "isn't this just a cloud strategy question",
       "A strong signal for integration and cost scores, not the answer on its own")]}},

 {"id": "02", "chapter": "The Database Options", "bar": "Database options", "narration":
  "Maximo Manage supports three database families: DB2, ORACLE and SQL SERVER. "
  "DB2 can run inside the OpenShift cluster through IBM's operator, or on virtual machines. "
  "Microsoft's Azure guidance lists Azure SQL Managed Instance as tested and supported with IBM, and states that Azure SQL Database is not. "
  "An IBM idea for Amazon RDS for ORACLE with Manage is marked delivered. "
  "For every managed service, the exact versions still need written confirmation from IBM. "
  "Put the two decisions together and you get a combination matrix. "
  "Green means a public IBM, Microsoft, AWS or Red Hat source describes the combination. It doesn't mean every version is supported at your scale. "
  "Amber means ask IBM in writing, and file the answer with the decision. "
  "One more point. Manage isn't the whole suite. Maximo Monitor and IoT use DB2 Warehouse, "
  "so an organisation that keeps Manage on ORACLE or SQL SERVER, and plans those applications, will run DB2 as well. "
  "Check every application and add-on in scope for the next three years.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Three engines and their variants", "end": "Put the two decisions together", "cols": 2, "items": [
        {"t": "DB2", "b": "In the cluster (DB2U operator) · on virtual machines", "s": "blue", "at": "DB2 can run inside the OpenShift cluster"},
        {"t": "SQL SERVER", "b": "On virtual machines · Azure SQL Managed Instance", "s": "blue", "at": "Azure SQL Managed Instance as tested and supported"},
        {"t": "Azure SQL Database", "b": "Not supported (Microsoft)", "s": "red", "at": "Azure SQL Database is not"},
        {"t": "ORACLE", "b": "On virtual machines · Amazon RDS for ORACLE", "s": "blue", "at": "Amazon RDS for ORACLE with Manage is marked delivered"}]},
     {"kind": "cards", "heading": "The combination matrix", "start": "Put the two decisions together", "cols": 2, "items": [
        {"t": "Green: documented", "b": "A public IBM, Microsoft, AWS or Red Hat source describes it", "s": "green", "at": "Green means a public IBM"},
        {"t": "Not every version", "b": "Not proof of support at your scale", "s": "amber", "at": "It doesn't mean every version"},
        {"t": "Amber: confirm in writing", "b": "File IBM's answer with the decision", "s": "amber", "at": "Amber means ask IBM in writing"},
        {"t": "The rest of the suite", "b": "Maximo Monitor and IoT use DB2 Warehouse", "s": "red", "at": "Maximo Monitor and IoT use DB2 Warehouse"}]}]}},

 {"id": "03", "chapter": "Five Hosting Models", "bar": "Hosting models", "narration":
  "Most steering groups short-list five hosting models. H1: IBM runs the platform and the suite, and you consume it as a service. "
  "H2: Azure Red Hat OpenShift, where Microsoft and Red Hat run the cluster and you run the suite. "
  "H3: Red Hat OpenShift Service on AWS, the same idea on AWS. "
  "H4: OpenShift in your own data centres, where you run everything. "
  "And H5: a partner hosts and operates it for you, under contract. "
  "The differences that decide most cases are few. Software as a service is user interface and API driven, so custom Java and direct database integrations don't carry over. "
  "Only on premises gives you a fully disconnected installation. And in the partner model, your control is contractual, not technical. "
  "Every customer-managed model also puts you on a treadmill. OpenShift minor releases arrive roughly three times a year, each with its own end-of-life date, and suite patches are frequent. "
  "Plan for at least two OpenShift upgrades and several suite patches a year, each with a regression test. "
  "A question we often hear: and if we fall behind on those upgrades? "
  "On Azure Red Hat OpenShift, a cluster outside support loses proactive monitoring and the service level agreement, and is patched only on a best-effort basis. "
  "Plot both release calendars before you sign.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Five hosting models", "end": "The differences that decide most cases", "nodes": [
        {"t": "H1 IBM-managed", "b": "SaaS or Dedicated", "s": "navy", "at": "H1: IBM runs the platform"},
        {"t": "H2 ARO", "b": "Customer-managed suite", "s": "blue", "at": "H2: Azure Red Hat OpenShift"},
        {"t": "H3 ROSA", "b": "Customer-managed suite", "s": "blue", "at": "H3: Red Hat OpenShift Service on AWS"},
        {"t": "H4 On premises", "b": "You run everything", "s": "blue", "at": "H4: OpenShift in your own data centres"},
        {"t": "H5 Partner-hosted", "b": "Under contract", "s": "blue", "at": "H5: a partner hosts"}]},
     {"kind": "cards", "heading": "What decides most cases", "start": "The differences that decide most cases", "end": "A question we often hear", "cols": 2, "items": [
        {"t": "SaaS", "b": "UI and API driven: no custom Java, no direct database integrations", "s": "amber", "at": "custom Java and direct database integrations"},
        {"t": "Disconnected (air-gapped)", "b": "Only on premises", "s": "blue", "at": "fully disconnected installation"},
        {"t": "Partner model", "b": "Control is contractual, not technical", "s": "amber", "at": "your control is contractual"},
        {"t": "The upgrade treadmill", "b": "~3 OpenShift minor releases a year · frequent suite patches · regression test each", "s": "red", "at": "puts you on a treadmill"}]},
     q("And if we fall behind on those upgrades?", "if we fall behind on those upgrades",
       "On ARO: no proactive monitoring, no SLA, best-effort patching")]}},

 {"id": "04", "chapter": "Who Owns What", "bar": "Who owns what", "narration":
  "Here's the line that surprises steering groups most. A managed OpenShift service is not a managed Maximo Application Suite. "
  "Both Microsoft and AWS publish responsibility matrices for their managed OpenShift services. "
  "Both leave applications, third-party operators and customer data with the customer. "
  "The suite and its DB2 operator sit on your side of that line. "
  "So do backups: you save, back up and restore your own data, and you test the restore. "
  "Upgrades are shared too. On one service you initiate them, on the other you schedule them, and on both you test. "
  "And a UK region tells you where the primary data sits, not where backups, logs, disaster recovery copies and support access sit. "
  "Ask for each location in writing. Turn this table into your own RACI chart, agreed with the provider, before scoring.",
  "visual": {"kind": "code2", "heading": "A managed OpenShift service is not a managed suite",
     "left": {"title": "Provider (ARO, ROSA)", "rows": [
        {"t": "OpenShift control plane", "b": "Responsibility matrices published by Microsoft and AWS", "s": "green", "at": "publish responsibility matrices"},
        {"t": "Upgrades: shared", "b": "Initiate on one, schedule on the other", "s": "amber", "at": "Upgrades are shared too"},
        {"t": "UK region", "b": "Primary data only, not every copy", "s": "amber", "at": "a UK region tells you where the primary data sits"}]},
     "right": {"title": "You (H2 and H3)", "rows": [
        {"t": "Applications, operators, data", "b": "The suite and its DB2 operator", "s": "navy", "at": "The suite and its DB2 operator"},
        {"t": "Backups and restore tests", "b": "Save, back up, restore, test", "s": "red", "at": "you test the restore"},
        {"t": "Regression testing", "b": "On every upgrade", "at": "on both you test"},
        {"t": "Your own RACI chart", "b": "Agreed with the provider before scoring", "s": "green", "at": "your own RACI chart"}]},
     "note": "Ask for each location in writing: data, backups, logs, disaster recovery copies, support access"}},

 {"id": "05", "chapter": "Constraints Before Scores", "bar": "Constraints first", "narration":
  "Some facts can't be weighted away. IBM documents that the upgrade to Maximo Manage keeps the database platform. "
  "You can't upgrade an ORACLE deployment straight into a DB2 Manage deployment. "
  "An engine change is a separate project, before or after the upgrade, with its own test cycle. "
  "And DB2's ORACLE compatibility mode isn't a shortcut. IBM has said it is not officially supported for Manage. "
  "So every piece of PL/SQL around Maximo must be counted and rewritten if you leave ORACLE. "
  "Then apply the hard constraints, before anyone scores. Not supported for your release with no written route. "
  "Fails a mandatory security or residency control. Can't meet a fixed date. Breaches a licence term you can't renegotiate. "
  "Remove those options. Otherwise a high score somewhere else quietly compensates for a failure that should have been final.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "The database platform stays in the upgrade", "end": "Then apply the hard constraints", "nodes": [
        {"t": "Maximo 7.6.1.2 on ORACLE", "b": "Straight to Manage 9.2 on DB2: not possible", "s": "red", "at": "You can't upgrade an ORACLE deployment"},
        {"t": "Route 1", "b": "Change engine first, then upgrade", "s": "green", "at": "An engine change is a separate project"},
        {"t": "Route 2", "b": "Upgrade on ORACLE, then change engine", "s": "green", "at": "before or after the upgrade"},
        {"t": "No compatibility shortcut", "b": "Count and rewrite every piece of PL/SQL", "s": "amber", "at": "every piece of PL/SQL around Maximo"}]},
     {"kind": "check", "heading": "Hard constraints: remove before scoring", "start": "Then apply the hard constraints", "items": [
        {"t": "Not supported for your release, no written route", "s": "red", "at": "Not supported for your release"},
        {"t": "Fails a mandatory security or residency control", "s": "red", "at": "Fails a mandatory security"},
        {"t": "Can't meet a fixed date", "s": "red", "at": "Can't meet a fixed date"},
        {"t": "Breaches a licence term you can't renegotiate", "s": "red", "at": "Breaches a licence term"}]}]}},

 {"id": "06", "chapter": "The Weighted Scoring Method", "bar": "Weighted scoring", "narration":
  "The method has six steps. Agree the options. Agree the weights before anyone scores, adding up to a hundred. "
  "Score each option from one to five, with the evidence on screen. Calculate. Test sensitivity. Record the decision with a review date. "
  "Here are the seven hosting criteria with their default weights, scored for a generic mid-sized organisation. "
  "Multiply each weight by its score, add them up, divide by a hundred. "
  "Azure Red Hat OpenShift: three hundred and sixty, so three point six. On premises edges ahead at three point six five. "
  "The honest result is almost a tie. "
  "A question we often hear: so the method doesn't actually pick a winner? "
  "Not for a generic organisation, and that's the point. The weights and constraints that are specific to you break the tie. "
  "And the two hyperscaler services score identically here, because at this level they're equivalent. "
  "What separates them is your landing zone, identity, analytics platform and commercial agreements. "
  "Then test sensitivity. Move each of the top three weights by five points either way. "
  "If the ranking changes, the decision depends on that weight, and the steering group should discuss it explicitly.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Six steps", "w": 300, "end": "Here are the seven hosting criteria", "nodes": [
        {"t": "1. Agree options", "at": "Agree the options"},
        {"t": "2. Weights first", "b": "Adding up to 100", "s": "navy", "at": "Agree the weights before anyone scores"},
        {"t": "3. Score 1 to 5", "b": "With evidence", "at": "Score each option from one to five"},
        {"t": "4. Calculate", "at": "Calculate"},
        {"t": "5. Sensitivity", "at": "Test sensitivity"},
        {"t": "6. Record and review", "s": "green", "at": "Record the decision with a review date"}]},
     {"kind": "window", "title": "Hosting matrix: generic mid-sized organisation (illustrative)", "w": 1000, "start": "Here are the seven hosting criteria", "end": "A question we often hear", "rows": [
        {"t": "Control 15 · Cost 15 · Skills 15 · Compliance 15 · Upgrade cadence 10 · Integration 15 · Residency 15", "at": "seven hosting criteria with their default weights"},
        {"t": "H2: 15×4 + 15×3 + 15×3 + 15×4 + 10×3 + 15×4 + 15×4 = 360", "b": "360 ÷ 100 = 3.60", "s": "blue", "at": "three hundred and sixty"},
        {"t": "H1 3.10 · H2 3.60 · H3 3.60 · H4 3.65 · H5 3.15", "b": "On premises edges ahead", "s": "green", "at": "On premises edges ahead"},
        {"t": "Almost a tie", "s": "amber", "at": "almost a tie"}],
      "side": [
        {"t": "Weight × score", "b": "Add up, divide by 100", "at": "Multiply each weight by its score"}]},
     {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "items": [
        {"t": "So the method doesn't pick a winner?", "b": "Not for a generic organisation, and that's the point", "s": "amber", "at": "the method doesn't actually pick a winner"},
        {"t": "Your weights break the tie", "b": "And your constraints", "s": "navy", "at": "break the tie"},
        {"t": "ARO = ROSA here", "b": "Landing zone · identity · analytics · commercial agreements", "s": "blue", "at": "score identically here"},
        {"t": "Sensitivity: ±5 on the top three weights", "b": "Ranking changed? Discuss that weight", "s": "red", "at": "Move each of the top three weights"}]}]}},

 {"id": "07", "chapter": "Three Organisations, Three Answers", "bar": "Three organisations", "narration":
  "Now the full ten criteria, on three synthetic organisations, with five combined options. "
  "Northbrook Water runs ORACLE, with thousands of lines of PL/SQL feeding regulatory returns, and nine months to go live. "
  "Keeping ORACLE scores four point oh, well clear of the rest, because it avoids a rewrite on the critical path. "
  "Its open item: a written IBM position for ORACLE hosting on Azure. "
  "Kestrel Moor Networks is a regulated energy operator, already on DB2, whose data must stay in its own accredited data centres. "
  "Security weighs twenty-five. DB2 in its own cluster scores four point four. "
  "Notice the tie at three point oh five lower down: that's where sensitivity testing earns its keep. "
  "And this is the organisation where a cloud first policy, read without its exceptions, points the wrong way. "
  "Calder Vale Facilities has two people in IT and no database administrator. Skills weigh twenty. "
  "The IBM-managed service comes first at three point nine, with SQL SERVER on a Microsoft-managed database a credible fallback. "
  "A question we often hear: three different winners, so which one is right? "
  "All three, for their own organisation. The weights did most of the work, which is why they're agreed before scoring. "
  "And every first choice still carried an open item that needed written confirmation.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Three synthetic organisations, five combined options", "end": "A question we often hear", "cols": 3, "items": [
        {"t": "Northbrook Water", "b": "ORACLE · PL/SQL · nine months · O3 ORACLE in public cloud 4.00 · others 2.75 to 3.25", "s": "blue", "at": "Northbrook Water runs ORACLE"},
        {"t": "Kestrel Moor Networks", "b": "Regulated energy operator · DB2 · own data centres · security 25 · O1 DB2 on premises 4.40 · O2 = O3 3.05", "s": "navy", "at": "Kestrel Moor Networks is a regulated energy operator"},
        {"t": "Calder Vale Facilities", "b": "SQL SERVER · two in IT, no DBA · skills 20 · O5 IBM-managed 3.90 · O4 3.50", "s": "green", "at": "Calder Vale Facilities has two people"}],
      "note": "All organisations and scores are synthetic"},
     q("Three different winners. So which one is right?", "which one is right",
       "All three, for their own organisation: the weights did most of the work")]}},

 {"id": "08", "chapter": "Steering Group Questions and Checklist", "bar": "Steering group", "narration":
  "Before anyone signs, the steering group should be able to answer a short set of questions with evidence, not opinion. "
  "Where's the compatibility report for our exact versions, saved on the day we decided? "
  "Does the plan change the engine, and if so, is that a separate project? "
  "How many engine-specific objects and stored queries have we counted? "
  "Have we migrated a full-size copy, and how long did it take? Have we proved recovery objectives in a timed test? "
  "Where does every copy of our data sit? And what would it take to leave? "
  "If more than three questions have no evidence-based answer, the decision isn't ready. "
  "A question we often hear: we've already chosen, is it too late? "
  "It's never too late to check. Applied honestly, this method sometimes confirms the decision you made and sometimes overturns it. "
  "Either way, you'll be able to explain why, to auditors, users and the board.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Questions for the steering group", "end": "A question we often hear", "items": [
        {"t": "SPCR extract for our exact combination", "at": "Where's the compatibility report"},
        {"t": "Does the plan change the database engine?", "at": "Does the plan change the engine"},
        {"t": "Engine-specific objects and queries counted", "at": "How many engine-specific objects"},
        {"t": "Full-size copy migrated in a trial", "at": "Have we migrated a full-size copy"},
        {"t": "RPO and RTO proved in a timed test", "at": "Have we proved recovery objectives"},
        {"t": "Where data, backups, logs and support access sit", "at": "Where does every copy of our data sit"},
        {"t": "What it would take to leave", "at": "what would it take to leave"},
        {"t": "More than 3 unanswered = not ready", "s": "red", "at": "the decision isn't ready"}]},
     q("We've already chosen. Is it too late?", "is it too late",
       "Never too late to check: confirm or overturn, and be able to explain why")]}},

 {"id": "09", "chapter": "Takeaways", "narration":
  "Two decisions, scored separately. Constraints before scores. Weights agreed first, and evidence for every number.",
  "visual": {"kind": "cards", "heading": "Three takeaways", "items": [
     {"t": "Two decisions", "b": "Scored separately", "s": "blue", "at": "Two decisions, scored separately"},
     {"t": "Constraints before scores", "s": "red", "at": "Constraints before scores"},
     {"t": "Weights first", "b": "Evidence for every number", "s": "green", "at": "Weights agreed first"}]}},

 end_sec("10", 7,
  "The full guide, with the combination matrix, the responsibility table and every scoring example, is at www.scaitechs.com, in Guides. "
  "Subscribers can download the scoring workbook from the members' area. "
  "Next in the series, episode eight: sizing Maximo Application Suite 9.2 on Azure. "
  "Thanks for watching. The voice in this video is AI-generated, and the examples are synthetic."),
]
add_disclaimer(EP)
