# Workflow Automation in MRI Evolution: Rules, Escalations and Notifications That People Still Read

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

A contract manager receives 520 workflow emails a week. Sixty of them need action, and those are the ones that get missed, because the other 460 taught the reader to stop reading. In MRI Evolution, administrators can add and change workflow rules without programming. That makes it easy to automate and just as easy to create noise, hidden behaviour and rules that fight the helpdesk.

This guide is about runtime automation. It covers the five-part rule card to write before building anything, assignment that the helpdesk doesn't override, an escalation ladder that prevents breaches, an "inbox diet" for notifications, out-of-hours design, optimising rules already in production, and a rule register that survives staff changes. Configuration foundations (layers, service level definitions, roles, fields) are covered in the configuration guide. Quotes, authorisation thresholds, permits and supplier status rights are covered in the guide on workflow design in MRI Concept estates.

SCAITECHS LTD is independent and not affiliated with MRI Software. Editor screens and options differ by release, so this guide stays at the design level.

---

## 1. Three things people call "workflow"

| Kind | What it does | Typical examples | Main risk |
|---|---|---|---|
| Process flow | Moves a record through defined states | Reactive job life cycle, quote approval | Steps that don't match reality, so people work around them |
| Automation | The system acts with no person involved | Assign an engineer, set a priority, raise a follow-on job | Behaviour nobody remembers switching on |
| Notification | Tells someone something | Breach warnings, job updates | Volume. Unread alerts are worse than none |

**A synthetic example of hidden behaviour.** A rule raised every job in one block to emergency priority. It had been built for a two-week shutdown three years earlier and never switched off. The block's emergency figures looked terrible, and nobody knew why.

**Two owners per rule.** The administrator builds and documents it. The process owner (usually the helpdesk or service manager) decides what it should do, and chairs a monthly review of under 30 minutes. When one person does both, nobody challenges the rules.

---

## 2. The rule card

Write every rule on a five-part card before opening the editor:

```
RULE WL-01  Water leak not accepted
Trigger:   20 min after logging
Condition: problem code = WATER LEAK
           and status not in (ACCEPTED, ON SITE, COMPLETE, CANCELLED)
Action:    push job to on-call plumber (app task + text)
Recipient: on-call plumber from tonight's rota
Exit:      run once
Owner: helpdesk manager | Built by: administrator | Test: TC-WL-01
```

Synthetic clause: *water leaks accepted within 20 minutes; the duty manager is told if nobody is on site within an hour.* That needs two cards: WL-01 above, and WL-02 (trigger at 60 minutes, condition not on site, action a text to the duty manager, exit once). Two small cards, each testable on its own.

Writing the card exposes questions before they become incidents:

- Where does the system find **tonight's** on-call plumber?
- What happens if the job is downgraded at minute 19?
- What happens if it's logged at 23:50, when the duty manager's email goes to an empty office?

The answer is usually a data fix (a rota the system can read) rather than a cleverer rule.

---

## 3. Assignment that sticks

Build assignment as a chain of lookups:

1. **Problem code → trade.**
2. **Location → team** covering that area.
3. **Time and calendar → day team or on-call rota.**
4. **Nobody available → approved supplier** for that trade and area.
5. **Manual override lane:** the helpdesk can always reassign, but must choose a reason.

The chain ends at a team, rota or role, never at a named engineer.

### Measure the override rate by trade, monthly

Overrides are the helpdesk telling you a rule is wrong. Synthetic example:

| Trade | Override rate |
|---|---|
| Heating and ventilation (before) | **64%** |
| Electrical | 14% |
| Plumbing | 9% |
| Heating and ventilation (after the problem code split) | 11% |

The team had quietly split into refrigeration specialists and general heating engineers, but the rule still knew only one trade. Splitting one problem code fixed it.

### The rule that fights the helpdesk

An assignment rule that fires again whenever the job is saved will undo a manual reassignment. Make assignment run **once, at logging**, and never after an override. To test it, reassign, save twice, and check the engineer hasn't changed back.

---

## 4. The escalation ladder

Design escalation to **prevent** breaches, not just report them.

| Point on the clock | Who | Channel | Purpose |
|---|---|---|---|
| 50% of target, not accepted | Team leader | On screen (queue view) | Prevent |
| 75% of target | Duty supervisor | Text message | Prevent |
| 100% (breach) | Contract manager | One daily digest | Report |

In a synthetic month, the first rung alone recovered most jobs that would otherwise have breached, because a team leader who sees a job at half time can still move an engineer.

**Quotes.** Remind the approver at 48 hours and escalate at 5 working days. Hold approval limits in **one table**, not in one rule per approver, so when an approver changes you edit a row, not a rule.

---

## 5. The inbox diet

**The "so what" test:** what does the reader do when this message arrives? If the answer is nothing, it's information, and information belongs on a dashboard.

