# Academy new topic NT05: Java Customisation vs Automation Scripts in Maximo (Customisation and Upgrades, Episode 5).
# Source: NT05 article v1.0 and long-video script v1.0 (Drive NEW_TOPICS_Dec2026). Narration = captions.
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Synthetic examples only.
import nt_helpers as nt
import series_cafm_extra as cx
from series_evom import cards

CODE, NT, N = "CU", 5, 5
TITLE = "Java Customisation vs Automation Scripts in Maximo"
nt.register(CODE, "Customisation and Upgrades", N, TITLE, count=6)
cx.TITLES[CODE][6] = "Maintaining Customisations Through Upgrades"
THEME, AREA = "maximo", 1
FIRST_LINE = f"SCAITECHS Academy, Customisation and Upgrades, Episode 5: {TITLE}."
RELATED = None


def q(text, anchor):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor)


EP = nt.meta(CODE, NT, N, "",
             "When to write Java and when to write an automation script in Maximo and Maximo Application Suite: the two models, three side-by-side examples, "
             "seven questions for a design review, performance facts and folklore, governance and the customisation register, and what changes in Maximo Application Suite 9.2.",
             "https://www.scaitechs.com/insights",
             "#IBMMaximo #MaximoApplicationSuite #AutomationScripts #Java #Customisation #AssetManagement")
