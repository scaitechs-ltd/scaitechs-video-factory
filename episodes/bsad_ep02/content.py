# Building Safety and Asset Data, Episode 2: A Standalone Building Safety Regulator.
# Source of truth: scaitechs.com article "A Standalone Building Safety Regulator: What It Means for Your Maintenance Records". Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec

EP = ep_meta("BSAD", 2, "Article 'A Standalone Building Safety Regulator: What It Means for Your Maintenance Records' (scaitechs.com, Insights)")
EP["summary"] = "What changed when the Building Safety Regulator became a standalone body, what did not, why maintenance records and audit trails matter more, and a checklist for the next quarter."
EP["article_url"] = "https://www.scaitechs.com/insights-building-safety-regulator-maintenance-records"
EP["tags"] = "#BuildingSafety #BuildingSafetyRegulator #GoldenThread #CAFM #FacilitiesManagement #Maximo #MRIEvolution"
EP["sections"] = [
 title_sec("BSAD", 2),

 {"id": "01", "chapter": "A Short Recap", "bar": "Recap", "narration":
  "The Building Safety Regulator was created under the Building Safety Act 2022, and began life inside the Health and Safety Executive. "
  "On 27 January 2026 it became a standalone arm's-length body, sponsored by the Ministry of Housing, Communities and Local Government. "
  "The government described the move as paving the way for a single construction regulator, a key recommendation of the Grenfell Tower Inquiry. "
  "For many estates and FM teams, the news arrived as a headline and then disappeared, because it did not create new duties overnight. "
  "This episode looks at what the change does and does not mean, and why it is a good moment to look hard at maintenance records and the CAFM data underneath them.",
  "visual": {"kind": "flow", "heading": "From HSE to a standalone body", "nodes": [
     {"t": "Building Safety Act 2022", "b": "The regulator is created", "at": "created under the Building Safety Act 2022"},
     {"t": "Inside HSE", "b": "Its first home", "at": "began life inside the Health and Safety Executive"},
     {"t": "27 January 2026", "b": "Standalone arm's-length body", "s": "blue", "at": "On 27 January 2026"},
     {"t": "Single regulator", "b": "Grenfell Tower Inquiry recommendation", "s": "navy", "at": "a single construction regulator"}]}},

 {"id": "02", "chapter": "What Changed and What Did Not", "bar": "What changed", "narration":
  "It helps to separate the organisation from the law. What changed was the structure: its own body, its own board and leadership, and a mandate to work towards a single construction regulator. "
  "What did not change on that date were the duties already in force for higher-risk buildings in England. "
  "They still come from the Act and its regulations: the 2023 regulations on managing safety risks, which cover safety case reports, mandatory occurrence reporting, record keeping and resident engagement; "
  "the 2024 regulations on keeping and providing information, which set out the golden thread; and the 2023 procedures regulations for design and construction. "
  "These duties apply to higher-risk buildings, broadly at least 18 metres or 7 storeys with at least 2 residential units. They do not apply to every building on a mixed estate.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Organisation versus law", "end": "They still come from the Act", "items": [
       {"t": "Changed", "b": "Own body, board and leadership · towards one regulator", "s": "blue", "at": "What changed was the structure"},
       {"t": "Not changed", "b": "Duties already in force for higher-risk buildings", "s": "green", "at": "What did not change on that date"}]},
     {"kind": "cards", "heading": "Where the duties still come from", "start": "They still come from the Act", "items": [
       {"t": "Managing safety risks (2023)", "b": "Safety cases · occurrence reporting · records · residents", "at": "the 2023 regulations on managing safety risks"},
       {"t": "Keeping information (2024)", "b": "The golden thread information and documents", "at": "the 2024 regulations"},
       {"t": "Procedures (2023)", "b": "Design and construction phase", "at": "the 2023 procedures regulations"},
       {"t": "Higher-risk buildings only", "b": "Not every building on a mixed estate", "s": "amber", "at": "They do not apply to every building"}]}]}},

 {"id": "03", "chapter": "Why Records Matter More", "bar": "Why records matter", "narration":
  "A regulator with its own identity usually brings more consistency in how it asks questions. We cannot predict how it will prioritise its work. "
  "But the existing duties already point to the evidence a duty holder may need. "
  "Mandatory occurrence reporting: according to the GOV.UK guidance, a written report follows within 10 calendar days of an occurrence being identified, and you cannot report quickly if you cannot find the asset's history. "
  "Safety case reports and building assessment certificates rely on maintenance regimes, inspection results and remedial actions. "
  "Residents aged 16 or over, and owners, must receive specified information, and can request more. "
  "And record keeping: the 2024 regulations define how long some documents stay in the golden thread, so retention rules in CAFM should reflect the actual rules, not a guess.",
  "visual": {"kind": "cards", "heading": "Evidence the existing duties point to", "cols": 2, "items": [
     {"t": "Occurrence reporting", "b": "Written report within 10 calendar days", "s": "red", "at": "Mandatory occurrence reporting"},
     {"t": "Safety cases and certificates", "b": "Regimes · inspections · remedial actions", "s": "blue", "at": "Safety case reports"},
     {"t": "Information for residents", "b": "Aged 16 or over, and owners", "at": "Residents aged 16 or over"},
     {"t": "Record keeping", "b": "Retention set by the rules, not a guess", "s": "amber", "at": "And record keeping"}]}},

 {"id": "04", "chapter": "What a Good Maintenance Record Looks Like", "bar": "A good record", "narration":
  "A simple test helps. A maintenance record for a safety-critical asset is useful as evidence when it answers six questions, without anyone phoning a contractor. "
  "What asset was worked on, identified individually? Where is it, down to building, floor and space? "
  "When was the work due, and when was it done? Who did it, and under which competency or contractor? "
  "What was found, including readings, results and failure codes? And what happened next, with any remedial work linked to the finding? "
  "If one answer is missing, the record still helps cost reporting, but it is weaker as safety evidence.",
  "visual": {"kind": "cards", "heading": "Six questions a good record answers", "cols": 3, "items": [
     {"t": "What", "b": "The asset, identified individually", "at": "What asset was worked on"},
     {"t": "Where", "b": "Building, floor and space", "at": "Where is it"},
     {"t": "When", "b": "Due date and done date", "at": "When was the work due"},
     {"t": "Who", "b": "Operative, competency, contractor", "at": "Who did it"},
     {"t": "Found", "b": "Readings, results, failure codes", "at": "What was found"},
     {"t": "Next", "b": "Remedial work linked to the finding", "s": "blue", "at": "what happened next"}]}},

 {"id": "05", "chapter": "Audit Trails", "narration":
  "The golden thread principles include accountable: changes recorded with when they were made and by whom. In CAFM terms, that means audit history. "
  "In IBM Maximo 7.6 and Maximo Application Suite 9.2, the standard eAudit feature can record changes to selected attributes of assets, locations and work orders, with the user and timestamp. "
  "It is switched on per object and per attribute, which is its strength and its weakness: it is often never switched on. Work order status history is kept as standard. "
  "In MRI Evolution, change history and job progress history give similar evidence, depending on configuration. "
  "The questions are the same in any product. Which fields are audited today? How long is history kept? Can a completion date change after closure, unrecorded? "
  "And when data migrates, is history carried across, archived, or lost? An upgrade from Maximo 7.6 to Maximo Application Suite 9.2, or a move between CAFM products, is exactly when years of history can quietly disappear.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Audit history by product", "end": "The questions are the same", "items": [
       {"t": "IBM Maximo 7.6 and Maximo Application Suite 9.2", "b": "eAudit per object and attribute · status history as standard", "s": "blue", "at": "the standard eAudit feature"},
       {"t": "Often never switched on", "b": "Its strength and its weakness", "s": "amber", "at": "it is often never switched on"},
       {"t": "MRI Evolution", "b": "Change history and job progress history", "s": "blue", "at": "change history and job progress history"}]},
     {"kind": "check", "heading": "Questions for any product", "start": "The questions are the same", "items": [
       {"t": "Which fields are audited today?", "at": "Which fields are audited today"},
       {"t": "How long is history kept?", "at": "How long is history kept"},
       {"t": "Can closed results change unrecorded?", "at": "Can a completion date change"},
       {"t": "Is history kept through migrations?", "s": "amber", "at": "when data migrates"}]}]}},

 {"id": "06", "chapter": "Task Standards and Consistency", "bar": "Task standards", "narration":
  "Regulators and auditors look for consistency: the same type of asset maintained to the same standard, with the same evidence, across the estate. "
  "Many FM organisations use SFG20, the industry standard for building maintenance specifications, to define tasks and frequencies. "
  "It classifies tasks by criticality, with red tasks statutory, and amber tasks not required by law but important to reduce the risk of failure. "
  "Whatever standard you use, planned maintenance records should carry the task standard reference, its version, and a criticality code, so you can show which statutory tasks were due and which were done.",
  "visual": {"kind": "cards", "heading": "Consistency you can show", "items": [
     {"t": "Same standard everywhere", "b": "Same asset type, same evidence", "at": "the same type of asset maintained"},
     {"t": "SFG20 criticality", "b": "Red: statutory · amber: reduces risk of failure", "s": "red", "at": "red tasks statutory"},
     {"t": "On every PPM record", "b": "Standard reference · version · criticality code", "s": "blue", "at": "should carry the task standard reference"}]}},

 {"id": "07", "chapter": "Checklist for the Next Quarter", "bar": "Next-quarter checklist", "narration":
  "Here is a checklist for the next quarter. Confirm, with your compliance lead, which buildings are higher-risk buildings and who the accountable persons are. "
  "Check that safety-critical assets are recorded individually in each building in scope. "
  "Switch on history for completion dates, results, status and location of safety-critical assets. Check retention and purge settings against your real record-keeping rules. "
  "Make sure remedial work orders reference the inspection that found the defect. "
  "Run a ten-day test: pick an asset at random and time how long it takes to produce its full history in a form you could send to a regulator. "
  "And if a migration or upgrade is planned, add history retention to its scope now.",
  "visual": {"kind": "check", "heading": "Next-quarter checklist", "items": [
     {"t": "Scope and accountable persons confirmed", "at": "Confirm, with your compliance lead"},
     {"t": "Safety-critical assets recorded individually", "at": "recorded individually"},
     {"t": "History switched on for key fields", "at": "Switch on history"},
     {"t": "Retention and purge settings checked", "at": "Check retention and purge settings"},
     {"t": "Remedials reference the inspection", "at": "remedial work orders reference"},
     {"t": "The ten-day test", "s": "blue", "at": "Run a ten-day test"},
     {"t": "History retention in migration scope", "s": "amber", "at": "add history retention"}]}},

 end_sec("BSAD", 2),
]
