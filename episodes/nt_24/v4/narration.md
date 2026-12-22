# Contract Mobilisation and Data Gathering for CAFM and EAM: The First 90 Days: narration

Presenter: Ada (AI-generated presenter). Challenger: placeholder `[CHALLENGER]` voice. Read at about 150 words a minute.
Pronunciation: CAFM = "CAF-M"; SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SQL SERVER = "sequel server"; PPM = "P P M"; BIRT = "birt".
Speakable numbers only; the same words appear in scenecues.md. Parts follow the old SSML split (about 2 minutes each).

## Part 1 (0:00.0 start, about 318 words, 127 s)

### 0. Hook

**ADA:** On the last day of the old contract, at midnight, the outgoing provider's portal closes. Every certificate you didn't download is now a phone call, a favour, or a gap. And the asset register you inherit? In SFG20's twenty twenty-six survey, only fifteen percent of facilities teams said theirs was fully accurate. Today, a ninety-day plan that assumes yours is one of the other eighty-five.

### 0B. What you'll get

**ADA:** I'm Ada, an AI-generated presenter. Everything here is generic and synthetic: no real contract, client or date. Here's the route. Three patterns that hurt a contract for years. Four phases with four gates. The data request that gets you usable files. Profiling every file before it touches the live system. The minimum you need on day thirty. Verifying on site. And a full synthetic mobilisation, with its numbers.

### 1. Three patterns that hurt for years

**ADA:** Mobilisation is the stretch between contract award and the service running steadily. Industry guidance puts it anywhere from thirty days to three months, and it's the stretch where the outgoing team is leaving, the new team is arriving, and nobody yet owns the data. And most of the pain in a maintenance contract can be traced back to it. Three patterns repeat. The register is loaded exactly as received, never compared with the buildings, so for three years engineers visit assets that were removed and miss ones that were installed. Planned maintenance is switched on before anyone trusts the data, so the first week brings hundreds of tasks for the wrong assets, and the engineers stop believing the system. And statutory compliance is assumed rather than evidenced, with the certificates for the first quarter's inspections sitting in a box, an inbox, or behind that portal. None of these is a software problem. They're all mobilisation discipline. Who asks for which data, by when? How is it checked? And who signs it off before it's used? The rest of this episode is those four questions, answered.

## Part 2 (2:07.2 start, about 237 words, 95 s)

### 2. Four phases, four gates

**ADA:** Count days from contract award as day zero. We'll show service starting on day thirty, which is common but not universal, so move every number to fit your own contract. Phase zero, the first week, is set-up. It ends at gate A, when the data requests are out and the data terms are signed. Phase one runs to day thirty: gather and baseline, ending at gate B, ready for service. Phase two runs to day sixty: verify and correct, ending at gate C, when the baseline register is signed. Phase three runs to day ninety: stabilise and hand over, ending at gate D, when mobilisation formally closes. And here's the idea that matters most. On day thirty you need enough in the system to take calls, raise reactive work with the right priorities, track every statutory inspection that falls due, and record what engineers do. You don't need the perfect asset hierarchy. Trying to load everything perfectly before service starts is the most common reason mobilisations slip.

**[CHALLENGER]:** Why not just move the start date until the data is right?

**ADA:** Because it almost never moves. Service commencement is written into the contract, tied to the outgoing provider's exit, to staff transfers and to the client's own plans. What you control is what you load by that date, and how well you've checked it. A smaller, trusted system on day thirty beats a complete, untrusted one on day forty.

## Part 3 (3:42.0 start, about 389 words, 156 s)

### 3. Set-up and the data request

**ADA:** Phase zero starts with people. By day three, name the roles in writing: a mobilisation lead who owns the plan, the gates and the risk log; the client's contract manager; leads for data, systems, compliance and operations; and a named contact at the outgoing provider. Then hold a short weekly board from week one to week thirteen, with a one-page status: gates, top risks, data received against requested, and decisions needed. Before any file moves, settle the data terms, because asset data usually carries some personal data: occupants in room schedules, contact names, engineers on history records. In the UK, the Information Commissioner's Office lists what a controller and processor contract must cover. This isn't legal advice, so involve the data protection officers on both sides, and ask only for the data each purpose needs. One habit saves a week. Request accounts, remote access, building passes and system roles on day one, because they often take longer than the whole of phase zero. Then the data request itself. One request per data area, each with an owner on the receiving side, a format, a due date and a definition of complete. Ask for "the asset register", and you'll get whatever is easiest to export, usually a report designed for something else, with columns nobody can explain. Ask for one row per maintainable asset, with eighteen named columns, in your template, by day ten, including last service date and evidence reference for every statutory item, and you'll get something you can use. The full list has fourteen areas, from locations and assets through statutory registers, open work, people, suppliers, spares, documents and existing interfaces. It's in the article. On screen, the one to chase hardest: the statutory register, because it's the only one with a legal deadline inside your first ninety days. People data has its own clock. Under the UK's TUPE rules, the outgoing employer must give the incoming one employee liability information at least twenty-eight days before the transfer. That's personal data, and it belongs with HR, not in mobilisation spreadsheets. What the system needs from it is narrower: which transferring engineers hold which competences, such as gas, electrical, refrigerant handling and work at height, with expiry dates. Load those as skills, so on day thirty the system only offers statutory work to people qualified to do it.

