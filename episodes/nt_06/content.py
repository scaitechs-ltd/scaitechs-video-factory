# Academy new topic NT06: Maintaining Customisations Through Upgrades (Customisation and Upgrades, Episode 6).
# Source: NT06 article v1.0 and long-video script v1.0 (Drive NEW_TOPICS_Dec2026). Narration = captions.
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Synthetic examples only.
import nt_helpers as nt
import series_cafm_extra as cx
from series_evom import cards

CODE, NT, N = "CU", 6, 6
TITLE = "Maintaining Customisations Through Upgrades"
nt.register(CODE, "Customisation and Upgrades", N, TITLE, count=6)
cx.TITLES[CODE][5] = "Java Customisation vs Automation Scripts in Maximo"
THEME, AREA = "maximo", 1
FIRST_LINE = f"SCAITECHS Academy, Customisation and Upgrades, Episode 6: {TITLE}, Maximo 7.6.1 to Maximo Application Suite 9.2."
RELATED = ("Related: Episode 5, Java Customisation vs Automation Scripts in Maximo, and the Moving to Maximo Application Suite 9.2 series, "
           "in the SCAITECHS Academy at www.scaitechs.com.")


def q(text, anchor):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor)


EP = nt.meta(CODE, NT, N, "",
             "How to keep Maximo customisations working through the upgrade from Maximo 7.6.1 to Maximo Application Suite 9.2: what counts as a customisation, "
             "five changes at once, an inventory from the system, retire first, Java, scripts, screens and SQL, the customisation archive, and testing that makes failures loud.",
             "https://www.scaitechs.com/insights",
             "#IBMMaximo #MaximoApplicationSuite #Upgrade #Customisation #OpenShift #AssetManagement")
