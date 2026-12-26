# Automated Decisions: What the New UK Guidance Means for System Design: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; ICO = "I C O"; GDPR = "G D P R"; DPIA = "D P I A". Read at about 150 words a minute.

Spoken words: 1450. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (86 words, about 0.6 min)

### Hook

**NARRATION:** One reviewer has three hundred cases a day, and no training. The screen shows names, scores, and one button. The button says "Approve all".

On paper, a human being decides every case. On paper.

**MEI:** I'm Mei, an AI-generated presenter.

That team is invented, and we'll repair its screen together. After ten minutes, you'll be able to tell when a system decides alone under the UK rules. You'll recognise a review that isn't one. And you'll turn four legal safeguards into things that a team can build.

## Part 2 (291 words, about 1.9 min)

### What's new

**MEI:** Automated decision-making means that a system decides something about a person, and no human takes a real part. It can be modern AI. It can also be a simple score in an old program.

Two things are new in the United Kingdom. The first is the law. Articles 22A to 22D of the UK GDPR have applied in full since 5 February 2026.

The second is the guidance. The data protection regulator published the final version on 9 December 2026. The regulator is now the Information Commission. Its guidance is still on the website of its predecessor, the ICO. So I'll say ICO.

A draft came out in March 2026, so check the date on your copy.

We cover the general rules here, not police or intelligence work.

### Three times yes

**MEI:** The guidance looks for three things together.

Does the system make a decision about a person? Is the effect legal, or of similar weight? And is there no meaningful human part?

Three times yes, and these articles apply. If one is missing, these special rules don't apply. The rest of data protection law still does.

Two examples from the guidance. A tool turns a person's data into an insurance risk score, and sets the price from it, with no real human part. That's covered. Another tool writes a summary of a meeting. That's not likely to be covered.

**CHALLENGER:** How do I know if an effect is serious enough?

**MEI:** The ICO names areas such as finances, employment, health, education, housing and essential services. And it says that you should think of the person concerned, not only of the system in general.

**CHALLENGER:** We approve people automatically, and refuse nobody. So we're fine?

**MEI:** A positive result can be significant too. So automatic approvals need the same three questions.

## Part 3 (195 words, about 1.3 min)

### Behind the button

**MEI:** The third question is the one that design decides. Is there no meaningful human part? The guidance asks what happens behind the button.

Picture two screens. On the left, the reviewer sees the relevant data, before the result is applied. There's time, there's training, and there's authority. The result can really change. And that's true for each decision.

On the right, there's only a score. The result is accepted by routine. And there's no realistic way to say no. It looks human, and it's a rubber stamp.

**CHALLENGER:** We check a sample every week. Doesn't that count?

**MEI:** It's useful for quality. But in the ICO's view, it doesn't turn the unchecked decisions into human ones. Nor do the people who designed the system.

A target of two hundred approvals in an hour is a design problem too. That's eighteen seconds each, including the sigh.

### Repairing the screen

**MEI:** Back to our reviewer. The team had added that human step because they wanted to show that a person was involved.

That wasn't enough. So they removed the button. Now each case opens on its own, with its data and its reasons. They cut the daily number. And they count how often a reviewer disagrees.

## Part 4 (201 words, about 1.3 min)

### Who disappears here?

**MEI:** A process can end with a careful person, and still contain an automated decision near the start. The guidance says that the whole process should be assessed. And later human work doesn't always repair an earlier automated step.

Picture an invented job portal for IT support staff, drawn as a pipe. Applications go in on the left. The system gives each one a score, and removes everybody below sixty. On the right, a manager interviews the rest, and chooses one.

The manager never learns about the people who fell out of the pipe.

The repair? A trained person looks at the low scores before any rejection.

At every filter, every ranking and every threshold, ask the same thing. Who disappears here, and does anybody know?

### A payment plan

**MEI:** Here's a team that asked in time, also invented. They planned a portal that scores requests for a payment plan. A low score would mean refusal, at once.

That can seriously affect somebody's money, and nobody would have looked. So low scores went to a trained reviewer, who saw the full request, and could change the result. Automatic approvals were checked against the same three questions. They stored the reason. And the letter explained how to disagree.

## Part 5 (240 words, about 1.6 min)

### Four safeguards, four functions

**MEI:** If your three answers are yes, Article 22C requires safeguards. There are four, and one single process may cover them all. The functions that I'll suggest are our design ideas.

First, information. The person learns about the decision, the reasons and the options. You could build a clear message with the main reasons.

Second, their view. The person can add facts. That could be a reply form with attachments.

Third, human help. Somebody can really change the result. That could be a review queue, with the full data and an override.

Fourth, the challenge. The person can contest the result. That could be a case, with an owner and a due date.

### Details for the specification

**MEI:** The guidance adds details that belong in your specification.

The message is active. The person shouldn't have to ask whether a system decided. The information comes after each such decision, in addition to the general privacy notice.

The clock is short. A request is answered without undue delay, and within one month at the latest. Complex or repeated requests can take two months more, if the person is told in the first month.

**CHALLENGER:** But our scoring rules are a trade secret.

**MEI:** A company may protect trade secrets and fraud rules. But the person must still learn enough to decide what to do next.

Some results are hard to reverse, and the guidance asks you to plan for that. A short delay before the effect is our own suggestion.

## Part 6 (293 words, about 2.0 min)

### Can you rebuild last month?

**MEI:** Somebody phones about a decision from last month. Can you say why it happened? The guidance recommends systems that can rebuild a decision, for example with an audit trail.

Our suggestion is a short record for each case. The date, the time and the case number. The input values, because the master data may change tomorrow. The version of the model or the rule, and the threshold. The score, and the main reasons. What the reviewer saw and chose. And whether the result was changed, and why.

If reviewers never change a result, ask why. The system may be excellent, or nobody may be looking.

But a decision log is full of personal data. Keep only what you need, limit who can read it, and set a deletion date. Never copy it into a test database without a clear reason and protection.

### The comment box

**MEI:** Some data has stricter limits. It's called special category data. It includes health, ethnic origin, religion and trade union membership.

A significant decision that uses it, even in part, cannot normally be fully automated. There are narrow exceptions, such as explicit consent. The others need a contract with the person, or a basis in law. And in both of those cases, a substantial public interest condition as well.

**CHALLENGER:** We don't have a field for health.

**MEI:** Do you have a comment box? Somebody can write, "I was in hospital", and the model will read it.

There's a new legal ground called "recognised legitimate interest". No significant decision that a machine takes alone can rest on it, with or without health data. Ask your data protection lead to confirm the legal ground before the build starts. Ask about a data protection impact assessment too, a written check of the risks to people. The ICO says that it's a must where a high risk is likely.

## Part 7 (144 words, about 1.0 min)

### Tomorrow morning

**MEI:** Tomorrow morning, choose one system, and write down every score, filter and threshold about people.

Then mark each place where a person can be refused with no review. And read the message that the person receives. Show the result to your data protection lead.

### Close

**MEI:** A button can't take responsibility. A person with time, data and the right to say no can.

The table of functions and the checklist are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The review screen, the job portal and the payment plan were invented. This is general information about UK law, not legal advice, and other countries have other rules. A code of practice is still to come, so check the current ICO pages. A real case needs your data protection lead or a qualified lawyer. The sources are listed in the article on the SCAITECHS website.
