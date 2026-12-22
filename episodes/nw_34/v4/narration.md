# Data Ownership and Mirrored Reporting: What to Ask Before You Copy the Data: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"). ICO = "I C O"; GDPR = "G D P R". Read at about 150 words a minute.

Spoken words: 1543. Estimated runtime at 150 wpm: 10:17 plus a 20 s end card.

## Part 1 (92 words, about 0.6 min)

### Hook

**NARRATION:** Picture this. The contract says all data is deleted within thirty days. The database really is deleted, on day ten. And on day forty-four, a complete copy still exists.

Nobody lied, and nobody made a mistake. Two numbers were never compared.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not legal advice, and the sources are in the article.

You'll get the questions to ask before you copy operational data for reporting. Who decides, which licences to check, and how to make sure that every copy ends when the contract does.

## Part 2 (208 words, about 1.4 min)

### A copy is a second system

**MARK:** It starts sensibly. Reports slow down the maintenance system, so somebody makes a copy. A nightly restore, a data lake, or a mirror, which is a copy that follows the source all the time.

Technically, that's good practice.

But follow one record. It starts in the source application, with its own security. The mirror takes every row. The lake keeps the raw files. The report model holds a selection. And then a reader saves a spreadsheet, on a Friday, called final version two.

One record, five homes. Each may have other administrators, other backups, perhaps another company behind it. And the security rules of the source didn't travel with it.

So every home needs an owner and an end date. If nobody lists the copies, some of them outlive the contract.

### We own the data

**MARK:** At this point somebody says, it's fine, we own the data. Both sides of the table say it, often in the same meeting.

That sentence hides four questions.

Use. Who may read it, and for what?

Rights. Who holds copyright or database right?

People. Who answers for personal data?

And return. Who gets it back, how, and when?

You can have a clear answer to one of these and no answer at all to the other three.

## Part 3 (388 words, about 2.6 min)

### Rights in a database

**MARK:** Let's take the two that surprise people.

First, rights. The United Kingdom has the Copyright and Rights in Databases Regulations 1997. They created a separate database right. It can apply where somebody made a substantial investment in obtaining, checking or presenting the contents.

The first owner is the maker: the person who takes the initiative and the risk of investing. The maker also has to pass a qualification test linked to the UK.

Now picture a client who pays, and a supplier who types in the records. Who's the maker? It may not be obvious. A clear contract clause helps you avoid the debate.

### People in the data

**MARK:** Second, personal data. Under the UK GDPR, the data protection law, what counts is who decides the purposes and the means. That's the controller. A processor acts for the controller. Who owns the server doesn't settle it.

The guidance of the ICO, the UK regulator, lists what the contract between those two needs to include. The list covers subprocessors, and the deletion or return of data at the end.

The names are moving, by the way. On the thirtieth of September 2026, the Information Commission took over from the Information Commissioner's Office. The guidance is still on the ICO website, marked as under review. The law is changing in stages too, through an Act of the UK Parliament, the Data Use and Access Act 2025. In December 2026, the government's page said that most of the data protection parts were already in force. Check it again on the day you sign.

### If you work in the European Union

**MARK:** In the European Union there's another text: Regulation twenty twenty-three, twenty-eight fifty-four, better known as the Data Act. It has applied since the twelfth of September 2025, and one chapter is about switching between providers of data processing services, such as cloud services.

Article twenty-five lists contract terms. A notice period of at most two months. A move of normally at most thirty calendar days. At least thirty more days to retrieve your data. And a clause on full erasure afterwards.

From the twelfth of January 2027, the Act no longer allows charges for switching.

Changes have been proposed, but in October 2026 the European Parliament had not yet agreed its position. Until a change is adopted, the 2023 text applies. Whether the Act covers your service is a question for a lawyer.

## Part 4 (282 words, about 1.9 min)

### Split the data first

**CHALLENGER:** Can't we just write one clause that says the client owns all the data?

**MARK:** You can. It'll feel wonderful until the last month of the contract.

A reporting copy holds five different things. Source records, such as assets and jobs. Derived figures, such as the backlog. Mappings and rules. The report design. And usage logs, which show who opened what.

