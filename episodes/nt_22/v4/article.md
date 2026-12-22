# SFG20 in CAFM and EAM Systems: Five Bids, One Standard, Forty Percent Apart

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

Five contractors bid for the same building, and every bid said "maintained to SFG20". The highest price was 40% above the lowest, and none of the bidders was lying. Two priced only statutory and mandatory work, two added the optimal tasks, and one priced everything. When the client reissued the tender with a tailored regime attached (which schedules, which version, which criticality colours were in scope), the spread fell below 10%.

SFG20 is a widely used UK reference for planned maintenance. This guide covers what it is and isn't, how its four criticality colours turn budget cuts into risk decisions, how to tender against it, the publisher's platform and update stream, how its content reaches MRI Evolution and Maximo Application Suite, adoption effort, update governance, and reporting by colour, including the link to the golden thread for higher-risk buildings.

SFG20 is licensed content. This guide describes it from the publisher's public material and shows none of its schedules. SCAITECHS LTD is independent and not affiliated with SFG20, BESA or MRI Software.

---

## 1. A specification, not a system

A planned maintenance programme answers three questions: **which assets, what work, how often.** The asset register answers the first. Without a shared reference for the other two, every contractor and in-house team writes its own answers, tenders can't be compared, and audits turn into debates.

| | SFG20 | Your CAFM / EAM system |
|---|---|---|
| Role | Specification: tasks, frequencies, typical timings per asset type | Execution: plans, issues and records the work and its evidence |
| Owns | Schedules and criticality ratings | Assets, PPMs or PM records, tasks, history |
| Connects via | API / integration | Integration module, partner or API |

**It isn't the law either.** Some tasks exist because the law requires them, and those carry the red rating. But the standard is a reference that a contract or policy adopts. "To SFG20" means nothing until someone says which schedules, which version and which colours.

**Publisher facts, as stated on its own pages (checked 22 December 2026):**

| Claim | Publisher wording / source |
|---|---|
| Origin | "Created in 1990 by" BESA, its parent organisation (what-is-sfg20 page). The FAQ also traces its lineage to BESA's TR19 standard of 1988 |
| Size | "Over 1,500 schedules" on one page and "over 2000" on the FAQ. Quote the figure that matches your licence, with the date you checked |
| Update volume | "Over 700" updates a year (vendor claim) |

---

## 2. Four colours of criticality

| Colour | Publisher's meaning | Typical treatment |
|---|---|---|
| Red | Statutory / legal | Own stream, own escalation, no deferral without a documented decision |
| Pink | Mandatory, business critical (sector or organisation) | Protected unless the business owner decides otherwise |
| Amber | Optimal: function critical, industry best practice | Risk-based review |
| Green | Discretionary, non-critical | Budget lever |

### Worked example: a cut that only touches green (synthetic)

| Colour | Planned hours a year |
|---|---|
| Red | 3,100 |
| Pink | 2,600 |
| Amber | 3,600 |
| Green | 3,100 |
| **Total** | **12,400** |

Finance asks for a cut. Reducing green by half saves **1,550 hours, about 12.5%**, and red, pink and amber are untouched. The decision is recorded. The alternative is a flat cut, where nobody knows which legal test slipped.

**On red:** whether a duty applies depends on the building, its use and the people exposed, so a **competent person confirms it**. Some intervals come from a written scheme of examination, not a fixed frequency. Statutory work needs evidence (who, when, what result), which in the system means compulsory steps, compulsory documents and retained history.

---

## 3. Tendering against SFG20

### What the five bids contained (synthetic, index A = 100)

| Bid | Red + pink | Amber | Green | Index |
|---|---|---|---|---|
| A | ✔ | | | 100 |
| B | ✔ | | | 100 |
| C | ✔ | ✔ | | 128 |
| D | ✔ | ✔ | | 130 |
| E | ✔ | ✔ | ✔ | 140 |

### Reissue with the regime attached

