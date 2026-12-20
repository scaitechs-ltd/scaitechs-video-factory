# SCAITECHS Academy new topic NT15: From First Meetings to Feasibility. Narration = captions.
# Source: NT15 article v1.0 and long-video script v1.0 (Drive NEW_TOPICS_Dec2026). Presenter-free narration:
# presenter and challenger lines are spoken by the narrator; challenger questions shown as cards. Generic method; synthetic examples only.
import series
import series_cafm_extra as cx
from series_evom import cards

CODE = "NT15"
AREA = "Area 2 - Solution Architecture, Migration and Modernisation (Alan)"
THEME = "maximo"
TRACK = "Contract Mobilisation and Data Gathering"
TITLE = "From First Meetings to Feasibility: How Our Engagements Start"
cx.SERIES[CODE] = {"label": TRACK, "count": 1, "presenter": "auto", "folder": "nt"}
cx.TITLES[CODE] = {1: TITLE}
_PRE = [(r"\bNDA\b", '<sub alias="N D A">NDA</sub>'), (r"\bICO\b", '<sub alias="I C O">ICO</sub>'),
        (r"\bRAID\b", '<sub alias="raid">RAID</sub>'),
        (r"\bSQL\b(?! [Ss][Ee][Rr][Vv][Ee][Rr])", '<sub alias="sequel">SQL</sub>')]
if not getattr(series, "_nt15_extended", False):
    series.SUBS[:0] = _PRE; series._nt15_extended = True


def q(text, anchor):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor)


EP = cx.ep_meta(CODE, 1, "NT15 article v1.0 'From First Meetings to Feasibility: How Our Engagements Start' and long-video script v1.0 (SCAITECHS Academy)", version="1.0")
EP.update({"name": "NT15_v1.0", "narration": "NT15_Narration_v1.0", "date": "20 December 2026",
           "series_line": f"SCAITECHS Academy · {TRACK}.",
           "summary": "A generic six-stage method for the start of an asset management engagement: the first conversation, ground rules before data, "
                      "discovery, sampling, feasibility in five dimensions, and a recorded decision with a readiness checklist. Synthetic examples only.",
           "article_url": "https://www.scaitechs.com/insights",
           "tags": "#SolutionArchitecture #Feasibility #IBMMaximo #DataMigration #AssetManagement #CAFM"})