## Part 4 (6:17.6 start, about 239 words, 96 s)

### 4. Profile before you load

**ADA:** Never load a file because it arrived. Load it into staging first: a set of tables in any database you have, holding the data exactly as received, with the file name and the load time. Then ask the same five questions of every file, and keep the answers, version by version, because they become the data quality history you hand over on day ninety. How many rows, and how complete is each mandatory column? How many duplicate references? How many orphans, meaning assets pointing at locations that don't exist? How many values outside the agreed lists, like asset classes? And how many statutory inspections fall due in the next ninety days without last-done evidence? That last one is the question that keeps a mobilisation lead awake, so run it first. Simple read-only queries answer each one, on D B two, Oracle or sequel server. Then agree a gate before anything reaches the live system. For example: mandatory columns at least ninety-five percent complete, no unexplained duplicates, orphans under two percent and each one listed, out-of-list values mapped, and every statutory item due in ninety days backed by evidence. Set your own numbers, but the statutory line is the one you never relax.

**[CHALLENGER]:** And if the outgoing provider sends the register late?

**ADA:** Then you load less, not less checked. Go live with the statutory items and the buildings, and bring the rest in through the same gate in phase two.

## Part 5 (7:53.2 start, about 315 words, 126 s)

### 5. Gate B and the open work handover

**ADA:** Open work orders are the trickiest file, because they keep changing until the last minute. Rehearse the load on day twenty-eight with a test extract. Load the real one after the outgoing provider stops raising work on their last day. Then reconcile by count and by reference: every open job is loaded, closed by agreement, or listed as an exception, and the reconciliation goes to the client on day thirty-one. Gate B itself is a short meeting a few days before service starts, with a yes or no based on evidence. Can the helpdesk log a call against every building, with the right priorities and clocks? Is every statutory item due in the first ninety days in the system, with evidence? Can every engineer and subcontractor receive work? If any answer is no, the gate names the workaround, its owner and its end date, and the workaround goes into the risk log, so it doesn't quietly become the way things are done.

### 6. Verify on site, then widen the plan

**ADA:** Phase two checks the register against reality. The received register describes what someone believed was there. A survey checks what is. Plan surveys building by building, highest risk first: critical plant and statutory items before low-risk offices. Give surveyors a pre-filled sheet from the register, so they confirm, correct or add, rather than starting from a blank page. Surveys produce a delta file that goes through the same staging, profiling and gate as every other file. In our synthetic contract, eighty-one percent of assets were confirmed, eleven percent corrected, three percent were missing, and five percent were found on site but not in the register. From day forty-five, widen planned maintenance from the statutory minimum to the full schedule, but only for buildings whose survey is complete. And stagger the start weeks. Load every PPM to start on the same Monday, and one week holds six hundred tasks while the next holds forty.

## Part 6 (9:59.2 start, about 238 words, 95 s)

### 7. A synthetic mobilisation, end to end

**ADA:** Let's run the whole thing once. An invented provider is mobilising an invented portfolio of thirty-eight buildings, with service starting on day thirty. The register arrives on day nine with nine thousand six hundred and twenty rows. First profile: eighty-seven percent complete, a hundred and seventy-four duplicates, five hundred and twelve orphans, and nine hundred and sixty-eight statutory items due in ninety days, forty-seven of them with no evidence. Those forty-seven go straight to the board as the top risk. The client's compliance team finds certificates for thirty-one. The other sixteen are inspected early, as a precaution. Meanwhile the register goes back twice with the profile attached, and the duplicates and orphans are fixed at source, not patched in staging. Version three of the register passes the gate on day twenty-three at ninety-six percent complete. Service starts on day thirty with the minimum configuration. Surveys run through phase two, highest risk first, and the baseline register is signed on day fifty-eight, two days ahead of gate C. By day ninety: every statutory inspection done on time, more than nine in ten calls logged against a real asset or location rather than a general entry, and the first monthly report produced from the system without manual rework. Gate D closes mobilisation formally, with the client's signature, and the steady-state team receives the risk log, the data quality history, the baseline register and the list of manual workarounds still open.

## Part 7 (11:34.4 start, about 111 words, 44 s)

### 8. Close

**ADA:** If the ninety days had a cheat sheet, it would say four things. Plan ninety days as four phases with four gates. Statutory evidence first, before any other data. Profile every file in staging, and never relax the statutory line. And go live with the minimum, then verify on site before you widen the plan. The article on the Sky Tecks website has the full data request list, the profiling queries and a week-by-week plan. Next, what happens after day one: how to design hypercare after a CAFM or EAM Go-Live, before you need it.

**ADA:** Thanks for watching. The presenter and voice are AI-generated. Adjust every number to your own contract.


**Total:** 1847 spoken words, about 12:18.8 of speech, 12:43.6 with chapter wipes and the 20 s end card (cap 15:00).