EP["sections"] = [
 nt.title_sec(CODE, N, "Customisation and Upgrades · Episode 6 · SCAITECHS Academy",
              "Customisation and upgrades. Episode six: maintaining customisations through upgrades, from Maximo 7.6.1 to Maximo Application Suite 9.2."),
 {"id": "01", "chapter": "Upgrades Break What You Added", "bar": "What upgrades break", "narration":
  "An upgrade rarely breaks the product. It breaks the things you added to the product. And it breaks them quietly. "
  "A validation that no longer fires. A report that runs, but returns a different total. An interface that accepts every message and drops one field. "
  "None of them raise an error on upgrade day. "
  "A question we often hear: we upgraded fix packs for years without drama. Why is this one different? "
  "Because this time the deployment model, the Java runtime, the application server and the security model all change at once. "
  "And afterwards, updates come far more often. So we need a method, not a heroic weekend.",
  "visual": {"kind": "multi", "scenes": [
     cards("Silent Breaks", [
       ("A validation that no longer fires", "", "A validation that no longer fires", "red"),
       ("A report with a different total", "", "returns a different total", "red"),
       ("An interface that drops one field", "", "drops one field", "red")]),
     q("We upgraded fix packs for years without drama. Why is this one different?", "A question we often hear"),
     cards("Four Changes at Once", [
       ("Deployment model", "", "the deployment model", "blue"),
       ("Java runtime", "", "the Java runtime", "blue"),
       ("Application server", "", "the application server", "blue"),
       ("Security model", "", "the security model", "blue"),
       ("A method, not a heroic weekend", "", "we need a method", "green")], cols=2)]}},
 {"id": "02", "chapter": "What Counts as a Customisation", "bar": "What counts", "narration":
  "Ask a team for its customisations and you usually get the Java classes. That's perhaps a third of the list. "
  "Our working definition is broader: anything that makes your system behave differently from a clean installation of the same release. "
  "That includes the data model, automation scripts, Application Designer changes, workflows, escalations, saved queries, integrations, reports, system properties, "
  "and the server configuration that used to live with the infrastructure team. "
  "Two layers deserve a spotlight. Stored SQL, hidden in queries, conditions, relationships and reports, is the most frequent source of silent errors. "
  "And server configuration, like web.xml changes or JVM arguments, is the most often forgotten. "
  "In Maximo Application Suite, none of it is copied. It's re-expressed through suite and operator configuration, or retired.",
  "visual": {"kind": "multi", "scenes": [
     cards("Working Definition", [("Anything that behaves differently from a clean installation of the same release", "", "anything that makes your system behave differently", "blue")], cols=1),
     cards("Layers of Customisation", [
       ("Java code", "", "you usually get the Java classes", "blue"),
       ("Data model and scripts", "", "the data model, automation scripts", "blue"),
       ("Screens, workflows, escalations", "", "Application Designer changes", "blue"),
       ("Queries, integrations, reports", "", "saved queries, integrations, reports", "blue"),
       ("Properties and server configuration", "", "system properties", "blue")], cols=2),
     cards("Two Layers in the Spotlight", [
       ("Stored SQL", "Most frequent source of silent errors", "Stored SQL, hidden in queries", "amber"),
       ("Server configuration", "web.xml, JVM arguments: most often forgotten", "server configuration, like web.xml", "amber"),
       ("Nothing is copied", "Re-expressed through suite and operator configuration, or retired", "none of it is copied", "green")])]}},
 {"id": "03", "chapter": "Why This Upgrade Is Different", "bar": "Why it's different", "narration":
  "Five things change together. First, deployment. In Maximo 7.6.1, you copied classes and rebuilt the EAR. "
  "In Maximo Manage, the operator on Red Hat OpenShift builds images from the product and your customisation archive. "
  "Second, the Java runtime. Most older installations ran Java 8. IBM has published guidance for Java 17 in the 9.1 timeframe, asking customers to recompile custom classes, "
  "and further guidance for Java 25 with 9.2. Two runtime changes, two recompile-and-retest cycles. "
  "Third, WebSphere Application Server gives way to WebSphere Liberty in containers. Code that wrote to a local folder or used server-specific names needs review. "
  "Fourth, authentication moves to the suite's identity layer, which affects integrations. External callers that used basic credentials against the old server "
  "will need a supported method, such as API keys, confirmed for your release. Fifth, the product itself has moved on. Some of your customisations now duplicate standard features. "
  "A question we often hear: what's the minimum version we can upgrade from? IBM documents the supported path and minimum levels, and they change over time. "
  "Confirm them for your release before you plan. And if the database platform is changing too, move the platform first, on the same release.",
  "visual": {"kind": "multi", "scenes": [
     cards("Five Changes Together", [
       ("1. Deployment", "EAR rebuild → operator builds images on Red Hat OpenShift", "First, deployment", "blue"),
       ("2. Java runtime", "Java 8 → Java 17 → Java 25: recompile and retest", "Second, the Java runtime", "amber"),
       ("3. Application server", "WebSphere Application Server → WebSphere Liberty in containers", "Third, WebSphere Application Server", "blue"),
       ("4. Security and identity", "Basic credentials → API keys, confirmed for your release", "Fourth, authentication", "blue"),
       ("5. Product changes", "Some customisations now duplicate standard features", "Fifth, the product itself has moved on", "green")], cols=2),
     q("What's the minimum version we can upgrade from?", "A question we often hear"),
     cards("Plan the Path", [
       ("Confirm for your release", "IBM documents the path and minimum levels", "Confirm them for your release", "amber"),
       ("Platform first, on the same release", "If the database platform changes too", "move the platform first", "green")])]}},
 {"id": "04", "chapter": "Inventory From the System", "bar": "Inventory", "narration":
  "The inventory comes from the system, not from memory. A few portable queries on the metadata list every object, attribute and cron task whose class isn't a product class. "
  "They run unchanged on DB2, ORACLE and SQL SERVER. "
  "Then compare what's registered with what's actually on disk. Registered but missing means it's broken today. "
  "On disk but not registered means dead code, or something called indirectly. Then find the source code for every class, and record the gaps. "
  "Missing source is a critical path item. "
  "Do the same for the database-held layers: export every automation script, list modified applications, and flag every report that carries hand-written SQL. "
  "One row per item, with an owner and a test case. "
  "In a synthetic rail example, the inventory found a field class on the asset status. No team claimed it and the source was lost. "
  "Testing showed it blocked decommissioning assets with open work. The business wanted that rule. It was rebuilt as a script with a named owner and a test case. "
  "For the first time, the rule was documented.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Portable Metadata Queries", "rows": [
       {"t": "SELECT objectname, classname FROM maxobjectcfg", "at": "A few portable queries on the metadata"},
       {"t": "WHERE classname NOT LIKE 'psdi.%' AND classname NOT LIKE 'com.ibm.%'", "at": "whose class isn't a product class"},
       {"t": "Same pattern for attributes and cron tasks", "at": "every object, attribute and cron task"},
       {"t": "Runs unchanged on DB2, ORACLE and SQL SERVER", "s": "green", "at": "They run unchanged"}]},
     {"kind": "code2", "heading": "Registered Versus On Disk", "start": "Then compare what's registered",
      "left": {"title": "Registered in metadata", "rows": [
        {"t": "Registered but missing on disk", "b": "Broken today", "s": "red", "at": "Registered but missing"}]},
      "right": {"title": "Present on disk", "rows": [
        {"t": "On disk but not registered", "b": "Dead code, or called indirectly", "s": "amber", "at": "On disk but not registered"},
        {"t": "Missing source code", "b": "Critical path item", "s": "red", "at": "Missing source is a critical path item"}]}},
     {"kind": "check", "heading": "Database-Held Layers", "items": [
       {"t": "Export every automation script", "at": "export every automation script"},
       {"t": "List modified applications", "at": "list modified applications"},
       {"t": "Flag reports with hand-written SQL", "at": "flag every report"},
       {"t": "One row per item: owner and test case", "at": "One row per item"}]},
     cards("Synthetic Scenario: A Rail Operator", [
       ("A field class nobody owned", "Source lost", "a field class on the asset status", "red"),
       ("Blocked decommissioning with open work", "The business wanted that rule", "The business wanted that rule", "amber"),
       ("Rebuilt as a script", "Named owner, test case, documented", "rebuilt as a script", "green")])]}},
 {"id": "05", "chapter": "Classify: Retire First", "bar": "Retire first", "narration":
  "Every item gets exactly one decision. And the first decision to consider is always: retire it. "
  "Retire, replace with configuration, convert to a script, carry forward unchanged, carry forward with changes, or rebuild. "
  "Technical teams tend to carry everything forward to be safe. That's exactly how upgrade scope doubles. "
  "A question we often hear: how do you get a business owner to agree to retire something? "
  "Ask one question: if this disappeared tomorrow, who would notice, and how? If nobody can answer, you've found a candidate. "
  "Classify with the business owner in the room, not after the meeting.",
  "visual": {"kind": "multi", "scenes": [
     cards("One Decision per Item", [
       ("Retire", "Always considered first", "retire it", "green"),
       ("Replace with configuration", "", "replace with configuration", "blue"),
       ("Convert to script", "", "convert to a script", "blue"),
       ("Carry forward", "", "carry forward unchanged", "blue"),
       ("Carry forward with changes", "", "carry forward with changes", "blue"),
       ("Rebuild", "", "or rebuild", "amber")], cols=3),
     q("How do you get a business owner to agree to retire something?", "A question we often hear"),
     cards("The Retirement Question", [
       ("If this disappeared tomorrow, who would notice, and how?", "", "who would notice", "amber"),
       ("Business owner in the room", "Not after the meeting", "Classify with the business owner in the room", "green")])]}},
 {"id": "06", "chapter": "Java, Scripts, Screens and SQL", "bar": "Java, scripts, screens, SQL", "narration":
  "For Java that survives: put the source in version control, check the parent class in the new release, recompile for the target runtime, "
  "and remove anything that assumes one server. "
  "A classic example: a class that writes an export file to a local folder. In containers, local storage is temporary and several pods run the same code. "
  "Move the target to a shared, configured endpoint that any pod can reach. "
  "Scripts move with the database, which is why they're forgotten. Check JavaScript engine syntax, product methods they call directly, hard-coded paths and stored SQL. "
  "Screens changed in Application Designer may not merge cleanly with new product versions. Compare them with a clean install of the target, "
  "and keep heavy changes in cloned applications. "
  "And search every piece of stored SQL. Even without a platform change, new columns and changed values can shift results. "
  "A question we often hear: and our add-ons? We have two industry solutions installed. "
  "Install them at versions compatible with your target Manage level, in the documented order. "
  "Any class of yours that extends an add-on class must be rebuilt against the new add-on libraries. Check compatibility before you fix the plan, not after.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Java That Survives", "items": [
       {"t": "Source in version control", "at": "put the source in version control"},
       {"t": "Check the parent class in the new release", "at": "check the parent class"},
       {"t": "Recompile for the target runtime", "at": "recompile for the target runtime"},
       {"t": "Remove single-server assumptions", "at": "remove anything that assumes one server"}]},
     {"kind": "code2", "heading": "Local Folder to Shared Endpoint", "start": "A classic example",
      "left": {"title": "Before", "rows": [
        {"t": "new File(\"/opt/maximo/exports/...\")", "b": "Temporary storage; several pods", "s": "red", "at": "writes an export file to a local folder"}]},
      "right": {"title": "After", "rows": [
        {"t": "Endpoint read from a system property", "at": "a shared, configured endpoint"},
        {"t": "Handed to a configured integration target", "b": "Any pod can reach it", "s": "green", "at": "any pod can reach"}]}},
     cards("Scripts, Screens and SQL", [
       ("Scripts", "Engine syntax · product methods · paths · stored SQL", "Scripts move with the database", "blue"),
       ("Screens", "Compare with a clean install; heavy changes in cloned applications", "Screens changed in Application Designer", "blue"),
       ("Stored SQL", "New columns and changed values shift results", "search every piece of stored SQL", "amber")]),
     q("And our add-ons? We have two industry solutions installed.", "A question we often hear"),
     cards("Add-Ons", [
       ("Compatible versions, documented order", "", "versions compatible with your target Manage level", "blue"),
       ("Rebuild classes that extend add-ons", "", "must be rebuilt against the new add-on libraries", "amber"),
       ("Check compatibility before you fix the plan", "", "Check compatibility before you fix the plan", "green")])]}},
 {"id": "07", "chapter": "The Customisation Archive", "bar": "Customisation archive", "narration":
  "File-based customisations reach Maximo Manage in a customisation archive. Its structure mirrors the Maximo installation folders: "
  "classes under business objects, DBC scripts under tools, your product XML under properties, plus deployment descriptors and extra Liberty files if you need them. "
  "You give Manage the archive location, reachable from OpenShift, and the operator builds the images and runs the database update with your scripts. "
  "Five rules. Version every archive. Build it from version control in a pipeline, never from a laptop. Keep it small, because every class is a recompile at the next runtime change. "
  "Never include product files. And for web.xml, start from the target release's file and re-apply only your changes. "
  "A question we often hear: can't we just copy last year's web.xml across? That's how product changes get overwritten and deployments fail. Start from the new file, every time.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Customisation Archive", "rows": [
       {"t": "applications/maximo/businessobjects/classes/cust/...", "at": "classes under business objects"},
       {"t": "tools/maximo/en/cust/...dbc", "at": "DBC scripts under tools"},
       {"t": "applications/maximo/properties/product/a_customer.xml", "at": "your product XML under properties"},
       {"t": "deployment/... · additional-server-files/", "at": "deployment descriptors and extra Liberty files"},
       {"t": "Operator builds images and runs the database update", "s": "green", "at": "the operator builds the images"}]},
     {"kind": "check", "heading": "Five Archive Rules", "items": [
       {"t": "Version every archive", "at": "Version every archive"},
       {"t": "Build from version control in a pipeline", "at": "Build it from version control"},
       {"t": "Keep it small", "at": "Keep it small"},
       {"t": "No product files", "at": "Never include product files"},
       {"t": "Start web.xml from the target release", "at": "start from the target release's file"}]},
     q("Can't we just copy last year's web.xml across?", "A question we often hear")]}},
 {"id": "08", "chapter": "Testing That Makes Failures Loud", "bar": "Testing", "narration":
  "Most upgrade defects are silent, so testing has to make them loud. Raise log levels and search for class loading, script and SQL errors. "
  "Fire every hook on every event it's bound to. Run the business scenarios. Replay real integration messages. "
  "Capture those messages from the source system before the upgrade, so you can replay exactly the same traffic afterwards. "
  "And test reports after every runtime change, because the reporting engine moves too. "
  "Then reconcile business answers. In a synthetic hospital example, every report opened. But planned maintenance compliance jumped from ninety-four point one "
  "to ninety-six point eight per cent for the same month. A script called a product method whose behaviour had changed, and some work orders dropped out of the denominator. "
  "Without reconciliation, it would have been celebrated. "
  "Rehearse the full upgrade three times on production-sized data. The first finds problems, the second proves the fixes, the third proves the timing.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Make Failures Loud", "items": [
       {"t": "Deployment checks: raise log levels", "at": "Raise log levels"},
       {"t": "Hook tests: every hook, every event", "at": "Fire every hook"},
       {"t": "Business scenarios", "at": "Run the business scenarios"},
       {"t": "Replay captured integration messages", "at": "Replay real integration messages"},
       {"t": "Reports after every runtime change", "at": "test reports after every runtime change"}]},
     cards("Synthetic Scenario: A Hospital Estates Team", [
       ("Compliance 94.1 % → 96.8 %", "Same month, same data", "ninety-four point one", "red"),
       ("A product method changed", "Work orders dropped out of the denominator", "dropped out of the denominator", "amber"),
       ("Reconciliation caught it", "Otherwise it would have been celebrated", "it would have been celebrated", "green")]),
     {"kind": "flow", "heading": "Three Rehearsals", "nodes": [
       {"t": "Rehearsal 1", "b": "Finds problems", "at": "The first finds problems"},
       {"t": "Rehearsal 2", "b": "Proves the fixes", "at": "the second proves the fixes"},
       {"t": "Rehearsal 3", "b": "Proves the timing", "s": "green", "at": "the third proves the timing"}]}]}},
 {"id": "09", "chapter": "Make the Next Update Boring", "bar": "Takeaways", "narration":
  "After go-live, the goal is simple: make the next update boring. "
  "In a synthetic food manufacturing example, a Java runtime change arrived within a year of go-live. Because the team had a register, a pipeline and an automated regression set, "
  "it became a two-week task: recompile, run the tests, fix two classes, publish a new archive version. "
  "In the same period they converted five classes to scripts, so the next change will be smaller still. "
  "Keep the register alive. Automate the regression set. Build the archive in a pipeline. Read every release note with the register open. "
  "Inventory from the system, retire before you rebuild, and reconcile business answers. The full article and checklist are on the SCAITECHS website. "
  "The voice in this video is AI-generated. Examples are synthetic; always validate with the vendor's documentation and your own testing.",
  "visual": {"kind": "multi", "scenes": [
     cards("Synthetic Scenario: A Food Manufacturer", [
       ("Runtime change within a year", "", "a Java runtime change arrived", "blue"),
       ("Two-week task", "Register · pipeline · automated regression set", "it became a two-week task", "green"),
       ("Five classes converted to scripts", "The next change will be smaller", "converted five classes to scripts", "green")]),
     {"kind": "check", "heading": "Three Takeaways", "items": [
       {"t": "Inventory from the system", "at": "Inventory from the system"},
       {"t": "Retire before you rebuild", "at": "retire before you rebuild"},
       {"t": "Reconcile business answers", "at": "reconcile business answers"}]}]}},
 nt.end_sec(CODE, N,
            "Read the full article and checklist at www.scaitechs.com, in Insights. Related: episode five, Java customisation versus automation scripts, "
            "and the Moving to Maximo Application Suite 9.2 series. Subscribe to follow the series. Thanks for watching.",
            "Related: Episode 5 · Moving to Maximo Application Suite 9.2"),
]
