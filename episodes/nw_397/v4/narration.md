# The Data Owner's Job After the Project Ends: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; UK = "U K"; FM = "F M". Read at about 150 words a minute.

Spoken words: 1458. Estimated runtime at 150 wpm: 9:43 plus a 20 s end card.

## Part 1 (103 words, about 0.7 min)
### Hook

**NARRATION:** In one month, a field called criticality was changed twenty times. Engineering decides that field. But fourteen of the twenty changes came from another team.

There was a data owner, of course. The name was on a slide.

**ADA:** I'm Ada, an AI-generated presenter.

Many people are named as data owner, and few are told what to do on Monday. This film is about Monday.

You'll learn what an owner decides, how several teams can share one record, a review of about thirty minutes a month, and what to do when the owner leaves. It's general information, and the sources are in the article.

## Part 2 (230 words, about 1.5 min)
### Decide, don't type

**ADA:** During a project, data owners sign rules and approve loads. Then the project closes, and the questions go to whoever answers the phone.

So let's say what the role is. A data owner decides what a piece of data must mean, and how good it must be. That person needs three things: a clear area, the authority to say no, and some time in the calendar.

The owner decides the allowed values. The owner says how good is good enough, settles conflicts between teams, and approves who may change the data.

The owner doesn't type every record, repair the system, or answer every user's question.

That daily work usually belongs to a data steward. A steward is close to the records, and corrects, asks and reports. In a small team, one person may do both. It still helps to know which hat that person is wearing.

### Ask one level lower

**ADA:** Now try a hard question. Who owns the assets?

It's hard because an asset record serves several teams. The site team knows where the pump is. Engineering knows how important it is. Finance knows what it cost. They're all right, and they all use the same record.

So ask about the field, not the record. In our invented example, the site team decides the location. Engineering decides the criticality and the serial number. Finance decides the purchase cost. The asset team decides the status.

## Part 3 (257 words, about 1.7 min)
### Two rules for the table

**ADA:** Write that down as a small table: who decides, who types, and who is told about changes. Those can be three different groups. For the serial number, engineering decides, but the engineers on site type it in.

Two rules keep the table useful.

First, one team decides each field. With two deciders, the last person to type wins.

Second, one person speaks for the team. Write a name, not only a department. A department doesn't pick up the phone.

And don't do this for every field in the system. Begin with the fields that cause complaints, and the ones that drive money, safety or a date in a contract.

One limit is important here. A data owner is not the legal owner of the data. This table shares work inside one organisation. Who may keep or use the data under a contract is another question.

### When everything becomes critical

**ADA:** Let's go back to those fourteen changes. The case is invented, but the pattern is common.

The site team raised the criticality of fourteen assets in one month. Why? Because critical assets get faster visits. For engineering, critical means something else: a failure stops the building.

So the list of critical assets grew, and the engineers stopped trusting it.

**CHALLENGER:** Isn't it simple? Engineering owns the field, so the site team was wrong.

**ADA:** That answer settles the argument, but not the problem. The site team had a real need, and nowhere to put it.

One field was answering two questions. How bad is a failure? And how fast do we want a visit?

## Part 4 (220 words, about 1.5 min)
### Four questions instead of rank

**ADA:** In that case, engineering keeps the criticality. The site team gets its own field for a temporary faster response, with an end date. Nobody has to win.

You can settle most conflicts like this with four questions. What does each team do with the value? Is it one question, or two? If it's really one, which team has the best evidence? And who must be told, and from which date?

The second question is the one that people often miss.

If the owner can't settle it, one named manager decides. Agree on that name before the first conflict, when everybody is still friendly.

### Half an hour a month

**ADA:** An owner without a routine sees the data only when it fails. For most lists, a short monthly review is enough. The steward prepares it, and the owner decides.

Look at the quality first: the agreed limit, and the trend. Then look at who changed the owned fields. Go through the questions that have been open for more than two weeks. Take the requests for new values or fields. And check which reviews and deputies are due.

Finish with written decisions, even if the decision is "no change".

If there's nothing to decide for three months, meet every quarter instead. But if the list never gets shorter, that's a signal. The owner needs help, or more authority.

## Part 5 (249 words, about 1.7 min)
### A promise and a history

**ADA:** A table of owners is a promise. The history of changes shows whether people keep it.

So store the table where a query can read it. If your system records changes to important fields, export one month: the field, the team and the date. Leave the names of people out. Then compare the two.

Our invented month has a hundred and eighteen changes. Criticality was changed twenty times, and fourteen of those came from another team. That's seventy per cent. Location was changed fifty times, nine by another team. That's eighteen per cent.

Purchase cost, serial number and status had no changes from outside. And the end date of the warranty was changed four times, but it isn't in the table at all. Nobody owns it.

**CHALLENGER:** So nine people broke the rule on location?

**ADA:** Nine changes, not nine people. And a change by another team is a question, not an offence. In this example, the helpdesk may correct a location during a call, and everybody agreed to that. So the table is wrong, and the helpdesk belongs in it.

Use teams in this report, not names, because the aim is to repair a rule, not to watch individuals. In a team of one or two, even the team name points to a person, so join small teams together.

Before you start, tell people about the report, and ask the person responsible for data protection. Look at one person's changes only when there's a reason, and follow your organisation's policy.

## Part 6 (230 words, about 1.5 min)
### Talk first, lock later

**ADA:** When you find a real gap, close it in the right order. Agree on the rule. Tell people. Only then restrict the field. If you lock a field without warning, people write their notes in the wrong places.

### The day the owner leaves

**ADA:** Ownership is often lost without any decision. Someone changes job, and the name stays in the table.

A second query in the article finds fields with no owner, no deputy, no review date, or a late review. In our example it finds three. It shows only the first problem of each field, so run it again after a correction.

It can't know that a named person has left. Compare the names with the current staff list, or ask each team once a quarter.

The queries were tested in SQLite and DuckDB, on invented data, not on a live maintenance system. Your history of changes will have other names, and may not include every field.

The next owner should receive more than a title. Hand over the list of fields, the decisions of the last two years with their reasons, and the open questions. Add the quality limits, the names of the steward and the deputy, and the date of the next review.

And until there's a new name, the manager of the team is the owner. Write that rule down once, and no field in the table is ever without a decider.

## Part 7 (169 words, about 1.1 min)
### One field tomorrow

**ADA:** People accept this role more easily when its limits are clear. Half a page is enough: what the owner decides alone, and when the owner asks first. For example, an owner may approve corrections of up to a hundred records. Choose a number that your team can check by hand. But the owner asks first before deleting any records or history.

And if nobody has time to own a field, ask the honest question. Does anyone need it?

Tomorrow, choose the one field that causes the most complaints. Write down one team, one name and one deputy. Then put half an hour in that person's calendar.

### Close

**ADA:** A name on a slide is a decoration. A name with a date in the calendar is an owner.

The table, both queries and the handover list are in the article on the SCAITECHS website.

**NARRATION:** The teams, assets and figures in this film were invented. Test the queries on a copy of your own data, and on your own release. Until next time.
