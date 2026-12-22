# Workflow Design in MRI Concept Estates: Quotes, Authorisations, Suppliers and the Clock: narration

Presenter: Ada (AI-generated presenter). Challenger: placeholder `[CHALLENGER]` voice. Read at about 150 words a minute.
Pronunciation: CAFM = "CAF-M"; SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SQL SERVER = "sequel server"; PPM = "P P M"; BIRT = "birt".
Speakable numbers only; the same words appear in scenecues.md. Parts follow the old SSML split (about 2 minutes each).

## Part 1 (0:00.0 start, about 298 words, 119 s)

### 0. Hook

**ADA:** On one synthetic logistics park, jobs waited three days for authorisation and one and a half days for the repair. The approval took twice as long as the work. Today, how to design the control layer of a facilities helpdesk, and how to measure it even when you can't see inside the product.

### 0B. What you'll get

**ADA:** I'm Ada, an AI-generated presenter. And one note before we start: we're independent of MRI Software, and nothing here is vendor material. Six stops. Which product you're really on. Why every authorisation is a cost. A worked example that cut approval requests by three quarters. Permits and the defects that leak out of planned visits. Suppliers and the honest clock. And how to measure all of it from the outside, with a small extract and a couple of queries.

### 1. Which Concept are you on?

**ADA:** We'll get to the three changes that cut those approvals by three quarters. First, one question that settles half the arguments in a design workshop. Many facilities teams still call their system Concept. The product family came from FSI, a UK facilities software company. MRI Software acquired FSI in August twenty twenty-one, and in June twenty twenty-two Concept Evolution became MRI Evolution. So if your team says Concept, you're on an older release of the same product line, or on the renamed product with an old habit. That matters for one reason. Screens and options differ by release. Public material describes the capabilities: a helpdesk, business rules, a service level matrix with escalations, task authorisation, permits, portals and mobile apps, all configured without programming. There's a public user guide for many screens, but we found no published table structure. So this episode is about design, which carries across releases, and about measuring behaviour from the outside. One practical step before anything else: ask your account team which release you're on. And ask for its release notes.

## Part 2 (1:59.2 start, about 264 words, 106 s)

### 2. Every authorisation is a cost

**ADA:** Here's the idea most quote and authorisation designs miss. Authorisation isn't free. It adds waiting time to every job it touches, and it uses the attention of the people you most need for something else. So keep it for three things: spend, safety and compliance. A synthetic office portfolio shows the shape. Below one thousand five hundred pounds, no authorisation, but a sample is checked every month. Above one thousand five hundred, a quote, authorised by the site manager. Above seven thousand five hundred, the regional manager too. Every rung has a deputy, and every threshold sits in one table, so changing a limit is a data change, not a redesign. And the deputy isn't decoration. Check every August and every December that each deputy is a real, present person, because that's when authorisations quietly stop. Compare that with the first draft we usually see: a separate workflow per site, authorisation on every job above five hundred, eight emails per job, and the helpdesk phoning suppliers to update statuses on their behalf.

**[CHALLENGER]:** Why not authorise everything over a few hundred pounds? It's only a click.

**ADA:** It's a click that waits, on average, three days. And the approver who clicks two hundred times a week stops reading what they approve. There's a contract side too. Does waiting for a client's authorisation pause the service level clock? Some contracts say yes for quotes and no for everything else. Agree the pause reasons, and how each one is evidenced, before the first monthly report, not after the first dispute. Then configure exactly that, and nothing more generous.

## Part 3 (3:44.8 start, about 320 words, 128 s)

### 3. Worked example: the logistics park

**ADA:** Now the logistics park from the opening. Every reactive job above two hundred and fifty pounds went to the park manager for authorisation. About twelve hundred jobs a year. Most of them were dock doors, lighting and small plumbing, and the park manager was rarely on site. The status history showed where the time went. Three point one days, on average, waiting for authorisation. One point four days for the repair itself. Three changes fixed it. The threshold rose from two hundred and fifty to one thousand. The warehouse supervisor, who actually knew whether a dock door mattered today, became the first approver. And one in ten lower-value jobs went into a monthly verification sample, so spend below the threshold was still checked. Requests fell from about twelve hundred a year to about three hundred, a drop of three quarters. The authorisation wait fell to just over half a day. That's about six requests a week instead of twenty-three, and every one of them gets read. One trap. A verification sample only works if somebody owns it and records what they found. Without that, raising the threshold just means less control. In the synthetic example, the first month's sample found two jobs priced above the agreed rates. Both suppliers were told, and the third month's sample found none. That's the sample doing its job. One more control belongs here, because a threshold only governs the first number. Record the authorised quote on the job, and compare it with the invoice at completion. In the synthetic park, one quarter's check found eight percent of authorised jobs invoiced more than ten percent above their quote, and almost all came from two suppliers. Set a tolerance, for example ten percent or two hundred pounds, whichever is lower. Above it, the variation needs its own authorisation before the invoice is paid. Without that rule, you authorise one price and pay another.

