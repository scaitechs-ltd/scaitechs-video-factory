# Workflow Automation in MRI Evolution: Rules, Escalations and Notifications That People Still Read: narration

Presenter: Ada (AI-generated presenter). Challenger: placeholder `[CHALLENGER]` voice. Read at about 150 words a minute.
Pronunciation: CAFM = "CAF-M"; SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SQL SERVER = "sequel server"; PPM = "P P M"; BIRT = "birt".
Speakable numbers only; the same words appear in scenecues.md. Parts follow the old SSML split (about 2 minutes each).

## Part 1 (0:00.0 start, about 126 words, 50 s)

### 0. Hook

**ADA:** Five hundred and twenty workflow emails a week, to one contract manager. Sixty of them needed action. Guess which sixty got missed. Today, how to design automation in MRI Evolution so the helpdesk trusts it, and the people it notifies still read what it sends.

### 0B. What you'll get

**ADA:** I'm Ada, an AI-generated presenter. We're independent of MRI Software, and the editor screens differ by release, so we'll focus on design, which doesn't. Seven stops. Three things people mean by workflow. A five-part rule card you fill in before building anything. Assignment rules the helpdesk doesn't override. An escalation ladder that prevents failures instead of reporting them. An inbox diet. What happens at night, and in systems that are already live. And the register that lets someone else take over.

## Part 2 (0:50.4 start, about 243 words, 97 s)

### 1. Three things people call workflow

**ADA:** People use one word for three different things, and most confusion starts there. The first is the life of a record: a reactive job going from logged to closed, or a quote going from requested to approved. When those steps don't match how the site really works, people invent workarounds, and the system records a fiction. The second is the system acting by itself, with no person involved: picking an engineer, raising a priority, creating a follow-on job. The danger there is behaviour nobody remembers switching on. The third is telling people things. Its danger is volume. An alert that nobody reads is worse than no alert, because everyone believes someone else saw it. A synthetic example of the second danger. A rule raised every job in one block to emergency priority. It was built for a two-week shutdown three years earlier, and never switched off. The block's emergency figures looked terrible, and nobody knew why. A good design uses all three, sparingly, and every rule has an owner. The administrator builds and documents the rules. The process owner, usually the helpdesk or service manager, decides what they should do, and chairs a short monthly review of the measures. When those two roles are the same person, nobody challenges the rules, and the rules slowly start to serve the system instead of the service. Put both names on every rule, from day one, and review them every month in under half an hour.

## Part 3 (2:27.6 start, about 244 words, 98 s)

### 2. The rule card

**ADA:** Whatever your editor looks like, almost every rule has five parts. Write them on a card before anyone opens the editor. A trigger: when does it wake up? A condition: does it apply to this record? An action: what happens? A recipient: who or what is affected? And an exit: does it run once, repeat, or stop? Here's a synthetic clause. Water leaks must be accepted within twenty minutes, and the duty manager is told if nobody is on site within an hour. As a rule card: trigger at twenty minutes after logging. Condition: problem code water leak, and status not accepted. Action: send the job to the on-call plumber's phone. Exit: once. A second card handles the hour: trigger at sixty minutes, condition not on site, action a text message to the duty manager, exit once. Two small cards, each testable on its own. Written down, three questions jump out. Where does the system find tonight's on-call plumber? What if the job is downgraded at minute nineteen? And what if it's logged at ten to midnight, when the duty manager's email goes to an empty office? Each one needs an answer before anyone builds anything. Usually the answer is a data fix, like a rota the system can read, rather than a cleverer rule.

**[CHALLENGER]:** Isn't writing cards slower than just building the rule?

**ADA:** By about ten minutes. And it saves the week you'd spend explaining why the rule woke up the wrong person.

## Part 4 (4:05.2 start, about 232 words, 93 s)

### 3. Assignment that sticks

**ADA:** The rule people notice most is automatic assignment. Done well, the helpdesk barely touches it. Build it as a chain of lookups. The problem code tells you the trade. The location tells you which team covers it. The clock and the calendar tell you whether that's the day team or the on-call rota. If the chain finds nobody, the job goes to the approved supplier for that trade and area. Beside the chain, keep a manual lane: the helpdesk can always reassign, but must pick a reason. And the chain ends at a team, a rota or a role, never at a named engineer, because named engineers take holidays and their jobs sit unseen until they're back. Then measure the override rate by trade, every month, because overrides are the helpdesk telling you the rule is wrong, politely. In a synthetic team, the helpdesk overrode almost two in three heating and ventilation assignments. The team had quietly split into refrigeration specialists and general heating engineers, but the rule still knew one trade. One problem code split, and overrides fell to eleven percent. A related trap: an assignment rule that fires again whenever the job is saved, and quietly undoes the helpdesk's manual reassignment. Make assignment run once, at logging, and never after an override. Then test it the way the helpdesk works: reassign, save twice, and check the engineer hasn't changed back.

## Part 5 (5:38.0 start, about 152 words, 61 s)

