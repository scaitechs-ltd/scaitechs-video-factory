# MRI Evolution Deep Dives, Episode 3: An Asset Register You Can Trust in MRI Evolution. Narration = captions.
# Source: EVO Episode 3 article v2.0 'An Asset Register You Can Trust in MRI Evolution' and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. All codes, figures and scenarios synthetic.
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


EP = ep_meta("EVO", 3, "EVO Episode 3 article v2.0 'An Asset Register You Can Trust in MRI Evolution' "
                       "and long-video script v2.0 (scaitechs.com, Insights)", version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["summary"] = ("How to build and keep an asset register you can trust in MRI Evolution: what the asset record holds, the granularity rule, "
                 "one controlled classification list, codes and the mandatory attribute matrix, condition and criticality, onboarding a "
                 "building through staging checks, and keeping the register true.")
EP["article_url"] = "https://www.scaitechs.com/insights-mri-evolution-asset-register-locations"
EP["tags"] = "#MRIEvolution #AssetRegister #CAFM #FacilitiesManagement #AssetData"
EP["sections"] = [
 title_sec("EVO", 3),

 {"id": "01", "chapter": "What Trust Looks Like", "bar": "What trust looks like", "narration":
  "You know a register is trusted when people stop double-checking it. The engineer finds the boiler where the register says it is. "
  "Planned maintenance lands on real assets. And finance doesn't keep a spreadsheet on the side. "
  "Trust rests on four properties. Complete: everything that needs maintenance or lifecycle planning is in. "
  "Accurate: the register matches the site. Consistent: the same kind of asset is recorded the same way everywhere. "
  "And current: changes on site reach the register within days, not at the next survey. "
  "A question we often hear: isn't that just a big survey every few years? "
  "A survey makes a register complete for a day. Habits keep it trusted. We'll cover both.",
  "visual": {"kind": "multi", "scenes": [
     cards("Four Properties of a Trusted Register", [
       ("Complete", "Everything that needs maintenance or lifecycle planning", "Complete: everything", "blue"),
       ("Accurate", "The register matches the site", "Accurate: the register matches", "blue"),
       ("Consistent", "The same kind of asset, recorded the same way", "Consistent: the same kind", "navy"),
       ("Current", "Changes reach the register within days", "And current", "green")], cols=4,
       end="A question we often hear"),
     q("Isn't that just a big survey every few years?", [
       ("A survey: complete for a day", "Habits keep it trusted", "A survey makes a register complete for a day", "green")])]}},

 {"id": "02", "chapter": "What MRI Evolution Records", "bar": "The asset record", "narration":
  "MRI's public user guide defines an asset as a piece of equipment or kit that needs to be maintained. The record is rich. "
  "An asset code, which a code template can generate. Site, building and location. A classification that fills system, tag, type and name. "
  "Manufacturer, model, serial number and barcode. "
  "Then the financial and risk side: purchase date and cost, replacement cost, lifespan, warranty, and a condition grade with its survey date, "
  "plus risk scores for operational, health and safety, environmental and lease obligations. "
  "Parent and child assets, groupings and networks. An asset status. And a PPM tab where the asset's schedules live. "
  "That richness is a strength and a trap. A register that tries to fill every field for every asset never finishes. "
  "One that fills the right fields for the right assets becomes trusted.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Asset record (house-style mock-up, not a product screen)", "end": "That richness is a strength",
      "note": "MRI Evolution online user guide, Assets. Accessed 20 December 2026.", "rows": [
       {"t": "Identity and place", "b": "Asset code (code template) · site · building · location", "at": "An asset code"},
       {"t": "Classification · make and model", "b": "System, tag, type, name · manufacturer · model · serial · barcode", "at": "A classification that fills"},
       {"t": "Financial and risk", "b": "Cost · replacement cost · lifespan · warranty · condition and survey date · risk scores", "s": "amber", "at": "the financial and risk side"},
       {"t": "Structure, status and PPM", "b": "Parent and child · groupings · networks · status · PPM tab", "s": "blue", "at": "Parent and child assets"}],
      "side": [{"t": "An asset", "b": "Equipment or kit that needs to be maintained", "s": "navy", "at": "defines an asset"}]},
     cards("A Strength and a Trap", [
       ("Every field for every asset", "Never finishes", "never finishes", "red"),
       ("The right fields for the right assets", "Becomes trusted", "becomes trusted", "green")], start="That richness is a strength")]}},

 {"id": "03", "chapter": "The Granularity Rule", "bar": "Granularity", "narration":
  "The commonest flaw in any register is inconsistent granularity. One site lists every light fitting; the next lists lighting as one item. "
  "Neither can be maintained or reported the same way. "
  "So ask three questions. Does it need its own planned maintenance? Does it carry its own statutory or insurance inspection? "
  "Would anyone want its own cost or failure history? If any answer is yes, register it individually. "
  "Otherwise, group it, with a quantity, or make it a component of a parent. "
  "Boilers, lifts, generators and fire alarm panels are individual. Fire doors are individual where they're inspected door by door. "
  "Standard office lights are grouped per floor. The rule of thumb: follow the evidence. "
  "If an inspection certificate names an item individually, the register should too. "
  "In one synthetic example, a housing association had one region listing every emergency light fitting and another listing one item per building. "
  "Compliance reports couldn't compare the two, and the second region couldn't show which fitting failed its annual test. "
  "Decide granularity per asset type, not per surveyor.",
  "visual": {"kind": "multi", "scenes": [
     cards("Three Questions", [
       ("Own planned maintenance?", "", "its own planned maintenance", "blue"),
       ("Own statutory or insurance inspection?", "", "its own statutory or insurance inspection", "blue"),
       ("Own cost or failure history wanted?", "", "its own cost or failure history", "blue"),
       ("Any yes: register individually", "Otherwise group with a quantity, or a component", "register it individually", "green")], cols=4,
       end="Boilers, lifts"),
     {"kind": "code2", "heading": "Follow the Evidence", "start": "Boilers, lifts", "end": "In one synthetic example",
      "left": {"title": "Individual", "rows": [
        {"t": "Boilers · lifts · generators", "s": "blue", "at": "Boilers, lifts, generators"},
        {"t": "Fire alarm panels", "s": "blue", "at": "fire alarm panels are individual"},
        {"t": "Fire doors", "b": "Where inspected door by door", "at": "Fire doors are individual"}]},
      "right": {"title": "Grouped", "rows": [
        {"t": "Office luminaires", "b": "Grouped per floor, with a quantity", "at": "Standard office lights are grouped"},
        {"t": "Rule of thumb", "b": "If a certificate names it individually, so does the register", "s": "green", "at": "follow the evidence"}]}},
     cards("Synthetic: A Housing Association", [
       ("Region A: every fitting · Region B: one item per building", "", "a housing association", "amber"),
       ("Reports couldn't compare", "No proof of which fitting failed", "Compliance reports couldn't compare", "red"),
       ("Decide per asset type", "Not per surveyor", "Decide granularity per asset type", "green")], start="In one synthetic example")]}},

 {"id": "04", "chapter": "One Classification List", "bar": "Classification", "narration":
  "Every asset needs one classification from one controlled list. One owner adds or changes classifications. "
  "Every classification maps to a task set, or is marked as having no planned maintenance. And there's no miscellaneous bucket in production. "
  "Many UK organisations align asset types with a maintenance library such as SFG20. "
  "SFG20's public partner page says MRI Software integrates its compliant schedules, that users can review and approve updates before applying them, "
  "and that the integration requires an SFG20 licence. Which route applies to your edition is one to confirm with both. "
  "A question we often hear: what if a surveyor finds something that doesn't fit any classification? "
  "That's a question for the owner, not a bucket. Park the item in staging, decide, and then load it.",
  "visual": {"kind": "multi", "scenes": [
     cards("One Controlled List", [
       ("One list, one owner", "Adds or changes classifications", "One owner adds or changes", "blue"),
       ("Mapped to a task set", "Or marked as no planned maintenance", "maps to a task set", "navy"),
       ("No miscellaneous bucket", "In production", "no miscellaneous bucket", "red"),
       ("SFG20 alignment", "Review and approve updates · requires an SFG20 licence", "SFG20's public partner page", "amber")], cols=2,
       end="A question we often hear", note="SFG20 public partner page, accessed 20 December 2026. Confirm the route for your edition."),
     q("What if a surveyor finds something that doesn't fit?", [
       ("A question for the owner, not a bucket", "Park in staging · decide · then load", "Park the item in staging", "green")])]}},

 {"id": "05", "chapter": "Codes, Descriptions and the Attribute Matrix", "bar": "Codes and attributes", "narration":
  "For codes, choose one approach and use it everywhere. A generated code never collides and never needs to change. "
  "A structured code is readable, but it must not change when the asset moves, so never put the room or the contract inside it. "
  "For most estates, a generated key plus a readable label works best. "
  "Descriptions follow one pattern. Type and number, one key characteristic, and a hint of where it is. "
  "Boiler 2, gas fired, 250 kilowatts, Roof Plant Room 1. The location field remains the truth. "
  "Then a mandatory attribute matrix. Classification, location, description and status are mandatory for everything. "
  "Barcode, serial number, install date, condition and criticality become mandatory for statutory and safety assets. "
  "Replacement cost and lifespan are mandatory for high-value plant. Grouped populations must carry a quantity.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Codes and Descriptions (Synthetic)", "end": "Then a mandatory attribute matrix",
      "left": {"title": "Generated code", "rows": [
        {"t": "A0012345", "b": "Never collides, never changes", "s": "green", "at": "A generated code never collides"},
        {"t": "Best for most estates", "b": "Generated key plus a readable label", "s": "green", "at": "a generated key plus a readable label"}]},
      "right": {"title": "Structured code and description", "rows": [
        {"t": "NMC-B02-AHU-003", "b": "Readable; never encode the room or the contract", "s": "amber", "at": "A structured code is readable"},
        {"t": "Boiler 2, gas fired 250 kW, Roof Plant Room 1", "b": "Type and number · key characteristic · where", "at": "Descriptions follow one pattern"},
        {"t": "The location field", "b": "Remains the truth", "s": "blue", "at": "The location field remains the truth"}]}},
     {"kind": "window", "title": "Mandatory attribute matrix", "start": "Then a mandatory attribute matrix", "rows": [
       {"t": "All assets", "b": "Classification · location · description · status", "s": "blue", "at": "mandatory for everything"},
       {"t": "Statutory and safety", "b": "Barcode · serial · install date · condition · criticality", "s": "amber", "at": "mandatory for statutory and safety assets"},
       {"t": "High-value plant", "b": "Replacement cost · lifespan", "at": "mandatory for high-value plant"},
       {"t": "Grouped", "b": "Quantity", "s": "green", "at": "Grouped populations must carry a quantity"}],
      "side": [{"t": "Mandatory · Recommended · Optional", "b": "One matrix for every survey", "s": "navy"}]}]}},

 {"id": "06", "chapter": "Condition, Criticality and Structure", "bar": "Condition and structure", "narration":
  "Agree your condition scale before the survey. A common four-grade example runs from A, good, to D, failed or at serious risk. "
  "Always record the survey date with the grade. A grade without a date is an opinion with no expiry. "
  "Keep criticality short, for example three levels, so people apply it consistently. "
  "It should drive reactive priority defaults and the order of capital replacement. "
  "For structure, use parents and children for separately maintained components, such as the fans in an air handling unit. "
  "Use groupings for systems maintained together, and networks where an upstream failure explains downstream symptoms. "
  "Go one level deeper only when that level has its own maintenance or failure history. "
  "A question we often hear: can't we just model every component, to be safe? "
  "A three-level tree that nobody maintains is worse than a flat list that's right. Depth costs effort every time an asset is replaced.",
  "visual": {"kind": "multi", "scenes": [
     cards("Condition and Criticality", [
       ("Condition A to D", "A good · D failed or at serious risk", "A common four-grade example", "blue"),
       ("Always with a survey date", "A grade without a date has no expiry", "Always record the survey date", "amber"),
       ("Criticality 1 to 3", "Critical · important · routine", "Keep criticality short", "navy"),
       ("Drives priorities", "Reactive defaults · capital replacement order", "reactive priority defaults", "green")], cols=2,
       end="For structure"),
     {"kind": "flow", "heading": "Structure: Only as Deep as the History", "start": "For structure", "end": "A question we often hear", "nodes": [
       {"t": "Parent and child", "b": "Air handling unit: supply fan, extract fan, heat recovery wheel", "s": "blue", "at": "use parents and children"},
       {"t": "Groupings", "b": "Systems maintained together", "at": "Use groupings"},
       {"t": "Networks", "b": "Boiler, heating circuit, radiators", "s": "navy", "at": "networks where an upstream failure"},
       {"t": "One level deeper", "b": "Only with its own maintenance or failure history", "s": "amber", "at": "Go one level deeper only"}]},
     q("Can't we just model every component, to be safe?", [
       ("A flat list that's right", "Beats a three-level tree nobody maintains", "A three-level tree", "green")])]}},

 {"id": "07", "chapter": "Onboarding a Building", "bar": "Onboarding", "narration":
  "Let's onboard one synthetic building, the Science Block, ahead of a new maintenance contract. "
  "First, a pre-survey pack: the location list, the classification list, the attribute matrix, the condition scale and a reserved range of barcode labels. "
  "Then the survey, plant rooms first, floor by floor. "
  "Then the step most teams skip: staging checks before import. In this synthetic example, four hundred and twelve rows were surveyed. "
  "Nine had a classification problem. Six pointed at locations not in the hierarchy, two of them real risers that had been missed. "
  "Three barcodes were duplicated. Fourteen statutory assets lacked a serial or install date. After fixes, four hundred and ten rows were ready. "
  "A question we often hear: why not import first and fix in the system? "
  "Because once a duplicate is in production, mobile verification and PPM start using it. "
  "Validate in staging, import, then count by classification and location and reconcile against staging. "
  "Finally, every statutory and high-value asset needs a PPM schedule, or a written reason why not.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Onboarding the Science Block (Synthetic)", "end": "Then the step most teams skip", "nodes": [
       {"t": "Pre-survey pack", "b": "Locations · classifications · matrix · condition scale · label range", "s": "blue", "at": "a pre-survey pack"},
       {"t": "Survey", "b": "Plant rooms first, floor by floor", "at": "Then the survey"},
       {"t": "Staging checks", "b": "Before import", "s": "amber", "at": "most teams skip"},
       {"t": "Import and reconcile", "b": "Counts by classification and location"},
       {"t": "Hand over to PPM", "b": "Schedule or written reason", "s": "green"}]},
     {"kind": "window", "title": "Staging checks (synthetic)", "start": "Then the step most teams skip", "end": "A question we often hear", "rows": [
       {"t": "412 rows surveyed", "b": "", "s": "blue", "at": "four hundred and twelve rows"},
       {"t": "9 classification issues · 6 locations not found", "b": "Two were real risers that had been missed", "s": "amber", "at": "Six pointed at locations"},
       {"t": "3 duplicate barcodes", "b": "", "s": "red", "at": "Three barcodes were duplicated"},
       {"t": "14 statutory assets missing serial or install date", "b": "", "s": "amber", "at": "Fourteen statutory assets"},
       {"t": "410 rows ready", "b": "After fixes", "s": "green", "at": "four hundred and ten rows were ready"}],
      "side": [{"t": "Validate before import", "b": "Never fix in production", "s": "green", "at": "staging checks before import"}]},
     q("Why not import first and fix in the system?", [
       ("A duplicate in production gets used", "By mobile verification and PPM", "once a duplicate is in production", "red"),
       ("Validate · import · reconcile", "Every statutory and high-value asset: a PPM or a reason", "Validate in staging", "green")])]}},

 {"id": "08", "chapter": "Keeping It True", "bar": "Keeping it true", "narration":
  "A register is accurate the day a survey finishes and starts decaying the next morning. "
  "In one synthetic example, a school estate replaced a boiler during a repair, but the register wasn't updated. "
  "For two years, services were issued for a boiler that no longer existed, and the new boiler had no history at all. "
  "So make upkeep part of normal work. When an engineer replaces an asset during a task, closure should prompt for the change, "
  "the old asset's status should change, and its PPM should move to the new one. "
  "Verify a share of sites every year with the mobile tools you're licensed for. Name an owner per region or contract. "
  "And never delete an asset with history; change its status. "
  "Then run five checks every month on an export. Active assets with no location. Statutory assets with no live PPM. "
  "Live PPM on assets that aren't active. Duplicate barcodes. And condition grades older than your survey cycle. "
  "Watch the trend, not just the number.",
  "visual": {"kind": "multi", "scenes": [
     cards("Synthetic: A School Estate", [
       ("Boiler replaced during a repair", "Register not updated", "a school estate replaced a boiler", "amber"),
       ("Two years of services", "For a boiler that no longer existed", "For two years", "red")], end="So make upkeep part of normal work"),
     {"kind": "code2", "heading": "Habits and Monthly Checks", "start": "So make upkeep part of normal work",
      "note": "Illustrative staging extract, not the MRI Evolution schema",
      "left": {"title": "Habits", "rows": [
        {"t": "Capture change at task closure", "b": "Old asset's status changes; its PPM moves", "s": "green", "at": "closure should prompt for the change"},
        {"t": "Verify a share of sites each year", "at": "Verify a share of sites"},
        {"t": "Named data owners", "at": "Name an owner per region"},
        {"t": "Change status, never delete", "s": "amber", "at": "never delete an asset with history"}]},
      "right": {"title": "Five monthly checks", "rows": [
        {"t": "Active assets with no location", "at": "Active assets with no location"},
        {"t": "Statutory assets with no live PPM", "s": "red", "at": "Statutory assets with no live PPM"},
        {"t": "Live PPM on inactive assets", "at": "Live PPM on assets that aren't active"},
        {"t": "Duplicate barcodes", "at": "Duplicate barcodes"},
        {"t": "Condition older than the survey cycle", "b": "Watch the trend", "at": "condition grades older"}]}}]}},

 {"id": "09", "chapter": "The Register Checklist", "bar": "Checklist", "narration":
  "Let's bring it together. Here's the checklist we'd want signed before the first asset is imported. "
  "Hierarchy ready. Granularity decided per asset type. One classification list with an owner, mapped to task sets. One code approach. "
  "A description convention. A mandatory attribute matrix. Condition and criticality scales agreed. Label ranges reserved per survey team. "
  "Staging checks before every import, reconciliation after. Point-of-work capture configured, and monthly checks running. "
  "A question we often hear: if I only add one check this month? "
  "Statutory assets with no live PPM. It's the check most likely to find a compliance gap before an auditor does.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Register Checklist", "end": "A question we often hear", "items": [
       {"t": "Hierarchy ready", "at": "Hierarchy ready"},
       {"t": "Granularity per asset type", "at": "Granularity decided"},
       {"t": "One classification list, mapped to task sets", "at": "One classification list with an owner"},
       {"t": "One code approach · description convention", "at": "One code approach"},
       {"t": "Mandatory attribute matrix", "at": "A mandatory attribute matrix"},
       {"t": "Condition and criticality scales", "at": "Condition and criticality scales agreed"},
       {"t": "Label ranges per survey team", "at": "Label ranges reserved"},
       {"t": "Staging checks and reconciliation", "at": "Staging checks before every import"},
       {"t": "Point-of-work capture · monthly checks", "at": "Point-of-work capture"}]},
     q("If I only add one check this month?", [
       ("Statutory assets with no live PPM", "Finds a compliance gap before an auditor does", "Statutory assets with no live PPM", "green")])]}},

 {"id": "10", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Three ideas to take away from this episode. Follow the evidence when deciding granularity. "
  "Keep one controlled classification list. And make upkeep part of task closure, not a project. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Follow the evidence for granularity", "at": "Follow the evidence"},
     {"t": "One controlled classification list", "at": "one controlled classification list"},
     {"t": "Upkeep at the point of work", "at": "make upkeep part of task closure"}]}},

 end_sec("EVO", 3, "with the attribute matrix, the onboarding example and the monthly checks"),
]
