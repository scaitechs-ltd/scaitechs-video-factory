# Building Safety and Asset Data, Episode 8: Worked Example: Handing Over a New Hospital Block into Maximo Application Suite 9.2. Narration = captions.
# Source: BSAD Episode 8 article v2.0 and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Synthetic scenario only.
from series_cafm_extra import ep_meta, title_sec, end_sec


def q(text, anchor, extra=None):
    items = [{"t": "A question we often hear", "b": text, "s": "amber", "at": anchor}] + (extra or [])
    return {"kind": "cards", "heading": "A Question We Often Hear", "cols": 1 if not extra else len(items), "start": anchor, "items": items}


EP = ep_meta("BSAD", 8, "BSAD Episode 8 article v2.0 'Worked Example: Handing Over a New Hospital Block into Maximo Application Suite 9.2' and long-video script v2.0 (scaitechs.com, Insights)",
             version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["summary"] = ("A synthetic worked example: a healthcare estates team receives a new nine-storey ward block into Maximo Application Suite 9.2 on DB2, with information "
                 "requirements in the contract, location codes issued in advance, scored data drops, joint verification, a dry-run load and eAudit from day one.")
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-new-build-handover-mas92"
EP["tags"] = "#MaximoApplicationSuite #Maximo #AssetHandover #HealthcareEstates #BuildingSafety #WorkedExample"
EP["sections"] = [
 title_sec("BSAD", 8),

 {"id": "01", "chapter": "The Cheapest Moment", "bar": "The cheapest moment", "narration":
  "Every earlier episode dealt with data that already existed. This one is about the only moment you can get asset data right before it goes wrong: the handover of a new building. "
  "During construction, every asset passes through someone's hands. Its make, model and serial are on a delivery note. Its location is on a drawing. "
  "Its commissioning certificate is being written, and the ceilings are still open. "
  "Six months after opening, the same information costs far more to collect, and some of it is gone for good. "
  "Our synthetic example: a healthcare estates team running Maximo Application Suite 9.2 on DB2 receives a new nine-storey ward block. "
  "The contractor holds the information in a common data environment, and the team wants it loaded in a usable form, not as thousands of PDF files.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "During construction, every asset passes through someone's hands", "end": "Our synthetic example", "nodes": [
       {"t": "Delivery note", "b": "Make · model · serial", "s": "blue", "at": "Its make, model and serial"},
       {"t": "Drawing", "b": "Location", "s": "blue", "at": "Its location is on a drawing"},
       {"t": "Commissioning", "b": "Certificate being written · ceilings open", "s": "green", "at": "Its commissioning certificate"},
       {"t": "Six months after opening", "b": "Far more to collect; some gone for good", "s": "red", "at": "Six months after opening"}]},
     {"kind": "cards", "heading": "The situation (synthetic)", "start": "Our synthetic example", "items": [
       {"t": "Healthcare estates team", "b": "Maximo Application Suite 9.2 on DB2", "s": "blue", "at": "a healthcare estates team"},
       {"t": "New nine-storey ward block", "b": "Over 18 m", "s": "navy", "at": "a new nine-storey ward block"},
       {"t": "Common data environment", "b": "Loaded in a usable form, not thousands of PDF files", "s": "green", "at": "common data environment"}]}]}},

 {"id": "02", "chapter": "Hospitals and the Regime, Precisely", "bar": "The regime, precisely", "narration":
  "Precision matters here, because hospitals sit in an unusual place in the regime in England. "
  "During design and construction, the higher-risk criteria cover hospitals and care homes, as well as buildings with residential units, at eighteen metres or seven storeys. "
  "A building counts as a hospital only if it has at least one bed for an overnight stay. "
  "So this ward block follows the higher-risk procedures while it's being designed and built. "
  "In occupation, it's different. A building made up entirely of hospitals or care homes isn't a higher-risk building, "
  "so the accountable person duties for occupied residential buildings don't apply to this block once it's in use. Fire safety law and other duties still do, and the team takes advice on them. "
  "A question we often hear: so once it opens, the golden thread doesn't matter? "
  "The legal duty doesn't apply in occupation. The team chooses to apply golden thread principles as good practice anyway: digital, secure, available, usable, a single source of truth. "
  "And it writes that choice down, so nobody later mistakes good practice for a legal obligation, or the other way round.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Hospitals in the higher-risk regime (England)", "end": "A question we often hear", "note": "Summary only, not legal advice. Check current guidance.",
      "left": {"title": "Design and construction", "rows": [
        {"t": "18 m+ or 7+ storeys", "b": "Includes hospitals and care homes", "s": "blue", "at": "During design and construction"},
        {"t": "Hospital = at least one overnight bed", "at": "at least one bed for an overnight stay"},
        {"t": "This ward block: higher-risk procedures apply", "s": "amber", "at": "follows the higher-risk procedures"}]},
      "right": {"title": "Occupation", "rows": [
        {"t": "2+ residential units and 18 m+ or 7+ storeys", "at": "In occupation, it's different"},
        {"t": "Entirely hospitals or care homes: excluded", "s": "green", "at": "isn't a higher-risk building"},
        {"t": "Fire safety law and other duties still apply", "s": "amber", "at": "Fire safety law and other duties"}]}},
     q("So once it opens, the golden thread doesn't matter?", "A question we often hear",
       [{"t": "Good practice, by choice", "b": "Digital · secure · available · usable · single source of truth", "s": "blue", "at": "as good practice anyway"},
        {"t": "Written down", "b": "Good practice is not mistaken for a legal duty", "s": "green", "at": "it writes that choice down"}])]}},

 {"id": "03", "chapter": "Information Requirements", "bar": "Information requirements", "narration":
  "Step one: set the information requirements early. Eighteen months before handover, the team publishes them as part of the contract: "
  "asset classes, mandatory fields per class, hierarchy and naming rules, the documents to link to each asset, the delivery format, the data drops, and joint verification of safety-critical assets. "
  "Compare a vague requirement with a usable one. Provide O and M information for all assets gives the contractor nothing to measure against. "
  "The usable version names the classes, the fields, the codes, the template, the milestones and the file names. "
  "One small design choice: a damper's location is the space where its access panel is, because that's where the engineer will go. "
  "A question we often hear: do we need a full BIM model to do all this? "
  "No. A structured template and consistent codes achieve most of the benefit. A model helps if it's well structured and exports reliably. "
  "But the requirement is good data, not a particular tool.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "In the contract, 18 months before handover", "cols": 4, "end": "Compare a vague requirement", "items": [
       {"t": "Asset classes", "s": "blue", "at": "asset classes"},
       {"t": "Mandatory fields per class", "at": "mandatory fields per class"},
       {"t": "Hierarchy and naming rules", "at": "hierarchy and naming rules"},
       {"t": "Documents per asset", "at": "the documents to link"},
       {"t": "Delivery format", "at": "the delivery format"},
       {"t": "Data drops", "at": "the data drops"},
       {"t": "Joint verification", "b": "Safety-critical assets", "s": "green", "at": "joint verification"}]},
     {"kind": "code2", "heading": "Vague or usable?", "start": "Compare a vague requirement", "end": "A question we often hear",
      "left": {"title": "Vague", "rows": [
        {"t": "'Provide O and M information for all assets'", "b": "Nothing to measure against", "s": "red", "at": "Provide O and M information"}]},
      "right": {"title": "Usable", "rows": [
        {"t": "Classes in Appendix B · fields in Appendix C", "s": "green", "at": "names the classes, the fields"},
        {"t": "Location codes from Appendix A · template D", "s": "green", "at": "the codes, the template"},
        {"t": "Milestones M3, M5, M7 · file names start with the asset tag", "s": "green", "at": "the milestones and the file names"},
        {"t": "Damper location = access side", "s": "blue", "at": "where its access panel is"}]}},
     q("Do we need a full BIM model to do all this?", "A question we often hear",
       [{"t": "No", "b": "A structured template and consistent codes do most of it", "s": "green", "at": "A structured template"},
        {"t": "Good data, not a tool", "s": "blue", "at": "good data, not a particular tool"}])]}},

 {"id": "04", "chapter": "Codes in Advance, Drops Scored", "bar": "Codes and drops", "narration":
  "Step two: create the floors and spaces in Maximo Application Suite 9.2 before the contractor starts populating data, and issue the space codes from the room data sheets. "
  "The contractor uses the estates team's codes, not its own, so there's no translation step at handover, which is where location errors usually appear. "
  "Step three: score every data drop and return an exception list within ten working days. Completeness, validity, and linked documents. "
  "In this synthetic project, mandatory field completeness rises from sixty-two per cent at the first drop, to eighty-four, then ninety-eight point six before handover. "
  "Linked certificates go from eighteen per cent to ninety-six. "
  "Each exception list line names the asset tag, the class, the location, the issue and the exact action needed, "
  "so the contractor's information manager can fix problems in batches rather than chasing them one by one. "
  "And the exception list makes the gap fixable. At the final drop, about fourteen hundred values were missing. "
  "Eight hundred and eighty of them were warranty end dates for one class of luminaire: one supplier letter fixed the lot. "
  "A question we often hear: what if the contractor just ignores the scores? "
  "That's why the requirement goes into the contract early, with remedies the commercial team can use. The data team's job is to make the score objective. "
  "The trend matters most: a contractor moving from sixty-two to eighty-four is engaging; a flat score tells you something too.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Step 2: codes issued in advance", "end": "Step three", "nodes": [
       {"t": "HSP", "b": "Site", "at": "create the floors and spaces"},
       {"t": "HSP-WB", "b": "Ward block", "at": "before the contractor starts"},
       {"t": "HSP-WB-L05", "b": "Level 5", "at": "issue the space codes"},
       {"t": "HSP-WB-L05-112", "b": "Space from the room data sheet", "s": "blue", "at": "the room data sheets"},
       {"t": "No translation step", "b": "Where location errors usually appear", "s": "green", "at": "no translation step"}]},
     {"kind": "window", "title": "Data drop scores (synthetic)", "start": "Step three", "end": "And the exception list", "rows": [
       {"t": "Drop M3", "b": "Mandatory fields 62% · certificates 18%", "s": "red", "at": "sixty-two per cent at the first drop"},
       {"t": "Drop M5", "b": "Mandatory fields 84% · certificates 55%", "s": "amber", "at": "to eighty-four"},
       {"t": "Drop M7", "b": "Mandatory fields 98.6% · certificates 96%", "s": "green", "at": "ninety-eight point six"},
       {"t": "Exception list line", "b": "Tag · class · location · issue · exact action", "s": "blue", "at": "Each exception list line"}],
      "side": [{"t": "Within ten working days", "b": "Completeness · validity · linked documents", "s": "navy", "at": "within ten working days"}]},
     {"kind": "cards", "heading": "Making the gap fixable", "start": "And the exception list", "end": "A question we often hear", "items": [
       {"t": "9,315 × 11 fields = 102,465", "b": "98.6% complete: about 1,435 missing", "s": "navy", "at": "about fourteen hundred values"},
       {"t": "880 warranty end dates", "b": "One class of luminaire", "s": "amber", "at": "Eight hundred and eighty"},
       {"t": "One supplier letter", "b": "Fixed the lot", "s": "green", "at": "one supplier letter"}]},
     q("What if the contractor just ignores the scores?", "A question we often hear",
       [{"t": "In the contract early", "b": "With remedies the commercial team can use", "s": "blue", "at": "goes into the contract early"},
        {"t": "The trend matters most", "b": "62 → 84 is engaging; flat tells you something too", "s": "green", "at": "The trend matters most"}])]}},

 {"id": "05", "chapter": "Verify Before the Wards Open", "bar": "Verify first", "narration":
  "Step four: verify safety-critical assets on site while access is still easy. "
  "Fire and smoke dampers, fire doors, alarm devices, emergency lighting, medical gas zone valves and lifts are checked jointly by the estates team and the contractor. "
  "For medical gases and other healthcare systems, the scope is agreed with the hospital's authorised persons. "
  "Two dampers weren't found. They were traced to a design change that removed a duct run, and the records were withdrawn with the change reference. "
  "Finding that in a working ward would have meant ceiling access in an occupied clinical area, with permits and infection control. "
  "A question we often hear: couldn't the contractor just certify that everything is installed as recorded? "
  "Certification tells you what the contractor believes. Joint verification tells you what's actually there. "
  "For safety-critical assets in a hospital, you want the second, and you want it before the first patient arrives.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Step 4: joint verification (synthetic)", "cols": 3, "end": "Two dampers weren't found", "items": [
       {"t": "Fire and smoke dampers", "b": "486 · 19 corrected · 4 added · 2 not found", "s": "amber", "at": "Fire and smoke dampers"},
       {"t": "Fire doors", "b": "612 · 14 corrected", "at": "fire doors, alarm devices"},
       {"t": "Alarm devices", "b": "1,940 · 26 corrected", "at": "alarm devices"},
       {"t": "Emergency luminaires", "b": "1,180", "at": "emergency lighting"},
       {"t": "Medical gas zone valves", "b": "54 · scope agreed with authorised persons", "s": "blue", "at": "medical gas zone valves"},
       {"t": "Lifts", "b": "6", "at": "and lifts"}]},
     {"kind": "cards", "heading": "Two dampers not found", "start": "Two dampers weren't found", "end": "A question we often hear", "items": [
       {"t": "Traced to a design change", "b": "A duct run removed", "s": "blue", "at": "traced to a design change"},
       {"t": "Records withdrawn", "b": "With the change reference", "s": "green", "at": "the records were withdrawn"},
       {"t": "In a working ward", "b": "Ceiling access, permits, infection control", "s": "red", "at": "Finding that in a working ward"}]},
     q("Couldn't the contractor just certify that everything is installed as recorded?", "A question we often hear",
       [{"t": "Certification", "b": "What the contractor believes", "s": "amber", "at": "Certification tells you"},
        {"t": "Joint verification", "b": "What's actually there, before the first patient", "s": "green", "at": "Joint verification tells you"}])]}},

 {"id": "06", "chapter": "Load, Maintain, Link, Audit", "bar": "Load and audit", "narration":
  "Step five: load through standard object structures and integration tools, with a dry run into a non-production environment first. Reconcile counts, keys and business checks. "
  "In the dry run, twenty-seven assets were rejected, each returned to the contractor with the row and the reason. "
  "Three dampers without a location were fixed in half a day, instead of several days in a live ward. "
  "If you use MxLoader, credit to its author, Bruno Portaluri, and confirm the version supports your environment. "
  "Step six: build planned maintenance and job plans per class from the task standard, with its version number and a criticality code, for example aligned with SFG20. "
  "Set first due dates from commissioning dates, not from opening day. A damper commissioned in March shouldn't wait until the following November for its first annual inspection. "
  "Step seven: attach each certificate to its asset. The test is simple: can a planner find a specific damper's commissioning certificate from the asset record in under a minute? "
  "Step eight: switch on eAudit for key fields before any operational data exists. "
  "IBM's example enables audit on the object and chosen attributes, and writes an audit record when a user saves. Confirm the procedure for your release. "
  "Turned on now, the audit trail starts at zero. Turned on later, it leaves a gap that can never be filled. "
  "A question we often hear: why audit before there's anything to audit? "
  "Because the first changes after opening, the corrections, moves and status changes, are exactly the ones people ask about later.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Step 5: dry run into non-production (synthetic)", "end": "Step six", "rows": [
       {"t": "Load order", "b": "Classifications → locations → assets → document links → job plans and planned maintenance", "s": "blue", "at": "standard object structures"},
       {"t": "Assets: 9,315 − 27 rejected = 9,288 loaded ✓", "b": "Each rejection returned with the row and the reason", "s": "green", "at": "twenty-seven assets were rejected"},
       {"t": "Business check: 3 dampers without location", "b": "Fixed in half a day, not in a live ward", "s": "red", "at": "Three dampers without a location"}],
      "side": [{"t": "MxLoader", "b": "Credit: Bruno Portaluri · confirm the version for your environment", "s": "navy", "at": "If you use MxLoader"}]},
     {"kind": "code2", "heading": "Steps 6 and 7: maintenance and certificates", "start": "Step six", "end": "Step eight",
      "left": {"title": "First due date from commissioning", "rows": [
        {"t": "Task standard version and criticality code", "b": "For example aligned with SFG20", "s": "blue", "at": "with its version number"},
        {"t": "Commissioned 3 March → first annual due 3 March next year", "s": "green", "at": "from commissioning dates"},
        {"t": "From opening day (1 November) → 8 months late", "s": "red", "at": "the following November"}]},
      "right": {"title": "Certificate on the asset", "rows": [
        {"t": "Each certificate attached to its asset", "s": "blue", "at": "attach each certificate"},
        {"t": "Test: a damper's certificate in under a minute", "s": "green", "at": "in under a minute"}]}},
     {"kind": "window", "title": "Step 8: eAudit before the first operational work order (generic mock-up)", "start": "Step eight", "end": "A question we often hear", "rows": [
       {"t": "Assets · locations · planned maintenance · work orders", "b": "Key fields only", "s": "blue", "at": "switch on eAudit for key fields"},
       {"t": "Audit on the object, then chosen attributes", "b": "A record is written on save · confirm for your release", "at": "enables audit on the object"},
       {"t": "Turned on now: the trail starts at zero", "s": "green", "at": "the audit trail starts at zero"},
       {"t": "Turned on later: a gap never filled", "s": "red", "at": "Turned on later"}]},
     q("Why audit before there's anything to audit?", "A question we often hear",
       [{"t": "The first changes", "b": "Corrections, moves and status changes: the ones people ask about", "s": "green", "at": "the first changes after opening"}])]}},

 {"id": "07", "chapter": "Outcome and Lessons", "bar": "Outcome and lessons", "narration":
  "At handover, in this synthetic example, every asset has a valid location. Ninety-eight point six per cent of mandatory fields are complete. "
  "Every safety-critical asset is verified, and every statutory task is active on day one. Finding a damper's commissioning certificate takes about a minute. "
  "It took about a hundred person-days of estates effort, spread over eighteen months. "
  "Collecting the same information after opening, with permits and escorts in clinical areas, would plausibly have taken nearly twice that, before counting any disruption to patients. "
  "The multipliers are illustrative. The direction isn't. "
  "Five lessons. Put information requirements in the contract long before handover. Score every drop. Verify before opening. "
  "Be precise about which duties apply, and record good practice as good practice. And turn audit on from day one.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "At handover (synthetic)", "end": "Five lessons", "rows": [
       {"t": "Valid location", "b": "100%", "s": "green", "at": "every asset has a valid location"},
       {"t": "Mandatory fields complete", "b": "98.6%", "s": "green", "at": "Ninety-eight point six per cent of mandatory fields"},
       {"t": "Safety-critical verified · statutory tasks active", "b": "100% · 100% on day one", "s": "green", "at": "Every safety-critical asset is verified"},
       {"t": "Damper certificate found", "b": "About one minute", "s": "blue", "at": "takes about a minute"}],
      "side": [{"t": "About 99 person-days before opening", "b": "Over eighteen months", "s": "green", "at": "about a hundred person-days"},
               {"t": "About 184 after opening", "b": "Illustrative multipliers", "s": "red", "at": "nearly twice that"}]},
     {"kind": "check", "heading": "Five Lessons", "start": "Five lessons", "items": [
       {"t": "Information requirements in the contract, early", "at": "Put information requirements in the contract"},
       {"t": "Score every drop", "at": "Score every drop"},
       {"t": "Verify before opening", "at": "Verify before opening"},
       {"t": "Be precise about which duties apply", "at": "Be precise about which duties apply"},
       {"t": "Turn audit on from day one", "at": "turn audit on from day one"}]}]}},

 {"id": "08", "chapter": "The Thread Through the Series", "bar": "Series close", "narration":
  "Before we close, one thought. The thread running through all eight episodes is the same. "
  "Know what should exist. Prove what does exist. Capture what was done. And keep a trail of who changed what. "
  "Whether you're cleaning an ageing register, mobilising a contract or receiving a new building, the same disciplines apply, with tools most organisations already own. "
  "The voice in this video is synthetic, and the scenario is invented.",
  "visual": {"kind": "check", "heading": "Building Safety and Asset Data: the thread", "items": [
     {"t": "Know what should exist", "at": "Know what should exist"},
     {"t": "Prove what does exist", "at": "Prove what does exist"},
     {"t": "Capture what was done", "at": "Capture what was done"},
     {"t": "Keep a trail of who changed what", "at": "keep a trail"}]}},

 end_sec("BSAD", 8, "with the requirements appendix, the dry-run reconciliation, three more scenarios and a checklist"),
]