The one people forget is in the middle: the mappings and rules.

Imagine a client who gets back five years of jobs, every row of them. But not the rule behind the words completed on time. They own the history, and they can't repeat last year's figures.

So settle each kind separately. And ask about new uses as well. A supplier may want to compare clients, or train a model on work descriptions. If the contract is silent, raise it before the copy exists.

### Three licences, not one

**MARK:** Now suppose both parties agree on everything. The copy can still break a vendor's terms.

Check three licences.

The source application. Does reading the data outside it need an entitlement? For Maximo, IBM's published licensing information says that technical means of access outside the user interface require one. What that means for your mirror depends on your agreement. For MRI Evolution and other hosted products, ask the vendor which routes are supported, and what they cost.

The database engine under the copy. A standby that nobody reads and a replica that serves reports can be treated differently. So describe the real use when you ask.

And the reporting tool. Does each reader need a licence, including readers outside your organisation?

Get each answer in writing, with a date. Then ask again at renewal, or when the use changes.

## Part 5 (165 words, about 1.1 min)

### Copy less

**MARK:** Here's the cheapest protection of all. Copy less.

An invented example. A team mirrors a table of jobs, in one afternoon, with every column. Forty of them.

Nine hold personal data: names, phone numbers, emails and free text. How many of the nine did the reports use? Two.

So the published view now leaves out the other seven. Shared reports show a team code, not the engineer's name. And the raw mirror is closed to report authors.

**CHALLENGER:** So the seven columns are gone?

**MARK:** No, and that's a trap. A view hides a column. It doesn't remove it from the mirror below. If the mirror shouldn't hold it at all, exclude it in the replication settings, where the tool allows that.

The article has a read-only query that lists columns whose names suggest personal data. Treat it as a starting point. It'll accuse some innocent asset names. And it won't see what people type into free text. For that, a human has to read a sample.

## Part 6 (177 words, about 1.2 min)

### Plan the last day on the first day

**MARK:** Now back to day forty-four, and that contract with its thirty days. The figures are invented. The sum isn't.

The contract ends. On day five, the report model is deleted. On day ten, the reporting database and the raw files. By day twenty, the last spreadsheets.

Everybody goes home happy.

But the raw files have backups that last fourteen days. Ten plus fourteen is day twenty-four. Still inside the limit.

The database backups last thirty-five days. Ten plus thirty-five is day forty-five.

Fifteen days later than promised. The promise was in a contract, the thirty-five was in a settings page, and the two had never met.

The ICO guidance recognises that immediate deletion from backups may not be possible. It describes safeguards, such as putting the data beyond use until the next deletion cycle.

And you have three honest ways out. Agree a separate limit for backups. Shorten the backup period near the end. Or encrypt each client's data with its own key and destroy the key, if your platform and your lawyer accept that as deletion.

## Part 7 (231 words, about 1.5 min)

### Mistakes, and one good order

**MARK:** Most of the trouble comes from the order. The copy comes first, because it's easy, and the questions come later, because they're not.

Turn it round.

Which decision needs the data? If there's no clear answer, stop there. A copy without a purpose is only a risk.

What's the smallest copy that serves it? And who agreed in writing? That means the client and the vendors.

Then look ahead. Who can read it? What do we hand back, with which rules? And when is the last trace gone?

### Tomorrow morning

**CHALLENGER:** Our copy has been running for three years. Isn't it too late?

**MARK:** It's late, not too late. Tomorrow morning, take one record and follow it. List every home it has, and don't forget the spreadsheets.

Next to each home, write an owner, a deletion day, and how long its backups live. Add the two numbers.

Then open the contract, and look for the promise. If your sum is bigger than the promise, you've found it while there's still time to talk.

### Close

**MARK:** So when somebody says, we own the data, smile and ask: which part, for what use, and until which day?

The article on the SCAITECHS website has the full list of questions, a workbook that does the deletion sum for each copy, and every source.

**NARRATION:** Thanks for watching. These were questions, not legal advice. Your contract and your lawyer give the answers.
