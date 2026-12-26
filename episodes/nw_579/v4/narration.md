# Foundry and AIP: What Is the Difference?: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; AIP = "A I P"; GDPR = "G D P R". Read at about 150 words a minute.

Spoken words: 1450. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (105 words, about 0.7 min)
### Hook

**NARRATION:** Friday, six in the evening. An AI proposes an urgent job for a noisy pump. On Monday morning, the planner looks for the proposal, and it's out of sight.

Nobody rejected it. Nobody even saw it.

**ADA:** I'm Ada, an AI-generated presenter.

The pump and its people are invented. The setting behind the story is on a vendor's page, and we'll come back to it.

After ten minutes, you'll be able to tell two Palantir names apart, Foundry and AIP. You'll know where a language model is at work, and where a person can still say no. And you'll have eight questions for the first meeting.

## Part 2 (234 words, about 1.6 min)
### Two names, one drawing

**ADA:** Take a sheet of paper, and draw three boxes from left to right.

The left box is what you already own. A maintenance system, a finance system, and files.

The middle box is Foundry, the data platform. It connects the data from those systems and prepares it. It also applies the access rights, and gives people reports and applications.

The right box is AIP, the AI platform. It connects language models to that data. Teams use it to build assistants and automations, and to test the results.

A language model is the kind of AI behind today's chatbots. It reads and writes text. And it can be wrong, in excellent grammar.

**CHALLENGER:** So AIP is a chatbot that you put next to Foundry?

**ADA:** No. The vendor presents the two as parts of one architecture. Between the data and the AI sits a shared model of the business. Palantir calls it the Ontology.

It holds things, such as a pump, a site or a work order. It holds the links between them. And it holds the actions that people may take.

### Where these facts come from

**ADA:** These product facts come from Palantir's public documentation, as we read it in December 2026. That's the vendor's own description, not a test of ours. Most of the pages show no date.

SCAITECHS is independent, and is not a partner of Palantir. There's a public debate about Palantir and some public projects. We take no side.

## Part 3 (154 words, about 1.0 min)
### Is there a language model in the room?

**ADA:** "It's on Palantir, so the AI decided it." Not necessarily. Think of a chart of open work orders. Or a pipeline that joins two tables. Both can work without any language model.

So ask first whether a model is involved. Then ask one more question for each tool.

AIP Assist answers questions about using the platform. Ask who may use it.

AIP Threads works on documents, with no setup. Ask which documents are allowed.

AIP Logic builds AI functions without code. Ask whether the function can change data.

Chatbot Studio builds assistants on business data. Ask which tools the assistant can use. Older material calls it Agent Studio, so don't look for two products.

And in Pipeline Builder, there's a step that runs a model over many rows. Ask whether somebody tried it on a few rows first.

There's a testing tool as well, called AIP Evals. It checks AI functions against prepared cases.

## Part 4 (269 words, about 1.8 min)
### The yes in the middle

**ADA:** If you learn only one setting today, take this one.

In AIP Logic, a change to the data can go two ways. It can be applied automatically. Or it can wait as a proposal, until a person accepts it. The vendor recommends the second way when an action has serious or unclear effects.

Back to our pump. A technician writes, "Pump is noisy." The AI function reads the note, and suggests an urgent job. The planner looks at the pump's history, and decides. Only after a yes does the data change.

**CHALLENGER:** But if the AI is right every time in the test, why slow everybody down?

**ADA:** An invented support team asked exactly that. Their AI sorted new tickets and set the priority. In the test, all the answers looked good. So they skipped the approval step.

Later came a short note about a leak. The AI gave it a low priority, and no person stood in between.

The team turned on approval for every priority change. They named a second reviewer. And the leak note became a test case.

### What happened on Friday

**ADA:** That team checked something else too. Who can really see an open proposal, and for how long?

In December 2026, Palantir's page on automations says this. Open proposals are visible only to the user who created the automation. And only for twenty-four hours. The vendor gives security as the reason.

So as we read it, Friday evening's proposal could be out of sight on Monday. An approval step helps only if the right person can find it in time. Ask who reviews, and what happens at weekends and in holidays.

## Part 5 (265 words, about 1.8 min)
### Reading isn't writing

**ADA:** Next, access rights. For AIP Logic, the documentation says that access rules filter what the model can read for a user. But it also names a clear limit. Those rules don't cover the text that the model writes, or the changes that it prepares.

Picture a locked cabinet, and a summary of its files lying on the desk. A summary can carry sensitive facts to a new place. The vendor's advice is to protect the result with its own data label.

**CHALLENGER:** And when an automation runs at night, whose rights does it use?

**ADA:** Its owner's. That's what the vendor's page says about actions and AI functions in an automation. If the owner has wide rights, so does the automation. So choose the owner with care.

### The logs, and the way out of the building

**ADA:** Logs are useful, and they're sensitive. Audit logs record who did what, when, and on which resource. The vendor says they may contain names and email addresses.

A separate view shows the runs of the past thirty days. Those logs can include the prompts, which may contain business data. The page doesn't say what happens to older runs. So ask, and decide who can read the logs before the first test.

**CHALLENGER:** Does the company behind the language model get to keep our data?

**ADA:** Palantir states that outside model providers don't keep prompts or answers. It also states that they don't train their models with customer data. Regional processing, for example in the UK or the EU, exists only for some models.

Those are vendor statements. Ask to see them in your contract, for each model that you plan to use.

## Part 6 (240 words, about 1.6 min)
### Weigh it, on one small task

**ADA:** Is it worth it? As the vendor describes it, data, rights and AI sit in one place. You can ask for approval before a change, and tests and logs are built in.

On the other side, work built on one vendor can be hard to move. Rights and approvals need careful setup. And an AI answer can still be wrong. We give no price, because we haven't read an official price list. Ask for a written estimate of the total cost.

**CHALLENGER:** What if we don't need a new platform at all?

**ADA:** That's possible. A rule, a report or a better search may do the job, with no language model. Or use the AI inside a system that you already own, although it's limited to that system. A cloud data platform is flexible, but your team joins the parts. Open-source parts give you more control, and more work.

Compare them on the same small task, with the same invented data. Include your own team's hours.

### A click isn't a judgement

**ADA:** One legal point, as we read it in December 2026. In the United Kingdom, there's no general AI Act, but the data protection laws apply to personal data. The Information Commission there has published guidance on automated decisions. A person who only clicks "approve" may not count as real human involvement.

In the European Union, the EU GDPR applies to personal data, and the AI Act starts in stages. Elsewhere, rules differ. An approval button alone doesn't make a project compliant.

## Part 7 (183 words, about 1.2 min)
### Eight questions, and tomorrow morning

**ADA:** Here are the eight questions. They fit any product.

Which task do we want to improve, and how do we measure it now? What's the smallest set of data that's enough? Which model reads it, in which country, and what is kept? Whose rights does each automation use?

Which changes need a person, and who covers holidays? What is logged, for how long, and who can read it? How is model use charged, and can we set a limit? And how do we take our data and our rules with us, if we leave?

Tomorrow morning, answer only the first one. Write down one task, and how you measure it today. If you can't measure it, how will you know that it got better?

### Close

**ADA:** One holds the data, and one adds the AI. The person who says yes or no is still yours to choose.

**NARRATION:** Thanks for watching. The noisy pump and the support team were invented. This is general information, not legal advice. Products and rules change, so check the current pages. The sources are with the article on the SCAITECHS website.
