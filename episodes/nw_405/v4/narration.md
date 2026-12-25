# Attach It Once, at the Right Level: Find the Assets With No Valid Document: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; MRI = "M R I"; IBM = "I B M". Read at about 150 words a minute.

Spoken words: 1455. Estimated runtime at 150 wpm: 9:42 plus a 20 s end card.

## Part 1 (114 words, about 0.8 min)
### Hook

**NARRATION:** Forty identical pumps, and one manual. Somebody attaches the manual to all forty pumps, one upload at a time.

A year later, the maker publishes a new edition. The new file reaches the first six pumps. And then somebody is called away.

**MEI:** I'm Mei, an AI-generated presenter.

Now the register holds two editions of the same manual. What an engineer sees depends on the pump in front of them.

You'll learn where to link each kind of document, so that you store it once and still find it from every asset. And you'll see how a report can show which assets really have no valid document. It's general information, with sources in the article.

## Part 2 (232 words, about 1.5 min)
### Too low, or too high

**MEI:** Our forty pumps show one mistake: the document is linked too low, again and again.

The opposite mistake is just as common. All the documents of a building sit on the building record, in one list of seven hundred files. Everything is there, and nobody finds anything.

So here's a simple rule. Link a document to the highest level at which it's true for everything below. If one exception exists, go one level down.

### Five levels

**MEI:** What are the levels? Think of five, from wide to narrow.

The site holds the site rules and the emergency plan. The system holds the schematic drawing, and the description of the controls. The model holds the maker's manual and the parts list, because they're the same for every unit. The asset holds its own certificate and its commissioning sheet. And the job holds the photos and the service sheet.

For each type of document, ask three questions. For how many things is it true? What replaces it? A new edition replaces a manual, but nothing replaces the photo of one repair. And who looks for it, and from where? An engineer starts from the asset or the job, almost never from a folder.

Not every system has all five levels. If yours has no record for a model, use a part number, a class or a small group of assets. Then write down which one you chose.

## Part 3 (219 words, about 1.5 min)
### The same pump may not be the same

**CHALLENGER:** So every manual goes on the model, and we're finished?

**MEI:** Not quite so fast. Two units with one model name can differ in voltage, in the seal, or in software. Before you link safety information to a model, let a competent person confirm that it applies to every unit in the group.

### Say what you expect

**MEI:** Now, which documents are missing? You can't answer that until you've said which ones you expect.

So make a small table, and agree on it with the people who do the work. It needs three things: the asset class, the type of document, and the allowed level.

Here's an example. An air handling unit needs a manual, linked to the model or to the asset. It needs a drawing, linked to the system. And it needs a certificate, linked to the asset only.

The allowed level is the important part. A service certificate for a whole site doesn't prove that one unit was serviced. If your rule says "asset only", then a link at site level doesn't count.

Keep the list short. Ten classes, with two or three documents each, is a good start. If you list everything that would be nice to have, the report is always red, and people stop reading it.

And give each type of document one owner. "The team" isn't an owner.

## Part 4 (258 words, about 1.7 min)
### Half the list was wrong

**MEI:** Now let's count. Here's an invented register with six assets, and fourteen expected documents.

The quick query looks only for documents linked directly to the asset. It says that twelve are missing. Twelve of fourteen! Somebody will have a bad afternoon.

But that query punishes the people who linked correctly. A manual on the model is in the right place, and the query can't see it.

The better query follows every allowed level. It also checks that the document is current, and that it hasn't expired. Its answer is six. That's a list that a person can finish.

So half of the first list was work that nobody needed to do.

### Two kinds of missing

**MEI:** Now look at those six, because there are two kinds.

For four of them, the report says "nothing linked". Often that means the document exists somewhere, and nobody connected it. That's a task for the office.

For the other two, it says "linked, not valid". One certificate expired on the thirtieth of November 2026. One manual is there, but it's superseded. Look for the current one first. If there isn't one, somebody must obtain it, and that's often a task for a contractor.

If you send both kinds to the same person, part of the list may sit and wait. So follow them as two separate numbers.

And one of the six teaches us something else. A pump has no manual, because its model field is empty. No document of any model can ever reach it. The document report has found an error in the asset register.

## Part 5 (283 words, about 1.9 min)
### What we ran, and where

**MEI:** The full query is in the article. We ran it in SQLite and in DuckDB, with the same result. We did not run it on Maximo or on MRI Evolution. The table and column names are our own, so you'll need to replace them.

Replace the fixed date with today's date, too. And add a filter, so that you check only the assets in service.

### Show why it's there

**MEI:** Then think about the screen. People trust a list of documents when they can see why each one is there. So label it. This certificate is for this unit only. This manual is for all units of this model. This schematic is for the whole system. This emergency plan is for the whole site.

And test the same screen on a phone.

**CHALLENGER:** If it works in the office, why wouldn't it work on the phone?

**MEI:** Here's a case where it didn't. The manuals were linked to the model. In the office, every asset showed its manual. On the phone, the list was empty. The mobile app showed only the documents that were linked to the asset itself, and nobody had tested that during the design.

The team kept one stored file for each model. Then they let the system create a link on each asset. There was still only one file to replace, and now the phone showed it.

That's a useful difference to remember. Many links to one file are harmless. Many copies of one file are the real problem, because each copy must be replaced alone.

So ask your supplier what the app shows, and what it downloads for work without a signal. Try it with one asset, before you design the levels for five thousand.

## Part 6 (224 words, about 1.5 min)
### Clean up one model

**MEI:** You probably have many copies already. Clean them up in small steps.

Pick the model that has the most assets. You can retire many copies in one session. Compare them, and find the current edition. Let a competent person confirm it. Then link that one file to the model.

Now comes the critical step. Open three of the assets, and check that the new link really appears. Only then mark the other copies as superseded. Run the report again, and you have a before-and-after figure that everybody understands.

Don't delete the retired copies at once. An old job may refer to the edition that was in force on that day. Your retention rules decide when they can go.

### Give it a rhythm

**MEI:** Then give the report a rhythm. Run it every month. Run a second list every week, with the certificates that expire in the next sixty days. And check each new asset one week after it enters the register.

Ask your suppliers to help as well. With each file, they should send the model and the type of document. Names help too. A file that carries its type and its asset code is easier to link.

And when the work changes, change the rule table as well, and write down who agreed to it. A report is only as good as the list of what you expect.

## Part 7 (125 words, about 0.8 min)
### Three pumps tomorrow

**MEI:** For tomorrow, choose one common model. Open three assets of that model, one after another, and look at the manual on each. Is it the same edition? Is it one file with three links, or three copies?

Then open one of them on a phone. You'll learn a lot in ten minutes.

### Close

**MEI:** A document should live in one place, and be found from many. If you upload the same file for the second time today, stop. Ask whether it belongs one level up.

The query, the rule table and the clean-up steps are in the article on the SCAITECHS website.

**NARRATION:** The assets, documents and figures were invented. Test the query and the screens on your own release, with your own levels, before you chase anybody.
