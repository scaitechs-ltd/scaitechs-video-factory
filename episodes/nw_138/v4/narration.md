# One Mapping Specification, One Source of Truth: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1603. Estimated runtime at 150 wpm: 10:41 plus a 20 s end card.

## Part 1 (128 words, about 0.9 min)

### Hook

**NARRATION:** Two people sit side by side, and look at the same field.

"Status seven becomes Closed," says the analyst. "It's in the mapping."

"Status seven becomes Cancelled," says the developer. "It's in the mapping."

They turn their screens around. They're both right. One file is called "mapping, final". The other one is called "mapping, final, use this one".

And last night's load? It used a third file.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The two colleagues, the status and the file names are invented.

But if you laughed a little, you probably have a folder like that. In the next few minutes, we'll make sure that nobody ever has to ask which mapping is the latest.

## Part 2 (209 words, about 1.4 min)

### It's not the spreadsheet's fault

**MEI:** A mapping says what happens to each piece of data when you move it. This old field goes into that new field. This old code becomes that new code.

Most migrations start their mapping in a spreadsheet. And that's a good choice. It's quick. Everybody can open it. You can sit down with the person who owns the data, and fill it in together, one line at a time. For the first objects, and the first rehearsal, it's the right tool.

Then the project grows. Assets get a workbook. Locations get another. Every change makes a new version. The document is written from one version, the code from a second, and the load templates from a third.

And one day, nobody can say which mapping produced last night's load.

**CHALLENGER:** We just need better discipline with the file names.

**MEI:** I wish that worked. But a better name doesn't help, because the problem isn't the name. The problem is that you have four things, and people keep them in step by hand. A document, some code, some templates, and a workbook. Sooner or later, one of them takes a different path.

So here's the idea. Don't keep them in step. Have one of them, and let the machine make the others.

## Part 3 (296 words, about 2.0 min)

### Data, not a story

**MEI:** For that, your mapping can't be a nice document with explanations. It has to be data. Then a machine can check it, compare it, and build things from it.

What goes in? There are six kinds of record, and they're all quite ordinary.

For each object, such as assets, you have a mapping set, with an owner, a status and a version. Inside it, there's a row for each target field. Where does the value come from? Which rule changes it? Is it mandatory? Is this row a draft, or is it agreed?

Then the rules. A rule has a name, it can be used again, and it carries its own little tests. "Remove the spaces, and make it upper case." Give it an example that should work.

Then the lists that translate one code into another. That's where our status seven lives. And each line has a date from which it's valid.

Then a dictionary of the new system, with every field, its type and its length. And finally the change requests. Who asked, why, who approved it, and which rows it touched.

### Don't type the dictionary

**MEI:** A word about that dictionary. Don't type it. Load it from the new system.

IBM Maximo, for example, describes its own objects and fields in system tables. So let it tell you. Then, if somebody maps a value to a field that doesn't exist, the row fails at once. If somebody puts a long text into a short field, it fails at once. Before anybody has written a single line of code. That's the cheapest mistake that you'll ever make.

And give every row and every rule a number that never changes. When something looks strange in the new system, you follow that number back, all the way to the old one.

## Part 4 (155 words, about 1.0 min)

### Where should it live?

**MEI:** So where do you keep it? Ask a different question. Who changes it most often?

If it's mostly analysts and data owners, use a table in a database, with a form in front of it. The form writes down who changed what, and when. And nobody edits the table behind its back.

If it's mostly developers, use files in Git, next to the code. The history comes for free, and every change is there to see.

**CHALLENGER:** We have both kinds of people. So do we need both?

**MEI:** Many programmes do exactly that. The form is for daily work. And at each release, the machine exports everything to Git.

But then you have to say one sentence out loud. "This one is the truth." The other one is always made from it, and nobody ever edits it. If you skip that sentence, you haven't solved the problem. You've only moved it to a more expensive tool.

## Part 5 (197 words, about 1.3 min)

### The short road for a change

**MEI:** Now somebody wants a change. Status seven should be Cancelled after all. What happens?

First, the request. It has a reason, and a link to the issue.

Then the machine checks it. Is the file built correctly? Does the target field exist? Do the rules still pass their tests? And what else will this change touch? Which loads, and which reports?

Then a person looks at it. We call this person the steward. That's somebody who knows the data, and decides about it from day to day. The steward doesn't read four hundred rows. The steward sees what's different. One line, before and after.

And then it's released, with a new version number.

If you work in Git, this is a pull request. If you work with a form, it's the approve button. It's the same road, with the same controls.

**CHALLENGER:** All that, to change one little code?

**MEI:** It's a short road, once you've built it. And think about what you get. The reason stays with the change. Six weeks later, somebody asks, "Why on earth is seven Cancelled?" And nobody has to look through old emails. It says why, it says who, and it says when.

## Part 6 (324 words, about 2.2 min)

### Press the button

**MEI:** And now comes the part that I like best. You have one specification, with one version number. You press the button. Well, the pipeline presses it. And everything comes out.

The mapping document comes out, with a readable page for each object. In plain language, for people who don't want to see code.

The code comes out. The views or scripts that select the old fields, change them and rename them. And they all look alike, because they came from the same templates.

The layouts for the load files come out, with the columns that the loader expects. The checks come out, for the mandatory fields and the formats. And a release note comes out, that says what changed.

And every one of these files has the version written at the top.

So when something looks wrong in the new system, you look at the version, and you know at once which mapping made it. And if a change breaks something, it breaks here, in the pipeline. Not in the next rehearsal, with twenty people waiting.

**CHALLENGER:** Some of our logic is much too complicated to generate.

**MEI:** I believe you. Then people write it, and people review it, as before. The specification just holds a sign that says, "The logic is over there." With a link, and with its tests. You don't have to generate everything. You have to know where everything is.

### What about the business?

**MEI:** You may be worried about your business colleagues. They loved that spreadsheet.

So give them something nicer. They get a link. One page for each object, with the version and the date at the top. And they only have to read what's changed since the last time they approved it.

If they'd like a spreadsheet, they can have one. It's marked with its version, and it's read-only. Their comments go on the request, and not into an answer to everybody. And when they say yes, they say yes to one exact version.

## Part 7 (294 words, about 2.0 min)

### One object at a time

**MEI:** Please don't stop the project for a month to do this. Move one object.

First, agree which workbook is the starting point. Sometimes that's a longer conversation than you'd expect.

Then load the dictionary. Move one object in, and make its workbook read-only. Then generate the document, and one piece of the code. And now comes the most important moment. Put them next to the ones that people wrote by hand, and compare.

If they match, you've proved the method. If they don't, that's interesting too. Often, one of the two has a mistake in it, and it isn't always the new one.

Then send the change requests down the new road. And take the next object. Each time, one more old workbook goes into the archive, with a label on it. "Superseded."

### One question for this week

**MEI:** This week, ask one question in your team. "Which version of the mapping produced our last load?"

Don't help. Just count the seconds until somebody answers. And count how many different answers you get. If it's one answer, in ten seconds, I congratulate you. If somebody says, "It depends what you mean by version," you know where to start.

### Close

**MEI:** The article is on the SCAITECHS website, with the six kinds of record, the road for a change, and the checklist.

And our two colleagues with status seven? They asked the person who owns the data. She looked at them, a little surprised. "Seven? That's On Hold. It's always been On Hold."

So all three files were wrong. Now there's one line, with her name next to it.

**NARRATION:** Thanks for watching. The people, the files and status seven were invented. Try the method on one object of your own, and compare the results, before you rely on it for a real load.