EP["sections"] = [
 nt.title_sec(CODE, N, "Customisation and Upgrades · Episode 5 · SCAITECHS Academy",
              "Customisation and upgrades. Episode five: Java customisation versus automation scripts in Maximo."),
 {"id": "01", "chapter": "Why the Choice Matters Now", "bar": "Why it matters now", "narration":
  "For years, customising Maximo meant writing Java. Extend a class, compile it, rebuild the application, restart the servers. It worked. "
  "It also tied every rule to a build, a deployment window and the one person who understood the class hierarchy. "
  "Automation scripts changed that. Logic written in Python or JavaScript, stored in the database, live the moment you save it. "
  "And in Maximo Application Suite the gap has widened. Every Java change now means a new customisation archive and a redeployment of Manage. "
  "Every change to the Java runtime means recompiling and retesting every class you own. "
  "A question we often hear: so scripts always win? No. But the default has flipped. Today, Java needs a reason. Let's see what that reason looks like.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "How Customisation Moved", "nodes": [
       {"t": "Java classes", "b": "Compile · rebuild · restart", "s": "blue", "at": "customising Maximo meant writing Java"},
       {"t": "Automation scripts", "b": "Python or JavaScript, stored in the database", "s": "green", "at": "Automation scripts changed that"},
       {"t": "Maximo Application Suite", "b": "Java means a customisation archive and a redeployment", "s": "amber", "at": "the gap has widened"}]},
     q("So scripts always win?", "A question we often hear"),
     cards("The Default Has Flipped", [("Today, Java needs a reason", "", "Today, Java needs a reason", "green")], cols=1)]}},
 {"id": "02", "chapter": "Two Models, One Difference", "bar": "Two models", "narration":
  "On the Java side you have business object classes, field classes, cron task classes, integration classes and user interface beans. "
  "Each one is registered in metadata, usually in a class field, and deployed with the application. "
  "On the script side, a script is bound to a launch point. Object launch points fire on initialise, validate, save and delete. "
  "Attribute launch points fire on initialise, validate, run action and retrieve list. Then there are action, condition and integration launch points. "
  "Almost every trade-off comes from one fact. Java lives in the file system, inside the deployed application. "
  "Scripts live in the database, next to the configuration they act on. That decides how you change them, how you control them and what happens at upgrade time. "
  "A question we often hear: and where do the scripts actually live? In the AUTOSCRIPT table, with their launch points beside them. "
  "That's why they travel with the database: in migration packages, in database copies, through upgrades. "
  "It's also why you must export them to version control yourself. The database is where they run, not the master copy.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Two Models", "start": "On the Java side",
      "left": {"title": "Java", "rows": [
        {"t": "MBO classes · field classes", "at": "business object classes, field classes"},
        {"t": "Cron task, integration and bean classes", "at": "cron task classes"},
        {"t": "Registered in metadata, deployed with the application", "at": "registered in metadata"}]},
      "right": {"title": "Automation script", "rows": [
        {"t": "Object launch point", "b": "Initialise · validate · save · delete", "at": "Object launch points fire"},
        {"t": "Attribute launch point", "b": "Initialise · validate · run action · retrieve list", "at": "Attribute launch points fire"},
        {"t": "Action, condition and integration launch points", "at": "action, condition and integration launch points"}]}},
     cards("One Fact Decides Almost Everything", [
       ("Java lives in the file system", "Build and deploy", "Java lives in the file system", "blue"),
       ("Scripts live in the database", "Save and activate", "Scripts live in the database", "green")]),
     q("And where do the scripts actually live?", "A question we often hear"),
     cards("The AUTOSCRIPT Table", [
       ("Travels with the database", "Migration packages · database copies · upgrades", "they travel with the database", "blue"),
       ("Version control is the master", "Export scripts yourself", "export them to version control yourself", "green")])]}},
 {"id": "03", "chapter": "Side by Side: Required Field", "bar": "Required field", "narration":
  "Let's build the same rule both ways. When work order priority is one, a custom justification field becomes required. "
  "In Java, that's a field class of about twenty lines: a constructor, an action method, and a call to set the required flag. "
  "Then you compile, register the class on the priority attribute, rebuild and redeploy. "
  "In a script, it's three lines on an attribute launch point, event run action. Save it, and it's live. "
  "There's a catch on the Java side people miss. If the priority attribute already has a product field class, yours must extend that class, "
  "or you silently lose product behaviour. The script simply runs after the product logic. "
  "A question we often hear: but the Java version is type-checked. A typo in the script only fails when a user hits it. Exactly right. "
  "Compile-time checking is a real Java advantage. With scripts, you replace it with peer review and a test for every event the script is bound to. "
  "If you write the script in JavaScript, the syntax depends on the engine your release ships. "
  "Scripts written for the older Rhino engine needed changes for Nashorn. For long-lived logic, many teams prefer Python.",
  "visual": {"kind": "multi", "scenes": [
     cards("The Requirement", [("Priority 1 makes the justification field required", "Work order · custom field CUSTREASON", "When work order priority is one", "blue")], cols=1),
     {"kind": "code2", "heading": "Same Rule, Two Ways", "start": "In Java, that's a field class",
      "left": {"title": "Java field class (about 20 lines)", "rows": [
        {"t": "public class FldCustWOPriority extends MboValueAdapter", "at": "a field class of about twenty lines"},
        {"t": "action() { ... wo.setFieldFlag(\"CUSTREASON\", MboConstants.REQUIRED, emergency); }", "at": "a call to set the required flag"},
        {"t": "Compile · register · rebuild · redeploy", "s": "amber", "at": "rebuild and redeploy"}]},
      "right": {"title": "Script: attribute launch point, Run action", "rows": [
        {"t": "emergency = (mbo.getInt(\"WOPRIORITY\") == 1)", "at": "it's three lines"},
        {"t": "mbo.setFieldFlag(\"CUSTREASON\", MboConstants.REQUIRED, emergency)", "at": "event run action"},
        {"t": "Save it, and it's live", "s": "green", "at": "Save it, and it's live"}]}},
     cards("The Catch People Miss", [("Extend the product class", "Or silently lose product behaviour", "yours must extend that class", "red")], cols=1),
     q("But the Java version is type-checked. A typo in the script only fails when a user hits it.", "A question we often hear"),
     cards("Scripts: Replace Compile Checks", [
       ("Peer review", "", "peer review", "green"),
       ("A test for every bound event", "", "a test for every event", "green"),
       ("JavaScript engine varies by release", "Rhino to Nashorn needed changes; many teams prefer Python", "the syntax depends on the engine", "amber")])]}},
 {"id": "04", "chapter": "Side by Side: Save Check and Night Job", "bar": "Save check and night job", "narration":
  "Second example: block the save of an emergency job without a justification. In Java, you extend the work order class, override app validate, "
  "and write a matching set class. In a script, it's an object launch point on validate application, and one call to service dot error with a message key. "
  "Here's the hidden cost of Java. The work order object is popular. Add-ons and industry solutions often register their own class on it. "
  "Every Java customisation must slot into one inheritance chain. Two teams can't both extend the same class independently. "
  "Several scripts can attach to the same event without knowing about each other. "
  "A question we often hear: isn't that a risk too? Scripts nobody knows about, all firing on save? It is. "
  "That's why we keep one script per object and event where we can, and put shared logic in a library script. "
  "Third example: a nightly job that closes resolved service requests after fourteen days. Here the code is almost identical. The difference is operational. "
  "The business will ask for twenty-one days at one site. With a script, an administrator changes it this afternoon. With Java, it waits for the next release.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Block an Emergency Save", "start": "Second example",
      "left": {"title": "Java", "rows": [
        {"t": "public class CustWO extends WO", "at": "you extend the work order class"},
        {"t": "appValidate() override + matching set class", "at": "override app validate"}]},
      "right": {"title": "Script: object launch point, Validate application", "rows": [
        {"t": "service.error(\"custwo\", \"reasonrequired\")", "s": "green", "at": "one call to service dot error"}]}},
     {"kind": "flow", "heading": "One Inheritance Chain", "nodes": [
       {"t": "Product WO class", "at": "The work order object is popular"},
       {"t": "Add-on class", "at": "Add-ons and industry solutions"},
       {"t": "Your class?", "b": "Two teams can't both extend it", "s": "red", "at": "one inheritance chain"}]},
     q("Isn't that a risk too? Scripts nobody knows about, all firing on save?", "A question we often hear"),
     cards("Keep Scripts Tidy", [
       ("One script per object and event", "", "one script per object and event", "green"),
       ("Shared logic in a library script", "", "a library script", "green")]),
     cards("Nightly Job: Close Resolved Requests", [
       ("Code almost identical", "Java cron task or script cron task", "the code is almost identical", "blue"),
       ("21 days at one site?", "Script: this afternoon · Java: next release", "an administrator changes it this afternoon", "green")])]}},
 {"id": "05", "chapter": "The Seven Questions", "bar": "Seven questions", "narration":
  "So how do you decide in a design review without a two-hour debate? We use seven questions. "
  "One: is there a script hook for this? Two: how heavy is the processing? Three: how often will the rule change? Four: who will maintain it? "
  "Five: does it need third-party libraries? Six: does it touch user interface classes? Seven: how sensitive is the code? "
  "If four or more answers point to scripts, use a script. If there's no hook, or you genuinely need external libraries, Java is usually unavoidable. "
  "Either way, record the decision in the customisation register. "
  "A question we often hear: what about logic we don't want people to read or change? That's question seven. "
  "Scripts are visible to anyone who can open the automation scripts application. Restrict that access first. Java is rarely the only answer to a security question. "
  "And it isn't binary. Thin scripts calling a shared library. A Java engine for a heavy, stable calculation, with scripts deciding when to call it. "
  "Or prototype in a script, and port only the proven hot path to Java.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Seven Questions", "items": [
       {"t": "1. Is there a script hook?", "at": "is there a script hook"},
       {"t": "2. How heavy is the processing?", "at": "how heavy is the processing"},
       {"t": "3. How often will the rule change?", "at": "how often will the rule change"},
       {"t": "4. Who will maintain it?", "at": "who will maintain it"},
       {"t": "5. Third-party libraries?", "at": "third-party libraries"},
       {"t": "6. User interface classes?", "at": "user interface classes"},
       {"t": "7. How sensitive is the code?", "at": "how sensitive is the code"}]},
     cards("The Rule", [
       ("Four or more point to scripts", "Use a script", "four or more answers point to scripts", "green"),
       ("No hook, or external libraries", "Java is usually unavoidable", "Java is usually unavoidable", "amber"),
       ("Either way", "Record it in the customisation register", "record the decision", "blue")]),
     q("What about logic we don't want people to read or change?", "A question we often hear"),
     cards("Hybrid Patterns", [
       ("Thin script, shared library", "", "Thin scripts calling a shared library", "blue"),
       ("Java engine, script rules", "", "A Java engine for a heavy, stable calculation", "blue"),
       ("Script first, Java when proven", "", "prototype in a script", "green")])]}},
 {"id": "06", "chapter": "Performance: Real and Folklore", "bar": "Performance", "narration":
  "Scripts are slow is the most common argument for Java, and it's only partly true. Maximo caches compiled scripts. "
  "For a validation or a save check, the overhead is usually invisible next to the database calls. "
  "In one synthetic example, a logistics operator added an initialise script to the asset object to show days since the last inspection. "
  "Five hundred rows on the list tab meant five hundred history lookups. Twelve seconds to load. The fix wasn't Java. It was design: "
  "store the last inspection date when the inspection completes, and calculate only for the record on screen. Under a second. "
  "A question we often hear: so when does Java really win on speed? Tight loops over very large sets, and complex in-memory work. "
  "But if the slow part is SQL, rewriting it in Java changes nothing. Measure first, with the script and SQL loggers, on a test system. "
  "And watch the logging. Debug level left on in production can cost more than the script itself.",
  "visual": {"kind": "multi", "scenes": [
     cards("It Depends Where", [
       ("Compiled scripts are cached", "", "Maximo caches compiled scripts", "green"),
       ("Validation or save check", "Overhead usually invisible", "the overhead is usually invisible", "green")]),
     cards("Synthetic Scenario: A Logistics Operator", [
       ("Initialise script on the asset list", "500 rows, 500 history lookups", "Five hundred rows on the list tab", "red"),
       ("12 seconds to load", "", "Twelve seconds to load", "red"),
       ("Design fix, not Java", "Store the date; calculate for the record on screen: under a second", "Under a second", "green")]),
     q("So when does Java really win on speed?", "A question we often hear"),
     cards("Measure First", [
       ("Java wins", "Tight loops over very large sets · in-memory work", "Tight loops over very large sets", "blue"),
       ("Slow SQL stays slow", "Rewriting it in Java changes nothing", "rewriting it in Java changes nothing", "amber"),
       ("Script and SQL loggers", "On a test system; no debug level in production", "Measure first", "green")])]}},
 {"id": "07", "chapter": "Governance and the Register", "bar": "Governance", "narration":
  "The serious objection to scripts is control. Anyone with access can change production logic in a browser. That's a governance problem, with standard answers. "
  "Restrict the automation scripts application to a few administrators. Promote with migration packages, never by retyping. Keep the master copy in version control. "
  "Name scripts consistently, log with named loggers, and retest everything on every upgrade. "
  "In a synthetic pharmaceutical example, the quality team first insisted on Java only. A governed script model, with a weekly comparison between the database and the release tag, "
  "passed a mock audit. The next year brought fourteen rule changes, all traceable, none needing a restart. "
  "Whatever the mix, keep a register: one row per customisation, with owner, test case and upgrade notes. It costs minutes now and saves weeks at upgrade time. "
  "It's also your best friend in a design review. One filter shows every rule already touching the object you're about to change.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Govern Scripts Like Code", "items": [
       {"t": "Restrict editing to a few administrators", "at": "Restrict the automation scripts application"},
       {"t": "Promote with migration packages", "at": "Promote with migration packages"},
       {"t": "Version control is the master", "at": "Keep the master copy in version control"},
       {"t": "Naming convention and named loggers", "at": "Name scripts consistently"},
       {"t": "Retest on every upgrade", "at": "retest everything on every upgrade"}]},
     cards("Synthetic Scenario: A Pharmaceutical Manufacturer", [
       ("Governed script model", "Weekly database versus release tag comparison", "A governed script model", "blue"),
       ("Mock audit passed", "", "passed a mock audit", "green"),
       ("14 rule changes in a year", "All traceable, no restarts", "fourteen rule changes", "green")]),
     {"kind": "window", "title": "Customisation Register", "rows": [
       {"t": "ID · requirement · type", "at": "one row per customisation"},
       {"t": "Objects · events", "at": "every rule already touching the object"},
       {"t": "Owner · test case · upgrade notes", "s": "green", "at": "with owner, test case and upgrade notes"}]}]}},
 {"id": "08", "chapter": "What Changes in Maximo Application Suite 9.2", "bar": "Maximo Application Suite 9.2", "narration":
  "In Maximo 7.6.1, Java meant copying classes and rebuilding the EAR. In Maximo Manage, Java goes into a customisation archive that mirrors the Maximo folder structure. "
  "The operator builds new images and restarts the server bundles. Scripts? Still save and activate. "
  "And the runtime keeps moving. IBM has published guidance for Java 17 in the 9.1 timeframe, and for Java 25 with 9.2. "
  "Each step means recompiling and retesting every class in your archive. Every class you convert to a script is one less to rebuild. "
  "If you're converting, map each method to an event. Init becomes an object initialise launch point. App validate becomes validate application. "
  "Field validate and action become attribute validate and run action. Cron action becomes the script cron task. "
  "Where there's no event to map to, that's a genuine reason to keep the Java.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Deployment: Then and Now", "start": "In Maximo 7.6.1",
      "left": {"title": "Maximo 7.6.1", "rows": [
        {"t": "Copy classes · rebuild the EAR · redeploy", "at": "rebuilding the EAR"},
        {"t": "Scripts: save and activate", "s": "green", "at": "Still save and activate"}]},
      "right": {"title": "Maximo Manage", "rows": [
        {"t": "Customisation archive · operator rebuilds images · restart", "at": "a customisation archive"},
        {"t": "Scripts: save and activate", "s": "green", "at": "Still save and activate"}]}},
     {"kind": "flow", "heading": "The Runtime Keeps Moving", "note": "Confirm for your release.", "nodes": [
       {"t": "Java 8", "b": "Older installations", "at": "the runtime keeps moving"},
       {"t": "Java 17", "b": "9.1 timeframe", "at": "Java 17 in the 9.1 timeframe"},
       {"t": "Java 25", "b": "With 9.2", "s": "amber", "at": "Java 25 with 9.2"}]},
     {"kind": "window", "title": "Converting Java Methods to Events", "rows": [
       {"t": "init  →  object Initialise", "at": "Init becomes an object initialise launch point"},
       {"t": "appValidate  →  Validate application", "at": "App validate becomes validate application"},
       {"t": "field validate / action  →  Validate / Run action", "at": "Field validate and action"},
       {"t": "cronAction  →  script cron task", "at": "Cron action becomes the script cron task"},
       {"t": "No event to map to?  Keep the Java", "s": "amber", "at": "a genuine reason to keep the Java"}]}]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Scripts by default, Java by justification. Govern scripts like code. And remember that every Java class is an upgrade cost. "
  "The full article, with all the side-by-side code, is on the SCAITECHS website. "
  "The voice in this video is AI-generated. Examples are synthetic; always validate with the vendor's documentation and your own testing.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Scripts by default, Java by justification", "at": "Scripts by default"},
     {"t": "Govern scripts like code", "at": "Govern scripts like code"},
     {"t": "Every Java class is an upgrade cost", "at": "every Java class is an upgrade cost"}]}},
 nt.end_sec(CODE, N,
            "Read the full article at www.scaitechs.com, in Insights. Next in the series, episode six: maintaining customisations through upgrades. "
            "Subscribe to follow the series. Thanks for watching.",
            "Episode 6: Maintaining Customisations Through Upgrades"),
]
