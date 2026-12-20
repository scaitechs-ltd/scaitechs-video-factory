# Building Safety and Asset Data, Episode 1: The Golden Thread and Your CAFM Data (version 2.0).
# Source: BSAD Episode 1 article v2.0 and long-video script v2.0 (scaitechs.com, Insights). Narration = captions.
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Synthetic examples only.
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


EP = ep_meta("BSAD", 1, "", version="2.0", narration="2.0")
EP.update({"name": "BSAD_Ep01_v2.0", "narration": "BSAD_Ep01_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
           "source": "BSAD Episode 1 article v2.0 'The Golden Thread and Your CAFM Data' and long-video script v2.0 (scaitechs.com, Insights)"})
EP["summary"] = ("What the golden thread is, which buildings the legal duty covers in England, where the information lives in IBM Maximo 7.6.1.2, "
                 "Maximo Application Suite 9.2 and MRI Evolution, six data gaps that break the thread, a two-hour retrieval test and three invented scenarios.")
EP["article_url"] = "https://www.scaitechs.com/insights-golden-thread-cafm-data"
EP["tags"] = "#GoldenThread #BuildingSafety #CAFM #FacilitiesManagement #AssetManagement #Maximo #MRIEvolution"

EP["sections"] = [
 title_sec("BSAD", 1),

 {"id": "01", "chapter": "The Question Nobody Can Answer", "bar": "The question", "narration":
  "Picture a simple request. Show me every test on the dry riser in this block for the last three years, every defect found, and proof that each one was fixed. "
  "In most organisations, that takes days. Not because the work wasn't done, but because the records can't tell the story. "
  "That story is what the golden thread is about. And most of it lives in the systems facilities teams already run: "
  "the asset register, the planned maintenance programme and the work order history. "
  "Today we'll look at what the thread is, who it legally applies to, and the six data gaps that break it. "
  "A question we often hear: isn't this a job for the lawyers and fire engineers, not the CAFM team? "
  "They decide what must be kept. But when someone asks for the evidence, it's the CAFM data they'll be reading.",
  "visual": {"kind": "multi", "scenes": [
     C("One Simple Request", [
       ("Every test for three years", "On one dry riser, in one block", "every test on the dry riser", "blue"),
       ("Every defect found", "Recorded against the asset", "every defect found", "amber"),
       ("Proof each one was fixed", "Linked repair and retest", "proof that each one was fixed", "green")],
       end="That story is what"),
     {"kind": "flow", "heading": "Where the Story Lives", "start": "That story is what", "end": "A question we often hear", "nodes": [
       {"t": "Asset register", "b": "Safety-critical assets", "s": "blue", "at": "the asset register"},
       {"t": "Planned maintenance", "b": "What should happen, and when", "at": "the planned maintenance programme"},
       {"t": "Work order history", "b": "What actually happened", "s": "green", "at": "the work order history"},
       {"t": "Six data gaps", "b": "What breaks the thread", "s": "red", "at": "six data gaps"}]},
     Q("Isn't this a job for the lawyers and fire engineers, not the CAFM team?",
       answer=("They decide what must be kept", "The evidence is read from the CAFM data"), answer_at="They decide what must be kept")]}},

 {"id": "02", "chapter": "What the Golden Thread Is", "bar": "What it is", "narration":
  "Government guidance describes the golden thread as the information that lets you understand a higher-risk building and keep it safe, "
  "held digitally and kept up to date for the building's whole life. The idea came from the Building Regulations Advisory Committee. "
  "The guidance asks for information that is digital, secure, available when needed, usable, consistent, in plain English, and compliant with data protection law. "
  "Two points are easy to miss. First, the thread can span several systems. The guidance asks for digital information, not one product. "
  "Your CAFM system, a document store and a drawings repository can together form the thread, as long as they are joined up and controlled. "
  "Second, single source of truth means consistency, not one database. If the asset register says a door is rated thirty minutes, and the inspection says sixty, "
  "the thread is broken, whatever software it sits in. "
  "A question we often hear: so we don't need to buy a golden thread system? "
  "You may want better tools one day. But no licence fixes data that disagrees with itself. Start with the data.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "What the Information Must Be", "end": "Two points are easy to miss", "items": [
       {"t": "Digital", "at": "information that is digital"},
       {"t": "Secure", "at": "secure, available"},
       {"t": "Available when needed", "at": "available when needed"},
       {"t": "Usable", "at": "usable, consistent"},
       {"t": "A single source of truth: consistent", "at": "consistent, in plain English"},
       {"t": "In plain English", "at": "in plain English, and"},
       {"t": "Compliant with data protection law", "at": "compliant with data protection law"}]},
     C("Two Points Easy to Miss", [
       ("The thread can span several systems", "CAFM · document store · drawings repository, joined up and controlled", "the thread can span several systems", "blue"),
       ("One truth, not one database", "Register says 30 minutes, inspection says 60: the thread is broken", "single source of truth means consistency", "amber")],
       start="Two points are easy to miss", end="A question we often hear"),
     Q("So we don't need to buy a golden thread system?",
       answer=("No licence fixes data that disagrees with itself", "Start with the data"), answer_at="no licence fixes data")]}},

 {"id": "03", "chapter": "Which Buildings Are in Scope", "bar": "Which buildings", "narration":
  "Precision matters here. In England, once occupied, a higher-risk building is one that is at least 18 metres high, or has at least seven storeys, "
  "and contains at least two residential units. "
  "Some buildings are excluded in occupation, even when they're tall: buildings that are entirely a care home, a hospital, a hotel, a secure residential institution or military barracks. "
  "Hospitals and care homes of that height are still in scope while they're being designed and built. "
  "The guidance also notes that mixed-use towers, student accommodation and supported housing can be in scope if they meet the thresholds. "
  "So a thirty-metre office tower with two penthouse flats is in. A twenty-metre hotel is out. "
  "In occupation, the duties sit with the accountable persons and the principal accountable person. The 2024 information regulations list what they must keep. "
  "Wales and Scotland have their own arrangements. "
  "A question we often hear: we apply the same rules to every building anyway. Is that wrong? "
  "It's a sensible choice. Just write it down as a choice, not a legal duty. Otherwise, someone will ask why your low-rise buildings were never registered. "
  "One date to note: the Building Safety Regulator became a standalone body on 27 January 2026. The duties did not change on that date, and episode two covers it.",
  "visual": {"kind": "multi", "scenes": [
     C("Occupied Higher-Risk Buildings in England", [
       ("18 metres or seven storeys", "At least one of the two", "at least 18 metres high", "navy"),
       ("Two or more residential units", "Required as well", "at least two residential units", "navy"),
       ("Excluded in occupation", "Entirely a care home · hospital · hotel · secure residential institution · military barracks", "Some buildings are excluded", "amber"),
       ("Design and construction", "Tall hospitals and care homes are still in scope", "still in scope while they're being designed", "blue")],
       cols=2, end="The guidance also notes"),
     {"kind": "code2", "heading": "In or Out? Invented Buildings", "start": "The guidance also notes", "end": "A question we often hear",
      "note": "Invented examples. Confirm scope for your buildings with your compliance lead.",
      "left": {"title": "In scope", "rows": [
        {"t": "Mixed-use tower", "b": "If it meets the thresholds", "s": "green", "at": "mixed-use towers"},
        {"t": "Student accommodation · supported housing", "b": "If it meets the thresholds", "s": "green", "at": "student accommodation"},
        {"t": "30 m office tower, two penthouse flats", "b": "In", "s": "green", "at": "thirty-metre office tower"}]},
      "right": {"title": "Out of scope", "rows": [
        {"t": "20 m hotel", "b": "Out, once occupied", "s": "red", "at": "A twenty-metre hotel is out"},
        {"t": "Duties in occupation", "b": "Accountable persons and the principal accountable person", "s": "blue", "at": "the duties sit with the accountable persons"},
        {"t": "Wales and Scotland", "b": "Their own arrangements", "s": "amber", "at": "Wales and Scotland"}]}},
     C("A Question We Often Hear", [
       ("We apply the same rules to every building. Is that wrong?", "", "A question we often hear", "amber"),
       ("A sensible choice: write it down as a choice", "Not a legal duty", "Just write it down as a choice", "green"),
       ("Regulator standalone since 27 January 2026", "Duties unchanged on that date · more in episode 2", "One date to note", "navy")],
       cols=1, start="A question we often hear")]}},

 {"id": "04", "chapter": "Where the Thread Lives in Your Systems", "bar": "Where it lives", "narration":
  "Most of what the thread needs is already in your system, or should be. Safety-critical assets, with their classes and attributes. "
  "The location hierarchy, from site to building, floor and space. Planned maintenance: in Maximo, job plans and preventive maintenance records; "
  "in MRI Evolution, planned maintenance schedules. Then the work order history, the attached certificates, and the audit history of who changed what. "
  "In Maximo 7.6.1.2 and in Maximo Application Suite 9.2, eAudit can record changes to chosen fields with the user and the time. "
  "In MRI Evolution, change history depends on how the system is configured. Check yours. "
  "One more link matters: documents. If certificates live outside the CAFM system, in a shared folder or a contractor's portal, "
  "each one needs the CAFM asset number, or the location code, in its name or its metadata. "
  "Without that shared key, the thread spans several systems that can't find each other, and every request becomes a manual matching exercise. "
  "The software is rarely the problem. The data was set up for contract delivery and cost control, not for answering a precise question about one door, on one floor, on one date.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Where the golden thread information lives (generic mock-up)", "end": "One more link matters", "rows": [
       {"t": "Safety-critical assets", "b": "Classes and attributes", "s": "blue", "at": "Safety-critical assets, with their classes"},
       {"t": "Location hierarchy", "b": "Site · building · floor · space", "at": "The location hierarchy"},
       {"t": "Planned maintenance", "b": "Maximo: job plans and PM records  |  MRI Evolution: PPM schedules", "at": "Planned maintenance: in Maximo"},
       {"t": "Work orders and certificates", "b": "History of what was done, with evidence attached", "at": "the work order history"},
       {"t": "Audit history", "b": "Maximo 7.6.1.2 and Maximo Application Suite 9.2: eAudit  |  MRI Evolution: per configuration", "s": "amber", "at": "eAudit can record changes"}],
      "side": [{"t": "Who changed what", "b": "User and time on chosen fields", "at": "audit history of who changed what"},
               {"t": "Check yours", "b": "MRI Evolution change history depends on configuration", "s": "amber", "at": "Check yours"}]},
     C("Documents Need a Shared Key", [
       ("Certificates outside CAFM", "Shared folder · contractor's portal", "certificates live outside the CAFM system", "amber"),
       ("Asset number or location code", "In the file name or metadata", "the CAFM asset number, or the location code", "green"),
       ("The software is rarely the problem", "Data set up for contracts and cost, not one door on one date", "The software is rarely the problem", "blue")],
       start="One more link matters")]}},

 {"id": "05", "chapter": "Six Gaps That Break the Thread", "bar": "Six gaps", "narration":
  "Gap one: assets at the wrong level. One record for fire doors, level three, fourteen doors, can't show which door failed. Fourteen individual records can. "
  "Gap two: locations that no longer match the building. Three different names for the same third floor, all under one block, created at different mobilisations. "
  "Keep one floor per real floor, named to the drawings. "
  "Gap three: work orders closed without evidence. Status complete, description done. Compare that with a pass or fail result, a pressure reading, the operative, and the certificate attached. "
  "Gap four: remedial work not linked to the finding. The inspection says closer defective. A separate job, raised by phone, says adjust door. Nothing joins them. "
  "Create the repair as a follow-up from the inspection, and report on failed inspections with no linked fix. "
  "Gap five: no change history. A completion date edited after closure, to bring a late job inside target, with no trace. "
  "Audit the completion date, status, result and location of safety-critical records. "
  "Gap six: information split across systems with no shared key. Certificates filed by invoice number. Put the CAFM asset number on every certificate and every drawing. "
  "A question we often hear: which of the six do you see most? "
  "Grouped assets and evidence-free closures. And they feed each other: if the door isn't an asset, there's nowhere to put its result.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Weak Record Versus Strong Record", "end": "A question we often hear", "note": "Invented records for illustration",
      "left": {"title": "Weak record", "rows": [
        {"t": "1. Fire doors, level 3, qty 14", "s": "amber", "at": "Gap one"},
        {"t": "2. Three names for the third floor", "s": "amber", "at": "Gap two"},
        {"t": "3. Status complete, description 'done'", "s": "amber", "at": "Gap three"},
        {"t": "4. 'Adjust door', raised by phone, no link", "s": "amber", "at": "Gap four"},
        {"t": "5. Completion date edited, no trace", "s": "amber", "at": "Gap five"},
        {"t": "6. Certificates filed by invoice number", "s": "amber", "at": "Gap six"}]},
      "right": {"title": "Strong record", "rows": [
        {"t": "14 individual fire door assets", "s": "green", "at": "Fourteen individual records can"},
        {"t": "One floor per real floor, named to drawings", "s": "green", "at": "Keep one floor per real floor"},
        {"t": "Result · reading · operative · certificate", "s": "green", "at": "Compare that with a pass or fail result"},
        {"t": "Repair created as a follow-up", "s": "green", "at": "Create the repair as a follow-up"},
        {"t": "Audit on date, status, result, location", "s": "green", "at": "Audit the completion date"},
        {"t": "CAFM asset number on every certificate", "s": "green", "at": "Put the CAFM asset number"}]}},
     Q("Which of the six do you see most?",
       answer=("Grouped assets and evidence-free closures", "If the door isn't an asset, there's nowhere to put its result"), answer_at="Grouped assets")]}},

 {"id": "06", "chapter": "The Two-Hour Retrieval Test", "bar": "Retrieval test", "narration":
  "Here's a test you can run next week. Pick one in-scope building, one safety-critical asset, and a three-year window. Then time how long it takes to produce the full story. "
  "In our invented example, a twenty-storey block with a hundred and twelve flats, the dry riser was found in two minutes. "
  "The planned regime took five, but had no task standard reference. The test history took fifteen, and one test was missing. "
  "Results took twenty: two tests said only done. The defect and its fix took forty minutes, found by searching free text, not by following a link. "
  "And there was no audit on completion dates. "
  "About ninety minutes, and three findings. Run it every quarter, with a different asset. If the time falls and the findings shrink, your fixes are working. "
  "A question we often hear: what's a good time? "
  "For a well-run register, we'd aim for under fifteen minutes per asset, with no gaps. Set your own target, and measure against it. "
  "And keep the timings: a falling trend is good evidence in its own right.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Retrieval test: invented block, 20 storeys, 112 flats, dry riser", "end": "A question we often hear", "rows": [
       {"t": "Find the asset: 2 min", "b": "Dry riser located in the register", "s": "green", "at": "found in two minutes"},
       {"t": "Planned regime: 5 min", "b": "No task standard reference", "s": "amber", "at": "The planned regime took five"},
       {"t": "Test history: 15 min", "b": "One test missing", "s": "amber", "at": "The test history took fifteen"},
       {"t": "Results: 20 min", "b": "Two tests said only 'done'", "s": "amber", "at": "Results took twenty"},
       {"t": "Defect and fix: 40 min", "b": "Found by free-text search · no audit on completion dates", "s": "red", "at": "The defect and its fix took forty minutes"}],
      "side": [{"t": "About 90 minutes", "b": "Three findings", "s": "amber", "at": "About ninety minutes"},
               {"t": "Every quarter", "b": "A different asset each time", "s": "green", "at": "Run it every quarter"}]},
     Q("What's a good time?",
       answer=("Under 15 minutes per asset, no gaps", "Set your own target · keep the timings"), answer_at="under fifteen minutes per asset")]}},

 {"id": "07", "chapter": "Three Scenarios", "bar": "Three scenarios", "narration":
  "Three invented examples. A housing association kept fire door inspections in an app, and planned maintenance in CAFM, with different door numbers. "
  "Answering a resident's request took two days. A shared asset key and a nightly mismatch report cut it to minutes. "
  "A university wrote that the golden thread applies to all its buildings. An auditor later asked why the low-rise buildings weren't registered. "
  "A regulatory scope field on each building record fixed the confusion. "
  "And a logistics firm with no in-scope buildings used the same principles anyway, because its insurer wanted evidence on sprinklers and alarms. "
  "The request became a five-minute report. "
  "Notice the pattern. None of the three fixes needed new software. Each one needed a shared key, a named owner, or a field that made the rule visible in the data. "
  "That's the cheapest kind of improvement there is, and it's usually the one that gets skipped.",
  "visual": {"kind": "multi", "scenes": [
     C("Three Invented Examples", [
       ("A housing association", "Two days to minutes: shared asset key and nightly mismatch report", "A housing association", "blue"),
       ("A university", "A regulatory scope field on each building record", "A university wrote", "amber"),
       ("A logistics firm", "Same principles for its insurer: a five-minute report", "a logistics firm", "green")],
       end="Notice the pattern"),
     C("The Pattern", [
       ("No new software", "", "None of the three fixes needed new software", "navy"),
       ("A shared key · a named owner · a visible rule", "The cheapest improvement, and the one most often skipped", "Each one needed a shared key", "green")],
       cols=1, start="Notice the pattern")]}},

 {"id": "08", "chapter": "Bringing It Together", "bar": "Takeaways", "narration":
  "Let's bring it together. Confirm which buildings are in scope, and write it down. Record safety-critical assets individually. "
  "Make results, readings and operatives mandatory before an inspection closes. Link every repair to its finding. "
  "Audit the fields that change the meaning of the evidence. And test retrieval, every quarter. "
  "The voice in this video is AI-generated, and every example is invented.",
  "visual": {"kind": "check", "heading": "Takeaways", "items": [
     {"t": "Scope it precisely, and write it down", "at": "Confirm which buildings are in scope"},
     {"t": "One asset, one record", "at": "Record safety-critical assets individually"},
     {"t": "One result: mandatory evidence before closure", "at": "Make results, readings and operatives mandatory"},
     {"t": "Link every repair to its finding", "at": "Link every repair to its finding"},
     {"t": "Audit what changes the meaning", "at": "Audit the fields"},
     {"t": "Test retrieval quarterly", "at": "test retrieval, every quarter"}]}},

 end_sec("BSAD", 1, "with every side-by-side example, the retrieval test table and a checklist"),
]
