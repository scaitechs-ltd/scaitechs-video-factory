# IBM Maximo 7.6 to MRI Evolution Migration Guide, Episode 3: Object Mapping and Load Order.
from series_cafm_extra import title_sec, end_sec
from series_evom import meta, cards

EP = meta(3, "Two layers of mapping, how references between records are handled with the vendor's documented import tools, the seven-wave load order, and mapping notes for buildings, assets, planned maintenance, work and purchasing.")
EP["sections"] = [
 title_sec("EVOM", 3),
 {"id": "01", "chapter": "Two Layers of Mapping", "bar": "Two layers", "narration":
  "Keep two layers of mapping separate, in the documentation and in the code. "
  "Structural mapping says which IBM Maximo 7.6 table and field feeds which MRI Evolution entity and field. "
  "Value mapping translates statuses, classifications, crafts, priorities and units into MRI Evolution reference values. "
  "Hold the value mapping tables as controlled reference data, owned by the business and versioned, never buried inside scripts. "
  "And preserve the original Maximo code on every migrated record, so that each one can be traced back to its source.",
  "visual": cards("Keep the Layers Separate", [
     ("Structural mapping", "Table and field to entity and field", "Structural mapping says", "blue"),
     ("Value mapping", "Statuses, classes, crafts, priorities, units", "Value mapping translates"),
     ("Controlled reference data", "Owned, versioned, not in scripts", "controlled reference data"),
     ("Traceability", "The original Maximo code on every record", "preserve the original Maximo code", "green")], cols=2)},
 {"id": "02", "chapter": "References Between Records", "bar": "References", "narration":
  "In MRI Evolution, records point to each other. A task points to its building, location, asset, trade and customer, through identifiers that the target system manages itself, and that can differ from one environment to another. "
  "So agree early with your MRI Evolution provider how references will be resolved during each load, using the vendor's documented import tools, and test the approach in every environment. "
  "And never reuse prepared load files from one environment in another.",
  "visual": cards("References Need a Plan", [
     ("Identifiers managed by the target", "They can differ per environment", "identifiers that the target system manages itself", "amber"),
     ("Agree the approach early", "Vendor's documented import tools", "agree early with your MRI Evolution provider", "blue"),
     ("Never reuse load files", "Across environments", "never reuse prepared load files", "green")])},
 {"id": "03", "chapter": "Load Order", "bar": "Load order", "narration":
  "Load in seven waves. "
  "First, reference data: value lists, statuses, priorities, trades and asset types. "
  "Second, parties: customers, suppliers and engineers. "
  "Third, structure: buildings, then locations level by level. "
  "Fourth, assets, with their attributes and meters. "
  "Fifth, stores, with opening balances at the cut-off date. "
  "Sixth, planned maintenance: task templates and schedules. "
  "And last, open transactions: tasks, purchase orders and invoices. "
  "Check at the end of every wave. A missing reference found in wave three is cheap; found in wave seven, it is a re-load.",
  "visual": {"kind": "flow", "heading": "Seven Waves", "nodes": [
     {"t": "Reference", "s": "blue", "at": "First, reference data"},
     {"t": "Parties", "at": "Second, parties"},
     {"t": "Structure", "at": "Third, structure"},
     {"t": "Assets", "at": "Fourth, assets"},
     {"t": "Stores", "at": "Fifth, stores"},
     {"t": "Planned maintenance", "at": "Sixth, planned maintenance"},
     {"t": "Transactions", "s": "green", "at": "open transactions"}]}},
 {"id": "04", "chapter": "Mapping Notes per Object", "bar": "Per object", "narration":
  "A few notes per object. "
  "Buildings and locations: Maximo holds every location in one table with a hierarchy, while MRI Evolution separates buildings from the locations inside them. Decide which level becomes the building, then reshape the levels below. "
  "Assets: expect many classifications to map to one asset type, and some attributes with no target. Agree a rule for each attribute: map, merge, keep as a note, or archive only. "
  "Planned maintenance: carry last-done and next-due dates, or the target creates a wave of overdue work on day one. Test three months of schedule generation on a pilot first. "
  "Work orders: move open work with its status, priority, dates and references. "
  "And purchase orders: use the current revision, move outstanding quantities and values, and keep received and paid history in the archive.",
  "visual": cards("Mapping Notes", [
     ("Buildings and locations", "Choose the building level, reshape below", "Buildings and locations", "blue"),
     ("Assets", "Many-to-one types; a rule per attribute", "Assets: expect many classifications"),
     ("Planned maintenance", "Carry dates; pilot three months", "Planned maintenance: carry last-done", "amber"),
     ("Work and purchasing", "Open items; outstanding values only", "move open work", "green")], cols=2)},
 {"id": "05", "chapter": "Documentation Deliverables", "bar": "Deliverables", "narration":
  "Three documents keep the mapping under control: a mapping specification per object, versioned; the value mapping tables as controlled reference data; and a load runbook per wave, with pre-checks, load steps, post-checks and rollback.",
  "visual": {"kind": "check", "heading": "Deliverables", "items": [
     {"t": "Mapping specification per object", "at": "a mapping specification per object"},
     {"t": "Value mapping tables", "at": "the value mapping tables"},
     {"t": "Load runbook per wave", "at": "a load runbook per wave"}]}},
 end_sec("EVOM", 3),
]