## Part 4 (5:52.8 start, about 231 words, 92 s)

### 4. Permits and the defects that leak

**ADA:** Two more parts of the control layer. First, permits. Treat a permit as a gate, not as a document. For high-risk categories, such as hot works, confined spaces or work at height, the job shouldn't move to in progress without a valid permit reference. If your release can't enforce that directly, make the permit field mandatory for those categories, and run a daily exception report of jobs in progress with no permit. Keep the list of permit categories short and owned by the safety lead, so the gate protects the dangerous work and doesn't slow down every light bulb. Second, the leak from planned maintenance. An engineer on a planned visit finds a worn belt and writes it in the notes. That note never gets a priority or a service level, and nobody reads it until the belt snaps. Make the follow-on job a rule, not a habit: a failed check raises a linked reactive job, so it joins the queue and the clock. Three more rules for planned work. A missed visit gets its own status and a reason, never a quiet close. A statutory certificate is attached to both the task and the asset, so it can be found from either side. And a locked plant room is recorded as no access, not as complete, because a complete task that never happened is the worst record you can have.

## Part 5 (7:25.2 start, about 203 words, 81 s)

### 5. Suppliers on the clock

**ADA:** Most helpdesks in this world run on suppliers. And most response-time arguments come from one question nobody answered: who is allowed to set which status? Agree it with each supplier, in writing, as part of onboarding. They accept, attend and complete, on the portal or the mobile app, so the response clock is stamped by the person on site, not by a helpdesk agent who heard about it later. The helpdesk keeps pausing the clock and cancelling. Two parties should never set the same step. When they do, the record shows whichever update arrived last, and the dispute about a missed target becomes a dispute about whose click counts.

**[CHALLENGER]:** And if a supplier won't use the portal?

**ADA:** Then their clock isn't honest. It's worth saying so in the contract review. Report response times for portal users and phone updates separately. The gap usually ends the discussion. A simple monthly scorecard per supplier does the rest: accepted within target, attended within target, and completed at the first visit. In a synthetic example, the one supplier still updating by phone showed the lowest attendance figure, but nobody could tell whether that was slow engineers or slow phone calls. Six weeks on the portal answered it.

## Part 6 (8:46.4 start, about 286 words, 114 s)

### 6. Measure it from the outside

**ADA:** Now the question from the start. How do you measure a system when you can't see its tables?

**[CHALLENGER]:** If the schema isn't public, how can we measure anything?

**ADA:** You design your own extract and keep it stable: one row per job, one row per status change, one row per authorisation. Take it from the reports or exports your release provides, and load it into any database you have. Then one window function answers the first big question. For each status change, the next change tells you when it ended. Sum the hours by status, and you can see exactly where a job's life goes. On the logistics park, this one query produced the chart you saw earlier, and it took an afternoon to build. Nobody had to guess where the three days went, and nobody had to argue about it in the next contract meeting. Then read the patterns. Long time in assigned usually means suppliers aren't accepting. Long time awaiting authorisation means the threshold or the approver is wrong. Breaches clustered on Mondays point to the working calendar, not to the engineers. The authorisation table answers the second question. Group the time from request to decision by approver role and threshold level, and count the requests still open. A role with a long average and a long open list usually needs a lower first threshold, or a deputy. And because changes are easy to make, treat configuration like code. Log every change. Test it with the same small set of synthetic jobs every time. The workflow module can export to XML, so keep the before and after exports. And because the public listing says there's no API sandbox, plan interface tests in a non-production tenant.

## Part 7 (10:40.8 start, about 244 words, 98 s)

### 7. Carrying it into MRI Evolution

**ADA:** If you're moving from an older Concept release to MRI Evolution, or re-implementing after years of drift, most of what we built today travels as data, not as screens. Four things travel well. The threshold table, with its owners and deputies. The status rights matrix you agreed with each supplier. The list of pause reasons and how each one is evidenced. And the extract design, so your time-in-status history continues across the move instead of starting again from zero. What shouldn't travel are the habits. A rule that existed because of an old limitation, such as a manual status update because the old portal couldn't do it, should die in the move. Start from the tables, rebuild only what still earns its place, and run the same synthetic test jobs on both systems before you switch.

### 8. Close

**ADA:** Here is the control layer on one card. Authorise spend, safety and compliance, and sample the rest. Permits are gates, and defects become jobs. Suppliers set their own statuses, so the clock is honest. And measure time in status from your own extract, so the history survives the next move. The article on the Sky Tecks website has the threshold table, the status rights matrix and the query for D B two, Oracle and sequel server. Next, the other half of the story: the automation rules, escalations and notifications in MRI Evolution.

**ADA:** Thanks for watching. The presenter and voice are AI-generated. Always check behaviour on your own release.


**Total:** 1846 spoken words, about 12:18.4 of speech, 12:43.2 with chapter wipes and the 20 s end card (cap 15:00).