1. **Tailor the regime per building** (or building type) in the publisher's platform.
2. **Attach it** to the tender, within licence terms.
3. **State the version** and **the colours in scope**.
4. Bidders price the same list.

It took the client's engineer about a week per building type. If you don't define the scope, every bidder defines it for you, in whatever way wins.

### The return table that made the bids comparable

The reissued tender didn't only attach the regime. It also fixed what bidders sent back. Each returned the same table, generated from the client's regime file:

| Schedule | Building | Colour | Visits a year | Hours a visit | Hours a year | Rate | Annual price |
|---|---|---|---|---|---|---|---|
| (schedule reference) | A | Red | 12 | 0.5 | 6.0 | | |
| (schedule reference) | A | Amber | 4 | 1.5 | 6.0 | | |
| (schedule reference) | B | Red | 1 | 4.0 | 4.0 | | |

Rows are synthetic, and the schedule references are left blank because SFG20 content is licensed.

With the table, the evaluation compares **hours by colour** before price. In the synthetic tender, one bid had priced red work at about half the hours of the others. It wasn't efficient. It had misread the scope, and the table exposed it in one review meeting, before award, instead of in the first audit. Ask for the table in a spreadsheet with locked structure, and reject returns that change rows.

---

## 4. Facilities-iQ, Mobiliser, updates and licences

The publisher's platform, **Facilities-iQ**, offers the library, tailoring by building, asset or risk, update notifications that you compare side by side and accept when ready, sharing with contractors, and an API for CAFM integration (described as "freely available" in the FAQ).

**Mobiliser** is the publisher's AI module that matches your asset register to schedules with confidence scores. Treat it like any automated match:

| Confidence | Action |
|---|---|
| High | Sample check |
| Medium | Review |
| Low | Fix the asset record first |

Always sample high-risk classes (fire, gas, lifts, water hygiene) by hand, whatever the score. The vendor publishes high match rates. Test them on your own data.

**Licence questions to settle:**

- [ ] **Tier.** SFG20's MRI and Maximo integration pages say integration via its API requires the **Facilities-iQ Professional** subscription (checked 22 December 2026). Confirm the tier for any other integration.
- [ ] **Holder.** Is the licence held by the client, the contractor or both? Write it into the contract.
- [ ] **Exit.** What are the rights to content already loaded when the contract ends?
- [ ] **No copying** of schedules into spreadsheets, tender packs or training material outside licence terms. This is the most common breach, and it usually happens with good intentions.

**Is it worth it for a small organisation?** Not automatically. A single site with simple plant and strong in-house engineers may do well with its own regime. Multi-site estates and anyone tendering maintenance usually gain from a shared standard.

---

## 5. Into MRI Evolution and Maximo Application Suite

| | MRI Evolution | Maximo Application Suite |
|---|---|---|
| Template | Instruction set | Job plan |
| Schedule | PPM | Preventive maintenance (PM) record |
| Multi-frequency work | PPM families (longer task absorbs shorter) | Job plan sequence on the PM |
| SFG20 connection | MRI integration takes regimes from Facilities-iQ. Updates reviewed and approved before applying | SFG20 lists an official partner integration for IBM Maximo (Naviam), using the Facilities-iQ API. Confirm the scope and supported releases with the publisher and the partner |

**The same rule in both:** the longer-interval visit must contain the shorter-interval tasks, or the shorter-interval evidence disappears when they coincide.

### Carry criticality across

1. Map the colour to a **reportable field** (on the instruction set or job plan, or at step level).
2. Apply it **through the integration**, never by hand.
3. **Test:** ten templates of each colour, so forty checks in an afternoon.
4. **Mixed-colour schedules:** decide whether to split the template or hold criticality at step level.

---

## 6. Adoption effort and update governance

### The effort is the register (synthetic, 6,000 assets)

