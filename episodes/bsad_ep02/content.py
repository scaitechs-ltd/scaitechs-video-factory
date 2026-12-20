# Building Safety and Asset Data, Episode 2: A Standalone Building Safety Regulator: What It Means for Your Maintenance Records (version 2.0).
# Source: BSAD Episode 2 article v2.0 and long-video script v2.0 (scaitechs.com, Insights). Narration = captions.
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


EP = ep_meta("BSAD", 2, "", version="2.0", narration="2.0")
EP.update({"name": "BSAD_Ep02_v2.0", "narration": "BSAD_Ep02_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
           "source": "BSAD Episode 2 article v2.0 'A Standalone Building Safety Regulator: What It Means for Your Maintenance Records' "
                     "and long-video script v2.0 (scaitechs.com, Insights)"})
EP["summary"] = ("What changed when the Building Safety Regulator became a standalone body on 27 January 2026, what did not, the duties that lean on "
                 "maintenance records, six questions every statutory record must answer, audit trails, a ten-day drill and three invented scenarios.")
EP["article_url"] = "https://www.scaitechs.com/insights-building-safety-regulator-maintenance-records"
EP["tags"] = "#BuildingSafety #BuildingSafetyRegulator #GoldenThread #CAFM #FacilitiesManagement #Maximo #MRIEvolution"

