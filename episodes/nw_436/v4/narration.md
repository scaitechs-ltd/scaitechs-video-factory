# Safe Test Data for Migration Rehearsals: Mask the People, Keep the Joins: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; UK = "U K"; GDPR = "G D P R"; EU = "E U"; ICO = "I C O". Read at about 150 words a minute.

Spoken words: 1453. Estimated runtime at 150 wpm: 9:41 plus a 20 s end card.

## Part 1 (96 words, about 0.6 min)

### Hook

**NARRATION:** Somebody tests the masked copy of a maintenance system. Sixty columns were hidden with care. And there, in a field called "spare three", is a real mobile number.

**ADA:** I'm Ada, an AI-generated presenter.

That case is invented, but the trap is worth knowing. We'll come back to it.

This is general information, not legal advice. Your data protection lead decides what you may use for testing, and you should ask before the first extract.

You'll learn how to mask people without breaking the test, and how to prove that the copy is both safe and useful.

## Part 2 (250 words, about 1.7 min)

### Every rehearsal makes copies

**ADA:** A migration is rehearsed several times. Each time, you make an extract, a staging database, a test system, and a few spreadsheets for the people who check. Every copy holds the names, phone numbers and notes of real people.

A maintenance system looks harmless. But think about where people appear in it. There are the people tables, of course. Then the work orders, with who reported and who worked. Then free text, with door codes, complaints, and sometimes somebody's illness. Attachments, with signatures and photos. In most rehearsals, small dummy files with the same names and types can replace those. And history tables, with the old values of everything.

### Three kinds of test data

**ADA:** You have three choices.

A masked copy has the real volume, and the real errors. But every personal field must be found.

Invented data has no real people in it. It also has none of the strange old cases that make a migration difficult.

A subset is a small part of the real data. It's quick to work with, but it still needs masking, and it must keep complete families of records.

Most migrations need two of these. Use invented data for the first weeks. Then use a masked copy for the rehearsals that measure time and quality.

**CHALLENGER:** And for the last rehearsal, can't we just use the real thing?

**ADA:** Put that question to your data protection lead first. If the answer is yes, protect the copy like production, with the same access rules, and with a date for its deletion.

## Part 3 (344 words, about 2.3 min)

### One person, one false name

**ADA:** Imagine a technician called Ann Example. She's in the people table, on four hundred work orders, and in the approval history.

If each table gives her a different random name, the joins break. Then your rehearsal shows errors that don't exist in reality.

So the mask must be consistent. The same input always gives the same output. A good tool for this is a keyed hash. It mixes the value with a secret key, and returns a code. Without the key, nobody can repeat the calculation.

The article has a short Python example. We tested it on invented people. The same staff code, in small letters, with an extra space, or in another table, always gave the same result. So the joins still worked. We also ran two hundred thousand different codes, and no two gave the same result. With a much larger set, use a longer code, and check again.

The example changes only four fields: the code, the name, the email and the phone. It copies every other column as it is. So use it only behind a list that classifies every column.

And the key never goes in the script. It comes from a secret store.

A few details matter. Empty stays empty, because a mask that fills empty fields will hide missing data. The false email address can't work, so no message reaches a real mailbox. And the code has twelve characters. If your field is shorter, the load fails for a reason that production doesn't have. Then use a table of false codes in the right length, kept in a closed area.

The mask also tidies spaces and small letters. That can hide a real problem, if the source has two versions of one code. Test for that on the source, before you mask.

And please don't use a plain hash, without a key. Staff numbers are easy to guess. On a small test machine, we calculated the plain hashes of one million staff numbers in a few seconds. Anyone could build that list, and look a person up.

## Part 4 (256 words, about 1.7 min)

### Hidden isn't masked

**ADA:** Some databases can hide values when a query shows them. In SQL SERVER, this is called dynamic data masking. The name sounds perfect. But it changes only what a user sees. The real values stay in the table, and a backup still holds them all.

Administrators see the real values. And Microsoft warns that a user who can write free queries may work them out.

For a rehearsal, the values themselves must change, and they must change before the copy travels. Take the data from production into a closed area, where very few people have access. Mask it there. Search it for real values. Only then does it go to the rehearsal team.

If the team masks after the copy arrives, the real copy has already travelled.

Keep the key in the closed area too. If you want to compare rehearsals, use the same key each time. When the project ends, destroy it.

### The difficult part is free text

**ADA:** A name in a name field is easy. Now read this note. "Spoke to Ann in room twelve, back after her operation." That can be health information, inside a work order.

The safest answer is to replace all the text with invented text of the same length. The length matters, because a target field that's too short is something a rehearsal must find. Keep accents and line breaks too, because they break loads.

You could also keep only what a rule can prove safe, such as standard job descriptions from a closed list.

Search and replace always misses something. Don't use it alone.

## Part 5 (209 words, about 1.4 min)

### What the mask can hide

**ADA:** A masked rehearsal isn't a full proof, so say openly what it doesn't test.

If your false names are short, you won't find the real name that's too long for the new field. Measure the longest value on the source. If every phone number is false, you won't find the wrong formats. Check the format before you mask. Sorting and searching by name are hidden too, so test those with invented names.

Duplicate emails are another trap. Our example script builds the email from the person's code. So two people who really share an address will look different. If that matters to you, build the false address from the email itself.

The general rule is this. Run your quality checks on the real source, inside the closed area. Take only the counts out.

### Back to spare three

**ADA:** Now, that mobile number. For years, someone had used a custom field as a second phone number. It wasn't on the team's list. And the script copied unknown columns exactly as they were.

The repair is a habit. Put every column on a list. It's masked, or it's safe, or it's removed. When the script meets a column that isn't on the list, it stops.

Without that rule, the first upgrade will let real data through.

## Part 6 (166 words, about 1.1 min)

### Still personal data

**ADA:** False names feel anonymous.

**CHALLENGER:** And if every name is false, aren't we free to share the copy?

**ADA:** No. If extra information, such as the key, can lead back to the person, the data is only pseudonymised. The UK GDPR defines that word. The extra information must be kept separately, and protected. And its recital twenty-six says that data of this kind should be treated as information about an identifiable person. To judge that, look at all the means that someone is reasonably likely to use, with their cost and time.

So start from the safe side. Treat a masked copy as personal data, with an owner, limited access and an end date. Your data protection lead decides if a copy is really anonymous.

The UK regulator is now called the Information Commission. It took over from the Information Commissioner's Office in September 2026, and it publishes guidance on pseudonymisation. The EU GDPR has its own version of these rules, so ask which one applies to you.

## Part 7 (132 words, about 0.9 min)

### Tomorrow morning

**ADA:** Tomorrow morning, open one table, and look for the spare fields. The custom ones, with names that mean nothing. Read what's really in them, inside the protected system, and give each column a label. Masked, safe, or removed.

Before anyone gets a copy, search all text columns for fifty real names and phone numbers. The right answer is no result. Then check that the row counts, the joins and the empty values are the same as before.

### Close

**ADA:** A good copy keeps the joins, and lets the people go.

The Python example and the list of checks are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The people and the project were invented. Test the mask on your own release, and let your data protection lead decide before real data moves.
