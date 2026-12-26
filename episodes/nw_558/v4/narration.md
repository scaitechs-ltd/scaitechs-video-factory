# UK First: What IT Teams Can and Cannot Do With AI Today: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; ICO = "I C O"; NCSC = "N C S C"; GDPR = "G D P R"; DPIA = "D P I A"; SQL = "sequel". Read at about 150 words a minute.

Spoken words: 1449. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (75 words, about 0.5 min)

### Hook

**NARRATION:** "Are we allowed to use AI for this?" Somebody asks it in the team meeting, and suddenly everybody is very interested in their coffee.

Without an answer, useful work stops. Or it carries on quietly.

**MEI:** I'm Mei, an AI-generated presenter.

In ten minutes, you'll be able to sort your team's AI tasks into three groups: usually possible, check first, and stop. We're looking at the United Kingdom, as we read the rules in December 2026.

## Part 2 (233 words, about 1.6 min)

### The list that doesn't exist

**MEI:** The UK has no general AI Act. A committee of Parliament asked for an AI bill in 2026. By December, the government had not committed to one.

General laws still apply when a team uses AI. Think of data protection, equality, computer misuse, copyright and contract.

We found no general UK ban on AI for everyday IT work. That isn't a permission. And there's no official list that says, "this tool is allowed".

**CHALLENGER:** So who decides, if there's no list?

**MEI:** First, your employer and your client. They can still say no, and that decision comes first. If nobody has given you a rule, ask for one.

Then, look at the task itself. Imagine a simple form with three boxes. What goes into the tool? What does the tool do with the result? And who could be harmed if it's wrong?

The name of the tool isn't one of the boxes.

### The green column

**MEI:** Now the first group. Usually possible, if your employer and client agree.

You see a public error message, and you ask what it means. You need a first draft of a SQL query for an invented table. Or a sentence in the user guide has forty words and no verb.

Work with public or invented content usually brings fewer legal questions. But the terms of the tool still count. And a person must be able to check the result before anybody uses it.

## Part 3 (307 words, about 2.0 min)

### Five requests on one board

**MEI:** The second group is "check first". Picture a board with five cards. They come from one invented IT team, and every card says "use AI".

Card one, explain a public error code. Very little is sensitive. Check the answer.

Card two, suggest code inside a company repository. Who owns that code? Are there secrets in it? Read the contract and the terms of the tool.

Card three, summarise user tickets. That's personal data, so ask the data protection lead.

Card four, rank job applicants. That's a decision about people. Ask legal and HR before you build, not after the demo.

Card five, an agent that edits records. Limit its rights, and keep a log.

Five cards, and five different first steps.

### Tickets are about people

**MEI:** Personal data is information about a person who can be identified. The data protection lead is whoever answers for this subject in your organisation. In a small company, that may be a director or an outside adviser.

The data protection regulator changed on 30 September 2026. The Information Commission took over from the Information Commissioner's Office, the ICO. The guidance is still on the ICO website, so I'll say ICO.

There's also a written risk check, called a data protection impact assessment, or DPIA. UK GDPR requires one when a use of personal data is likely to be high risk for people. The ICO's list of examples includes new technology such as AI, if it's combined with another risk factor.

**CHALLENGER:** It's only a small test. Can't I decide that we don't need the check?

**MEI:** Not alone. Ask the data protection lead. The ICO calls the check good practice, even when the risk looks lower. An older ICO text, from November 2022, expects one in most cases where AI uses personal data.

The same text says that buying the tool doesn't move the responsibility to the supplier.

## Part 4 (293 words, about 2.0 min)

### When the system decides

**MEI:** New UK rules on automated decisions have been in force since 5 February 2026. The ICO published its final guidance on 9 December 2026.

They cover important decisions made with no meaningful human part, for example in recruitment or credit. An IT team can't simply switch such a decision on.

The organisation needs a lawful reason under data protection law. And it needs safeguards. Tell people. Let them give their view. Offer a human review. And let them challenge the result.

The law firm Lewis Silkin reports a concern of the regulator. Many organisations may use such decisions without knowing it, for example to score, rank or prioritise people.

Don't look only for a big system called "decision". Look for a small column called "score".

### An assistant with a master key

**MEI:** An agent is an AI tool that can do things. It sends an email, or it changes a record. Its access rights matter more than its writing style.

Here's why. Text that the tool reads can hide instructions. That's called prompt injection. The National Cyber Security Centre, the NCSC, explained it in December 2025. It says that this may never be fully solved.

Now imagine an invented support agent. It has an administrator account. It reads emails from outside, and it can also change data. Its only protection is one line in the prompt, asking it to behave. And nobody records what it does.

**CHALLENGER:** What would you change first?

**MEI:** The account. Give it its own, with few rights. Then separate reading outside emails from changing data. Put fixed controls outside the AI, so that they can block an action. And log the inputs and the actions.

If the system can't accept the risk that remains, the NCSC suggests that this kind of AI may be the wrong choice.

## Part 5 (215 words, about 1.4 min)

### The red column

**MEI:** The third group is "stop". These lines come from general laws, not from company policy.

Line one, access. The Computer Misuse Act 1990 makes unauthorised access to computer material an offence. If an AI tool finds a weak password, that's a finding. It isn't an invitation.

Line two, finding out who is behind protected data. Section 171 of the Data Protection Act 2018 covers this. Without the consent of the organisation responsible, it can be an offence to re-identify people in de-identified data. There are defences only for the cases that the law lists.

**CHALLENGER:** But we'd only do it to test our security.

**MEI:** Security testing has its own strict conditions. Take advice before you start, not after.

Line three, automated decisions with very sensitive data. Health data is one example. The law restricts important decisions that use it and are made only by a system. The few exceptions, such as explicit consent, have conditions of their own. And Lewis Silkin notes that consent is hard to rely on at work.

Line four, discrimination. In England, Wales and Scotland, the Equality Act 2010 can also apply when software helped to produce a discriminatory result. Northern Ireland has its own equality laws.

If a task comes near one of these lines, stop, and ask a qualified adviser.

## Part 6 (200 words, about 1.3 min)

### Two teams, two mornings

**MEI:** Here are two invented teams.

The first one runs a service desk. They add an AI score to the queue, and call it a small technical change. It reads old tickets, with notes about sick leave. Some users move to the end of the queue. So the team switches it off, and calls the data protection lead. From then on, business impact sets the order, not the person.

The second team has slow reports. The manager and the client agree first. The team copies the table structure, changes the names, and uses no real rows. A developer tests every suggestion on a test database. And the manager writes down the tool, the purpose, and the person who checks.

### Coming, and across the border

**MEI:** A law tells the ICO to write a code of practice for AI and automated decisions. The law firm Lewis Silkin reports that the final code is planned for the first half of 2028. We didn't find that date on the official pages that we read, and plans like this can move.

And if your project has users in the EU, check early. The EU has its own AI Act. It can also reach a company outside the EU, for example when the result of its AI system is used there.

## Part 7 (126 words, about 0.8 min)

### Tomorrow morning

**MEI:** Tomorrow morning, take one sheet of paper, and write down the AI tools your team already uses.

Then bring it to the next meeting, and ask two things. What can each tool open or change? And who checks the result, by name?

"Somebody" isn't a name.

### Close

**MEI:** The next time that question comes up, nobody needs to study their coffee. You'll ask three questions back, and point at a column.

The three groups and the checklist are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The teams, the five cards and the support agent were invented. This is general information, not legal advice. Some ICO pages are under review, so check the current pages. The sources are listed in the article on the SCAITECHS website.
