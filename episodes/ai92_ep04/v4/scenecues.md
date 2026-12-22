---
title: AI92 Maximo AI Service and Condition Insight, scene cues v4.0 (Visual Standard v3, engine v3)
clearance: public
source: rewrite 22 Dec 2026 (narration written fresh; narration.md is generated from this file)
presenter: Ada (AI-generated presenter, CAFM/EAM)
author: Flavio Negri
identity: "motif=engine room with gauges; title_sequence=odometer roll; chapter_card=gauge needle sweep; diagram_style=machine room cutaway; progress=fuel gauge; accent=#0F8C8C teal; hero=token meter rolling into an AppPoints gauge, plus 2026 release ribbon"
---

# A Billion Tokens, Ten AppPoints: What the Maximo AI Service Runs, Costs and Still Calls a Preview

**Series:** Maximo Application Suite 9.2 and AI. **Presenter:** Ada (AI-generated, labelled on screen). **Challenger:** generic viewer-question voice `[CHALLENGER]`.
**Accent:** teal #0F8C8C; preview amber #E0A100; facts stamped "checked 22 Dec 2026"; third-party facts carry a small "third party" chip. No episode numbers on screen.

**Visual families (addendum 22 Dec 01:40):** every scene carries `family=drawn|photo|slide`. drawn = new v3 drawn scenes; photo = real photo or B-roll with slow Ken Burns (stock query in `kw`, drawn `fallback` if no licence-safe asset); slide = version-1-style multi-box slides, now animated (boxes enter one by one, highlight moves, boxes slide or scale). Never more than two scenes in a row from one family; presenter and PiP moments sit over real photos.

---

## 0. Hook

