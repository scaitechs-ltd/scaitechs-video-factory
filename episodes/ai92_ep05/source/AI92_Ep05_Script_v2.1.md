---
peer_review: PeerReview_AI92_Ep05_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.1 supersedes v2.0; changes listed in the peer-review file
clearance: public
title: AI92 Ep05 long-video script v2.1
review: "Narration accuracy against article AI92_Ep05_Article_v2.0 and its IBM sources (accessed 20 December 2026); pronunciation table; timing (spoken words within 1,350 to 1,600); confidentiality (DEMO Water and all figures are synthetic)."
---

# Scenario: Getting Maximo 7.6.1.2 Pump Data Ready for Condition Insight

**Series:** Maximo Application Suite 9.2 and AI (internal order 5, never shown or spoken; remake v2.0; peer review v2.1)
**Source:** Article AI92_Ep05_Article_v2.0, "Scenario: Getting Maximo 7.6.1.2 Pump Data Ready for Condition Insight" (sections 2, 3, 5, 7 and 8)
**Target length:** 13 min 00 s (hard cap 15 min). Spoken words about 1,420 at about 125 words a minute, with visual pauses on code and tables.
**Voice:** Ada's slide-narration voice is an OPEN DECISION for Flavio (Gemini Flash TTS free tier only); Ada's on-camera HeyGen voice is never cloned. No background noise.
**Theme:** IBM Maximo blue. Chapter bar at the bottom of every frame.
**Presenter:** Ada (AI-generated presenter, labelled as AI on screen). Challenger avatar asks the questions marked CHALLENGER.
**Presenter slots** are marked [ADA ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2). Every ADA line also works as voice-over if the clip is not used.

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| DB2 | "D B two" | Always capitals on screen; never "Db2". |
| ORACLE | "Oracle" | Capitals on screen. |
| SQL SERVER | "sequel server" | Capitals on screen. |
| SQL | "sequel" | |
| Maximo 7.6.1.2 | "Maximo seven point six point one point two" | Never bare "7.6" in titles. |
| Maximo Application Suite 9.2 | "Maximo Application Suite nine point two" | Never "MAS". |
| METERREADING | "meter reading table" | |
| MEASUREMENT | "measurement table" | |
| LOCANCESTOR | "loc ancestor" | |
| CLASSANCESTOR | "class ancestor" | |
| FMEA | "F M E A" | |
| Go-Live | "go live" | Never "go leave". |
| DEMO-NORTH | "Demo North" | Synthetic site. |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | The question nobody could answer | 0:12 | 1:05 |
| 2 | What IBM says Condition Insight reads | 1:17 | 1:30 |
| 3 | Where that data lives in Maximo 7.6.1.2 | 2:47 | 1:25 |
| 4 | Profiling meters without touching production | 4:12 | 1:55 |
| 5 | Failure codes and the hierarchy | 6:07 | 1:30 |
| 6 | Scoring readiness and choosing the pilot | 7:37 | 1:25 |
| 7 | Fixing through process, then the pilot | 9:02 | 1:35 |
| 8 | Three more ways pump data goes wrong | 10:37 | 1:20 |
| 9 | Close and end card | 11:57 | 1:03 |
| | **Total** | | **13:00** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "Maximo Application Suite 9.2 and AI". Title: "Scenario: Getting Maximo 7.6.1.2 Pump Data Ready for Condition Insight". Board in the London room shows the SCAITECHS logo and the topic title. Label: "Illustrative scenario. Synthetic data."

**NARRATION:** Maximo Application Suite nine point two and A I. Today: getting Maximo seven point six point one point two pump data ready for Condition Insight.

---

## 1. The question nobody could answer (0:12 to 1:17)

**[ADA ON SCREEN]** Ada standing close to her desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner.

**ADA:** I'm Ada, an AI-generated presenter. Today's story is invented for teaching: a fictional water utility we call Demo Water. Forty thousand assets on Maximo seven point six point one point two, an upgrade to Maximo Application Suite nine point two within eighteen months, and a clear wish to use Condition Insight on its pumps soon after go-live.

