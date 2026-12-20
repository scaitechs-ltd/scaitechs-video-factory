# IBM Maximo 7.6.1.2 to MRI Evolution Migration Guide, Episode 4: Architecture, ETL Options, Costs and Risks. Narration = captions.
# Source: EVOM Episode 4 article v3.0 and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Synthetic examples only; no prices.
import series_cafm_extra as cx
from series_cafm_extra import title_sec, end_sec
from series_evom import meta, cards

cx.SERIES["EVOM"]["label"] = "IBM Maximo 7.6.1.2 to MRI Evolution Migration Guide"
cx.TITLES["EVOM"][7] = "Archiving the Data Left Behind and Retiring IBM Maximo 7.6.1.2"


def q(text, anchor):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor)


EP = meta(4, "The machinery of an IBM Maximo 7.6.1.2 to MRI Evolution migration: a reference architecture with a staging and reconciliation area, run identifiers "
             "and repeatable steps, ETL tooling options, load routes and reading the target back, staging and hosting choices, cost lines and their drivers "
             "(no prices), the risk register and personal data.")
EP.update({"name": "EVOM_Ep04_v2.0", "narration": "EVOM_Ep04_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
           "source": "EVOM Episode 4 article v3.0 'Architecture, ETL Options, Costs and Risks' and long-video script v2.0 (scaitechs.com, Insights)"})
