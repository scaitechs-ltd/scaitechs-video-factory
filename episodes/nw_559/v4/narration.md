# Personal Data in Prompts, Logs and Test Systems: The UK View: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; ICO = "I C O"; NCSC = "N C S C"; GDPR = "G D P R"; DPIA = "D P I A"; SQL = "sequel". Read at about 150 words a minute.

Spoken words: 1447. Estimated runtime at 150 wpm: 9:39 plus a 20 s end card.

## Part 1 (93 words, about 0.6 min)

### Hook

**NARRATION:** In 2016, a UK retailer told its customers about a data breach. Up to 794,000 people may have been affected. The data came from a test version of its website.

**MEI:** I'm Mei, an AI-generated presenter.

That case is real. After ten minutes, you'll be able to find the forgotten copies of personal data in three places: prompts, logs and test systems. You'll know how to work with less real data, and what to do when some is in the wrong place.

This is the UK view, as we read it in December 2026.

## Part 2 (261 words, about 1.7 min)

### The travels of one fault report

**MEI:** Let's follow an invented fault report. It holds a name, a phone number, a room and a note.

It starts in one table, with access rights and backups. Then somebody refreshes the test system. Now the report lives there too, with weaker control. An error happens, and the name appears in a log line. Finally, a colleague copies a piece of that log into an AI prompt.

We'd like one owner and one deletion date. We have four copies, and nobody who knows them all. And the law sees personal data, four times.

### The name is gone, the person isn't

**CHALLENGER:** We remove the names. Isn't that enough?

**MEI:** Often not. Anonymous means that people can no longer be identified. Pseudonymised means that a code replaces the name, and extra information can lead back to the person.

The UK data protection regulator is now the Information Commission. It took over from the Information Commissioner's Office, the ICO, on 30 September 2026. Its guidance is still on the ICO website, so I'll say ICO.

The ICO says that pseudonymised data is still personal data for whoever holds that extra information. For somebody without it, the answer can be different. That's a question for your data protection lead. It isn't a reason to share the file.

The user ID can lead to a name in another table. The file name can hold a surname. The room and the time can be enough, if only one person worked there that night.

Then there's the note field. A script can clear a phone column in a second. It can't know what somebody typed in a note.

## Part 3 (230 words, about 1.5 min)

### What the question really needs

**MEI:** First place, the prompt. Two ideas from Article 5 of the UK GDPR help.

Data minimisation. Use only the personal data that you need for the purpose. And purpose limitation. Data collected for one reason isn't free for every other reason.

Somebody gave you a phone number so that an engineer could call. Would that person expect to find it in an AI tool?

Most technical questions need no person at all. You want to improve a query? Don't send ten real rows. Send the table structure, and some invented rows.

Read an error line before you paste it, because it can hold a name, a server address or a password. And a table structure can be confidential too. Check that your employer or client agrees.

**CHALLENGER:** And if I really need the real records?

**MEI:** Then it's no longer a quick question. It's a small project, with an approved tool, a contract and the data protection lead.

A new use of old data also needs a lawful reason. The ICO lists points to weigh, such as the link between the old and new purpose, and the effect on people. That list isn't a permission. And the organisation decides, not one engineer.

Ask where the supplier is, too. UK GDPR has extra rules when personal data goes to a separate organisation outside the UK. Remote access can count too, the ICO explains.

## Part 4 (239 words, about 1.6 min)

### The log that remembers everybody

**MEI:** Second place, the log. Two good aims pull in different directions.

The National Cyber Security Centre, the NCSC, wrote about this in December 2025. Teams who build AI systems should log enough to notice an attack. That may include the full input and output of the AI.

But a full log of prompts can also become a large collection of personal data. You wanted a smoke detector, and you've built a diary.

So draw three columns. This is our starting point, not an official list.

Keep the time, the tool, the action, the result and the failed calls. Limit the full prompts and answers. Few readers, and short storage. And keep out passwords and keys, health details, and whole records that somebody copied for convenience.

A user ID in a log can be personal data as well. So tell the people who use the tool what is logged, and why.

**CHALLENGER:** How many days may I keep it?

**MEI:** The ICO's guide to the principles gives no fixed number. Your organisation sets a period that fits the purpose, and can explain it.

Here's a pattern. "We keep prompt logs for thirty days to investigate faults, then a job deletes them." The thirty days are invented, and they aren't a safe limit. But the sentence is clearer than "we keep everything".

The guide says that offline copies still count. If data is deleted from the live system, the backups need attention too.

## Part 5 (263 words, about 1.8 min)

### Invented people are better testers

**MEI:** Third place, the test system. In the ICO pages that we read, we found no separate rule for test databases. The general principles apply. Another page may say more, so please check. Ask also whether your test needs a DPIA, a written check of the risks to people.

Start with invented data. A script makes it, and no real person is in it. It's often too clean, so add a very long name, an empty date, some accents, and the same record twice.

The next choice is a masked copy, with fields replaced and free text removed. The full live copy comes last. It's the most realistic, and the worst for privacy. That's our own ranking, so check each case.

### Mask on the way, not on arrival

**MEI:** A masking script that runs in the test system comes too late. The real data is already there.

Run it in a protected step between the two systems. Never on the live system. It overwrites every row, and only a backup can bring the old values back.

The article has a short sample for SQL SERVER. It replaces the names and emails, and empties the phones and notes.

**CHALLENGER:** And then it's anonymous?

**MEI:** No. The record number still leads back to the person in the live system. Attachments, history tables and other columns can still hold real names. The area in between holds real data too, so protect and empty it. Test the script, and ask your data protection lead to look at the result.

Check the outgoing email too. If real addresses are still there, a test run can write to real people.

## Part 6 (242 words, about 1.6 min)

### A real case

**MEI:** Back to the case from the beginning. The retailer was Kiddicare, and it told its customers in May 2016. The test version of its website was created in November 2015.

Names, addresses, emails and phone numbers were involved. The company said that no payment details were included. It reported the case to the ICO, apologised, and said that it had increased security.

New Zealand's privacy regulator uses this case in its advice. Make invented data where possible, and mask real data if you can't avoid it.

A test copy can hurt the same people as the live system.

### When you find it

**MEI:** A personal data breach is wider than a hack. In the ICO guide, it also covers accidental loss, and disclosure to the wrong person.

Stop the sharing. Tell the data protection lead at once. Write down what, when and who. Don't delete evidence before the lead has seen it. And later, fix the cause.

**CHALLENGER:** Do we have to report every little thing?

**MEI:** The lead decides that, not the engineer alone. If a report to the ICO is needed, the limit is seventy-two hours from becoming aware. The ICO guide says that no report is needed when a risk to people is unlikely. But the organisation still records the breach, and its reasons.

If a high risk to people is likely, the organisation also tells those people, without undue delay. And if a supplier has the problem, the supplier tells its customer, without undue delay.

## Part 7 (119 words, about 0.8 min)

### Tomorrow morning

**MEI:** Tomorrow morning, open one log file that you're allowed to open. Search it for a name. Yours will do.

Next, ask where the rows in your test database came from. And find the deletion date of your prompt logs.

### Close

**MEI:** Most teams protect the live database well. Go and look for its quiet cousins.

The checklist and the sample script are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The fault report and the thirty days were invented. The Kiddicare case is real. This is general information about UK rules, not legal advice. Other countries have their own laws, and some ICO pages are under review, so check the current pages. All the sources are in the article.
