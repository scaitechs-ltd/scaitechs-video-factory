# SCAITECHS Academy, Contract Mobilisation and Data Gathering, Topic 18: Loading Maximo Data With MxLoader. Narration = captions.
# Source: NT18 article v1.0 and long-video script v1.0 (Drive NEW_TOPICS_Dec2026). MxLoader is a free community tool by Bruno Portaluri,
# credited on screen and in the narration. Presenter-free narration; challenger questions shown as a card. Synthetic examples only.
from ntkit import meta, title_sec, end_sec, cards, q

EP = meta(18, "Contract Mobilisation and Data Gathering", "Loading Maximo Data With MxLoader",
          "Loading data into IBM Maximo and Maximo Application Suite safely with MxLoader, the free community tool by Bruno Portaluri: "
          "connecting with an API key and a dedicated user, the anatomy of a load sheet, preparing by script, the load sequence, a worked location hierarchy, "
          "side effects and second passes, and reconciliation before sign-off.",
          area=1, theme="maximo", tags="#IBMMaximo #MaximoApplicationSuite #MxLoader #DataMigration #AssetManagement",
          source="NT18 article v1.0 'Loading Maximo Data With MxLoader' and long-video script v1.0")
NEXT = "BIRT vs Cognos in Maximo: Which Report Belongs Where"

