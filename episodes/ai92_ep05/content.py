# Maximo Application Suite 9.2 and AI, Episode 5: Scenario, getting Maximo 7.6.1.2 pump data ready for Condition Insight (remake v2.0, presenter-free narration, fictional).
# Source: long-video script v2.0 of the illustrative scenario "Getting Maximo 7.6.1.2 Pump Data Ready for Condition Insight", article v2.0 (scaitechs.com, Insights). Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec
from series_ai92 import cards

TITLE = "Scenario: Getting Maximo 7.6.1.2 Pump Data Ready for Condition Insight"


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


_title = title_sec("AI92", 5)
_title["visual"]["title"] = TITLE
_title["narration"] = "Maximo Application Suite 9.2 and AI, episode five: getting Maximo 7.6.1.2 pump data ready for Condition Insight."

EP = ep_meta("AI92", 5, "Illustrative scenario 'Getting Maximo 7.6.1.2 Pump Data Ready for Condition Insight', article v2.0, long-video script v2.0 (scaitechs.com, Insights)", version="2.0", narration="2.0")
EP["title"] = TITLE
EP["date"] = "20 December 2026"
EP["scenario"] = True
EP["summary"] = "A fictional water utility, DEMO Water, profiles IBM Maximo 7.6.1.2 pump data with read-only queries on a replica, scores readiness per site, picks a pilot, fixes data through audited processes and pilots Maximo Condition Insight after its upgrade to Maximo Application Suite 9.2. Entirely fictional, built for teaching."
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-water-utility-condition-data"
EP["tags"] = "#Maximo #MaximoApplicationSuite #DataQuality #ConditionBasedMaintenance #AssetManagement"
EP["sections"] = [
 _title,

 {"id": "01", "chapter": "The Question Nobody Could Answer", "bar": "The question", "narration":
  "Today's story is invented for teaching: a fictional water utility we call DEMO Water. Forty thousand assets on Maximo 7.6.1.2, an upgrade to Maximo Application Suite 9.2 within eighteen months, "
  "and a clear wish to use Condition Insight on its pumps soon after go-live. "
  "The asset management lead asks one simple question. If we switched Condition Insight on tomorrow, would it tell us anything useful about our pumps? Nobody can answer with confidence. "
  "Meters are read differently at each site. Failure codes are patchy. Inspections are free text. And the hierarchy was built site by site. "
  "A question we often hear: isn't that exactly what the AI is for, coping with messy data? It reads what you give it. If the readings are stale and the failures are uncoded, it has less to read, and its advice gets weaker. "
  "The good news is that most of this can be fixed on the old system, before the upgrade.",
  "visual": {"kind": "multi", "scenes": [
     cards("DEMO Water (Fictional)", [
       ("40,000 assets", "On Maximo 7.6.1.2", "Forty thousand assets", "blue"),
       ("Upgrade in 18 months", "To Maximo Application Suite 9.2", "within eighteen months"),
       ("Target: pumps", "Condition Insight after go-live", "Condition Insight on its pumps", "green"),
       ("Would it tell us anything useful?", "Meters, failure codes, inspections, hierarchy all uneven", "would it tell us anything useful", "amber")], cols=2, end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("Isn't that exactly what the AI is for?", "Doesn't it cope with messy data?", "isn't that exactly what the AI is for", "amber"),
       ("It reads what you give it", "Fix most of it on the old system, before the upgrade", "It reads what you give it", "blue")], cols=1, start="A question we often hear")]}},

 {"id": "02", "chapter": "What IBM Says Condition Insight Reads", "bar": "What it reads", "narration":
  "Let's stick to what IBM has published. IBM introduced Maximo Condition Insight in December 2025, as an agentic AI capability within Maximo Asset Performance Management, powered by watsonx. "
  "It evaluates work orders, meter readings, time-series data, metrics, alerts and FMEA data. In the 9.2 announcement, IBM adds inspections and reliability strategies to that list. "
  "What comes out is a plain-language explanation of condition, the trends behind it, and a recommended action, mapped from condition to failure modes. "
  "IBM also says the AI will soon be able to create or update work orders. Treat that as direction, not as a date. "
  "Three things we could not confirm from public material: how it is licensed in your agreement, which AI Service components it uses, and exactly how it reads inspection results. Ask IBM for your release. "
  "A question we often hear: so the inputs are just the things we already record? Exactly. And that is the point. The inputs are the records your planners and engineers already create every day.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "IBM Announcements: 5 December 2025 and 25 June 2026", "end": "Three things we could not confirm", "nodes": [
       N("Inputs", "Work orders, meters, time series, metrics, alerts, FMEA", "It evaluates work orders", "blue"),
       N("Added in 9.2", "Inspections and reliability strategies", "IBM adds inspections"),
       N("Outputs", "Plain-language condition, trends, actions mapped to failure modes", "What comes out", "green")],
      "band": {"t": "Will soon create or update work orders", "b": "Direction, not a date", "at": "Treat that as direction", "s": "amber"}},
     cards("To Confirm for Your Release", [
       ("Licence entitlement", "", "how it is licensed", "amber"),
       ("AI Service template mapping", "", "which AI Service components", "amber"),
       ("Inspection data path", "", "how it reads inspection results", "amber"),
       ("The inputs you already record", "Planners and engineers, every day", "so the inputs are just the things", "blue")], cols=2, start="Three things we could not confirm")]}},

 {"id": "03", "chapter": "Where That Data Lives in Maximo 7.6.1.2", "bar": "Where the data lives", "narration":
  "Now map each input to the tables you already have. Work history sits in the work order table, with problem, cause and remedy in the failure report table. "
  "Run-hour meters are continuous meters, read into the meter reading table. Vibration and motor current are usually gauge meters, and those readings live somewhere else entirely: the measurement table. "
  "That detail matters. Many profiling scripts count only meter readings, and conclude that a site with years of vibration data has none. "
  "One more behaviour. A continuous meter on a rotating pump follows the pump when it moves. That is right for the pump's own wear. "
  "But if your question is about the duty position, you will need location meters, or a clear rule for reading history across a swap. "
  "A question we often hear: and FMEA data? We do not hold that in Maximo at all. Most organisations do not. It sits in spreadsheets. "
  "Plan now how it will map into Reliability Strategies after the upgrade. That is episode six.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Where each input lives in Maximo 7.6.1.2", "end": "One more behaviour", "rows": [
       N("Work history", "WORKORDER, FAILUREREPORT", "Work history sits in the work order table", "blue"),
       N("Continuous meters", "ASSETMETER, METERREADING", "Run-hour meters are continuous meters"),
       N("Gauge readings", "MEASUREPOINT, MEASUREMENT", "the measurement table"),
       N("Hierarchy", "LOCANCESTOR, CLASSANCESTOR"),
       N("FMEA", "Usually spreadsheets", s="amber")],
      "side": [N("Gauge readings are NOT in METERREADING", "Count both paths", "That detail matters", "red")]},
     cards("Meters, Moves and FMEA", [
       ("The meter follows the pump", "Right for the pump's own wear", "follows the pump when it moves", "blue"),
       ("Duty position questions", "Location meters, or a rule across a swap", "about the duty position", "amber"),
       ("FMEA in spreadsheets", "Plan the mapping into Reliability Strategies: episode six", "It sits in spreadsheets", "green")], start="One more behaviour")]}},

 {"id": "04", "chapter": "Profiling Meters Without Touching Production", "bar": "Profiling meters", "narration":
  "DEMO Water starts with questions, not data. Five of them. Which duty pumps show worsening vibration? Why has one pump failed three times this year? "
  "What should we do about rising motor current? Which stations have both pumps in a pair in poor condition? And which pumps have no condition data at all? Each question names the data it needs. "
  "Then it fixes the scope once. All operating pumps in the pump class, or any child class, found through the class ancestor table. Every query reads that same scope, so the percentages add up. "
  "The queries are read-only, run on a replica, outside the morning peak. Meter coverage. Staleness over ninety days. Readings per meter per year, because four readings a year is not a trend. "
  "And units of measure: vibration in two different units is a problem no AI should have to guess. "
  "On DB2, keep the date arithmetic on the right-hand side: last reading earlier than now minus ninety days. "
  "Subtracting two timestamps gives a packed duration, not days, and the test quietly returns almost nothing.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Five Target Questions", "end": "Then it fixes the scope once", "items": [
       N("Worsening vibration on duty pumps", at="worsening vibration"),
       N("Repeat failures on one pump", at="failed three times this year"),
       N("Rising motor current", at="rising motor current"),
       N("Duty and standby both poor", at="both pumps in a pair"),
       N("Pumps with no condition data", at="no condition data at all")]},
     {"kind": "window", "title": "Read-only profiling on a replica (synthetic)", "start": "Then it fixes the scope once", "end": "On DB2, keep the date arithmetic", "rows": [
       N("Scope: operating pumps in the pump class or any child", "Through CLASSANCESTOR: one scope for every query", "fixes the scope once", "blue"),
       N("Meter coverage", "", "Meter coverage"),
       N("Staleness over 90 days", "", "Staleness over ninety days"),
       N("Readings per meter per year", "Four a year is not a trend", "Readings per meter per year"),
       N("Units of measure", "One unit per quantity", "units of measure", "amber")],
      "side": [N("Read-only, replica, off-peak", "Never production", "run on a replica", "green")]},
     {"kind": "code2", "heading": "Ninety Days Ago, Three Platforms", "start": "On DB2, keep the date arithmetic",
      "left": {"title": "DB2", "rows": [
        N("CURRENT TIMESTAMP - 90 DAYS", "Arithmetic on the right-hand side", "On DB2", "blue"),
        N("Never subtract timestamps and compare with days", "Gives a packed duration", "Subtracting two timestamps", "red")]},
      "right": {"title": "ORACLE and SQL SERVER", "rows": [
        N("ORACLE: SYSDATE - 90", ""),
        N("SQL SERVER: DATEADD(day, -90, GETDATE())", "")]}}]}},

 {"id": "05", "chapter": "Failure Codes and the Hierarchy", "bar": "Failure codes and hierarchy", "narration":
  "Next, failure reporting. Over three years of closed corrective work on pumps, how many carry a failure class, a problem, a cause and a remedy? Count all four. "
  "Then count how often the problem code is a catch-all, like other or unknown. Those look complete, and tell you nothing. "
  "Then the hierarchy. Using the LOCANCESTOR table, find pumps with no station anywhere above them. "
  "Ancestor tables hold every parent of every location, so this works the same on DB2, ORACLE and SQL SERVER, with no recursive queries. "
  "A question we often hear: what did the numbers actually show? Three very different sites. At DEMO North, seventy-eight percent of pumps have a meter, and fifty-two percent of corrective work has class and problem codes. "
  "At DEMO South, forty-one percent and twenty-three percent, with nearly half the run-hour meters stale. DEMO East sits in between. One average would have hidden all of that.",
  "visual": {"kind": "multi", "scenes": [
     cards("Failure Reporting and Hierarchy", [
       ("Four counters", "Failure class, problem, cause, remedy", "Count all four", "blue"),
       ("Catch-all codes", "Other or unknown: complete-looking, tell you nothing", "a catch-all", "amber"),
       ("Pumps with no station above", "LOCANCESTOR: every parent of every location", "no station anywhere above them", "red"),
       ("Same on every platform", "DB2, ORACLE, SQL SERVER; no recursive queries", "no recursive queries", "green")], cols=2, end="A question we often hear"),
     cards("Three Sites (Synthetic Figures)", [
       ("DEMO-NORTH", "78% pumps with a meter; 52% class and problem coded", "At DEMO North", "green"),
       ("DEMO-SOUTH", "41% and 23%; nearly half run-hour meters stale", "At DEMO South", "red"),
       ("DEMO-EAST", "In between", "DEMO East sits in between", "amber")], start="A question we often hear")]}},

 {"id": "06", "chapter": "Scoring Readiness and Choosing the Pilot", "bar": "Readiness score", "narration":
  "Numbers only help if they lead to a decision. So the team turns them into a readiness score, with weights and thresholds agreed before anyone sees the results. "
  "Current continuous meters and full failure reporting carry the most weight, a quarter each. Gauge readings, units, hierarchy and structured inspections make up the rest. "
  "DEMO North comes out amber, with two greens. DEMO South is red on four of six. The decision makes itself: DEMO North is the pilot site. DEMO South waits for wave two, after its meter regime is fixed. "
  "And the team does not fix every pump. It ranks them by criticality, and cleans only the top two levels: about nine hundred pumps. Nine hundred is a project. Forty thousand assets is a career. "
  "A question we often hear: is that scorecard an IBM model? No. It is our method, and the weights are a suggestion. What matters is agreeing them before the results come in.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Readiness scorecard (our method, synthetic)", "end": "And the team does not fix every pump", "rows": [
       N("Current continuous meters: 25%", "", "a quarter each", "blue"),
       N("Full failure reporting: 25%", "", "full failure reporting carry"),
       N("Gauge readings 20%; units, hierarchy, inspections 10% each", "", "make up the rest"),
       N("DEMO-NORTH: amber, two greens", "Pilot site", "DEMO North comes out amber", "green"),
       N("DEMO-SOUTH: red on four of six", "Wave two, after the meter regime is fixed", "DEMO South is red", "red")],
      "side": [N("Weights agreed first", "Before anyone sees the results", "agreed before anyone sees", "amber")]},
     {"kind": "flow", "heading": "Let Criticality Limit the Work", "start": "And the team does not fix every pump", "end": "A question we often hear", "nodes": [
       N("3,510 pumps", "In scope", "does not fix every pump", "blue"),
       N("Ranked by criticality", "", "ranks them by criticality"),
       N("About 900 critical pumps", "Criticality 4 and 5", "about nine hundred pumps", "green")],
      "band": {"t": "Nine hundred is a project", "b": "Forty thousand assets is a career", "at": "Nine hundred is a project"}},
     ask("Is that scorecard an IBM model? No: our method; weights are a suggestion", "is that scorecard an IBM model", start="A question we often hear")]}},

 {"id": "07", "chapter": "Fixing Through Process, Then the Pilot", "bar": "Fix, then pilot", "narration":
  "The clean-up is deliberately ordinary. Retire duplicate meters and standardise names. Agree minimum reading frequencies by criticality. One unit per quantity. "
  "A simpler pump failure hierarchy, and a short refresher for the supervisors who close work. The ten most common free-text checks turned into structured inspection forms for the new system. And pumps moved to the right station. "
  "Every fix goes through normal, audited Maximo applications. Never direct database updates. They bypass business rules, leave no audit trail, and they do not change the habits that create the next bad record. "
  "After the upgrade, the pilot switches on Condition Insight for critical pumps at DEMO North only. The team asks its five questions every week, "
  "and logs each recommendation with the engineer's response: accept, adjust or reject, with a reason. "
  "In our illustrative outcome, critical pumps with a current run-hour meter rise from sixty-one to ninety-two percent, and full failure reporting doubles.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Clean-Up: Deliberately Ordinary", "end": "Every fix goes through", "items": [
       N("Duplicate meters retired, names standardised", at="Retire duplicate meters"),
       N("Minimum reading frequencies by criticality", at="minimum reading frequencies"),
       N("One unit per quantity", at="One unit per quantity"),
       N("Simpler failure hierarchy and supervisor refresher", at="A simpler pump failure hierarchy"),
       N("Top ten free-text checks as structured inspection forms", at="structured inspection forms"),
       N("Pumps moved to the right station", at="pumps moved to the right station")]},
     cards("Fix Through Process", [
       ("Direct database updates", "Bypass rules, no audit trail, no habit change", "Never direct database updates", "red"),
       ("Audited Maximo applications", "Every fix, with an audit trail", "normal, audited Maximo applications", "green")], start="Every fix goes through", end="After the upgrade"),
     {"kind": "window", "title": "Pilot log (DEMO-NORTH, critical pumps)", "start": "After the upgrade", "rows": [
       N("Date, pump, recommendation", "Five questions asked every week", "asks its five questions every week", "blue"),
       N("Response: accept, adjust or reject", "With a reason", "accept, adjust or reject"),
       N("Current run-hour meters: 61% to 92%", "Illustrative only", "rise from sixty-one to ninety-two percent", "green"),
       N("Full failure reporting: 37% to 74%", "Illustrative only", "full failure reporting doubles", "green")]}]}},

 {"id": "08", "chapter": "Three More Ways Pump Data Goes Wrong", "bar": "Three more cases", "narration":
  "Three more invented cases. First, a drainage operator with four thousand readings a year on some pumps. It looks perfect, until you see two interfaces posting the same meter, "
  "one as a delta and one as a total. High density is not good data. Agree one source per meter. "
  "Second, a heat network convinced it had no condition data, because a script found nothing in meter readings. Its vibration history was in the measurement table all along. "
  "Third, an irrigation board that swaps pumps between boreholes every season. Run hours follow the pump, but every question is about the borehole. "
  "Decide whether each question is about the unit or the position, before you design anything. "
  "A question we often hear: if I only had time for one check? Profile both meter paths before you call a site data-poor. It is the cheapest mistake to avoid.",
  "visual": {"kind": "multi", "scenes": [
     cards("Three More Invented Cases", [
       ("DEMO Drainage", "4,000 readings a year: two interfaces, one meter. One source per meter", "a drainage operator", "red"),
       ("DEMO Heat", "'No condition data': it was in MEASUREMENT", "a heat network", "amber"),
       ("DEMO Fields", "The pump that moved: unit or position?", "an irrigation board", "blue")], end="A question we often hear"),
     cards("If You Only Have Time for One Check", [
       ("Profile both meter paths", "Before you call a site data-poor", "Profile both meter paths", "green")], cols=1, start="A question we often hear")]}},

 {"id": "09", "chapter": "Five Lessons", "bar": "Five lessons", "narration":
  "Five lessons. Start from questions, not data. Profile before you promise. Let criticality limit the work. Fix through process, not scripts. "
  "And measure acceptance, not just usage: a rejected recommendation tells you exactly where the data still needs work. "
  "The full article has every query from this video, the date forms for DB2, ORACLE and SQL SERVER, the scorecard and a checklist. "
  "The voice in this video is AI-generated. Always validate with IBM's documentation for your release, and with your own testing.",
  "visual": {"kind": "check", "heading": "Five Lessons", "items": [
     N("Start from questions", at="Start from questions"),
     N("Profile before you promise", at="Profile before you promise"),
     N("Let criticality limit the work", at="Let criticality limit the work"),
     N("Fix through process", at="Fix through process"),
     N("Measure acceptance", at="measure acceptance")]}},

 end_sec("AI92", 5),
]