EP["sections"] = [
 title_sec("BSAD", 2),

 {"id": "01", "chapter": "A Headline That Went Quiet", "bar": "A quiet headline", "narration":
  "In January 2026, the Building Safety Regulator became a standalone body. For many facilities teams, it was a headline, and then silence, "
  "because nothing changed on Monday morning. "
  "But the duties that were already in force depend almost entirely on maintenance records. "
  "So this is a good moment to ask a plain question: if someone needed the full history of one safety-critical asset, how long would it take you to produce it? "
  "A question we often hear: if nothing changed legally, why should we act now? "
  "Because the duties you already have are enough reason. The change just makes the question more likely to be asked.",
  "visual": {"kind": "multi", "scenes": [
     C("A Headline, Then Silence", [
       ("January 2026", "The regulator becomes a standalone body", "became a standalone body", "navy"),
       ("Nothing changed on Monday", "For most facilities teams", "nothing changed on Monday morning", "amber"),
       ("Duties depend on records", "Already in force", "depend almost entirely on maintenance records", "blue"),
       ("How long would it take?", "The full history of one safety-critical asset", "how long would it take you", "red")],
       cols=2, end="A question we often hear"),
     Q("If nothing changed legally, why should we act now?",
       answer=("The duties you already have are enough reason", "The question is now more likely to be asked"), answer_at="the duties you already have")]}},

 {"id": "02", "chapter": "What Changed, What Didn't", "bar": "What changed", "narration":
  "The Building Safety Regulator was set up under the Building Safety Act 2022, inside the Health and Safety Executive. "
  "On 27 January 2026, it became an arm's-length body, sponsored by the Ministry of Housing, Communities and Local Government. "
  "The government described it as paving the way for a single construction regulator, a key recommendation of the Grenfell Tower Inquiry. "
  "What changed was its structure: its own body, its own leadership, and a clear direction. "
  "What did not change, on that date, were the duties for higher-risk buildings in England. "
  "They still come from the Act and its regulations: on managing safety risks, on keeping and providing information, and on design and construction. "
  "And those duties still apply to higher-risk buildings, not to every building on a mixed estate. "
  "Hospitals, care homes and hotels are excluded once occupied, even when they're tall. Mixed-use towers and student accommodation can be in scope. "
  "So the first job for any estates team is still the simplest one: write down which buildings are in, which are out, and who the accountable persons are, "
  "and have your compliance lead confirm it. "
  "We can't predict how the regulator will prioritise its work, and we won't try. But we can read the duties that already exist.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "The Building Safety Regulator", "end": "What changed was its structure", "nodes": [
       {"t": "Building Safety Act 2022", "b": "Set up inside the Health and Safety Executive", "at": "set up under the Building Safety Act 2022"},
       {"t": "27 January 2026", "b": "Arm's-length body, sponsored by the Ministry of Housing, Communities and Local Government", "s": "blue", "at": "On 27 January 2026"},
       {"t": "Towards one regulator", "b": "A single construction regulator", "s": "navy", "at": "a single construction regulator"}]},
     {"kind": "code2", "heading": "Changed and Unchanged", "start": "What changed was its structure", "end": "So the first job",
      "left": {"title": "Changed", "rows": [
        {"t": "Its structure", "b": "Its own body, its own leadership", "s": "green", "at": "What changed was its structure"},
        {"t": "A clear direction", "b": "Towards a single construction regulator", "s": "green", "at": "a clear direction"}]},
      "right": {"title": "Unchanged on that date", "rows": [
        {"t": "Duties for higher-risk buildings", "b": "Safety risks · information · design and construction", "s": "navy", "at": "What did not change"},
        {"t": "Not every building", "b": "Hospitals, care homes and hotels excluded once occupied", "s": "amber", "at": "not to every building on a mixed estate"},
        {"t": "Can be in scope", "b": "Mixed-use towers · student accommodation", "s": "blue", "at": "Mixed-use towers and student accommodation"}]}},
     C("The First Job", [
       ("Write down in and out", "Which buildings, and who the accountable persons are", "write down which buildings are in", "blue"),
       ("Compliance lead confirms it", "", "have your compliance lead confirm it", "green"),
       ("Read the duties that exist", "No predictions about the regulator's priorities", "we can read the duties that already exist", "navy")],
       start="So the first job")]}},

 {"id": "03", "chapter": "Duties That Lean on Your Records", "bar": "Duties and records", "narration":
  "Start with mandatory occurrence reporting. Government guidance says you submit a notice as soon as you can, "
  "and a written report within ten calendar days of the occurrence being identified. "
  "Calendar days include weekends. If assembling an asset's history takes a week, there's very little time left to understand it. "
  "And the questions that follow an occurrence are predictable. When was this asset last inspected? What was found? Were any defects outstanding? "
  "Who did the work, and were they competent to do it? Every one of those answers should already be sitting in your CAFM system, linked to the asset. "
  "Then the safety case report: an account of the building's major fire and structural risks, and how they're managed. "
  "In practice, that means maintenance regimes, inspection results and remedial actions. Information for residents draws on the same records. "
  "And the information regulations set specific retention periods for some documents, so your purge settings should follow the rules, not a guess. "
  "A question we often hear: our retention is just seven years for everything. Is that enough? "
  "It might be too long for some items and too short for others. Set it per document type, against the regulation, with your legal adviser.",
  "visual": {"kind": "multi", "scenes": [
     C("Mandatory Occurrence Reporting", [
       ("A notice as soon as you can", "", "submit a notice as soon as you can", "blue"),
       ("A written report within 10 calendar days", "From when the occurrence is identified", "within ten calendar days", "red"),
       ("Weekends count", "A week spent finding records leaves little time to understand them", "Calendar days include weekends", "amber")],
       end="And the questions that follow"),
     {"kind": "check", "heading": "Predictable Questions", "start": "And the questions that follow", "end": "Then the safety case report", "items": [
       {"t": "When was this asset last inspected?", "at": "When was this asset last inspected"},
       {"t": "What was found?", "at": "What was found?"},
       {"t": "Were any defects outstanding?", "at": "Were any defects outstanding"},
       {"t": "Who did the work, and were they competent?", "at": "Who did the work"},
       {"t": "Answers already in CAFM, linked to the asset", "at": "linked to the asset"}]},
     C("Records Behind Other Duties", [
       ("Safety case report", "Maintenance regimes · inspection results · remedial actions", "the safety case report", "blue"),
       ("Information for residents", "Draws on the same records", "Information for residents", "navy"),
       ("Retention periods", "Purge settings follow the rules, not a guess", "specific retention periods", "amber")],
       start="Then the safety case report", end="A question we often hear"),
     Q("Our retention is just seven years for everything. Is that enough?",
       answer=("Set it per document type", "Against the regulation, with your legal adviser"), answer_at="Set it per document type")]}},

 {"id": "04", "chapter": "Six Questions a Record Must Answer", "bar": "Six questions", "narration":
  "A maintenance record works as evidence when it answers six questions without anyone phoning a contractor. "
  "What asset, identified individually? Where is it, down to floor and space? When was it due, and when was it done? Who did it? What was found? And what happened next? "
  "Here's the same emergency lighting test, recorded twice. The weak version says emergency lights, block B, tested, closed in October. "
  "The strong version names the luminaire, the floor and the stair core; it shows the due date, the completed date and the operative; "
  "and it records a fail at two hours ten minutes on a three-hour test, with a linked battery replacement, completed three days later, and a retest pass. "
  "The weak record still helps with cost reporting. As safety evidence, it's close to useless. "
  "And notice this. Not accessible is a legitimate result. It only becomes a problem when it's written as free text, and nobody follows it up. "
  "A question we often hear: isn't the contractor's certificate enough? "
  "It's part of the evidence. But pair it with a structured result on your own work order. "
  "Then you can report on outcomes across the estate without opening documents one by one.",
  "visual": {"kind": "multi", "scenes": [
     C("Six Questions", [
       ("What", "Asset, identified individually", "What asset, identified individually", "blue"),
       ("Where", "Down to floor and space", "Where is it", "blue"),
       ("When", "Due date and done date", "When was it due", "blue"),
       ("Who", "Operative and contractor", "Who did it?", "navy"),
       ("What was found", "A structured result", "What was found?", "navy"),
       ("What happened next", "Linked follow-up", "what happened next", "green")],
       cols=3, end="Here's the same emergency lighting test"),
     {"kind": "code2", "heading": "Emergency Lighting Test, Recorded Twice", "start": "Here's the same emergency lighting test", "end": "A question we often hear",
      "note": "Invented records for illustration",
      "left": {"title": "Weak record", "rows": [
        {"t": "'Emergency lights, block B, tested'", "b": "Closed in October", "s": "amber", "at": "The weak version says"},
        {"t": "Useful for cost reporting only", "s": "amber", "at": "The weak record still helps"},
        {"t": "'Some not accessible', free text", "b": "Nobody follows it up", "s": "red", "at": "written as free text"}]},
      "right": {"title": "Strong record", "rows": [
        {"t": "Luminaire · floor · stair core", "b": "Due date · completed date · operative", "s": "green", "at": "The strong version names the luminaire"},
        {"t": "Fail at 2 h 10 min on a 3 h test", "b": "Linked battery replacement, 3 days later · retest pass", "s": "green", "at": "records a fail at two hours ten minutes"},
        {"t": "'Not accessible' as a result", "b": "Structured, with a follow-up", "s": "green", "at": "Not accessible is a legitimate result"}]}},
     Q("Isn't the contractor's certificate enough?",
       answer=("Part of the evidence", "Pair it with a structured result on your own work order"), answer_at="It's part of the evidence")]}},

 {"id": "05", "chapter": "Audit Trails", "bar": "Audit trails", "narration":
  "One golden thread principle is being accountable: changes recorded with when they were made, and by whom. In CAFM terms, that's audit history. "
  "In Maximo 7.6.1.2, and in Maximo Application Suite 9.2, eAudit records changes to the objects and fields you choose, with the user and the time. "
  "Work order status history is kept as standard. In MRI Evolution, change history depends on configuration, so check what yours records, and for how long. "
  "The precision of eAudit is its strength, and its weakness. It's often never switched on, or switched on years ago for something else. "
  "Focus it on completion dates, results, status and location of safety-critical records. Restrict edits to closed statutory jobs, and audit every one. "
  "A question we often hear: our audit tables get purged every ninety days to save space. Is that a problem? "
  "Archive first, then purge. And plan history before any upgrade or migration, not on the cutover weekend. "
  "That's when years of evidence quietly disappear.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Audit History by Product", "end": "The precision of eAudit",
      "note": "Confirm the behaviour for your release and configuration",
      "left": {"title": "Maximo 7.6.1.2 and Maximo Application Suite 9.2", "rows": [
        {"t": "eAudit on chosen objects and fields", "b": "User and time on every change", "s": "blue", "at": "eAudit records changes"},
        {"t": "Work order status history", "b": "Kept as standard", "s": "green", "at": "Work order status history is kept"}]},
      "right": {"title": "MRI Evolution", "rows": [
        {"t": "Change history", "b": "Depends on configuration", "s": "amber", "at": "In MRI Evolution, change history"},
        {"t": "Check what it records", "b": "And for how long", "s": "amber", "at": "check what yours records"}]}},
     C("Focus the Audit", [
       ("Often never switched on", "Or switched on years ago for something else", "often never switched on", "red"),
       ("Audit what matters", "Completion dates · results · status · location", "Focus it on completion dates", "blue"),
       ("Closed statutory jobs", "Restrict edits, audit every one", "Restrict edits to closed statutory jobs", "green")],
       start="The precision of eAudit", end="A question we often hear"),
     Q("Our audit tables get purged every ninety days to save space. Is that a problem?",
       answer=("Archive first, then purge", "Plan history before any upgrade or migration"), answer_at="Archive first, then purge")]}},

 {"id": "06", "chapter": "The Ten-Day Drill", "bar": "Ten-day drill", "narration":
  "The ten-day timescale suggests a drill. Pick an asset at random, treat it as if an occurrence had just been identified, and time how long you spend just finding things. "
  "In our invented example, a fourteen-storey block with ninety-six flats, the smoke ventilation system was found in an hour, but the automatic opening vent wasn't its own asset. "
  "Seven of eight quarterly tests were in the system; one lived only in a contractor's portal. Two results said OK, nothing more. "
  "A motor fault in March was fixed by a reactive job with no link, found only by matching dates. And there was no audit on finish dates. "
  "Three of the ten days went on assembling records before anyone could analyse what happened. "
  "The fixes were modest: make the vent its own asset, have the contractor close jobs in your system, make results mandatory, link repairs to findings, and audit finish dates. "
  "Three months later, the same drill took under two hours. "
  "A question we often hear: could we automate the summary? "
  "Yes. A one-page asset evidence summary, run from CAFM or Microsoft Power BI, turns the scramble into a routine. The article shows a layout.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Ten-day drill: invented block, 14 storeys, 96 flats, smoke ventilation", "end": "The fixes were modest", "rows": [
       {"t": "System found in an hour", "b": "The automatic opening vent was not its own asset", "s": "amber", "at": "found in an hour"},
       {"t": "Seven of eight quarterly tests", "b": "One only in a contractor's portal", "s": "amber", "at": "Seven of eight quarterly tests"},
       {"t": "Two results said 'OK'", "b": "Nothing more", "s": "amber", "at": "Two results said OK"},
       {"t": "Motor fault in March", "b": "Reactive job, no link, found by matching dates", "s": "red", "at": "A motor fault in March"},
       {"t": "No audit on finish dates", "s": "red", "at": "no audit on finish dates"}],
      "side": [{"t": "3 of 10 days", "b": "Spent assembling records", "s": "red", "at": "Three of the ten days"}]},
     C("Modest Fixes", [
       ("The vent becomes an asset", "", "make the vent its own asset", "blue"),
       ("Contractor closes jobs in your system", "Results mandatory", "have the contractor close jobs", "blue"),
       ("Repairs linked · finish dates audited", "", "link repairs to findings", "blue"),
       ("Under two hours", "The same drill, three months later", "the same drill took under two hours", "green")],
       cols=2, start="The fixes were modest", end="A question we often hear"),
     Q("Could we automate the summary?",
       answer=("A one-page asset evidence summary", "From CAFM or Microsoft Power BI"), answer_at="A one-page asset evidence summary")]}},

 {"id": "07", "chapter": "Three Scenarios", "bar": "Three scenarios", "narration":
  "Three invented examples. A housing landlord's contractor closed jobs in its own portal and sent a monthly spreadsheet with complete, and no results. "
  "A contract change and a mandatory result field fixed it within two quarters. "
  "A build-to-rent operator took over a new tower whose model used different asset tags from its CAFM system. "
  "Holding the model tag as an alternative identifier on every asset joined the two. "
  "And a hospital estate outside the regime purged its audit history every ninety days. "
  "It now archives first, and a Power BI view shows any change to a statutory job after closure. "
  "Notice that none of the three needed a new product. Each needed a rule written into the data: "
  "a mandatory field, a shared identifier, or a retention setting that matched the real requirement.",
  "visual": {"kind": "multi", "scenes": [
     C("Three Invented Examples", [
       ("A housing landlord", "Contract change and a mandatory result field", "A housing landlord's contractor", "blue"),
       ("A build-to-rent operator", "Model tag held as an alternative identifier", "A build-to-rent operator", "amber"),
       ("A hospital estate", "Archive first · Power BI view of post-closure changes", "a hospital estate outside the regime", "green")],
       end="Notice that none of the three"),
     C("The Pattern", [
       ("No new product", "", "none of the three needed a new product", "navy"),
       ("A rule written into the data", "Mandatory field · shared identifier · real retention", "Each needed a rule written into the data", "green")],
       cols=1, start="Notice that none of the three")]}},

 {"id": "08", "chapter": "Bringing It Together", "bar": "Takeaways", "narration":
  "Here's the short version. The regulator changed shape; your duties didn't. Make every statutory record answer the six questions. "
  "Audit the fields that change the meaning of the evidence, and keep that history. Bring contractors' results into your own system. "
  "And run the ten-day drill every quarter. "
  "One more point on consistency. Auditors look for the same asset type maintained to the same standard, with the same evidence. "
  "Many teams use SFG20, with criticality codes from red for statutory to green for discretionary. "
  "Put the standard and the code on every planned task. Episode three goes deeper. "
  "The voice in this video is AI-generated, and every example is invented.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Takeaways", "end": "One more point on consistency", "items": [
       {"t": "Duties unchanged, scrutiny rising", "at": "The regulator changed shape"},
       {"t": "Six questions per record", "at": "answer the six questions"},
       {"t": "Audit what changes the meaning, and keep it", "at": "Audit the fields"},
       {"t": "Contractors' results in your system", "at": "Bring contractors' results"},
       {"t": "Run the ten-day drill every quarter", "at": "run the ten-day drill"}]},
     C("Consistency", [
       ("Same asset type, same standard", "Same evidence", "the same asset type maintained to the same standard", "blue"),
       ("SFG20 criticality codes", "Red for statutory to green for discretionary", "criticality codes from red", "red"),
       ("Standard and code on every planned task", "Episode 3 goes deeper", "Put the standard and the code", "green")],
       start="One more point on consistency")]}},

 end_sec("BSAD", 2, "with the side-by-side records, the drill timeline, a self-assessment and a checklist"),
]
