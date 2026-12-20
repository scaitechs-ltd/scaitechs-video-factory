# SCAITECHS Academy, Standards and Compliance, Topic 22: SFG20, the UK Planned Maintenance Standard, in CAFM and EAM Systems.
# Source: NT22 long-video script v1.0 and article v1.0 (Drive NEW_TOPICS_Dec2026). Narration = captions.
# Presenter-free narration (house v2 pattern). SFG20 is a licensed product described from its publisher's public material only:
# no schedule, task text, frequency or criticality assignment is shown or spoken. Maximo Application Suite connector: to confirm.
# All figures and scenarios synthetic.
import series
import series_cafm_extra as cx

CODE = "NT22"
TOPIC = 22
TRACK = "Standards and Compliance"
TITLE = "SFG20, the UK Planned Maintenance Standard, in CAFM and EAM Systems"
NEXT = "Related: Instruction Sets in MRI Evolution, and PPM in MRI Evolution"
NEXT_SPOKEN = "Related topics in the Academy: instruction sets, and planned preventive maintenance, in MRI Evolution."
AREA = "1 - CAFM / EAM"
THEME = "maximo"
SLUG = "insights-academy-nt22-sfg20-in-cafm-and-eam"

cx.SERIES[CODE] = {"label": "SCAITECHS Academy: " + TRACK, "count": 1, "presenter": "F3", "folder": "nt"}  # female house voice
cx.TITLES[CODE] = {1: TITLE}

PRE = [
    (r"\bFacilities-iQ\b", '<sub alias="Facilities I Q">Facilities-iQ</sub>'),
    (r"\bBESA\b", '<sub alias="bee-sa">BESA</sub>'),
    (r"\bTR19\b", '<sub alias="T R nineteen">TR19</sub>'),
    (r"\bFAQ\b", '<sub alias="F A Q">FAQ</sub>'),
    (r"\bUK\b", '<sub alias="U K">UK</sub>'),
]
if not getattr(series, "_ntF22_extended", False):
    series.SUBS[:0] = PRE
    series._ntF22_extended = True


def N(t, b="", at=None, s=None):
    d = {"t": t}
    if b: d["b"] = b
    if at: d["at"] = at
    if s: d["s"] = s
    return d


def cards(heading, items, cols=None, **k):
    v = {"kind": "cards", "heading": heading, "items": [N(*it) for it in items]}
    if cols: v["cols"] = cols
    v.update(k)
    return v


def ask(q, at, **k):
    return cards("A Question We Often Hear", [(q, "", at, "amber")], cols=1, **k)


EP = {"code": CODE, "n": 1, "name": f"NT{TOPIC}_v1.0", "narration": f"NT{TOPIC}_Narration_v1.0", "version": "1.0",
      "date": "20 December 2026", "title": TITLE, "series_line": f"SCAITECHS Academy, {TRACK}, Topic {TOPIC}.",
      "source": "SCAITECHS Academy new topic NT22, long-video script v1.0 and article v1.0 'SFG20, the UK Planned Maintenance Standard, in CAFM and EAM Systems' (scaitechs.com, Insights)",
      "hold": 20.0,
      "summary": "SFG20 explained from its publisher's public material: what it is and is not, the four colours of criticality, Facilities-iQ "
                 "and updates, how it maps into MRI Evolution and Maximo Application Suite, adopting it (register, matching, tailoring), "
                 "contracts, licences and update governance, and a checklist. No SFG20 schedules are shown. Figures and scenarios are synthetic.",
      "article_url": "https://www.scaitechs.com/" + SLUG,
      "tags": "#SFG20 #CAFM #EAM #PlannedMaintenance #MRIEvolution #MaximoApplicationSuite #FacilitiesManagement"}

