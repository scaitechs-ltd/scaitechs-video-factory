# Instruction Sets in MRI Evolution: One Typo, Four Hundred PPMs: narration

Presenter: Ada (AI-generated presenter). Challenger: placeholder `[CHALLENGER]` voice. Read at about 150 words a minute.
Pronunciation: CAFM = "CAF-M"; SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SQL SERVER = "sequel server"; PPM = "P P M"; BIRT = "birt".
Speakable numbers only; the same words appear in scenecues.md. Parts follow the old SSML split (about 2 minutes each).

## Part 1 (0:00.0 start, about 134 words, 54 s)

### 0. Hook

**ADA:** One field on one instruction set said two staff instead of one. Four hundred and twenty planned maintenance records inherited it. The resource plan now held two and a half thousand hours a year that nobody would ever work. Today, the library behind every planned and reactive task in MRI Evolution, and how to stop one record misleading the whole estate.

### 0B. What you'll get

**ADA:** I'm Ada, an AI-generated presenter. We're independent of MRI Software, and we'll work from the public user guide and synthetic examples. Seven stops. Why one record reaches hundreds. Steps that prove what was found, not just that a box was ticked. How much to make compulsory. Where estimates should come from. The requirements that block completion. The set nobody could select. And how to design and govern the library, including licensed SFG20 content.

## Part 2 (0:53.6 start, about 258 words, 103 s)

### 1. The fan-out

**ADA:** Planned maintenance has two halves that people blur together. The P P M is the schedule: which asset, how often, starting when. The instruction set is the content: the steps the engineer follows, the readings they record, the time and people the job should take. The schedule borrows the content. So a single instruction set can feed hundreds of P P Ms across every site on the contract. When the set is right, every one of them inherits good data. When it's wrong, the error repeats across the estate, and no single engineer or planner can see it, because each of them only ever looks at one task. Here's the arithmetic from the opening. Four hundred and twenty quarterly P P Ms make one thousand six hundred and eighty tasks a year. Each takes about an hour and a half. Add a phantom second person to each of those tasks, and you've planned two thousand five hundred and twenty hours of work for someone who isn't there. That's more than one and a half full-time engineers who don't exist, sitting in every resource plan and every cost forecast. The contract looked under-resourced on paper for two years, and the real question, whether the team was the right size, never got an honest answer. And because the library is shared, the mistake hides in plain sight. It surfaces only when somebody runs a question across the whole estate, like total planned hours by trade. Looked at one task at a time, two people for ninety minutes seems entirely reasonable.

## Part 3 (2:36.8 start, about 262 words, 105 s)

### 2. Steps that prove something

**ADA:** An instruction set holds two kinds of content. A block of written instructions, which an engineer reads but a report can't count. And a list of steps, each asking for an answer the system stores. If you want evidence, it has to be a step. Every step declares what kind of answer it wants: pass or fail, yes or no, a number, a temperature. Now compare two versions of the same check. One asks "chilled water checked?", and all it can ever prove is that a box was ticked. The other asks for the flow temperature and sets an acceptable band of six to eight degrees. That one records what the engineer actually measured, and flags it when it's outside the band. Steps can also branch. Give the belt check two children that only appear when it fails: what's wrong with it, and was it replaced on the spot? When the belt is fine, the engineer moves straight on. When it isn't, you capture the detail you'll need later. Engineers on a forty-task round will thank you. And the defect detail is already structured when someone later asks how many belts failed on that model this year. A trap that catches almost everyone. A step can carry its own period and frequency, which looks like a way to show the annual checks only once a year. The user guide treats those fields as information only, so the annual step still turns up on every monthly visit. Different work at different frequencies needs separate sets, or PPM families, and that's the next episode.

## Part 4 (4:21.6 start, about 165 words, 66 s)

### 3. How much is compulsory?

**ADA:** The most powerful control on an instruction set is the compulsory step. It must be answered before the task can be completed on the mobile app, MRI Evo GO, or signed off to history.

**[CHALLENGER]:** Then why not make every step compulsory? Nothing gets skipped.

**ADA:** Then everything gets faked. Make everything compulsory and engineers type the first value that lets them close. In a synthetic comparison of two libraries, the one with fifteen percent of steps compulsory had about three percent of answers that looked like defaults. The one with ninety percent compulsory had over forty percent. So make compulsory only what proves safety, what statutory evidence requires, and the key measurements. Nothing else. Then run one monthly report: planned sets with no compulsory steps at all. That's where tasks close with nothing recorded. And a second report: compulsory steps whose answers never vary. A reading that's been exactly seven point zero for two hundred visits in a row isn't a stable chiller. It's a habit.

## Part 5 (5:27.6 start, about 203 words, 81 s)

### 4. Estimates from actuals

