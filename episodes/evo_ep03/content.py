# MRI Evolution Deep Dives, Episode 3: An Asset Register You Can Trust in MRI Evolution.
# Source of truth: scaitechs.com article "The Asset Register and Location Hierarchy in MRI Evolution: Getting the Foundations Right" (asset register part). Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec

EP = ep_meta("EVO", 3, "Article 'The Asset Register and Location Hierarchy in MRI Evolution: Getting the Foundations Right' (scaitechs.com, Insights), asset register")
EP["summary"] = "How to design and keep an asset register you can trust in MRI Evolution: the right level of detail, a controlled classification, the attributes that matter, verification and daily upkeep."
EP["article_url"] = "https://www.scaitechs.com/insights-mri-evolution-asset-register-locations"
EP["tags"] = "#MRIEvolution #AssetRegister #CAFM #FacilitiesManagement #AssetData"
EP["sections"] = [
 title_sec("EVO", 3),

 {"id": "01", "chapter": "What a Register Must Answer", "bar": "What it answers", "narration":
  "An asset register is more than a list of equipment. For each item, a useful register answers six questions: what is it, where is it, what condition is it in, who maintains it, what maintenance does it need, and what is its history? "
  "Put simply, the register is the single, trusted list of maintainable items, placed in the estate by the location hierarchy from the previous episode.",
  "visual": {"kind": "cards", "heading": "Six questions per asset", "cols": 3, "items": [
     {"t": "What is it?", "at": "what is it"},
     {"t": "Where is it?", "at": "where is it"},
     {"t": "What condition?", "at": "what condition is it in"},
     {"t": "Who maintains it?", "at": "who maintains it"},
     {"t": "What maintenance?", "at": "what maintenance does it need"},
     {"t": "What history?", "s": "blue", "at": "what is its history"}]}},

 {"id": "02", "chapter": "The Right Level of Detail", "bar": "Level of detail", "narration":
  "A common mistake on any platform is inconsistent granularity. One site lists every light fitting; the next lists lighting as one item. Both cannot be maintained or reported the same way. "
  "Agree which asset types are registered individually, such as boilers, chillers, air handling units, lifts, fire alarm panels and water systems, and which can be grouped, such as standard office luminaires. "
  "Use three tests. Does the item need its own planned maintenance? Does it have statutory or insurance inspections? Would you want its own cost and failure history? If any answer is yes, register it individually.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Inconsistent granularity", "end": "Use three tests", "items": [
       {"t": "Individually", "b": "Boilers · chillers · lifts · fire alarm panels · water systems", "s": "blue", "at": "registered individually"},
       {"t": "Grouped", "b": "Standard luminaires · general small power", "at": "which can be grouped"}]},
     {"kind": "check", "heading": "Three tests: any yes, register individually", "start": "Use three tests", "items": [
       {"t": "Needs its own planned maintenance?", "at": "its own planned maintenance"},
       {"t": "Statutory or insurance inspections?", "at": "statutory or insurance inspections"},
       {"t": "Own cost and failure history wanted?", "at": "its own cost and failure history"}]}]}},

 {"id": "03", "chapter": "Classification and Attributes", "bar": "Classification", "narration":
  "Asset types should follow one controlled classification. Many UK organisations align types with their maintenance task library, such as SFG20, so each type maps cleanly to its tasks. New types are added by an owner, not typed freely. "
  "A pragmatic minimum for each asset: the asset type from the controlled list; the location at the lowest sensible level; a description written to a convention; manufacturer, model and serial number; install date or estimated age; condition grade with its assessment date; criticality, so priorities and SLAs reflect it; and status. "
  "Add extra attributes, such as capacity or refrigerant type, where they drive a decision, not because a template has a slot.",
  "visual": {"kind": "window", "title": "Asset record minimum (mock-up)", "rows": [
     {"t": "Type and location", "b": "Controlled type · lowest sensible location", "at": "the asset type from the controlled list"},
     {"t": "Description", "b": "Boiler 2, gas fired, plant room", "at": "a description written to a convention"},
     {"t": "Manufacturer, model, serial", "b": "Where available · install date or age", "at": "manufacturer, model and serial number"},
     {"t": "Condition and criticality", "b": "Grade with date · drives priorities and SLAs", "at": "condition grade"},
     {"t": "Status", "b": "Active · inactive · disposed", "at": "and status"}],
     "side": [{"t": "Controlled classification", "b": "Aligned with the task library · owner adds new types", "s": "navy", "at": "one controlled classification"}],
     "note": "Mock-up, synthetic"}},

 {"id": "04", "chapter": "Keeping the Register Accurate", "bar": "Keeping it accurate", "narration":
  "A register is accurate on the day a survey finishes, and starts decaying the next morning. Make upkeep part of normal work, not a periodic clean-up. "
  "Capture changes at the point of work: when an engineer replaces an asset, the job closure prompts for the new details. "
  "Run exception reports monthly: assets with no location, assets with no maintenance schedule, and schedules attached to inactive assets. "
  "Assign data owners, and survey a proportion of sites each year. MRI's public service listing notes that native mobile apps cover tasks such as asset verification; inference: a periodic verification round with the mobile tools you are licensed for keeps the register honest.",
  "visual": {"kind": "check", "heading": "Upkeep as part of normal work", "items": [
     {"t": "Capture changes at the point of work", "at": "Capture changes at the point of work"},
     {"t": "Monthly exception reports", "at": "Run exception reports monthly"},
     {"t": "Named data owners", "at": "Assign data owners"},
     {"t": "Verification rounds on mobile", "s": "blue", "at": "a periodic verification round"}]}},

 {"id": "05", "chapter": "Summary", "narration":
  "With a sound register, planned maintenance generates against the right assets at the right frequency, reactive history builds against real assets, and reports group correctly. "
  "In mixed estates, agree which system is master for which class of asset. "
  "In summary: register individually only what needs individual care, use a controlled classification, capture the attributes that drive decisions, and make upkeep part of daily work. The payoff is planned maintenance that generates correctly, and reports clients believe.",
  "visual": {"kind": "cards", "heading": "In summary", "cols": 2, "items": [
     {"t": "Individual where it matters", "at": "register individually only"},
     {"t": "Controlled classification", "at": "use a controlled classification"},
     {"t": "Attributes that drive decisions", "at": "capture the attributes"},
     {"t": "Upkeep in daily work", "s": "green", "at": "make upkeep part of daily work"}]}},

 end_sec("EVO", 3),
]