[[T01 hook_burst | id=S01 | layout=hook_odometer | text="1,000,000,000 tokens = 10 AppPoints" | broll="Drawn plate: an old mechanical odometer in a dark engine room, digits rolling" | motion="odometer rolls up to one billion; a gauge needle swings to 10; 'IBM licensing document' chip" | beats=0.6;1.8;3.0;4.2 | sfx=whoosh | family=drawn]]
**NARRATION:** One billion tokens a month, ten AppPoints. That's IBM's own exchange rate for Maximo AI.
[[+ step=2 | motion="a test-system icon plugs into the gauge with a production-coloured cable; the needle twitches"]]
And one routine test-system refresh can quietly put your test traffic on production's meter.
[[PH photo | id=S02 | pip=Ada | layout=photo_pip_intro | lower_third="Ada, AI-generated presenter, SCAITECHS Academy" | text="AI-generated presenter" | photo="Engine room with analogue gauges, warm light" | kw="engine room gauges" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 105%; Ada name card and AI label slide in over the photo" | family=photo | fallback="Drawn illustration in episode style: AI-generated presenter"]]
**ADA:** I'm Ada, an AI-generated presenter.
[[TS title_slide | id=S03 | layout=title_odometer | text="What the Maximo AI Service runs, costs, and still calls a preview" | series="Maximo Application Suite 9.2 and AI" | motion="title letters roll in like odometer digits" | beats=0.5;1.5;2.5 | family=drawn]]
Today we open the engine room under every AI feature in Maximo: the AI Service.
[[+ step=2 | motion="subtitle rolls in"]]
What it runs, what it needs, what it costs, and the one headline feature IBM's documentation still labels a preview.

---

## 1. What you'll get

[[CW chapter_wipe | id=S04 | chapter=1 | part=1 | text="What you'll get" | hold=0.6 | sfx=whoosh | motion="gauge needle sweep wipe"]]
[[T13 checklist | id=S05 | layout=roadmap_boxes | text="Five gauges" | items="Six templates, two models; Condition Insight: real status; English only; What it needs; Cost and cadence" | motion="version-1-style boxes slide in one by one; a highlight frame moves box to box as each is named; boxes scale up slightly when lit" | beats=0.8;2.0;3.2;4.4;5.6 | family=slide]]
**ADA:** Five stops. The six model templates, and the models behind them.
[[+ step=2 | motion="dial 2"]]
What Condition Insight really is today.
[[+ step=3 | motion="dial 3"]]
The English-only rule.
[[+ step=4 | motion="dial 4"]]
What you need to run it yourself.
[[+ step=5 | motion="dial 5"]]
And what it costs, with a worked example, plus how often it changes.

---

## 2. Six templates, two models

[[CW chapter_wipe | id=S06 | chapter=2 | part=2 | text="Six templates, two models" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S07 | layout=photo_full | text="One service under every feature" | photo="Industrial engine room, pipes and gauges, warm light, no people" | kw="engine room gauges pipes; industrial machinery room" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | family=photo | fallback="Drawn illustration in episode style: One service under every feature"]]
**ADA:** Every AI feature in Manage calls one component, the Maximo AI Service.
[[+ step=2 | motion="four function chips: configure, train, infer, health"]]
It handles model configuration, training, inference and health checks, through an integration with IBM watsonx dot A I.
[[T04 architecture | id=S08 | layout=arch_cutaway | text="Template to model" | steps="pcc: problem codes; mcc: field values; nl2oslc: the assistant; fmea: Reliability Strategies; similarity: similar work orders; insightsgenerator: asset condition" | motion="cutaway machine: six intake pipes labelled with templates feed two engines; pipes connect as named" | beats=0.8;1.6;2.4;3.2;4.2;5.2 | family=drawn]]
Each feature has a model template. P C C recommends problem codes. M C C recommends field values.
[[+ step=3 | motion="nl2oslc pipe connects"]]
N L 2 O S L C turns your questions into Maximo queries for the assistant.
[[+ step=4 | motion="fmea pipe connects"]]
F M E A drives recommendations in Reliability Strategies.
[[+ step=5 | motion="similarity pipe connects to a second, smaller engine"]]
Similarity finds similar work orders.
[[+ step=6 | motion="insightsgenerator pipe draws in amber, dashed"]]
And insights generator explains asset condition. Notice that last pipe is dashed. We'll come back to it.
[[T12 code_diff | id=S09 | layout=code_swap | lang=text | text="The model moved" | label="IBM Docs, checked 22 Dec 2026" | motion="'Granite 3.2 8B Instruct' strikes through; 'gpt-oss-120b' types in; 'slate 125m embeddings' stays for similarity" | beats=1.0;2.5;4.0 | family=drawn]]
Now the models. IBM's documentation tells anyone on Granite three point two eight B Instruct to move to gpt-oss one-twenty-b
[[+ step=2 | motion="four template chips slide to gpt-oss"]]
for four templates: problem codes, field values, the assistant and Reliability Strategies.
[[+ step=3 | motion="similarity chip stays with slate"]]
Similarity uses a separate embedding model, called slate one-twenty-five-m.
[[PH photo | id=P09 | layout=photo_band | text="One record per build" | photo="Engineer's notebook open beside a laptop, handwriting not legible" | kw="notebook laptop desk engineer" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 107%, slow drift" | family=photo | fallback="Drawn illustration in episode style: One record per build"]]
**ADA:** That's a small piece of admin with a large payoff.
[[KT kinetic | id=S10 | layout=kt_center | text="Write the model down." | motion="pen icon signs a line" | family=drawn]]
If a recommendation changes behaviour after an update, the first question will be which model was running. So write it down, per feature, per build.

---

## 3. Condition Insight: the real status

[[CW chapter_wipe | id=S11 | chapter=3 | part=3 | text="Condition Insight: the real status" | hold=0.6 | sfx=whoosh]]
[[T14 timeline | id=S12 | layout=timeline_ribbon | text="From announcement to documentation" | steps="5 Dec 2025: announced; 25 Jun 2026: in the 9.2 launch; IBM Docs today: feature channel" | motion="ribbon draws; third pin is amber with a 'preview' badge" | beats=1.0;2.5;4.0 | family=drawn]]
**ADA:** IBM announced Maximo Condition Insight in December twenty twenty-five, as agentic A I inside Maximo Asset Performance Management, powered by watsonx.
[[+ step=2 | motion="pin 2"]]
It reads work orders, meters, time-series data, alerts, failure mode analysis, inspections and reliability strategies, and explains in plain language what's happening to an asset and what to do.
[[+ step=3 | motion="amber pin pulses: 'feature channel'"]]
Here's the status most slides skip. In IBM's AI Service documentation, the insights generator template is marked as available in the feature channel.
[[T07 comparison | id=S13 | layout=compare_split | text="Who can use it today" | cols="Customer-managed; Software as a service" | rows="Feature channel / Feature channel; Preview on non-production / Can use it directly; Production: wait for documentation / Production: confirm terms" | motion="two columns; left row 2 amber; right row 2 green" | beats=1.0;2.5;4.0 | family=slide]]
For customer-managed estates, that means you can preview it on non-production instances.
[[+ step=2 | motion="right column lights"]]
On the software-as-a-service offering, the documentation says it can be used directly.
[[+ step=3 | motion="'we're on 9.2' chip cracks"]]
So "we're on nine point two" doesn't tell you whether you have Condition Insight. Ask which channel, and which environment.
[[T11 pitfall | id=S14 | layout=pitfall_flip | text="Pitfall: planning around 'soon'" | fix="Fix: automatic work orders are future direction; keep creation manual" | motion="calendar with 'soon' shakes; flips" | family=slide]]
And one word in IBM's announcement deserves care. It says the AI will soon be able to create or update work orders automatically. 
[[+ step=2 | motion="'soon' crossed out; 'not dated' stamp"]]
Soon is a future tense. Don't write it into a business case as a date.
[[T09 chart | id=S15 | layout=chart_stack | text="Score, probability, explanation" | motion="three stacked layers rise: Health score (how is it), Predict (how likely, when), Condition Insight (why, what next)" | beats=1.0;2.0;3.0 | family=drawn]]
Where does it sit next to what you have? Maximo Health gives a score: how is this asset.
[[+ step=2 | motion="Predict layer"]]
Predict, where licensed, gives a probability: how likely is failure, and when.
[[+ step=3 | motion="Condition Insight layer, amber outline"]]
Condition Insight aims at the explanation: why, and what to do next. Weak data at the bottom weakens all three, and the explanation just makes it sound more convincing.
[[PH photo | id=S15b | layout=photo_band | text="It reads what you already record" | photo="Vibration sensor mounted on a pump motor housing, close-up, industrial" | kw="vibration sensor pump motor; industrial sensor close up" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 108%" | family=photo | fallback="Drawn illustration in episode style: It reads what you already record"]]
Every input on IBM's list is something your teams already record: meter readings, failure codes on closed work, inspection results, failure mode studies.
[[+ step=2 | motion="input chips orbit the sensor"]]
So the readiness work for Condition Insight isn't AI work at all.
[[+ step=3 | motion="'maintenance data work' stamp"]]
It's maintenance data work, and it can start on Maximo seven point six today. That's the whole of the next video.
[[T15 challenger | id=S16 | who=[CHALLENGER] | text="And the condition insights tool in the assistant?" | motion="card from the right" | family=drawn]]
**[CHALLENGER]:** Wait, isn't condition insights already a tool in the assistant?
[[PH photo | id=S17 | pip=Ada | layout=photo_pip | text="Same words, two things" | photo="Server room cold aisle, slow push-in" | kw="server room cold aisle" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; Ada PiP lower right; overlay builds: two cards: 'condition insights tool (assistant)' and 'Condition Insight (APM, preview)'; a 'not the same' divider" | beats=1.0;2.0;3.0 | family=photo | fallback="Drawn illustration in episode style: Same words, two things"]]
**ADA:** Same words, two things. The assistant's tool summarises condition from what Manage holds.
[[+ step=2 | motion="APM card glows amber"]]
Condition Insight is the A P M capability with the dashed pipe. Keep them apart in every document you write.

---

## 4. English only

[[CW chapter_wipe | id=S18 | chapter=4 | part=3 | text="English only" | hold=0.6 | sfx=whoosh]]
[[KT kinetic | id=S19 | layout=kt_plate | text="English only." | motion="two words land; flags of other languages fade to grey" | family=drawn]]
**ADA:** IBM's documentation is explicit. Model inference and training support only English. Non-English data can't be processed or used to produce output.
[[PH photo | id=S20 | layout=photo_split | text="Work logs in three languages" | photo="Handwritten maintenance notes on a clipboard, mixed languages, illegible at a distance" | kw="handwritten notes clipboard; maintenance log paper" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%" | beats=1.0;3.5 | family=photo | fallback="Drawn illustration in episode style: Work logs in three languages"]]
For a multinational estate, that's not a footnote. Work logs written in Spanish, Italian or Polish are invisible to every model in this list.
[[+ step=2 | motion="overlay: a tidy summary card slides over the notes; 'not read' stamp"]]
The summary still looks complete. It just never read them.
[[T06 matrix | id=S21 | layout=matrix_ticks | text="Three choices, made before the pilot" | cols="Translate at entry; Exclude those sites; Accept and document" | rows="Cost; Coverage; Risk" | motion="grid builds; each column gets a short verdict" | beats=1.0;2.0;3.0 | family=slide]]
You have three choices. Translate at the point of entry, which costs effort every day.
[[+ step=2 | motion="column 2"]]
Exclude those sites from the pilot, which narrows coverage.
[[+ step=3 | motion="column 3"]]
Or accept the gap and document it, so nobody reads a calm summary as a calm asset.

---

## 5. What you need to run it

[[CW chapter_wipe | id=S22 | chapter=5 | part=4 | text="What you need to run it" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S23 | layout=arch_iso | text="Customer-managed prerequisites" | steps="watsonx.ai instance; OpenShift 4.16 or later; 3 primary + 6 secondary nodes; Object storage: MinIO or S3; DB2, licence service, data reporter" | motion="isometric cluster builds: nodes snap in as counted; storage and DB2 blocks dock last" | beats=0.8;1.8;2.8;3.8;4.8 | family=drawn]]
**ADA:** On software as a service, IBM runs this for you. Customer-managed, the deployment guide lists real prerequisites. A watsonx dot A I instance, on premises or as a service.
[[+ step=2 | motion="OpenShift layer"]]
OpenShift four point one six or later for the A I service, though the suite release itself may need newer.
[[+ step=3 | motion="nine nodes snap in"]]
A minimum of three primary nodes, each with eight virtual CPUs and thirty-two gigabytes, and six secondary nodes with four CPUs and thirty-two gigabytes. That's for a single tenant.
[[+ step=4 | motion="storage docks"]]
Object storage, MinIO or S3.
[[+ step=5 | motion="DB2 and services dock"]]
And DB2, the suite licence service and IBM's data reporter operator.
[[T15 challenger | id=S23b | who=[CHALLENGER] | text="Can we skip watsonx.ai?" | motion="card from the right" | family=drawn]]
**[CHALLENGER]:** Can we skip watsonx and just point it at our own model?
[[PH photo | id=S23c | pip=Ada | layout=photo_pip | text="Not in the documented design" | photo="Engineer reviewing a tablet in a pump hall, face hidden" | kw="engineer tablet pump hall" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; Ada PiP lower right; overlay builds: AI Service box with a fixed cable to watsonx.ai; a 'your own model' plug that doesn't fit" | beats=1.0;2.0;3.0 | family=photo | fallback="Drawn illustration in episode style: Not in the documented design"]]
**ADA:** Not in the documented design. The AI Service is built on an integration with watsonx,
[[+ step=2 | motion="licence chip on the cable"]]
and IBM's own limited-use licence for it is part of the cost. 
[[+ step=3 | motion="arrow to the MCP door from the earlier video"]]
Bring-your-own-model belongs on the other side of the MCP server, as an external agent.
[[T08 metric | id=S24 | layout=metric_cards | text="The minimum, added up" | motion="counters: 9 nodes; 48 vCPU; 288 GB memory" | beats=0.8;2.0;3.2 | sfx=tick | family=drawn]]
Add that up and the minimum is nine nodes, forty-eight virtual CPUs and around two hundred and ninety gigabytes of memory, before your first user.
[[T13 checklist | id=S25 | layout=check_list | text="Deployment rules" | items="One tenant ID per environment; On-prem AI Service with hosted watsonx.ai: billed separately; AppPoints only with matching deployment models; Three system properties in Manage" | motion="items tick; property names type beside the last item" | sfx=tick | family=slide]]
Then four rules from the documentation.
[[+ step=1 | motion="item 1 ticks"]]
Each environment needs its own tenant: development, test and production.
[[+ step=2 | motion="item 2 ticks"]]
An on-premises AI Service can use watsonx as a service, but you pay for that watsonx separately.
[[+ step=3 | motion="item 3 ticks"]]
AppPoints apply only when both use the same deployment model.
[[+ step=4 | motion="three property names type: mxe.int.aibrokerapiurl, apikey, tenantid"]]
And Manage connects through three system properties, for the address, the key and the tenant. They still carry the old name, A I broker.
[[T11 pitfall | id=S26 | layout=pitfall_shake | text="Pitfall: test refreshed from production" | fix="Fix: reset the three properties after every refresh" | motion="test system icon with a production-coloured cable shakes; cable re-routes" | family=slide]]
Here's the trap from the opening, and it catches almost everyone. Refresh a test system from production, and it quietly keeps production's tenant and key.
[[+ step=2 | motion="usage chart shows a test spike in production colours"]]
Now test traffic lands in production usage, and both become harder to trust.
[[+ step=3 | motion="runbook card: three properties added"]]
Add the three properties to your refresh runbook, next to the email and integration settings you already reset.

---

## 5B. Service or self-managed?

[[CW chapter_wipe | id=S26b | chapter=5B | part=4 | text="Service or self-managed?" | hold=0.6 | sfx=whoosh]]
[[PH broll | id=S26c | layout=photo_band | text="Who runs the engine room?" | broll="Wide shot of a data centre hall, slow dolly, blue light, no logos" | kw="data centre hall dolly; server hall blue light" | src="Pexels or Pixabay video" | motion="slow dolly" | family=photo | fallback="Drawn illustration in episode style: Who runs the engine room?"]]
**ADA:** That list leads to a real decision. Run the AI Service yourself, or use IBM's hosted service.
[[T07 comparison | id=S26d | layout=compare_merge | text="Hosted vs self-managed" | cols="Hosted AI Service; Self-managed" | rows="Nine nodes / Not yours; Feature channel / Can use preview features directly / Non-production preview only; watsonx.ai / Hosted (ask IBM about on-prem) / On-prem, or hosted and billed separately; Data location / Contract question / Your cluster only if watsonx.ai is on-prem too" | motion="rows build; the watsonx.ai row gets an amber highlight" | beats=1.0;2.5;4.0 | family=slide]]
Hosted removes the nine nodes, and the documentation lets it use feature-channel capabilities directly.
[[+ step=2 | motion="watsonx.ai row"]]
Self-managed keeps data processing in your own cluster only if watsonx is on premises too. Pair it with watsonx as a service, and the text leaves your cluster and watsonx is billed separately.
[[+ step=3 | motion="data location row"]]
For many estates, the deciding question isn't cost. It's where work-order text is allowed to be processed. Answer that with your data protection lead first, and the architecture usually follows.

## 5C. Controls for advice you can trust

[[CW chapter_wipe | id=S26e | chapter=5C | part=4 | text="Controls for advice you can trust" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S26f | layout=photo_full | text="Advice, not orders" | photo="Engineer in hard hat reviewing a tablet beside a large pump, face not visible" | kw="engineer tablet pump hard hat; maintenance engineer reviewing" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | family=photo | fallback="Drawn illustration in episode style: Advice, not orders"]]
**ADA:** Whatever you choose, the same controls apply to every recommendation this service makes. Show it as advice, with the evidence it used, and let an engineer decide.
[[KT kinetic | id=S26g | layout=kt_center | text="Never the only input." | motion="single block slams; a safety icon locks" | family=drawn]]
Keep work-order creation manual until automatic creation is documented and tested for your release. And never let an AI recommendation be the only input to deferring a safety-critical inspection.
[[T13 checklist | id=S26h | layout=check_cards | text="Five controls" | items="Advice with evidence; Manual work creation; Model recorded per build; Data-flow record approved; Access by role" | motion="cards flip" | sfx=tick | family=slide]]
Record the model per build, approve a data-flow record, and give access through security groups, so only the people who act on recommendations can see them.

## 6. What it costs

[[CW chapter_wipe | id=S27 | chapter=6 | part=5 | text="What it costs" | hold=0.6 | sfx=whoosh]]
[[KT kinetic | id=S28 | layout=kt_stack | text="Content tokens, every month." | motion="token fragments scatter into a meter" | family=drawn]]
**ADA:** Now the money. IBM's licensing document measures the AI Service by content tokens: the words and word fragments going in and out of the models.
[[T08 metric | id=S29 | layout=metric_dots | text="IBM's exchange rate" | motion="dot grid: one billion tokens per month fills ten AppPoint tokens; 'highest month counts' banner" | beats=1.0;2.5 | sfx=tick | family=drawn]]
The conversion is one billion content tokens a month to ten AppPoints, and your entitlement has to cover your highest month, not your average.
[[+ step=2 | motion="banner 'highest month counts' flashes"]]
The same document lists ten AppPoints for the AI Service itself at installation.
[[PH photo | id=P10 | layout=photo_band | text="What a month looks like" | photo="Office with people working at desks in late afternoon light, faces blurred" | kw="office workers afternoon blurred" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 107%, slow drift" | family=photo | fallback="Drawn illustration in episode style: What a month looks like"]]
**ADA:** So what does a real month look like?
[[T09 chart | id=S30 | layout=chart_duo | text="A worked month (illustrative)" | motion="stacked bar builds by feature: assistant 378 million; problem codes 42 million; similarity small; total line 0.42 billion = about 4 AppPoints" | illustrative=true | beats=1.0;2.5;4.0;5.0 | family=drawn]]
Here's a synthetic month. A hundred and fifty assistant users, fifteen questions a day, twenty-one working days, eight thousand tokens a question. That's about three hundred and eighty million tokens.
[[+ step=2 | motion="problem-code slice"]]
Add problem-code recommendations on two thousand work orders a day, at around a thousand tokens each: another forty-two million.
[[+ step=3 | motion="total line drops: about 4 AppPoints"]]
Call it four hundred and twenty million tokens, or roughly four AppPoints at IBM's rate.
[[+ step=4 | motion="'8,000 tokens per question: unknown until you measure' chip pulses"]]
The number you don't know yet is tokens per question.
[[KT kinetic | id=S30b | layout=kt_plate | text="Long answers cost more." | motion="token pile grows with a long work-log list" | family=drawn]]
A question that returns fifty long work logs can cost ten times a short one. Measure it in the first month and redo the sum.
[[+ step=5 | motion="calendar: month 1 measured, renewal date circled"]]
Then plan the renewal around your peak, not your pilot. A pilot of twenty people tells you the cost per question.
[[+ step=6 | motion="user icons multiply from 20 to 500; peak bar spikes"]]
Rolling out to five hundred multiplies it, and the highest month is usually the first month after rollout, when everyone tries it at once.
[[PH photo | id=P11 | layout=photo_band | text="Watch the meter" | photo="Electricity meter dial spinning on a wall, close-up" | kw="electricity meter dial close up" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 107%, slow drift" | family=photo | fallback="Drawn illustration in episode style: Watch the meter"]]
**ADA:** Which leads to a practical question about where the meter actually is.
[[T15 challenger | id=S31 | who=[CHALLENGER] | text="Where do I see the meter?" | motion="card slides in" | family=drawn]]
**[CHALLENGER]:** So where do I actually watch the meter?
[[PH photo | id=S32 | pip=Ada | layout=photo_pip | text="Two sources, one conflict" | photo="Cloud and network imagery: fibre optic strands glowing" | kw="fibre optic cables glowing" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; Ada PiP lower right; overlay builds: Two sources, one conflict" | family=photo | fallback="Drawn illustration in episode style: Two sources, one conflict"]]
**ADA:** That's less clear than it should be. IBM's AI Service page says its AppPoint usage can't be tracked in the suite licensing dashboards.
[[+ step=2 | motion="second source card: third party"]]
A third-party tracker reports that nine point two adds a Check AppPoints action in the AI configuration application.
[[+ step=3 | motion="'ask IBM for your build' chip"]]
Check which is true for your build,
[[+ step=4 | motion="host log icon counts tokens"]]
and if neither works, count tokens at the host or in your own logs from week one.

---

## 7. A service that changes every month

[[CW chapter_wipe | id=S33 | chapter=7 | part=6 | text="A service that changes every month" | hold=0.6 | sfx=whoosh]]
[[T05 migration_path | id=S34 | layout=lanes | text="AI Service releases, 2026" | steps="9.2.0: 25 June; 9.2.3: security fix level; 9.2.4: 29 October; 9.2.6: 7 December" | motion="release ribbon draws as a lane; pins drop; a red shield marker sits on 9.2.3" | beats=1.0;2.5;4.0;5.5;7.0 | family=drawn]]
**ADA:** The AI Service has its own release stream. Nine point two point zero shipped with the suite on the twenty-fifth of June.
[[+ step=2 | motion="shield pin"]]
On the fifth of October, IBM published a security bulletin for the AI Service itself.
[[+ step=3 | motion="shield pin opens: 'CVSS 9.8, code injection; fix 9.2.3+; no workaround'"]]
One flaw, a code-injection bug, scored nine point eight out of ten. The fix level was nine point two point three or later, and there was no workaround.
[[+ step=4 | motion="9.2.4 pin"]]
IBM Support lists nine point two point four on the twenty-ninth of October,
[[+ step=5 | motion="9.2.6 pin, 'checked 22 Dec 2026'"]]
and nine point two point six on the seventh of December. That's a release roughly every month, with security fixes travelling in the same stream as features.
[[PH photo | id=S35 | layout=photo_frame | text="Twenty assets, known answers" | photo="Engineer's desk with a printed asset list, highlighter and coffee, hands only" | kw="printed list highlighter desk; engineer paperwork hands" | src="Pexels or Unsplash" | motion="Ken Burns slow tilt" | family=photo | fallback="Drawn illustration in episode style: Twenty assets, known answers"]]
So build an evaluation you can run in an hour.
[[+ step=2 | motion="twenty asset rows highlight"]]
Pick twenty assets from two critical classes where you know the history,
[[+ step=3 | motion="expected-answer column fills"]]
and write down what a good engineer would recommend before you switch anything on.
[[T13 checklist | id=S36 | layout=check_ring | text="After every update" | items="Fix level recorded; Model per feature recorded; Evaluation set rerun; Differences explained; Token use compared" | motion="ring fills; each item ticks" | sfx=tick | family=slide]]
After every update, record the fix level and the model per feature, rerun the twenty, explain every difference, and compare token use with last month.
[[+ step=2 | motion="month-on-month diff table: 18 same, 2 changed"]]
Keep each run with the release notes.
[[+ step=3 | motion="2 changed rows flash amber"]]
If two of the twenty answers change after an update, that's a finding to explain before the update reaches production, not after a planner notices.
[[KT kinetic | id=S37 | layout=kt_block | text="Rejections are data." | motion="red X turns into a chart icon" | family=drawn]]
And keep the engineers' rejections. A rejected recommendation tells you exactly where the data, or the strategy behind it, needs work.
[[+ step=2 | motion="three reason chips: stale data, wrong strategy, unclear wording"]]
Ask for a reason with every rejection, from a short list: stale data, wrong strategy, unclear wording.
[[+ step=3 | motion="reason chips stack into a bar chart"]]
Each one has a different owner, and after three months the list tells you where to spend.

---

## 8. Recap and next

[[CW chapter_wipe | id=S38 | chapter=8 | part=7 | text="Recap" | hold=0.6 | sfx=whoosh]]
[[T13 checklist | id=S39 | layout=recap_cards | text="Five gauges, read" | items="gpt-oss-120b now, per IBM Docs; Condition Insight: feature channel; English only; Nine nodes before your first user; Highest month counts" | motion="five gauge cards flip" | sfx=tick | family=slide]]
**ADA:** Five readings to take away. The assistant, problem codes, field values and Reliability Strategies now point to gpt-oss one-twenty-b in IBM's documentation.
[[+ step=2 | motion="card 2"]]
Condition Insight is a feature-channel preview for customer-managed estates.
[[+ step=3 | motion="card 3"]]
Only English is processed.
[[+ step=4 | motion="card 4"]]
Customer-managed needs at least nine nodes before your first user.
[[+ step=5 | motion="card 5"]]
And you pay for your highest month of tokens, at one billion to ten AppPoints.
[[+ step=6 | motion="cards gather onto one signed page"]]
Put those five on one page, sign it, and keep it next to the release notes.
[[T02 presenter | id=S40 | slot=[ADA ON SCREEN] | layout=presenter_teaser | text="Next: the vibration data that wasn't missing" | motion="teaser tile: pump station, a hidden table lighting up" | family=drawn]]
Next, we get our hands dirty in the data Condition Insight will read.
[[+ step=2 | motion="pump icon; hidden table glows"]]
A synthetic water utility, forty thousand assets, and the vibration history that a profiling script swore didn't exist.
[[+ step=3 | motion="website card"]]
The guide for this video, with the template table and the cost worksheet, is on the Sky Tecks website.

[[EC end_card | id=S41 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com" | pointers="Next: getting pump data ready; Guide on scaitechs.com" | disclaimer="General information only. Cost example is synthetic. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. Validate with IBM documentation and your contract." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | motion="end card staggers in" | family=drawn]]
**NARRATION:** Thanks for watching. Always validate with IBM's documentation for your release, and with your own contract.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S08:
    templates:
      - {template: pcc, feature: "Problem code recommendations", model: "gpt-oss-120b"}
      - {template: mcc, feature: "Field value recommendations", model: "gpt-oss-120b"}
      - {template: nl2oslc, feature: "AI assistant", model: "gpt-oss-120b"}
      - {template: fmea, feature: "Reliability Strategies recommendations", model: "gpt-oss-120b"}
      - {template: similarity, feature: "Similar work orders", model: "slate 125m embeddings"}
      - {template: insightsgenerator, feature: "Asset condition insights", model: "see IBM Docs", status: "feature channel"}
    source: "IBM Docs, Maximo AI Service, checked 22 Dec 2026"
  S24:
    counters: [{label: "nodes", value: 9}, {label: "vCPU", value: 48}, {label: "GB memory", value: 288}]
    note: "3 x (8 vCPU, 32 GB) + 6 x (4 vCPU, 32 GB); single user and tenant minimum per IBM deployment guide"
  S29:
    rate: "1,000,000,000 content tokens per month = 10 AppPoints"
    source: "IBM Maximo Application Suite 9.1 licensing document"
  S30:
    series:
      - {name: "Assistant: 150 users x 15/day x 21 days x 8,000", value_m: 378}
      - {name: "Problem codes: 2,000 WOs/day x 21 days x 1,000", value_m: 42}
    total_m: 420
    appoints: 4.2
    illustrative: true
  S34:
    pins: [{label: "9.2.0", date: "25 Jun 2026"}, {label: "9.2.3", note: "fix level in IBM security bulletin, 5 Oct 2026 (CVSS 9.8)"}, {label: "9.2.4", date: "29 Oct 2026"}, {label: "9.2.6", date: "7 Dec 2026"}]
```
