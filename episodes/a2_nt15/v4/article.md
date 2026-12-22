# From First Meeting to Feasibility: Scoping an EAM or CAFM Change in Four Weeks

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

In week one, someone senior says the data is "mostly clean". By the Friday of week two, one read-only query shows that 31% of the assets have no location. Both statements were made in good faith; only one was evidence.

This guide covers the four weeks before anyone commits money to a change in an enterprise asset management (EAM) or CAFM system: an upgrade, a replacement, or a new service contract that comes with an inherited system. It covers the first conversation, ground rules before data moves, discovery workshops, data sampling, a five-dimension feasibility score, options rather than a single answer, and the decision meeting. The first 90 days *after* a decision or award are a different job, covered in a separate guide.

## 1. Why the first four weeks decide the next forty

Every programme finds its problems; the question is when. Illustrative relative costs:

| Found in | Typical consequence | Relative cost (illustrative) |
|---|---|---|
| Feasibility | A conversation, a changed assumption | 1× |
| Design | A redesign | 5× |
| Testing | A slipped date, rework | 20× |
| After Go-Live | Lost trust, workarounds, remediation | 50× |

The ratios are illustrative, not measured; the direction is what matters. The job of the first four weeks is to find problems while they're cheap. That means treating every confident statement as a hypothesis with a test, a date and an owner.

**The claims board.** One sticky note per claim ("integrations are simple", "the data is mostly clean", "users want this"), and beside it the test that will prove or disprove it by the end of week three. By week four, every note carries a result.

**Diagram for the illustrator:** a glass wall of sticky notes; each note gets a green or coral stamp with a test result.

### A claims board, by the end of week one

| Claim heard | Test | Owner | Due | Result (week 4) |
|---|---|---|---|---|
| "The data is mostly clean" | Four profile checks on assets and locations | Data analyst | Week 2 | 31% of assets without a location |
| "Integrations are simple" | List every connection from the database login records for a month | Technical lead | Week 3 | 9 interfaces found, 3 undocumented |
| "Go-Live must be in six months" | Trace the date to its source | Programme sponsor | Week 1 | Budget meeting; movable |
| "Users will love it" | Walk one job end to end with two supervisors | Business analyst | Week 2 | 9 workarounds, one critical spreadsheet |

Each claim moves from opinion to a number with a date. The board itself is the first page of the feasibility report's evidence annex.

## 2. Stage 1: the first conversation (week 1)

| Weak question | Strong question |
|---|---|
| What system do you use? | What decision does this change need to support? |
| When do you need it live? | What happens if Go-Live moves by three months? |
| Is your data good? | Who fixed the last data problem, and how long did it take? |
| What are your requirements? | Walk me through the last job that went wrong. |
| Who are the users? | Who could quietly stop this if they wanted to? |

### Trace every date to its source

| Source of a date | Real deadline? |
|---|---|
| Contract end or notice period | Yes |
| Vendor end of support | Yes |
| Regulatory date | Yes |
| Budget meeting, financial year, "the board wants it" | A preference: ask what moves it |

Programmes can squeeze six months of work into three for a date that turns out to be a preference.

### Leave the first meeting with five things

1. The decision this change supports.
2. Who makes it.
3. The real deadline and its source.
4. Success in numbers (for example, "planned maintenance compliance from 82% to 95%").
5. The three things people fear most. Fears tell you where to look first.

## 3. Stage 2: ground rules before any data moves (week 1)

1. **Confidentiality agreement** covering the data you'll see.
2. **Personal data.** Asset registers and work orders hold names, phone numbers and sometimes health and safety details. Under UK GDPR, establish and record who is controller and who is processor, take only the fields you need (data minimisation) and pseudonymise people in samples: a technician ID works as well as a name for profiling.
3. **Access:** read-only, named, time-limited, ideally on a copy. Never a shared administrator login.

### Make the data request specific

| Vague | Specific |
|---|---|
| "Send us your data" | Asset, location, work order and PM tables; these columns |
| "Whatever you have" | Last 24 months of work orders, open and closed |
| "ASAP" | By Wednesday, via the agreed secure transfer |
| "Include everything" | Exclude free-text fields that may hold personal data |

A vague request returns nothing or everything; everything is a data protection problem.