Synthetic week for one contract manager:

| Step | Emails |
|---|---|
| Sent per week | 520 |
| "Logged" and "completed" notices moved to a dashboard | −380 |
| Single breach emails merged into one daily digest (07:30) | −80 |
| **Actionable messages still emailed** | **60** |

**Subject lines** say what, where, how late and what to do:

```
before: Job update
after:  ACTION: P2 water leak, Block C level 2, 35 min unaccepted -
        assign or call on-call plumber
```

**Rules:**

- Send to roles, not names.
- Count notifications per recipient every month. When someone passes the agreed limit, review the rules that feed them before they build an inbox filter.
- Respect the hour. Out-of-hours alerts go by text to whoever is on call, not by email to an empty office.
- **Never test on real people.** Point every test recipient at a test mailbox. Forty test escalations to a client's head of estates is a story that gets told for years.

---

## 6. Nights, mobiles and live systems

### A night-time leak, minute by minute (synthetic)

| Time | Event |
|---|---|
| 02:04 | Security guard logs a leak. The calendar says out of hours |
| 02:05 | App task and text to the first on-call engineer |
| 02:20 | No acceptance, so it goes to the second on-call |
| 02:34 | Phone call (not email) to the duty manager |
| 07:00 | Overnight list on the helpdesk screen |

**The weak link was the rota.** The first on-call had changed jobs a month earlier, and the rota hadn't been updated for 41 days. A perfect rule pointing at stale data is worse than no rule, because everyone assumes the system has it covered. Give the rota an owner and a weekly check.

### Mobile adoption first

Many rules depend on engineers setting "on site" in the app. If fewer than about **90%** of jobs carry an on-site status, escalations fire on jobs that are progressing, and the helpdesk learns to ignore them. Fix adoption before you add rules.

### Optimising a live rule set

| Signal | Action |
|---|---|
| Rule hasn't fired in 12 months | Retirement candidate |
| Two rules set the same field | Merge, or define precedence |
| Rule fires again after a manual override | Run at logging only |
| Old and new escalation both live | Retire the old one |
| BMS alarm arrives twice | Duplicate check, so one alarm makes one job |
| Failed interface messages | Land in a visible queue with an owner |

Measure time to assign, override rate, escalation rate and quote approval time. **Change one thing at a time**, wait two to four weeks, then measure again. In a synthetic example, the override rate sat around 37 to 39% for four weeks, then fell to 12% within four weeks of a single change.

### Test the two clock changes

Night-time rules have two dates a year that most test sets miss: the Sundays when the clocks change. In the UK, the clocks go forward at 01:00 on the last Sunday in March, so the hour from 01:00 to 02:00 doesn't exist, and back at 02:00 on the last Sunday in October, so that hour happens twice.

In a synthetic estate, an escalation timed for 01:30 fired twice on the October Sunday and not at all on the March Sunday, so a night shift went without its reminder.

- Time rules from the **working calendar and elapsed minutes** ("thirty minutes after logging, in working time") rather than a fixed clock time, wherever your release allows it.
- Add **both Sundays** to the permanent test set, with a job logged at 00:50 and one at 01:30.
- Check how notification timestamps display around the change, because a text message that says 01:30 twice confuses the duty manager more than it helps.

---

## 7. A register you can hand over

Keep a rule register outside the system:

| Rule ID | Card | Owner | Built by | Test case | Last fired | Last reviewed |
|---|---|---|---|---|---|---|
| WL-01 | (five-part card) | Helpdesk manager | Administrator | TC-WL-01 | 2 days ago | Last month |

Draw the target process on one page and label every automated step with its rule ID. When someone asks why a job was reassigned at midnight, the answer is on the drawing. With the register, the drawing and a test mailbox, a new administrator can take over in a week. Without them it takes a quarter, and the first month is spent switching rules off to see what breaks.

---

## Checklist

- [ ] Every rule is written on a five-part card, with an owner, a builder and a test case.
- [ ] Assignment is a chain of lookups to teams, rotas and roles, with a manual lane that needs a reason.
- [ ] Assignment runs once, at logging.
- [ ] Override rate is measured monthly by trade.
- [ ] The escalation ladder is 50% on screen, 75% text, breach in a daily digest.
- [ ] Every notification passes the "so what" test. Volume per recipient is reviewed monthly.
- [ ] Test recipients point to a test mailbox.
- [ ] The rota has an owner and a weekly check. Mobile on-site status is at 90% or more before new rules go in.
- [ ] Live rules are reviewed for silence, conflicts and duplicates.
- [ ] The rule register and process drawing are up to date.

---

## Worked example: a monthly rule review in thirty minutes

A synthetic monthly review, chaired by the helpdesk manager with the administrator.

