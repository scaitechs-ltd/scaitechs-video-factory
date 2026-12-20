# Building Safety and Asset Data, Episode 6: Worked Example: Golden Thread Data for Twelve High-Rise Blocks. Narration = captions.
# Source: BSAD Episode 6 article v2.0 and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Synthetic scenario only.
from series_cafm_extra import ep_meta, title_sec, end_sec


def q(text, anchor, extra=None):
    items = [{"t": "A question we often hear", "b": text, "s": "amber", "at": anchor}] + (extra or [])
    return {"kind": "cards", "heading": "A Question We Often Hear", "cols": 1 if not extra else len(items), "start": anchor, "items": items}


EP = ep_meta("BSAD", 6, "BSAD Episode 6 article v2.0 'Worked Example: Golden Thread Data for Twelve High-Rise Blocks' and long-video script v2.0 (scaitechs.com, Insights)",
             version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["summary"] = ("A synthetic worked example: a housing association with twelve high-rise blocks in Maximo 7.6.1.2 on ORACLE makes its fire door and "
                 "safety-critical maintenance records evidence-ready in sixteen weeks with standard features, ahead of an upgrade to Maximo Application Suite 9.2 on DB2.")
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-high-rise-golden-thread"
EP["tags"] = "#GoldenThread #BuildingSafety #Maximo #MaximoApplicationSuite #AssetData #FacilitiesManagement #WorkedExample"
EP["sections"] = [
 title_sec("BSAD", 6),

 {"id": "01", "chapter": "A Four-Day Question", "bar": "A four-day question", "narration":
  "Today's example is synthetic, built for teaching. It doesn't describe any real organisation, building or person. But the problem will feel familiar. "
  "A housing association manages around nine thousand homes, including twelve blocks of eight to sixteen storeys. "
  "Maintenance runs in Maximo 7.6.1.2 on ORACLE, with an upgrade to Maximo Application Suite 9.2 on DB2 planned next year. "
  "Certificates sit in a separate library, filed by contractor and date. "
  "A trial request asked for the full maintenance history of the fire doors on floor nine of block four. It took three people four days, and there were still gaps. "
  "A question we often hear: so they bought a golden thread platform? "
  "No budget this year. Standard product features only, changes that must survive the upgrade, and no major process change for the contractor mid-contract. "
  "Those constraints shape everything that follows.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "The situation (synthetic)", "end": "A question we often hear", "items": [
       {"t": "Synthetic scenario", "b": "No real organisation, building or person", "s": "amber", "at": "Today's example is synthetic"},
       {"t": "12 high-rise blocks", "b": "8 to 16 storeys · about 9,000 homes", "s": "navy", "at": "twelve blocks of eight to sixteen storeys"},
       {"t": "Maximo 7.6.1.2 on ORACLE", "b": "Upgrade to Maximo Application Suite 9.2 on DB2 planned", "s": "blue", "at": "Maintenance runs in Maximo 7.6.1.2"},
       {"t": "Floor 9, block 4", "b": "3 people · 4 days · still gaps", "s": "red", "at": "It took three people four days"}], "cols": 2},
     q("So they bought a golden thread platform?", "A question we often hear",
       [{"t": "Constraints", "b": "No budget · standard features · survive the upgrade · no mid-contract change", "s": "navy", "at": "No budget this year"}])]}},

 {"id": "02", "chapter": "The Legal Backdrop", "bar": "Legal backdrop", "narration":
  "Briefly, the legal backdrop in England. In occupation, a building with at least two residential units is a higher-risk building if it's at least eighteen metres tall or has at least seven storeys. "
  "Government guidance says golden thread information must be digital, secure, available when needed, usable, and a single source of truth, with version control. "
  "Separately, in residential buildings with storeys over eleven metres, the fire safety regulations require quarterly checks of fire doors in the common parts, "
  "and annual checks of flat entrance doors on a best-endeavour basis, with evidence of attempts when there's no access. "
  "The Building Safety Regulator has been a standalone body since January twenty twenty-six. Check current guidance when you plan your own work. "
  "And remember, the maintenance system isn't the whole golden thread. It's where most of the maintenance evidence lives.",
  "visual": {"kind": "cards", "heading": "The legal backdrop in England", "cols": 2, "note": "Summary only, not legal advice. Check current guidance.", "items": [
     {"t": "Higher-risk building in occupation", "b": "2+ residential units and 18 m+ or 7+ storeys", "s": "navy", "at": "In occupation, a building"},
     {"t": "Golden thread", "b": "Digital · secure · available · usable · single source of truth", "s": "blue", "at": "golden thread information must be digital"},
     {"t": "Fire doors, storeys over 11 m", "b": "Communal: quarterly · flat entrance: annually, best endeavour", "s": "amber", "at": "quarterly checks of fire doors"},
     {"t": "Building Safety Regulator", "b": "Standalone body since 27 January 2026", "s": "green", "at": "The Building Safety Regulator"}]}},

 {"id": "03", "chapter": "Scope and Profiling", "bar": "Scope and profiling", "narration":
  "Step one is governance, not data. The compliance lead confirms the twelve blocks, the accountable persons, and nine safety-critical classes, each with its mandatory fields. "
  "Safety-critical is a governance decision. Get it signed early. Without that list, every later conversation about completeness turns into an argument about scope. "
  "Then the team works out how many fire doors should exist. For block four: a hundred and twelve flat entrance doors, six communal doors on each of fourteen floors, and nine at ground and roof level. "
  "Two hundred and five expected. Maximo held a hundred and thirty-one. "
  "Read-only queries then profile the standard objects. Only nine of twelve blocks have a complete floor-level hierarchy. "
  "One thousand and sixty-four fire doors against sixteen hundred and ten expected, with seventy-one records standing for whole sets of doors. "
  "Thirty-eight safety-critical assets with no location. Twenty-three per cent of inspections closed without a result. "
  "A hundred and forty-six failures with no linked remedial job. And no audit on the completion fields. "
  "A question we often hear: where do you even start with a list like that? "
  "With the hierarchy. Everything else hangs off locations, so fixing anything else first means doing it twice.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Nine safety-critical classes, signed early", "cols": 3, "end": "Then the team works out", "items": [
       {"t": "Flat entrance fire doors", "at": "nine safety-critical classes"},
       {"t": "Communal fire doors"}, {"t": "Fire and smoke dampers"},
       {"t": "Fire alarm"}, {"t": "Dry risers"}, {"t": "Smoke ventilation"},
       {"t": "Emergency lighting"}, {"t": "Lifts"},
       {"t": "Sprinklers", "b": "Each with its mandatory fields", "s": "green", "at": "Get it signed early"}]},
     {"kind": "flow", "heading": "Block 4: how many fire doors should exist?", "start": "Then the team works out", "end": "Read-only queries", "nodes": [
       {"t": "112", "b": "Flat entrance doors", "at": "a hundred and twelve flat entrance doors"},
       {"t": "6 × 14 = 84", "b": "Communal doors", "at": "six communal doors"},
       {"t": "9", "b": "Ground and roof", "at": "nine at ground and roof level"},
       {"t": "205 expected", "s": "blue", "at": "Two hundred and five expected"},
       {"t": "131 in Maximo", "b": "Gap 74 (36%)", "s": "red", "at": "Maximo held a hundred and thirty-one"}]},
     {"kind": "window", "title": "Profile results, read-only queries (synthetic)", "start": "Read-only queries", "end": "A question we often hear", "rows": [
       {"t": "Complete floor-level hierarchy", "b": "9 of 12 blocks", "s": "amber", "at": "Only nine of twelve blocks"},
       {"t": "Fire doors recorded", "b": "1,064 of 1,610 expected · 71 grouped records", "s": "red", "at": "One thousand and sixty-four fire doors"},
       {"t": "Safety-critical assets without location", "b": "38", "s": "red", "at": "Thirty-eight safety-critical assets"},
       {"t": "Inspections closed without a result", "b": "23%", "s": "amber", "at": "Twenty-three per cent of inspections"},
       {"t": "Failures without a linked remedial job", "b": "146", "s": "amber", "at": "A hundred and forty-six failures"}],
      "side": [{"t": "eAudit off", "b": "No audit on completion fields", "s": "red", "at": "no audit on the completion fields"}]},
     q("Where do you even start with a list like that?", "A question we often hear",
       [{"t": "With the hierarchy", "b": "Everything else hangs off locations", "s": "green", "at": "With the hierarchy"}])]}},

 {"id": "04", "chapter": "Hierarchy First", "bar": "Hierarchy first", "narration":
  "Missing floors are added to the three incomplete blocks, using one naming rule everywhere: block four, level nine, flat nine-oh-three. "
  "Duplicate locations are retired, not deleted, with a cross-reference to the survivor. "
  "Maximo's ancestor tables, LOCANCESTOR and ASSETANCESTOR, make everything under this block a simple join. "
  "That matters here, because the upgrade will change the database from ORACLE to DB2, and the reports need to keep working. "
  "A question we often hear: doesn't restructuring locations break the history already recorded against them? "
  "Not if you add and retire rather than rename and delete. Old work orders keep pointing at the location they were raised against, "
  "and the cross-reference tells you where that location lives now.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "One naming rule, one join", "end": "A question we often hear",
      "left": {"title": "Location naming rule", "rows": [
        {"t": "B04", "b": "Block 4", "at": "one naming rule everywhere"},
        {"t": "B04-L09", "b": "Level 9", "at": "level nine"},
        {"t": "B04-L09-F0903", "b": "Flat 903", "s": "blue", "at": "flat nine-oh-three"},
        {"t": "Duplicates retired, not deleted", "b": "Cross-reference to the survivor", "s": "amber", "at": "retired, not deleted"}]},
      "right": {"title": "Everything under this block (works on ORACLE and DB2)", "rows": [
        {"t": "JOIN LOCANCESTOR a ON a.location = l.location", "at": "LOCANCESTOR and ASSETANCESTOR"},
        {"t": "WHERE a.ancestor = 'B04'", "b": "Same SQL before and after the upgrade", "s": "green", "at": "from ORACLE to DB2"}]}},
     q("Doesn't restructuring locations break the history recorded against them?", "A question we often hear",
       [{"t": "Add and retire", "b": "Old work orders keep their location; the cross-reference points to the new one", "s": "green", "at": "add and retire rather than rename"}])]}},

 {"id": "05", "chapter": "Splitting Grouped Doors", "bar": "Grouped doors", "narration":
  "Grouped assets hide evidence. If one record covers sixteen doors, you can't say which door failed. "
  "So each grouped record is split into one asset per physical door, tagged on site. But the old work orders stay where they are, on the retired group record. "
  "Each new door carries a reference back to it. "
  "The history report then shows both. For the door on floor nine: three work orders on the new asset, plus forty-eight recorded at group level, clearly labelled. "
  "Nothing is lost, and the limitation of the old evidence is visible rather than hidden. "
  "A question we often hear: why not just move the old work orders onto the new door records? "
  "Because that rewrites the past. Those inspections were recorded against a group. Moving them would claim a precision the evidence never had. "
  "Duplicates follow a survivor rule: keep the record with the most work history. Orphans are located from fire risk assessments and drawings, or flagged for verification. Never deleted. "
  "A record that says not found is evidence too: it tells you where to look next.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Splitting a grouped record (synthetic)", "end": "A question we often hear", "nodes": [
       {"t": "FD-B04-STAIR-A", "b": "16 doors · 48 historical work orders", "s": "red", "at": "one record covers sixteen doors"},
       {"t": "FD-B04-L01-SA … L16-SA", "b": "One asset per door, tagged on site", "s": "blue", "at": "split into one asset per physical door"},
       {"t": "Group record retired", "b": "History kept, referenced from each door", "s": "amber", "at": "on the retired group record"},
       {"t": "Floor 9 history", "b": "3 on the door + 48 at group level, labelled", "s": "green", "at": "three work orders on the new asset"}]},
     q("Why not move the old work orders onto the new door records?", "A question we often hear",
       [{"t": "That rewrites the past", "b": "A precision the evidence never had", "s": "red", "at": "that rewrites the past"}]),
     {"kind": "cards", "heading": "Duplicates and orphans", "start": "Duplicates follow a survivor rule", "items": [
       {"t": "Survivor rule", "b": "Most work history → valid location → oldest record", "s": "blue", "at": "Duplicates follow a survivor rule"},
       {"t": "Orphans", "b": "Locate from fire risk assessments and drawings, or flag", "s": "amber", "at": "Orphans are located"},
       {"t": "Not found is evidence", "b": "It tells you where to look next", "s": "green", "at": "A record that says not found"}]}]}},

 {"id": "06", "chapter": "Evidence and Audit", "bar": "Evidence and audit", "narration":
  "Next, evidence capture, with standard configuration. On statutory inspection work orders, a result is required on completion, chosen from a short list: pass, fail, or no access. "
  "A failure raises a follow-up work order, so the fix is linked to the finding. For flat entrance doors, access attempts are recorded, giving evidence of best-endeavour steps. "
  "Certificates are tagged with the asset or location reference, and attached where people look for them. Confirm the exact configuration options for your release. "
  "Then eAudit. IBM's own example enables audit on an object in Database Configuration, then on chosen attributes, and an audit record is written when a user saves. "
  "The team audits only the fields that matter: status, location, completion date and result. "
  "A question we often hear: why not audit everything, to be safe? "
  "Audit tables grow fast and saves slow down. Audit what someone will ask about. And switch it on now, because audit history can't be created after the event. "
  "Mandatory fields work only when operatives understand why. A pilot on one block found a missing list value and a badly placed field on the mobile screen. Both were fixed before roll-out. "
  "The contractor's existing performance measures stayed unchanged mid-contract. The new measures were reported alongside, for information, and the contractor received the same block report as the landlord. "
  "Disputes about missing inspections dropped, because both sides were finally looking at the same data.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "An inspection record, before and after (synthetic)", "end": "Then eAudit",
      "left": {"title": "Before", "rows": [
        {"t": "Asset: grouped record", "s": "red"},
        {"t": "Result: blank", "b": "'ok mostly' in the long description", "s": "red"},
        {"t": "No follow-up", "s": "red"}]},
      "right": {"title": "After", "rows": [
        {"t": "Result required: Pass · Fail · No access", "s": "green", "at": "a result is required on completion"},
        {"t": "Fail raises a follow-up work order", "b": "Closer not closing fully: fixed in 6 days", "s": "green", "at": "A failure raises a follow-up"},
        {"t": "Access attempts recorded", "b": "Flat entrance doors", "s": "blue", "at": "access attempts are recorded"},
        {"t": "Certificate tagged and attached", "s": "blue", "at": "Certificates are tagged"}]}},
     {"kind": "window", "title": "Database Configuration: eAudit (generic mock-up)", "start": "Then eAudit", "end": "A question we often hear", "rows": [
       {"t": "1. Enable eAudit on the object", "s": "blue", "at": "enables audit on an object"},
       {"t": "2. Enable it on chosen attributes", "b": "Status · location · completion date · result", "s": "green", "at": "the fields that matter"},
       {"t": "3. An audit record is written on save", "at": "an audit record is written"}],
      "side": [{"t": "Confirm for your release", "b": "Procedure per IBM documentation", "s": "amber", "at": "IBM's own example"}]},
     q("Why not audit everything, to be safe?", "A question we often hear",
       [{"t": "Audit what someone will ask about", "b": "History can't be created after the event", "s": "green", "at": "Audit what someone will ask about"}]),
     {"kind": "cards", "heading": "Bringing the contractor along", "start": "Mandatory fields work only", "items": [
       {"t": "Pilot on one block", "b": "Missing list value and a badly placed field fixed", "s": "blue", "at": "A pilot on one block"},
       {"t": "Existing measures unchanged", "b": "New measures for information", "s": "amber", "at": "existing performance measures stayed unchanged"},
       {"t": "The same block report", "b": "Fewer disputes: same data on both sides", "s": "green", "at": "the same block report"}]}]}},

 {"id": "07", "chapter": "Reporting and the Upgrade", "bar": "Reporting and upgrade", "narration":
  "A Microsoft Power BI report shows each block's completeness, statutory tasks due versus done, unlinked failures and overdue remedials. "
  "Show two completeness figures: recorded and verified. In this example, ninety-eight per cent recorded, ninety-six point one verified. One figure alone overstates progress. "
  "The four-day request becomes a standard output: the one-floor pack. A cover sheet with the data quality measures, the asset list, inspection history including group-level records, "
  "the remedial trail for every failure, flat entrance door checks and access attempts, linked certificates, and an audit extract. "
  "Each part is a filtered report on the same data, so most of the hour goes on reviewing, not searching. "
  "If a section comes back empty or surprising, you've found a data problem before anyone outside asks. "
  "Finally, everything is written into the upgrade requirements for Maximo Application Suite 9.2: the naming rule, the classes, the lists, the follow-up rule, the audit settings and the reports. "
  "And because the database changes from ORACLE to DB2, any stored SQL behind these measures is reviewed for ORACLE-only syntax.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Block report in Microsoft Power BI (synthetic)", "end": "The four-day request", "rows": [
       {"t": "Completeness by block", "at": "each block's completeness"},
       {"t": "Statutory tasks due versus done", "at": "statutory tasks due versus done"},
       {"t": "Unlinked failures · overdue remedials", "s": "amber", "at": "unlinked failures"}],
      "side": [{"t": "Recorded: 201 / 205 = 98.0%", "s": "blue", "at": "ninety-eight per cent recorded"},
               {"t": "Verified: 197 / 205 = 96.1%", "b": "One figure alone overstates progress", "s": "green", "at": "ninety-six point one verified"}]},
     {"kind": "cards", "heading": "The one-floor pack", "cols": 4, "start": "The four-day request", "end": "Finally, everything is written", "items": [
       {"t": "Cover sheet", "b": "Data quality measures", "s": "navy", "at": "A cover sheet"},
       {"t": "Asset list", "at": "the asset list"},
       {"t": "Inspection history", "b": "Incl. group-level records", "at": "inspection history including"},
       {"t": "Remedial trail", "at": "the remedial trail"},
       {"t": "Flat entrance door checks", "b": "And access attempts", "at": "flat entrance door checks"},
       {"t": "Certificates", "at": "linked certificates"},
       {"t": "Audit extract", "at": "an audit extract"},
       {"t": "Review, not search", "b": "Empty or surprising = a data problem found first", "s": "green", "at": "reviewing, not searching"}]},
     {"kind": "check", "heading": "Upgrade requirements for Maximo Application Suite 9.2", "start": "Finally, everything is written", "items": [
       {"t": "Naming rule and the nine classes with their fields", "at": "the naming rule, the classes"},
       {"t": "Result lists and the follow-up rule", "at": "the follow-up rule"},
       {"t": "eAudit settings and audit history", "at": "the audit settings"},
       {"t": "Stored SQL reviewed: ORACLE to DB2", "s": "amber", "at": "ORACLE-only syntax"}]}]}},

 {"id": "08", "chapter": "Outcome and Lessons", "bar": "Outcome and lessons", "narration":
  "After sixteen weeks, in this synthetic example, all twelve blocks have a complete hierarchy. Ninety-eight per cent of expected fire doors are recorded individually. "
  "No safety-critical asset lacks a location. And one floor's fire door history takes under an hour instead of four days. "
  "It wasn't free. About a hundred and sixty person-days, and more than a third of that was physical surveys. That's typical. "
  "The expensive part of accurate asset data is verification, not software. "
  "Five lessons. Start with the hierarchy. Split grouped assets, but keep history linked. Explain every mandatory field. Turn audit on before you need it. "
  "And write today's fixes into the next upgrade. "
  "The voice in this video is synthetic, and the scenario is invented.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Before and after, sixteen weeks (synthetic)", "end": "Five lessons", "rows": [
       {"t": "Complete hierarchy", "b": "9 → 12 of 12 blocks", "s": "green", "at": "all twelve blocks have a complete hierarchy"},
       {"t": "Fire doors recorded individually", "b": "66% → 98%", "s": "green", "at": "Ninety-eight per cent of expected fire doors"},
       {"t": "Safety-critical assets without location", "b": "38 → 0", "s": "green", "at": "No safety-critical asset lacks a location"},
       {"t": "One floor's history", "b": "4 days → under 1 hour", "s": "blue", "at": "under an hour instead of four days"}],
      "side": [{"t": "About 162 person-days", "b": "Surveys: 37%", "s": "amber", "at": "About a hundred and sixty person-days"},
               {"t": "Verification, not software", "s": "navy", "at": "verification, not software"}]},
     {"kind": "check", "heading": "Five Lessons", "start": "Five lessons", "items": [
       {"t": "Start with the hierarchy", "at": "Start with the hierarchy"},
       {"t": "Split grouped assets, keep history linked", "at": "Split grouped assets"},
       {"t": "Explain every mandatory field", "at": "Explain every mandatory field"},
       {"t": "Turn audit on before you need it", "at": "Turn audit on"},
       {"t": "Write today's fixes into the next upgrade", "at": "write today's fixes"}]}]}},

 end_sec("BSAD", 6, "with the profile queries, the sixteen-week plan, three more scenarios and a checklist"),
]
