# Auditing and Access Reviews in Maximo Application Suite 9.2: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1395. Estimated runtime at 150 wpm: 9:18 plus a 20 s end card.

## Part 1 (82 words, about 0.5 min)

### Hook

**NARRATION:** You can make a list of who has access to Maximo this afternoon. But no one, at any price, can make yesterday's log.

If the recording wasn't on, the answer is gone.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn where Maximo Application Suite nine point two keeps its evidence, what to switch on before you need it, and how to run an access review that managers will really finish.

## Part 2 (172 words, about 1.1 min)

### Two questions, three places

**MEI:** An auditor asks two questions. They sound alike, and they aren't.

Who can do this? That's about access. You answer it with users, groups and rights, on a given date.

Who did that? That's about events. You answer it with logs and change history.

The evidence sits in three places. The first is the identity provider, the service that checks your password. It holds the sign-ins, the refusals and the disabled accounts.

The second is Maximo Manage. It holds the users, the groups, the login records and the history of changes.

The third is the platform underneath, OpenShift. Its logs show who changed the platform itself.

Why does that matter? With single sign-on, a wrong password is refused by the identity provider. Manage may never hear about it. So a report from Manage alone can tell you only half of the story.

And logs disappear. In December 2026, Okta says that it removes its system log data after ninety days. If your review looks back further than that, export it in time.

## Part 3 (182 words, about 1.2 min)

### What the guidance says

**MEI:** So what does the guidance say? In the United Kingdom, three texts are useful.

The National Cyber Security Centre published its Ten Steps guidance on identity and access on the eleventh of May 2021. It talks about rights that nobody needs, and a process for people who join, move and leave.

The Information Commissioner's Office has a toolkit for data protection audits. It says to review access regularly, and to remove leavers in good time. In December 2026, that page is under review, after the Data Use and Access Act of the nineteenth of June 2025. So note the date of the version you read.

And there's an international standard for information security, I S O twenty-seven thousand and one, from 2022, amended in 2024. Its control five point eighteen covers giving, reviewing, changing and removing access. It's voluntary, unless a contract or a rule asks for it.

The first two are guidance. And none of the three was written for Maximo. How often you review, and how long you keep the evidence, is for your organisation and its advisers to decide.

## Part 4 (252 words, about 1.7 min)

### What each record can prove

**MEI:** So let's see what Maximo can record.

Login tracking shows who signed in to Manage, and when. In Maximo seven point six, you had to enable it. In Manage it's on by default, and IBM says you can no longer switch it off, because it also serves licence tracking. What it records with single sign-on, confirm on your own system.

There's a small trap in the results. The value "success" doesn't mean a good sign-in. It means a good electronic signature. A good sign-in is called "login".

Status history shows who changed the status of a record. It says nothing about the other fields.

For those, you need electronic audit. It writes each change of a chosen object into a second table. You switch it on in Database Configuration, for the object and for each field you care about. And it only knows what happened after you switched it on.

**CHALLENGER:** Then why not audit everything?

**MEI:** Because audit tables grow for ever, unless somebody plans when to delete. Audit few things, and choose them well. For access, start with the tables for users, groups, membership, application rights, sites and data restrictions. Six objects.

Two warnings. IBM describes a record that's written when a user saves. So don't expect a change made directly in the database to leave a line.

And test the new administration pages. Change one test user in the suite pages, not only in Manage. Did a line arrive in the audit table? Whose name does it carry? Don't assume. Look.

## Part 5 (206 words, about 1.4 min)

### Four short lists

**MEI:** Now the review itself. It usually fails at a familiar moment: a manager opens a spreadsheet with three thousand rows of codes, and closes it again.

So prepare four short lists first.

Leavers. The account is active, but the person isn't. Start here, because every line is a clear action.

Sleepers. Accounts that nobody has used for a long time.

Conflicts. One person holds two rights that shouldn't go together, such as creating a purchase requisition and changing the status of a purchase order.

And machines. Integration users and shared accounts, which no manager would recognise. Those go to the owner of each interface.

Be kind with the conflicts. It's a list of questions, not a list of guilty people. An approval limit or a workflow may already stop the misuse. If so, write that down as an accepted exception, with an end date.

### A question managers can answer

**MEI:** Then change what the manager sees. Don't send a group code. Send a sentence: this person can approve and close work orders.

Don't send everybody. Send their own team.

And change what silence means. If no answer counts as yes, the review confirms every mistake, very politely. Make silence mean "not confirmed", and agree beforehand what happens to that access, and when.

## Part 6 (208 words, about 1.4 min)

### Four weeks, four hundred and twenty accounts

**MEI:** Here's an invented example. An organisation has four hundred and twenty active accounts and twelve managers. That's thirty-five accounts each.

At two minutes an account, one manager needs seventy minutes. All twelve together, fourteen hours. That's a review people can finish.

The plan takes four weeks. In the first three days, you prepare the lists. Then the managers decide, and administrators make the changes. A second person checks the result in the system. And in the last two days, you sign and file the evidence.

What did they find? Three hundred and fifty-one accounts were confirmed. Thirty-three were changed. Thirty-six were removed.

So sixty-nine accounts weren't right. About one in six.

The removed accounts may also lower your licence need, depending on how your users are entitled. A pleasant side effect, but check it.

### The change that was never made

**CHALLENGER:** We already do this every year. What could go wrong?

**MEI:** Another invented story. A review looked perfect on paper. Six months later, an auditor picked ten accounts marked as removed. Three were still active.

What happened? The tickets were closed when the request was sent. Nobody looked in the system afterwards.

So now a second person exports the accounts again, after the changes. The review closes only when the two exports show the difference.

## Part 7 (127 words, about 0.8 min)

### Evidence that lasts

**MEI:** A year from now, somebody will look for a chain. The list, the decision, the change and the check.

So keep the first extract, with its date and the query that made it. Keep the name of each reviewer, and the day they decided. Keep the ticket for each change, and the second extract. And keep the exceptions, with an owner and an end date.

Store it all where Maximo administrators can't change it alone. They may be wonderful people. They're also in the review.

And remember that this evidence is personal data. Sign-in times describe people's days. Limit who can read the files, and set a date for deletion. Before you use them for anything else, such as measuring working time, ask your data protection contact.

## Part 8 (166 words, about 1.1 min)

### Tomorrow morning

**MEI:** Tomorrow morning, do two small things.

First, run the query for leavers: active accounts whose person record isn't active. It only reads, and it's short. The answer may be zero. It may not.

Second, check whether electronic audit is on for those six objects. If it's off, test it on a copy, then plan the change like any other. Every day you wait is a day you can't get back.

And if your groups are old and confusing, clean them first. A review of a hundred and forty-eight confusing groups gives you a hundred and forty-eight confusing answers.

### Close

**MEI:** A good review isn't the one with the most signatures. It's the one where somebody went back and looked.

The queries and the Excel pack for your decisions are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The examples were invented and the sources were checked in December 2026. Confirm the details on your own release, and take advice on the rules that apply to you.
