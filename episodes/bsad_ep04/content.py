# Building Safety and Asset Data, Episode 4: Asset Register Data Quality (version 2.0).
# Source: BSAD Episode 4 article v2.0 and long-video script v2.0 (scaitechs.com, Insights). Narration = captions.
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Synthetic examples only; SQL is illustrative.
from series_cafm_extra import ep_meta, title_sec, end_sec


def C(heading, items, **k):
    v = {"kind": "cards", "heading": heading, "items": []}
    for it in items:
        d = dict(zip(("t", "b", "at", "s"), it))
        v["items"].append({key: val for key, val in d.items() if val})
    v.update(k)
    return v


def Q(text, anchor="A question we often hear", answer=None, answer_at=None):
    items = [(text, "", anchor, "amber")]
    if answer:
        items.append((answer[0], answer[1], answer_at, "green"))
    return C("A Question We Often Hear", items, cols=1, start=anchor)


EP = ep_meta("BSAD", 4, "", version="2.0", narration="2.0")
EP.update({"name": "BSAD_Ep04_v2.0", "narration": "BSAD_Ep04_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
           "source": "BSAD Episode 4 article v2.0 'Asset Register Data Quality: How to Measure It, Fix It and Keep It' and long-video script v2.0 (scaitechs.com, Insights)"})
EP["summary"] = ("Survey figures on asset register accuracy, six data quality dimensions, desk checks with illustrative SQL for DB2, ORACLE and SQL SERVER, "
                 "field sample surveys, weighted scoring, fixing a register in the right order, keeping it accurate, and three invented scenarios.")
EP["article_url"] = "https://www.scaitechs.com/insights-asset-register-data-quality"
EP["tags"] = "#AssetRegister #DataQuality #CAFM #FacilitiesManagement #AssetManagement #Maximo #MRIEvolution"