EP["sections"] = [
 title_sec("EVOM", 4),
 {"id": "01", "chapter": "The Staging Area at the Heart", "bar": "Staging at the heart", "narration":
  "We've covered what moves and where it lands. Today: the machinery. What you build, which tools to use, what it costs, and what's most likely to go wrong. "
  "Here's the reference architecture. Extract from a read-only copy of the Maximo database, never from production. Land the in-scope tables as a snapshot. "
  "Apply the value maps, the building rule and the selection rules in a staging area. "
  "Generate load-ready files for each MRI Evolution environment, and load them through the vendor's documented import routes. "
  "Then bring an export of the target back into staging, and reconcile. Excluded and historical data goes to the archive. "
  "Refresh the read-only copy for every dry run, and label it, so each run knows exactly which snapshot it used. "
  "The staging and reconciliation area is the heart of the design. It sits between the two products and belongs to neither. "
  "It makes every step repeatable, and it keeps the evidence of every dry run in one place. "
  "A question we often hear: why not just extract straight from Maximo and load straight into the target? "
  "Because then the evidence lives nowhere. When two teams disagree about a number, the staging area is the referee. Without it, it's one spreadsheet against another.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Reference Architecture", "end": "A question we often hear",
      "band": {"t": "Excluded and historical data → Archive", "at": "Excluded and historical data goes to the archive"}, "nodes": [
       {"t": "Read-only Maximo copy", "b": "Never production; labelled per dry run", "s": "blue", "at": "Extract from a read-only copy"},
       {"t": "Landing", "b": "In-scope tables as a snapshot", "at": "Land the in-scope tables"},
       {"t": "Staging and reconciliation", "b": "Ledgers · register · error log · evidence", "s": "green", "at": "in a staging area"},
       {"t": "Load-ready files", "b": "Per MRI Evolution environment", "at": "Generate load-ready files"},
       {"t": "Target read-back", "b": "Export back into staging, reconcile", "at": "bring an export of the target back"}]},
     q("Why not extract straight from Maximo and load straight into the target?", "A question we often hear")]}},
 {"id": "02", "chapter": "Run IDs and Repeatable Steps", "bar": "Run IDs", "narration":
  "Give every run an identifier, and put it on every row, every file and every log entry. Then log each step: rows in, rows out, rows rejected, start and finish. "
  "Make every step idempotent: running it twice must give the same result as running it once. "
  "In practice, delete and insert by run identifier, use a cut-off parameter instead of the current date, and name every load file with its run and environment. "
  "And never hand-edit a load file. If it needs fixing, fix the rule and generate it again.",
  "visual": {"kind": "window", "title": "Run log and step log (synthetic)", "rows": [
     {"t": "Run identifier on everything", "b": "Every row, file and log entry", "s": "blue", "at": "Give every run an identifier"},
     {"t": "Step log", "b": "Rows in · rows out · rows rejected · start and finish", "at": "log each step"},
     {"t": "Idempotent steps", "b": "Delete and insert by run ID; cut-off parameter, not the current date", "s": "green", "at": "Make every step idempotent"},
     {"t": "Never hand-edit a load file", "b": "Fix the rule and generate it again", "s": "amber", "at": "never hand-edit a load file"}]}},
 {"id": "03", "chapter": "ETL Tooling Options", "bar": "ETL options", "narration":
  "There's no single right ETL tool. Plain SQL scripts and views cost nothing extra and are transparent, but you build the orchestration and logging yourself. "
  "SSIS is mature and well logged, but ageing and tied to Windows. Azure Data Factory and Microsoft Fabric pipelines are managed and scalable, with consumption costs. "
  "Databricks handles very large volumes and can share a platform with the archive, but it's heavy for small loads. Pentaho is open source and flexible. "
  "And spreadsheet templates are familiar to CAFM teams, but error-prone at volume. "
  "Score the options against weighted criteria, not habit. In this synthetic example, with Azure staging and a strong SQL team, "
  "plain SQL wins for extraction, rules and reconciliation, and a pipeline tool comes second for orchestration. "
  "In a synthetic botanic garden trust, every object started on spreadsheet templates. By the second dry run, nobody could say which version had been loaded. "
  "They moved to generated files from a small staging database, and kept spreadsheets for what they're good at: business review of value maps. "
  "Most programmes end with a mixed approach: SQL for extraction, rules and reconciliation; the vendor's documented route for the import itself; "
  "and a pipeline tool to orchestrate, schedule and alert. Choose the tool after you've proved the load route, not before.",
  "visual": {"kind": "multi", "scenes": [
     cards("ETL Tooling Options", [
       ("SQL scripts and views", "Transparent, no extra cost; build your own orchestration", "Plain SQL scripts and views", "green"),
       ("SSIS", "Mature, well logged; ageing, Windows-bound", "SSIS is mature"),
       ("Data Factory and Fabric", "Managed, scalable; consumption costs", "Azure Data Factory"),
       ("Databricks", "Very large volumes; heavy for small loads", "Databricks handles"),
       ("Pentaho", "Open source and flexible", "Pentaho is open source"),
       ("Spreadsheet templates", "Familiar; error-prone at volume", "spreadsheet templates are familiar", "amber")],
       cols=3, end="Score the options"),
     cards("Choose by Weighted Criteria", [
       ("Weighted scoring (synthetic)", "Re-score with your own weights", "Score the options", "blue"),
       ("Synthetic: a botanic garden trust", "Nobody knew which spreadsheet version was loaded", "a synthetic botanic garden trust", "red"),
       ("A mixed approach", "SQL for rules · vendor route to import · pipeline to orchestrate", "a mixed approach", "green")],
       start="Score the options")]}},
 {"id": "04", "chapter": "Load Routes and Reading the Target Back", "bar": "Load and read back", "narration":
  "How do you actually load MRI Evolution? The public government listing states import as CSV and XML, and web services with documentation, but no API sandbox. "
  "Everything else, which entities each template covers, how errors come back, how big a batch can be, you confirm for your release with your vendor or provider. "
  "And here's the question that decides whether reconciliation works at all: how will you read the target back? "
  "In a hosted service, direct database access is usually limited. Agree scheduled exports, read-only views or reports, before the build starts. "
  "A question we often hear: and if the contract's already signed without that? "
  "Then negotiate it as a change, and reconcile from grid exports in the meantime. It's slower, but it's evidence. Just don't plan around access you haven't been given. "
  "A synthetic conference centre group signed its hosted service without read-back exports. For months, reconciliation depended on people exporting grids by hand. "
  "At renewal, scheduled exports and the end-of-contract extraction format went into the contract. "
  "Settle both before you sign: your reconciliation now, and your own exit later.",
  "visual": {"kind": "multi", "scenes": [
     cards("Load Routes", [
       ("Publicly stated", "CSV and XML import · web services, no API sandbox · grid exports · end-of-contract export", "The public government listing states", "blue"),
       ("Confirm for your release", "Templates per entity · error output · batch sizes", "you confirm for your release", "amber"),
       ("How will you read the target back?", "Scheduled exports, read-only views or reports", "how will you read the target back", "green")],
       end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("And if the contract's already signed without that?", "", "A question we often hear", "amber"),
       ("Synthetic: a conference centre group", "Months of manual grid exports", "A synthetic conference centre group", "red"),
       ("Settle both before you sign", "Reconciliation now, exit later", "Settle both before you sign", "green")],
       cols=1, start="A question we often hear")]}},
 {"id": "05", "chapter": "Staging and Hosting Choices", "bar": "Staging choices", "narration":
  "For staging, a dedicated SQL SERVER or Azure SQL database is the default: isolated, familiar, and cheap at migration scale. "
  "A lakehouse unifies staging and the archive, but adds moving parts. And never stage inside the Maximo database you're about to switch off. "
  "A synthetic marina group chose a lakehouse because the migration \"might grow\". Set-up took longer than the build. "
  "They moved staging to a plain database, and kept the lakehouse for the archive, where it really paid off.",
  "visual": {"kind": "cards", "heading": "Where to Stage", "cols": 2, "items": [
     {"t": "Dedicated SQL SERVER or Azure SQL", "b": "The default: isolated, familiar, cheap at this scale", "s": "green", "at": "a dedicated SQL SERVER"},
     {"t": "Lakehouse", "b": "Best when the archive is a lakehouse too", "s": "blue", "at": "A lakehouse unifies"},
     {"t": "Inside the source database", "b": "Never", "s": "red", "at": "never stage inside the Maximo database"},
     {"t": "Synthetic: a marina group", "b": "Set-up took longer than the build", "s": "amber", "at": "A synthetic marina group"}]}},
 {"id": "06", "chapter": "Costs and Their Drivers", "bar": "Cost drivers", "narration":
  "No prices here: they depend on contracts and change over time. What matters is the drivers. "
  "The Maximo licence during dual running: regular support for Maximo 7.6.1 ended on the thirtieth of September 2025, and staying means sustained support or an extension. "
  "The target subscription, where the number of test environments limits your dry runs. The migration team. The staging and archive platform. "
  "And the two lines most often missing: data cleansing by the business, and decommissioning. "
  "Estimate from drivers, not from database size. Objects in scope, rules, value maps, dry runs, cutover and the archive. "
  "This synthetic table shows the method. Your multipliers will differ, but the structure won't. "
  "And watch the length of dual running. Every month that both systems stay live adds licence cost, support effort and a second set of data to keep in step. "
  "A short, well-rehearsed cutover, followed by a proven archive, is usually the cheapest route. "
  "A question we often hear: why does configuration get its own line? Isn't it part of the migration? "
  "It's design, not migration. Workflows, service levels and reports are rebuilt in the new product. "
  "Count them as migration, and the plan slips the moment anyone redesigns a workflow.",
  "visual": {"kind": "multi", "scenes": [
     cards("Cost Lines (No Prices)", [
       ("Maximo licence and support", "During dual running", "The Maximo licence during dual running", "blue"),
       ("MRI Evolution subscription", "Test environments limit dry runs", "The target subscription"),
       ("Migration team · platform", "Staging and archive", "The migration team"),
       ("Data cleansing by the business", "Often missing", "data cleansing by the business", "amber"),
       ("Decommissioning", "Often missing", "and decommissioning", "amber"),
       ("Estimate from drivers", "Objects · rules · value maps · dry runs · cutover · archive", "Estimate from drivers", "green")],
       cols=3, end="A question we often hear"),
     q("Why does configuration get its own line? Isn't it part of the migration?", "A question we often hear")]}},
 {"id": "07", "chapter": "Risks and Mitigations", "bar": "Risks", "narration":
  "Most risks here are about people and access, not technology. Different teams own the source and the target, and hand-offs lose information: "
  "share one staging area, one ledger and one defect log. Target environments drift apart: check reference parity before every load. "
  "Access to the target is limited: contract for exports, and reconcile from them. Scope grows in later phases: parameterise the extraction, with a ledger per phase. "
  "And the business cleanses late: run the quality gates from the very first dry run, with a weekly error trend. "
  "The parity check is one query. Export the value lists from each environment, join them, and list any code that exists in one but not the other. "
  "In a synthetic cinema chain, loads passed in test and failed in user acceptance testing. Three priority values and an asset type had been configured in test only. "
  "The parity check became a mandatory step before every load. "
  "A question we often hear: which risk would you watch first? "
  "The cutover window. Time every dry run. If the third rehearsal doesn't fit the window, the real one won't either.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Risk register (synthetic)", "end": "A question we often hear", "rows": [
       {"t": "Hand-offs between teams", "b": "One staging area, one ledger, one defect log", "at": "hand-offs lose information"},
       {"t": "Environments drift apart", "b": "Reference parity check before every load", "s": "amber", "at": "Target environments drift apart"},
       {"t": "Limited target access", "b": "Contract for exports; reconcile from them", "at": "Access to the target is limited"},
       {"t": "Scope grows · late cleansing", "b": "Parameterised extraction · gates from dry run one", "at": "Scope grows in later phases"},
       {"t": "Synthetic: a cinema chain", "b": "Passed in test, failed in user acceptance testing", "s": "red", "at": "a synthetic cinema chain"}],
      "side": [{"t": "Parity check", "b": "One query: codes in one environment but not the other", "s": "green", "at": "The parity check is one query"}]},
     q("Which risk would you watch first?", "A question we often hear")]}},
 {"id": "08", "chapter": "Personal Data", "bar": "Personal data", "narration":
  "Extracts contain personal data: names, contact details, sometimes notes. Extract only the fields the target needs. Encrypt at rest and in transit. "
  "Use named accounts, never shared logins. Set a written retention period for extracts, load files and evidence. "
  "And use synthetic or masked data in development wherever you can. "
  "A question we often hear: does the archive need the same controls? "
  "Yes, and for longer. The archive keeps personal data for years, so agree its retention rules and access with your data protection lead before the first record lands in it.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Personal Data Controls", "end": "A question we often hear", "items": [
       {"t": "Minimise: only the fields the target needs", "at": "Extract only the fields"},
       {"t": "Encrypt at rest and in transit", "at": "Encrypt at rest"},
       {"t": "Named accounts, never shared logins", "at": "Use named accounts"},
       {"t": "Written retention period", "at": "a written retention period"},
       {"t": "Synthetic or masked test data", "at": "use synthetic or masked data"}]},
     q("Does the archive need the same controls?", "A question we often hear")]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Let's bring it together. Three ideas to take away. "
  "Put a staging and reconciliation area at the heart, with a run identifier on everything. Agree how you'll load and read the target back before you build. "
  "And estimate costs by drivers, including cleansing and decommissioning. "
  "The voice in this video is synthetic, and every example, score and estimate is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Staging at the heart", "at": "Put a staging and reconciliation area at the heart"},
     {"t": "Agree read-back first", "at": "Agree how you'll load and read the target back"},
     {"t": "Cost by drivers", "at": "estimate costs by drivers"}]}},
 end_sec("EVOM", 4, "with the tool comparison, the cost drivers and the risk register"),
]
