# Episode 0 content: Moving to Maximo Application Suite 9.2: The Series in Under 4 Minutes.
# Source of truth: Guides 01 to 09 of the series (scaitechs.com, Guides). Introduction only; no new facts.
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec, fits_visual

EP = ep_meta(0, "Guides 01 to 09 of 'Moving to Maximo Application Suite 9.2' (scaitechs.com, Guides)", version="1.2", narration="1.1")
EP["series_line"] = "Moving to Maximo Application Suite 9.2, Episode 0: Series Introduction."
EP["sections"] = [
 title_sec(0),

 {"id": "01", "chapter": "Why This Series", "narration":
  "Maximo 7.6 is out of standard IBM support, and Maximo Application Suite 9.2 is current. "
  "Most organisations now face the same move, onto Red Hat OpenShift, on Azure or AWS. "
  "This series breaks that move into nine practical episodes, each based on a full guide.",
  "visual": {"kind": "cards", "heading": "Why this series", "items": [
     {"t": "Maximo 7.6", "b": "Out of standard IBM support", "s": "red", "at": "Maximo 7.6 is out of standard"},
     {"t": "One common move", "b": "Red Hat OpenShift on Azure or AWS", "s": "blue", "at": "Most organisations now face"},
     {"t": "Nine episodes, nine guides", "b": "Practical, one topic each", "s": "navy", "at": "nine practical episodes"}]}},

 {"id": "02", "chapter": "The Journey", "narration":
  "Every episode uses the same picture. On the left is on-premises Maximo 7.6. In the middle is the migration path. "
  "On the right is Maximo Application Suite 9.2 on Red Hat OpenShift. Each episode lights up the part it covers.",
  "visual": fits_visual(None, "Each episode lights up its part", "Database · reports · upgrade · platform · choice · sizing",
                        "On the left is on-premises Maximo 7.6", "In the middle is the migration path", "On the right is Maximo Application Suite 9.2", "Each episode lights up")},

 {"id": "03", "chapter": "The Nine Episodes", "narration":
  "Episodes one to three cover the migration work. Moving the database from Oracle to DB2. Migrating BIRT and Cognos reports. Then the upgrade itself, onto Red Hat OpenShift with DB2. "
  "Episode four is a primer on OpenShift, Azure and DB2 for Maximo teams. "
  "Episodes five to seven help you choose: the database on Azure, the database on AWS, and a vendor-neutral platform decision. "
  "Episodes eight and nine size the result, on Azure and on AWS.",
  "visual": {"kind": "cards", "heading": "The nine episodes", "cols": 4, "items": [
     {"t": "1 to 3: Migrate", "b": "Oracle to DB2 · BIRT and Cognos reports · the upgrade on OpenShift", "s": "blue", "at": "Episodes one to three"},
     {"t": "4: Learn the platform", "b": "OpenShift, Azure and DB2 for Maximo teams", "s": "green", "at": "Episode four is a primer"},
     {"t": "5 to 7: Choose", "b": "Database on Azure · database on AWS · the platform", "s": "amber", "at": "Episodes five to seven"},
     {"t": "8 and 9: Size", "b": "On Azure · on AWS", "s": "navy", "at": "Episodes eight and nine"}]}},

 {"id": "04", "chapter": "Three Rules That Recur", "bar": "Three rules", "narration":
  "Three rules come up again and again. First, the upgrade cannot change the database platform. Any change of engine is a separate, rehearsed project. "
  "Second, confirm support in writing. Check the IBM compatibility report, and ask IBM about any managed service. "
  "Third, measure and rehearse. Size from measured workload, and rehearse the move on production-sized data until it is boring.",
  "visual": {"kind": "cards", "heading": "Three rules that recur", "items": [
     {"t": "1. Same platform", "b": "An engine change is a separate, rehearsed project", "s": "red", "at": "First, the upgrade cannot change"},
     {"t": "2. Support in writing", "b": "IBM compatibility report; managed services confirmed", "s": "amber", "at": "Second, confirm support in writing"},
     {"t": "3. Measure and rehearse", "b": "Measured workload; production-sized rehearsals", "s": "green", "at": "Third, measure and rehearse"}]}},

 end_sec("05", 0,
  "Read every guide in full at www.scaitechs.com, in Guides. Start with episode one: moving Maximo 7.6 from Oracle to DB2 on Azure. "
  "Subscribe to follow the series. Thanks for watching.",
  title="Moving to Maximo Application Suite 9.2"),
]
add_disclaimer(EP)
