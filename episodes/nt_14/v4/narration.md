# Planned Preventive Maintenance in MRI Evolution: Calendar, Shiftable and the Late Legal Test: narration

Presenter: Ada (AI-generated presenter). Challenger: placeholder `[CHALLENGER]` voice. Read at about 150 words a minute.
Pronunciation: CAFM = "CAF-M"; SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SQL SERVER = "sequel server"; PPM = "P P M"; BIRT = "birt".
Speakable numbers only; the same words appear in scenecues.md. Parts follow the old SSML split (about 2 minutes each).

## Part 1 (0:00.0 start, about 125 words, 50 s)

### 0. Hook

**ADA:** An engineer did an annual safety test two months early, to fit a shutdown. Everyone was pleased. The system then booked the next one for the usual date, fourteen months later, and the test became legally late without anyone missing a visit. Today, how to build a planned maintenance programme in MRI Evolution that's complete, efficient, and defensible when someone audits the dates.

### 0B. What you'll get

**ADA:** I'm Ada, an AI-generated presenter. We're independent of MRI Software, and everything here comes from the public user guide and synthetic examples. Six stops. The records that make up a plan. How frequency is expressed. The class decision from the opening. Families, which turn four visits into one. How dormant records become done work. And a compliance number that survives an audit.

## Part 2 (0:50.0 start, about 244 words, 98 s)

### 1. The moving parts

**ADA:** Reactive work is loud. Planned work is quiet, and it's the work that's measured hardest. PPM compliance is often the first number on the monthly report, and that number is only as good as the records behind it. Follow a plan from left to right. First the thing being maintained, usually an asset. Then the content of the work, which comes from an instruction set. Then the contract, which brings the service weeks, the commercial terms and how many months ahead the plan is generated. Then the PPM itself, holding the interval, the start date and the team. The PPM spawns future occurrences, which MRI calls dormant records, and each of those eventually turns into a task on an engineer's device. One detail people miss. The target of a PPM can be bigger than one machine. It can be a whole building, a location or a level in the classification, which is exactly right for a fabric survey or a roof walk. And one asset often has several P P Ms, one for each interval of work. Which record should you fix first when a plan looks wrong? Start at the left. In SFG20's twenty twenty-six State of F M survey, thirty-eight percent of respondents didn't update their asset register or didn't know how often it was updated, and only thirteen percent updated it monthly. A plan built on a register like that is wrong from day one, however clever the PPM settings are.

## Part 3 (2:27.6 start, about 188 words, 75 s)

### 2. Frequency, said one way

**ADA:** MRI Evolution stores an interval as a pair: a number, and a unit. Every six months is six, monthly. The same interval could just as easily be typed as twenty-six, weekly. Please don't. Choose one way to write each interval, and use only that. Mixed conventions make families and reports harder than they need to be. Twenty-six weeks is a hundred and eighty-two days. Six months is about a hundred and eighty-three. Over a few years the two versions of the same task drift apart, and the visits that should coincide stop coinciding, so families break and reports count the same work twice. Not everything recurs at even spacing. Heating start-up and shut-down, gutter clearance before autumn. That's what seasonal P P Ms are for: set the number of occurrences a year, then add the dates. Two more settings help. Active months let you suspend occurrences in months you untick, and a default day fixes monthly work to, say, the first Tuesday. Check whether your release offers a daily frequency before you design daily rounds around it. Older set-ups used weekly P P Ms or scheduled tasks instead.

## Part 4 (3:42.8 start, about 346 words, 138 s)

### 3. Calendar or shiftable

**ADA:** Back to the opening. Each PPM belongs to a class, and the class answers one question: when a visit doesn't happen on its due date, where does the following visit land? Calendar keeps the original rhythm: the next visit stays where it was always going to be. Shiftable resets the rhythm from the day the work was actually finished. MRI's guide illustrates it with a visit due on the fifteenth and finished on the thirteenth: on a shiftable plan, the following one moves to the thirteenth. Now apply that to an annual test that must happen at least every twelve months. Done early in January on a calendar plan, the next one stays in March, fourteen months later. On a shiftable plan, it moves to January, and the interval holds.

**[CHALLENGER]:** So shiftable is always the right answer?

**ADA:** No. Decide per regime, and write down why. A cleaning round that must happen on Tuesdays wants calendar. A pressure system examination with a legal maximum interval wants shiftable. Calendar protects the calendar, which suits fixed contract visits and site access windows. Shiftable protects the interval, which suits tests with a legal or manufacturer maximum. Whatever you choose, test it: complete one PPM early, complete one late, and look at the next dates in the planner before you trust the design across the estate. The guide also lists a calendar class with P A T in its name. Its name suggests portable appliance testing, but confirm what it does on your release before relying on it. Sometimes the regulation itself settles the choice. For landlord gas safety checks in Great Britain, the amended rules since twenty eighteen let a check done up to two months early keep its original anniversary date, a bit like an M O T. For that regime, a calendar plan with a two-month early window is exactly right. A shiftable plan would pull the date earlier every time an engineer is early, and over six years of two-month-early visits, that's a whole extra visit. So read each regime's own rules before you pick the class.