**ON SCREEN:** Scenario card: "DEMO Water (fictional). 40,000 assets. Upgrade in 18 months. Target: pumps." Then a speech bubble.

**NARRATION:** The asset management lead asks one simple question. If we switched Condition Insight on tomorrow, would it tell us anything useful about our pumps? Nobody can answer with confidence. Meters are read differently at each site. Failure codes are patchy. Inspections are free text. And the hierarchy was built site by site.

**CHALLENGER:** Isn't that exactly what the AI is for? Doesn't it cope with messy data?

**ADA:** It reads what you give it. If the readings are stale and the failures are uncoded, it has less to read, and its advice gets weaker. The good news is that most of this can be fixed on the old system, before the upgrade.

---

## 2. What IBM says Condition Insight reads (1:17 to 2:47)

**ON SCREEN:** Two IBM source cards with dates: "Announcement, 5 December 2025" and "Maximo Application Suite 9.2 announcement, 25 June 2026". Input icons appear one by one: work orders, meter readings, time series, inspections, FMEA, reliability strategies, alerts.

**NARRATION:** Let's stick to what IBM has published. IBM introduced Maximo Condition Insight in December twenty twenty-five, as an agentic A I capability within Maximo Asset Performance Management, powered by watsonx. It evaluates work orders, meter readings, time-series data, metrics, alerts and F M E A data. In the nine point two announcement, IBM adds inspections and reliability strategies to that list.

**ON SCREEN:** Output panel: "Plain-language condition summary", "Emerging trends", "Recommended actions mapped to failure modes".

**NARRATION:** What comes out is a plain-language explanation of condition, the trends behind it, and a recommended action, mapped from condition to failure modes. IBM also says the A I will soon be able to create or update work orders. Treat that as direction, not as a date.

**ON SCREEN:** Amber label: "To confirm for your release" next to three items: licence entitlement, AI Service template mapping, inspection data path.

**NARRATION:** Three things we couldn't confirm from public material: how it's licensed in your agreement, which A I Service components it uses, and exactly how it reads inspection results. Ask I B M for your release.

**CHALLENGER:** So the inputs are just the things we already record?

**ADA:** Exactly. And that's the point. The inputs are the records your planners and engineers already create every day.

---

## 3. Where that data lives in Maximo 7.6.1.2 (2:47 to 4:12)

**ON SCREEN:** Mapping table animates row by row: "Work history → WORKORDER, FAILUREREPORT", "Continuous meters → ASSETMETER, METERREADING", "Gauge readings → MEASUREPOINT, MEASUREMENT", "Hierarchy → LOCANCESTOR, CLASSANCESTOR", "FMEA → usually spreadsheets".

**NARRATION:** Now map each input to the tables you already have. Work history sits in the work order table, with problem, cause and remedy in the failure report table. Run-hour meters are continuous meters, read into the meter reading table. Vibration and motor current are usually gauge meters, and those readings live somewhere else entirely: the measurement table.

**ON SCREEN:** Highlight: "Gauge readings are NOT in METERREADING."

**NARRATION:** That detail matters. Many profiling scripts count only meter readings, and conclude that a site with years of vibration data has none.

**ON SCREEN:** Animated pump moving from position A to position B; the meter icon travels with the pump.

**NARRATION:** One more behaviour. A continuous meter on a rotating pump follows the pump when it moves. That's right for the pump's own wear. But if your question is about the duty position, you'll need location meters, or a clear rule for reading history across a swap.

**CHALLENGER:** And F M E A data? We don't hold that in Maximo at all.

**NARRATION:** Most organisations don't. It sits in spreadsheets. Plan now how it will map into Reliability Strategies after the upgrade. That's the next video in this series.

---

## 4. Profiling meters without touching production (4:12 to 6:07)

**ON SCREEN:** Five target questions on a clipboard: worsening vibration; repeat failures on one pump; rising motor current; duty and standby both poor; pumps with no condition data.

**NARRATION:** Demo Water starts with questions, not data. Five of them. Which duty pumps show worsening vibration? Why has one pump failed three times this year? What should we do about rising motor current? Which stations have both pumps in a pair in poor condition? And which pumps have no condition data at all? Each question names the data it needs.

