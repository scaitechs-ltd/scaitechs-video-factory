# The Number That Doesn't Exist Yet: Loading MRI Evolution When It Creates Its Own Keys: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL SERVER read as words ("sequel server"); MRI = "M R I"; FSI = "F S I"; ICO = "I C O"; CSV = "C S V"; VAT = "V A T"; HR = "H R"; NHS = "N H S". Read at about 150 words a minute.

Spoken words: 1422. Estimated runtime at 150 wpm: 9:29 plus a 20 s end card.

## Part 1 (115 words, about 0.8 min)

### Hook

**NARRATION:** On Friday you prepare a file of rooms for your new system. Every room needs the number of its building. That number doesn't exist. The system will invent it on Saturday, while it loads the building.

So what do you type on Friday? Some people guess. And a wrong guess may give no error message at all. It just puts a boiler in somebody else's building.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll get a pattern that needs no guessing: a label of your own, one small table, and one extra step. Then we'll watch seven faulty records hold up fifty-seven good ones.

## Part 2 (282 words, about 1.9 min)

### Two unsafe habits

**MARK:** MRI Evolution is a facilities management system. It creates its own internal numbers for its records. Such a number is called a generated key, and you can't know it before the load.

People get round this in two ways.

Some look at the highest number and add one. That works until somebody else saves a record first.

Others load everything, then join the records by hand, by name. That works until two buildings are both called Main Block.

Both habits share a nasty quality. When they go wrong, nothing looks broken.

### Four labels

**MARK:** Much of the confusion comes from one small word: ID. It can mean four different things in the same meeting.

The source key comes from your old system. Say, B zero one.

The generated key is the number that the new system creates.

The visible code is what people read and search on the screen.

And the fourth label is yours. The temporary identifier. You build it from the source key: legacy, building, B zero one. If two sites use the same room code, add the site as well.

Never build it from a counter. Add one row to the extract, and every number after it moves. A label made from the source key is the same in every rehearsal.

**CHALLENGER:** If it's temporary, do we delete it after go-live?

**MARK:** Please don't. Keep it in a reference field. After go-live it's your only link to the past, so the name is a little unfair.

The public user guide shows some candidate fields, such as External Ref on an asset. Ask MRI which ones your template can fill. Then test the length, and check that no other team is already using the field.

## Part 3 (254 words, about 1.7 min)

### How a child finds its parent

**MARK:** Now, the building is the parent and the room is the child. There are three ways to introduce them.

One: the template holds the parent's code, and the loader finds the key for you. That's the least work.

Two: you read back. Load the parents, export them with their new keys, and use those keys to prepare the children.

Three: a web service, a call from one program to another, creates the record and returns the key in its reply. That suits small changes. It's slow for large volumes.

Which one can you use? MRI's service definition of January 2026 describes the main route. You put clean data into import templates, and MRI uploads and validates it.

The public pages we checked in December 2026 don't say how a template finds a parent. So that's your first question to MRI. Is it a code, a name or an internal key? And does the system check that it's unique?

The second question is about the export. Does it show the generated key next to your reference? The public listing says that grids export to CSV or Excel. It doesn't promise that the internal key is one of the columns.

**CHALLENGER:** Why not skip all this and insert the rows straight into the database?

**MARK:** Because the application may do more than save one row. It may fill other tables, set defaults and write audit records. A direct insert skips all of that. The public documents describe no such route. Leave it alone, unless MRI agrees in writing.

## Part 4 (183 words, about 1.2 min)

### The table and the gate

**MARK:** The heart of the pattern is a cross-reference: one table, in your own staging database, which is a workspace outside the product.

Each record gets one row. It holds the environment, the type of object, the source key, your temporary identifier, and an empty space for the generated key.

Fill it before you load anything. Then an empty space has a meaning: not arrived yet. Nobody has to hunt for missing rows. They're already on the list, looking guilty.

For each level, the rhythm is the same.

Load the parents, with your label on them. Read back their new keys. Now stop.

That stop is a gate. A short query asks which rooms belong to a building that has no key. It catches a building that was rejected. It also catches a building that nobody put in scope.

Correct those, or accept them by name. Only then load the children, and prove that each one sits under the right parent.

Even if the loader finds the parents for you, keep the table. It's how you prove that everyone arrived at the right address.

## Part 5 (185 words, about 1.2 min)

### One missing postcode

**MARK:** Let's put numbers on it. This organisation is invented, and so are its figures. It moves forty buildings, one thousand two hundred locations and five thousand assets.

Thirty-nine buildings load. One has no postcode, and it's rejected.

One building. That doesn't sound like a bad day.

But twelve locations belong to it, so those twelve can't load. Six other locations have errors of their own. That makes eighteen locations missing.

Those eighteen hold forty-five assets. All forty-five wait outside. Another fifteen assets have errors of their own.

Add it up, and the report says seventy-nine failed rows.

Now, a poor report sends people to seventy-nine records. They open an asset, find nothing wrong with it, and open the next one.

A good report gives the reason. Only twenty-two rows have an error of their own. The other fifty-seven are simply waiting for a parent.

And seven records come first: the one building and the six locations. Correct those seven, and the fifty-seven can load with no other change.

Same load, same failures. One report is a week of irritation. The other is a short list.

## Part 6 (235 words, about 1.6 min)

### Three awkward cases

**MARK:** Three cases need extra care.

First, a record can point to its own kind. A pump can be part of a larger machine, and both are assets. Load the assets with no parent first, read back, then load their children.

Second, somebody will run the same load twice. It may well be you. Before each upload, remove the rows whose identifier is already in the target. Then a second run adds nothing.

Third, the move from test to production. Here's a short story, also invented.

A file of maintenance schedules worked perfectly in test. In production, three hundred schedules landed on the wrong assets.

The file held generated keys from the test system. Those numbers existed in production too. They just belonged to other assets.

**CHALLENGER:** But we tested that file. Isn't that the point of testing?

**MARK:** You test the method. The keys don't travel. Take the scripts and the source data to production, and never the generated keys. Read back again, in each environment. That's why the environment is a column in the table.

### If your own database makes keys

**MARK:** One note for anyone who runs a staging database in SQL SERVER. It can create keys too, and Microsoft's documentation has two useful warnings.

Expect gaps. A cancelled transaction or a restart can leave one, so never use a key as a count.

And don't trust the order of the rows that come back. Match on the source key, every time.

## Part 7 (168 words, about 1.1 min)

### Tomorrow morning

**MARK:** So, tomorrow morning. Write two questions to MRI. In each template, which field identifies the parent? And which export shows the generated key beside our reference?

While you wait, try the pattern. The article has a small demo that runs on any laptop, with invented data. One building in it is wrong on purpose. Three of four buildings load, six of eight locations, and eight of ten assets. Every gap has a reason.

Then create your own cross-reference, and list every record in scope. Do that before anyone opens a template.

If your project already has load files, search them for generated keys from another environment. Better that you find them than production does.

### Close

**MARK:** The whole idea fits in one line. Don't guess the number. Label the record, load it, and ask the system what it chose.

The article on the SCAITECHS website has both scripts and the checklist.

**NARRATION:** Thanks for watching. Confirm each load route with MRI for your own release, and test it outside production first.
