# SCAITECHS Academy, Reporting and Analytics, Topic 20: Cognos vs Power BI. Narration = captions.
# Source: NT20 long-video script v1.0 and article v1.0 "Cognos vs Power BI" (Drive NEW_TOPICS_Dec2026).
# Presenter-free narration (house v2 pattern): presenter lines are spoken by the narrator; challenger questions are
# spoken by the narrator and shown as a card. Synthetic examples only. Licensing lines to confirm against vendor pages.
import series
import series_cafm_extra as cx

CODE = "NT20"
TOPIC = 20
TRACK = "Reporting and Analytics"
TITLE = "Cognos vs Power BI: Choosing a Reporting Platform for Maximo and CAFM"
NEXT = "Topic 21: Migrating BIRT Reports to Power BI and SQL Server Reporting Services"
NEXT_SPOKEN = "Next in the track, topic twenty-one: migrating BIRT reports to Power BI and SQL Server Reporting Services."
AREA = "3 - Data, Analytics and Reporting"
THEME = "powerbi"
SLUG = "insights-academy-nt20-cognos-vs-power-bi"

cx.SERIES[CODE] = {"label": "SCAITECHS Academy: " + TRACK, "count": 1, "presenter": "F3", "folder": "nt"}  # female house voice (scripts ask for a calm British female narrator)
cx.TITLES[CODE] = {1: TITLE}

PRE = [
    (r"\bSQL S(?:erver|ERVER)\b", '<sub alias="sequel server">SQL SERVER</sub>'),  # v1.1: Kokoro read "SQL Server" letter by letter (Gemini review)
    (r"\bMicrosoft 365\b", '<sub alias="Microsoft three six five">Microsoft 365</sub>'),
    (r"\bUSERELATIONSHIP\b", '<sub alias="use relationship">USERELATIONSHIP</sub>'),
    (r"\bUSERPRINCIPALNAME\b", '<sub alias="user principal name">USERPRINCIPALNAME</sub>'),
    (r"\bDirectQuery\b", '<sub alias="direct query">DirectQuery</sub>'),
    (r"\bDAX\b", '<sub alias="dax">DAX</sub>'),
    (r"\bSSRS\b", '<sub alias="S S R S">SSRS</sub>'),
    (r"\bRDL\b", '<sub alias="R D L">RDL</sub>'),
    (r"\bPBIX\b", '<sub alias="P B I X">PBIX</sub>'),
    (r"\bIIF\b", '<sub alias="I I F">IIF</sub>'),
    (r"\bF64\b", '<sub alias="F sixty-four">F64</sub>'),
    (r"\bP1\b", '<sub alias="P one">P1</sub>'),
    (r"\bPDFs\b", '<sub alias="P D Fs">PDFs</sub>'),
    (r"\bPDF\b", '<sub alias="P D F">PDF</sub>'),
    (r"\bRLS\b", '<sub alias="R L S">RLS</sub>'),
]
if not getattr(series, "_ntF_extended", False):
    series.SUBS[:0] = PRE
    series._ntF_extended = True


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


EP = {"code": CODE, "n": 1, "name": f"NT{TOPIC}_v1.1", "narration": f"NT{TOPIC}_Narration_v1.1", "version": "1.1",
      "date": "20 December 2026", "title": TITLE, "series_line": f"SCAITECHS Academy, {TRACK}, Topic {TOPIC}.",
      "source": "SCAITECHS Academy new topic NT20, long-video script v1.0 and article v1.0 'Cognos vs Power BI' (scaitechs.com, Insights)",
      "hold": 20.0,
      "summary": "Cognos or Power BI for Maximo and CAFM reporting? The real questions behind the choice: where the data lives, who owns the model, "
                 "how reports reach people, five-year cost and skills. One synthetic dashboard built both ways, the PDF problem, licensing "
                 "surprises, three synthetic scenarios and a decision checklist.",
      "article_url": "https://www.scaitechs.com/" + SLUG,
      "tags": "#PowerBI #Cognos #IBMMaximo #CAFM #Reporting #DataAnalytics #AssetManagement"}

