# MRI Evolution Deep Dives, Episode 2: Building a Location Hierarchy in MRI Evolution That Lasts. Narration = captions.
# Source: EVO Episode 2 article v2.0 'Building a Location Hierarchy in MRI Evolution That Lasts' and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. All sites, codes and scenarios synthetic.
from series_cafm_extra import ep_meta, title_sec, end_sec


def cards(heading, items, cols=None, **k):
    v = {"kind": "cards", "heading": heading, "items": [dict(zip(("t", "b", "at", "s"), it)) for it in items]}
    for it in v["items"]:
        for key in ("b", "at", "s"):
            if it.get(key) in (None, ""):
                it.pop(key, None)
    if cols:
        v["cols"] = cols
    v.update(k)
    return v


def q(text, extra=(), anchor="A question we often hear"):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")] + list(extra), cols=1, start=anchor)


EP = ep_meta("EVO", 2, "EVO Episode 2 article v2.0 'Building a Location Hierarchy in MRI Evolution That Lasts' "
                       "and long-video script v2.0 (scaitechs.com, Insights)", version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["summary"] = ("How to build a location hierarchy in MRI Evolution that lasts: how the product models the estate, designing from the "
                 "questions people ask, one coding standard, a worked synthetic campus, special cases, rules for change, owners and monthly checks.")
EP["article_url"] = "https://www.scaitechs.com/insights-mri-evolution-asset-register-locations"
EP["spell"] = ["GF", "WC"]
EP["tags"] = "#MRIEvolution #LocationHierarchy #CAFM #FacilitiesManagement #AssetData"
EP["sections"] = [
 title_sec("EVO", 2),

 {"id": "01", "chapter": "Two Lists Behind Everything", "bar": "Two lists", "narration":
  "Almost everything a CAFM platform does depends on two lists: where things are, and what things there are. Today is about the first list. "
  "Reactive calls are logged against locations. Planned maintenance attaches to assets that sit in locations. "
  "Costs, certificates, sensor readings, room bookings and client reports all group by the same structure. "
  "If the hierarchy is wrong, every report carries the same quiet error. "
  "A question we often hear: can't we fix the reports later, in the dashboard layer? "
  "You can hide the error in a dashboard. You can't fix it there. "
  "A hierarchy that lasts matches how people describe the estate, uses one coding standard, and has rules for change.",
  "visual": {"kind": "multi", "scenes": [
     cards("Everything Hangs from the Hierarchy", [
       ("Where things are", "Today: the location hierarchy", "where things are", "blue"),
       ("Reactive calls", "Logged against locations", "Reactive calls are logged", "navy"),
       ("Planned maintenance", "On assets that sit in locations", "Planned maintenance attaches", "navy"),
       ("Costs, certificates, sensors, bookings, reports", "Grouped by the same structure", "Costs, certificates", "navy"),
       ("A wrong hierarchy", "The same quiet error in every report", "the same quiet error", "red")], cols=3,
       end="A question we often hear"),
     q("Can't we fix the reports later, in the dashboard layer?", [
       ("You can hide it, not fix it", "Match how people speak · one coding standard · rules for change", "A hierarchy that lasts", "green")])]}},

 {"id": "02", "chapter": "How MRI Evolution Models the Estate", "bar": "The product's structure", "narration":
  "MRI's public user guide describes the building blocks. Buildings are connected back to sites. "
  "A building can be a whole building, or a smaller area such as a wing, and it carries the code, the name, the address and the postcode. "
  "Buildings can have floors, which must be created in advance. "
  "And every location is connected to a building, with a location number, a description, a floor and a location type. "
  "Adding a location type makes a location bookable. "
  "One detail matters a lot. The guide says buildings must be associated with contracts to be usable for task logging. "
  "So the building is the anchor of the whole structure. "
  "Notice what the guide doesn't describe: a deep parent and child tree of rooms inside a building. "
  "Instead it offers floors, areas, location types, space functions and group locations for combined rooms. "
  "Design with the structure the product gives you, not a generic tree drawn on a whiteboard. "
  "Extra levels above site, such as regions, are to confirm for your release.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Site, Building, Floor, Location", "end": "One detail matters a lot",
      "note": "MRI Evolution online user guide, accessed 20 December 2026", "nodes": [
       {"t": "Site", "b": "Buildings connect back to it", "s": "navy", "at": "Buildings are connected back to sites"},
       {"t": "Building", "b": "Whole building or a wing · code, name, address, postcode", "s": "blue", "at": "A building can be a whole building"},
       {"t": "Floor", "b": "Created in advance", "at": "Buildings can have floors"},
       {"t": "Location", "b": "Number · description · floor · location type (bookable)", "s": "green", "at": "every location is connected to a building"}]},
     cards("The Building Is the Anchor", [
       ("Buildings need contracts", "To be usable for task logging", "buildings must be associated with contracts", "amber"),
       ("No deep room tree", "Floors · areas · location types · space functions · group locations", "Notice what the guide doesn't describe", "navy"),
       ("Design with the product", "Not a generic whiteboard tree", "Design with the structure the product gives you", "green"),
       ("Regions above site", "To confirm for your release", "Extra levels above site", "amber")], cols=2, start="One detail matters a lot")]}},

 {"id": "03", "chapter": "Design from the Questions People Ask", "bar": "Design from questions", "narration":
  "Before drawing anything, collect evidence. Listen to how callers describe places. "
  "List the reports managers actually use and how they group. Ask engineers how they find a room when they arrive. "
  "Then apply three tests to every proposed level. Will a caller or operator ever choose it when logging work? "
  "Will anyone group reports by it? And is there a named person who'll keep it accurate? "
  "If the answer is no, make it an attribute, not a level. "
  "A question we often hear: so a retail estate and a campus get different hierarchies? "
  "Yes. A store estate that reports at store level may need just a few key locations per building: sales floor, stockroom, plant and roof. "
  "A campus needs floors and rooms, because that's how callers speak.",
  "visual": {"kind": "multi", "scenes": [
     cards("Collect Evidence First", [
       ("Callers", "Second floor ladies' toilets, Science Block", "how callers describe places", "blue"),
       ("Managers", "The reports they use and how they group", "List the reports managers actually use", "navy"),
       ("Engineers", "How they find a room on arrival", "Ask engineers", "navy")], end="Then apply three tests"),
     cards("Three Tests for Every Level", [
       ("Logging", "Will anyone choose it?", "Will a caller or operator ever choose it", "blue"),
       ("Reporting", "Will anyone group by it?", "Will anyone group reports by it", "blue"),
       ("Ownership", "Will anyone keep it right?", "a named person who'll keep it accurate", "blue"),
       ("No to any?", "Make it an attribute, not a level", "make it an attribute, not a level", "amber")], cols=4,
       start="Then apply three tests", end="A question we often hear"),
     q("So a retail estate and a campus get different hierarchies?", [
       ("Store estate", "Sales floor · stockroom · plant · roof", "A store estate", "navy"),
       ("Campus", "Floors and rooms, as callers speak", "A campus needs floors and rooms", "green")])]}},

 {"id": "04", "chapter": "One Coding Standard", "bar": "Coding standard", "narration":
  "The single most valuable artefact in a hierarchy project is a one-page coding standard, agreed before any data is loaded. "
  "Here's a synthetic example. Three letters for the site. The site code plus B and two digits for each building. "
  "An X series for external areas. A controlled floor list. "
  "Then location numbers built from floor and sequence, with P for plant rooms and R for risers. "
  "Three rules make it last. Codes never carry meaning that can change, so no contract, client or department inside a code. "
  "Codes are fixed width, so they sort correctly. And names are for humans, codes are for joins. Never key a report on a name. "
  "Load the floor list first. Ground, GF, level zero and double zero in the same register are the commonest cause of duplicate locations. "
  "In one synthetic college, floor reports showed four ground floors per campus, loaded from three old spreadsheets. "
  "A controlled list and a validation rule fixed it.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "A One-Page Coding Standard (Synthetic)", "end": "Load the floor list first",
      "left": {"title": "Codes", "rows": [
        {"t": "Site", "b": "NMC", "at": "Three letters for the site"},
        {"t": "Building · external", "b": "NMC-B02 · NMC-X01", "at": "B and two digits"},
        {"t": "Floor (controlled list)", "b": "GF · 01 · 02 · RF", "at": "A controlled floor list"},
        {"t": "Location · plant · riser", "b": "01.014 · RF.P01 · 02.R03", "s": "blue", "at": "location numbers built from floor and sequence"}]},
      "right": {"title": "Three rules", "rows": [
        {"t": "No meaning that can change", "b": "No contract, client or department in a code", "s": "amber", "at": "Codes never carry meaning that can change"},
        {"t": "Fixed width", "b": "So codes sort correctly", "at": "Codes are fixed width"},
        {"t": "Names for humans, codes for joins", "b": "Never key a report on a name", "s": "green", "at": "names are for humans"}]}},
     cards("Load the Floor List First", [
       ("Ground · GF · Level 0 · 00", "The commonest cause of duplicate locations", "Ground, GF, level zero", "red"),
       ("Synthetic: a college", "Four ground floors per campus, from three old spreadsheets", "one synthetic college", "amber"),
       ("GF Ground Floor", "A controlled list and a validation rule", "A controlled list and a validation rule", "green")],
       start="Load the floor list first")]}},

 {"id": "05", "chapter": "A Worked Campus", "bar": "Worked campus", "narration":
  "Here's how the standard turns a caller's words into a record, on a synthetic campus. "
  "A caller says the ladies' toilets on the second floor of the Science Block are flooding. "
  "The operator picks the Science Block, floor two, location type WC. One match: zero two, zero zero seven, WC Female 2. No ambiguity. "
  "Another caller says the car park barrier is stuck. Because external areas are modelled as an external building with their own locations, "
  "the operator finds Main Gate and Barrier in seconds, and the cost lands in the right place. "
  "A question we often hear: why describe it as WC Female 2, and not by who uses it? "
  "Because descriptions start with the function, then an identifier. People's names and client names go stale within months. "
  "Function plus identifier stays true until the room changes.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "NMC Northmere College Main Campus (synthetic)", "end": "A question we often hear", "rows": [
       {"t": "NMC-B01 Library", "b": "Floors GF · 01"},
       {"t": "NMC-B02 Science Block", "b": "Floors GF · 01 · 02 · RF", "s": "blue", "at": "The operator picks the Science Block"},
       {"t": "02.007 WC Female 2", "b": "One match, no ambiguity", "s": "green", "at": "One match"},
       {"t": "01.014 Laboratory 14 · RF.P01 Roof Plant Room 1", "b": ""},
       {"t": "NMC-X01 External Grounds · EX.002 Main Gate and Barrier", "b": "Found in seconds; the cost lands in the right place", "s": "green", "at": "the operator finds Main Gate and Barrier"}],
      "side": [{"t": "Caller 1", "b": "Ladies' toilets, second floor, Science Block, flooding", "s": "amber", "at": "A caller says the ladies' toilets"},
               {"t": "Caller 2", "b": "The car park barrier is stuck", "s": "amber", "at": "Another caller says the car park barrier"}]},
     q("Why describe it as WC Female 2, and not by who uses it?", [
       ("Function, then identifier", "Names of people and clients go stale within months", "descriptions start with the function", "green")])]}},

 {"id": "06", "chapter": "Special Cases", "bar": "Special cases", "narration":
  "A few cases need a rule of their own. External areas become one external building per site. "
  "Plant rooms and roofs are locations, because they hold many assets and much of the PPM. Risers are locations on the floor of access. "
  "A wing with its own entrance, address or meter becomes a building; the guide allows a building to be a wing, so use that deliberately. "
  "Combined rooms use group locations, not duplicates. A work van can be a mobile location, to confirm for your release. "
  "And in a multi-tenant building, tenancy is an attribute. Tenants change; the building doesn't. "
  "In one synthetic example, a leisure trust added a new pool hall as rooms inside its main centre. "
  "A year later the pool hall had its own entrance, its own address and its own energy meter, and nobody could report its costs separately. "
  "If a space has its own entrance, address or meter, model it as a building from the start. "
  "Temporary buildings get a clear suffix and a planned end state, so they can move to history cleanly.",
  "visual": {"kind": "multi", "scenes": [
     cards("Special Cases", [
       ("External areas", "One external building per site", "External areas become one external building", "blue"),
       ("Roofs and plant rooms", "Locations: many assets, much of the PPM", "Plant rooms and roofs are locations", "blue"),
       ("Risers", "On the floor of access", "Risers are locations", "navy"),
       ("Wings", "Own entrance, address or meter: a building", "A wing with its own entrance", "navy"),
       ("Combined rooms · vans", "Group locations · mobile location (confirm)", "Combined rooms use group locations", "navy"),
       ("Multi-tenant buildings", "Tenancy is an attribute", "tenancy is an attribute", "green")], cols=3,
       end="In one synthetic example"),
     cards("Synthetic: A Leisure Trust", [
       ("New pool hall as rooms", "Inside the main centre", "a leisure trust", "amber"),
       ("A year later", "Own entrance, address and meter; costs not reportable", "A year later", "red"),
       ("Model it as a building from the start", "Temporary buildings: a suffix and a planned end state", "model it as a building from the start", "green")],
       start="In one synthetic example")]}},

 {"id": "07", "chapter": "Designing for Change", "bar": "Designing for change", "narration":
  "Estates change. They're bought, sold, split, merged and refurbished. A hierarchy that lasts has a written rule for each of those. "
  "Code acquisitions to your standard, never to the seller's. Move disposed buildings to history; never delete them, or their past tasks lose their home. "
  "Suspend buildings that close temporarily, and check that PPMs stop issuing. Map old room numbers to new ones before a refurbishment opens. "
  "Above all, separate the physical from the commercial. In one synthetic example, a facilities provider used the client contract as the top level. "
  "When that contract was re-tendered and split, dozens of sites had to be restructured, and historic reports broke at the boundary. "
  "Keep contracts as associations and segregation settings. Never make something that can be re-tendered a structural level. "
  "A question we often hear: and when one building becomes two? "
  "Keep the original code for the larger part and create a new building for the new part. Move its locations and assets, check their PPMs, "
  "associate it with the contract so tasks can be logged, and write it in the change log. Then warn report owners to expect a step change.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Change rules", "end": "Above all, separate the physical", "rows": [
       {"t": "Acquisition", "b": "Code to your standard, never the seller's", "at": "Code acquisitions to your standard"},
       {"t": "Disposal", "b": "Move to history; never delete", "s": "amber", "at": "Move disposed buildings to history"},
       {"t": "Temporary closure", "b": "Suspend; check PPMs stop issuing", "at": "Suspend buildings that close temporarily"},
       {"t": "Refurbishment", "b": "Map old room numbers to new ones", "at": "Map old room numbers"}],
      "side": [{"t": "Active · Suspended · History", "b": "Building states", "s": "navy", "at": "a written rule for each"}]},
     cards("Separate the Physical from the Commercial", [
       ("Synthetic: a facilities provider", "Client contract as the top level; a re-tender split it in two", "a facilities provider used the client contract", "red"),
       ("Contracts as associations", "And segregation settings, never a structural level", "Keep contracts as associations", "green")],
       start="Above all, separate the physical", end="A question we often hear"),
     q("And when one building becomes two?", [
       ("Original code for the larger part", "New building · move locations and assets · check PPMs · contract · change log", "Keep the original code for the larger part", "green")])]}},

 {"id": "08", "chapter": "Owners and Monthly Checks", "bar": "Owners and checks", "narration":
  "A hierarchy needs owners. The CAFM administrator owns the standard and approves structural changes. "
  "Data owners verify their part of the estate. The helpdesk lead reports places callers can't find. Engineers report missing rooms from site. "
  "And every change goes in a log, because it's the only way to explain a step in a report a year later. "
  "Then run a few checks every month on an export. Locations with no floor. Duplicate location numbers within a building. "
  "Floor codes outside the list. Active locations in buildings that are no longer active. Buildings with no locations at all. "
  "And tasks logged only at building level where a room exists, which tells you operators can't find the room.",
  "visual": {"kind": "code2", "heading": "Owners and Monthly Checks",
     "note": "Illustrative staging extract, not the MRI Evolution schema",
     "left": {"title": "Owners and the change log", "rows": [
       {"t": "CAFM administrator", "b": "Owns the standard; approves structural changes", "s": "blue", "at": "The CAFM administrator owns the standard"},
       {"t": "Data owners", "b": "Verify their part of the estate", "at": "Data owners verify"},
       {"t": "Helpdesk lead · engineers", "b": "Places callers can't find · missing rooms", "at": "The helpdesk lead reports"},
       {"t": "Change log", "b": "Date · object · old · new · reason · approver", "s": "green", "at": "every change goes in a log"}]},
     "right": {"title": "Monthly checks on an export", "rows": [
       {"t": "Locations with no floor", "at": "Locations with no floor"},
       {"t": "Duplicate location numbers in a building", "s": "amber", "at": "Duplicate location numbers"},
       {"t": "Floor codes outside the list", "at": "Floor codes outside the list"},
       {"t": "Active locations in inactive buildings · empty buildings", "at": "Active locations in buildings"},
       {"t": "Tasks only at building level", "b": "Operators can't find the room", "s": "red", "at": "tasks logged only at building level"}]}}},

 {"id": "09", "chapter": "The Hierarchy Checklist", "bar": "Checklist", "narration":
  "Let's bring it together. Here's the checklist we'd want signed before the first location is loaded. "
  "Evidence collected on how callers and reports describe the estate. Levels chosen with the three tests. Coding standard agreed. "
  "Floor list loaded first. Descriptions aligned with location types. Postcodes validated on buildings. Buildings associated with contracts. "
  "Rules written for every kind of change. Owners named, change log running, monthly checks scheduled. "
  "A question we often hear: if I only fix one thing this month? "
  "Fix the floor list. It's small, it's cheap, and it removes the commonest source of duplicate locations.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Hierarchy Checklist", "end": "A question we often hear", "items": [
       {"t": "Evidence collected", "at": "Evidence collected"},
       {"t": "Levels chosen with the three tests", "at": "Levels chosen"},
       {"t": "Coding standard agreed", "at": "Coding standard agreed"},
       {"t": "Floor list loaded first", "at": "Floor list loaded first"},
       {"t": "Descriptions aligned with location types", "at": "Descriptions aligned"},
       {"t": "Postcodes validated on buildings", "at": "Postcodes validated"},
       {"t": "Buildings associated with contracts", "at": "Buildings associated with contracts"},
       {"t": "Rules for every kind of change", "at": "Rules written"},
       {"t": "Owners, change log, monthly checks", "at": "Owners named"}]},
     q("If I only fix one thing this month?", [
       ("Fix the floor list", "Small, cheap, and it removes the commonest source of duplicates", "Fix the floor list", "green")])]}},

 {"id": "10", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Three ideas to take away from this episode. Design from how people describe the estate. "
  "One coding standard, with codes for joins and names for humans. Rules for change, and never delete history. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Design from how people speak", "at": "Design from how people describe"},
     {"t": "One coding standard, codes for joins", "at": "One coding standard"},
     {"t": "Rules for change, never delete", "at": "Rules for change"}]}},

 end_sec("EVO", 2, "with the coding standard, the worked campus and the monthly checks"),
]
