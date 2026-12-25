# Name the Document So That Nobody Opens the Wrong Version: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; ISO = "I S O"; UK = "U K"; PDF = "P D F". Read at about 150 words a minute.

Spoken words: 1463. Estimated runtime at 150 wpm: 9:45 plus a 20 s end card.

## Part 1 (97 words, about 0.6 min)
### Hook

**NARRATION:** An engineer stands in a plant room, and searches for a manual. The system shows four files. One is the manual. One says "final". One says "final, version two, new". And one is a copy of "final".

Which one is right? Nobody can tell.

**MEI:** I'm Mei, an AI-generated presenter.

The word "final" is an opinion, not a version. You'll learn a short pattern for file names, one choice that prevents most of the confusion, and how a small script finds the names that break the rule. This is general information, and the sources are in the article.

## Part 2 (236 words, about 1.6 min)
### What a name can do, and what it can't

**MEI:** First, a serious limit. An old instruction can hurt people. For electrical, gas, fire, lift, pressure or water hygiene work, a competent person decides which document applies. A file name helps you to find the document. It doesn't approve it.

### Five parts

**MEI:** A good name answers the questions that people ask before they open the file. Five parts are enough for most maintenance documents.

The site: where does it belong? The object: which asset, system or model? The type, such as manual, drawing, certificate or report. A title, in a few plain words. And at the end, a revision or a date. Never both.

So in our invented example, the name says: site NB zero one, air handling unit three, manual, operating manual, revision three. You know what it is before you open it.

An underscore separates the parts. A hyphen joins the words inside one part. If you mix the two, neither a person nor a script can split the name again.

And write the object code exactly as your asset register writes it. If the register has a hyphen and two zeros in the code, the file has them too. "Nearly the same" isn't the same, when a computer is searching.

Stay with letters without accents, digits, the hyphen and the underscore. Avoid spaces, and characters such as the question mark or the colon. Some systems refuse them, and others change them in a web address.

## Part 3 (279 words, about 1.9 min)
### Revision or date?

**MEI:** Now the choice that prevents most confusion.

Some documents change over time, and only the newest one is right. Think of manuals, drawings and procedures. They get a revision number, and no date in the name.

Other documents record one event. Think of certificates, test reports and service sheets. They get the date of that event, and no revision number.

**CHALLENGER:** But a new certificate does replace the old one, doesn't it?

**MEI:** No, and that's a costly mistake. A certificate from March 2025 isn't an old version of the one from March 2026. It proves a different event. If somebody replaces the first with the second, one year of proof is lost.

What if a certificate contains an error? Ask the issuer for a corrected one, and keep both. Put the reason in the document record, not in the name.

### Two small habits

**MEI:** Computers often sort names as text, one character at a time. So revision ten can appear before revision two. Write two digits, zero one, zero two, and the order is right, up to revision ninety-nine.

Write dates with the year first, then the month, then the day. That follows ISO eighty-six oh one, the international standard for dates. The text order is then always the time order. If you put the day first, the order is right only by luck.

Some screens can sort numbers inside names in a natural way, so you may not see the problem there. But an export, a script or another system may not be so kind.

It also ends an old argument. Is "zero two, zero four" the second of April, or the fourth of February? With the year first, that doubt is gone.

## Part 4 (237 words, about 1.6 min)
### Only one is current

**MEI:** A name can say, "I'm revision three." It can't say, "Revision four exists."

That fact belongs in the document record of your system, in a status field. Four values are usually enough. Draft. Current. Then superseded, which means that a newer revision replaced it. And withdrawn, which means that nobody should use it, and nothing replaced it.

Here's how a new revision arrives. The draft stays in a work area. A named person approves it. The new revision becomes current, and in the same step the old one becomes superseded. The old file leaves the normal search, but you keep it.

That middle moment is the critical one. Both changes happen on the same day.

### The drawing on the tablet

**MEI:** What happens if they don't? In one of our examples, a technician isolated the wrong valve. The drawing on his tablet was revision four. The office had been using revision five for three months.

Somebody had saved the new revision in a new folder, and linked it to the asset. But nobody had removed the old link, so the search showed both.

Now one person loads the new revision, and changes the status of the old one, in the same task. The mobile search shows only current documents.

And don't delete the superseded file on the same day. You may need to show which instruction was in force when a job was done. Your retention rules decide how long you keep it.

## Part 5 (255 words, about 1.7 min)
### Saved is not approved

**MEI:** Many document libraries keep a version each time somebody saves a file. That's useful when you want to undo a mistake. But it doesn't say who approved the content. A library can hold fourteen saved versions of a manual with only one approved revision.

If your system keeps that history, you can also use one stable name, and put the revision in a field. Then the links survive a new revision. It has a price, though. A downloaded copy no longer tells you its revision, so print the revision on the document itself.

### Let a script check the names

**MEI:** A rule that nobody checks is soon forgotten. So the article has a short Python script. It reads names only, and changes nothing.

We gave it eight invented names, and it found four bad ones. One didn't follow the pattern at all. One was a certificate dated the thirtieth of February. One was a certificate with a revision number, when it needs a date. And one had a document type that isn't on the list.

It also found an older revision of a manual, still sitting in the live folder. But it accepted two certificates from two different years, because evidence has no "older copy".

You'll need to change the pattern, the types and the file extensions to match your own rule. Then give it a list of names from your folder, or an export from your system.

**CHALLENGER:** Then we could run it on the whole archive, and rename everything on Monday?

**MEI:** Please don't. That's the tempting part, and the risky one.

## Part 6 (186 words, about 1.2 min)
### The files you already have

**MEI:** A maintenance system often stores the path of the file. If you rename the file, the link stops working. You'd have a beautiful name that nobody can open.

So make three groups.

New files follow the rule from today, with no exception.

Old files that people still use can be renamed, but only through the system. Or leave the name, and give them a clear title and a status in the document record.

And old files that nobody opens keep the name they have. Just record the type and the asset in the index.

If you really must rename or move many files, prepare a list of old and new addresses first. The same is true when you hand over your data at the end of a contract.

### Files with somebody else's rule

**MEI:** Files from a construction project may arrive with a different naming rule. In the UK it may be based on an international standard, with a national annex. So ask for the naming standard of the project. Keep those names as they arrive, and write the project code and your own object code side by side in the record.

## Part 7 (173 words, about 1.2 min)
### One page

**MEI:** What can you do tomorrow? Write your rule on one page.

Show the pattern, with two good examples and two bad ones. List the document types, no more than about fifteen, and give the list an owner. Say which types take a revision, and which take a date. Say who approves a document, and who changes its status.

Run the name check once a week, and send the results to the owner of the rule.

Then send that page to your suppliers, before their first delivery. It's easier to refuse five badly named files in the first week than to correct five thousand at the end.

### Close

**MEI:** So let's retire the word "final". It has worked very hard, and it was almost never true.

The script and the one-page rule are in the article on the SCAITECHS website.

**NARRATION:** The file names and the cases were invented. We ran the script with Python three point thirteen. Test it with your own rule, on your own list and your own release, before you depend on it.