**ADA:** Estimates look harmless: staff, time and costs. But they flow into every PPM that uses the set, which is exactly how our two-person typo happened. It came from the original tender, where two people were priced for a job one person does. So estimates come from recorded actual times, reviewed once a year. Compare each set's estimate with the median actual time on completed tasks, and flag anything more than a quarter out, either way. Keep travel out of sets used across very different sites, because a city tower and a rural depot don't share a journey time. And if a PPM multiplies the estimate by asset quantity, make sure the estimate on the set really is per unit, or ten detectors become ten times ten.

**[CHALLENGER]:** And if I fix the set next month, do all the P P Ms follow?

**ADA:** Don't assume. Change one test set and watch what happens on your release, because some fields flow through and others don't, and work that's already been issued normally keeps the old content. So time content changes for the gap between cycles. Otherwise half of a quarterly round runs the old steps and half the new, and the compliance report mixes the two.

## Part 6 (6:48.8 start, about 294 words, 118 s)

### 5. Requirements that block completion

**ADA:** Beyond the steps, an instruction set carries what the job needs before anyone starts, and what it must leave behind when it's done. Skills, so only qualified people are offered the task. Stock, so the parts are reserved. Permits, for the dangerous work. Regulations, linked once on the set instead of typed on every task, so a compliance report can ask which open tasks carry a given rule. And compulsory documents. That last one changes behaviour overnight. If a statutory test produces a certificate, make the certificate compulsory. The task can't reach complete or history without it. What used to be a month-end chase for missing paperwork becomes a control at the moment the work is done, while the engineer is still on site and still has the certificate in hand. One warning about regulations. Keep the list short, current and owned by one person, with a review date on every entry. Otherwise it grows into a second library that nobody trusts, and the compliance report built on it inherits the doubt.

### 6. The set nobody could select

**ADA:** Now the support call everyone has seen. A logistics company built a clean set of loading bay instruction sets for a new contract. On day one, none of them could be selected. Instruction sets must be assigned to the contract before they can be used. For PPM actions they must also be active, and have a compatible use for value. Three conditions, every time. Contract assignment goes on the release checklist. The team then built a small report: active sets with no contract. The first run found thirty-seven. It now runs before every mobilisation, and the count on Go-Live day is zero. Fifteen minutes of checking replaced a first morning of support calls, workarounds and engineers picking whatever set they could find.

## Part 7 (8:46.4 start, about 438 words, 175 s)

### 7. Designing and governing the library

**ADA:** Look at any library that's five years old and you can read its history: a copy made for a rushed contract, a bulk load from somebody's spreadsheet, a set cloned for one site and never merged back. So decide the grain on purpose. A handful of generic sets is easy to look after, but too vague to prove anything. A set for every manufacturer's model multiplies into thousands. A set for every site starts identical and then diverges, so a correction made on one site never reaches the others. The grain that works for most estates is one set per asset type and frequency, plus a variant only where the work really differs. Keep planned and reactive sets apart with the use for field. On the reactive side, the description becomes the problem code the call handler picks. A drop-down with six hundred technical descriptions isn't triage. Write reactive descriptions for someone choosing under pressure, with an occupier on the phone, and keep the list short enough to scan. Thirty clear choices beat six hundred precise ones, because a precise choice nobody can find gets replaced by "other". Governance is four habits. Mark shared sets as master instructions, so only the library owner can edit them. Bump the version and its date on every change. Keep codes permanent: a retired code is never recycled for different work. And keep a one-line-per-change log outside the system, with the code, both versions, the date, the reason and who approved it. That log is what you hand an auditor who asks when a step changed, and why. A naming convention makes the next clean-up cheap. Build every code from the same parts in the same order: discipline, asset type, frequency, then a variant letter only if the work truly differs. Sort the library by code, and duplicates sit next to each other. In a synthetic library of nineteen hundred sets, the first sort found three hundred and twelve near-identical pairs, mostly site clones with one changed step. Merging them took a month, and every merged set took its P P Ms with it, so check each one in the planner afterwards. With an SFG20 licence and the integration switched on, the standard's content arrives as governed sets. Leave those to the integration, and put your own additions in separate sets, or the next update will quietly overwrite them. Carry its four criticality colours into a field you can report on: red for statutory, pink for mandatory, amber for optimal, green for discretionary. Without a licence, the rule is simple: don't copy the standard. Write your own regime, or buy the licence.

## Part 8 (11:41.6 start, about 97 words, 39 s)

### 8. Close

**ADA:** So, the whole library in four lines. One set reaches hundreds of records, so check it like it does. Steps should prove what was found, with ranges. Compulsory only for safety, statutory evidence and key values. And estimates come from actuals, reviewed every year. The article on the Sky Tecks website has the library checklist and the monthly reports. Next, the schedule that uses this library: P P Ms, frequencies, and why calendar or shiftable can make a legal test late.

**ADA:** Thanks for watching. The presenter and voice are AI-generated. Always check behaviour on your own release.


**Total:** 1851 spoken words, about 12:20.4 of speech, 12:45.2 with chapter wipes and the 20 s end card (cap 15:00).