| Minute | Item | Data | Decision |
|---|---|---|---|
| 0–5 | Rules that didn't fire this month | 3 rules, one silent for 14 months | Retire RQ-07 (old shutdown rule) |
| 5–10 | Override rate by trade | Electrical up from 12% to 21% | Check the new problem code added last month |
| 10–15 | Escalation rate by rung | Rung 1 recovered 71% of at-risk jobs | No change |
| 15–20 | Notifications per recipient | One supervisor at 140 a week, limit 60 | Move "job completed" for that team to the dashboard |
| 20–25 | Out-of-hours incidents | 2 jobs where the first on-call didn't accept | Rota owner to confirm the rota on Fridays |
| 25–30 | Changes for next month | 2 rule changes | Cards written; test cases assigned |

The minutes go in the rule register as a dated entry. Over a year, those entries explain every rule's history better than any memory.

## Questions we hear

**"Our editor can't express a condition we need."** Write the card anyway, then decide where the logic belongs. Often the missing piece is data: a rota table, a site calendar or a problem code split. If the release can't do it, record the gap in the register, add a manual step with an owner, and raise it with the vendor.

**"How many rules is too many?"** It's less about the count and more about overlap. If two rules can act on the same field of the same job, you have a precedence problem, whatever the total. A register sorted by field and trigger shows these at a glance.

**"Can we let suppliers receive escalations directly?"** Yes, for their own jobs, through the portal or the app, with the same ladder: on-screen first, then a text, then their account manager in a daily digest. Never copy your internal escalations to suppliers as emails, because internal notes travel with them.

**"What should the duty manager actually receive at night?"** Only what needs a decision before morning: an emergency with no engineer accepted after the second on-call, or a safety-critical alarm. Everything else waits for the 07:00 list.

## A first 30 days on a live system

| Week | Action |
|---|---|
| 1 | Export the active rules. Build the register with owners and last-fired dates |
| 2 | Measure override, escalation and notification volume per recipient |
| 3 | Retire silent rules. Resolve conflicts. Move "so what" notifications to dashboards |
| 4 | Hold the first monthly review. Agree limits and the next changes |

---

## Mistakes we see

| Mistake | Consequence | Prevention |
|---|---|---|
| Rules assigned to named people | Jobs vanish during holidays | Teams, rotas, roles |
| Escalations that only report breaches | Breaches still happen | 50% and 75% rungs that prevent |
| Testing with real recipients | Embarrassing emails to clients | Test mailbox |
| One email per breach | Unread inboxes | Daily digest |
| No owner for the rota | Night-time rules call the wrong person | Rota owner with a weekly check |

---

## Copy-ready kit

**Download idea: "Rule register".** One row per rule:
Rule ID | Five-part card (trigger, condition, action, recipient, exit) | Process owner | Built by | Test case | Test mailbox used | Date last fired | Date last reviewed | Replaces rule | Status (live, paused, retired).

**Monthly measures sheet:** time to assign (median minutes) | override rate by trade | escalation rate per rung | quote approval time | notifications per recipient (against the agreed limit) | rules silent for 12 months.

**Before any new rule goes live:**

- [ ] The rule card is written and signed by the process owner.
- [ ] Every test recipient points at a test mailbox.
- [ ] The rule has been tested at night, at the weekend and across both clock-change Sundays.
- [ ] Assignment runs once, at logging, and never after a manual override.
- [ ] The rule reads rotas or tables, not named people.
- [ ] The register row and the process drawing are updated with the rule ID.

**Read next:** *Instruction Sets in MRI Evolution: One Typo, Four Hundred PPMs*

---

## Diagrams for the illustrator

1. **Hero: the rule card.** A five-line index card filling line by line (trigger, condition, action, recipient, exit).
2. **Inbox waterfall.** 520 → −380 → −80 → 60, with the 60 in magenta.
3. **Assignment chain.** Problem code → trade → team → day or on-call → supplier, with a manual lane alongside.
4. **Escalation ladder.** Three rungs: green "prevent" at 50% and 75%, grey "report" at 100%.
5. **Night-time timeline.** Clock face from 02:04 to 07:00, with a magenta flash at 02:20.
6. **Rule register.** Table columns building, linked to labelled steps on a one-page process drawing.

---

## Sources (public pages, checked 22 December 2026)

- UK Digital Marketplace, G-Cloud listing: MRI Evolution (workflows configured without programming, XML export of workflow definitions, mobile apps, no API sandbox). https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/718272186792788
- MRI Software: FSI becomes MRI Software (15 June 2022). https://www.mrisoftware.com/uk/?p=55307
- UK Government: When do the clocks change? https://www.gov.uk/when-do-the-clocks-change

---

*General information only. All examples, figures and names are synthetic. SCAITECHS LTD is not affiliated with MRI Software. Check options and behaviour on your own release with your vendor, and test rules with test recipients before switching them on. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.*
