# Episode 10 content: Before You Move: Pre-Migration Discovery for Maximo 7.6.1.2 on ORACLE (remake v2.0, presenter-free narration).
# Source: Guide 10 "Pre-Migration Discovery: Maximo 7.6.1.2 on ORACLE to Maximo Application Suite 9.2 on DB2" v3.1 (scaitechs.com, Guides); long-video script v2.0.
# Narration = captions. Synthetic examples only; no client names. Scripts are described, never read aloud.
from series_mas92_extra import add_disclaimer, end_sec, SERIES_LABEL, SUBTITLE, TITLES

TITLE = "Before You Move: Pre-Migration Discovery for Maximo 7.6.1.2 on ORACLE"
EP = {"name": "MAS92_Ep10_v2.0", "narration": "MAS92_Ep10_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
      "title": TITLE, "series_line": f"{SERIES_LABEL}, Episode 10 (extension).",
      "source": "Guide 10 'Pre-Migration Discovery: Maximo 7.6.1.2 on ORACLE to Maximo Application Suite 9.2 on DB2' v3.1 (scaitechs.com, Guides)", "hold": 20.0}
EP["sections"] = [
 {"id": "00", "chapter": "Title", "narration": "Moving to Maximo Application Suite 9.2. Episode ten: discovery, before you move anything.",
  "visual": {"kind": "title", "kicker": f"{SERIES_LABEL} · Episode 10", "title": TITLE, "subtitle": SUBTITLE},
  "notes": "Title card (house style)."},

 {"id": "01", "chapter": "The Project That Went Wrong in Week One", "bar": "Week one", "narration":
  "Picture a migration plan signed off on a Friday. On Monday, someone finds forty thousand lines of database code nobody had mentioned. "
  "The plan is dead before the first sprint. "
  "Most Maximo migrations don't fail on the hard technical problems. They fail on the things nobody knew were there. "
  "Discovery is how you find them while they're still cheap to fix. "
  "A question we often hear: we know our system, we've run it for twelve years. "
  "That's exactly why. Twelve years means twelve years of small, undocumented decisions. Let's find them.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Friday sign-off, Monday surprise", "end": "A question we often hear", "items": [
       {"t": "Friday", "b": "Migration plan signed off", "s": "green", "at": "signed off on a Friday"},
       {"t": "Monday", "b": "40,000 lines of unknown database code", "s": "red", "at": "forty thousand lines"},
       {"t": "Re-plan", "b": "Dead before the first sprint", "s": "amber", "at": "dead before the first sprint"},
       {"t": "Discovery", "b": "Find it while it is still cheap to fix", "s": "blue", "at": "Discovery is how you find them"}]},
     {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "items": [
       {"t": "\u201cWe've run it for twelve years.\u201d", "b": "", "s": "navy", "at": "we've run it for twelve years"},
       {"t": "That's exactly why", "b": "Twelve years of small, undocumented decisions", "s": "amber", "at": "That's exactly why"}]}]}},

 {"id": "02", "chapter": "Three Changes at Once", "bar": "Three changes at once", "narration":
  "This move changes three things at once: the database, the application platform with a much newer Java runtime, and often the hosting model too. "
  "Each one is manageable on its own. Together, on a system customised for years and documented only in parts, they're where delays and overruns come from. "
  "Discovery comes first. A read-only SQL pack, a set of short interviews, and about five weeks later, "
  "a migration backlog where every item has a decision, an estimate and an owner.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Three changes at once", "end": "Discovery comes first", "items": [
       {"t": "Database", "b": "ORACLE to DB2", "s": "blue", "at": "the database"},
       {"t": "Application", "b": "Maximo 7.6.1.2 to Maximo Application Suite 9.2 on containers", "s": "blue", "at": "the application platform"},
       {"t": "Hosting", "b": "On premises to cloud", "s": "blue", "at": "often the hosting model"}]},
     {"kind": "flow", "heading": "About five weeks of discovery", "start": "Discovery comes first", "nodes": [
       {"t": "Weeks 1 to 2", "b": "Access and the SQL pack", "s": "blue", "at": "A read-only SQL pack"},
       {"t": "Weeks 2 to 3", "b": "Interviews", "at": "a set of short interviews"},
       {"t": "Weeks 3 to 5", "b": "Classify, decide, design", "s": "green", "at": "a migration backlog"}]}]}},

 {"id": "03", "chapter": "The Read-Only SQL Pack", "bar": "Read-only SQL pack", "narration":
  "The pack is nine read-only scripts. Nothing is changed on the source system. Each one answers one question. Let's look at six of them. "
  "First: how much of the data model is custom? A handful of custom attributes on standard objects is normal. "
  "Hundreds of custom objects usually means someone built a whole module inside Maximo, and it needs its own test plan and its own owner. "
  "Second: stored SQL with Oracle-only syntax. Relationships, saved queries, conditions, escalations. "
  "Count the hits by source and by construct, and you have the most reliable early estimate of conversion effort. "
  "Third: database code Maximo doesn't know about. Standard Maximo keeps its logic in the application, so every package, trigger and procedure here is a customisation. "
  "A few hundred lines is a small job. Tens of thousands of lines change the whole plan, as we'll see. "
  "Fourth: growth by year. The curve shows what you can archive before you move, and how much DB2 storage you'll need for the next five years. "
  "Fifth: sequences that sit behind their own data. When a sequence is lower than the highest key already in its table, someone loaded data around Maximo at some point. "
  "That's an existing defect waiting to cause a duplicate key error. Fix it before the migration, not after, or you'll carry it straight into the new system. "
  "Sixth: which reports actually run. If report usage logging is switched on, twelve months of history shows the long tail of reports nobody opens any more. "
  "Those are retirement candidates, but only after you check with the reporting lead, because some audit and regulatory reports run just once a year. "
  "A question we often hear: can we run this ourselves? "
  "Yes. Subscribers can download the full pack, with all nine scripts and how to read every result, from the members' area of the SCAITECHS website.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Nine read-only scripts", "end": "First: how much", "cols": 3, "spot": False, "items": [
       {"t": "Pre-flight", "b": ""}, {"t": "BIRT reports", "b": ""}, {"t": "Cognos reports", "b": ""},
       {"t": "Data dictionary", "b": ""}, {"t": "Relationships", "b": ""}, {"t": "Physical objects", "b": ""},
       {"t": "Database code", "b": ""}, {"t": "Volumetrics", "b": ""}, {"t": "Customisations", "b": "", "s": "green", "at": "Nothing is changed"}]},
     {"kind": "window", "title": "Synthetic query: custom objects and attributes", "start": "First: how much", "end": "Second: stored SQL", "rows": [
       {"t": "SELECT o.OBJECTNAME, COUNT(a.ATTRIBUTENAME)", "b": "Custom attributes per object", "at": "how much of the data model is custom"},
       {"t": "FROM MAXOBJECT o JOIN MAXATTRIBUTE a ON a.OBJECTNAME = o.OBJECTNAME", "b": "Join the data dictionary"},
       {"t": "WHERE a.USERDEFINED = 1", "b": "Qualified column: both tables have USERDEFINED", "s": "blue"},
       {"t": "GROUP BY o.OBJECTNAME", "b": "Read-only; run on a restored copy"}],
      "side": [{"t": "A handful on WORKORDER", "b": "Normal", "s": "green", "at": "custom attributes on standard objects is normal"},
               {"t": "Hundreds of custom objects", "b": "A module inside Maximo: own test plan and owner", "s": "amber", "at": "Hundreds of custom objects"}],
      "note": "Mock-up, synthetic example"},
     {"kind": "cards", "heading": "Four more questions", "start": "Second: stored SQL", "end": "A question we often hear", "cols": 3, "items": [
       {"t": "Oracle-only stored SQL", "b": "NVL · DECODE · SYSDATE · ROWNUM · (+) joins · CONNECT BY", "s": "red", "at": "stored SQL with Oracle-only syntax"},
       {"t": "Count by source and construct", "b": "Best early estimate of conversion effort", "s": "blue", "at": "Count the hits"},
       {"t": "Database code", "b": "Packages, triggers, procedures: all customisation", "s": "amber", "at": "database code Maximo doesn't know about"},
       {"t": "Growth by year", "b": "Archive candidates and DB2 storage", "at": "growth by year"},
       {"t": "Sequences behind their data", "b": "Fix before the migration", "s": "red", "at": "sequences that sit behind their own data"},
       {"t": "Reports that actually run", "b": "Check annual audit and regulatory reports", "s": "amber", "at": "which reports actually run"}]},
     {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "items": [
       {"t": "\u201cCan we run this ourselves?\u201d", "b": "", "s": "navy", "at": "can we run this ourselves"},
       {"t": "Yes", "b": "Subscribers: full pack, nine scripts, how to read every result", "s": "green", "at": "Subscribers can download"}]}]}},

 {"id": "04", "chapter": "Ten Conversations No Query Replaces", "bar": "Ten conversations", "narration":
  "Queries show what exists. People explain why it exists and who'd notice if it stopped. "
  "Ten short interviews, thirty to forty-five minutes each, in the first two weeks. "
  "Ask the administrator what was changed directly in the database. Ask the DBA which outside systems log in. "
  "Ask the integration owner who reads Maximo tables directly. Ask finance which monthly figures come out of Maximo, and who checks them. "
  "And ask the business owner what has to be true on the first Monday after go-live. "
  "And end every interview with the same question. What do you know about Maximo that you think nobody else knows? "
  "It regularly produces the most valuable line in the backlog.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Ten interviews, 30 to 45 minutes each", "end": "And end every interview", "cols": 3, "items": [
       {"t": "Administrator", "b": "What was changed directly in the database?", "at": "Ask the administrator"},
       {"t": "DBA", "b": "Which outside systems log in?", "at": "Ask the DBA"},
       {"t": "Integration owner", "b": "Who reads Maximo tables directly?", "at": "Ask the integration owner"},
       {"t": "Finance", "b": "Which monthly figures, and who checks them?", "at": "Ask finance"},
       {"t": "Business owner", "b": "What must be true on the first Monday after go-live?", "s": "blue", "at": "ask the business owner"},
       {"t": "Also", "b": "Reporting, planning, mobile, security, service desk"}]},
     {"kind": "cards", "heading": "The closing question", "start": "And end every interview", "cols": 1, "items": [
       {"t": "\u201cWhat do you know about Maximo that you think nobody else knows?\u201d", "b": "Often the most valuable line in the backlog", "s": "navy", "at": "What do you know about Maximo"}]}]}},

 {"id": "05", "chapter": "The Twenty-Item Watch-List", "bar": "Watch-list", "narration":
  "Discovery feeds a twenty-item watch-list. For each item you know three things: how severe it is, which script or interview finds it, and where the fix is explained. "
  "The red ones are the silent killers: empty strings that turn labels into nulls, date arithmetic that returns the wrong rows without an error, "
  "and searches that worked on Oracle Text and fail on day one. "
  "A question we often hear: where are the fixes? "
  "Every item links to episode one and its guide, with ORACLE and DB2 code side by side.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Twenty-item watch-list: the red band", "end": "A question we often hear", "cols": 3, "items": [
       {"t": "Severity · found by · fix", "b": "Three things known for every item", "s": "navy", "at": "you know three things"},
       {"t": "Empty string and NULL", "b": "Labels turn into nulls", "s": "red", "at": "empty strings that turn labels into nulls"},
       {"t": "Date arithmetic", "b": "Wrong rows, no error", "s": "red", "at": "date arithmetic"},
       {"t": "Text search", "b": "Worked on Oracle Text, fails on day one", "s": "red", "at": "Oracle Text"},
       {"t": "Medium", "b": "CONNECT BY · locking · PL/SQL · sequences", "s": "amber"},
       {"t": "Low", "b": "System properties · report SQL", "s": "green"}]},
     {"kind": "code2", "heading": "Synthetic examples: ORACLE and DB2 side by side", "start": "A question we often hear", "left": {"title": "ORACLE", "rows": [
        {"t": "NVL(DESCRIPTION, 'n/a')"},
        {"t": "DECODE(STATUS, 'APPR', 1, 0)"},
        {"t": "WHERE ROWNUM <= 10"},
        {"t": "SYSDATE - 30"},
        {"t": "CONNECT BY PRIOR LOCATION = PARENT"}]},
      "right": {"title": "DB2", "rows": [
        {"t": "COALESCE(DESCRIPTION, 'n/a')"},
        {"t": "CASE WHEN STATUS = 'APPR' THEN 1 ELSE 0 END"},
        {"t": "FETCH FIRST 10 ROWS ONLY"},
        {"t": "CURRENT TIMESTAMP - 30 DAYS"},
        {"t": "Recursive query, or the LOCANCESTOR table", "s": "blue", "at": "episode one and its guide"}]},
      "note": "Mock-up, synthetic examples. Fixes in Episode 1 and its guide."}]}},

 {"id": "06", "chapter": "Three Discovery Stories", "bar": "Three stories", "narration":
  "Story one. A rail maintenance company in our synthetic example has four hundred and ten reports. Two hundred and sixty haven't run in a year. "
  "The team wants to retire them all. One interview stops them: a safety compliance report that runs once a year, for the regulator. "
  "It has no owner and uses connect by over the location hierarchy. Two hundred and fifty-nine are retired. "
  "One is rewritten with the LOCANCESTOR table and gets an owner. Report work falls by more than half. "
  "Story two. The pack finds a database job that runs every night at two. Nobody on the project knows it. "
  "The DBA interview traces it: it writes stock levels to a file that a warehouse system collects. The warehouse team thought Maximo sent it. "
  "Without discovery, the warehouse would have stopped getting stock levels on the first night after go-live. "
  "Instead, the feed becomes a proper Maximo publish channel before the move. "
  "Story three. Forty-one thousand lines of database code in eighteen packages: a cost allocation engine built over a decade. "
  "Estimates to convert it range from eight to fourteen weeks. So the team changes the order. "
  "They upgrade on ORACLE first, keep the engine running unchanged, and plan the move to DB2 as a separate project. The go-live date is protected.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Story 1: a rail maintenance company", "end": "Story two", "cols": 3, "items": [
       {"t": "410 reports", "b": "260 not run in a year", "s": "amber", "at": "four hundred and ten reports"},
       {"t": "One annual report", "b": "Safety compliance, no owner, CONNECT BY", "s": "red", "at": "runs once a year"},
       {"t": "259 retired, 1 rewritten", "b": "Report work falls by more than half", "s": "green", "at": "Two hundred and fifty-nine are retired"}],
      "note": "Synthetic scenario."},
     {"kind": "flow", "heading": "Story 2: the nightly job nobody knew", "start": "Story two", "end": "Story three", "nodes": [
       {"t": "02:00 database job", "b": "Unknown to the project", "s": "amber", "at": "runs every night at two"},
       {"t": "Stock levels file", "b": "Collected by a warehouse system", "at": "writes stock levels to a file"},
       {"t": "Would have stopped", "b": "First night after go-live", "s": "red", "at": "Without discovery"},
       {"t": "Publish channel", "b": "Built before the move", "s": "green", "at": "proper Maximo publish channel"}]},
     {"kind": "cards", "heading": "Story 3: 41,000 lines of PL/SQL in 18 packages", "start": "Story three", "cols": 3, "items": [
       {"t": "Cost allocation engine", "b": "Built over a decade", "s": "amber", "at": "a cost allocation engine"},
       {"t": "8 to 14 weeks", "b": "To convert", "s": "red", "at": "eight to fourteen weeks"},
       {"t": "Upgrade on ORACLE first", "b": "DB2 move as a separate project", "s": "green", "at": "They upgrade on ORACLE first"}],
      "note": "Synthetic scenario."}]}},

 {"id": "07", "chapter": "What Discovery Produces", "bar": "What discovery produces", "narration":
  "So what do you actually get at the end of five weeks? A migration backlog. "
  "Every report, every custom object, every piece of database code and every integration becomes one line. "
  "Each line has an origin: standard Maximo, an industry add-on, or custom. "
  "And each line has one of four decisions: retire, migrate as is, migrate and retest, or rework. Then an effort estimate and a named owner. "
  "The most valuable decision is usually retire. Every report, script or workflow you retire before the move is one less thing to convert, test and support. "
  "In most estates, a third of the custom items are candidates. "
  "Discovery also produces two pictures every steering group needs: the architecture before and after, and the data flows. "
  "Where does data come in, where does it go out, and which flows touch the database directly instead of going through Maximo's integration framework? "
  "Those direct flows are the ones that break when the database changes. "
  "A word on artificial intelligence. AI can speed up discovery: classifying hundreds of reports, drafting SQL rewrites, summarising long database packages. "
  "Three rules keep it safe. No client data or proprietary schema in public AI services. A human reviews every rewrite. "
  "And nothing is accepted until it produces the same results as the original, on real data, in a controlled environment. "
  "A question we often hear: five weeks still sounds long. "
  "Compare it with re-planning in month three. Five weeks of discovery is the cheapest insurance a migration can buy.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "The migration backlog: four decisions", "end": "Discovery also produces", "cols": 4, "items": [
       {"t": "Retire", "b": "Often a third of custom items", "s": "red", "at": "The most valuable decision is usually retire"},
       {"t": "Migrate as is", "b": "Standard behaviour", "s": "green", "at": "migrate as is"},
       {"t": "Migrate and retest", "b": "Regression test", "s": "blue", "at": "migrate and retest"},
       {"t": "Rework", "b": "Rebuild or redesign", "s": "amber", "at": "or rework"}],
      "note": "Every line: origin · decision · effort · owner"},
     {"kind": "flow", "heading": "Before and after, and the data flows", "start": "Discovery also produces", "end": "A word on artificial intelligence", "nodes": [
       {"t": "Before", "b": "WebSphere servers and ORACLE", "at": "the architecture before and after"},
       {"t": "Data flows", "b": "In, out, and direct to the database", "s": "amber", "at": "which flows touch the database directly"},
       {"t": "After", "b": "OpenShift, Manage pods and DB2", "s": "blue", "at": "break when the database changes"}]},
     {"kind": "cards", "heading": "AI in discovery: three rules", "start": "A word on artificial intelligence", "end": "A question we often hear", "cols": 3, "items": [
       {"t": "No client data in public AI", "b": "Nor proprietary schema", "s": "red", "at": "No client data"},
       {"t": "Human review", "b": "Of every rewrite", "s": "amber", "at": "A human reviews every rewrite"},
       {"t": "Prove it", "b": "Same results as the original, on real data", "s": "green", "at": "nothing is accepted until"}]},
     {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "items": [
       {"t": "\u201cFive weeks still sounds long.\u201d", "b": "", "s": "navy", "at": "five weeks still sounds long"},
       {"t": "The cheapest insurance", "b": "Compared with re-planning in month three", "s": "green", "at": "cheapest insurance"}]}]}},

 {"id": "08", "chapter": "From Findings to the Decision", "bar": "The decision", "narration":
  "And that's the point of discovery: one decision, made well. In which order do you change the database and the application? "
  "Little database code and mostly portable SQL point to moving to DB2 first, on the same version, then upgrading. "
  "An Oracle licence renewal coming soon points the same way. "
  "A large database code estate, or many systems reading the database directly, points to upgrading first. "
  "And a library full of reports nobody owns says: retire and rationalise before either step. "
  "Write the decision down with its evidence and the date. "
  "When a sponsor asks why this order, you answer with a page of evidence, not an opinion.",
  "visual": {"kind": "cards", "heading": "Which order? Let the evidence decide", "cols": 2, "items": [
     {"t": "Same-version move to DB2 first", "b": "Little database code, mostly portable SQL", "s": "blue", "at": "moving to DB2 first"},
     {"t": "Same-version move to DB2 first", "b": "ORACLE licence renewal coming soon", "s": "blue", "at": "licence renewal"},
     {"t": "Upgrade on ORACLE first", "b": "Large database code estate, or many direct readers", "s": "amber", "at": "points to upgrading first"},
     {"t": "Retire and rationalise first", "b": "Reports nobody owns", "s": "red", "at": "retire and rationalise"},
     {"t": "Write it down", "b": "Decision, evidence and date", "s": "green", "at": "Write the decision down"},
     {"t": "A page of evidence", "b": "Not an opinion", "s": "navy", "at": "not an opinion"}]}},

 {"id": "09", "chapter": "Close", "bar": "Takeaways", "narration":
  "Run the read-only pack first. Have the ten conversations. Let the evidence decide the order. "
  "The full guide, with the sample queries and the watch-list, is on the SCAITECHS website, "
  "and subscribers can download the complete SQL pack from the members' area.",
  "visual": {"kind": "cards", "heading": "Three takeaways", "cols": 3, "items": [
     {"t": "Read-only pack first", "b": "Nine scripts, nothing changed", "s": "blue", "at": "Run the read-only pack first"},
     {"t": "Ten conversations", "b": "Why it exists, who would notice", "s": "navy", "at": "Have the ten conversations"},
     {"t": "Evidence decides the order", "b": "Written down, with a date", "s": "green", "at": "Let the evidence decide"}]}},

 end_sec("10", 9,
  "Next: moving your BIRT and Cognos reports to DB2. "
  "Thanks for watching. The voice is AI-generated, and every example is synthetic.",
  title="Before You Move: Pre-Migration Discovery"),
]
EP["sections"][-1]["visual"]["next"] = f"Episode 2: {TITLES[2]}"
add_disclaimer(EP)