EP["sections"] = [
 {"id": "00", "chapter": "Title", "narration": f"{TRACK}. From first meetings to feasibility, and how our engagements start.",
  "visual": {"kind": "title", "kicker": f"SCAITECHS Academy · {TRACK}", "title": TITLE, "subtitle": cx.SUBTITLE}},
 {"id": "01", "chapter": "The First Four Weeks", "bar": "The first four weeks", "narration":
  "Most troubled asset management projects don't fail during build. They fail at the start, quietly, when a few assumptions go unchallenged. "
  "The data is mostly clean. The interface only sends work orders. The process is agreed. The system has hardly been customised. "
  "By the time anyone tests these, the plan, the budget and the team are already fixed around them. "
  "This episode walks through a generic six-stage method, from the first conversation to a feasibility decision. Every example is synthetic. "
  "The aim is simple: replace assumptions with evidence, before anyone commits to a plan built on them.",
  "visual": {"kind": "multi", "scenes": [
     cards("Four Assumptions Nobody Tested", [
       ("\"The data is mostly clean.\"", "", "The data is mostly clean", "amber"),
       ("\"It only sends work orders.\"", "", "The interface only sends work orders", "amber"),
       ("\"The process is agreed.\"", "", "The process is agreed", "amber"),
       ("\"We've hardly customised it.\"", "", "hardly been customised", "amber")], cols=2,
       end="This episode walks through"),
     {"kind": "flow", "heading": "Six Stages", "start": "This episode walks through", "nodes": [
       {"t": "First conversation", "at": "a generic six-stage method"},
       {"t": "Ground rules", "at": "a generic six-stage method"},
       {"t": "Discovery", "at": "from the first conversation"},
       {"t": "Sampling", "at": "from the first conversation"},
       {"t": "Feasibility", "at": "to a feasibility decision"},
       {"t": "Decision and readiness", "s": "green", "at": "replace assumptions with evidence"}]}]}},
 {"id": "02", "chapter": "The First Conversation", "bar": "The first conversation", "narration":
  "The first meeting isn't a sales pitch, and it isn't a requirements workshop. It has four goals. "
  "The problem in the organisation's own words. The trigger and the deadline. The people who decide, and the people who'll live with the result. "
  "And what's been tried before, because earlier reports are often the richest source of truth. "
  "The questions matter. \"Is your data clean?\" always gets \"mostly\". "
  "Ask instead: when did someone last count the assets in a building and compare with the system? "
  "\"Do you have integrations?\" gets \"a few\". Ask: which systems would stop working if this one was switched off for a day? "
  "If a previous attempt was abandoned, find out why, and talk to the people who were involved. The same obstacles are likely to be waiting. "
  "A question we often hear: and the deadline? Everyone says it's fixed. "
  "Ask what happens on the day after the deadline if nothing has changed. A support end date or a regulation is hard. A budget milestone is softer. "
  "End with a written summary the same day. And if it's not a problem that needs outside help, say so. "
  "A clear no in week one beats a reluctant yes that unravels in month three.",
  "visual": {"kind": "multi", "scenes": [
     cards("Four Goals for the First Meeting", [
       ("The problem, in their words", "", "The problem in the organisation's own words", "blue"),
       ("The trigger and deadline", "", "The trigger and the deadline"),
       ("Who decides, who lives with it", "", "The people who decide"),
       ("What was tried before", "Earlier reports are rich sources", "what's been tried before", "green")], cols=2,
       end="The questions matter"),
     {"kind": "window", "title": "Weak question  vs  strong question", "start": "The questions matter", "end": "A question we often hear", "rows": [
       {"t": "\"Is your data clean?\"", "b": "When did someone last count the assets in a building and compare?", "s": "green", "at": "Ask instead"},
       {"t": "\"Do you have integrations?\"", "b": "Which systems stop if this one is off for a day?", "s": "green", "at": "Ask: which systems"},
       {"t": "\"Was this tried before?\"", "b": "Why was it abandoned? Who was involved?", "s": "amber", "at": "If a previous attempt was abandoned"}]},
     q("And the deadline? Everyone says it's fixed.", "A question we often hear"),
     cards("Hard or Soft Deadline?", [
       ("Hard", "Support end date · regulation", "A support end date", "red"),
       ("Softer", "Budget milestone", "A budget milestone is softer", "amber"),
       ("A clear no in week one", "Beats a reluctant yes that unravels", "A clear no in week one", "green")],
       start="Ask what happens")]}},
 {"id": "03", "chapter": "Ground Rules Before Data", "bar": "Ground rules", "narration":
  "Nothing technical happens until the ground rules are agreed. First, a mutual confidentiality agreement, an NDA, before any non-public information changes hands. "
  "Second, data protection. Asset data often holds personal data: technicians, requesters, contact details. "
  "Under UK GDPR, a supplier processing that data for an organisation is usually a processor, and a written contract with specific terms is needed. "
  "The ICO publishes guidance on this. It's general guidance, not legal advice; the organisation's own data protection officer confirms what applies. "
  "In practice, minimise. Ask for samples with personal fields removed. Prefer analysing data in place. Agree when samples will be deleted, and confirm it. "
  "Compare a vague request, \"send us your asset data\", with a specific one: one site, named tables, personal fields removed, encrypted storage, deleted within thirty days. "
  "Third, access. Request accounts on day one. Access lead times are the most common reason discovery stalls. "
  "A question we often hear: doesn't all this slow the start down? "
  "It takes days, not weeks, and it protects both sides. Receiving data without agreements damages trust far more than a short wait. "
  "And the access requests run in parallel with the first workshops.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Three Ground Rules", "end": "In practice, minimise", "items": [
       {"t": "Confidentiality: a mutual NDA", "at": "a mutual confidentiality agreement"},
       {"t": "Data protection: processor terms in writing (UK GDPR)", "at": "Second, data protection"},
       {"t": "Access and roles: requested on day one", "at": "Third, access"}]},
     {"kind": "window", "title": "Vague request  vs  specific request", "start": "In practice, minimise", "end": "A question we often hear", "rows": [
       {"t": "Vague", "b": "\"Please send us your asset data.\"", "s": "red", "at": "Compare a vague request"},
       {"t": "Specific", "b": "One site · named tables · personal fields removed · encrypted · deleted within 30 days", "s": "green", "at": "with a specific one"}],
      "side": [{"t": "General guidance", "b": "Not legal advice", "s": "amber", "at": "It's general guidance"}]},
     q("Doesn't all this slow the start down?", "A question we often hear")]}},
 {"id": "04", "chapter": "Discovery", "bar": "Discovery", "narration":
  "Discovery looks at the current state through four lenses: business process, data, technology, and organisation and change. "
  "Each gets its own workshops or interviews. "
  "The rule for every workshop: show me, don't tell me. Real screens, real reports, real spreadsheets. And the people who do the work, not only their managers. "
  "In a synthetic example, the process document showed five clean statuses. Walking through ten real jobs on screen told a different story. "
  "Emergency jobs skipped approval. Status dates reflected data entry, not site arrival. Two sites used an unofficial status hidden in free text. "
  "And closure was a monthly bulk update. Every one of those findings changes the migration design and the reporting. "
  "A question we often hear: who should be in the room? "
  "Planners, supervisors and a few technicians, as well as managers. Then build a stakeholder map: what each person needs, what they fear, and who they listen to. "
  "The riskiest stakeholder is often the one nobody invited.",
  "visual": {"kind": "multi", "scenes": [
     cards("Four Lenses, One Rule", [
       ("Process", "", "business process", "blue"), ("Data", "", "data, technology"),
       ("Technology", "", "data, technology"), ("Organisation and change", "", "organisation and change"),
       ("Show me, don't tell me", "Real screens, reports, spreadsheets", "show me, don't tell me", "green")], cols=2,
       end="In a synthetic example"),
     {"kind": "window", "title": "Synthetic example: documented vs real job lifecycle", "start": "In a synthetic example", "end": "A question we often hear", "rows": [
       {"t": "Documented", "b": "Five clean statuses", "s": "blue", "at": "five clean statuses"},
       {"t": "Emergency jobs", "b": "Skip approval", "s": "red", "at": "Emergency jobs skipped approval"},
       {"t": "Status dates", "b": "Data entry, not site arrival", "s": "red", "at": "Status dates reflected data entry"},
       {"t": "Hidden status", "b": "Unofficial status in free text at two sites", "s": "red", "at": "an unofficial status"},
       {"t": "Closure", "b": "Monthly bulk update", "s": "amber", "at": "closure was a monthly bulk update"}]},
     q("Who should be in the room?", "A question we often hear")]}},
 {"id": "05", "chapter": "Sampling", "bar": "Sampling", "narration":
  "Workshops tell you what people believe. Samples tell you what's true. "
  "Take one representative site: the asset register and hierarchy, twelve months of work history, the active maintenance plans, "
  "the configuration metadata, and the interface list with real message samples. "
  "Profile every table: row counts, null rates, distinct values, patterns and broken references. "
  "Simple, portable SQL does most of it, on DB2, ORACLE or SQL SERVER. "
  "In a synthetic profile of eight thousand four hundred assets, six point two per cent had no location, "
  "and fourteen per cent were operating with no work in five years: possible ghost assets. "
  "Each finding gets a severity, an owner and a treatment. That profile becomes the evidence for feasibility. "
  "For platform moves, sample the configuration too: custom objects and attributes, automation scripts, Java classes, modified applications, "
  "workflows, saved queries, integrations and reports.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Sample One Representative Site", "end": "In a synthetic profile", "items": [
       {"t": "Asset register and hierarchy", "at": "the asset register and hierarchy"},
       {"t": "Twelve months of work history", "at": "twelve months of work history"},
       {"t": "Active maintenance plans", "at": "the active maintenance plans"},
       {"t": "Configuration metadata", "at": "the configuration metadata"},
       {"t": "Interfaces with real message samples", "at": "the interface list"},
       {"t": "Portable SQL: DB2, ORACLE, SQL SERVER", "at": "Simple, portable SQL"}]},
     {"kind": "window", "title": "Synthetic data quality profile: 8,400 assets", "start": "In a synthetic profile", "rows": [
       {"t": "No location", "b": "6.2%", "s": "red", "at": "six point two per cent"},
       {"t": "Duplicate serial numbers", "b": "1.1%", "s": "amber", "at": "In a synthetic profile"},
       {"t": "Manufacturer missing", "b": "38%", "s": "amber", "at": "In a synthetic profile"},
       {"t": "Operating, no work in five years", "b": "14%: possible ghost assets", "s": "red", "at": "possible ghost assets"},
       {"t": "Each finding", "b": "Severity · owner · treatment", "s": "green", "at": "Each finding gets a severity"}],
      "side": [{"t": "Platform moves", "b": "Sample the configuration too", "s": "blue", "at": "For platform moves"}]}]}},
 {"id": "06", "chapter": "Feasibility in Five Dimensions", "bar": "Feasibility", "narration":
  "Feasibility isn't one question, it's five: technical, data, organisational, schedule, and commercial and risk. "
  "We rate each from one to five, with a justification and a piece of evidence. "
  "The arithmetic doesn't matter. What matters is that a two must come with a credible treatment, or the option must change. "
  "So a good report offers options. The option as originally imagined, with its risks stated honestly. A phased option. "
  "And a preparatory option, such as data clean-up before the main project. "
  "A question we often hear: what does a useless conclusion look like? "
  "\"Feasible, subject to data quality.\" Nobody can act on that. A useful one names the condition, the owner, the effort, the date, and the fallback if it isn't met. "
  "Keep a RAID log from discovery onwards: risks, assumptions, issues and dependencies. Every assumption gets its evidence and a date by which it must be confirmed. "
  "And watch for the red flags: no named data owner, knowledge held by one person, a deadline fixed before the scope was known, "
  "and sites with different processes and no agreed standard. None of them stops a project on its own, but each should change the plan.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Synthetic feasibility scores (1 to 5)", "end": "So a good report offers options", "rows": [
       {"t": "Technical", "b": "4", "s": "green", "at": "technical, data"},
       {"t": "Data", "b": "2: needs a credible treatment", "s": "red", "at": "a two must come with a credible treatment"},
       {"t": "Organisational", "b": "3", "at": "organisational, schedule"},
       {"t": "Schedule", "b": "2", "s": "red", "at": "organisational, schedule"},
       {"t": "Commercial and risk", "b": "3", "at": "commercial and risk"}]},
     cards("Options, Not One Answer", [
       ("As imagined", "Risks stated honestly", "The option as originally imagined", "blue"),
       ("Phased", "", "A phased option"),
       ("Preparatory", "Data clean-up first", "a preparatory option", "green")],
       start="So a good report offers options", end="A question we often hear"),
     {"kind": "window", "title": "Weak conclusion  vs  useful conclusion", "start": "A question we often hear", "end": "And watch for the red flags", "rows": [
       {"t": "Weak", "b": "\"Feasible, subject to data quality.\"", "s": "red", "at": "Nobody can act on that"},
       {"t": "Useful", "b": "Condition · owner · effort · date · fallback", "s": "green", "at": "A useful one names the condition"},
       {"t": "RAID log", "b": "Every assumption: evidence and a confirm-by date", "at": "Keep a RAID log"}]},
     cards("Red Flags", [
       ("No named data owner", "", "no named data owner", "red"), ("Knowledge in one head", "", "knowledge held by one person", "red"),
       ("Deadline before scope", "", "a deadline fixed before the scope", "amber"), ("Sites with different processes", "", "sites with different processes", "amber")],
       cols=2, start="And watch for the red flags")]}},
 {"id": "07", "chapter": "Decision and Readiness", "bar": "Decision and readiness", "narration":
  "The feasibility report goes to the sponsor in one meeting, and the meeting ends with a recorded decision: which option, which conditions, and who owns each one. "
  "Then a readiness checklist turns the decision into preconditions. A named sponsor, and data owners with real time allocated. "
  "Environments and access. Governance. Data protection terms for delivery. A scope baseline, including what's out of scope. "
  "And acceptance criteria for the first milestone. "
  "A question we often hear: isn't that just paperwork? "
  "Projects that start without it spend their first month creating it, while the plan assumes progress. "
  "Hand everything over: notes, maps, profiles, the report and the decision. Nothing should live only in someone's memory. "
  "And close the loop on data. Delete or return every discovery sample as agreed, and confirm it in writing. It's a small step that builds trust for everything that follows.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Readiness Checklist", "end": "A question we often hear", "items": [
       {"t": "Recorded decision: option, conditions, owners", "at": "a recorded decision"},
       {"t": "Named sponsor and data owners with time", "at": "A named sponsor"},
       {"t": "Environments and access", "at": "Environments and access"},
       {"t": "Governance and data protection terms", "at": "Governance"},
       {"t": "Scope baseline, including out of scope", "at": "A scope baseline"},
       {"t": "Acceptance criteria for the first milestone", "at": "acceptance criteria"}]},
     q("Isn't that just paperwork?", "A question we often hear"),
     cards("Close the Loop", [
       ("Hand everything over", "Nothing lives only in someone's memory", "Hand everything over", "blue"),
       ("Delete or return samples", "Confirm it in writing", "Delete or return every discovery sample", "green")],
       start="Hand everything over")]}},
 {"id": "08", "chapter": "Three Short Stories", "bar": "Three short stories", "narration":
  "Three short synthetic stories. A port operator needed a new platform in six months because support was ending. "
  "One question revealed a further year of support was available; the six-month date was a budget milestone. "
  "They chose nine months, with time to fix the hierarchy. "
  "A university estates department wanted better reactive maintenance reports. Workshops with planners found an unofficial awaiting-access status hidden in long descriptions, "
  "and a year of history confirmed it in nearly a fifth of jobs at two campuses. Fix the status first, then build the reports. "
  "And a retail chain called its data mostly clean. A profile of one region found twenty-three per cent of assets without a reliable location. "
  "They chose the preparatory option: twelve weeks of validation first. The platform project started on firm ground.",
  "visual": {"kind": "cards", "heading": "Three Synthetic Stories", "items": [
     {"t": "A port operator: the deadline that wasn't", "b": "Six months became nine; time to fix the hierarchy", "s": "blue", "at": "A port operator"},
     {"t": "A university estates department: the hidden status", "b": "Nearly a fifth of jobs at two campuses", "s": "amber", "at": "A university estates department"},
     {"t": "A retail chain: mostly clean data", "b": "23% of assets without a reliable location", "s": "green", "at": "a retail chain"}]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Three ideas to take away. Evidence over opinion. Ground rules before data. And options with conditions and owners, not a single hopeful answer. "
  "The voice in this video is synthetic, every example is invented, and nothing here is legal advice.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Evidence over opinion", "at": "Evidence over opinion"},
     {"t": "Ground rules before data", "at": "Ground rules before data"},
     {"t": "Options, conditions, owners", "at": "options with conditions and owners"}]}},
 {"id": "99e", "chapter": "Next", "narration":
  "Read the full article and checklist at www.scaitechs.com, in the SCAITECHS Academy. "
  "Next: pre-migration discovery and data health checks, and gathering Maximo master data and metadata. Subscribe to follow the Academy. Thanks for watching.",
  "visual": {"kind": "end", "title": TITLE, "subtitle": "Read the full article at www.scaitechs.com", "next": "Gathering Maximo Master Data and Metadata"}},
]
