# A Billion Tokens, Ten AppPoints: What the Maximo AI Service Runs, Costs and Still Calls a Preview: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server") by the TTS lexicon. Read at about 150 words a minute. Text is identical to the spoken lines in scenecues.md (generated from it).

Spoken words: 1854. Estimated runtime at 150 wpm: 12:22 plus a 20 s end card.

## Part 1 (109 words, about 0.7 min)

### Hook

**NARRATION:** One billion tokens a month, ten AppPoints. That's IBM's own exchange rate for Maximo AI.

And one routine test-system refresh can quietly put your test traffic on production's meter.

**ADA:** I'm Ada, an AI-generated presenter.

Today we open the engine room under every AI feature in Maximo: the AI Service.

What it runs, what it needs, what it costs, and the one headline feature IBM's documentation still labels a preview.

### What you'll get

**ADA:** Five stops. The six model templates, and the models behind them.

What Condition Insight really is today.

The English-only rule.

What you need to run it yourself.

And what it costs, with a worked example, plus how often it changes.

## Part 2 (171 words, about 1.1 min)

### Six templates, two models

**ADA:** Every AI feature in Manage calls one component, the Maximo AI Service.

It handles model configuration, training, inference and health checks, through an integration with IBM watsonx dot A I.

Each feature has a model template. P C C recommends problem codes. M C C recommends field values.

N L 2 O S L C turns your questions into Maximo queries for the assistant.

F M E A drives recommendations in Reliability Strategies.

Similarity finds similar work orders.

And insights generator explains asset condition. Notice that last pipe is dashed. We'll come back to it.

Now the models. IBM's documentation tells anyone on Granite three point two eight B Instruct to move to gpt-oss one-twenty-b

for four templates: problem codes, field values, the assistant and Reliability Strategies.

Similarity uses a separate embedding model, called slate one-twenty-five-m.

**ADA:** That's a small piece of admin with a large payoff.

If a recommendation changes behaviour after an update, the first question will be which model was running. So write it down, per feature, per build.

## Part 3 (409 words, about 2.7 min)

### Condition Insight: the real status

**ADA:** IBM announced Maximo Condition Insight in December twenty twenty-five, as agentic A I inside Maximo Asset Performance Management, powered by watsonx.

It reads work orders, meters, time-series data, alerts, failure mode analysis, inspections and reliability strategies, and explains in plain language what's happening to an asset and what to do.

Here's the status most slides skip. In IBM's AI Service documentation, the insights generator template is marked as available in the feature channel.

For customer-managed estates, that means you can preview it on non-production instances.

On the software-as-a-service offering, the documentation says it can be used directly.

So "we're on nine point two" doesn't tell you whether you have Condition Insight. Ask which channel, and which environment.

And one word in IBM's announcement deserves care. It says the AI will soon be able to create or update work orders automatically.

Soon is a future tense. Don't write it into a business case as a date.

Where does it sit next to what you have? Maximo Health gives a score: how is this asset.

Predict, where licensed, gives a probability: how likely is failure, and when.

Condition Insight aims at the explanation: why, and what to do next. Weak data at the bottom weakens all three, and the explanation just makes it sound more convincing.

Every input on IBM's list is something your teams already record: meter readings, failure codes on closed work, inspection results, failure mode studies.

So the readiness work for Condition Insight isn't AI work at all.

It's maintenance data work, and it can start on Maximo seven point six today. That's the whole of the next video.

**CHALLENGER:** Wait, isn't condition insights already a tool in the assistant?

**ADA:** Same words, two things. The assistant's tool summarises condition from what Manage holds.

Condition Insight is the A P M capability with the dashed pipe. Keep them apart in every document you write.

### English only

**ADA:** IBM's documentation is explicit. Model inference and training support only English. Non-English data can't be processed or used to produce output.

For a multinational estate, that's not a footnote. Work logs written in Spanish, Italian or Polish are invisible to every model in this list.

The summary still looks complete. It just never read them.

You have three choices. Translate at the point of entry, which costs effort every day.

Exclude those sites from the pilot, which narrows coverage.

Or accept the gap and document it, so nobody reads a calm summary as a calm asset.

## Part 4 (471 words, about 3.1 min)

### What you need to run it

**ADA:** On software as a service, IBM runs this for you. Customer-managed, the deployment guide lists real prerequisites. A watsonx dot A I instance, on premises or as a service.

OpenShift four point one six or later for the A I service, though the suite release itself may need newer.

A minimum of three primary nodes, each with eight virtual CPUs and thirty-two gigabytes, and six secondary nodes with four CPUs and thirty-two gigabytes. That's for a single tenant.

Object storage, MinIO or S3.

And DB2, the suite licence service and IBM's data reporter operator.

**CHALLENGER:** Can we skip watsonx and just point it at our own model?

**ADA:** Not in the documented design. The AI Service is built on an integration with watsonx,

and IBM's own limited-use licence for it is part of the cost.

Bring-your-own-model belongs on the other side of the MCP server, as an external agent.

Add that up and the minimum is nine nodes, forty-eight virtual CPUs and around two hundred and ninety gigabytes of memory, before your first user.