**ON SCREEN:** Code panel: scope query using CLASSANCESTOR. Caption: "One scope, used by every query."

**NARRATION:** Then it fixes the scope once. All operating pumps in the pump class, or any child class, found through the class ancestor table. Every query reads that same scope, so the percentages add up.

**ON SCREEN:** Code panel: meter staleness query. Then a three-column table: DB2 `CURRENT TIMESTAMP - 90 DAYS`; ORACLE `SYSDATE - 90`; SQL SERVER `DATEADD(day, -90, GETDATE())`.

**NARRATION:** The queries are read-only, run on a replica, outside the morning peak. Meter coverage. Staleness over ninety days. Readings per meter per year, because four readings a year is not a trend. And units of measure: vibration in two different units is a problem no A I should have to guess.

**ON SCREEN:** Red-bordered warning: "DB2: never subtract timestamps and compare with a number of days."

**NARRATION:** On D B two, keep the date arithmetic on the right-hand side: last reading earlier than now minus ninety days. Subtracting two timestamps gives a packed duration, not days, and the test quietly returns almost nothing.

---

## 5. Failure codes and the hierarchy (6:07 to 7:37)

**ON SCREEN:** Code panel: corrective work query with four counters: failure class, problem, cause, remedy.

**NARRATION:** Next, failure reporting. Over three years of closed corrective work on pumps, how many carry a failure class, a problem, a cause and a remedy? Count all four. Then count how often the problem code is a catch-all, like other or unknown. Those look complete, and tell you nothing.

**ON SCREEN:** Animated location tree: works, station, wet well, pump positions. One pump sits under the wrong branch and flashes.

**NARRATION:** Then the hierarchy. Using the loc ancestor table, find pumps with no station anywhere above them. Ancestor tables hold every parent of every location, so this works the same on D B two, Oracle and sequel server, with no recursive S Q L.

**CHALLENGER:** What did the numbers actually show?

**ON SCREEN:** Results table, three columns: DEMO-NORTH, DEMO-SOUTH, DEMO-EAST. Rows highlight as named. Caption: "Synthetic figures."

**NARRATION:** Three very different sites. At Demo North, seventy-eight percent of pumps have a meter, and fifty-two percent of corrective work has class and problem codes. At Demo South, forty-one percent and twenty-three percent, with nearly half the run-hour meters stale. Demo East sits in between. One average would have hidden all of that.

---

## 6. Scoring readiness and choosing the pilot (7:37 to 9:02)

**[ADA ON SCREEN]** Ada seated at the meeting table; board with logo and topic title in focus behind her.

**ADA:** Numbers only help if they lead to a decision. So the team turns them into a readiness score, with weights and thresholds agreed before anyone sees the results.

**ON SCREEN:** Scorecard: six measures with weights 25, 20, 25, 10, 10, 10 percent; columns Green, Amber, Red. DEMO-NORTH row fills Amber; DEMO-SOUTH row fills Red.

**NARRATION:** Current continuous meters and full failure reporting carry the most weight, a quarter each. Gauge readings, units, hierarchy and structured inspections make up the rest. Demo North comes out amber, with two greens. Demo South is red on four of six. The decision makes itself: Demo North is the pilot site. Demo South waits for wave two, after its meter regime is fixed.

**ON SCREEN:** Funnel: "3,510 pumps" narrows to "about 900 critical pumps (criticality 4 and 5)".

**NARRATION:** And the team doesn't fix every pump. It ranks them by criticality, and cleans only the top two levels: about nine hundred pumps. Nine hundred is a project. Forty thousand assets is a career.

**CHALLENGER:** Is that scorecard an IBM model?

**ADA:** No. It's our method, and the weights are a suggestion. What matters is agreeing them before the results come in.

---

## 7. Fixing through process, then the pilot (9:02 to 10:37)

**ON SCREEN:** Clean-up table: issue, fix, owner, evidence. Rows: duplicate meters; irregular readings; unit mixture; weak failure reporting; free-text inspections; hierarchy errors.

