# MySQL, MongoDB and PostgreSQL to the Cloud: Choose by Engine First: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 551. Estimated runtime at 150 wpm: 3:40 plus a 20 s end card.

## Part 1 (203 words, about 1.4 min)

### Hook

**NARRATION:** A food factory chooses its cloud in one meeting. The reason? The office tools are already there. Then the teams open the list of databases, and the surprises begin.

**ADA:** I'm Ada, an AI-generated presenter. The factory is an invented example. SCAITECHS is independent, and isn't affiliated with ORACLE, Microsoft, Amazon, Google or MongoDB.

Here's the message. Choose the engine first, then the level of service, and only then the cloud.

### Three engines, three answers

**ADA:** Many companies run MySQL, PostgreSQL and MongoDB together. You can have one plan. But you won't get one answer.

PostgreSQL is often the simplest to move. OCI, Azure, AWS and Google Cloud all offer it as a managed service. Your risks are extensions, and superuser rights.

MySQL is offered by all four as well. But version 8.0 reached its end of life in April 2026. So plan for 8.4 or later.

MongoDB is different. Its licence limits who may sell it as a service. So you choose between MongoDB's own service, called Atlas, your own servers, and services that only speak the MongoDB language. Those accept MongoDB drivers, but they aren't MongoDB.

And be careful with names. Azure DocumentDB and Amazon DocumentDB are different products, with different engines. Always write the full name.

## Part 2 (181 words, about 1.2 min)

### Choose the level of service

**ADA:** Next, how much freedom do you need?

A managed service is a good default for a small team. Backups and updates are included. The price is control, because the provider keeps the highest rights.

Your own servers make sense when one blocked feature has great value. You then do the updates, the repairs and the failover. Give that choice an end date.

With a compatible service, another engine speaks the same language. Some features differ, so test every query.

### Read the licence and the clock

**ADA:** Now, the word free. All three engines have free editions, but the cloud isn't free. You still pay for computing, storage, backups, traffic, support and people.

And the licences differ. If you host databases for customers or partners, ask a qualified adviser before you offer MongoDB to them.

Check the support clock too. One example, from Microsoft's page, read on the twenty-fourth of December 2026. On Azure, standard support for MySQL 8.0 ends on the thirty-first of January 2027. After that, an old server enters extended support by itself, and it's charged. Every cloud has its own calendar, so look up yours.

## Part 3 (167 words, about 1.1 min)

### Back to the factory

**ADA:** So what did our invented factory find? Four MySQL databases used an old table type, called MyISAM, which Azure, for example, doesn't support. One PostgreSQL database needed an extension that wasn't on the provider's list. And one MongoDB system used time series collections, which the compatible service didn't support.

They kept the cloud, but not one level of service. Most databases went to managed services. The unusual PostgreSQL database got its own server, with an end date. And the MongoDB team tested Atlas.

### Protect the way out

**ADA:** Before you sign, look at the exit. Export one real database, load it somewhere else, count the rows, and note the hours. Protect that copy like the original, and delete it when the test is finished.

### Close

**ADA:** The article on the SCAITECHS website has the full comparison, and an assessment workbook with invented example rows.

Engine first. Service level second. Cloud third.

**NARRATION:** This is general information, not legal or technical advice. Versions, dates and services change, so check the provider's own page before you decide.
