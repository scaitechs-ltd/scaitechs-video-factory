# SCAITECHS Academy, Contract Mobilisation and Data Gathering, Topic 17: Mobilisation Toolkit. Narration = captions.
# Source: NT17 article v1.0 and long-video script v1.0 (Drive NEW_TOPICS_Dec2026). Presenter-free narration;
# presenter and challenger lines are spoken by the narrator, challenger questions shown as a card. Synthetic examples only.
from ntkit import meta, title_sec, end_sec, cards, q

EP = meta(17, "Contract Mobilisation and Data Gathering", "Mobilisation Toolkit: Excel and Word Templates",
          "What a good mobilisation toolkit contains and how to use it: the Excel registers and matrices, six rules for every template, "
          "the data quality dashboard, the Word documents that hold the agreements, one asset's journey through the templates, and three synthetic scenarios.",
          area=1, theme="maximo", tags="#Mobilisation #FacilitiesManagement #CAFM #AssetData #MRIEvolution #IBMMaximo",
          source="NT17 article v1.0 'Mobilisation Toolkit: Excel and Word Templates' and long-video script v1.0")
NEXT = "Loading Maximo Data With MxLoader"

EP["sections"] = [
 title_sec(EP, "Contract mobilisation and data gathering. The mobilisation toolkit: what a good set of Excel and Word templates contains, and how to use it on your next contract."),
 {"id": "01", "chapter": "Mobilisations Fail on Information", "bar": "Fail on information", "narration":
  "Mobilisation is the stretch between winning a facilities contract and delivering it properly. "
  "And here's the thing: mobilisations rarely fail on technology. They fail on information. "
  "An asset list that arrives in eleven formats. A statutory inspection nobody knew was due. "
  "Floor names on the drawings that don't match the signs on the walls. A service level schedule the helpdesk set up differently from the contract. "
  "Templates don't fix those problems by themselves. What they do is make the same questions get asked, in the same order, on every contract, "
  "and give everyone, client, outgoing provider and subcontractors, one shape for the answers. "
  "A question we often hear: can I download this toolkit somewhere? "
  "This episode is an explainer. Every layout you'll see is synthetic, built for this video, to show structure. Adapt the ideas to your own contracts and systems.",
  "visual": {"kind": "multi", "scenes": [
     cards("Where Mobilisations Really Fail", [
       ("Asset list in eleven formats", "", "An asset list that arrives in eleven formats", "red"),
       ("A statutory inspection nobody knew was due", "", "A statutory inspection nobody knew", "red"),
       ("Floor names that don't match the signs", "", "Floor names on the drawings", "amber"),
       ("Service levels set up differently from the contract", "", "A service level schedule", "amber")],
       cols=2, end="A question we often hear"),
     q("Can I download this toolkit somewhere?")]}},
 {"id": "02", "chapter": "The Toolkit at a Glance", "bar": "Toolkit at a glance", "narration":
  "A practical toolkit has two families. Excel workbooks hold structured data that will be validated, counted and loaded into a system such as MRI Evolution or Maximo Application Suite. "
  "Word documents hold the narrative: strategy, surveys, requests, decisions and sign-offs. "
  "On the Excel side: a plan and tracker, a RAID log for risks, assumptions, issues, dependencies and decisions, "
  "then registers for sites, assets, planned maintenance, compliance, suppliers and people, a service level matrix, a reference data workbook, and a data quality dashboard. "
  "On the Word side: the mobilisation strategy, site survey packs, the data request letter, meeting minutes, the go-live checklist and a lessons learned handover. "
  "A question we often hear: seventeen documents for every contract? "
  "No. A single-building cleaning contract might use six. A multi-region maintenance contract will use them all. Decide at kick-off, and record what you left out and why.",
  "visual": {"kind": "multi", "scenes": [
     cards("Two Families of Templates", [
       ("Excel: structured data", "Plan and tracker · RAID log · sites · assets · planned maintenance · compliance · suppliers · people · service levels · reference data · dashboard", "On the Excel side", "blue"),
       ("Word: the narrative", "Strategy · site survey pack · data request letter · minutes · go-live checklist · lessons learned", "On the Word side", "green")],
       end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("Seventeen documents for every contract?", "", "A question we often hear", "amber"),
       ("Scale it to the contract", "Six for one building · all of them for a multi-region contract", "A single-building cleaning contract", "green")],
       cols=1, start="A question we often hear")]}},
 {"id": "03", "chapter": "Six Rules for Every Template", "bar": "Six rules", "narration":
  "Six rules turn a folder of spreadsheets into a toolkit. "
  "One: one version, one owner, one place. The version goes in the file name, and an emailed copy is just a copy. "
  "Two: every workbook opens on a read me tab, and every Word document on a document control table. Nobody should need a phone call to understand a file. "
  "Three: structured columns, not free text. If a value comes from a list, use a drop-down fed by a reference tab. "
  "Free text is for notes, never for values a system will load or a report will count. "
  "Four: separate capture from load. The capture sheet is friendly, with readable headings and help text. The load sheet matches the target system's import format exactly. "
  "Five: every row has an identifier, a source and a status: captured, verified or loaded. "
  "Six: one colour key everywhere. Blue for input, grey for calculated, amber to check, green for verified.",
  "visual": {"kind": "check", "heading": "Six Rules for Every Template", "items": [
     {"t": "One version, one owner, one place", "at": "One: one version"},
     {"t": "A read me tab and document control", "at": "Two: every workbook"},
     {"t": "Structured columns, not free text", "at": "Three: structured columns"},
     {"t": "Separate capture from load", "at": "Four: separate capture"},
     {"t": "Every row: identifier, source, status", "at": "Five: every row"},
     {"t": "One colour key everywhere", "at": "Six: one colour key"}]}},
 {"id": "04", "chapter": "The Registers: Sites, Assets, Compliance", "bar": "The registers", "narration":
  "The site and location register comes first, because every other register points at it. "
  "One code per building that never changes. Consistent levels across every site. Car parks and roofs as named zones. "
  "And room names that match the signs, so the helpdesk can find what a caller describes. "
  "The asset register is usually the biggest and the most argued about. Its most valuable tab isn't the asset list. "
  "It's the asset types tab: for each type, which attributes are mandatory and which values are allowed. "
  "A chiller needs its refrigerant. A fire door needs its rating. The validation tab then counts what's missing, type by type. "
  "Define condition scores in words, not just numbers, so two surveyors give the same score to the same boiler. "
  "Then the compliance register: every statutory inspection, the last date, the next date, and where the evidence lives. "
  "A row marked unknown isn't a data gap. It's a compliance risk on day one. "
  "A question we often hear: the people register, isn't that personal data? "
  "Keep only what mobilisation needs: role, trade, skills, shift, device and system role. Anything personal under TUPE stays in the HR process, never in a shared workbook.",
  "visual": {"kind": "window", "title": "Registers (synthetic layouts)", "rows": [
     {"t": "Site and location register", "b": "One code per building, consistent levels, room names that match the signs", "s": "blue", "at": "The site and location register"},
     {"t": "Asset types tab", "b": "Mandatory attributes and allowed values per type", "s": "green", "at": "It's the asset types tab"},
     {"t": "Condition scores in words", "b": "1 to 5, each with a written definition", "at": "Define condition scores in words"},
     {"t": "Compliance register", "b": "Last date · next date · where the evidence lives", "s": "amber", "at": "Then the compliance register"},
     {"t": "Unknown = risk on day one", "b": "Book the inspection, tell the client", "s": "red", "at": "A row marked unknown"}],
   "side": [{"t": "A question we often hear", "b": "Isn't the people register personal data?", "s": "amber", "at": "A question we often hear"},
            {"t": "Only what mobilisation needs", "b": "TUPE details stay in the HR process", "s": "green", "at": "Keep only what mobilisation needs"}]}},
 {"id": "05", "chapter": "Matrices and the Data Quality Dashboard", "bar": "Matrices and dashboard", "narration":
  "The service level matrix turns the contract into something an administrator can configure and a tester can test. "
  "One row per priority. Every target with its calendar, what pauses the clock, and what it's measured from and to. "
  "Pair each row with test cases: Friday afternoon, the day before a bank holiday, three in the morning. "
  "The planned maintenance schedule links asset types to tasks and frequencies, often referencing a standard such as SFG20, with BS 8210 as broader guidance. "
  "Check the edition and licence that apply. Then multiply the schedule by the asset register and divide by the engineer hours you have. "
  "If the numbers don't fit, you want to know now, not in month three. "
  "And the data quality dashboard reads every register: rows, completeness, invalid values, duplicates, verified. "
  "It's the most persuasive page in any mobilisation meeting. Ninety-one per cent complete, forty-two invalid, six duplicates starts a conversation. "
  "The asset data's a bit patchy doesn't.",
  "visual": {"kind": "multi", "scenes": [
     cards("Matrices That Can Be Tested", [
       ("Service level matrix", "Per priority: calendar · clock pauses · measured from and to", "The service level matrix", "blue"),
       ("Test cases", "Friday afternoon · before a bank holiday · 3 a.m.", "Pair each row with test cases", "amber"),
       ("Planned maintenance schedule", "Asset types × tasks × frequencies, against engineer hours", "The planned maintenance schedule", "green")],
       end="And the data quality dashboard"),
     {"kind": "window", "title": "Data quality dashboard (synthetic)", "start": "And the data quality dashboard", "rows": [
       {"t": "Assets: 2,350 rows", "b": "91% complete", "s": "blue", "at": "And the data quality dashboard"},
       {"t": "42 invalid · 6 duplicates", "b": "64% verified · not ready", "s": "amber", "at": "Ninety-one per cent complete"},
       {"t": "Numbers start a conversation", "b": "'A bit patchy' doesn't", "s": "green", "at": "The asset data's a bit patchy"}]}]}},
 {"id": "06", "chapter": "The Word Documents", "bar": "Word documents", "narration":
  "Spreadsheets hold the data. The Word documents hold the agreements. Let's take the four that matter most. "
  "The mobilisation strategy agrees how mobilisation will run before it starts: scope, governance, workstreams, data and system approach, people and supply chain, risks and milestones. "
  "Often eight to fifteen pages. Short enough to be read. "
  "The data request letter goes with an information schedule: exactly what's needed, in which format, by when, and which template to use. "
  "Send the templates with the request. People return far better data when you give them the shape. "
  "The go-live checklist replaces are we ready with criteria and evidence. Sites loaded and verified. Critical assets with planned maintenance. "
  "Compliance unknowns with a plan. Service levels tested. Helpdesk and out-of-hours route tested. "
  "Going live with known exceptions is normal. Going live with unknown ones is how problems start. "
  "And the lessons learned document hands every open item to operations, with an owner and a date.",
  "visual": {"kind": "cards", "heading": "Four Documents That Matter Most", "cols": 2, "items": [
     {"t": "Mobilisation strategy", "b": "Scope · governance · workstreams · risks · milestones", "s": "blue", "at": "The mobilisation strategy"},
     {"t": "Data request letter", "b": "With an information schedule and the templates", "s": "green", "at": "The data request letter"},
     {"t": "Go-live checklist", "b": "Criteria and evidence; known exceptions only", "s": "amber", "at": "The go-live checklist"},
     {"t": "Lessons learned", "b": "Every open item to operations, with an owner and a date", "at": "the lessons learned document"}]}},
 {"id": "07", "chapter": "One Boiler's Journey", "bar": "One boiler's journey", "narration":
  "The toolkit works because the templates share keys. Let's follow one synthetic boiler. "
  "The site survey finds it in a ground floor plant room, with a photo. The asset register gives it an identifier, a location, condition four, statutory yes. "
  "The serial number isn't visible, so the row goes amber. "
  "The asset type rules say gas boilers need a serial number, so the dashboard counts one missing attribute, and the RAID log gets an action: capture it at the first service. "
  "The planned maintenance schedule links the boiler type to its annual service. The compliance register holds the last gas safety inspection and the next due date. "
  "And here's the catch at load time. If planned maintenance starts from the go-live date, statutory tasks can fall due in the wrong month, or not at all in year one. "
  "Seed every next due date from the compliance register's real history. "
  "A question we often hear: is that a common mistake? Very. And it's invisible until an inspection is missed. That's why the keys matter.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "One Synthetic Boiler Through the Toolkit", "end": "And here's the catch", "nodes": [
       {"t": "Site survey", "b": "Plant room, photo", "at": "The site survey finds it"},
       {"t": "Asset register", "b": "Condition 4, statutory, serial missing", "s": "amber", "at": "The asset register gives it"},
       {"t": "Type rules and dashboard", "b": "One missing attribute; RAID action", "at": "The asset type rules"},
       {"t": "Planned maintenance", "b": "Annual service linked", "at": "The planned maintenance schedule links"},
       {"t": "Compliance register", "b": "Last and next gas safety dates", "s": "green", "at": "The compliance register holds"}]},
     cards("The Catch at Load Time", [
       ("Next due taken from the go-live date", "Wrong: tasks land in the wrong month", "If planned maintenance starts from the go-live date", "red"),
       ("Next due taken from the last inspection", "Right: seeded from real history", "Seed every next due date", "green"),
       ("A question we often hear", "Is that a common mistake? Very.", "A question we often hear", "amber")],
       start="And here's the catch")]}},
 {"id": "08", "chapter": "Three Scenarios in Brief", "bar": "Three scenarios", "narration":
  "Three synthetic examples. A healthcare estate inherits nearly ten thousand asset rows with no types. "
  "In week three, the dashboard shows sixty-two per cent typed and over a thousand probable duplicates. "
  "The client funds a targeted survey of critical and statutory plant only. The numbers turned a vague problem into a funded decision. "
  "A retailer moves a hundred and forty stores in eight weeks. The site register, pre-filled with addresses, asks store managers only to confirm trading hours and access. "
  "A hundred and thirty-one reply within two weeks. "
  "And a university splitting work between its own team and three subcontractors adds one validated column: responsible party. On day one, every job routes without debate. "
  "A question we often hear: what's the common thread across all three? "
  "Nobody worked harder. They made the data visible early, and they asked for it in the right shape.",
  "visual": {"kind": "multi", "scenes": [
     cards("Three Synthetic Scenarios", [
       ("A healthcare estate", "9,800 rows, no types → a funded targeted survey", "A healthcare estate", "blue"),
       ("A retailer", "140 stores in 8 weeks; 131 replies in two weeks", "A retailer moves", "green"),
       ("A university", "One new column: responsible party", "a university splitting work", "amber")],
       end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("What's the common thread?", "", "A question we often hear", "amber"),
       ("Visible early, asked in the right shape", "", "Nobody worked harder", "green")],
       cols=1, start="A question we often hear")]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Three ideas to take away. Same questions, same order, every contract. Shared keys and visible validation. "
  "And go live with known exceptions only. The voice in this video is synthetic, and every layout and example is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Same questions, same order, every contract", "at": "Same questions, same order"},
     {"t": "Shared keys and visible validation", "at": "Shared keys and visible validation"},
     {"t": "Go live with known exceptions only", "at": "go live with known exceptions only"}]}},
 end_sec(EP, NEXT, "with every synthetic layout and the toolkit checklist"),
]