### 4. The escalation ladder

**ADA:** Most escalations are designed to report failures. The good ones prevent them. At half the target time with no engineer accepted, the team leader sees it on a screen. At three quarters, the duty supervisor gets a text message. Only at failure does the contract manager hear about it, ideally in one daily digest rather than one email per breach. The first two steps prevent failures. The third only reports one. In a synthetic month, the first rung alone recovered most jobs that would have breached, because a team leader seeing a job at half time can still move an engineer. And for quotes, keep the approval limits in one table. A reminder to the approver at forty-eight hours, an escalation at five working days, and the limits for every approver in one table, not in a separate rule per person. When an approver changes, you edit a row, not a rule.

## Part 6 (6:38.8 start, about 209 words, 84 s)

### 5. The inbox diet

**ADA:** Back to the inbox from the opening. Apply one test to every message: what does the reader do when it arrives? If the honest answer is nothing, it's information, and information belongs on a dashboard they can look at when they choose. In our synthetic week, three hundred and eighty of the five hundred and twenty emails were job logged and job completed notices. No action needed, so they moved to a dashboard. Eighty individual breach emails became one daily digest, sent at half past seven, before the morning call. About sixty remained, and every one of them needed action. The manager started reading them again. Write subject lines that say what, where, how late, and what to do, so the reader can act from the preview on a phone without opening anything. Send to roles, not names. And count notifications per recipient every month. When someone crosses the agreed limit, review the rules that feed them, before they set up an inbox filter and stop seeing everything.

**[CHALLENGER]:** How do we test new rules without spamming real people?

**ADA:** Never test on real people. Point every test recipient at a test mailbox. Forty test escalation emails to a client's head of estates is a story that gets told for years.

## Part 7 (8:02.4 start, about 430 words, 172 s)

### 6. Nights, mobiles and live systems

**ADA:** Daytime rules get tested by the helpdesk every hour. Night-time rules get tested by a real leak at two in the morning, with nobody watching. Follow one synthetic job. The guard logs a leak at four minutes past two. The calendar knows it's out of hours, so the job goes to the first on-call engineer as an app task and a text message. Fifteen minutes pass with no acceptance, so it goes to the second on-call. At half past, the duty manager gets a phone call, not an email. And at seven, the helpdesk opens a list of everything that happened overnight, so nobody starts the day by discovering it from an angry occupier. In our example, the weak link wasn't the rule. It was the rota. The first on-call had changed jobs a month earlier, and the rota still listed them. A perfect rule pointing at stale data is worse than no rule, because everyone assumes the system has it covered. So give the rota an owner and a weekly check, exactly like a rule. The same applies to the mobile app. Many rules depend on engineers setting on site. If fewer than about nine in ten jobs carry that status, escalations fire on jobs that are actually progressing, and the helpdesk learns to ignore them. Fix adoption first, then add rules. Most of you inherit automation rather than design it. So list every active rule with its owner and the date it last fired. Rules silent for a year are candidates to retire. Look for conflicts: two rules setting the same field, an assignment that re-fires, an old escalation still live beside its replacement. And for alarms from a building management system, make sure the same alarm arriving twice can't create two jobs, and that failed messages land somewhere visible, with an owner. Then measure time to assign, override rate, escalation rate and quote approval time. Change one thing, wait two to four weeks, and measure again, so you know which change made the difference. Add two dates to every test set: the Sundays when the clocks change. In spring, the hour after one in the morning doesn't exist. In autumn, it happens twice. A synthetic escalation timed for half past one fired twice on the last Sunday in October, and not at all on the last Sunday in March, so a night shift went without its reminder. Wherever your release allows it, time rules from the working calendar and elapsed minutes, not from a fixed clock time, and keep both Sundays in the test set for good.

## Part 8 (10:54.4 start, about 218 words, 87 s)

### 7. A register you can hand over

**ADA:** One last piece, and it's the one that survives staff changes. Keep a rule register outside the system. One row per rule: its ID, the five-part card, the owner, who built it, the test case, the date it last fired and the date it was last reviewed. Then draw the target process on one page and label every automated step with its rule ID. When someone asks why a job was reassigned at midnight, the answer is on the drawing. Not in somebody's memory. A new administrator with the register, the drawing and a test mailbox can take over in a week. Without them, it takes a quarter, and the first month is spent switching rules off to see what breaks.

### 8. Close

**ADA:** Four rules for whoever writes the rules. Write the rule card before you build. Assign to teams and rotas, and measure overrides. Escalate before failure, and report failure once a day. And put every notification through the so-what test. The article on the Sky Tecks website has the rule register template, the escalation ladder and the monthly measures. Next, the library behind every planned and reactive task: instruction sets, and the one typo that can reach four hundred P P Ms.

**ADA:** Thanks for watching. The presenter and voice are AI-generated. Always check behaviour on your own release.


**Total:** 1854 spoken words, about 12:21.6 of speech, 12:46.4 with chapter wipes and the 20 s end card (cap 15:00).
