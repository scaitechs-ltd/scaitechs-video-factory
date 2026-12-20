# Episode 0 content (remake v2.0): Moving to Maximo Application Suite 9.2: The Series in Under 4 Minutes.
# Source: Episodes 1 to 10 of "Moving to Maximo Application Suite 9.2" and their guides (scaitechs.com, Guides). Overview only; no new facts.
# Narration = captions. Presenter-free version: presenter lines are narration; the viewer question is spoken by the narrator and shown as a card.
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec

EP = ep_meta(0, "Episodes 1 to 10 of 'Moving to Maximo Application Suite 9.2' and their guides v2.0 (scaitechs.com, Guides)", version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["series_line"] = "Moving to Maximo Application Suite 9.2, Episode 0: Series Introduction."

T = title_sec(0)
T["narration"] = "Moving to Maximo Application Suite 9.2. The whole series, in under four minutes."

E = end_sec("13", 0,
  "Thanks for watching. The voice in this video is synthetic. Validate every change with your own testing.",
  title="Moving to Maximo Application Suite 9.2")
E["visual"]["next"] = "Start with Episode 10: Pre-Migration Discovery · Then Episodes 1 to 9 in order"


def ep_card(sid, n, title, narration, takeaway, a_title, a_take, s="blue"):
    """One card pair per episode: number and title, then the key takeaway."""
    return {"id": sid, "chapter": f"Episode {n}: {title}", "bar": f"Ep {n}", "narration": narration,
            "visual": {"kind": "cards", "heading": f"Episode {n}", "cols": 2, "items": [
                {"t": f"Episode {n}", "b": title, "s": "navy", "at": a_title},
                {"t": "Remember", "b": takeaway, "s": s, "at": a_take}]}}


EP["sections"] = [
 T,

 {"id": "01", "chapter": "Why This Series", "narration":
  "Ten episodes, one route: from Maximo 7.6.1.2 on ORACLE, to Maximo Application Suite 9.2 on DB2, in the cloud. "
  "Here is the one thing to remember from each.",
  "visual": {"kind": "flow", "heading": "Ten episodes, one route", "nodes": [
     {"t": "Maximo 7.6.1.2 on ORACLE", "b": "Where many estates are today", "at": "from Maximo 7.6.1.2 on ORACLE"},
     {"t": "Maximo 7.6.1.2 on DB2", "b": "Change the database first", "s": "blue", "at": "Ten episodes, one route"},
     {"t": "Maximo Application Suite 9.2 on DB2", "b": "Red Hat OpenShift, in the cloud", "s": "green", "at": "to Maximo Application Suite 9.2 on DB2"}]}},

 ep_card("02", 1, "Moving Maximo 7.6.1.2 from ORACLE to DB2",
  "Episode one: moving Maximo 7.6.1.2 from ORACLE to DB2. Change the database first, on the same release. "
  "What breaks Go-Live isn't the data copy; it's the ORACLE SQL stored as data in queries, conditions and scripts.",
  "Same version first. Find the SQL stored as data.", "Episode one", "Change the database first"),

 ep_card("03", 2, "BIRT and Cognos reports to DB2",
  "Episode two: BIRT and Cognos reports to DB2. Every report data set is ORACLE SQL in disguise. "
  "Scan every design, rewrite what needs it, and compare report totals between the old and new systems.",
  "Scan every report. Compare totals, not just layouts.", "Episode two", "Scan every design"),

 ep_card("04", 3, "Maximo Application Suite 9.2 on OpenShift with DB2",
  "Episode three: Maximo Application Suite 9.2 on OpenShift with DB2. Operators now run the platform. "
  "Design DB2 storage, high availability and backups on day one, not after the first incident.",
  "Operators run the platform. Design DB2 storage, HADR and backup on day one.", "Episode three", "Design DB2 storage"),

 ep_card("05", 4, "OpenShift, Azure and DB2 for Maximo teams",
  "Episode four: OpenShift, Azure and DB2 for Maximo teams. The jobs stay the same; the tools change. "
  "Restarting a server becomes rolling a deployment, adding capacity becomes raising a replica count, and you never edit files inside a pod.",
  "Same jobs, new tools. Never edit inside a pod.", "Episode four", "The jobs stay the same", "green"),

 ep_card("06", 5, "Choosing the Maximo database on Azure",
  "Episode five: choosing the Maximo database on Azure. Manage supports DB2, ORACLE and SQL SERVER, and the upgrade itself can't change engines. "
  "For any managed database service, get IBM's support in writing.",
  "DB2, ORACLE or SQL SERVER. The upgrade can't change engines. Managed services: confirm with IBM in writing.",
  "Episode five", "the upgrade itself can't change engines", "amber"),

 ep_card("07", 6, "Choosing the Maximo database on AWS",
  "Episode six: choosing the Maximo database on AWS. Same engine, new home, is usually the lowest-risk path; "
  "a move to DB2 is a conversion project of its own. And AWS migration tools won't convert ORACLE or SQL SERVER to DB2 for you.",
  "Same engine, new home is the lowest-risk path. AWS tools don't convert ORACLE to DB2.",
  "Episode six", "Same engine, new home", "amber"),

 ep_card("08", 7, "Choosing the right platform",
  "Episode seven: choosing the right platform. There are two decisions, not one: the database engine, and where OpenShift runs. "
  "Each has its own costs and risks, so score them separately, then combine.",
  "Two decisions, not one: the database engine and where OpenShift runs.", "Episode seven", "two decisions, not one"),

 ep_card("09", 8, "Sizing on Azure",
  "Episode eight: sizing on Azure. Measure peak concurrent users on your own system, over a full business cycle, not named licences. "
  "Then size each server bundle from its own baseline, never from one blended number.",
  "Measure concurrency, not licences.", "Episode eight", "Measure peak concurrent users", "green"),

 ep_card("10", 9, "Sizing on AWS",
  "Episode nine: sizing on AWS. Do the arithmetic per bundle, per node and per zone, and record every ceiling, "
  "such as a database edition limit, with the year you'll reach it.",
  "Do the arithmetic per bundle, node and zone. Record every ceiling.", "Episode nine", "record every ceiling", "green"),

 {"id": "11", "chapter": "Episode 10: Pre-Migration Discovery", "bar": "Ep 10", "narration":
  "Episode ten: pre-migration discovery. Before any design decision, run a read-only inventory of the source system: "
  "customisations, stored SQL, integrations, reports and data volumes. Evidence first, so the plan rests on facts, not memories. "
  "A question we often hear: ten episodes is a lot, so where should I start?",
  "visual": {"kind": "cards", "heading": "Episode 10", "items": [
     {"t": "Episode 10", "b": "Pre-Migration Discovery", "s": "navy", "at": "Episode ten"},
     {"t": "Remember", "b": "Evidence before design: a read-only inventory of the source", "s": "blue", "at": "run a read-only inventory"},
     {"t": "A question we often hear", "b": "Ten episodes is a lot. Where should I start?", "s": "amber", "at": "A question we often hear"}]}},

 {"id": "12", "chapter": "Where to Start", "bar": "Where to start", "narration":
  "Start with discovery, then follow the route in order. Watch the full series, and read the guides at www.scaitechs.com; "
  "each one has the detail, the checklists and the worked examples behind these takeaways.",
  "visual": {"kind": "cards", "heading": "Where to start", "items": [
     {"t": "1. Discovery", "b": "Episode 10 first", "s": "blue", "at": "Start with discovery"},
     {"t": "2. Follow the route", "b": "Episodes 1 to 9 in order", "s": "navy", "at": "follow the route in order"},
     {"t": "3. Read the guides", "b": "Detail, checklists and worked examples", "s": "green", "at": "read the guides"}]}},

 E,
]
add_disclaimer(EP)