**NARRATION:** The clean-up is deliberately ordinary. Retire duplicate meters and standardise names. Agree minimum reading frequencies by criticality. One unit per quantity. A simpler pump failure hierarchy, and a short refresher for the supervisors who close work. The ten most common free-text checks turned into structured inspection forms for the new system. And pumps moved to the right station.

**ON SCREEN:** Two icons: a SQL script with a red cross; a Maximo application screen with a green tick and an audit trail.

**NARRATION:** Every fix goes through normal, audited Maximo applications. Never direct database updates. They bypass business rules, leave no audit trail, and they don't change the habits that create the next bad record.

**ON SCREEN:** Pilot log template: date, pump, recommendation, response (accept, adjust, reject), reason.

**NARRATION:** After the upgrade, the pilot switches on Condition Insight for critical pumps at Demo North only. The team asks its five questions every week, and logs each recommendation with the engineer's response: accept, adjust or reject, with a reason.

**ON SCREEN:** Outcome table, labelled "Illustrative only": current run-hour meters 61% → 92%; full failure reporting 37% → 74%.

**NARRATION:** In our illustrative outcome, critical pumps with a current run-hour meter rise from sixty-one to ninety-two percent, and full failure reporting doubles.

---

## 8. Three more ways pump data goes wrong (10:37 to 11:57)

**ON SCREEN:** Three scenario cards, each labelled "Fictional". Card one: "DEMO Drainage: 4,000 readings a year".

**NARRATION:** Three more invented cases. First, a drainage operator with four thousand readings a year on some pumps. It looks perfect, until you see two interfaces posting the same meter, one as a delta and one as a total. High density isn't good data. Agree one source per meter.

**ON SCREEN:** Card two: "DEMO Heat: 'no condition data'".

**NARRATION:** Second, a heat network convinced it had no condition data, because a script found nothing in meter readings. Its vibration history was in the measurement table all along.

**ON SCREEN:** Card three: "DEMO Fields: the pump that moved".

**NARRATION:** Third, an irrigation board that swaps pumps between boreholes every season. Run hours follow the pump, but every question is about the borehole. Decide whether each question is about the unit or the position, before you design anything.

**CHALLENGER:** If I only had time for one check?

**ADA:** Profile both meter paths before you call a site data-poor. It's the cheapest mistake to avoid.

---

## 9. Close and end card (11:57 to 13:00)

**ON SCREEN:** Summary slide with five takeaways: "Start from questions", "Profile before you promise", "Let criticality limit the work", "Fix through process", "Measure acceptance".

**NARRATION:** Five lessons. Start from questions, not data. Profile before you promise. Let criticality limit the work. Fix through process, not scripts. And measure acceptance, not just usage: a rejected recommendation tells you exactly where the data still needs work.

**ON SCREEN:** Article pointer: "Full article with eight profiling queries, DB2, ORACLE and SQL SERVER date forms, scorecard and checklist: scaitechs.com, Insights."

**NARRATION:** The full article has every query from this video, the date forms for D B two, Oracle and sequel server, the scorecard and a checklist. It's on the Sky Tecks website, in Insights. Next in the series: Reliability Strategies in nine point two, with location strategies and job plans.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, pointer to the next video "Reliability Strategies 9.2: Location Strategies and Job Plans". Disclaimer: "Indicative information only. The scenario and all figures are synthetic. Validate with IBM documentation for your release and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content." AI presenter notice: "Ada is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are A I generated. The scenario is fictional; always validate with I B M's documentation for your release, and with your own testing.

---

## Short (2 to 3 minutes) cut plan

Chapter 1 (Ada's first two lines and the question), chapter 3 (the "gauge readings are not in METERREADING" point), chapter 5 (the three-site results table), and the five takeaways from chapter 9. Presenter only in the opening line. End on the article pointer.

## Reel (40 to 60 seconds) cut plan

Ada on screen throughout: "If you switched Condition Insight on tomorrow, would it tell you anything useful about your pumps?" Then the three-site results card in two lines: "Same company, three very different sites." Then "Profile both meter paths before you call a site data-poor." End card with the article link and the AI presenter label.