EP["sections"] = [
 title_sec("BSAD", 4),

 {"id": "01", "chapter": "The Uncomfortable Numbers", "bar": "The numbers", "narration":
  "Every maintenance programme, every cost forecast and every compliance figure starts from the asset register. "
  "If the register is wrong, everything built on it is wrong too. "
  "SFG20's State of Facilities Management 2026 survey, of nearly two hundred professionals, found that only fifteen percent said their register was fully accurate. "
  "Nearly one in ten had no register at all. Half still kept at least part of it in spreadsheets. "
  "And thirty-eight percent either didn't update their register, or didn't know how often it was updated. "
  "These are self-reported figures from a modest sample, so treat them as an indication. But they match a familiar pattern. "
  "Most registers are partly right, and nobody is quite sure which part. "
  "A question we often hear: our CAFM vendor says we're at ninety-five percent. Should I believe it? "
  "Ask what was measured, how, and for which assets. A single number nobody can explain isn't a measure. It's a mood.",
  "visual": {"kind": "multi", "scenes": [
     C("Survey Figures (Self-Reported, 2026)", [
       ("15%", "Say their register is fully accurate", "only fifteen percent", "red"),
       ("Nearly 1 in 10", "Have no asset register at all", "Nearly one in ten", "red"),
       ("50%", "Keep at least part of it in spreadsheets", "Half still kept", "amber"),
       ("38%", "Don't update it, or don't know how often", "thirty-eight percent", "amber")],
       cols=2, end="A question we often hear",
       note="Source: SFG20 State of Facilities Management 2026, as reported in the trade press in June 2026"),
     Q("Our CAFM vendor says we're at ninety-five percent. Should I believe it?",
       answer=("What was measured, how, for which assets?", "A number nobody can explain is a mood, not a measure"), answer_at="Ask what was measured")]}},

 {"id": "02", "chapter": "Six Dimensions of Accurate", "bar": "Six dimensions", "narration":
  "Accurate is really six things. Completeness: every asset is there, and every mandatory field is filled. "
  "Accuracy: the register matches what's on site. Uniqueness: one record per physical asset. "
  "Consistency: the same thing described the same way everywhere. Timeliness: changes recorded promptly. "
  "And hierarchy integrity: every asset in a valid location, every location in a valid parent. "
  "Each has its own cause, and its own fix. Duplicates come from migrations and mobilisations. Missing fields come from weak entry rules. "
  "Inaccuracy comes from never checking on site. Hierarchy problems come from building changes nobody recorded. "
  "Look at a weak air handling unit record. Serial: TBC. Manufacturer: Various. Install date: the first of January 1900. "
  "A completeness check counts those as filled in. They aren't. Count placeholders as blanks. "
  "For a published structure, the government's Facilities Management Standard 002 is worth reading, even if it doesn't bind you: "
  "a site, building, floor, space and asset hierarchy, SFG20 criticality codes, condition grades from British Standard 8544, and rolling sample surveys.",
  "visual": {"kind": "multi", "scenes": [
     C("Six Dimensions", [
       ("Completeness", "Everything there, fields filled", "Completeness: every asset", "blue"),
       ("Accuracy", "Matches what's on site", "Accuracy: the register matches", "blue"),
       ("Uniqueness", "One record per physical asset", "Uniqueness: one record", "blue"),
       ("Consistency", "Described the same way", "Consistency: the same thing", "blue"),
       ("Timeliness", "Changes recorded promptly", "Timeliness: changes", "blue"),
       ("Hierarchy integrity", "Valid location, valid parent", "hierarchy integrity", "navy")],
       cols=3, end="Look at a weak air handling unit record"),
     {"kind": "code2", "heading": "Placeholders Are Blanks", "start": "Look at a weak air handling unit record", "end": "For a published structure",
      "note": "Invented record for illustration",
      "left": {"title": "Weak air handling unit record", "rows": [
        {"t": "Serial: 'TBC'", "s": "red", "at": "Serial: TBC"},
        {"t": "Manufacturer: 'Various'", "s": "red", "at": "Manufacturer: Various"},
        {"t": "Install date: 01/01/1900", "s": "red", "at": "Install date"}]},
      "right": {"title": "What a completeness check should see", "rows": [
        {"t": "Counted as filled in", "b": "A naive check", "s": "amber", "at": "counts those as filled in"},
        {"t": "Count placeholders as blanks", "s": "green", "at": "Count placeholders as blanks"}]}},
     {"kind": "flow", "heading": "Facilities Management Standard 002", "start": "For a published structure", "nodes": [
       {"t": "Site"}, {"t": "Building"}, {"t": "Floor"}, {"t": "Space"},
       {"t": "Asset", "s": "blue", "at": "space and asset hierarchy"}],
      "band": {"t": "Also in the standard", "b": "SFG20 criticality codes · BS 8544 condition grades · rolling sample surveys", "s": "navy", "at": "rolling sample surveys"}}]}},

 {"id": "03", "chapter": "Desk Checks", "bar": "Desk checks", "narration":
  "Desk checks run against the data, and they're cheap. Completeness: mandatory fields filled, placeholders excluded, "
  "and buildings missing a required class, like a residential block with no fire doors. Uniqueness: the same serial on two active assets. "
  "Consistency: a class that says pump, and a description that says fan. "
  "Timeliness: assets not verified within the agreed cycle, or with no work orders for longer than their frequency. "
  "Hierarchy: assets with no location, and active assets sitting in inactive locations. "
  "In Maximo 7.6.1.2 and Maximo Application Suite 9.2, these checks are short queries on the asset, locations and work order tables. "
  "Here's one that finds duplicate serial numbers, excluding the placeholders. It runs on DB2, ORACLE and SQL SERVER with little change. "
  "The one place they differ is date arithmetic. Three hundred and sixty-five days ago is written three different ways. "
  "Test on your own platform, and always on a reporting copy, never on production. "
  "A question we often hear: and for MRI Evolution? "
  "The same checks, through its reporting tools or a reporting copy of the database, using the names in your version.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Desk checks by dimension", "end": "In Maximo 7.6.1.2", "rows": [
       {"t": "Completeness", "b": "Mandatory fields, placeholders excluded · buildings missing a required class", "s": "blue", "at": "Completeness: mandatory fields filled"},
       {"t": "Uniqueness", "b": "The same serial on two active assets", "s": "blue", "at": "Uniqueness: the same serial"},
       {"t": "Consistency", "b": "Class says pump, description says fan", "s": "blue", "at": "Consistency: a class that says pump"},
       {"t": "Timeliness", "b": "Not verified within the cycle · no work orders for too long", "s": "blue", "at": "Timeliness: assets not verified"},
       {"t": "Hierarchy", "b": "No location · active assets in inactive locations", "s": "blue", "at": "Hierarchy: assets with no location"}],
      "side": [{"t": "Cheap", "b": "They run against the data", "s": "green", "at": "they're cheap"},
               {"t": "Residential block, no fire doors", "b": "A missing required class", "s": "amber", "at": "a residential block with no fire doors"}]},
     {"kind": "code2", "heading": "Illustrative SQL: Duplicate Serial Numbers", "start": "In Maximo 7.6.1.2", "end": "A question we often hear",
      "note": "Illustrative only. Adapt to your schema and test on a reporting copy, never on production.",
      "left": {"title": "Duplicates by serial (DB2, ORACLE, SQL SERVER)", "rows": [
        {"t": "SELECT a.siteid, a.manufacturer, a.serialnum, COUNT(*)", "at": "Here's one that finds duplicate serial numbers"},
        {"t": "FROM asset a WHERE a.status NOT IN ('DECOMMISSIONED')"},
        {"t": "AND UPPER(TRIM(a.serialnum)) NOT IN ('TBC','N/A','UNKNOWN','-')", "s": "amber", "at": "excluding the placeholders"},
        {"t": "GROUP BY a.siteid, a.manufacturer, a.serialnum HAVING COUNT(*) > 1"}]},
      "right": {"title": "365 days ago, three ways", "rows": [
        {"t": "DB2:  CURRENT DATE - 365 DAYS", "s": "blue", "at": "The one place they differ is date arithmetic"},
        {"t": "ORACLE:  SYSDATE - 365", "s": "blue", "at": "written three different ways"},
        {"t": "SQL SERVER:  DATEADD(day, -365, GETDATE())", "s": "blue", "at": "written three different ways"},
        {"t": "Reporting copy, never production", "s": "red", "at": "always on a reporting copy"}]}},
     Q("And for MRI Evolution?",
       answer=("The same checks", "Reporting tools or a reporting copy, with your version's names"), answer_at="The same checks")]}},

 {"id": "04", "chapter": "Field Checks", "bar": "Field checks", "narration":
  "Desk checks can't tell you if a luminaire is really where the register says. For that, you need a sample survey. "
  "In an invented example, a council sampled a hundred and twenty emergency luminaires out of two thousand four hundred, across sixty-four buildings. "
  "Six weren't found. Thirteen were in different rooms. Three couldn't be reached. "
  "Four of the six missing lights had been removed in a refurbishment with no work order. "
  "So the register was corrected, and a removal outcome added to the refurbishment job template. "
  "The location mismatches clustered in two buildings where room numbers had changed: the hierarchy was fixed first, then the assets. "
  "Report not verifiable items separately. Counting them as matches flatters the score. "
  "And when desk checks look clean but the survey is poor, the data is complete, but wrong. That's the most dangerous combination of all. "
  "A question we often hear: how big should the sample be? "
  "It depends on the size of the register and how confident you need to be. "
  "Many teams start with a few percent of each safety-critical class every quarter, then sample more where mismatch rates are high. "
  "Agree the approach with whoever will rely on the results.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Invented council estate: 64 buildings, 2,400 luminaires, sample of 120", "end": "Report not verifiable items", "rows": [
       {"t": "6 not found", "b": "4 removed in a refurbishment with no work order", "s": "red", "at": "Six weren't found"},
       {"t": "13 in different rooms", "b": "Clustered in two buildings with renumbered rooms", "s": "amber", "at": "Thirteen were in different rooms"},
       {"t": "3 could not be reached", "b": "Rebooked, not ignored", "s": "amber", "at": "Three couldn't be reached"},
       {"t": "Fix 1: removal outcome", "b": "Added to the refurbishment job template", "s": "green", "at": "a removal outcome added"},
       {"t": "Fix 2: hierarchy first, then assets", "s": "green", "at": "the hierarchy was fixed first"}],
      "side": [{"t": "Sample survey", "b": "What desk checks can't see", "s": "blue", "at": "you need a sample survey"}]},
     C("Reading the Results", [
       ("Not verifiable: report separately", "Never count it as a match", "Report not verifiable items separately", "amber"),
       ("Clean desk, poor survey", "Complete, but wrong: the most dangerous combination", "the data is complete, but wrong", "red")],
       start="Report not verifiable items", end="A question we often hear"),
     Q("How big should the sample be?",
       answer=("A few percent of each safety-critical class", "Every quarter, more where mismatch rates are high"), answer_at="Many teams start with a few percent")]}},

 {"id": "05", "chapter": "Scoring", "bar": "Scoring", "narration":
  "Turn each check into a percentage, and weight the dimensions. In an invented hospital estate with forty-eight thousand assets, "
  "completeness and accuracy carry a quarter of the weight each, uniqueness and timeliness fifteen percent, consistency and hierarchy ten. "
  "The whole register scores about ninety-two percent. Looks healthy. "
  "Now score the six thousand two hundred fire doors on their own. Seventy-eight percent. Accuracy, sixty-four. Timeliness, fifty-eight. "
  "The overall score was hiding the weakest data, exactly where it matters most. "
  "A question we often hear: how do we stop people arguing about the numbers? "
  "Publish the calculation with the score. Round only the final figure. "
  "And link every red number to the list of records behind it, so the report leads straight to action.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Invented Hospital Estate: Weighted Scores", "end": "A question we often hear",
      "note": "Weights: completeness 25%, accuracy 25%, uniqueness 15%, timeliness 15%, consistency 10%, hierarchy 10%. Invented figures.",
      "left": {"title": "Whole register: 48,000 assets", "rows": [
        {"t": "Completeness 92% · accuracy 88%", "at": "completeness and accuracy carry a quarter"},
        {"t": "Uniqueness 98% · timeliness 85%", "at": "uniqueness and timeliness fifteen percent"},
        {"t": "Consistency 95% · hierarchy 99%", "at": "consistency and hierarchy ten"},
        {"t": "Weighted score: 91.9%", "s": "green", "at": "about ninety-two percent"}]},
      "right": {"title": "Fire doors only: 6,200", "rows": [
        {"t": "Completeness 81%", "at": "score the six thousand two hundred fire doors"},
        {"t": "Accuracy 64%", "s": "red", "at": "Accuracy, sixty-four"},
        {"t": "Timeliness 58%", "s": "red", "at": "Timeliness, fifty-eight"},
        {"t": "Weighted score: 78.1%", "s": "amber", "at": "Seventy-eight percent"}]}},
     Q("How do we stop people arguing about the numbers?",
       answer=("Publish the calculation with the score", "Round only the final figure · link every red number to its records"), answer_at="Publish the calculation")]}},

 {"id": "06", "chapter": "Fix in the Right Order", "bar": "Fix in order", "narration":
  "Fixing a register is a project with a start and an end. First, agree the data standard: classes, mandatory fields per class, naming, condition scale, "
  "criticality and hierarchy levels. Without it, every fix is a matter of opinion. "
  "Second, fix the hierarchy before the assets. You can't verify an asset against a location that's wrong. "
  "Third, resolve duplicates by rule, not by hunch. Keep the record with the most work order history, re-point open work and preventive maintenance records, "
  "and retire the other with a cross-reference. Never simply delete it; you'd lose its history. "
  "Then prioritise by risk, verify on site where the desk can't, and log every change, so the clean-up is auditable too. "
  "Prioritising by risk means starting with statutory and safety-critical classes, in the buildings where failure would matter most: "
  "fire doors, emergency lighting, risers and alarm devices in residential blocks, before office furniture in a warehouse. "
  "And always run bulk loads with a dry run and a reconciliation report. Bulk tools amplify mistakes as efficiently as they fix them. "
  "A question we often hear: can't we just buy a new survey of everything and start again? "
  "You can, and sometimes it's right. But without a data standard, entry rules and owners, a fresh survey starts drifting the day it's loaded.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Fix in the Right Order", "w": 300, "end": "Prioritising by risk means", "nodes": [
       {"t": "1. Standard", "b": "Classes · fields · naming · scales", "s": "blue", "at": "agree the data standard"},
       {"t": "2. Hierarchy", "b": "Before the assets", "s": "blue", "at": "fix the hierarchy before the assets"},
       {"t": "3. Duplicates", "b": "By rule, with a cross-reference", "s": "blue", "at": "resolve duplicates by rule"},
       {"t": "4. Risk", "b": "Safety-critical classes first", "at": "prioritise by risk"},
       {"t": "5. Verify", "b": "On site, where the desk can't", "at": "verify on site"},
       {"t": "6. Log", "b": "An auditable clean-up", "s": "green", "at": "log every change"}]},
     {"kind": "code2", "heading": "Duplicates: By Hunch or By Rule", "start": "Third, resolve duplicates", "end": "Prioritising by risk means",
      "left": {"title": "By hunch", "rows": [
        {"t": "Pick one, delete the other", "b": "Its history is lost", "s": "red", "at": "Never simply delete it"}]},
      "right": {"title": "By rule", "rows": [
        {"t": "Survivor: most work order history", "s": "green", "at": "Keep the record with the most work order history"},
        {"t": "Re-point open work and PM records", "s": "green", "at": "re-point open work"},
        {"t": "Retire the other, with a cross-reference", "s": "green", "at": "retire the other with a cross-reference"}]}},
     C("Risk First, and Safe Bulk Loads", [
       ("Safety-critical classes first", "Fire doors · emergency lighting · risers · alarms in residential blocks", "starting with statutory and safety-critical classes", "red"),
       ("Dry run and reconciliation", "Bulk tools amplify mistakes", "always run bulk loads with a dry run", "amber")],
       start="Prioritising by risk means", end="A question we often hear"),
     Q("Can't we just buy a new survey of everything and start again?",
       answer=("Sometimes it's right", "Without a standard, entry rules and owners, it drifts from day one"), answer_at="You can, and sometimes it's right")]}},

 {"id": "07", "chapter": "Keep It Accurate, and Three Scenarios", "bar": "Keep it accurate", "narration":
  "A register cleaned once drifts back within a year or two. Keeping it accurate needs four things. A named owner. "
  "Rules at the point of entry, so bad data is stopped, not cleaned later. "
  "Changes triggered by work: when an engineer replaces a pump, the work order updates the register, not an email that gets lost. "
  "And a rhythm: the same desk checks monthly, and surveys on a rolling cycle. "
  "Three invented examples. After a merger, a housing association found eleven percent of its boilers twice. An agreed survivor rule resolved ninety-four percent automatically. "
  "A food manufacturer loaded a spreadsheet register with no classification, and couldn't say how many pressure systems it had; "
  "a controlled class list and a two-week survey answered it. "
  "And a schools trust fixed its location hierarchy first, and discovered seven percent of assets were recorded under the wrong school. "
  "And remember migrations. Moving from Maximo 7.6.1.2 to Maximo Application Suite 9.2, or between CAFM products, is the cheapest moment to measure and fix, "
  "because the data moves anyway. Run the same checks on the source and the target, and compare.",
  "visual": {"kind": "multi", "scenes": [
     C("Four Things That Keep It Accurate", [
       ("Ownership", "A named owner", "A named owner", "blue"),
       ("Rules at entry", "Bad data stopped, not cleaned later", "Rules at the point of entry", "blue"),
       ("Change triggered by work", "The work order updates the register", "Changes triggered by work", "blue"),
       ("A rhythm", "Monthly desk checks · rolling surveys", "And a rhythm", "green")],
       cols=2, end="Three invented examples"),
     C("Three Invented Examples", [
       ("A housing association", "11% of boilers twice · 94% resolved by a survivor rule", "a housing association found eleven percent", "blue"),
       ("A food manufacturer", "A controlled class list and a two-week survey", "A food manufacturer", "amber"),
       ("A schools trust", "Hierarchy first: 7% of assets under the wrong school", "a schools trust", "green")],
       start="Three invented examples", end="And remember migrations"),
     {"kind": "code2", "heading": "Migrations: the Cheapest Moment", "start": "And remember migrations",
      "left": {"title": "Source: Maximo 7.6.1.2", "rows": [
        {"t": "Run the desk checks", "s": "blue", "at": "Run the same checks on the source"}]},
      "right": {"title": "Target: Maximo Application Suite 9.2 or another CAFM product", "rows": [
        {"t": "Run the same checks, and compare", "s": "green", "at": "and compare"}]}}]}},

 {"id": "08", "chapter": "Bringing It Together", "bar": "Takeaways", "narration":
  "So: define accurate as six dimensions. Measure with desk checks and rotating surveys. Score safety-critical classes on their own. "
  "Fix the hierarchy first. And keep it accurate with owners, entry rules and a monthly rhythm. "
  "The voice in this video is AI-generated, every example is invented, and the queries are illustrative; always test on your own data first.",
  "visual": {"kind": "check", "heading": "Takeaways", "items": [
     {"t": "Six dimensions, not one number", "at": "define accurate as six dimensions"},
     {"t": "Desk checks and rotating surveys", "at": "Measure with desk checks"},
     {"t": "Score what matters separately", "at": "Score safety-critical classes on their own"},
     {"t": "Hierarchy first, then assets", "at": "Fix the hierarchy first"},
     {"t": "Owners, entry rules, a monthly rhythm", "at": "keep it accurate with owners"}]}},

 end_sec("BSAD", 4, "with the illustrative queries, the survey and scoring worked examples, a data standard and a checklist"),
]
