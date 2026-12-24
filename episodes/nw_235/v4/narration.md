# Supplier Access to Maximo: Give Contractors What They Need and Take It Back in Time: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); SQL = "sequel" (built in); DB2 = "D B two" (built in). Read at about 150 words a minute.

Spoken words: 1343. Estimated runtime at 150 wpm: 8:57 plus a 20 s end card.

## Part 1: Hook (86 words, about 0.6 min)

### Hook

**NARRATION:** The contract ended in March. In September, one of the supplier's accounts opened a work order. Its name was Lift zero one, and several people knew the password.

**MARK:** I'm Mark, an AI-generated presenter. This is general information, not advice, and the sources are in the article.

Today: how to give contractors what they need in Maximo, and take it back in time. You'll get four limits for every account, one test that's easy to forget, and a plan for the last sixty days of a contract.

## Part 2: Why suppliers are different (164 words, about 1.1 min)

### Nobody tells you

**MARK:** Imagine it. A lift company works on your sites for three years. Twelve of its engineers get a Maximo account. Then the contract goes to somebody else. There's a handover meeting, a final invoice, and a friendly goodbye.

When one of your own employees leaves, a personnel department reports it. When a supplier's engineer leaves the supplier, nobody reports it to you. That's the real difference. It's why these accounts need their own rules.

So who opened that work order in September? Perhaps it was a mistake. Perhaps it was a person who now works for a competitor. With a shared account, you can't tell.

### Do they need an account?

**MARK:** First, ask if they need an account at all. It costs a licence, support and attention.

For a few jobs each month, send the job by email, and somebody types in the result. For many jobs on a long contract, connect the two systems. For daily work on your sites, named accounts make sense. That's what we'll build now.

## Part 3: Four limits (150 words, about 1.0 min)

### Person, place, function, time

**MARK:** Four limits, for every supplier account.

Person. One account, for one named human being, with a second factor at sign-in, which means a second proof of identity. A shared account destroys your history. You can no longer say who closed the safety check.

Place. Only the sites in the contract.

Function. Only the actions of the job. A field engineer normally needs to see assigned work, write time and notes, add a photo, and change a few statuses. Not purchase prices. Not other people's labour rates.

Time. An end date that comes from the contract. If the contract is extended, somebody extends the accounts too. That small effort is the control.

**CHALLENGER:** Can't I just copy our own technicians' group? It already works.

**MARK:** It works because it has collected rights for years. Copy it, and your supplier inherits every favour the service desk ever granted. Build the supplier group from zero.

## Part 4: Only their own work (260 words, about 1.7 min)

### Two competitors, one building

**MARK:** Sites are often not enough. Two suppliers can work in the same building, and they may be competitors.

For this, Maximo has data restrictions in the security group. A restriction adds a condition, so people see only the rows that match it. In our example, a work order appears only if its vendor is the company of the person who signed in. That means you must fill in the vendor, on the work order and on the labour record.

The condition is in the article, and it's a starting point. We have not run it on every release. How your version accepts the vendor field is something to confirm, with a test or with IBM.

### What breaks it

**MARK:** Four things decide if it works.

A work order with no vendor disappears for the supplier. That's safe, but expect a phone call.

Tasks sit behind a separate object, so check tasks, work logs and attachments separately.

A person who also belongs to a wider group may see more than you expect.

And there are side doors. A report, a Power BI data set or a direct SQL query reads the database in its own way. The restriction may not apply there.

### Test like the supplier

**MARK:** So here's the test that's easy to forget. Sign in with a test account of supplier A. Search for a work order of supplier B, by its exact number. Then try again in a report, through an attachment link, and on the mobile device.

"It isn't in the list" is not proof. It may only mean that nobody asked for it by name.

## Part 5: The technical supplier (121 words, about 0.8 min)

### Stricter rules

**MARK:** One kind of supplier is different. The company that supports Maximo itself. Its people may have administrator rights, access to the database, or access to OpenShift. They may be able to see everything, and even to change the logs.

For them, no permanent administrator rights. The right is raised for one ticket, the system owner approves it each time, and a separate log records the session.

If your identity system can't raise a right for a few hours, use a simple rule. The account is disabled, and the service desk enables it for one ticket number.

**CHALLENGER:** And at three in the morning, when everything's down?

**MARK:** Keep one emergency route for the night. The next morning, check who used it, and why.

## Part 6: Taking it back (224 words, about 1.5 min)

### The last sixty days

**MARK:** Taking access back is a process, not a click. Picture the last sixty days of the contract. Adapt the days to your own.

In the first ten days, list the supplier's accounts, keys and devices. Then, up to day forty-five, agree who finishes the open work, and move it. After that, remove the rights that are no longer needed. On day sixty, disable everything, and test one of the accounts yourself.

Disable. Don't delete, not on the same day. The name is on closed work orders, and you need that history. IBM has a support page on what happens in Manage when a user is deleted in the suite. Read it for your version first.

And remember what isn't an account. Interface keys. Shared mailboxes. A supplier's phone number in an escalation message. A mobile device with offline data, which stays there until somebody cleans it.

### Find the ones that stayed

**MARK:** What about the accounts you've already forgotten? The article has a read-only query, written for DB2, with notes for other databases. It lists active users whose company has no running, approved contract.

Treat the result as a list of questions. A contract without an end date appears there too. And the query sees only people with a labour record that names a vendor. If a supplier's people have no such link, they're invisible. That's a finding in itself.

## Part 7: Eighty-four accounts (231 words, about 1.5 min)

### One question for each name

**MARK:** Let's put numbers on it. This example is invented.

A facilities team has eighty-four active accounts, for the people of five suppliers. It sends each supplier manager a list, with one question beside every name. Does this person still work for you, on this contract?

Fifty-two, yes. Fourteen people have left the supplier. Eleven accounts are shared, or nobody knows the name. Seven belong to a contract that has ended.

So thirty-two of the eighty-four, that's thirty-eight per cent, had no good reason to be open as they were.

The team disables all thirty-two, and creates nine new, named accounts to replace the shared ones. It ends with sixty-one accounts. Each has a human being, a contract and an end date.

The work took the team six hours, and each supplier manager about half an hour. Fewer accounts can also mean fewer AppPoints. Whether a disabled user stops counting at once is to confirm with IBM.

### The helpful extra group

**MARK:** Then comes the slow leak. In another invented case, a supplier's engineer couldn't print a report. The service desk added the account to the technicians' group. The report worked. So did the full list of assets, sites and contacts.

Nobody was careless. The request asked for a report, and nobody asked what else was in the group. Now supplier accounts may join only supplier groups. Every other request goes to the owner of the contract.

## Part 8: Tomorrow morning (107 words, about 0.7 min)

### Action and close

**MARK:** Tomorrow morning, choose one supplier. Send its manager the list of names, with that one question. You'll have your first answers before you've designed anything.

Then talk to whoever writes your contracts. The best control costs one paragraph, at the moment when the supplier still wants to sign. Named people only. A leaver reported within one working day. The list confirmed every quarter. And on the last day, all access ends. Your legal adviser writes the clause.

The condition, the query and the points for the contract are in the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. Say the friendly goodbye. Then disable the account.
