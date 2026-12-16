# IBM Maximo 7.6 to MRI Evolution Migration Guide, Episode 4: Architecture, ETL Options, Costs and Risks.
from series_cafm_extra import title_sec, end_sec
from series_evom import meta, cards

EP = meta(4, "A reference architecture for an IBM Maximo 7.6 to MRI Evolution migration, an open comparison of ETL tools and staging options, what to agree about SaaS hosting, the cost lines to plan for, and the main risks with their mitigations.")
EP["sections"] = [
 title_sec("EVOM", 4),
 {"id": "01", "chapter": "Reference Architecture", "bar": "Architecture", "narration":
  "Here is a reference architecture. Extract from a read-only clone of the IBM Maximo 7.6 database, never from production, using SQL views parameterised by scope. "
  "Land everything in a staging and reconciliation area, with the source snapshot, the mapping tables, the ledgers and the error log. "
  "Transform with the value mapping and the quality gates, then load into MRI Evolution through the vendor's documented import routes, environment by environment. "
  "Bring an export of the target back into the staging area for reconciliation, and move excluded history to the archive. "
  "The staging area is the heart of the design: it makes every step repeatable, and it keeps the evidence of every dry run in one place.",
  "visual": {"kind": "flow", "heading": "Reference Architecture", "nodes": [
     {"t": "Read-only clone", "b": "IBM Maximo 7.6", "s": "blue", "at": "a read-only clone"},
     {"t": "Staging and reconciliation", "b": "Snapshot, mappings, ledgers", "s": "navy", "at": "a staging and reconciliation area"},
     {"t": "Transform", "b": "Value mapping and gates", "at": "Transform with the value mapping"},
     {"t": "Load MRI Evolution", "b": "Documented import routes", "at": "load into MRI Evolution"},
     {"t": "Export back and archive", "b": "Reconcile; history to archive", "s": "green", "at": "Bring an export of the target back"}]}},
 {"id": "02", "chapter": "ETL Tooling Options", "bar": "ETL tools", "narration":
  "For ETL there is no single right tool. "
  "Plain SQL scripts and views cost nothing extra and are transparent, but you build the orchestration and logging yourself. "
  "SQL Server Integration Services is mature and well logged, but ageing. "
  "Azure Data Factory and Microsoft Fabric pipelines are managed and scalable, with consumption costs. "
  "Databricks handles very large volumes and can share a platform with the archive, but it is heavy for small loads. "
  "Pentaho is open source and flexible. "
  "And spreadsheet templates are familiar to CAFM teams, but error-prone at volume. "
  "A mixed approach is common: SQL for extraction and reconciliation, the vendor's loader for the import, and a pipeline tool to orchestrate.",
  "visual": cards("ETL Options", [
     ("SQL scripts and views", "Transparent; build your own logging", "Plain SQL scripts", "blue"),
     ("SSIS", "Mature, ageing", "SQL Server Integration Services"),
     ("Azure Data Factory or Fabric", "Managed; consumption cost", "Azure Data Factory"),
     ("Databricks", "Large volumes; shares the archive", "Databricks handles very large volumes"),
     ("Pentaho", "Open source, flexible", "Pentaho is open source"),
     ("Spreadsheet templates", "Familiar; error-prone at volume", "spreadsheet templates", "amber")], cols=3)},
 {"id": "03", "chapter": "Staging and Hosting", "bar": "Staging and hosting", "narration":
  "For staging, a dedicated SQL SERVER or Azure SQL database is isolated and cheap at small scale. A lakehouse unifies staging and the archive, but adds complexity for small programmes. "
  "Whichever you choose, it must receive snapshots or exports from every MRI Evolution environment. "
  "MRI Evolution is offered as browser-based software, including UK-hosted SaaS, where direct database access is usually limited. "
  "So agree early, ideally in the contract, how load files are submitted, whether read-only queries or scheduled exports are available for reconciliation, and what data extraction is provided at the end of the contract.",
  "visual": cards("Agree Early", [
     ("Staging database or lakehouse", "Isolated and simple, or unified", "a dedicated SQL SERVER or Azure SQL database", "blue"),
     ("Exports from every environment", "Needed for reconciliation", "receive snapshots or exports"),
     ("SaaS access", "Load route, exports, end of contract", "agree early, ideally in the contract", "green")])},
 {"id": "04", "chapter": "Costs", "bar": "Costs", "narration":
  "Plan for six cost lines. "
  "The IBM Maximo 7.6 licence during dual running, now that regular support for 7.6.1 has ended. "
  "The MRI Evolution subscription and its environments, because the number of test environments limits your dry runs. "
  "The migration team, often drawn from several organisations. "
  "The staging and archive platform. "
  "Data cleansing by the business, which is frequently under-estimated. "
  "And decommissioning: building and validating the archive, and re-pointing reports.",
  "visual": {"kind": "check", "heading": "Six Cost Lines", "items": [
     {"t": "Maximo licence during dual running", "at": "The IBM Maximo 7.6 licence during dual running"},
     {"t": "MRI Evolution subscription and environments", "at": "The MRI Evolution subscription"},
     {"t": "Migration team", "at": "The migration team"},
     {"t": "Staging and archive platform", "at": "The staging and archive platform"},
     {"t": "Data cleansing by the business", "at": "Data cleansing by the business"},
     {"t": "Decommissioning", "at": "And decommissioning"}]}},
 {"id": "05", "chapter": "Risks and Mitigations", "bar": "Risks", "narration":
  "And five risks to manage. "
  "Different teams own the source and the target, and hand-offs lose information: share one reconciliation area and one ledger. "
  "Target environments drift apart: check reference data parity before each load. "
  "Access to the target for checks is limited: contract for exports and reconcile from them. "
  "Scope grows in later phases: parameterise the extraction, with a ledger per phase. "
  "And extracts contain personal data: encrypt them, minimise personal fields, and set a retention period.",
  "visual": cards("Risks and Mitigations", [
     ("Split ownership", "One shared ledger", "Different teams own the source", "amber"),
     ("Environments drift", "Reference parity checks", "Target environments drift apart"),
     ("Limited target access", "Contract for exports", "Access to the target for checks is limited"),
     ("Growing scope", "A ledger per phase", "Scope grows in later phases"),
     ("Personal data in extracts", "Encrypt, minimise, retain briefly", "extracts contain personal data", "green")], cols=2)},
 end_sec("EVOM", 4),
]