| Match confidence | Assets | Work |
|---|---|---|
| High | 3,600 (60%) | Sample check |
| Medium | 1,600 (about 27%) | Review |
| Low | 800 (about 13%) | Fix the asset record first |
| **Total effort** | | **about 5 working weeks**, mostly on the low and medium groups |

Budget for it. The clean register outlives the integration and makes every later decision cheaper.

### Govern the updates

More than 700 updates a year is more than one a day. A synthetic food manufacturer applied every update automatically and overloaded its engineers for weeks before anyone knew why. Routine:

1. **An owner per discipline** (mechanical, electrical, fire, water).
2. **Assess impact** (hours, skills, parts, access).
3. **Approve**, **brief supervisors**, **then apply**.
4. **Log the decision:**

```
schedule  task           old freq  new freq   date        reason                          approver
AHU-xx    filter change  monthly   quarterly  2026-09-12  SFG20 update accepted; risk ok  mech. lead
```

Keep **local content separate** from standard content, because changes typed into integrated templates may be overwritten by the next update.

---

## 7. Reporting by colour, and the golden thread

Report compliance **by colour**, with red on its own line and a named owner. Synthetic month:

| Colour | Compliance |
|---|---|
| Red | 99% |
| Pink | 96% |
| Amber | 91% |
| Green | 78% |
| Overall (hours-weighted) | about 91% |

The overall figure tells a board very little. Green at 78% is a budget choice. Red below 100% is a legal exposure.

**Golden thread.** For higher-risk residential buildings, the Building Safety Act's golden thread requires building information, including how the building is maintained, to be accurate, accessible and usable. A red task linked to a real asset, with completed evidence attached and retained, is exactly the kind of record the thread is built from. SFG20 now positions its content around the golden thread (publisher article, 8 July 2026). Our guide *An Asset Register You Can Prove* covers the asset records the thread depends on.

---

## Adoption checklist

- [ ] Licence tier agreed, with API access if you integrate. Holder and exit terms in the contract.
- [ ] Asset register cleaned. Matches reviewed by confidence band. High-risk classes sampled by hand.
- [ ] Regime tailored per building, with decisions recorded.
- [ ] Criticality mapped to a reportable field through the integration, and tested on 10 templates per colour.
- [ ] Multi-frequency work built with families (MRI) or job plan sequences (Maximo).
- [ ] Local content kept separate from standard content.
- [ ] Tenders and contracts reference the tailored regime, version and colours in scope.
- [ ] Compliance reported by colour, with red on its own line.
- [ ] An update owner per discipline and a decision log.

---

## Worked example: reissuing a tender against a tailored regime

**Synthetic situation.** A client tenders hard FM for one office tower. The first round said "maintain to SFG20" and five bids came back 40% apart.

| Step | Detail | Effort |
|---|---|---|
| 1. Register | Plant list checked against the building. 6% of entries corrected | 3 days |
| 2. Match | Assets matched to schedules. High-risk classes checked by hand | 2 days |
| 3. Tailor | Frequencies set for building use and occupancy, with decisions recorded | 3 days |
| 4. Scope | Colours in scope: red, pink, amber. Green listed separately as an option | 1 day |
| 5. Pack | Tender pack: regime reference and version, scope by colour, option price for green | 1 day |
| 6. Evaluate | Bids priced against the same list, with option prices compared separately | 2 days |

The second round's core prices fell within 10% of each other, and the green option let the client decide its discretionary budget openly instead of through the cheapest bid.

## Questions we hear

**"Can we tailor frequencies below SFG20's?"** Tailoring is the point of the platform, but red tasks have legal floors. For anything below a published frequency, record the risk assessment and the competent person's agreement. For green and some amber tasks, reduced frequency is often a legitimate budget choice. Record it.

**"Who pays for the register clean-up in a tender?"** If the client wants comparable bids, the client should provide a clean register, or pay for one before tendering. Asking bidders to price an unknown register produces exactly the spread the tender was meant to avoid.

**"What happens to SFG20 content in our CAFM when the contractor's licence ends?"** Check the licence terms before contract award and write the answer into the contract. If the client needs the content to remain, the client should hold its own licence.

