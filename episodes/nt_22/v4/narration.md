# SFG20 in CAFM and EAM Systems: Five Bids, One Standard, Forty Percent Apart: narration

Presenter: Ada (AI-generated presenter). Challenger: placeholder `[CHALLENGER]` voice. Read at about 150 words a minute.
Pronunciation: CAFM = "CAF-M"; SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SQL SERVER = "sequel server"; PPM = "P P M"; BIRT = "birt".
Speakable numbers only; the same words appear in scenecues.md. Parts follow the old SSML split (about 2 minutes each).

## Part 1 (0:00.0 start, about 139 words, 56 s)

### 0. Hook

**ADA:** Five contractors bid for the same building. Every bid said "maintained to SFG20". The prices were forty percent apart. None of them was lying. Today, what the UK's most widely used maintenance standard actually specifies, and how to put it into MRI Evolution or Maximo Application Suite without the usual mistakes.

### 0B. What you'll get

**ADA:** I'm Ada, an AI-generated presenter. We're independent of SFG20 and of MRI Software, and SFG20 is licensed content, so we'll describe it from public material and show none of its schedules. Seven stops. What SFG20 is and isn't. The four colours that turn budget cuts into risk decisions. Why the five bids differed. The publisher's platform and its update stream. How the content gets into MRI Evolution and Maximo Application Suite. How to govern it once it's live. And how reporting by colour connects to the golden thread.

## Part 2 (0:55.6 start, about 242 words, 97 s)

### 1. A specification, not a system

**ADA:** Every planned maintenance programme answers three questions. Which assets? What work? How often? The asset register answers the first. The other two are where the arguments start, because without a shared reference, every contractor and every in-house team writes its own answers, tenders can't be compared, and audits become debates about what good looks like. SFG20 is a library of maintenance schedules. Each one covers a type of asset or system and sets out the tasks, the frequencies and the typical timings. It isn't a CAFM system. It says what work is needed. Your system plans it, issues it, and records the evidence that it happened. The standard specifies. The system proves. It's also not the law. Some of its tasks exist because the law requires them, and those carry the red rating, but the standard itself is a reference that a contract or a policy adopts. That's why the words "to SFG20" mean nothing on their own until somebody says which schedules, which version and which colours. According to the publisher, SFG20 was created in nineteen ninety by BESA, the Building Engineering Services Association, which is still its parent organisation. Its own pages quote the size in different ways, from over fifteen hundred schedules on one page to over two thousand on another, so quote the figure that matches your own licence, with the date you checked it. And it says the library gets more than seven hundred updates a year.

## Part 3 (2:32.4 start, about 232 words, 93 s)

### 2. Four colours of criticality

**ADA:** The idea that makes SFG20 more than a checklist is criticality. The publisher's FAQ describes four ratings. Red is statutory or legal. Pink is mandatory and business critical, for your sector or your own organisation. Amber is optimal: function critical and good practice. Green is discretionary, non-critical work. That turns a budget conversation into a risk conversation. Instead of asking how much maintenance you can afford to stop, you ask which risks you're willing to carry, and you write the answer down. In a synthetic estate with twelve thousand four hundred planned hours a year, the finance team asked for a cut. The maintenance manager reduced only green work, saving about fifteen hundred and fifty hours, roughly twelve and a half percent. Red, pink and amber were untouched, and the decision was recorded. The alternative is a flat cut across everything, where nobody knows which legal test quietly slipped. A word on red. Whether a duty applies depends on the building, its use and the people exposed, so a competent person confirms it. Some intervals come from a written scheme of examination rather than a fixed frequency. And statutory work needs evidence: who, when and what result. In the system, that means compulsory steps, compulsory documents and retained history, with statutory work as its own stream, its own escalation, and no deferral without a documented decision by someone entitled to make it.

## Part 4 (4:05.2 start, about 255 words, 102 s)

### 3. The five bids

**ADA:** Back to the opening. "Maintain to SFG20" is a start, not a scope. Here's what was inside the five bids. Two bidders priced statutory and mandatory work only, red and pink. Two added the optimal work, amber. One priced everything, green included. Same words on the cover, three different scopes inside, and the cheapest bid would have left a third of the building's planned work undone without breaking a single promise in its own text.

**[CHALLENGER]:** So which one was the compliant bid?

**ADA:** All five, by their own reading. The client reissued the tender with the tailored regime attached: the schedules for each building, the version, and which colours were in scope. It took the client's engineer about a week per building type, and it was the best week of the whole procurement. The spread fell below ten percent, and the comparison finally meant something. The lesson for the client was simple: if you don't define the scope, every bidder defines it for you, in whatever way wins. The reissued tender also changed what bidders sent back. Instead of one price, each returned the same table: one row per schedule and building, with the colour, the visits a year and the hours per visit. That let the client compare hours by colour, not just bottom lines. One bid had priced the red work at half the hours of the others. It wasn't cheaper. It had misread the scope, and the table showed it in a single review meeting, before award, rather than in the first audit.

## Part 5 (5:47.2 start, about 275 words, 110 s)

### 4. Facilities-iQ, updates and licences

