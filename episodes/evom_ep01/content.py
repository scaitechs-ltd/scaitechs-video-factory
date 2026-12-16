# IBM Maximo 7.6 to MRI Evolution Migration Guide, Episode 1: Series Overview. Narration = captions.
from series_cafm_extra import title_sec, end_sec
from series_evom import meta, cards

EP = meta(1, "Why moving from IBM Maximo 7.6 to MRI Evolution is a cross-platform migration rather than an upgrade, the typical object scope, the six principles that keep it under control, and what the seven-part guide covers.")
EP["sections"] = [
 title_sec("EVOM", 1),
 {"id": "01", "chapter": "Not an Upgrade", "bar": "Not an upgrade", "narration":
  "Moving from IBM Maximo 7.6 to MRI Evolution is a change of product, data model and vendor, and very often of organisation too. "
  "Unlike an upgrade, almost nothing moves by default. Every record has to be selected, transformed, mapped to a different structure, and loaded in the right order. "
  "And clients rarely want everything. Closed work orders, completed purchase orders, paid or cancelled invoices, and assets or locations that are no longer active usually stay behind. "
  "So most of the source data is deliberately not migrated, and the questions at the end of the programme are harder than in any upgrade: what moved, what was left behind and why, and where the rest now lives.",
  "visual": cards("Why This Is Not an Upgrade", [
     ("New product, new data model", "Nothing moves by default", "a change of product, data model and vendor", "blue"),
     ("Select, transform, map, load", "In the right order", "Every record has to be selected"),
     ("Most data stays behind", "Closed, completed, paid, inactive", "most of the source data is deliberately not migrated", "amber"),
     ("Harder end questions", "What moved, what stayed, where it lives", "what moved, what was left behind and why", "green")], cols=2)},
 {"id": "02", "chapter": "The Typical Scope", "bar": "Typical scope", "narration":
  "Here is the typical scope. Sites and building-level locations become buildings and properties, and building identity anchors nearly everything else. "
  "Lower locations, such as floors, rooms and zones, become locations within those buildings. "
  "Assets keep their identity, but classifications and attributes are usually the most debated mapping. "
  "Crafts and labour become trades and engineers, and they must exist before any task or planned maintenance loads. "
  "Preventive maintenance records and job plans become planned preventive maintenance schedules and task templates, with frequencies and last-done dates translated. "
  "And only open work, open purchase orders and open invoices normally move. History goes to the archive.",
  "visual": {"kind": "flow", "heading": "From IBM Maximo 7.6 to MRI Evolution", "nodes": [
     {"t": "Sites and locations", "b": "Buildings, then locations inside them", "s": "blue", "at": "Sites and building-level locations"},
     {"t": "Assets and classes", "b": "The most debated mapping", "at": "classifications and attributes"},
     {"t": "Crafts and labour", "b": "Trades and engineers, loaded early", "at": "Crafts and labour become trades"},
     {"t": "PMs and job plans", "b": "PPM schedules and task templates", "at": "Preventive maintenance records and job plans"},
     {"t": "Open transactions only", "b": "History goes to the archive", "s": "green", "at": "only open work"}]}},
 {"id": "03", "chapter": "Six Principles", "bar": "Six principles", "narration":
  "Six principles keep this kind of migration under control. "
  "One: no orphan records. Every record in scope ends migrated, excluded by a named rule, rejected with a reason, or archived. "
  "Two: business rules first. Every exclusion is a business decision with an owner, translated into a technical rule, never the reverse. "
  "Three: keep traceability. Preserve the original Maximo code on every migrated record. "
  "Four: load in dependency order. Reference data, then structure, then assets, then planned maintenance, then transactions. "
  "Five: reconcile in both directions. Did everything arrive, and did anything appear that should not? "
  "And six: archive before decommissioning. The old system is switched off only once the archive is proven complete.",
  "visual": {"kind": "check", "heading": "Six Principles", "items": [
     {"t": "No orphan records", "at": "no orphan records"},
     {"t": "Business rules first", "at": "business rules first"},
     {"t": "Keep traceability to the Maximo code", "at": "keep traceability"},
     {"t": "Load in dependency order", "at": "load in dependency order"},
     {"t": "Reconcile in both directions", "at": "reconcile in both directions"},
     {"t": "Archive before decommissioning", "at": "archive before decommissioning"}]}},
 {"id": "04", "chapter": "Plan for Thin Public Information", "bar": "Plan discovery", "narration":
  "One practical warning. MRI publishes limited technical detail about the internal data model and load tooling of MRI Evolution, and most of the know-how sits with practitioners. "
  "So plan discovery time on the target. Get the data dictionary and the loader templates for your exact MRI Evolution version early, and test your assumptions with a small pilot load before you design the full mapping.",
  "visual": cards("Plan Discovery on the Target", [
     ("Limited public detail", "Data model and load tooling", "MRI publishes limited technical detail", "amber"),
     ("Get the data dictionary early", "For your exact version", "Get the data dictionary", "blue"),
     ("Pilot load first", "Test assumptions before full mapping", "a small pilot load", "green")])},
 {"id": "05", "chapter": "The Series at a Glance", "bar": "The series", "narration":
  "The guide has six more parts. "
  "Part one covers scope, business criteria and the exclusion register. "
  "Part two, object mapping and load order. "
  "Part three, architecture, ETL options, costs and risks. "
  "Part four, the reconciliation framework, with checks and SQL patterns. "
  "Part five, the issues and pitfalls that recur, with fixes. "
  "And part six, archiving the data left behind and retiring IBM Maximo 7.6. "
  "Every episode follows an article on our website, built only from public sources and general practice. No client or organisation is named.",
  "visual": cards("Six More Parts", [
     ("1. Scope and exclusions", "", "Part one covers scope"),
     ("2. Mapping and load order", "", "Part two, object mapping"),
     ("3. Architecture and costs", "", "Part three, architecture"),
     ("4. Reconciliation", "", "Part four, the reconciliation framework"),
     ("5. Pitfalls and lessons", "", "Part five, the issues and pitfalls"),
     ("6. Archiving and retiring", "", "And part six, archiving", "green")], cols=3)},
 end_sec("EVOM", 1),
]