EP["sections"] = [
 title_sec(EP, "Contract mobilisation and data gathering. Loading Maximo data with MxLoader, the free community tool created by Bruno Portaluri."),
 {"id": "01", "chapter": "A Spreadsheet With Business Rules", "bar": "Business rules", "narration":
  "Every Maximo project reaches the same moment: someone hands you a spreadsheet with four thousand assets and asks for them in Maximo by Friday. "
  "You have four options. Typing on screen applies every rule, but takes weeks. A direct database insert is fast, and skips every rule Maximo has. "
  "MxLoader sits in the sweet spot. It's an Excel workbook that reads and writes Maximo through the integration framework, "
  "so every record passes the same validation as one typed on screen. "
  "It was created, and is still maintained, by Bruno Portaluri. It's free to use, it isn't an IBM product, and support comes from the author and the community. "
  "Credit where it's due: a great deal of Maximo data has passed through his tool. "
  "A question we often hear: if it isn't supported by IBM, should we be using it at all? "
  "Yes, with discipline. It uses Maximo's own supported interfaces. The discipline is yours: test, rehearse, reconcile.",
  "visual": {"kind": "multi", "scenes": [
     cards("Four Routes Into Maximo", [
       ("Type on screen", "Every rule applied, takes weeks", "Typing on screen", "blue"),
       ("Direct SQL insert", "Fast, but no business rules", "A direct database insert", "red"),
       ("MxLoader", "Excel through the integration framework: full validation", "MxLoader sits in the sweet spot", "green"),
       ("Credit", "MxLoader is created and maintained by Bruno Portaluri; free, community supported", "It was created, and is still maintained", "navy")],
       cols=2, end="A question we often hear"),
     q("If it isn't supported by IBM, should we be using it at all?")]}},
 {"id": "02", "chapter": "Connecting Safely", "bar": "Connecting safely", "narration":
  "Start with the config sheet. Point it at the full Manage address, ending in slash maximo, and press Test Connection before anything else. "
  "Then pick the service. With the object structure service, one bad record rolls back its whole batch. "
  "With the REST service, valid records are saved and only the bad ones report errors. For big loads, REST is usually the better choice. "
  "On Maximo Application Suite 9.2, use an API key, created in Manage's API Keys application. "
  "With a key, the MXAPI object structures work by default, subject to security. And remember that a key acts as its user. "
  "So create a dedicated integration user with only the groups the load needs. "
  "Never use your own administrator key, never store keys in a shared workbook, and revoke the key when the load is done.",
  "visual": {"kind": "window", "title": "Config sheet and access (synthetic)", "rows": [
     {"t": "Server address ending in /maximo", "b": "Press Test Connection first", "s": "blue", "at": "Start with the config sheet"},
     {"t": "Object structure service", "b": "One bad record rolls back the batch", "s": "amber", "at": "With the object structure service"},
     {"t": "REST service", "b": "Good rows saved, bad rows reported", "s": "green", "at": "With the REST service"},
     {"t": "API key for a dedicated integration user", "b": "Least privilege; a key acts as its user", "at": "use an API key"},
     {"t": "Never your administrator key", "b": "No keys in shared workbooks; revoke when done", "s": "red", "at": "Never use your own administrator key"}],
   "side": [{"t": "Test first", "b": "Before anything else", "at": "press Test Connection"},
            {"t": "Revoke at the end", "b": "The load is not finished until the key is gone", "s": "green", "at": "revoke the key"}]}},
 {"id": "03", "chapter": "Anatomy of a Load Sheet", "bar": "Load sheet", "narration":
  "Each sheet is one load or one query. Row one names the object structure and its main object. Cell C one holds the action. "
  "D one holds a where clause, for queries. Row two lists the attributes, and the data starts on row three. "
  "The actions are query, add, change, AddChange, sync and delete. Add fails if the record exists. Change fails if it doesn't. AddChange does either. "
  "Sync is similar to AddChange, but treats child records differently. Read the user guide for your version, and test both on a copy before you load children in production. "
  "Children use dotted column names, like asset spec dot asset attribute ID. One row per child, with the parent's columns repeated exactly on each line, and the sheet sorted by the parent key. "
  "Add an error column to the header, and every row tells you what went wrong. That saved sheet becomes your audit trail. "
  "A question we often hear: what if a row fails halfway through a parent with children? "
  "Then the whole parent fails, children included, and the error column tells you why. Fix the cause at source, regenerate the sheet, and rerun only the failed parents. "
  "Because the action is AddChange, the rows that already loaded are simply updated again, so a rerun is safe.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "A load sheet (synthetic)", "end": "A question we often hear", "rows": [
       {"t": "Row 1: object structure and main object", "b": "C1: action · D1: where clause for queries", "s": "blue", "at": "Row one names the object structure"},
       {"t": "Row 2: attributes · row 3 onwards: data", "b": "One sheet = one load or one query", "at": "Row two lists the attributes"},
       {"t": "Actions", "b": "Query · Add · Change · AddChange · Sync · Delete", "s": "green", "at": "The actions are query"},
       {"t": "Child objects", "b": "ASSETSPEC.ASSETATTRID … parent columns repeated, sorted by parent", "at": "Children use dotted column names"},
       {"t": "Error column", "b": "Every row reports; the saved sheet is the audit trail", "s": "amber", "at": "Add an error column"}]},
     cards("A Question We Often Hear", [
       ("A row fails halfway through a parent with children?", "", "A question we often hear", "amber"),
       ("The whole parent fails", "Fix at source, regenerate, rerun failed parents", "Then the whole parent fails", "red"),
       ("AddChange makes reruns safe", "", "so a rerun is safe", "green")],
       cols=1, start="A question we often hear")]}},
 {"id": "04", "chapter": "Prepare, Then Load", "bar": "Prepare, then load", "narration":
  "Most load failures are preparation failures. Keep three files apart: the business's source file, a mapping sheet with every rule, and the load sheet, generated by a script. "
  "Then every rehearsal produces the same output from the same input. "
  "And watch Excel. It drops leading zeros, turns part numbers into scientific notation, reinterprets dates by locale, and hides trailing spaces. "
  "Treat keys as text, use ISO dates, and trim everything. "
  "A question we often hear: can't we just let Maximo reject the bad rows? "
  "You can, but forty cryptic integration errors help nobody. Validate first: mandatory values, domains, parents, duplicates, lengths and formats. "
  "Then send the business one clear list of exceptions before the load, not after. "
  "A short list in business language gets fixed in a day. Forty integration messages in a log file get forwarded around for a week.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Three Files, Kept Apart", "end": "And watch Excel", "nodes": [
       {"t": "Source file", "b": "Owned by the business", "at": "the business's source file"},
       {"t": "Mapping sheet", "b": "Every rule, owned by the data lead", "s": "blue", "at": "a mapping sheet"},
       {"t": "Load sheet", "b": "Generated by a script", "s": "green", "at": "the load sheet, generated by a script"}]},
     cards("Excel Traps", [
       ("000123 → 123", "Leading zeros dropped", "drops leading zeros", "red"),
       ("1E05 → 100000", "Scientific notation", "scientific notation", "red"),
       ("03/04 → 4 March?", "Dates by locale", "reinterprets dates by locale", "amber"),
       ("'PUMP ' ≠ 'PUMP'", "Trailing spaces", "hides trailing spaces", "amber")],
       cols=2, start="And watch Excel", end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("Can't we just let Maximo reject the bad rows?", "", "A question we often hear", "amber"),
       ("Validate first", "One clear list of exceptions, before the load", "Validate first", "green")],
       cols=1, start="A question we often hear")]}},
 {"id": "05", "chapter": "The Load Sequence", "bar": "Load sequence", "narration":
  "Maximo data has dependencies, so order matters. Reference data first: domains and classifications. "
  "Then people and labour, companies, items, storerooms and stock. Then locations, parents before children. "
  "Then assets, meters, failure codes, job plans, and only then preventive maintenance. "
  "Organisations, sites, currencies and calendars are usually set up on screen by the technical team, not loaded, because there are only a handful and each one has wide consequences. "
  "Two rules save hours. Load preventive maintenance records inactive, and activate them after review. "
  "And change status in a second pass, because many objects won't accept a status on insert, or enforce the order of status changes. "
  "A synthetic data centre operator learned this on a test system. Two thousand one hundred PMs loaded active, the generation task ran, "
  "and one thousand six hundred and forty work orders appeared overnight. On test, the lesson was free.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "The Load Sequence", "end": "Two rules save hours", "nodes": [
       {"t": "Reference data", "b": "Domains, classifications", "at": "Reference data first"},
       {"t": "People and supply", "b": "Labour, companies, items, stock", "at": "Then people and labour"},
       {"t": "Locations", "b": "Parents before children", "s": "blue", "at": "Then locations"},
       {"t": "Assets and plans", "b": "Meters, failure codes, job plans", "at": "Then assets, meters"},
       {"t": "Preventive maintenance", "b": "Last", "s": "green", "at": "only then preventive maintenance"}]},
     cards("Two Rules That Save Hours", [
       ("Load PMs inactive", "Activate after review", "Load preventive maintenance records inactive", "green"),
       ("Status in a second pass", "", "change status in a second pass", "blue"),
       ("Synthetic: a data centre operator", "2,100 PMs loaded active → 1,640 work orders overnight (test)", "A synthetic data centre operator", "red")],
       start="Two rules save hours")]}},
 {"id": "06", "chapter": "Worked Example: A Location Hierarchy", "bar": "Location hierarchy", "narration":
  "Let's load a synthetic distribution centre: twelve hundred and forty locations, four levels deep. Site, building, zone and bay. "
  "The parent and hierarchy system travel as child columns on the same row. "
  "Sort by level, so every parent arrives before its children. Run on test with a batch size of one and stop on error switched off. "
  "Read every error. Fix it at source, not in the sheet, because you'll load this again in the next rehearsal. Rerun only the failed rows. "
  "Then verify with read-only SQL. Count locations by depth using the ancestor table, so the same query runs on DB2, ORACLE or SQL SERVER. "
  "Expect four levels and zero orphans. "
  "In a synthetic regional airport load of four thousand three hundred assets, the first pass returned three hundred and twelve errors, "
  "most for a classification attribute that didn't exist yet. Two fixes at source, and the second pass came back clean. "
  "A question we often hear: why not set a big batch size and get it over with? "
  "On dirty data, a big batch hides which row broke. Batch size one finds the bad rows. Once the data's clean, raise it and time it.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Synthetic distribution centre: 1,240 locations", "end": "A question we often hear", "rows": [
       {"t": "DC1 → DC1-B01 → DC1-B01-Z03 → DC1-B01-Z03-B017", "b": "Site, building, zone, bay", "s": "blue", "at": "Site, building, zone and bay"},
       {"t": "Sort by level; batch size 1; stop on error off", "b": "", "at": "Sort by level"},
       {"t": "Fix at source, rerun failed rows", "b": "Never patch the sheet", "s": "amber", "at": "Fix it at source"},
       {"t": "Verify by depth with the ancestor table", "b": "1 · 6 · 48 · 1,185 · orphans: 0 · same SQL on DB2, ORACLE, SQL SERVER", "s": "green", "at": "verify with read-only SQL"},
       {"t": "Synthetic airport: 4,300 assets", "b": "312 errors → two fixes at source → clean", "at": "a synthetic regional airport"}]},
     q("Why not set a big batch size and get it over with?")]}},
 {"id": "07", "chapter": "Side Effects and Second Passes", "bar": "Side effects", "narration":
  "Here's the part people forget. Loading through the integration framework means Maximo reacts exactly as it would to a user. "
  "Publish channels can send every new record to other systems. Workflows can start on their own. Escalations act on fresh records. "
  "Agree with each owner what's paused for the load window, write it in the runbook, and name the person who switches it back on. "
  "Then second passes. Pass one loads preventive maintenance inactive. Planners review the real records in Maximo, with job plans attached. "
  "Pass two changes only the key and the status, site by site, so the first wave of work is manageable. "
  "A question we often hear: when is MxLoader the wrong tool? "
  "For millions of history records, daily feeds from other systems, or places where macro workbooks or spreadsheets of personal data aren't allowed. "
  "Use a proper integration or a controlled server-side process instead.",
  "visual": {"kind": "multi", "scenes": [
     cards("Maximo Reacts as It Would to a User", [
       ("Publish channels", "Every new record sent onwards", "Publish channels", "red"),
       ("Workflows and escalations", "Start and act on their own", "Workflows can start", "amber"),
       ("The runbook", "What's paused, and who switches it back on", "write it in the runbook", "green")],
       end="Then second passes"),
     cards("Two Passes", [
       ("Pass one: Add, status inactive", "Planners review the real records", "Pass one loads", "blue"),
       ("Pass two: Change key and status", "Site by site", "Pass two changes only", "green"),
       ("When is MxLoader the wrong tool?", "Millions of history rows · daily feeds · no macros allowed", "A question we often hear", "amber")],
       start="Then second passes")]}},
 {"id": "08", "chapter": "Reconcile and Sign Off", "bar": "Reconcile", "narration":
  "A load is finished when the business agrees the numbers, not when the sheet shows no errors. "
  "Agree control totals in advance: assets by site, specification rows, stock value to the penny. "
  "In a synthetic brewery group, opening stock was four thousand two hundred pounds short. "
  "Forty-one average costs had a currency symbol in the source, and loaded as zero. The fix was in preparation, and the reload matched exactly. "
  "Treat every load that matters as a small migration: a runbook, three rehearsals, saved sheets as evidence, and the API key revoked at the end.",
  "visual": {"kind": "window", "title": "Control totals vs loaded totals (synthetic)", "rows": [
     {"t": "Agree control totals in advance", "b": "Assets by site · specification rows · stock value", "s": "blue", "at": "Agree control totals in advance"},
     {"t": "Stock value difference: £4,212.60", "b": "41 average costs with a currency symbol loaded as zero", "s": "red", "at": "a synthetic brewery group"},
     {"t": "Fixed in preparation; reload matched", "b": "", "s": "green", "at": "the reload matched exactly"},
     {"t": "Runbook", "b": "Freeze · prepare · connect · side effects off · passes · reconcile · restore · revoke key", "at": "Treat every load that matters"}]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Three ideas to take away. Prepare by script. Load in order, inactive first. Reconcile before sign-off. "
  "And thank you to Bruno Portaluri for a tool the Maximo community relies on. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Prepare by script", "at": "Prepare by script"},
     {"t": "Load in order, inactive first", "at": "Load in order, inactive first"},
     {"t": "Reconcile before sign-off", "at": "Reconcile before sign-off"},
     {"t": "MxLoader by Bruno Portaluri", "s": "navy", "at": "thank you to Bruno Portaluri"}]}},
 end_sec(EP, NEXT, "with load sheets and reconciliation scripts"),
]
