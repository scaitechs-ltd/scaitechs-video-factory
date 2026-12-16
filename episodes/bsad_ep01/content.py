# Building Safety and Asset Data, Episode 1: The Golden Thread and Your CAFM Data.
# Source of truth: scaitechs.com article "The Golden Thread and Your CAFM Data" (Insights, v58.10). Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec

EP = ep_meta("BSAD", 1, "Article 'The Golden Thread and Your CAFM Data' (scaitechs.com, Insights)")
EP["summary"] = "What the golden thread is, which buildings the legal duty covers in England, where CAFM and EAM data fits, the common gaps and the first practical steps."
EP["article_url"] = "https://www.scaitechs.com/insights-golden-thread-cafm-data"
EP["tags"] = "#GoldenThread #BuildingSafety #CAFM #FacilitiesManagement #AssetManagement #Maximo #MRIEvolution"
EP["sections"] = [
 title_sec("BSAD", 1),

 {"id": "01", "chapter": "Why It Matters", "narration":
  "Since the Building Safety Act 2022 came into force in stages, the golden thread has moved from consultation papers into the daily language of estates, housing and facilities management teams. "
  "Many of the people who now answer for it are not lawyers or fire engineers. They run the CAFM or EAM system, own the asset register, and are asked at short notice to prove that a fire door inspection, a dry riser test or a lift service really took place. "
  "This episode sets out what the golden thread is, which buildings the legal duty covers, and why the quality of your CAFM data decides how easy it is to meet.",
  "visual": {"kind": "cards", "heading": "Why it matters to estates and FM teams", "items": [
     {"t": "A legal duty, in stages", "b": "Building Safety Act 2022", "s": "navy", "at": "came into force in stages"},
     {"t": "Answered by data owners", "b": "CAFM and EAM teams, asset register owners", "s": "blue", "at": "They run the CAFM or EAM system"},
     {"t": "Proof at short notice", "b": "Fire doors · dry risers · lifts", "s": "amber", "at": "asked at short notice"}]}},

 {"id": "02", "chapter": "What the Golden Thread Is", "bar": "What it is", "narration":
  "The government guidance describes the golden thread as a digital record of information about a building. "
  "The Building Regulations Advisory Committee described it as the information that allows you to understand a building, together with the steps needed to keep the building and its people safe. "
  "The guidance says the information must be kept digitally, secure, available when needed, presented in a usable way, a single source of truth, accessible in plain English, and compliant with UK GDPR. "
  "Two details matter straight away. The thread must be digital, but it can sit across more than one system. "
  "And single source of truth is about consistency and control, not one database. If the asset register says one thing and the maintenance history another, the thread is broken, whatever software it lives in.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "What the information must be", "end": "Two details matter", "items": [
       {"t": "Kept digitally", "at": "must be kept digitally"},
       {"t": "Secure from unauthorised access", "at": "secure, available"},
       {"t": "Available when needed", "at": "available when needed"},
       {"t": "Presented in a usable way", "at": "presented in a usable way"},
       {"t": "A single source of truth", "at": "a single source of truth"},
       {"t": "Accessible, in plain English", "at": "accessible in plain English"},
       {"t": "Compliant with UK GDPR", "at": "compliant with UK GDPR"}]},
     {"kind": "cards", "heading": "Two details", "start": "Two details matter", "items": [
       {"t": "Digital, across systems", "b": "It can sit in more than one system", "s": "blue", "at": "it can sit across more than one system"},
       {"t": "One truth, not one database", "b": "Consistency and control", "s": "amber", "at": "not one database"}]}]}},

 {"id": "03", "chapter": "Which Buildings Are in Scope", "bar": "Which buildings", "narration":
  "This is where confusion is most common. The golden thread duties apply to higher-risk buildings in England. "
  "According to the GOV.UK guidance, an occupied higher-risk building is at least 18 metres high or has at least 7 storeys, and contains at least 2 residential units. "
  "Hospitals and care homes of that height are higher-risk buildings only for the design and construction regime, not once occupied. "
  "During design and construction, the client, principal designer and principal contractor keep and share the information, and hand it over at completion. "
  "In occupation, the duties sit with the accountable persons. The 2024 information regulations list what they must keep, from key building information and fire safety management to safety case reports and resident engagement records. "
  "The golden thread is not a duty on every building. An office block, a health centre or a school is not in scope just because it sits in a CAFM system. Wales and Scotland have their own arrangements.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Occupied higher-risk buildings in England", "end": "During design and construction", "items": [
       {"t": "18 metres or 7 storeys", "b": "At least one of the two", "s": "navy", "at": "at least 18 metres high"},
       {"t": "2 or more residential units", "b": "Required as well", "s": "navy", "at": "at least 2 residential units"},
       {"t": "Hospitals and care homes", "b": "Design and construction only", "s": "amber", "at": "Hospitals and care homes"}]},
     {"kind": "flow", "heading": "Duties by phase", "start": "During design and construction", "nodes": [
       {"t": "Design and construction", "b": "Client · principal designer · principal contractor", "at": "During design and construction"},
       {"t": "Handover", "b": "Information passed on at completion", "at": "hand it over at completion"},
       {"t": "Occupation", "b": "Accountable persons keep the information", "s": "blue", "at": "In occupation"}],
      "band": {"t": "Not every building", "b": "Offices, health centres and schools are not in scope by default · Wales and Scotland differ", "s": "amber", "at": "not a duty on every building"}}]}},

 {"id": "04", "chapter": "A Choice, Not a Requirement", "bar": "Good practice", "narration":
  "That said, the principles behind the golden thread, accurate, secure, accountable, accessible and durable information, are simply good asset information management. "
  "Many organisations with mixed estates choose to apply the same discipline across all their buildings, so they run one way of working instead of two. "
  "That is a sensible business choice. But it is a choice, not a legal requirement, and it should be described that way internally.",
  "visual": {"kind": "cards", "heading": "Applying the principles estate-wide", "items": [
     {"t": "Good information management", "b": "Accurate · secure · accountable · accessible · durable", "s": "green", "at": "simply good asset information management"},
     {"t": "One way of working", "b": "The same discipline across a mixed estate", "s": "blue", "at": "one way of working instead of two"},
     {"t": "Say it is a choice", "b": "Not a legal requirement for every building", "s": "amber", "at": "it is a choice, not a legal requirement"}]}},

 {"id": "05", "chapter": "The Regulator Has Changed Shape", "bar": "The regulator", "narration":
  "The Building Safety Regulator was set up inside the Health and Safety Executive. On 27 January 2026 it became a standalone arm's-length body, sponsored by the Ministry of Housing, Communities and Local Government, as a step towards a single construction regulator. "
  "The day-to-day duties did not change on that date. What changed is the direction of travel. "
  "In our view, that makes it more likely, not less, that duty holders will be asked to show their records quickly and in a usable form.",
  "visual": {"kind": "flow", "heading": "The Building Safety Regulator", "nodes": [
     {"t": "Inside HSE", "b": "Where it was set up", "at": "set up inside the Health and Safety Executive"},
     {"t": "27 January 2026", "b": "Standalone arm's-length body", "s": "blue", "at": "On 27 January 2026"},
     {"t": "Towards one regulator", "b": "A single construction regulator", "s": "navy", "at": "a single construction regulator"}],
     "band": {"t": "Duties unchanged on the day", "b": "Expect to show records quickly and in a usable form", "s": "amber", "at": "did not change on that date"}}},

 {"id": "06", "chapter": "Where CAFM Data Fits", "bar": "Where CAFM fits", "narration":
  "Much of what the golden thread asks for is held, or should be held, in the systems FM teams already run. "
  "The asset register: fire doors, dampers, alarm systems, risers, smoke ventilation, emergency lighting and lifts. "
  "The location hierarchy, which says where each asset is. Planned maintenance, which says what should happen and when. "
  "Work order history, the evidence of what actually happened. Documents and attachments, such as certificates and test results. And audit history: who changed what, and when. "
  "In IBM Maximo 7.6 and Maximo Application Suite 9.2, these map to assets, locations, preventive maintenance records, job plans, work orders, attachments and the eAudit feature. "
  "In MRI Evolution, the building blocks are the asset register, planned maintenance schedules, job history and document storage. "
  "The software is rarely the problem. The data inside it was set up for contract delivery and cost control, not for a regulator's question about one door on one floor.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "What CAFM and EAM systems already hold", "cols": 3, "end": "In IBM Maximo 7.6", "items": [
       {"t": "Asset register", "b": "Fire doors · dampers · risers · lifts", "at": "The asset register"},
       {"t": "Location hierarchy", "b": "Site · building · floor · space", "at": "The location hierarchy"},
       {"t": "Planned maintenance", "b": "What should happen, and when", "at": "Planned maintenance, which says"},
       {"t": "Work order history", "b": "What actually happened", "at": "Work order history"},
       {"t": "Documents", "b": "Certificates · test results · photos", "at": "Documents and attachments"},
       {"t": "Audit history", "b": "Who changed what, and when", "at": "And audit history"}]},
     {"kind": "cards", "heading": "The same building blocks in each product", "start": "In IBM Maximo 7.6", "items": [
       {"t": "IBM Maximo 7.6 and Maximo Application Suite 9.2", "b": "Assets · locations · PM records · job plans · work orders · eAudit", "s": "blue", "at": "In IBM Maximo 7.6"},
       {"t": "MRI Evolution", "b": "Asset register · PPM schedules · job history · documents", "s": "blue", "at": "In MRI Evolution"},
       {"t": "The real gap", "b": "Data set up for contracts and cost, not evidence", "s": "amber", "at": "The software is rarely the problem"}]}]}},

 {"id": "07", "chapter": "Common Gaps in CAFM Data", "bar": "Common gaps", "narration":
  "The gaps fall into a few patterns. Assets recorded at the wrong level, such as one fire door set per floor instead of each door. "
  "Locations that no longer match the building, after years of renaming and duplication. "
  "Work orders closed without evidence: no readings, no failure code, no certificate and no operative. "
  "Remedial work not linked to the original finding, so the story cannot be followed. "
  "No change history, because audit is switched off for key fields. "
  "And information split across systems with no reference key joining them. None of these is exotic. They build up slowly through contract changes, mobilisations and upgrades.",
  "visual": {"kind": "cards", "heading": "Common gaps", "cols": 3, "items": [
     {"t": "Wrong asset level", "b": "One door set per floor", "s": "red", "at": "Assets recorded at the wrong level"},
     {"t": "Locations out of date", "b": "Renamed, duplicated or missing", "s": "amber", "at": "Locations that no longer match"},
     {"t": "No evidence on closure", "b": "No readings, codes or certificates", "s": "red", "at": "Work orders closed without evidence"},
     {"t": "Remedials not linked", "b": "The story cannot be followed", "s": "amber", "at": "Remedial work not linked"},
     {"t": "No change history", "b": "Audit switched off", "s": "red", "at": "No change history"},
     {"t": "No reference key", "b": "Certificates, assets and drawings apart", "s": "amber", "at": "no reference key"}]}},

 {"id": "08", "chapter": "Practical First Steps", "bar": "First steps", "narration":
  "You do not need a large programme to start. Confirm scope: list your higher-risk buildings and their accountable persons, confirmed by your legal or compliance lead. "
  "Define the safety-critical asset list, and the minimum data each record must carry. Check the hierarchy for every building in scope. "
  "Measure the data, with simple completeness, accuracy and consistency checks. Close the evidence loop, so inspection work orders cannot close without the result, the date and the person. "
  "Switch on audit where it matters. Agree where documents live, with the CAFM reference on each one. "
  "And test retrieval: pick a building and a date, and time how long it takes to produce the full maintenance story for one fire door. Repeat it every quarter.",
  "visual": {"kind": "check", "heading": "Practical first steps", "items": [
     {"t": "Confirm scope and accountable persons", "at": "Confirm scope"},
     {"t": "Define the safety-critical asset list", "at": "Define the safety-critical asset list"},
     {"t": "Check the location hierarchy", "at": "Check the hierarchy"},
     {"t": "Measure the data", "at": "Measure the data"},
     {"t": "Close the evidence loop", "at": "Close the evidence loop"},
     {"t": "Switch on audit where it matters", "at": "Switch on audit"},
     {"t": "Agree where documents live", "at": "Agree where documents live"},
     {"t": "Test retrieval every quarter", "s": "blue", "at": "And test retrieval"}]}},

 end_sec("BSAD", 1),
]