## Part 5 (6:01.2 start, about 263 words, 105 s)

### 4. Families: one visit instead of four

**ADA:** Picture a synthetic chiller with four regimes on it: monthly, quarterly, six-monthly and annual. Schedule each regime separately and, in the month they all fall due, one engineer gets four tasks for one machine, and makes four trips to the same plant room. Twelve monthly, four quarterly, two six-monthly and one annual makes nineteen visits a year. Put them in a family and switch on task override, and when regimes coincide the longest one wins and carries the shorter ones inside it. The engineer goes once, with one task. Over the year, nineteen trips become twelve. The merge only happens when four things line up: the asset, the family code, the contract and the service week. If any one differs, there's no error message. You simply get separate tasks again. The service week is the one that usually breaks, because P P Ms created in different batches tend to start in different weeks. And the content has to follow. The big task must carry the small one's checks. The annual instruction set must include the monthly checks. If it doesn't, the monthly evidence disappears in exactly the months the visits coincide, and nobody notices until the readings have a gap every December. Shiftable families go one step further, and they're worth the extra set-up on plant with several regimes. Completing the controller PPM early or late shifts the whole family, so it stays aligned. At least one PPM must be the controller, or nothing shifts. And the guide advises against mixing shiftable calendar and shiftable family P P Ms on the same asset.

## Part 6 (7:46.4 start, about 279 words, 112 s)

### 5. From dormant to done

**ADA:** The plan exists before the work does. The contract setting decides how many months of future occurrences are generated. Generate years ahead, and you can see the five-yearly overhauls in a lifecycle view. Generate a few months, and changes take effect quickly. Both work. Many estates run twelve months, which shows the annual peaks without making every change a big rebuild. What doesn't work is changing a PPM and forgetting that the occurrences already generated still carry the old pattern. Write down when they're regenerated, and who does it. Then issuing. The moment a dormant record becomes real work matters more than it looks. Dormant records become issued tasks, automatically or by hand. Set lead times per regime, because work that needs a shutdown or a permit needs more notice. Avoid manual issuing as a routine. When a planner hand-picks which tasks go out each week, the compliance figure starts measuring the planner's choices, and nobody can explain afterwards why a statutory task was issued late. For systems with many child assets, use PPM actions. One task on the fire panel, with an action for each detector, gives one visit, one compliance result and evidence for every detector. Before complete and before sign off can block the task until every action has an answer. The engineer can't close the panel visit with three detectors untested, and the report shows exactly which three were left. On the device, record the real completion time, because shiftable P P Ms depend on it. And record a locked plant room as no access, never as complete. A task closed as complete that never happened is a hidden risk with your signature on it.

## Part 7 (9:38.0 start, about 293 words, 117 s)

### 6. A number you can defend

**ADA:** Every monthly pack leads with one figure. In a synthetic month, it said planned maintenance compliance was ninety-one percent, and the meeting moved on. Buried inside it were three statutory tasks past their date, and those three are probably all an inspector would ask about. So split the figure. Legal and statutory work gets its own line, and it's never blended with discretionary work, where a few percent slippage is a budget choice. Then add a second measure beside the headline: of the tasks marked complete, how many have every compulsory answer and document attached? That tells you whether complete actually means done.

**[CHALLENGER]:** What else hides inside a good headline?

**ADA:** Suspensions. Work that's suspended leaves the denominator. A synthetic housing provider suspended sixty-four boiler P P Ms for a refurbishment that slipped by a year. Those checks quietly dropped out of the compliance base, and the percentage went up. Nobody lied. The number was simply measuring less than everyone thought. Suspend, don't delete, record why, and review every suspension older than sixty days. Put the list of suspended P P Ms in the monthly pack, right under the headline, with the reason and the owner beside each one, so the meeting sees what the percentage leaves out. And if you're migrating, the most important field isn't in the PPM at all. It's the last completed date. Get it wrong, and every next date is wrong, and day one is a flood of overdue tasks. Reconcile next due dates between the old and new systems, asset by asset, before you switch. Then look at week one of the new planner, the way an auditor would on a first visit: if it holds far more work than any normal week, a date didn't come across.

## Part 8 (11:35.2 start, about 104 words, 42 s)

### 7. Close

**ADA:** Before you open the planner tomorrow, four checks. Choose calendar or shiftable per regime, and test an early and a late visit. Families need matching weeks and complete content. Record no access as no access. And report statutory work on its own line, with evidence and suspensions beside it. The article on the Sky Tecks website has the plan review checklist and the class decision table. Next, the standard many of these regimes come from: SFG20, and why five bids that all said SFG20 were forty percent apart.

**ADA:** Thanks for watching. The presenter and voice are AI-generated. Always check behaviour on your own release.


**Total:** 1842 spoken words, about 12:16.8 of speech, 12:41.0 with chapter wipes and the 20 s end card (cap 15:00).