**ADA:** You don't buy SFG20 as a book any more. You use it through the publisher's web platform, Facilities-iQ, where you browse the library, tailor regimes to a building, an asset or a level of risk, and receive each update as a notification you can compare with the old version and accept when you're ready. The publisher also offers an API, which is how CAFM systems connect. There's also a newer AI module, Mobiliser, that matches your asset register to schedules with confidence scores. Treat its output like any automated match: sample the high-confidence results, review the medium ones, and fix the asset record before you trust a low one. The vendor publishes impressive match rates. Check them on your own data, and always sample high-risk classes by hand, such as fire, gas, lifts and water hygiene, whatever the confidence score says. Licensing is by subscription, priced by organisation size and product level, with discounts for BESA members. Two practical points. SFG20's own MRI integration page says that integrating through its API needs the Facilities-iQ Professional subscription, so check the tier before you plan the interface. And decide in the contract who holds the licence, client or contractor, and what happens to content already loaded when the contract ends. Don't copy schedules into spreadsheets, tender packs or training material outside your licence terms. It's the most common licence breach, and it usually happens with good intentions.

**[CHALLENGER]:** Is it worth it for a small organisation?

**ADA:** Not automatically. A single site with simple plant and strong in-house engineers may do well with its own regime. A multi-site estate, or anyone tendering maintenance, usually gains from a shared standard.

## Part 6 (7:37.2 start, about 211 words, 84 s)

### 5. Into MRI Evolution and Maximo Application Suite

**ADA:** Whichever system you run, the mapping has two halves. SFG20's schedules land as reusable work templates, and your own schedules decide which assets get which template, and when. In MRI Evolution, that's instruction sets and P P Ms, and MRI's integration takes regimes from Facilities-iQ, with updates reviewed and approved before they're applied. In Maximo Application Suite, it's job plans and preventive maintenance records. We haven't found a public vendor connector for Maximo equivalent to MRI's, so teams typically integrate through the API or a partner. Confirm with the publisher and your integrator. Both systems handle schedules with tasks at several frequencies. MRI Evolution uses PPM families. Maximo uses a job plan sequence on the preventive maintenance record. The same rule applies in both: the longer-interval visit must contain the shorter-interval tasks, or the monthly evidence disappears when they coincide. And carry criticality across. Map the colour into a field you can report on. Apply it through the integration, never by hand. Test it by picking ten templates of each colour and checking the value that arrived. Forty checks take an afternoon, and they catch the mapping error before it reaches a compliance report. If one schedule mixes colours, decide whether to split the template or hold criticality at step level.

## Part 7 (9:01.6 start, about 210 words, 84 s)

### 6. Adopting and governing it

**ADA:** Where does the adoption effort really go? Not the licence. The asset register. In a synthetic register of six thousand assets, sixty percent matched with high confidence and needed only a sample check. A quarter needed review. The last eight hundred needed their asset records fixed first. About five working weeks in all, and most of it went on that poorly recorded fifth. Budget for it, and keep the clean register as a lasting benefit. It outlives the integration project, and it makes every later decision, from tenders to lifecycle planning, cheaper. Then govern the updates, because seven hundred changes a year is more than one a day. A synthetic food manufacturer applied every update automatically, and engineers were overloaded for weeks before anyone knew why. Name an owner per discipline. Assess the impact, approve, brief the supervisors, then apply. A frequency that changes from monthly to quarterly is good news for the budget, and an unpleasant surprise for an engineer who still has last month's paperwork. And keep a decision log. When an auditor asks why a frequency changed two years ago, it's the only reliable answer. And never type local changes straight into integrated templates. The next update may overwrite them. Keep local content separate from standard content.

## Part 8 (10:25.6 start, about 273 words, 109 s)

### 7. Reporting by colour, and the golden thread

**ADA:** Once criticality is in your system as a field, the monthly report changes shape. Report compliance by colour. Red on its own line, with a named owner, and never averaged with anything else. In a synthetic month, overall compliance was ninety-two percent, which tells a board very little. By colour, red was ninety-nine, pink ninety-six, amber ninety-one, and green seventy-eight. That green figure is a choice, made in budget meetings. The red one is a legal exposure. Red never gets averaged away. And there's a reason this matters more each year. For higher-risk residential buildings, the Building Safety Act's golden thread expects information about the building, including how it's maintained, to be kept accurate, accessible and usable. A red task that points at a real asset, with completed evidence attached and kept, is exactly the kind of record that thread is made of. SFG20 itself now positions its content around the golden thread. Our guide to an asset register you can prove shows how to build the records that thread depends on.

### 8. Close

**ADA:** Four things to take away. SFG20 is the specification, and your system is the proof. Report and budget by colour. Tender with the tailored regime attached, not just the name. And give every update an owner and a log entry. The article on the Sky Tecks website has the mapping tables, the tender checklist and the update routine. Next, the first ninety days of a new contract, when all of this has to be loaded, checked and trusted before day one.

**ADA:** Thanks for watching. The presenter and voice are AI-generated. Always validate with the publisher, your vendor and your own testing.


**Total:** 1837 spoken words, about 12:14.8 of speech, 12:39.6 with chapter wipes and the 20 s end card (cap 15:00).
