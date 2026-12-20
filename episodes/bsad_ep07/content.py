# Building Safety and Asset Data, Episode 7: Worked Example: Asset Register Verification During an FM Mobilisation. Narration = captions.
# Source: BSAD Episode 7 article v2.0 and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Synthetic scenario only.
from series_cafm_extra import ep_meta, title_sec, end_sec


def q(text, anchor, extra=None):
    items = [{"t": "A question we often hear", "b": text, "s": "amber", "at": anchor}] + (extra or [])
    return {"kind": "cards", "heading": "A Question We Often Hear", "cols": 1 if not extra else len(items), "start": anchor, "items": items}


EP = ep_meta("BSAD", 7, "BSAD Episode 7 article v2.0 'Worked Example: Asset Register Verification During an FM Mobilisation' and long-video script v2.0 (scaitechs.com, Insights)",
             version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["summary"] = ("A synthetic worked example: an FM provider mobilising a five-year contract for eighty-five buildings stages and profiles a spreadsheet handover, "
                 "maps free-text types to standard classes in MRI Evolution, verifies by risk, loads in waves and sets day-one rules.")
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-mobilisation-asset-verification"
EP["tags"] = "#FMMobilisation #AssetData #MRIEvolution #CAFM #FacilitiesManagement #BuildingSafety #WorkedExample"
EP["sections"] = [
 title_sec("BSAD", 7),

 {"id": "01", "chapter": "A Migration Under Pressure", "bar": "Under pressure", "narration":
  "A mobilisation is a migration under pressure. Twelve weeks, a register you didn't build, and planned maintenance due on day one. Today's example is synthetic, built for teaching. "
  "An FM provider has won a five-year hard FM contract covering eighty-five buildings. "
  "Two of them are mixed-use towers over eighteen metres, with flats above commercial floors, treated as higher-risk buildings, with the property owner as principal accountable person. "
  "The provider runs MRI Evolution. The outgoing provider hands over the register as a set of spreadsheets: inconsistent, partly out of date, and with a different classification scheme. "
  "Surveys can cover every safety-critical asset in the towers, but only a sample elsewhere. And the owner expects the records to support its golden thread information for the towers. "
  "A question we often hear: why not just import the spreadsheets and fix things as they come up? "
  "Because then you load the errors at speed, and generate day-one jobs for assets that don't exist. Look first, then load.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "The situation (synthetic)", "cols": 2, "end": "A question we often hear", "items": [
       {"t": "Five-year hard FM contract", "b": "85 buildings · 12-week mobilisation", "s": "navy", "at": "five-year hard FM contract"},
       {"t": "Two mixed-use towers over 18 m", "b": "Higher-risk · owner is principal accountable person", "s": "red", "at": "Two of them are mixed-use towers"},
       {"t": "Handover: spreadsheets", "b": "Inconsistent · out of date · different classes", "s": "amber", "at": "a set of spreadsheets"},
       {"t": "Survey by risk", "b": "Every safety-critical asset in the towers; a sample elsewhere", "s": "green", "at": "Surveys can cover"}]},
     q("Why not just import the spreadsheets and fix things as they come up?", "A question we often hear",
       [{"t": "Look first, then load", "b": "Otherwise errors load at speed, with day-one jobs for missing assets", "s": "green", "at": "Look first, then load"}])]}},

 {"id": "02", "chapter": "Stage and Profile in Week One", "bar": "Stage and profile", "narration":
  "Step one: combine every spreadsheet into a single staging set, recording which file, sheet and row each line came from. "
  "Keep the raw values and the standardised values side by side, so every transformation can be explained later. "
  "Then profile it. Twenty-four thousand eight hundred and seventy rows. Eleven hundred and twenty with no building. "
  "One thousand nine hundred and forty different free-text asset types. Three thousand four hundred rows with identical description, building and floor. "
  "And six thousand two hundred, about a quarter, whose last service is more than two years old. "
  "Each of those numbers means something different. Identical rows aren't always duplicates: ten identical light fittings on one floor are ten assets. "
  "Old service dates could mean assets that no longer exist, assets that have been neglected, or work done without records. Only a survey can tell them apart. "
  "A question we often hear: and you show those numbers to the client in week one? "
  "Yes, formally. Raising handover data issues in week one is a conversation. Raising them in week eleven is a dispute.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Step 1: one staging set", "end": "Then profile it", "nodes": [
       {"t": "Many spreadsheets", "b": "From the outgoing provider", "s": "amber", "at": "combine every spreadsheet"},
       {"t": "One staging set", "b": "File · sheet · row on every line", "s": "blue", "at": "a single staging set"},
       {"t": "Raw and standardised", "b": "Side by side: every transformation explained", "s": "green", "at": "Keep the raw values"}]},
     {"kind": "window", "title": "Week-one profile (synthetic)", "start": "Then profile it", "end": "A question we often hear", "rows": [
       {"t": "Rows in the staging set", "b": "24,870", "s": "navy", "at": "Twenty-four thousand eight hundred and seventy rows"},
       {"t": "No building", "b": "1,120 (4.5%)", "s": "red", "at": "Eleven hundred and twenty with no building"},
       {"t": "Free-text asset types", "b": "1,940", "s": "amber", "at": "One thousand nine hundred and forty"},
       {"t": "Identical description, building and floor", "b": "3,405 (13.7%)", "s": "amber", "at": "Three thousand four hundred rows"},
       {"t": "Last service over 24 months ago", "b": "6,210 (25%)", "s": "amber", "at": "about a quarter"}],
      "side": [{"t": "Not always duplicates", "b": "Ten identical light fittings = ten assets", "s": "blue", "at": "Identical rows aren't always duplicates"},
               {"t": "Only a survey can tell", "b": "Gone · neglected · unrecorded work", "s": "navy", "at": "Only a survey can tell"}]},
     q("And you show those numbers to the client in week one?", "A question we often hear",
       [{"t": "Yes, formally", "b": "Week one: a conversation · week eleven: a dispute", "s": "green", "at": "Yes, formally"}])]}},

 {"id": "03", "chapter": "Classes and Locations", "bar": "Classes and locations", "narration":
  "Step two: map the free-text types to the provider's standard classes in MRI Evolution, each with a task standard reference and a criticality code. "
  "Many UK providers align these with SFG20, which colour-codes tasks: red for tasks that may help achieve legal compliance, pink for business-critical or contractual, "
  "amber for best practice, green for discretionary. "
  "Synonym tables handle most of it. Engineers confirm the fuzzy matches and map the rest by hand, biggest groups first. Every mapping goes into a rule register. "
  "Nineteen hundred and forty types become two hundred and ten classes. "
  "Step three: build locations before assets. Building codes match the owner's property references. Floor codes follow one pattern across all eighty-five buildings. "
  "In the towers, the structure goes down to spaces, so every fire door can be placed exactly. "
  "The eleven hundred and twenty rows with no building are resolved by matching serial numbers and descriptions against other files, then by site visits. "
  "In this example, a thousand and four were placed, seventy-nine turned out to be duplicates, and thirty-seven went to the survey queue.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Step 2: criticality aligned with SFG20", "cols": 4, "end": "Synonym tables", "items": [
       {"t": "Red", "b": "May help achieve legal compliance", "s": "red", "at": "red for tasks"},
       {"t": "Pink", "b": "Business-critical or contractual", "s": "amber", "at": "pink for business-critical"},
       {"t": "Amber", "b": "Best practice", "s": "amber", "at": "amber for best practice"},
       {"t": "Green", "b": "Discretionary", "s": "green", "at": "green for discretionary"}]},
     {"kind": "flow", "heading": "Mapping 1,940 types to 210 classes", "start": "Synonym tables", "end": "Step three", "nodes": [
       {"t": "Exact synonyms", "b": "1,212 types", "s": "blue", "at": "Synonym tables handle most of it"},
       {"t": "Fuzzy, engineer confirmed", "b": "498 types", "at": "Engineers confirm the fuzzy matches"},
       {"t": "Engineer manual", "b": "230 types, biggest groups first", "at": "map the rest by hand"},
       {"t": "210 standard classes", "b": "Every mapping in the rule register", "s": "green", "at": "two hundred and ten classes"}]},
     {"kind": "window", "title": "Step 3: locations before assets", "start": "Step three", "rows": [
       {"t": "Building codes", "b": "Match the owner's property references", "s": "blue", "at": "Building codes match"},
       {"t": "Floor codes", "b": "One pattern across all 85 buildings", "at": "Floor codes follow one pattern"},
       {"t": "Towers: down to spaces", "b": "Flats · lobbies · stair cores · risers", "s": "navy", "at": "down to spaces"},
       {"t": "1,120 rows with no building", "b": "Serial and description matching, then site visits", "s": "amber", "at": "rows with no building are resolved"}],
      "side": [{"t": "1,004 placed", "s": "green", "at": "a thousand and four were placed"},
               {"t": "79 duplicates", "s": "amber", "at": "seventy-nine turned out"},
               {"t": "37 to the survey queue", "s": "red", "at": "thirty-seven went to the survey queue"}]}]}},

 {"id": "04", "chapter": "Verify by Risk", "bar": "Verify by risk", "narration":
  "Survey effort should follow risk. Every safety-critical asset in the towers, and a ten per cent sample everywhere else. "
  "First, agree what verified means: existence, exact location, identity from the rating plate, and a condition grade from a list. "
  "Saw some fire doors on floor nine isn't verification. "
  "In the synthetic tower survey, of twelve hundred and sixty assets dealt with, one thousand and thirty-one were found as recorded, about eighty-two per cent. "
  "Ninety-six were in the wrong location. Fifty-eight weren't found. And seventy-five were found but missing from the register altogether. "
  "Notice the denominator. Against everything dealt with, it's eighty-two per cent. Against recorded assets only, it's eighty-seven. "
  "Both are fair. Mixing them in different reports causes arguments, so state which one you use, every time. "
  "A question we often hear: what happens to the fifty-eight that weren't found? Delete them? "
  "Never straight away. A second visit with access equipment found twenty-one concealed assets. "
  "Thirty were removed in an old refurbishment, confirmed from project records, and decommissioned with that evidence. "
  "Seven stayed unexplained, and went to the owner as information gaps, in writing. "
  "The seventy-five newly found assets were tagged, photographed and classified on site, then loaded with a found-at-mobilisation flag. "
  "Any safety-critical one with no inspection history got a first inspection in the first month. "
  "And the ninety-six in the wrong place were moved only after the fire safety lead checked whether a door recorded on floor eight but found on floor nine meant floor eight had a door missing.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "What verified means", "end": "In the synthetic tower survey",
      "left": {"title": "Not enough", "rows": [
        {"t": "'Saw some fire doors on floor 9'", "s": "red", "at": "Saw some fire doors on floor nine"}]},
      "right": {"title": "Enough", "rows": [
        {"t": "Existence", "s": "green", "at": "existence"},
        {"t": "Exact location: space code", "s": "green", "at": "exact location"},
        {"t": "Identity from the rating plate", "s": "green", "at": "identity from the rating plate"},
        {"t": "Condition grade from a list", "s": "green", "at": "a condition grade"}]}},
     {"kind": "window", "title": "Tower survey results (synthetic)", "start": "In the synthetic tower survey", "end": "A question we often hear", "rows": [
       {"t": "Found as recorded", "b": "1,031", "s": "green", "at": "one thousand and thirty-one were found"},
       {"t": "Wrong location", "b": "96", "s": "amber", "at": "Ninety-six were in the wrong location"},
       {"t": "Not found", "b": "58", "s": "red", "at": "Fifty-eight weren't found"},
       {"t": "Found, missing from the register", "b": "75", "s": "blue", "at": "seventy-five were found"}],
      "side": [{"t": "1,031 / 1,260 = 81.8%", "b": "Everything dealt with", "s": "navy", "at": "Against everything dealt with"},
               {"t": "1,031 / 1,185 = 87.0%", "b": "Recorded assets only · state the denominator", "s": "blue", "at": "Against recorded assets only"}]},
     q("What happens to the fifty-eight that weren't found? Delete them?", "A question we often hear",
       [{"t": "21 concealed", "b": "Found with access equipment", "s": "green", "at": "found twenty-one concealed assets"},
        {"t": "30 removed", "b": "Decommissioned with evidence", "s": "amber", "at": "Thirty were removed"},
        {"t": "7 unexplained", "b": "To the owner in writing", "s": "red", "at": "Seven stayed unexplained"}]),
     {"kind": "cards", "heading": "New finds and moved assets", "start": "The seventy-five newly found assets", "items": [
       {"t": "75 newly found", "b": "Tagged · photographed · found-at-mobilisation flag", "s": "blue", "at": "The seventy-five newly found assets"},
       {"t": "First inspection in month one", "b": "Safety-critical with no history", "s": "amber", "at": "a first inspection in the first month"},
       {"t": "96 in the wrong place", "b": "Fire safety lead checks for a missing door first", "s": "red", "at": "the ninety-six in the wrong place"}]}]}},

 {"id": "05", "chapter": "Load in Waves", "bar": "Load in waves", "narration":
  "Step five: load in waves, towers first, with a three-layer reconciliation after every wave. Counts by building, class and status. A staging key on every loaded record. "
  "And business checks: every tower safety-critical asset verified, every asset with a valid location, every statutory class with a task standard. "
  "For the first wave: three thousand and four loaded, seventy-nine merged, none rejected and thirty-seven pending survey. Three thousand one hundred and twenty in total. "
  "The categories add up. If they don't, there's a defect. "
  "A question we often hear: is a ten per cent sample really enough for the other eighty-three buildings? "
  "It's a common starting point for lower-risk assets. In this example, eighty-seven per cent of the sample was found as recorded. "
  "That suggests around three thousand records needing correction, found through planned visits in the first year. "
  "If the first sample had shown a much higher error rate, the sample would have grown.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Three waves, towers first", "end": "For the first wave", "nodes": [
       {"t": "Wave 1", "b": "The two towers", "s": "red", "at": "towers first"},
       {"t": "Wave 2", "b": "Offices A to M", "at": "three-layer reconciliation"},
       {"t": "Wave 3", "b": "Offices N to Z and retail", "at": "A staging key"},
       {"t": "Business checks", "b": "Verified · valid location · task standard", "s": "green", "at": "And business checks"}]},
     {"kind": "window", "title": "Wave 1 reconciliation (synthetic)", "start": "For the first wave", "end": "A question we often hear", "rows": [
       {"t": "Loaded", "b": "3,004", "s": "green", "at": "three thousand and four loaded"},
       {"t": "Merged", "b": "79", "at": "seventy-nine merged"},
       {"t": "Rejected", "b": "0", "at": "none rejected"},
       {"t": "Pending survey", "b": "37", "s": "amber", "at": "thirty-seven pending survey"}],
      "side": [{"t": "3,004 + 79 + 0 + 37 = 3,120 ✓", "s": "green", "at": "Three thousand one hundred and twenty in total"},
               {"t": "If they don't add up", "b": "There's a defect", "s": "red", "at": "If they don't"}]},
     q("Is a ten per cent sample really enough for the other eighty-three buildings?", "A question we often hear",
       [{"t": "A common starting point", "b": "87% found as recorded · about 3,000 corrections in year one", "s": "blue", "at": "a common starting point"},
        {"t": "Higher error rate?", "b": "Grow the sample", "s": "amber", "at": "the sample would have grown"}])]}},

 {"id": "06", "chapter": "Planned Maintenance and Day-One Rules", "bar": "Day-one rules", "narration":
  "Step six: generate planned maintenance from the task standard, rather than copying the outgoing provider's schedules. Then compare. "
  "In this example, communal fire doors in the towers were on a six-monthly schedule. "
  "In England, residential buildings with storeys over eleven metres need quarterly checks of fire doors in the common parts, and annual checks of flat entrance doors on a best-endeavour basis. "
  "The copied schedule would have been wrong from day one. "
  "Step seven: set day-one rules. Mandatory results on statutory jobs. A linked follow-on job for every failed inspection. Certificates attached. "
  "Access attempts recorded for flat entrance doors. And outcomes on the mobile job for new assets found and assets not found, routed to a data administrator. "
  "MRI Evolution and MRI Evolution Go can support this with mandatory fields and controlled lists; confirm the options for your release. "
  "A question we often hear: isn't generating every schedule from scratch a lot of extra work? "
  "Less than inheriting someone else's mistakes. Generate, then investigate the big differences. Sometimes the old schedule was right for a reason, and you'll want to know it.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Step 6: generate, then compare", "end": "Step seven",
      "left": {"title": "Copied from the outgoing provider", "rows": [
        {"t": "Communal fire doors (towers): six-monthly", "s": "red", "at": "on a six-monthly schedule"},
        {"t": "Flat entrance doors: none", "s": "red", "at": "would have been wrong from day one"}]},
      "right": {"title": "Generated from the task standard", "rows": [
        {"t": "Communal fire doors: quarterly", "s": "green", "at": "quarterly checks of fire doors"},
        {"t": "Flat entrance doors: annual, best endeavour", "s": "green", "at": "annual checks of flat entrance doors"}]}},
     {"kind": "check", "heading": "Step 7: day-one rules", "start": "Step seven", "end": "A question we often hear", "items": [
       {"t": "Mandatory result: Pass · Fail · No access", "at": "Mandatory results on statutory jobs"},
       {"t": "Linked follow-on job for every failure", "at": "A linked follow-on job"},
       {"t": "Certificate attached", "at": "Certificates attached"},
       {"t": "Access attempts recorded", "at": "Access attempts recorded"},
       {"t": "New asset found · not found outcomes", "at": "outcomes on the mobile job"},
       {"t": "MRI Evolution and MRI Evolution Go: confirm for your release", "s": "amber", "at": "MRI Evolution Go can support"}]},
     q("Isn't generating every schedule from scratch a lot of extra work?", "A question we often hear",
       [{"t": "Generate, then investigate", "b": "Sometimes the old schedule was right for a reason", "s": "green", "at": "Generate, then investigate"}])]}},

 {"id": "07", "chapter": "The Owner's Information", "bar": "Owner's information", "narration":
  "Step eight: agree information sharing. The owner, not the provider, holds the golden thread duties for the towers. "
  "So the provider agrees, in writing, a monthly extract, a Microsoft Power BI summary, notification when a safety-critical asset is added, moved or removed, "
  "and the format of the register it'll hand back at the end of the contract. "
  "That last point is the one most often forgotten. Today's incoming provider is tomorrow's outgoing one. "
  "And the acceptance criteria were agreed in week two, before any load, so day-one readiness was a measurement, not a negotiation.",
  "visual": {"kind": "cards", "heading": "Agreed in writing with the owner", "cols": 4, "note": "Acceptance criteria agreed in week two, before any load", "items": [
     {"t": "Monthly extract", "s": "blue", "at": "a monthly extract"},
     {"t": "Microsoft Power BI summary", "s": "blue", "at": "a Microsoft Power BI summary"},
     {"t": "Change notification", "b": "Safety-critical asset added, moved or removed", "s": "amber", "at": "notification when a safety-critical asset"},
     {"t": "End-of-contract handover format", "b": "Today's incoming provider is tomorrow's outgoing one", "s": "green", "at": "the format of the register"}]}},

 {"id": "08", "chapter": "Outcome and Lessons", "bar": "Outcome and lessons", "narration":
  "On day one, in this synthetic example, every asset has a valid location, with thirty-seven held in a named verification queue. Every tower safety-critical asset is verified. "
  "Nineteen hundred and forty types are now two hundred and ten classes. And the tower data quality score has risen from sixty-one to ninety-six. "
  "The weakest component, certificate linking at seventy-three per cent, becomes the first priority for the next ninety days. "
  "Five lessons. Never take a handover register at face value. Build locations before assets. Let survey effort follow risk. Generate maintenance from a standard. "
  "And agree early what the owner needs, and what you'll hand back when you leave. "
  "The voice in this video is synthetic, and the scenario is invented.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Day-one results (synthetic)", "end": "Five lessons", "rows": [
       {"t": "Valid location", "b": "100% · 37 in a named verification queue", "s": "green", "at": "every asset has a valid location"},
       {"t": "Tower safety-critical assets verified", "b": "100%", "s": "green", "at": "Every tower safety-critical asset is verified"},
       {"t": "Classes", "b": "1,940 free-text types → 210 classes", "s": "blue", "at": "Nineteen hundred and forty types"},
       {"t": "Tower data quality score", "b": "61 → 96", "s": "green", "at": "from sixty-one to ninety-six"}],
      "side": [{"t": "Certificates linked: 73%", "b": "First priority for the next 90 days", "s": "amber", "at": "certificate linking at seventy-three"}]},
     {"kind": "check", "heading": "Five Lessons", "start": "Five lessons", "items": [
       {"t": "Never take a handover register at face value", "at": "Never take a handover register"},
       {"t": "Build locations before assets", "at": "Build locations before assets"},
       {"t": "Let survey effort follow risk", "at": "Let survey effort follow risk"},
       {"t": "Generate maintenance from a standard", "at": "Generate maintenance from a standard"},
       {"t": "Agree what the owner needs, and what you'll hand back", "at": "agree early what the owner needs"}]}]}},

 end_sec("BSAD", 7, "with the exception handling, the twelve-week plan, three more scenarios and a checklist"),
]