## 4. Stage 3: discovery workshops (week 2)

### Four lenses

| Lens | What we ask | What we look at | Who must be there |
|---|---|---|---|
| Process | How does work really flow? | A real job, end to end | Help desk, supervisor, technician, finance |
| Data | What's recorded, by whom, how well? | Screens, exports, reports | Data owner, planners |
| Technology | Integrations, customisations, hosting, support | Interface list, contracts | IT, vendor or support partner |
| People | Skills, workload, who carries the change | Org chart, rotas | Managers, HR or union where relevant |

### Walk one job end to end

Take one real reactive repair from last month and put it on a wall of sticky notes: raised, triaged, assigned, attended, recorded, invoiced. Then lay the process documents beside the wall. Every difference is either a requirement you'd have missed, or a workaround someone will defend at Go-Live. Photograph the wall before anyone tidies it.

### The stakeholder map

Who decides, who pays, who does the work, who gets blamed if it fails, and **who can quietly stop it**: the finance team whose month end depends on an interface, a union representative, the one engineer who knows how the old system really works. Involve them early and they become testers rather than critics.

## 5. Stage 4: data and system sampling (weeks 2–3)

Context: SFG20's *State of Facilities Management 2026* survey (nearly 200 respondents, reported in April 2026) found that only 13% of respondents now update their asset register every month, down from 22% a year earlier, while 38% don't update it or don't know how often it is updated. Assume what you inherit is stale; measure how stale.

### Four profile checks

| Check | Question | Example measure |
|---|---|---|
| Completeness | Are key fields filled? | Assets without location, classification, criticality |
| Duplicates | Is the same thing recorded twice? | Same description and location on one site |
| Orphans | Do links point at things that exist? | Open work orders on decommissioned assets |
| Validity | Are values plausible? | Future dates, meter readings going backwards |

Example for a Maximo source (read-only; adjust status values to your system):

```sql
SELECT COUNT(*) AS total,
       SUM(CASE WHEN location IS NULL THEN 1 ELSE 0 END) AS no_location,
       SUM(CASE WHEN classstructureid IS NULL THEN 1 ELSE 0 END) AS no_class
  FROM asset
 WHERE status <> 'DECOMMISSIONED';

SELECT COUNT(*) AS open_wos_on_decommissioned
  FROM workorder w
  JOIN asset a ON a.assetnum = w.assetnum AND a.siteid = w.siteid
 WHERE a.status = 'DECOMMISSIONED' AND w.historyflag = 0;

-- possible duplicates: same description and location on a site
SELECT siteid, location, description, COUNT(*) AS n
  FROM asset
 WHERE status <> 'DECOMMISSIONED'
 GROUP BY siteid, location, description
HAVING COUNT(*) > 1
 ORDER BY n DESC;

-- validity: dates in the future (DB2 shown; ORACLE uses SYSDATE, SQL SERVER uses GETDATE())
SELECT COUNT(*) AS future_install_dates
  FROM asset
 WHERE installdate > CURRENT TIMESTAMP;

-- validity: meter readings that go backwards (continuous meters)
SELECT r.assetnum, r.metername, r.readingdate, r.reading
  FROM meterreading r
 WHERE r.delta < 0
 ORDER BY r.readingdate DESC;
```

No database access yet? Ask for flat exports and run the same checks in a spreadsheet or a local database.

### Worked profile (synthetic, 40,000 assets)

| Measure | Result |
|---|---|
| Assets without location | 31% |
| Assets without classification | 44% |
| Possible duplicates | about 6% |
| Open work orders on decommissioned assets | 2,140 |
| Statutory assets with no recorded last inspection | 18% |

The last line turns a data question into a compliance question, and it moves up the agenda accordingly.

### Sample in the field

Pick 20 records at random and find them on site. Is the asset there? Is it what the record says? If five of twenty are wrong, the register needs a survey, and you know it in week three instead of month nine.

### Questions for whoever supports the current system today

Whether it's an internal team, a vendor or a support partner, ask in week two, in writing:

- Which customisations, scripts and interfaces exist, and where is their documentation?
- What broke in the last twelve months, and what was the fix?
- Which scheduled jobs run outside the application (database jobs, scripts on servers)?
- In what format, and how quickly, can a full data export be provided?
- Which licences, certificates or contracts expire in the next eighteen months?

