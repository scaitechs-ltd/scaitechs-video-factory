# MRI Evolution Deep Dives, Episode 10: CAFM vs IWMS: Choosing the Right Platform.
# Source of truth: scaitechs.com article "CAFM vs IWMS, and How to Evaluate MRI Evolution Against Other CAFM Platforms" and the illustrative scenario on choosing between CAFM and IWMS. Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec

EP = ep_meta("EVO", 10, "Article 'CAFM vs IWMS, and How to Evaluate MRI Evolution Against Other CAFM Platforms' (scaitechs.com, Insights)")
EP["summary"] = "CAFM, IWMS, CMMS and EAM in plain terms, when each fits, and a neutral eight-area framework for evaluating MRI Evolution alongside other platforms. We do not rank products."
EP["article_url"] = "https://www.scaitechs.com/insights-cafm-vs-iwms-evaluating-mri-evolution"
EP["tags"] = "#CAFM #IWMS #MRIEvolution #SoftwareSelection #FacilitiesManagement #EAM"
EP["sections"] = [
 title_sec("EVO", 10),

 {"id": "01", "chapter": "The Terms in Plain English", "bar": "The terms", "narration":
  "Choosing facilities software is a decision most organisations make once a decade, and vendors use the terms in overlapping ways. "
  "CAFM supports the day-to-day running of buildings: helpdesk, reactive jobs, planned maintenance, the asset register, space and SLA tracking. "
  "IWMS is broader. MRI Software's own guide describes it as building on CAFM with a strategic, enterprise-level solution, adding real estate and leases, capital projects, energy and sustainability, and portfolio analytics. "
  "CMMS focuses on equipment maintenance, often industrial. EAM, such as IBM Maximo 7.6 or Maximo Application Suite 9.2, covers the full lifecycle of complex physical assets. "
  "The boundaries blur: MRI Evolution is listed on the UK G-Cloud framework as a CAFM, CMMS and IWMS platform. Treat labels as a starting point, not a decision.",
  "visual": {"kind": "cards", "heading": "Four terms", "cols": 2, "items": [
     {"t": "CAFM", "b": "Day-to-day facilities operations", "s": "blue", "at": "CAFM supports the day-to-day"},
     {"t": "IWMS", "b": "Adds leases, capital, energy, portfolio analytics", "s": "navy", "at": "IWMS is broader"},
     {"t": "CMMS", "b": "Equipment maintenance", "at": "CMMS focuses"},
     {"t": "EAM", "b": "Full lifecycle of complex assets", "at": "EAM, such as IBM Maximo 7.6"}],
     "note": "Labels blur: treat them as a starting point, not a decision"}},

 {"id": "02", "chapter": "When Each Fits", "bar": "When each fits", "narration":
  "In our view, CAFM is often the right choice when the main pain is operational: jobs, PPM, compliance and SLAs; when leases and capital planning are handled well elsewhere; when you are a service provider whose clients own the strategy; and when speed to value matters more than breadth. "
  "IWMS tends to make sense for a large owned or leased portfolio needing leases, space and capital planning alongside operations, when sustainability needs joined-up data, when leadership wants portfolio analytics, and when there is capacity for a longer implementation. "
  "Inference: many organisations do well with strong CAFM plus specialist tools, joined by integration and shared reporting. Others benefit from one IWMS. Neither is universally better.",
  "visual": {"kind": "cards", "heading": "When each fits", "items": [
     {"t": "CAFM", "b": "Operational pain · providers · speed to value", "s": "blue", "at": "CAFM is often the right choice"},
     {"t": "IWMS", "b": "Large portfolio · leases and capital · sustainability", "s": "navy", "at": "IWMS tends to make sense"},
     {"t": "Neither is universally better", "b": "CAFM plus specialist tools, or one IWMS", "s": "amber", "at": "Neither is universally better"}]}},

 {"id": "03", "chapter": "A Neutral Evaluation Framework", "bar": "Eight areas", "narration":
  "Evaluate every shortlisted product, MRI Evolution included, against the same eight areas, with weights agreed before demos begin. "
  "One, fit to core processes, using five to eight scripted scenarios from your own operation and your sample data. Two, the asset and location model. "
  "Three, the mobile experience, tested by your engineers in real buildings. Four, reporting and analytics, including supported routes to Microsoft Power BI. "
  "Five, integration with finance, HR, building management and IoT. Six, client and user self-service. Seven, security, hosting and assurance evidence. "
  "And eight, total cost over five years: licences, mobile users, implementation, migration, training, integrations and upgrades.",
  "visual": {"kind": "cards", "heading": "Eight evaluation areas", "cols": 4, "items": [
     {"t": "1. Core processes", "b": "Scripted scenarios", "s": "blue", "at": "One, fit to core processes"},
     {"t": "2. Asset model", "at": "Two, the asset and location model"},
     {"t": "3. Mobile", "b": "Real buildings", "at": "Three, the mobile experience"},
     {"t": "4. Reporting", "at": "Four, reporting and analytics"},
     {"t": "5. Integration", "at": "Five, integration"},
     {"t": "6. Self-service", "at": "Six, client and user self-service"},
     {"t": "7. Security", "at": "Seven, security, hosting"},
     {"t": "8. Five-year cost", "s": "amber", "at": "eight, total cost over five years"}]}},

 {"id": "04", "chapter": "Running a Fair Process", "bar": "A fair process", "narration":
  "Agree weights first, and score each area out of five before seeing any demo. Use the same scripts and synthetic data for every vendor. "
  "Involve helpdesk operators, planners, engineers, finance and IT, and a client representative where relevant. Take references in your sector, and pilot on a small group of sites if you can. "
  "Read public reviews for every platform with the same critical eye: they are few and sometimes out of date, but recurring themes are worth asking about. "
  "And plan data migration early, because moving data often decides the timeline more than configuration does.",
  "visual": {"kind": "check", "heading": "Running a fair process", "items": [
     {"t": "Weights agreed before demos", "at": "Agree weights first"},
     {"t": "Same scripts and data for all", "at": "Use the same scripts"},
     {"t": "The right people involved", "at": "Involve helpdesk operators"},
     {"t": "References and a pilot", "at": "Take references"},
     {"t": "Reviews read critically", "at": "Read public reviews"},
     {"t": "Data migration planned early", "s": "blue", "at": "plan data migration early"}]}},

 {"id": "05", "chapter": "Mistakes to Avoid", "bar": "Mistakes", "narration":
  "Four mistakes to avoid. Buying IWMS breadth you will not use, because unused modules still cost money. Buying CAFM and expecting portfolio strategy. Judging on the demo, which shows the best path rather than yours. "
  "And ignoring data quality: no platform fixes a poor asset register on its own. "
  "In summary, labels matter less than fit. Evaluate against the same weighted scenarios, test mobile in real buildings, check reporting and integration routes, compare five-year costs, and plan the migration from the outset.",
  "visual": {"kind": "cards", "heading": "Mistakes to avoid", "cols": 2, "items": [
     {"t": "Unused IWMS breadth", "s": "amber", "at": "Buying IWMS breadth"},
     {"t": "CAFM for portfolio strategy", "s": "amber", "at": "Buying CAFM and expecting"},
     {"t": "Judging on the demo", "s": "red", "at": "Judging on the demo"},
     {"t": "Ignoring data quality", "s": "red", "at": "ignoring data quality"}]}},

 end_sec("EVO", 10),
]