EP["sections"] = [
 {"id": "00", "chapter": "Title", "narration": f"{TRACK}, topic twenty-two. SFG20, the UK planned maintenance standard, in CAFM and EAM systems.",
  "visual": {"kind": "title", "kicker": f"SCAITECHS Academy · {TRACK} · Topic {TOPIC}", "title": TITLE, "subtitle": cx.SUBTITLE},
  "notes": "Title card (house style): Academy track and topic number, title, company."},

 {"id": "01", "chapter": "Three Questions Every Plan Answers", "bar": "Three questions", "narration":
  "Every planned maintenance programme answers three questions. Which assets? What work? How often? "
  "The asset register answers the first. The other two are where the arguments start. "
  "Without a shared reference, every contractor and every in-house team writes its own answers. Tenders can't be compared. "
  "Audits become debates about what good looks like. In the UK built environment, the most widely used shared reference is SFG20. "
  "Here: what it is, how it classifies work, how it gets into MRI Evolution and Maximo Application Suite, and how to adopt it without the usual mistakes. "
  "One point before we begin. SFG20 is a licensed, subscription product. We describe it from its publisher's public material, and we don't show any of its schedules.",
  "visual": {"kind": "multi", "scenes": [
     cards("Three Questions", [
       ("Which assets?", "The asset register answers this", "Which assets", "blue"),
       ("What work?", "Where the arguments start", "What work", "amber"),
       ("How often?", "Where the arguments start", "How often", "amber")], end="Without a shared reference"),
     cards("Without a Shared Reference", [
       ("Bidder A: quarterly", "", "every contractor and every in-house team", "blue"),
       ("Bidder B: annual", "", "Tenders can't be compared", "blue"),
       ("Bidder C: statutory tests excluded", "", "Audits become debates", "red")], cols=3,
       start="Without a shared reference", end="One point before we begin"),
     cards("A Licensed Product", [
       ("SFG20 is licensed, by subscription", "Described from public material only. No schedules are shown", "SFG20 is a licensed", "amber")], cols=1,
       start="One point before we begin")]}},

 {"id": "02", "chapter": "What SFG20 Is, and Is Not", "bar": "What it is", "narration":
  "According to its own FAQ, SFG20 was created in 1990, and its parent organisation is BESA, the Building Engineering Services Association. "
  "It's a library of maintenance schedules. Each schedule covers a type of asset or system, and lists the tasks, frequencies and timings to maintain it. "
  "The publisher quotes its size in different ways on different pages, so quote the figure that applies to your licence. "
  "There are also specialist sets, such as building fabric, catering and security. "
  "And here's what it isn't. It isn't a CAFM system. It says what work is needed. Your CAFM or EAM system plans it, issues it, and records the evidence. "
  "The two connect through integration. "
  "A question we often hear: so I still need the CAFM system, even if I buy the standard? "
  "Yes. The standard is the specification. The system is where the work actually happens, and where you prove it happened.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "A Library of Maintenance Schedules", "end": "And here's what it isn't",
      "note": "Source: SFG20 public FAQ and 'What is SFG20' page. Check the figures for your licence.", "nodes": [
       N("1990", "SFG20 created", "created in 1990", "blue"),
       N("BESA", "Building Engineering Services Association", "its parent organisation is BESA"),
       N("Schedules", "Per asset or system type: tasks, frequencies, timings", "Each schedule covers a type of asset"),
       N("Size", "Quoted differently on different pages", "quote the figure that applies to your licence", "amber")]},
     {"kind": "code2", "heading": "Specification and System", "start": "And here's what it isn't", "end": "A question we often hear",
      "left": {"title": "SFG20", "rows": [N("What work is needed", "The specification", "It says what work is needed", "blue")]},
      "right": {"title": "CAFM or EAM system", "rows": [
        N("Plans, issues, records the evidence", "Where the work happens", "Your CAFM or EAM system plans it", "green"),
        N("Connected through integration", "API", "The two connect through integration")]}},
     ask("So I still need the CAFM system, even if I buy the standard?", "A question we often hear", start="A question we often hear",
         end="The standard is the specification"),
     cards("Yes", [("The standard is the specification", "The system is where you prove the work happened", "The standard is the specification", "green")],
           cols=1, start="The standard is the specification")]}},

 {"id": "03", "chapter": "Four Colours of Criticality", "bar": "Four colours", "narration":
  "The idea that makes SFG20 more than a checklist is criticality. The publisher's FAQ describes four colours. "
  "Red: statutory or legal tasks. Pink: mandatory and business critical, for sector or organisation compliance. "
  "Amber: optimal, function-critical and best practice. Green: discretionary, non-critical work. "
  "That turns budget conversations into risk conversations. In this synthetic example, a team saves sixteen hundred hours a year, about thirteen percent, "
  "by reducing only discretionary work. Red, pink and amber are untouched, and the decision is recorded. "
  "A question we often hear: compared with what? "
  "With the usual alternative: a cut across everything, where nobody knows which statutory test quietly slipped. "
  "A word on statutory. Whether a duty applies depends on the building, its use and the people exposed, so a competent person confirms it. "
  "Some intervals come from a written scheme, not a fixed frequency. And statutory work needs evidence: who, when, what result. "
  "In the system, that means compulsory steps, compulsory documents and retained history, with statutory work as its own stream, "
  "its own escalation, and no deferral without a documented decision.",
  "visual": {"kind": "multi", "scenes": [
     cards("Four Colours (Publisher's Public Descriptions)", [
       ("Red", "Statutory or legal", "Red: statutory", "red"),
       ("Pink", "Mandatory, business critical", "Pink: mandatory", "red"),
       ("Amber", "Optimal, best practice", "Amber: optimal", "amber"),
       ("Green", "Discretionary", "Green: discretionary", "green")], cols=4, end="That turns budget conversations"),
     {"kind": "window", "title": "Synthetic Budget: Reduce Only Green", "start": "That turns budget conversations", "end": "A question we often hear", "rows": [
       N("Red", "3,200 hours · untouched", "Red, pink and amber are untouched"),
       N("Pink", "1,800 hours · untouched"),
       N("Amber", "4,500 hours · untouched"),
       N("Green", "2,500 hours to 900 hours", "by reducing only discretionary work", "green"),
       N("Total", "12,000 to 10,400 hours: about 13% less", "about thirteen percent", "green")],
      "side": [N("Synthetic figures", "Decision recorded", "the decision is recorded", "amber")]},
     ask("Compared with what?", "A question we often hear", start="A question we often hear", end="With the usual alternative"),
     cards("Statutory Needs Care", [
       ("Depends on circumstances", "A competent person confirms the duty", "a competent person confirms it", "blue"),
       ("Interval may come from a written scheme", "Not always a fixed frequency", "Some intervals come from a written scheme", "amber"),
       ("Needs evidence", "Compulsory steps and documents · own stream · no silent deferral", "statutory work needs evidence", "red")],
       start="With the usual alternative")]}},

 {"id": "04", "chapter": "Facilities-iQ and Updates", "bar": "Facilities-iQ and updates", "narration":
  "The standard is delivered through the publisher's platform, Facilities-iQ. Publicly, it offers the library, tailoring by building, asset or risk, "
  "a matching tool that pairs your asset register with schedules and gives confidence scores, sharing with contractors, and an API for CAFM integration. "
  "In short: it holds the specification, and helps you fit it to your estate. "
  "The publisher cites more than seven hundred updates a year from its technical authoring team. Each one arrives as a notification you compare and approve. "
  "That puts the decision with you, which is the right place for it. Licensing is by subscription, priced by organisation size and product level. "
  "And SFG20's integration page says that connecting to MRI Software needs the Facilities-iQ Professional tier, which includes API access. "
  "Tiers change, so check them when you buy. "
  "A question we often hear: is it worth it for a small organisation? "
  "Not automatically. A single site with simple plant and strong in-house engineers may do well with its own regime. "
  "A multi-site estate, or anyone tendering maintenance, usually gains from a shared standard.",
  "visual": {"kind": "multi", "scenes": [
     cards("Facilities-iQ (Public Description)", [
       ("Library", "", "it offers the library", "blue"),
       ("Tailoring", "By building, asset or risk", "tailoring by building", "blue"),
       ("Matching", "Register to schedules, with confidence scores", "a matching tool", "blue"),
       ("Sharing and API", "Contractors · CAFM integration", "sharing with contractors", "green")], cols=2,
       end="The publisher cites more than seven hundred updates"),
     {"kind": "flow", "heading": "Updates You Approve", "start": "The publisher cites more than seven hundred updates", "end": "A question we often hear",
      "note": "Publisher figures. Tiers change: check when you buy.", "nodes": [
       N("700+ updates a year", "Publisher figure", "more than seven hundred updates", "blue"),
       N("Notification", "", "arrives as a notification"),
       N("Compare and approve", "The decision stays with you", "compare and approve", "green"),
       N("MRI integration", "Facilities-iQ Professional tier, with API access", "Facilities-iQ Professional tier", "amber")]},
     ask("Is it worth it for a small organisation?", "A question we often hear", start="A question we often hear", end="Not automatically"),
     cards("Not Automatically", [
       ("Single site, simple plant", "Its own regime may do well", "A single site with simple plant", "blue"),
       ("Multi-site estate or tendering", "Usually gains from a shared standard", "A multi-site estate", "green")],
       start="Not automatically")]}},

 {"id": "05", "chapter": "Into MRI Evolution and Maximo Application Suite", "bar": "Into the system", "narration":
  "The integration idea is the same in any system. The standard's content becomes your task templates, and your schedules apply them to assets. "
  "In MRI Evolution, that's instruction sets and PPMs. In Maximo Application Suite, job plans and preventive maintenance records. "
  "MRI's public user guide describes an SFG20 module that integrates through Facilities-iQ. "
  "And SFG20's own site describes regimes flowing into MRI Software, with updates reviewed and approved first. "
  "For Maximo Application Suite, we haven't found a public vendor connector equivalent to MRI's module. Teams typically integrate through the API or a partner. "
  "Confirm with the publisher and your integrator. "
  "A question we often hear: what about schedules with tasks at several frequencies? "
  "Both systems handle it. MRI Evolution uses PPM families. Maximo Application Suite uses a job plan sequence on the preventive maintenance record. "
  "Same rule in both: the longer-interval visit must contain the shorter-interval tasks, or the monthly evidence disappears when they coincide. "
  "And map criticality into a field you can report on. Agree it once, apply it through the integration, never by hand. "
  "Then test it: pick ten templates of each colour and check the value that arrived. "
  "If one schedule mixes colours, decide whether to split templates or hold criticality at step level.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "One Idea, Two Systems", "end": "A question we often hear",
      "note": "Maximo Application Suite vendor connector: to confirm.", "rows": [
       N("SFG20 schedule", "MRI Evolution: instruction set  |  Maximo Application Suite: job plan", "In MRI Evolution, that's instruction sets", "blue"),
       N("Applied to assets", "PPM  |  preventive maintenance record", "In Maximo Application Suite, job plans"),
       N("MRI Evolution", "SFG20 module through Facilities-iQ (licensed)", "an SFG20 module", "green"),
       N("Maximo Application Suite", "Through the API or a partner. Connector: to confirm", "Teams typically integrate through the API", "amber")]},
     ask("What about schedules with tasks at several frequencies?", "A question we often hear", start="A question we often hear", end="Both systems handle it"),
     {"kind": "code2", "heading": "Several Frequencies, One Rule", "start": "Both systems handle it", "end": "And map criticality",
      "left": {"title": "MRI Evolution", "rows": [N("PPM families", "", "MRI Evolution uses PPM families", "blue")]},
      "right": {"title": "Maximo Application Suite", "rows": [N("Job plan sequence on the PM record", "", "uses a job plan sequence", "blue")]}},
     cards("Criticality You Can Report On (Invented Codes)", [
       ("Red to STAT", "", "map criticality into a field", "red"),
       ("Pink to MAND", "", "Agree it once", "red"),
       ("Amber to OPT", "", "apply it through the integration", "amber"),
       ("Green to DISC", "Test ten templates of each colour", "pick ten templates of each colour", "green")], cols=2,
       start="And map criticality")]}},

 {"id": "06", "chapter": "Adopting It: Register, Matching, Tailoring", "bar": "Adopting it", "narration":
  "Where does the effort really go? Not the licence. The asset register. "
  "In a synthetic register of six thousand assets, high-confidence matches need only a sample check. Medium ones need a review. "
  "Low ones need the asset record fixed first. Altogether, about five working weeks, most of it on the thirty percent with poor data. "
  "Budget for it, and keep the clean register as a lasting benefit. "
  "Then tailor the regime, building by building, with each decision recorded. And keep local content separate from standard content. "
  "Type local changes into integrated templates, and the next update may overwrite them. "
  "In another synthetic example, a school trust with twelve inherited regimes adopted one tailored standard. "
  "For the first time, it could show statutory compliance across every school on a single page, "
  "and its next tender was priced by every bidder against the same regime.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Synthetic Matching: 6,000 Assets", "end": "Then tailor the regime", "rows": [
       N("High confidence", "4,200 · sample check", "high-confidence matches", "green"),
       N("Medium", "1,200 · review", "Medium ones need a review"),
       N("Low", "450 · fix the asset record first", "Low ones need the asset record fixed", "red"),
       N("None", "150"),
       N("Effort", "About five working weeks", "about five working weeks", "amber")]},
     cards("Keep Local Content Separate", [
       ("Licensed standard content", "Updated by the publisher", "keep local content separate", "blue"),
       ("Local content", "Access · permits · manufacturer checks · contract requirements", "Type local changes", "amber")],
       start="Then tailor the regime", end="In another synthetic example"),
     cards("Synthetic: A School Trust", [
       ("Twelve sites, twelve regimes", "One tailored standard", "a school trust", "blue"),
       ("One board report", "Statutory compliance on a single page", "on a single page", "green"),
       ("Comparable tenders", "Every bidder priced the same regime", "priced by every bidder", "green")], cols=3,
       start="In another synthetic example")]}},

 {"id": "07", "chapter": "Contracts, Licences and Governance", "bar": "Contracts and governance", "narration":
  "Maintain to SFG20 is a start, not a scope. In a synthetic tender, five bids all said SFG20 and spread forty percent on price. "
  "Two priced statutory and mandatory only, two added optimal work, and one priced everything. "
  "Reissued with the regime attached, the spread fell below ten percent. "
  "Attach the tailored regime, state its version and which criticalities are in scope, and the comparison becomes real. "
  "A question we often hear: and the licence? Who holds it? "
  "Decide it in the contract: client, contractor or both. Integration needs API access. "
  "Don't copy schedules into spreadsheets, tenders or training material outside your licence terms. "
  "And check what the licence says about content already loaded when a contract ends. "
  "Govern the updates too. A synthetic food manufacturer applied updates automatically, and engineers were overloaded for weeks before anyone knew why. "
  "Name an owner per discipline, assess impact, approve, and brief supervisors before changes go live. "
  "Keep the decision log. When an auditor asks why a frequency changed two years ago, it's the only reliable answer.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Synthetic Tender: Five Bids", "end": "A question we often hear", "nodes": [
       N("All said SFG20", "40% price spread", "spread forty percent on price", "red"),
       N("Different scopes", "Statutory only · plus optimal · everything", "Two priced statutory"),
       N("Regime attached", "Version and criticalities stated", "Reissued with the regime attached", "blue"),
       N("Spread under 10%", "A real comparison", "the spread fell below ten percent", "green")]},
     ask("And the licence? Who holds it?", "A question we often hear", start="A question we often hear", end="Decide it in the contract"),
     {"kind": "check", "heading": "Contract and Licence", "start": "Decide it in the contract", "end": "Govern the updates too", "items": [
       N("Licence holder decided", at="Decide it in the contract"),
       N("API access for integration", at="Integration needs API access"),
       N("No copying outside licence terms", at="Don't copy schedules"),
       N("Loaded content at contract end", at="when a contract ends")]},
     {"kind": "flow", "heading": "Govern Every Update", "start": "Govern the updates too", "nodes": [
       N("Owner per discipline", "", "Name an owner per discipline", "blue"),
       N("Assess impact", "", "assess impact"),
       N("Approve and brief", "Before changes go live", "brief supervisors", "green"),
       N("Decision log", "The auditor's answer", "Keep the decision log", "amber")]}]}},

 {"id": "08", "chapter": "The Checklist", "bar": "Checklist", "narration":
  "The checklist. Licence level agreed, with API access if you integrate. Asset register cleaned. Matches reviewed. Regime tailored, decisions recorded. "
  "Criticality mapped to a reportable field. Multi-frequency work built with families or sequences. Local content kept separate. "
  "Contracts referencing the tailored regime. Statutory work reported on its own. An update owner and a decision log. "
  "A question we often hear: one habit to start with? "
  "Report compliance by colour. The moment red sits on its own line, every other conversation gets easier.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "SFG20 Adoption Checklist", "end": "A question we often hear", "items": [
       N("Licence level, API access", at="Licence level agreed"),
       N("Asset register cleaned", at="Asset register cleaned"),
       N("Matches reviewed", at="Matches reviewed"),
       N("Regime tailored, decisions recorded", at="Regime tailored"),
       N("Criticality in a reportable field", at="Criticality mapped"),
       N("Families or sequences", at="Multi-frequency work"),
       N("Local content separate", at="Local content kept separate"),
       N("Contracts reference the regime", at="Contracts referencing"),
       N("Statutory reported on its own", at="Statutory work reported"),
       N("Update owner and decision log", at="An update owner")]},
     ask("One habit to start with?", "A question we often hear", start="A question we often hear", end="Report compliance by colour"),
     cards("Report Compliance by Colour", [("Put red on its own line", "Every other conversation gets easier", "Report compliance by colour", "red")], cols=1,
           start="Report compliance by colour")]}},

 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Three takeaways. A specification, not a system. Criticality that makes risk visible. Governance for every update. "
  "The voice in this video is AI-generated, and every figure and scenario is synthetic. SFG20 is a licensed product, described here from public material only: "
  "always validate with the publisher, your vendor and your own testing.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     N("A specification, not a system", at="A specification, not a system"),
     N("Criticality makes risk visible", at="Criticality that makes risk visible"),
     N("Govern every update", at="Governance for every update")]}},

 {"id": "99e", "chapter": "Next", "narration":
  "Read the full article, with the mapping tables and the contract checklist, at www.scaitechs.com, in Insights. " + NEXT_SPOKEN +
  " Subscribe to follow the Academy. Thanks for watching.",
  "visual": {"kind": "end", "title": TITLE, "subtitle": "Read the full article at www.scaitechs.com/insights", "next": NEXT},
  "notes": "End card: title, article link, related topics, author block (renderer). SFG20 licensed-product notice in the description."},
]