**"Does SFG20 replace manufacturer instructions?"** No. Manufacturer requirements, especially during warranty, still apply. Record where you follow the manufacturer instead of the standard, and why.

---

## Mistakes we see

| Mistake | Consequence | Prevention |
|---|---|---|
| "To SFG20" with no version or colours | Bids 40% apart | Tailored regime attached |
| Auto-applying updates | Overloaded engineers | Owner per discipline, assess, brief, apply |
| Local edits inside integrated templates | Overwritten at the next update | Local content kept separate |
| Criticality typed by hand | Wrong colours in reports | Map through the integration and test 10 per colour |

---

## Copy-ready kit

**Download idea: "Tender return table".** One row per schedule and building, the same for every bidder:
Building | Schedule reference | Schedule version | Criticality colour | Assets in scope (count) | Visits a year | Hours per visit | Annual hours | Rate | Annual price | Exclusions.
Pivot it by colour per bidder. A red line priced well below the others is a misread scope, not a saving.

**Tender checklist:**

- [ ] Tailored regime attached: schedules per building, version and colours in scope.
- [ ] Return table issued as a locked template.
- [ ] Licence holder named (client or contractor), and what happens to loaded content at contract end.
- [ ] Red work priced on its own line, never as a discount target.

**Monthly update routine:**

- [ ] New updates listed by discipline, each with a named owner.
- [ ] Impact assessed (frequency, hours, compulsory steps, colour changes).
- [ ] Approved, supervisors briefed, then applied.
- [ ] Decision log updated: update reference, decision, date, approver.
- [ ] Ten templates per colour spot-checked after the integration runs.

**Read next:** *Contract Mobilisation and Data Gathering for CAFM and EAM: The First 90 Days*

---

## Diagrams for the illustrator

1. **Hero: tender bar race.** Five bars racing, then splitting into red, pink, amber and green bands, with a 40% bracket. After the reissue, they realign within 10%.
2. **Specification and system.** SFG20 (what, how often), the register (which assets) and CAFM/EAM (plan, issue, prove), joined by an integration arrow.
3. **Criticality donut.** Four slices. The budget cut shrinks only green, while the other three show padlocks.
4. **Matching funnel.** Register rows into a matcher, then high, medium and low lanes.
5. **Two systems.** Instruction set and PPM family alongside job plan and PM sequence, with the shared rule "longer contains shorter".
6. **Golden thread chain.** Red task → work order → evidence → asset → building record, with a thread line drawn through them.

---

## Sources (public pages, checked 22 December 2026)

- SFG20: What is SFG20 (created 1990 by BESA. Over 1,500 schedules. Over 700 updates annually). https://www.sfg20.co.uk/what-is-sfg20
- SFG20: FAQs (BESA parent. TR19 1988 lineage. Over 2,000 schedules. Criticality ratings. API. Subscription licensing). https://www.sfg20.co.uk/learn/faqs
- SFG20: Integration with MRI Software (Facilities-iQ Professional subscription for API integration. Review and approve updates). https://www.sfg20.co.uk/products/software-integration/mri-software
- SFG20: Automate your maintenance with SFG20 + Naviam (official partner integration for IBM Maximo, Facilities-iQ API). https://www.sfg20.co.uk/bpd-zenith-sfg20-digital-partner
- SFG20: The golden thread explained (8 July 2026). https://www.sfg20.co.uk/resources/article/the-golden-thread-explained
- GOV.UK: Keeping information about a higher-risk building, the golden thread (updated 18 September 2024). https://gov.uk/guidance/keeping-information-about-a-higher-risk-building-the-golden-thread

---

*General information only. All examples, figures and names are synthetic. SCAITECHS LTD is not affiliated with SFG20, BESA or MRI Software. Statutory duties and intervals depend on the building, its use and the equipment, and must be confirmed by a competent person. Check licence terms with the publisher. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.*
