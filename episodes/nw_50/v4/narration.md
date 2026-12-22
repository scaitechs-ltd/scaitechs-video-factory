# Retention, GDPR Erasure and Legal Hold in a Maximo Archive: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: practice directions, S three and gov dot UK are written as spoken; SCAITECHS = "Sky Tecks"; GDPR = "G D P R"; ICO = "I C O"; SQL = "sequel". Legal statements follow the reviewed article word for word where possible: do not shorten their conditions. Read at about 150 words a minute.

Spoken words: 1476. Estimated runtime at 150 wpm: 9:50 plus a 20 s end card.

## Part 1 (88 words, about 0.6 min)

### Hook

**NARRATION:** How many years must you keep a work order in the United Kingdom? No law gives one period for work orders. And the UK GDPR gives no number of years at all.

Your organisation chooses the period, writes the reason, and reviews it.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not legal advice, and the sources are in the article.

You'll get three rules that pull in different directions, one way to make them agree, and a yearly review that you could explain to a regulator.

## Part 2 (267 words, about 1.8 min)

### Three rules, one decision

**MARK:** An archive never forgets. That's its job, and that's its weakness. Old work orders contain names, phone numbers, hours worked, and free text about people.

Three rules meet in there.

Retention says: delete when the period ends.

Erasure says: a person asks, so check now.

Legal hold says: don't delete anything while a case is open.

Each one is reasonable. Put them in the same room, and they argue. Your job is to give each record one answer, with one reason, in writing.

### What the texts say

**MARK:** So let's hear the texts. This is the United Kingdom, as published on legislation dot gov dot UK.

The UK GDPR comes from a European regulation of 2016. Article five says personal data is kept no longer than necessary for its purpose.

Article seventeen gives a right to erasure in listed cases, with listed exceptions.

Articles twelve and twelve A say you answer within one month. That can be extended by two months for complex or many requests.

Article twelve A is new. It came with the Data Use and Access Act 2025, and it's been in force since the fifth of February 2026.

It says when the month starts. That's the latest of three moments: the request itself, the proof of identity that you asked for, and any fee.

The regulator changed too. On the thirtieth of September 2026, the Information Commission took over from the Information Commissioner's Office, the ICO, with the same role and powers. That's from gov dot UK. The guidance is still on the ICO website and is being updated, so read the current page, not an old copy.

## Part 3 (270 words, about 1.8 min)

### Where six years comes from

**CHALLENGER:** Everybody says six years. Isn't that the rule?

**MARK:** It's a real number, from a real law, that people stretch over everything.

The Limitation Act 1980, for England and Wales, sets basic time limits in sections five, eight and eleven. Six years for a simple contract. Twelve for a specialty, such as a deed. Three for personal injury.

But the Act has exceptions and later start dates. For personal injury, for example, the three years can run from the date when the person knew. So the basic figure is a starting point for a lawyer, not an answer. Scotland and Northern Ireland have their own rules on time limits.

There's a second six. For companies, gov dot UK says accounting records are kept for six years from the end of the last company financial year they relate to.

It lists cases that need longer, such as equipment that's expected to last more than six years. In an asset system, that's a common case.

And certain safety records have a period in a specific law. For lifting equipment, pressure systems, water hygiene and asbestos, a competent person should check the regulation and the current guidance.

### A period has three parts

**MARK:** So don't set one period for the database. Set a period for each category. It needs three parts.

A category. A start date. And an action at the end: delete, or make anonymous.

The start date causes most of the errors. Six years from the work order, from the end of the contract, and from the disposal of the asset are three different dates.

"Six years" without a start date isn't a rule. It's half a sentence.

## Part 4 (178 words, about 1.2 min)

### One yearly review

**MARK:** Here's what it looks like when it works. The archive is invented, and so are the numbers.

It has one hundred and ninety-four thousand records, in nine batches. On the thirty-first of December 2026, the owner runs the yearly review.

One hundred and sixty-two thousand records have reached their date. They're ready for review.

Twelve thousand have reached it too, but a legal hold covers them.

