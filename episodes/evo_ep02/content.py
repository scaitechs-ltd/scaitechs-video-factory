# MRI Evolution Deep Dives, Episode 2: Building a Location Hierarchy in MRI Evolution That Lasts.
# Source of truth: scaitechs.com article "The Asset Register and Location Hierarchy in MRI Evolution: Getting the Foundations Right" (location part). Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec

EP = ep_meta("EVO", 2, "Article 'The Asset Register and Location Hierarchy in MRI Evolution: Getting the Foundations Right' (scaitechs.com, Insights), location hierarchy", version="1.2")
EP["summary"] = "How to design a location hierarchy in MRI Evolution that lasts: levels, rules of thumb for naming, commercial groupings, addresses and change, and how it connects to the rest of the system."
EP["article_url"] = "https://www.scaitechs.com/insights-mri-evolution-asset-register-locations"
EP["tags"] = "#MRIEvolution #LocationHierarchy #CAFM #FacilitiesManagement #AssetData"
EP["sections"] = [
 title_sec("EVO", 2),

 {"id": "01", "chapter": "Two Lists Behind Everything", "bar": "Two lists", "narration":
  "Almost everything a CAFM platform does depends on two lists: where things are, and what things there are. "
  "Planned maintenance attaches to assets. Reactive calls are logged against locations. SLAs, costs, certificates, sensor readings and client reports all hang off the same structure. "
  "If the location hierarchy and asset register in MRI Evolution are sound, the rest of the system has a fighting chance. If not, every report carries the same quiet errors. "
  "This episode covers the location hierarchy; the next covers the asset register. Exact screen names vary by version and configuration, so check MRI Software's documentation for your release.",
  "visual": {"kind": "cards", "heading": "Two lists behind everything", "items": [
     {"t": "Where things are", "b": "The location hierarchy · this episode", "s": "blue", "at": "where things are"},
     {"t": "What things there are", "b": "The asset register · next episode", "at": "what things there are"},
     {"t": "Everything hangs off them", "b": "PPM · calls · SLAs · costs · reports", "s": "navy", "at": "all hang off the same structure"}]}},

 {"id": "02", "chapter": "Levels of the Hierarchy", "bar": "Levels", "narration":
  "MRI Software's public product page describes creating an accurate asset register, tracking assets through their lifecycle, and data segregation by facility, contract or region. "
  "The location hierarchy is the frame that places each item in the estate. A common pattern runs from region or contract, to site, building, floor or level, and room or space. "
  "Some organisations add zones, wings or external areas such as car parks and grounds. The right depth depends on how work is actually raised and reported.",
  "visual": {"kind": "flow", "heading": "A common location pattern", "nodes": [
     {"t": "Region or contract", "b": "Providers and large estates", "at": "from region or contract"},
     {"t": "Site", "b": "Campus · store · depot", "at": "to site"},
     {"t": "Building", "at": "building, floor"},
     {"t": "Floor or level", "at": "floor or level"},
     {"t": "Room or space", "s": "blue", "at": "room or space"}],
     "band": {"t": "Optional levels", "b": "Zones · wings · car parks and grounds · depth follows how work is raised", "s": "navy", "at": "Some organisations add zones"}}},

 {"id": "03", "chapter": "Rules of Thumb", "narration":
  "Our rules of thumb. Design from the questions people ask. If callers say the second floor toilets in Block C, you need floors and rooms. A retail estate that only reports by store may stay shallow, with rooms added later. "
  "Keep one naming convention. Ground, GF, Level 0 and 00 in the same register cause duplicate records and broken reports. "
  "Separate the physical from the commercial. A contract can change while the building does not, so keep commercial groupings as attributes or segregation settings, not a level you will have to rebuild. "
  "Record addresses consistently, and validate postcodes at entry, because they drive routing and regional reporting. "
  "And plan for change: mark disposed sites inactive rather than deleting them, so history survives.",
  "visual": {"kind": "cards", "heading": "Rules of thumb", "cols": 3, "items": [
     {"t": "Design from questions", "b": "How callers describe the estate", "s": "blue", "at": "Design from the questions people ask"},
     {"t": "One naming convention", "b": "Not Ground, GF, Level 0 and 00", "s": "amber", "at": "Keep one naming convention"},
     {"t": "Physical, not commercial", "b": "Contracts change, buildings do not", "at": "Separate the physical from the commercial"},
     {"t": "Consistent addresses", "b": "Validate postcodes at entry", "at": "Record addresses consistently"},
     {"t": "Plan for change", "b": "Inactive, never deleted", "s": "green", "at": "plan for change"}]}},

 {"id": "04", "chapter": "Keeping It Right", "bar": "Keeping it right", "narration":
  "A hierarchy needs owners. Each region or contract should have a named person who approves structural changes. "
  "Run simple exception reports every month: locations with no assets at all, assets with no location, and duplicate names under the same parent. "
  "And survey on a cycle, verifying a proportion of sites each year rather than the whole estate once a decade.",
  "visual": {"kind": "check", "heading": "Keeping the hierarchy right", "items": [
     {"t": "A named owner per region or contract", "at": "a named person who approves"},
     {"t": "Monthly exception reports", "at": "Run simple exception reports"},
     {"t": "Surveys on a cycle", "at": "survey on a cycle"}]}},

 {"id": "05", "chapter": "Why It Pays Off", "bar": "The payoff", "narration":
  "Once the structure is sound, the rest of MRI Evolution becomes more reliable. Helpdesk jobs are logged against a real location, so failure history builds up. "
  "Client portals such as MRI Evolution Reach show requests against locations clients recognise. "
  "Connected data such as IoT readings, energy meters and footfall can only be interpreted if it attaches to the right space. "
  "And reporting, built in or in Microsoft Power BI, groups correctly by site and building. "
  "In mixed estates with IBM Maximo 7.6 or Maximo Application Suite 9.2, use the same site naming in both systems, so combined reporting lines up.",
  "visual": {"kind": "cards", "heading": "What a sound hierarchy enables", "cols": 2, "items": [
     {"t": "Helpdesk history", "b": "Jobs against real locations", "at": "Helpdesk jobs are logged"},
     {"t": "Client portals", "b": "Locations clients recognise", "at": "Client portals such as MRI Evolution Reach"},
     {"t": "Connected data", "b": "IoT · energy · footfall", "at": "Connected data such as IoT readings"},
     {"t": "Reporting", "b": "Same site names across systems", "s": "blue", "at": "reporting, built in or in Microsoft Power BI"}]}},

 end_sec("EVO", 2),
]
