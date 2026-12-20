# IBM Maximo 7.6.1.2 to MRI Evolution Migration Guide, Episode 2: Scope, Business Criteria and the Exclusion Register. Narration = captions.
# Source: EVOM Episode 2 article v3.0 and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Synthetic examples only.
import series_cafm_extra as cx
from series_cafm_extra import title_sec, end_sec
from series_evom import meta, cards

cx.SERIES["EVOM"]["label"] = "IBM Maximo 7.6.1.2 to MRI Evolution Migration Guide"
cx.TITLES["EVOM"][7] = "Archiving the Data Left Behind and Retiring IBM Maximo 7.6.1.2"


def q(text, anchor):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor)


EP = meta(2, "Who decides what moves from IBM Maximo 7.6.1.2 to MRI Evolution, and how to prove it: the three faces of a rule, selecting on internal values, "
             "criteria object by object, the exclusion register with hashes and keys, cascades and tie-breaks, phased scope, data quality gates and the evidence pack.")
EP.update({"name": "EVOM_Ep02_v2.0", "narration": "EVOM_Ep02_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
           "source": "EVOM Episode 2 article v3.0 'Scope, Business Criteria and the Exclusion Register' and long-video script v2.0 (scaitechs.com, Insights)"})
EP["sections"] = [
 title_sec("EVOM", 2),
 {"id": "01", "chapter": "Three Faces of a Rule", "bar": "Three faces of a rule", "narration":
  "In the last episode we saw that most Maximo data stays behind when you move to MRI Evolution. "
  "Today's question is simple to ask and hard to answer: who decides what moves, and how do you prove it? "
  "Every selection rule has three faces. A business statement, in plain English, that a data owner signs. "
  "A technical predicate, the exact SQL condition that the database runs. And evidence, that an auditor can check after the event. "
  "Always write them in that order. The business decides; the migration team translates; the register keeps both, plus the evidence of every run. "
  "A question we often hear: why not let the developers write the rules? They know the data best. "
  "They know the data. They don't own the decision. When an auditor asks why a record is missing, \"the script did it\" isn't an answer.",
  "visual": {"kind": "multi", "scenes": [
     cards("Three Faces of a Rule", [
       ("Business statement", "Signed by the data owner", "A business statement, in plain English", "blue"),
       ("Technical predicate", "Run by the database", "A technical predicate"),
       ("Evidence", "Checked by an auditor", "And evidence, that an auditor", "green")],
       end="A question we often hear"),
     q("Why not let the developers write the rules?", "A question we often hear")]}},
 {"id": "02", "chapter": "Internal Values, Not Names", "bar": "Internal values", "narration":
  "First rule of rule writing: select on internal values, never on names. Over the years, organisations rename Maximo statuses. "
  "A status shown as \"done\" might be complete inside. One shown as \"closed pending\" might still be in progress. "
  "Maximo keeps the fixed internal value in the synonym domain table, in the max value column. "
  "So build a status map you can trust. One row per domain and value, and a companion check that lists any value carrying two different internal meanings. "
  "That list should be empty. If it isn't, it's a data quality finding in its own right. "
  "Here's a synthetic example. A retail chain had renamed its \"waiting for parts\" status several times. One of those synonyms had been created by mistake with the internal value complete. "
  "Profiling displayed and internal status side by side showed nine hundred live work orders about to be left behind. "
  "The synonym was corrected in Maximo, and the decision recorded as a rule, before the next dry run. "
  "Two more anchors matter. The history flag: anything flagged as history is excluded, whatever its status says. "
  "And the task flag: child tasks are never judged on their own. They follow their parent work order.",
  "visual": {"kind": "window", "title": "Displayed status vs internal value (synthetic)", "rows": [
     {"t": "DONE  →  COMP", "b": "Shown as done, complete inside", "at": "A status shown as"},
     {"t": "CLOSED-PENDING  →  INPRG", "b": "Shown as closed pending, still in progress", "s": "amber", "at": "closed pending"},
     {"t": "Status map with a companion check", "b": "One row per domain and value; values with two meanings must be none", "s": "blue", "at": "build a status map you can trust"},
     {"t": "Synthetic: a retail chain", "b": "900 'waiting for parts' work orders classed as complete", "s": "red", "at": "A retail chain"},
     {"t": "History flag and task flag", "b": "History excluded; tasks follow their parent", "s": "green", "at": "Two more anchors matter"}],
   "side": [{"t": "Internal values", "b": "Never names", "s": "green", "at": "select on internal values"},
            {"t": "Synonym domain", "b": "Max value column", "at": "in the synonym domain table"}]}},
 {"id": "03", "chapter": "Criteria Object by Object", "bar": "Criteria per object", "narration":
  "Here are the criteria most programmes start from. Work orders move while they're open: waiting approval, approved, scheduled, waiting for material, or in progress. "
  "Complete, closed and cancelled work stays behind. Locations and assets move when they're operating and inside the scope; decommissioned ones stay. "
  "Active preventive maintenance records move with their job plans, if their asset or location moves. "
  "Purchase orders move when they're approved or in progress, and only the current revision. Superseded revisions go to the archive. "
  "Invoices move while they're entered or awaiting approval; paid and cancelled ones stay behind. "
  "Orders on hold are a business decision: some programmes move them, others close them first. Write the decision down either way. "
  "And check one more detail on purchase orders: Maximo keeps every revision, so a query that ignores the revision number can load the same order twice. "
  "And master data is different. It follows references, not status. If a migrated work order points to a craft, an item or a supplier, that record comes too, even if it's marked inactive. "
  "Otherwise the load fails, or worse, the reference is silently dropped.",
  "visual": {"kind": "cards", "heading": "Typical Criteria by Object", "cols": 3, "items": [
     {"t": "Work orders", "b": "Open moves · complete, closed, cancelled stay", "s": "blue", "at": "Work orders move while they're open"},
     {"t": "Locations and assets", "b": "Operating and in scope · decommissioned stay", "at": "Locations and assets move"},
     {"t": "PMs and job plans", "b": "Active, if their asset or location moves", "at": "Active preventive maintenance records"},
     {"t": "Purchase orders", "b": "Approved or in progress · current revision only", "s": "amber", "at": "Purchase orders move"},
     {"t": "Invoices", "b": "Entered or awaiting approval · paid and cancelled stay", "at": "Invoices move"},
     {"t": "Master data", "b": "Follows references, not status", "s": "green", "at": "master data is different"}]}},
 {"id": "04", "chapter": "The Exclusion Register", "bar": "Exclusion register", "narration":
  "Every rule lives in the exclusion register. One row per rule version: an identifier, the object, the business statement, the exact predicate stored as text, "
  "a hash of that text, the child objects excluded with it, the owner and approval, and where the excluded data ends up in the archive. "
  "The hash proves that the condition that ran is the condition that was approved. Change one character, and the hash changes. "
  "That's why rules are never edited in place. Every change is a new version, and the old one stays. "
  "And here's the part most programmes skip. Each time the rules run, the register stores the key of every excluded record, per rule and per run. "
  "Without keys, \"excluded\" is just a number someone typed into a report. With keys, it's evidence. "
  "A question we often hear: storing a million keys per run sounds heavy. Is it really worth it? "
  "A million narrow rows is nothing for a staging database. In one synthetic example, an auditor asked why a high-value asset was missing after go-live. "
  "The team answered in minutes: excluded as decommissioned, by a named rule, approved by the data owner, and sitting in the archive. Keys turn a debate into a lookup.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Exclusion register (synthetic layout)", "end": "A question we often hear", "rows": [
       {"t": "Rule ID and version · object", "b": "One row per rule version", "s": "blue", "at": "One row per rule version"},
       {"t": "Business statement · technical predicate", "b": "The exact predicate stored as text", "at": "the exact predicate stored as text"},
       {"t": "Predicate hash", "b": "Change one character, the hash changes", "s": "amber", "at": "The hash proves"},
       {"t": "Exclusion keys per rule and run", "b": "Without keys, excluded is an assertion; with keys, it is evidence", "s": "green", "at": "stores the key of every excluded record"}],
      "side": [{"t": "Never edited in place", "b": "Every change is a new version", "at": "never edited in place"}]},
     cards("A Question We Often Hear", [
       ("Storing a million keys per run: is it worth it?", "", "A question we often hear", "amber"),
       ("Synthetic: an auditor asks where one asset went", "Answered in minutes from the keys", "an auditor asked", "green")],
       cols=1, start="A question we often hear")]}},
 {"id": "05", "chapter": "Cascades, Conflicts and Tie-Breaks", "bar": "Conflicts and tie-breaks", "narration":
  "Rules interact. An open work order on a decommissioned asset is caught by two rules that disagree. The work order rule says move it. "
  "The asset rule says leave the asset behind. If the code decides silently, nobody can explain the result later. "
  "So every dry run produces a conflict report, grouped into classes, and each class is settled with the business before the next run. "
  "Three tie-breaks are common. Open work wins: the asset and location come too, flagged for review in the target. Master data follows references. And completeness wins over tidiness. "
  "In a synthetic example, a leisure operator excluded every purchase order with any receipt, assuming that meant finished. "
  "Suppliers then invoiced against orders that no longer existed in the new system. "
  "The fix: partly received orders move with their outstanding lines, and the received history goes to the archive. "
  "A question we often hear: where do the tie-breaks live, in the code, or somewhere else? "
  "In the register, as rules of their own, with an owner, like any other rule. Then they show up in the ledger and in the evidence pack.",
  "visual": {"kind": "multi", "scenes": [
     cards("When Rules Disagree", [
       ("Work order rule: move", "An open work order…", "The work order rule says move it", "blue"),
       ("Asset rule: leave", "…on a decommissioned asset", "The asset rule says leave", "red"),
       ("Conflict report every dry run", "Classes settled with the business", "every dry run produces a conflict report", "amber"),
       ("Three common tie-breaks", "Open work wins · master data follows references · completeness over tidiness", "Three tie-breaks are common", "green"),
       ("Synthetic: a leisure operator", "Orders with any receipt excluded; invoices with no order", "a leisure operator", "red"),
       ("The fix", "Outstanding lines move; received history archived", "The fix: partly received orders", "green")],
       cols=3, end="A question we often hear"),
     q("Where do the tie-breaks live: in the code, or somewhere else?", "A question we often hear")]}},
 {"id": "06", "chapter": "Designing for Phases", "bar": "Phases", "narration":
  "Many facilities management programmes move in phases: by region, contract, customer or site group. "
  "So give every rule a scope parameter from the start, and make the cut-off timestamp a parameter too, never the current date inside a rule. "
  "Then two runs on the same snapshot always agree. "
  "In a synthetic science park, phase one hard-coded its site list in eleven scripts. Phase two took three weeks to re-parameterise. "
  "Phase three, built on the parameter table, ran its first dry run in two days. "
  "Each phase also gets its own ledger, stating exactly which criteria its totals reflect.",
  "visual": {"kind": "cards", "heading": "Design for Phases", "cols": 2, "items": [
     {"t": "Scope parameter table", "b": "Run · phase · organisation · site · cut-off", "s": "blue", "at": "give every rule a scope parameter"},
     {"t": "Cut-off as a parameter", "b": "Never the current date inside a rule", "s": "amber", "at": "make the cut-off timestamp a parameter"},
     {"t": "Synthetic: a science park", "b": "Sites hard-coded in eleven scripts; three weeks to fix", "s": "red", "at": "a synthetic science park"},
     {"t": "A ledger per phase", "b": "Totals tied to their criteria", "s": "green", "at": "Each phase also gets its own ledger"}]}},
 {"id": "07", "chapter": "Data Quality Gates", "bar": "Quality gates", "narration":
  "Before any load, run the data quality gates. Mandatory fields: an asset with no description, or with no mapped asset type, is fixed, defaulted, or rejected. "
  "Referential: an asset in an out-of-scope location either brings the location in, or is rejected. Formats: postcodes, phone numbers and email addresses are cleansed. "
  "Domain mapping: a Maximo value with no mapped target value extends the value map, or is rejected. Duplicates are merged before the load. "
  "And text longer than the target field is caught here, not by the loader. "
  "Every gate writes to an error log: the gate, the record key, the action taken, and who approved it. "
  "The number of errors caught before the load is one of the first questions every steering board asks. "
  "A question we often hear: who fixes the errors, the migration team or the business? "
  "The business owns the data, so the business decides. The migration team makes the errors visible, early and every week, so that cleansing doesn't land in the last fortnight before go-live. "
  "Fix in Maximo where you can; default in the transformation only where the data owner agrees.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Data Quality Gates", "end": "A question we often hear", "items": [
       {"t": "Mandatory fields", "at": "Mandatory fields"},
       {"t": "Referential", "at": "Referential:"},
       {"t": "Formats", "at": "Formats:"},
       {"t": "Domain mapping", "at": "Domain mapping:"},
       {"t": "Duplicates", "at": "Duplicates are merged"},
       {"t": "Length", "at": "text longer than the target field"},
       {"t": "Every gate writes to an error log", "at": "Every gate writes to an error log"}]},
     q("Who fixes the errors: the migration team or the business?", "A question we often hear")]}},
 {"id": "08", "chapter": "The Evidence Pack", "bar": "Evidence pack", "narration":
  "After every dry run, produce the same evidence pack. A snapshot of the register with every hash. The records and value excluded per rule. "
  "The conflict report. The data quality log. The scope ledger, where migrated, plus excluded, plus rejected, equals what was in scope. "
  "And a change log of every rule added, changed or retired since the last run, with the reason. "
  "A question we often hear: if I could do only one thing from this episode? "
  "Store the keys. Everything else in the evidence pack can be rebuilt from them. A number can't be rebuilt from anything.",
  "visual": {"kind": "multi", "scenes": [
     cards("The Evidence Pack", [
       ("Register snapshot", "Every hash", "A snapshot of the register", "blue"),
       ("Exclusion summary", "Records and value per rule", "The records and value excluded"),
       ("Conflict report", "", "The conflict report"),
       ("Data quality log", "", "The data quality log"),
       ("Scope ledger", "Migrated + excluded + rejected = in scope", "The scope ledger", "green"),
       ("Change log", "Every rule added, changed or retired", "a change log")],
       cols=3, end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("If I could do only one thing from this episode?", "", "A question we often hear", "amber"),
       ("Store the keys", "A number can't be rebuilt from anything", "Store the keys", "green")],
       cols=1, start="A question we often hear")]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Let's bring it together. Three ideas to take away. "
  "Write the business statement first, and translate it into a rule. Select on internal values, the history flag and the task flag, never on names. "
  "And keep keys, not counts. "
  "The voice in this video is synthetic, and every rule, count and example is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Business statement first", "at": "Write the business statement first"},
     {"t": "Internal values, not names", "at": "Select on internal values"},
     {"t": "Keys, not counts", "at": "keep keys, not counts"}]}},
 end_sec("EVOM", 2, "with the register tables, the conflict query and the quality gates"),
]