Fifteen thousand are still in their period.

And five thousand photos have no rule at all. There's always a box of photos.

So what happens? The owners approve the hundred and sixty-two thousand, batch by batch. The twelve thousand stay. The photos get a rule and an owner before anybody touches them.

Notice what didn't happen. Nothing was deleted because a query said so. The query proposes. A person decides.

The order inside that query matters. The hold is checked first, so it wins over every other rule. And an unknown value never leads to deletion. No rule? Ask. No date? Ask. The SQL is in the article, tested with invented data.

## Part 5 (265 words, about 1.8 min)

### Somebody asks to be erased

**MARK:** Now a former engineer writes to you and asks for erasure.

The right isn't absolute. Article seventeen lists exceptions, including a legal obligation to keep the data, and legal claims. Each request needs its own decision, by the person responsible for data protection.

The technical question is simpler. Where is this person?

In Maximo, a person sits in many columns. Then come the long descriptions, the work logs and the attachments. Free text needs a search by name, by email and by phone number.

In the article's invented case, one request ends in three answers. Hours worked, with no purpose left: make them anonymous. A job that still has value: keep the job, remove the name. A record needed for an open claim: keep it until the hold ends. Then explain that in plain words, within the month.

**CHALLENGER:** Can't we just replace the name with a code?

**MARK:** Not if somebody can still link the code to the person. The ICO's guidance calls that pseudonymised data, and it's still personal data. Anonymous means that nobody can reasonably identify the person.

### Deleting for real

**MARK:** And deleting in an archive is more work than it sounds. In a file, you write a clean copy without those rows, check it, and replace the old one. Then you remove the old versions, because the history still contains the rows.

What about backups? The ICO's erasure guidance accepts that data may stay for a time, until it's overwritten on a set schedule. The key issue, it says, is to put that data beyond use in the meantime. Tell people clearly what happens to it.

## Part 6 (263 words, about 1.8 min)

### When a dispute begins

**MARK:** The third rule. "Legal hold" is a working term. The text behind it, in England and Wales, is Practice Direction thirty-one B of the Civil Procedure Rules, on the Ministry of Justice pages, last updated on the first of October 2020.

It says lawyers must tell clients to preserve documents as soon as litigation is contemplated. Not when the claim arrives. When it's contemplated.

That includes electronic documents that a retention policy would delete. Unless the court orders otherwise, it covers multi-track cases, normally the larger ones. The Business and Property Courts have their own text, Practice Direction fifty-seven A D, and it goes further. It speaks of suspending the relevant deletion processes for as long as the proceedings last. In May 2026 the judiciary said a working group is considering a simpler version, so check the current text.

So every hold needs an owner, normally the legal lead. A scope. A date to check it again. And a written release, after which the normal period applies again.

### The mistakes

**MARK:** The big mistake looks like caution. "Let's lock the whole archive for ten years, to be safe."

In Azure, a locked time-based policy can't be deleted or shortened. In Amazon S three, the same is true of compliance mode. If you must erase a record inside it, you have a conflict that you created yourself.

For one asset or one site, use a hold table that every deletion checks. It's precise, and it's easy to end.

The other mistake is one period for everything. It keeps names too long, or evidence too short. Sometimes both.

## Part 7 (145 words, about 1.0 min)

### Tomorrow morning

**MARK:** Tomorrow morning, start with a list. The categories in your archive, with one owner for each.

Next to each, write a period, a start date and a reason. Ask your records manager and a lawyer to check them.

Ask the legal team for open cases before you delete anything.

Then run the review query, and only look. Delete nothing yet.

And rehearse one erasure request with an invented person, from the search to the answer. It's much calmer when the month hasn't started.

### Close

**MARK:** If you keep one thing, keep this. A record should leave your archive because somebody decided, not because somebody forgot. And it should stay for the same reason.

The article on the SCAITECHS website has the retention workbook, the queries and every official source.

**NARRATION:** Thanks for watching. Laws and guidance change, so read the current version, and take your own legal advice.
