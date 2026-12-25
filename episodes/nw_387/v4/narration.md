# The Field Is Full, the Data Is Missing: Find Hidden Blanks and Treat Them Honestly: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; SQL SERVER = "sequel server"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1447. Estimated runtime at 150 wpm: 9:39 plus a 20 s end card.

## Part 1 (89 words, about 0.6 min)

### Hook

**NARRATION:** What's the most popular serial number in some asset registers? It's "N slash A".

Somebody had to fill in the field, didn't know the answer, and needed to save the job. The system was satisfied, and the report says one hundred per cent complete.

**MEI:** I'm Mei, an AI-generated presenter.

Nobody lied in that story. But the report no longer tells the truth. So let's find the blanks that are hiding in full fields, ask why they're there, and decide which ones to fill, and which to leave honestly open.

## Part 2 (259 words, about 1.7 min)

### A full field with nothing in it

**MEI:** We call this a hidden blank. Something is in the field, but it carries no information. An empty field is better, because everybody can see that it's empty.

Hidden blanks come in four kinds. There are words, like "unknown", "test", or a single dash. There are dates, like the first of January 1900. There are numbers, like zero, or nine hundred and ninety-nine. And there are choices, like "Other", or simply the first item in the list.

### Two dates from 1900

**MEI:** The date is the sneaky one, because it does real damage. The year 1900 often comes from the software, not from a person. In SQL SERVER, for example, if you convert a time without a date, the missing date can become the first of January 1900.

Take ten assets, all invented. Eight have a real installation date. Two have that date from 1900. Now calculate the average age in 2026.

With the eight real dates, it's ten years. With all ten, it's thirty-three point two. Two false dates have added two hundred and fifty-two years to the sum.

Imagine a replacement budget built on that. It would be nonsense, with a decimal point.

And here's the funny thing. If those two fields had been empty, there'd be no problem. In SQL, an average skips empty values. But a hidden blank joins in with every calculation.

Zero is the most difficult one, because it can be true. Zero open faults is a fact. A purchase price of zero is usually a gap. But it can also be a gift, or a leased item.

## Part 3 (251 words, about 1.7 min)

### Look for the spike

**MEI:** You can't guess every hidden blank. So let the data show you.

In a serial number column, every record should be different. If one value appears many times, it's suspicious. In a date column, look for one day with far more records than the others.

Count each value, and put the biggest count at the top. In our ten assets, the first of January 1900 appears twice. That's twenty per cent. On a real table, read the top twenty values, not only the first.

**CHALLENGER:** So we find a date with four hundred assets, and we delete it. Done?

**MEI:** Please don't. A spike is a question, not a verdict. Four hundred assets with the same installation date could be a hidden blank. They could show the day of an old data load. Or a new building really did open that day, with four hundred new assets. Ask before you empty anything.

### Agree the list, field by field

**MEI:** When people confirm a hidden blank, write it in a small table. One row for each field, and each value.

Why not one list for everything? Because the letters N and A mean nothing as a serial number. In another column, they may be a correct code.

And include the empty text. It looks like nothing on the screen, but most databases count it as filled. ORACLE is different, and treats an empty text as really empty. So check how your own database behaves. The text form of a date can differ as well, so look at it before you compare.

## Part 4 (265 words, about 1.8 min)

### From ninety to forty

**MEI:** Now count again. On our ten assets, the serial number looks filled in nine of them. Ninety per cent. Not bad.

But five of those nine are hidden blanks. Only four hold a real serial number. The honest figure is forty per cent.

Before you publish that, warn people. The data didn't get worse that day. Only the measurement got better. If you skip this conversation, somebody will ask what you broke.

The query in the article shows both numbers side by side: looks filled, and really filled. So everybody can see where the difference comes from.

### Why is it missing?

**MEI:** In a table, all gaps look the same. But they need different treatment. So the useful question isn't "how many?" It's "why?"

There are four usual reasons. The first is that it doesn't apply. A wooden bench has no serial number. Mark it, and don't count it as a gap.

The second is that nobody looked. The label was never read. So read it at the next planned visit.

The third is that nobody can know. The label is destroyed. Record that, and stop asking. Otherwise, somebody goes back to the same empty plate every year.

And the fourth is that it was lost on the way. The old system still has it, so load it again.

Store the reason in a second field, with a short list of choices. Never write it in the main field, or you've made a new hidden blank.

The first reason also corrects your percentage. If two hundred of a thousand assets can't have a serial number, measure the other eight hundred.

## Part 5 (283 words, about 1.9 min)

### Fill, ask, or leave open

**MEI:** Now you can decide. You have three honest choices.

You can fill the gap from evidence. An order, a certificate or the old system shows the value. Record where it came from. An average isn't evidence, and neither is a guess.

You can ask, or visit. Do this when the value matters, and a person can find it. Add it to a planned visit, and ask for one or two fields only. A special trip for minor data isn't worth it.

Or you can leave it open. Keep the field empty, with a clear reason, and look again once a year.

**CHALLENGER:** But my budget needs an installation year for every boiler. I can't plan with an empty field.

**MEI:** Then an estimate can be useful. The year of the building may be a fair start. But keep it in its own field, with a name that says "estimate". A guess must never look like a fact.

### Where you never estimate

**MEI:** There's one hard limit. Never estimate a value that protects people. The separate field is fine for a budget, but not here. Test dates, safe loads, pressure limits and hazard information come from a document, or from a competent person. If the value is missing, treat it as missing, and tell the person responsible.

Here's what can happen, in an invented example. A new system refused an empty inspection date, and the deadline was close. So for sixty records, the team entered the day of the load.

On the screen, nothing looked wrong. The planner showed those sixty assets as inspected.

The dates were removed, and the sixty assets went on a list for the person responsible for inspections. Now the load stops, and reports such a gap.

## Part 6 (155 words, about 1.0 min)

### Repair the form, not the person

**MEI:** Most hidden blanks are made by a form, not by a careless person. If a field is mandatory, and the answer is often unknown, the form is asking for an invention.

So make a field mandatory only if the user can know the answer at that moment. Offer "not known yet" as a separate choice, with a reason. And send that answer to someone who can find out.

Start each list with an empty line, not with the first value. Otherwise, a user who's in a hurry leaves the first value there, and it looks like a real choice.

And refuse the hidden blanks that you already know. A serial number field can simply say no to "N slash A".

Then change your monthly measure. Report the share that's really filled, not the share that has something in it. The UK Government Data Quality Framework is a useful starting point for measures of this kind.

## Part 7 (145 words, about 1.0 min)

### One column tomorrow

**MEI:** Here's a small job for tomorrow. Take one column where every value should be different. Serial number is perfect. Count how often each value appears, and read the top twenty.

You'll probably smile at some of them. Then take the list to the people who know the assets, and ask which ones really mean "we don't know".

Agree on those, and count again. You'll have a lower number, and a true one.

### Close

**MEI:** Both queries are in the article on the SCAITECHS website, with the small table for your own list, and five changes for the form.

And if somebody is proud of one hundred per cent, ask them, kindly, about the most popular serial number.

**NARRATION:** Thanks for watching. The assets and figures were invented. We tested the queries in one database only, so test them on your own system before you rely on the result.