Then four rules from the documentation.

Each environment needs its own tenant: development, test and production.

An on-premises AI Service can use watsonx as a service, but you pay for that watsonx separately.

AppPoints apply only when both use the same deployment model.

And Manage connects through three system properties, for the address, the key and the tenant. They still carry the old name, A I broker.

Here's the trap from the opening, and it catches almost everyone. Refresh a test system from production, and it quietly keeps production's tenant and key.

Now test traffic lands in production usage, and both become harder to trust.

Add the three properties to your refresh runbook, next to the email and integration settings you already reset.

### Service or self-managed?

**ADA:** That list leads to a real decision. Run the AI Service yourself, or use IBM's hosted service.

Hosted removes the nine nodes, and the documentation lets it use feature-channel capabilities directly.

Self-managed keeps data processing in your own cluster only if watsonx is on premises too. Pair it with watsonx as a service, and the text leaves your cluster and watsonx is billed separately.

For many estates, the deciding question isn't cost. It's where work-order text is allowed to be processed. Answer that with your data protection lead first, and the architecture usually follows.

### Controls for advice you can trust

**ADA:** Whatever you choose, the same controls apply to every recommendation this service makes. Show it as advice, with the evidence it used, and let an engineer decide.

Keep work-order creation manual until automatic creation is documented and tested for your release. And never let an AI recommendation be the only input to deferring a safety-critical inspection.

Record the model per build, approve a data-flow record, and give access through security groups, so only the people who act on recommendations can see them.

## Part 5 (299 words, about 2.0 min)

### What it costs

**ADA:** Now the money. IBM's licensing document measures the AI Service by content tokens: the words and word fragments going in and out of the models.

The conversion is one billion content tokens a month to ten AppPoints, and your entitlement has to cover your highest month, not your average.

The same document lists ten AppPoints for the AI Service itself at installation.

**ADA:** So what does a real month look like?

Here's a synthetic month. A hundred and fifty assistant users, fifteen questions a day, twenty-one working days, eight thousand tokens a question. That's about three hundred and eighty million tokens.

Add problem-code recommendations on two thousand work orders a day, at around a thousand tokens each: another forty-two million.

Call it four hundred and twenty million tokens, or roughly four AppPoints at IBM's rate.

The number you don't know yet is tokens per question.

A question that returns fifty long work logs can cost ten times a short one. Measure it in the first month and redo the sum.

Then plan the renewal around your peak, not your pilot. A pilot of twenty people tells you the cost per question.

Rolling out to five hundred multiplies it, and the highest month is usually the first month after rollout, when everyone tries it at once.

**ADA:** Which leads to a practical question about where the meter actually is.

**CHALLENGER:** So where do I actually watch the meter?

**ADA:** That's less clear than it should be. IBM's AI Service page says its AppPoint usage can't be tracked in the suite licensing dashboards.

A third-party tracker reports that nine point two adds a Check AppPoints action in the AI configuration application.

Check which is true for your build,

and if neither works, count tokens at the host or in your own logs from week one.

## Part 6 (253 words, about 1.7 min)

### A service that changes every month

**ADA:** The AI Service has its own release stream. Nine point two point zero shipped with the suite on the twenty-fifth of June.

On the fifth of October, IBM published a security bulletin for the AI Service itself.

One flaw, a code-injection bug, scored nine point eight out of ten. The fix level was nine point two point three or later, and there was no workaround.

IBM Support lists nine point two point four on the twenty-ninth of October,

and nine point two point six on the seventh of December. That's a release roughly every month, with security fixes travelling in the same stream as features.

So build an evaluation you can run in an hour.

Pick twenty assets from two critical classes where you know the history,

and write down what a good engineer would recommend before you switch anything on.

After every update, record the fix level and the model per feature, rerun the twenty, explain every difference, and compare token use with last month.

Keep each run with the release notes.

If two of the twenty answers change after an update, that's a finding to explain before the update reaches production, not after a planner notices.

And keep the engineers' rejections. A rejected recommendation tells you exactly where the data, or the strategy behind it, needs work.

Ask for a reason with every rejection, from a short list: stale data, wrong strategy, unclear wording.

Each one has a different owner, and after three months the list tells you where to spend.

## Part 7 (142 words, about 0.9 min)

### Recap and next

**ADA:** Five readings to take away. The assistant, problem codes, field values and Reliability Strategies now point to gpt-oss one-twenty-b in IBM's documentation.

Condition Insight is a feature-channel preview for customer-managed estates.

Only English is processed.

Customer-managed needs at least nine nodes before your first user.

And you pay for your highest month of tokens, at one billion to ten AppPoints.

Put those five on one page, sign it, and keep it next to the release notes.

Next, we get our hands dirty in the data Condition Insight will read.

A synthetic water utility, forty thousand assets, and the vibration history that a profiling script swore didn't exist.

The guide for this video, with the template table and the cost worksheet, is on the Sky Tecks website.

**NARRATION:** Thanks for watching. Always validate with IBM's documentation for your release, and with your own contract.