EP["sections"] = [
 {"id": "00", "chapter": "Title", "narration": f"{TRACK}, topic twenty. Cognos versus Power BI: choosing a reporting platform for Maximo and CAFM.",
  "visual": {"kind": "title", "kicker": f"SCAITECHS Academy · {TRACK} · Topic {TOPIC}", "title": TITLE, "subtitle": cx.SUBTITLE},
  "notes": "Title card (house style): Academy track and topic number, title, company."},

 {"id": "01", "chapter": "The Question Behind the Question", "bar": "The real question", "narration":
  "When a maintenance team asks, Cognos or Power BI, it's rarely asking about charts. Both draw a bar chart. Both filter by site. Both export to PDF. "
  "The real questions are where the data lives, who builds and owns the model, how reports reach hundreds of people, what licences cost over five years, "
  "and which skills you can hire and keep. "
  "For Maximo there's a twist. IBM positions Cognos Analytics as the enterprise reporting companion to Maximo. "
  "Microsoft Power BI is usually already in the building, because finance, HR and the board use it with Microsoft 365. Maintenance teams sit between the two. "
  "A question we often hear: so which one wins? "
  "It depends on things you can actually measure: data, people, distribution and cost. Let's go through them.",
  "visual": {"kind": "multi", "scenes": [
     cards("Five Real Questions", [
       ("Where does the data live?", "", "where the data lives", "blue"),
       ("Who owns the model?", "", "who builds and owns the model", "blue"),
       ("How do reports reach people?", "", "how reports reach hundreds of people", "blue"),
       ("Five-year cost?", "", "what licences cost over five years", "amber"),
       ("Which skills can we hire?", "", "which skills you can hire", "green")], end="For Maximo there's a twist"),
     cards("Two Platforms, One Estate", [
       ("IBM Cognos Analytics", "Enterprise reporting companion to Maximo", "IBM positions Cognos Analytics", "blue"),
       ("Microsoft Power BI", "Already used by finance, HR and the board", "Microsoft Power BI is usually already", "amber"),
       ("Maintenance teams", "Sit between the two", "Maintenance teams sit between", "green")],
       start="For Maximo there's a twist", end="A question we often hear"),
     ask("So which one wins?", "A question we often hear", start="A question we often hear")]}},

 {"id": "02", "chapter": "Two Platforms in Brief", "bar": "Two platforms", "narration":
  "Cognos brings authored reports with precise layout, dashboards and stories, a governed model through packages or data modules, and mature scheduling and bursting. "
  "It runs on premises, in containers, or as IBM's cloud service. From Maximo Manage 9.0, IBM documents that you can use your own licence of Cognos Analytics 12. "
  "Power BI brings Desktop for models and interactive reports, the service for sharing and security, paginated reports for print-ready output, "
  "Report Server for on-premises hosting, and a gateway to reach databases inside your network. "
  "Power BI is licensed per user, with Pro or Premium Per User, or per capacity through Microsoft Fabric. "
  "Microsoft's guidance says free-licence users can view content only on F64 or P1 capacity and above. Check that against your own agreement. "
  "A question we often hear: and the AI features everyone's asking about? "
  "Both now offer AI assistance: an assistant in recent Cognos releases, and Copilot in Power BI, with capacity and tenant settings. "
  "Treat both as accelerators on a good model, never as a substitute for one.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Two Platforms in Brief", "end": "Power BI is licensed per user",
      "left": {"title": "IBM Cognos Analytics", "rows": [
        N("Authored reports, dashboards, stories", "Precise layout", "authored reports with precise layout", "blue"),
        N("Packages or data modules", "A governed model", "a governed model"),
        N("Scheduling and bursting", "Mature", "mature scheduling and bursting"),
        N("On premises, containers or cloud", "Own licence of Cognos Analytics 12 from Manage 9.0", "IBM documents that you can use")]},
      "right": {"title": "Microsoft Power BI", "rows": [
        N("Desktop", "Models and interactive reports", "Power BI brings Desktop", "amber"),
        N("Service", "Sharing and security", "the service for sharing"),
        N("Paginated reports", "Print-ready output", "paginated reports for print-ready output"),
        N("Report Server and gateway", "On premises · data inside your network", "Report Server for on-premises hosting")]}},
     cards("Licences, in Short", [
       ("Per user", "Pro or Premium Per User", "licensed per user", "blue"),
       ("Per capacity", "Microsoft Fabric", "per capacity through Microsoft Fabric", "blue"),
       ("Free viewers", "F64 or P1 and above (Microsoft guidance). Confirm for your agreement", "free-licence users can view", "amber")],
       start="Power BI is licensed per user", end="A question we often hear"),
     ask("And the AI features everyone's asking about?", "A question we often hear", start="A question we often hear", end="Both now offer AI assistance"),
     cards("AI Assistance", [
       ("Cognos assistant", "Recent releases", "an assistant in recent Cognos releases", "blue"),
       ("Copilot in Power BI", "Capacity and tenant settings", "Copilot in Power BI", "amber"),
       ("An accelerator, not a substitute", "Needs a good model underneath", "never as a substitute", "green")],
       start="Both now offer AI assistance")]}},

 {"id": "03", "chapter": "Getting to the EAM Data", "bar": "Getting to the data", "narration":
  "Maximo and most CAFM systems keep their data in DB2, ORACLE or SQL SERVER. Both tools can query that directly. Neither should, at scale. "
  "Every dashboard click on a live transactional schema is a query your users pay for. "
  "Power BI offers import, where data is copied into an in-memory model and refreshed on a schedule, and DirectQuery, where every visual queries the source. "
  "For EAM, import from a replica or a warehouse is the safe default. "
  "And whichever tool you choose, don't mirror the EAM schema. A Maximo work order carries well over a hundred attributes, with status history, labour and costs in other tables. "
  "Present a star: a work order fact, a status change fact, and dimensions for asset, location, date and vendor. "
  "A thin reporting view, owned by the database team, protects both tools from schema detail. "
  "And remember that status values can be synonyms. Map them in the view, or a site using its own complete status quietly drops out. "
  "A question we often hear: what about the backlog last month, when the view only shows today? "
  "Current status can't tell you what was open at the end of last month. Build a nightly snapshot table, or a status change fact from the status history, "
  "and print the as-of time on every page. Many disputes about numbers turn out to be disputes about refresh time.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "From the EAM Database to Both Tools", "end": "don't mirror the EAM schema", "nodes": [
       N("EAM database", "DB2 · ORACLE · SQL SERVER", "keep their data in DB2", "blue"),
       N("Not straight from production", "Every click is a query", "Every dashboard click", "red"),
       N("Import or DirectQuery", "Copied and refreshed · or live", "Power BI offers import"),
       N("Replica or warehouse", "The safe default", "import from a replica or a warehouse", "green")]},
     cards("A Star, Not a Mirror", [
       ("Fact: work order", "", "a work order fact", "blue"),
       ("Fact: status change", "", "a status change fact", "blue"),
       ("Dimensions", "Asset · location · date · vendor", "dimensions for asset, location, date and vendor", "blue"),
       ("Thin reporting view", "Owned by the database team", "A thin reporting view", "green"),
       ("Map status synonyms", "Or a site quietly drops out", "status values can be synonyms", "amber")],
       start="don't mirror the EAM schema", end="A question we often hear"),
     ask("What about the backlog last month, when the view only shows today?", "A question we often hear",
         start="A question we often hear", end="Build a nightly snapshot table"),
     cards("History Needs Its Own Table", [
       ("Nightly snapshot", "What was open, when", "Build a nightly snapshot table", "blue"),
       ("Status change fact", "From the status history", "or a status change fact", "blue"),
       ("As-of time on every page", "Most disputes are about refresh time", "print the as-of time", "green")],
       start="Build a nightly snapshot table")]}},

 {"id": "04", "chapter": "One Dashboard, Two Builds", "bar": "One dashboard, two builds", "narration":
  "Let's build one synthetic dashboard both ways: planned maintenance compliance, reactive response and backlog, by region and contractor, "
  "with a monthly PDF for every contractor. "
  "First, definitions, written down and signed off before any tool opens. What counts as due. What counts as on time. Whether cancelled work is excluded. "
  "Everything after that just implements them. "
  "In Power BI, each definition becomes a DAX measure. Look at USERELATIONSHIP. A work order has several dates: reported, target and actual finish. "
  "Only one can drive the date table at a time, so every measure must say which date it means. "
  "Row-level security limits each contractor to their own rows. The contractor PDFs come from a paginated report on the same model, with a vendor parameter and a subscription. "
  "In Cognos, the same definitions become calculations in a data module. Data security restricts contractor users. "
  "And the PDFs come from an authored report burst by vendor, which Cognos treats as a first-class feature. "
  "A question we often hear: what if the two builds give different numbers? "
  "Then check the definition, not the tool. Which date drove the month? Were cancelled jobs excluded? Were child tasks counted? "
  "In practice, the tool is almost never the cause. And reconcile at the lowest grain, work order by work order, not just the headline percentage. "
  "Two wrong numbers can easily average out to the right one.",
  "visual": {"kind": "multi", "scenes": [
     cards("Synthetic Requirement", [
       ("Monthly facilities dashboard", "PPM compliance · reactive response · backlog · by region and contractor", "Let's build one synthetic dashboard", "blue"),
       ("Contractor PDFs", "One a month for every contractor", "with a monthly PDF", "amber")], end="First, definitions"),
     {"kind": "window", "title": "Definitions First, Signed Off", "start": "First, definitions", "end": "In Power BI, each definition", "rows": [
       N("PPM due", "What counts as due", "What counts as due"),
       N("On time", "What counts as on time", "What counts as on time"),
       N("Cancelled work", "Excluded or not, written down", "Whether cancelled work is excluded", "amber")]},
     {"kind": "code2", "heading": "One Definition, Two Tools", "start": "In Power BI, each definition", "end": "A question we often hear",
      "left": {"title": "Power BI (DAX measures)", "rows": [
        N("PPM Due = CALCULATE([Due], USERELATIONSHIP(Date[Date], WO[TargetFinish]))", "Every measure names its date", "Look at USERELATIONSHIP", "blue"),
        N("Compliance % = DIVIDE([On Time], [PPM Due])", ""),
        N("RLS: Vendor[Login] = USERPRINCIPALNAME()", "Each contractor sees own rows", "Row-level security limits"),
        N("Paginated report + subscription", "Vendor parameter", "a paginated report on the same model")]},
      "right": {"title": "Cognos (data module)", "rows": [
        N("total([On Time]) / nullif(total([Due]), 0)", "Calculation in the data module", "the same definitions become calculations"),
        N("Data security", "Restricts contractor users", "Data security restricts"),
        N("Authored report, burst by vendor", "A first-class feature", "burst by vendor", "green")]}},
     ask("What if the two builds give different numbers?", "A question we often hear", start="A question we often hear", end="Then check the definition"),
     {"kind": "check", "heading": "Check the Definition, Not the Tool", "start": "Then check the definition", "items": [
       N("Which date drove the month?", at="Which date drove the month"),
       N("Cancelled jobs excluded?", at="Were cancelled jobs excluded"),
       N("Child tasks counted?", at="Were child tasks counted"),
       N("Reconcile at the lowest grain", at="reconcile at the lowest grain")]}]}},

 {"id": "05", "chapter": "The PDF Problem", "bar": "The PDF problem", "narration":
  "EAM reporting has a long tail of documents that must be printed, emailed or archived: contractor packs, statutory inspection summaries, asset registers. "
  "This is where the two platforms differ most in practice. "
  "Cognos treats scheduled, burst, paginated output as a core feature. Power BI splits the world: interactive reports in Desktop, paginated reports in Report Builder. "
  "Both are delivered by subscriptions, and some subscription features depend on your licence or capacity. "
  "So count it. If more than a third of your current estate is a PDF to a distribution list, give that a heavy weight in the decision. "
  "And if you're moving from Cognos to Power BI, plan those reports as paginated reports from day one, "
  "not as an afterthought when the first contractor asks where their pack went.",
  "visual": {"kind": "multi", "scenes": [
     cards("The Long Tail of Documents", [
       ("Contractor packs", "", "contractor packs", "blue"),
       ("Statutory inspection summaries", "", "statutory inspection summaries", "amber"),
       ("Asset registers", "", "asset registers", "blue")], end="Cognos treats scheduled"),
     {"kind": "window", "title": "Paginated Output", "start": "Cognos treats scheduled", "end": "So count it", "rows": [
       N("Cognos", "Scheduled, burst, paginated: a core feature", "Cognos treats scheduled", "blue"),
       N("Power BI", "Desktop for interactive · Report Builder for paginated", "Power BI splits the world", "amber"),
       N("Both", "Subscriptions; some features depend on licence or capacity", "Both are delivered by subscriptions")]},
     cards("Count It", [
       ("More than a third is PDF to a list?", "Weigh it heavily", "If more than a third", "amber"),
       ("Moving to Power BI?", "Paginated reports from day one", "plan those reports as paginated reports", "green")],
       start="So count it")]}},

 {"id": "06", "chapter": "Cost and Licensing, Honestly", "bar": "Cost and licensing", "narration":
  "Never compare list prices alone. Build a five-year view: authors, viewers, hosting, connectivity, skills, and what you already own. "
  "Two surprises come up again and again. An organisation counts Power BI as free because its Microsoft licences include Pro, "
  "then finds that four hundred frontline viewers without Pro need capacity. "
  "Another counts Cognos as included with Maximo, then finds the included roles don't cover the authoring it planned. "
  "A question we often hear: and skills? "
  "Power BI skills are broad and easy to hire. Cognos skills are specialist and established. If losing one key person would stop your reporting, that's a cost line too. "
  "One more thing about migration. There's no faithful one-click converter between the two. "
  "Plan a rebuild: model first, then reports, then reconciliation, and move one audience at a time, so nobody ever sees two versions of the same number.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "A Five-Year View", "end": "Two surprises", "items": [
       N("Authors", at="authors,"), N("Viewers", at="viewers,"), N("Hosting", at="hosting,"),
       N("Connectivity", at="connectivity,"), N("Skills", at="skills, and"), N("What you already own", at="what you already own")]},
     cards("Two Surprises", [
       ("'Power BI is free with our licences'", "...until 400 frontline viewers need capacity", "counts Power BI as free", "amber"),
       ("'Cognos is included'", "...but not the authoring roles you planned", "counts Cognos as included", "amber")],
       start="Two surprises", end="A question we often hear"),
     ask("And skills?", "A question we often hear", start="A question we often hear", end="One more thing about migration"),
     {"kind": "flow", "heading": "No Converter: Plan a Rebuild", "start": "One more thing about migration", "nodes": [
       N("Model first", "", "model first", "blue"),
       N("Then reports", "", "then reports"),
       N("Then reconciliation", "", "then reconciliation"),
       N("One audience at a time", "Never two versions of a number", "move one audience at a time", "green")]}]}},

 {"id": "07", "chapter": "Three Synthetic Scenarios", "bar": "Three scenarios", "narration":
  "Three scenarios now. They are synthetic, built for teaching. "
  "A housing association runs a CAFM system for repairs and Maximo for plant. Everyone uses Microsoft 365, and finance runs Dynamics. "
  "It standardises on Power BI, builds one model from a nightly warehouse, rebuilds eleven surviving Cognos reports, and switches Cognos off after two months in parallel. "
  "An airport sends several hundred burst PDFs a month to contractors, committees and insurers, and has a strong Cognos team. "
  "It keeps Cognos for distribution, allows Power BI for executive dashboards on the same warehouse, and enforces one metric dictionary. "
  "A pharmaceutical site needs maintenance compliance evidence that auditors trust. Its compliance reports become controlled paginated outputs, "
  "validated once and archived on every run. Analysis moves to Power BI on a validated warehouse. Here validation decides, not visuals.",
  "visual": {"kind": "cards", "heading": "Three Synthetic Scenarios", "cols": 3, "items": [
     N("Housing association", "Microsoft 365 everywhere: standardise on Power BI, switch Cognos off after two months", "A housing association", "blue"),
     N("Airport", "Hundreds of burst PDFs: keep Cognos for distribution, one metric dictionary", "An airport sends", "amber"),
     N("Pharmaceutical site", "Validated paginated outputs; analysis in Power BI", "A pharmaceutical site", "green")]}},

 {"id": "08", "chapter": "Decision Checklist", "bar": "Decision checklist", "narration":
  "Here's the checklist we'd want signed before choosing. "
  "A metric dictionary, owned and signed off. A star schema for EAM data. A replica or warehouse, so production stays quiet. "
  "The interactive versus PDF split, counted. Security designed for personal data, contractor rates and sensitive locations. "
  "Licences confirmed in writing over five years. A proof of concept on your own data, with your hardest definition. "
  "Reconciliation at the lowest grain. And if two platforms run in parallel, an end date. "
  "A question we often hear: and if we really can't decide? "
  "Build the warehouse and the dictionary first. Both tools can sit on top, and the decision becomes reversible. That's the part that lasts.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Decision Checklist", "end": "A question we often hear", "items": [
       N("Metric dictionary, signed off", at="A metric dictionary"),
       N("Star schema for EAM data", at="A star schema"),
       N("Replica or warehouse", at="A replica or warehouse"),
       N("Interactive vs PDF split, counted", at="The interactive versus PDF split"),
       N("Security by design", at="Security designed for personal data"),
       N("Five-year licences in writing", at="Licences confirmed in writing"),
       N("Proof of concept, hardest definition", at="A proof of concept"),
       N("Reconcile at the lowest grain", at="Reconciliation at the lowest grain"),
       N("An end date for any parallel run", at="an end date")]},
     ask("And if we really can't decide?", "A question we often hear", start="A question we often hear", end="Build the warehouse"),
     cards("Make the Decision Reversible", [
       ("Warehouse and dictionary first", "Both tools can sit on top", "Build the warehouse", "green")], cols=1, start="Build the warehouse")]}},

 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Three takeaways. Decide on data, people and distribution, not demos. Model once, on a warehouse. Reconcile at the lowest grain. "
  "The voice in this video is AI-generated, and every example is synthetic. Licensing details change, so confirm them with the vendor.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     N("Decide on data, people and distribution", at="Decide on data, people and distribution"),
     N("Model once, on a warehouse", at="Model once"),
     N("Reconcile at the lowest grain", at="Reconcile at the lowest grain")]}},

 {"id": "99e", "chapter": "Next", "narration":
  "Read the full article, with every DAX and Cognos example, at www.scaitechs.com, in Insights. " + NEXT_SPOKEN +
  " Subscribe to follow the Academy. Thanks for watching.",
  "visual": {"kind": "end", "title": TITLE, "subtitle": "Read the full article at www.scaitechs.com/insights", "next": NEXT},
  "notes": "End card: title, article link, next topic, author block (renderer)."},
]
