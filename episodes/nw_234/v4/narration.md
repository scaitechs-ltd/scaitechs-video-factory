# Safe Test Data for Maximo: Mask People, Keep the Data Useful: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); ICO = "I C O"; UK = "U K"; DB2 = "D B two" (built in); SQL SERVER = "sequel server" (built in). Read at about 150 words a minute.

Spoken words: 1383. Estimated runtime at 150 wpm: 9:13 plus a 20 s end card.

## Part 1: Hook (82 words, about 0.5 min)

### Hook

**NARRATION:** The search says zero. No personal data found. Then somebody reads four hundred tickets, and one of them says, ask Maria in the blue house.

**ADA:** I'm Ada, an AI-generated presenter. This is general information, not advice, and the sources are in the article.

Today: how to make a copy of Maximo that's safe to test with. You'll learn where people hide in the database, four rules for good invented values, and why the order of the work matters more than the script.

## Part 2: The copy (244 words, about 1.6 min)

### Everything except the protection

**ADA:** Production is watched. It has strict access, backups and an owner. Then somebody copies the database for a test, and all of its people travel with it.

The copy is often open to developers, suppliers and trainers. Old accounts stay active. It's saved again, on a laptop, for a demonstration. The names and phone numbers are exactly as real as in production. The protection stayed at home.

Masking means replacing real personal values with invented ones, so that the application still works. A good test needs a work order with a person on it. It doesn't need to be the right person.

### Two words the regulator separates

**ADA:** Is masked data still personal data? The UK regulator, the ICO, separates two words.

Anonymous information no longer points to a person. Pseudonymised data still can, if somebody has the extra information. And the ICO treats it as personal data in the hands of the organisation that holds that information.

A masked database often belongs to the second group. So masking lowers the risk. It doesn't prove that data protection law no longer applies. Your data protection adviser decides that.

### Copy less, mask, or invent

**ADA:** You have three choices. Copy only a part, which is small and quick, but what you copy is still real. Mask a full copy, which keeps the real volume. Or invent the records, with no real person at all.

Many teams need two. Invented data works well for training and demonstrations. A test before go-live needs real volume, so it needs masking.

## Part 3: Where people hide (205 words, about 1.4 min)

### Five hiding places

**ADA:** Everybody remembers the table called Person. These five are often forgotten.

Tickets keep the phone and email of the caller. Free text holds names inside sentences. Sent messages hold addresses, and whole letters. Audit tables keep the old values, line by line. And attachments are photos, letters and certificates.

Give tickets fixed values. Replace the free text. Empty the sent messages and the audit tables in the copy. And leave the attachments out, or use samples.

### The identifier

**ADA:** Then there's the person identifier. Many organisations build it from a name, J Smith for example, and it appears in many columns. Reporter, lead, supervisor, owner.

If it's only a number, you may keep it. If it shows a name, replace it in every one of those columns, with the same new value. Otherwise the links break. The article has a read-only query that lists the columns Maximo knows about. Columns that a project added without the right definition won't appear, so ask the people who built them.

User names and labour codes are often built from a name as well, and they're not in that list. And if you copy the whole suite, not only the Manage database, its own store of sign-in users may come along too.

## Part 4: Four rules (252 words, about 1.7 min)

### Good invented values

**ADA:** Now, what do you write instead? Four rules.

One. Always the same. One person gets one new name, everywhere.

Two. No way back. Don't keep a table of old and new names. If a project truly needs one, protect it like production. Our script keeps the internal record number, so somebody who can read production can still match the records. That's one reason to say pseudonymised, not anonymous.

Three. The same shape. A phone number still looks like a phone number. And empty stays empty, because the empty case is worth testing.

Four, the most important. It reaches nobody. Use values that are kept free for examples. The domain example dot com is reserved. And in the United Kingdom, the regulator Ofcom has set aside a block of mobile numbers for film and television. If your test system sends a message there, no real person's phone rings.

**CHALLENGER:** Can I just run your script on our test system tonight?

**ADA:** Not tonight. The script writes directly to the database. That's not a supported way to change a Maximo in daily use. So use it only on an isolated copy, with your database administrator, after a backup that you can restore. Never on production.

It's written for DB2, with notes for Oracle and SQL SERVER. We checked its logic on an invented database, not on every release, so test it on yours. And look at auto-commit first. When it's off, nothing is final until you decide. When it's on, every statement is final at once.

## Part 5: The safe order (120 words, about 0.8 min)

### Monday to Thursday

**ADA:** Suppose you restore the copy into the test network on Monday, and mask it on Thursday. The masking is perfect. And real people were open to everyone for days. The copy may also have sent them emails on its first morning.

So the order matters more than the script.

Restore into a closed area, where only the database team can go. Switch off outgoing email, interfaces and scheduled tasks. Mask. Check, with counts and searches. Only then, open it for the testers.

And last, delete the unmasked copy, with its backup and export files. The database log and any text search index can still hold real values too. Delete those as well, or keep them under the rules of production.

## Part 6: Is it clean? (227 words, about 1.5 min)

### Ten thousand rows

**ADA:** How do you know that it worked? This example is invented.

A team copies two thousand, four hundred people and forty-eight thousand tickets. It masks the four main columns. The row counts match, and no real value is left in those columns. It could stop here, and go home happy.

Instead, it searches everything else for email addresses and long numbers. It finds ten thousand rows. More than half are in long descriptions. The rest are in work logs, ticket descriptions and audit tables.

It replaces the text that the search found. Sixteen hundred rows are left, all in the audit tables. It empties those. Now the search finds zero.

### Twelve in four hundred

**ADA:** But the search looked for addresses and numbers. It can't see Maria.

So one person reads four hundred ticket descriptions, and finds twelve with a name.

**CHALLENGER:** Twelve? Correct the twelve, and we're done.

**ADA:** Those twelve are only the ones you happened to read. Twelve in four hundred is three per cent. Three per cent of forty-eight thousand tickets is about one thousand, four hundred and forty.

So the team replaces every ticket description and every work log with a neutral text. Then it reads a new sample. And its report says "no personal data found by these checks". It does not say "no personal data". No search can prove that a free text is empty of people.

## Part 7: Did we break it? (123 words, about 0.8 min)

### The missing approval

**ADA:** Clean is half of the job. The copy must still work.

In another invented case, no request could be approved after the masking. The team blamed the new release for two days. The real cause was the script. It had changed the person identifiers in one table, but not in the approval groups. The workflow was looking for people who no longer existed.

So before you release the copy, search for a person, assign a job, start a workflow and print one report.

One more thing needs a plan. Manage encrypts some fields with its own keys. A copied database works only with the keys that encrypted it, or after IBM's reset procedure. Agree that with your platform team before the first start.

## Part 8: Tomorrow morning (130 words, about 0.9 min)

### Action and close

**ADA:** Tomorrow morning, find out how many copies of production exist today. For each one, write down who asked for it, why, and when it ends. If nobody knows, you've found the first one to close.

Then ask somebody who's allowed to see real data to read twenty ticket descriptions in one copy. Slowly. You'll know very quickly whether people are hiding there.

After that, make masking part of every refresh, because each refresh brings the real people back. And when a project adds a field for a contact person, the script changes in the same release.

The query and the full masking script are in the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. Keep the work orders, keep the strange cases, and let the real people go home.