Slow or vague answers are themselves evidence for the people and time scores.

### Configuration sampling

For each system in scope, note: release and fix pack, number of custom fields and objects, active workflows, integrations, reports, and who supports it. This feeds the technical score.

## 6. Stage 5: the feasibility score (week 4)

**Diagram (hero):** a five-axis radar (technical, data, commercial, people, time), scored 1–5, with the evidence summarised beside each axis.

| Dimension | Question | Evidence |
|---|---|---|
| Technical | Can the target do what's needed; can integrations be built? | Fit-gap on the walked job; interface list |
| Data | Can it be made fit for purpose in time? | Profile, field sample |
| Commercial | Does the money work, including unquoted items? | Cleansing, surveys, licences, overlap |
| People | Capacity and skills while running the service | Rotas, key-person risks |
| Time | Does the *real* deadline fit the work? | Traced deadline vs estimate |

### Worked scoring (synthetic)

| Dimension | Weight | Score (1–5) | Weighted |
|---|---|---|---|
| Technical | 20% | 4 | 0.80 |
| Data | 25% | 2 | 0.50 |
| Commercial | 20% | 3 | 0.60 |
| People | 20% | 3 | 0.60 |
| Time | 15% | 3 | 0.45 |
| **Total** | | | **2.95 / 5** |

Not a no: a "yes, if". The "if" is the most valuable sentence in the report.

Two rules keep scoring honest: score only from evidence on the table, and have two people score independently, then discuss every axis where they differ by more than a point.

## 7. Options, not a single answer

Score at least three options on the same radar, plus "do nothing" honestly:

| Option | Typically strong on | Typically weak on |
|---|---|---|
| Stabilise and clean first, decide in a year | Data, people, risk | Time, if a deadline is real |
| Upgrade in place | Technical, commercial | Data (problems move with you) |
| Replace | Fit for future, data reset opportunity | Commercial, people, time |

A feasibility report that never recommends waiting isn't a feasibility report.

### Make conclusions specific

| Weak | Strong |
|---|---|
| "Feasible with some risks" | "Feasible if the 18% statutory gaps are surveyed by month 3" |
| "Data needs work" | "Six weeks, two people, about £40k to reach 95% location completeness" |
| "Integrations are a risk" | "The finance interface has no owner; name one by week 6 or descope it" |

### Red flags that change the plan

- No named sponsor.
- A deadline with no source.
- Nobody owns the data.
- A key person leaving mid-programme.
- Cleansing or surveys nobody has budgeted.
- A requirement that the new system must work "just like today".

## 8. Stage 6: the decision meeting (end of week 4)

One hour, the radar on screen, three options, a recorded choice. Before delivery starts:

- [ ] Option chosen and recorded, with conditions
- [ ] Sponsor and budget named
- [ ] Data owner named
- [ ] RAID log (risks, assumptions, issues, dependencies) handed over with owners and dates
- [ ] Every query, profile, workshop photo and score filed for the delivery team

Every assumption in the RAID log ("the outgoing provider will hand over data in a usable format") is a risk until confirmed in writing.

If the board picks the option you scored lowest, that's their right: record the choice and the conditions that make it workable, give the weak axes owners and dates, and help them succeed.

## 9. The four weeks, day by day

| Week | Days | Activity | Output |
|---|---|---|---|
| 1 | 1–2 | First conversations with sponsor, operations lead, IT lead, finance | Five answers per conversation; claims board started |
| 1 | 3–5 | Confidentiality, personal data roles, access requests, data request | Signed agreements; named read-only access |
| 2 | 1–3 | Workshops by lens; one job walked end to end | Wall photos; workaround list; stakeholder map |
| 2 | 4–5 | First extracts received; profile queries run | Completeness, duplicate, orphan and validity counts |
| 3 | 1–2 | Field sample of 20 records per major asset group | Sample sheet with photos |
| 3 | 3–5 | Configuration sampling; fit-gap on the walked job; cost of unquoted work | Technical notes; cleansing and survey estimates |
| 4 | 1–2 | Independent scoring by two people; reconcile differences | Radar per option |
| 4 | 3–4 | Report drafted; specific conclusions; red flags | Feasibility report |
| 4 | 5 | Decision meeting | Recorded decision, RAID log handed over |

