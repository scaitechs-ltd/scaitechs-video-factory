# SCAITECHS Academy, Reporting and Analytics, Topic 19: BIRT vs Cognos in Maximo. Narration = captions.
# Source: NT19 article v1.0 and long-video script v1.0 (Drive NEW_TOPICS_Dec2026). Presenter-free narration;
# challenger questions shown as a card. Release-specific lines flagged 'confirm for your release'. Synthetic examples only.
from ntkit import meta, title_sec, end_sec, cards, q

EP = meta(19, "Reporting and Analytics", "BIRT vs Cognos in Maximo: Which Report Belongs Where",
          "BIRT and IBM Cognos Analytics in IBM Maximo and Maximo Application Suite were never meant to compete: how each runs, "
          "a side-by-side comparison, one requirement built both ways, pitfalls and hybrid patterns, three synthetic scenarios and a seven-question decision checklist.",
          area=3, theme="maximo", tags="#IBMMaximo #MaximoApplicationSuite #BIRT #Cognos #Reporting #BusinessIntelligence",
          source="NT19 article v1.0 'BIRT vs Cognos in Maximo' and long-video script v1.0")
NEXT = "Cognos vs Power BI"

EP["sections"] = [
 title_sec(EP, "Reporting and analytics, topic nineteen. BIRT versus Cognos in Maximo: which report belongs where."),
 {"id": "01", "chapter": "The Meeting Everyone Has", "bar": "The meeting", "narration":
  "Every Maximo programme has this meeting. Someone wants a proper dashboard. Someone else says Maximo already ships with hundreds of reports. "
  "And a third person remembers the company bought Cognos years ago, and nobody uses it. "
  "The honest answer is that the two tools were never meant to compete. BIRT is the operational engine inside Maximo. "
  "It prints the work pack a planner needs at seven in the morning. IBM Cognos Analytics is an enterprise business intelligence platform beside Maximo. "
  "It serves managers and analysts who want months of history across sites and contractors. "
  "Trouble starts when one tool is forced to do the other's job. BIRT reports grow into forty-page dashboards that slow the database at month end. "
  "Or Cognos is installed and used only to rebuild lists that BIRT already printed better. "
  "A question we often hear: so it's not about which tool is better? No. It's about which job you're doing.",
  "visual": {"kind": "multi", "scenes": [
     cards("BIRT or Cognos? Which Job?", [
       ("BIRT: inside Maximo", "Operational documents: the 7 a.m. work pack", "BIRT is the operational engine", "blue"),
       ("Cognos: beside Maximo", "History across sites and contractors", "IBM Cognos Analytics is an enterprise", "green"),
       ("Trouble: the wrong job", "Forty-page BIRT dashboards · empty Cognos", "Trouble starts when", "red")],
       end="A question we often hear"),
     q("So it's not about which tool is better?")]}},
 {"id": "02", "chapter": "BIRT: The Report Inside Maximo", "bar": "BIRT inside Maximo", "narration":
  "BIRT reports are report design files, registered in the Report Administration application and attached to applications like Work Order Tracking or Purchase Orders. "
  "Maximo 7.6 used the BIRT 4.3.1 designer. IBM documents a 4.8 environment for Maximo Manage. Confirm the level for your release. "
  "Here's what makes BIRT feel native. When a user runs a report from a list, Maximo passes the current query as the where parameter. "
  "The report's scripted data set adds it to its own SQL, so the report shows exactly what the user filtered, with their site and security restrictions. "
  "And here's the catch. A BIRT report usually runs synchronously against the live database, in the same server that serves your users. A bad report affects everyone. "
  "The most common problem is the child query per row. Fifty work orders, fifty extra queries for their tasks. Five thousand work orders, five thousand queries. "
  "The fix is one query for all the children of the current list, joined in the layout. "
  "What is BIRT genuinely best at? Operational documents: work packs, permits, pick lists with bins and barcodes, purchase orders and labels. "
  "Pixel-precise printing, tied to a record or a list, with no extra platform to run.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "How a BIRT Report Runs", "end": "And here's the catch", "nodes": [
       {"t": "User list", "b": "Work Order Tracking", "at": "When a user runs a report from a list"},
       {"t": "Where parameter", "b": "The user's current query", "s": "blue", "at": "passes the current query as the where parameter"},
       {"t": "Scripted data set", "b": "Adds it to its own SQL", "at": "The report's scripted data set"},
       {"t": "PDF", "b": "Exactly what the user filtered", "s": "green", "at": "the report shows exactly"}]},
     cards("The Catch", [
       ("Runs on the live database", "Inside the application server: a bad report affects everyone", "And here's the catch", "red"),
       ("Child query per row", "5,000 work orders → 5,000 queries", "The most common problem", "amber"),
       ("The fix", "One query for all children, joined in the layout", "The fix is one query", "green"),
       ("Best at", "Work packs · permits · pick lists · purchase orders · labels", "Operational documents", "blue")],
       cols=2, start="And here's the catch")]}},
 {"id": "03", "chapter": "Cognos: The Platform Beside Maximo", "bar": "Cognos beside Maximo", "narration":
  "Cognos doesn't run inside Maximo. It reads data through a published model. "
  "In the classic route, report object structures defined in Maximo are published to Cognos as packages. "
  "Newer versions add data modules, which let a modeller assemble a model from tables, files and packages. "
  "With Maximo Manage, IBM documents Cognos on Cloud Pak for Data and as a stand-alone server. "
  "From Maximo Manage 9.0, IBM states you can use your own licence of Cognos Analytics 12. Confirm your own entitlement in writing before assuming anything. "
  "Cognos shines at governed, reusable definitions, scheduling and bursting, dashboards with drill-down, and mixing Maximo with finance or telemetry data. "
  "It can also run against a replica, away from production. "
  "The costs are real too: another platform to patch and upgrade, a content store database, modelling skills. "
  "A question we often hear: can't business users just build their own reports in Cognos? "
  "They can, on a governed model. Without one, self-service produces fast answers that are wrong in a dozen different ways.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "How Cognos Reads Maximo", "end": "Cognos shines", "nodes": [
       {"t": "Report object structures", "b": "Defined in Maximo", "at": "report object structures defined in Maximo"},
       {"t": "Packages or data modules", "b": "The published model", "s": "blue", "at": "published to Cognos as packages"},
       {"t": "Reports, dashboards, bursts", "b": "On a replica if needed", "s": "green", "at": "Newer versions add data modules"}]},
     cards("Strengths and Costs", [
       ("Strengths", "Governed definitions · bursting · drill-down · cross-source data", "Cognos shines", "green"),
       ("Costs", "Another platform · content store · modelling skills", "The costs are real too", "amber"),
       ("Licence", "Own Cognos Analytics 12 licence from Maximo Manage 9.0: confirm in writing", "Confirm your own entitlement", "red"),
       ("Self-service?", "Only on a governed model", "A question we often hear", "blue")],
       cols=2, start="Cognos shines")]}},
 {"id": "04", "chapter": "Side by Side", "bar": "Side by side", "narration":
  "Side by side, the pattern is clear. BIRT is operational, embedded, context-aware and runs on live data. "
  "Cognos is analytical, separate, governed, and can be isolated from production. "
  "Another way to decide is to ask who is asking. The planner wants tomorrow's work packs: BIRT. The storeman wants a pick list with bins: BIRT. "
  "The maintenance manager wants an eighteen-month backlog trend: Cognos. The contract manager wants every contractor to receive their own monthly pack: Cognos bursting. "
  "A question we often hear: doesn't BIRT just inherit all the security? "
  "In standard patterns it inherits site restrictions, but a report can still select a field the application hides. And in Cognos, security must be designed. "
  "Treat every scheduled burst as a data distribution decision. Names, phone numbers and addresses travel further in an email attachment than they ever did on screen.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "BIRT and Cognos Side by Side", "end": "Another way to decide", "left": {"title": "BIRT", "rows": [
        {"t": "Operational, embedded", "b": "Inside Maximo, context-aware", "s": "blue", "at": "BIRT is operational"},
        {"t": "Live data", "b": "Synchronous, same server", "s": "amber", "at": "runs on live data"}]},
      "right": {"title": "Cognos", "rows": [
        {"t": "Analytical, separate", "b": "Governed model", "s": "green", "at": "Cognos is analytical"},
        {"t": "Isolated from production", "b": "Replica or warehouse", "at": "can be isolated from production"}]}},
     cards("Who Is Asking?", [
       ("Planner · storeman", "Work packs, pick lists: BIRT", "The planner wants", "blue"),
       ("Maintenance manager", "18-month backlog trend: Cognos", "The maintenance manager wants", "green"),
       ("Contract manager", "A pack per contractor: Cognos bursting", "The contract manager wants", "green"),
       ("Security", "Every burst is a data distribution decision", "A question we often hear", "red")],
       cols=2, start="Another way to decide")]}},
 {"id": "05", "chapter": "One Requirement, Two Designs", "bar": "Two designs", "narration":
  "Let's take one synthetic requirement and build it both ways: planned maintenance completion by site and month, due, on time, late and still open. "
  "In BIRT, it's one aggregate query, with CASE expressions for each bucket, parameterised by site and dates. "
  "Notice the year and month functions. They work on DB2 and SQL SERVER, but ORACLE needs extract. BIRT SQL is database-specific unless you plan for it. "
  "For one site and twelve months, it runs in seconds. Then the business asks for all sites, three years, by asset class and contractor, with drill-through. "
  "Nested data sets appear, the report runs at nine on the first working day, and users notice. "
  "In Cognos, you model it once: flags for on time, late and open, relationships to site, asset class and vendor, then a dashboard and a scheduled burst by contractor. "
  "The effort is front-loaded, and new views are cheap. "
  "A question we often hear: which version gives the right answer? Neither, until you agree the definitions. "
  "Is due the target completion date or the scheduled finish? Are cancelled PMs excluded? Is there a grace window? "
  "Most BIRT-versus-Cognos arguments are really undocumented-definition arguments.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "One Requirement, Two Designs (Synthetic)", "end": "A question we often hear", "left": {"title": "BIRT: one aggregate query", "rows": [
        {"t": "SUM(CASE WHEN ... ) per bucket", "b": "Parameterised by site and dates", "s": "blue", "at": "one aggregate query"},
        {"t": "YEAR() and MONTH()", "b": "DB2 and SQL SERVER; ORACLE needs EXTRACT", "s": "amber", "at": "Notice the year and month functions"},
        {"t": "All sites, three years", "b": "Nested data sets; slow at month start", "s": "red", "at": "Then the business asks"}]},
      "right": {"title": "Cognos: model once", "rows": [
        {"t": "Flags: on time, late, open", "b": "", "s": "green", "at": "In Cognos, you model it once"},
        {"t": "Relationships", "b": "Site, asset class, vendor", "at": "relationships to site"},
        {"t": "Dashboard and burst", "b": "New views are cheap", "s": "green", "at": "The effort is front-loaded"}]}},
     cards("Definitions Before Tools", [
       ("Which gives the right answer?", "Neither, until the definitions are agreed", "A question we often hear", "amber"),
       ("Due date · cancelled PMs · grace window", "", "Is due the target completion date", "blue")],
       cols=1, start="A question we often hear")]}},
 {"id": "06", "chapter": "Pitfalls and Hybrid Patterns", "bar": "Pitfalls and hybrids", "narration":
  "Five pitfalls we see again and again. The BIRT dashboard: twelve charts, twelve queries, on live data. "
  "The empty Cognos: licensed, installed, with no modeller and no owner. Definitions buried in SQL, so on time means three things. "
  "Database-specific SQL that breaks quietly after a move to DB2. And two truths: BIRT and Cognos showing different backlog numbers. "
  "Mature estates usually end up with both tools and clear ownership: BIRT for the record, business intelligence for the trend. "
  "A dashboard tile says thirty-seven late PMs. A drill-through lists the thirty-seven, each linked back to the record in Maximo. "
  "Both tools read from a reporting replica, so production stays quiet. Agree the latency: five minutes old is fine for a trend, rarely for a pick list. "
  "When the questions span years and several systems, a simple warehouse, loaded nightly, is cheaper than tuning ever more complex reports on the live schema, "
  "and the same model can serve another tool later, if your strategy moves to Power BI.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Five Pitfalls", "end": "Mature estates", "items": [
       {"t": "The BIRT dashboard on live data", "s": "red", "at": "The BIRT dashboard"},
       {"t": "The empty Cognos", "s": "red", "at": "The empty Cognos"},
       {"t": "Definitions buried in SQL", "s": "amber", "at": "Definitions buried in SQL"},
       {"t": "Database-specific SQL", "s": "amber", "at": "Database-specific SQL"},
       {"t": "Two truths", "s": "red", "at": "And two truths"}]},
     {"kind": "flow", "heading": "A Hybrid Pattern", "start": "Mature estates", "nodes": [
       {"t": "Dashboard tile", "b": "Late PMs: 37", "s": "green", "at": "A dashboard tile says"},
       {"t": "Drill-through list", "b": "The 37 records", "at": "A drill-through lists"},
       {"t": "Back to Maximo", "b": "Each work order", "s": "blue", "at": "linked back to the record"},
       {"t": "Reporting replica", "b": "Production stays quiet", "at": "a reporting replica"},
       {"t": "Nightly warehouse", "b": "Ready for Power BI later", "s": "green", "at": "a simple warehouse"}]}]}},
 {"id": "07", "chapter": "Three Synthetic Scenarios", "bar": "Three scenarios", "narration":
  "Three synthetic scenarios. A water utility keeps work packs and permits in BIRT, tuned and portable. "
  "Its asset strategy team builds five-year failure trends in Cognos on a replica, joined to telemetry alarms. The split follows the audience. "
  "A university finds that forty of three hundred and ten registered reports account for almost every run. "
  "It retires a hundred and eighty, fixes the forty, and builds one dashboard with a named owner. The tool was never the bottleneck. "
  "A manufacturer moving to Maximo Application Suite classifies ninety custom reports: keep, replace or retire. "
  "An upgrade is the cheapest moment to rationalise, because every report must be tested anyway.",
  "visual": {"kind": "cards", "heading": "Three Synthetic Scenarios", "items": [
     {"t": "A water utility", "b": "Work packs in BIRT; five-year trends in Cognos", "s": "blue", "at": "A water utility"},
     {"t": "A university", "b": "310 reports registered, 40 used; 180 retired", "s": "amber", "at": "A university finds"},
     {"t": "A manufacturer", "b": "90 custom reports: keep, replace, retire", "s": "green", "at": "A manufacturer moving"}]}},
 {"id": "08", "chapter": "The Decision Checklist", "bar": "Decision checklist", "narration":
  "Here's the decision in seven questions. Is it a document tied to a record or a list? BIRT. Must it be printed precisely? BIRT, or a paginated tool. "
  "Is it a trend or a comparison? Business intelligence. Does it join other systems? Business intelligence. "
  "Is it distributed to many recipients? Cognos bursting. Does it load production? Move it to a replica. "
  "And is there a named owner? If not, fix that first. "
  "Three ideas to take away: BIRT for the record, business intelligence for the trend, and definitions before tools. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "check", "heading": "The Decision in Seven Questions", "items": [
     {"t": "Document tied to a record or list? BIRT", "at": "Is it a document tied"},
     {"t": "Printed precisely? BIRT or paginated", "at": "Must it be printed precisely"},
     {"t": "Trend or comparison? Business intelligence", "at": "Is it a trend"},
     {"t": "Joins other systems? Business intelligence", "at": "Does it join other systems"},
     {"t": "Many recipients? Cognos bursting", "at": "Is it distributed"},
     {"t": "Loads production? Use a replica", "at": "Does it load production"},
     {"t": "A named owner? Fix that first", "s": "amber", "at": "is there a named owner"}]}},
 end_sec(EP, NEXT, "with the SQL and comparison tables"),
]