The plan assumes people turn up. If the sponsor can't find two hours in week one, that is your first finding, and it belongs in the report.

## 10. What a good feasibility report contains

Keep it short enough to be read before the decision meeting: ten to fifteen pages, with evidence in appendices.

1. **The decision required**, in one sentence, and who takes it.
2. **The real deadline** and its source.
3. **Findings by lens**, each tied to evidence (query result, photo, workshop note).
4. **The radar** for each option, with the score and the evidence for every axis.
5. **Options**, including doing nothing, with costs that include cleansing, surveys, licence overlap and backfill for the people seconded to the change.
6. **Specific conclusions** in "feasible if" form.
7. **Red flags** and what would remove each one.
8. **RAID log** with owners and dates.
9. **Appendices:** queries used, profile outputs, field sample sheet, workshop photographs, claims board with results.

Write the executive summary last, and test it on someone who wasn't in any workshop: if they can't say what decision is being asked of them after one page, rewrite it.

## 11. Worked example (synthetic)

A regional port operator wanted a new maintenance system in six months.

| Week | Finding |
|---|---|
| 1 | The deadline traced to a budget meeting that could move |
| 2 | The job walk found nine workarounds, including a spreadsheet that really ran planned maintenance; by Friday the profile had found 31% of assets without a location |
| 3 | The field sample found 4 of 20 wrong |
| 4 | Score 2.95: "yes, if". Three options presented |

Decision: replace, but over ten months instead of six, with a 12-week field survey first and a £60k cleansing budget that no quote had included. Fourteen risks had owners before delivery began. The hidden spreadsheet was the first data source loaded.

## 12. Pitfalls

- Accepting claims as facts.
- Treating a preferred date as a deadline.
- Moving personal data before establishing roles and minimisation.
- Workshops with managers only.
- Profiling in the database but never checking in the field.
- One option presented as "the answer".
- Vague conclusions nobody can act on.

## 13. Checklist

- [ ] Claims board started in week 1
- [ ] Every date traced to its source
- [ ] Confidentiality, personal data roles and access settled before any extract
- [ ] Specific data request sent
- [ ] One real job walked end to end; wall photographed
- [ ] Stakeholder map includes who could stop the change
- [ ] Four profile checks run; 20-record field sample done
- [ ] Five-dimension score with evidence, scored by two people
- [ ] Three options plus "do nothing" scored
- [ ] Specific conclusions; red flags reviewed
- [ ] Decision recorded; RAID log and evidence handed over

## Take-away template: the four-week feasibility kit

Suggested contents (we plan to publish blank copies on our website):

- **Claims board (Excel or a wall):** claim, who made it, test, owner, due date, result (proved, disproved, partly).
- **Data request letter (Word):** tables, columns, date range, deadline, secure route, pseudonymisation rule.
- **Profile results sheet:** the four checks with the number, the date measured and the one-sentence finding ("check, number, date, meaning").
- **Scoring sheet:** five dimensions, weights, two independent scorers side by side, an automatic flag where they differ by more than one point, a weighted total, and a radar chart with the options overlaid.
- **Decision record:** option chosen, conditions, sponsor, data owner, and the risks on weak axes with owners and dates.

## Disclaimer

General information only, not legal, data protection or professional advice. Examples and numbers are synthetic; cost ratios are illustrative. SQL is illustrative: adjust to your system and run it read-only on a copy. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice in this article, or for decisions based on it.

## Sources (public pages, checked 22 December 2026)

1. Electrical Times, "Less than 2 in 5 FM professionals have 100% accurate asset registers, reveals new survey" (21 April 2026), reporting SFG20's State of Facilities Management 2026: https://www.electricaltimes.co.uk/less-than-2-in-5-fm-professionals-have-100-accurate-asset-registers-reveals-new-survey/
2. Information Commissioner's Office, "What does it mean if you are a controller?": https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/controllers-and-processors/controllers-and-processors/what-does-it-mean-if-you-are-a-controller
3. Information Commissioner's Office, "Principle (c): Data minimisation": https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/data-minimisation/
4. CBRE, "Mobilisation: setting the foundations for success" (3 August 2022): https://www.cbre.co.uk/insights/articles/mobilisation-setting-the-foundations-for-success
