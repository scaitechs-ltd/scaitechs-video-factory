# Hand Over CAFM Data Cleanly When an FM Contract Ends: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1587. Estimated runtime at 150 wpm: 10:35 plus a 20 s end card.

## Part 1 (143 words, about 1.0 min)

### Hook

**NARRATION:** It's the last Friday. There's a cardboard box on every desk, and half a cake in the kitchen.

The people who ran these buildings for years are leaving at five o'clock. The new company starts on Monday.

At ten to five, somebody asks where the fire certificates are. And everybody looks at the one person who's already wearing her coat.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. Everything in this story is invented. The companies, the people, the figures and the cake.

A facilities contract has a beginning, and it has an end. Everybody plans the beginning. So today, let's plan the end. You'll get a method in six steps. And if you do it well, that last Friday becomes rather boring. That's the best thing that a last Friday can be.

## Part 2 (242 words, about 1.6 min)

### Nobody throws a party for the end

**ADA:** Why is the end so much harder than the start?

At the start, there's a full team, a budget, and a date that everybody is watching. At the end, the team is already moving to other contracts. The new company wants all the data, now. And the client is standing in the middle, between two companies who would both rather be somewhere else.

So in our example, the company that's leaving does something sensible. It treats the exit as a small project. There's a plan. And there's one person with a name, who leads it. Let's call her Priya.

She's the one with the coat. But we're going back a few weeks now, and she's just hung it up.

### Read the contract first

**ADA:** Where does Priya start? Not in the database. In the contract.

There's a part of it called the exit schedule. It says which data the client owns, in which formats, and by when.

And it's just as interesting to see what it doesn't say. This one says nothing about attachments. And it says nothing about the old reactive jobs. Those are the repairs that somebody phoned in, a year or two ago.

**CHALLENGER:** If it isn't in the contract, isn't it somebody else's problem?

**ADA:** It'll be your problem on the last day, when everybody is tired. So Priya raises both gaps with the client in the first week. In the first week, a gap is a question. In the last week, it's an argument.

## Part 3 (288 words, about 1.9 min)

### One page, two signatures

**ADA:** Next, she writes one page. Only one. It says exactly what will be handed over, and in what form. And both sides sign it.

The sites and the locations, with the whole tree. The live assets, with their details and their condition. The planned maintenance, with the next due dates. Three years of completed jobs. The certificates and the inspection reports. And every job that's still open at the cut-off.

Most of it goes as CSV files. That's a plain table, which any system can read. And with the main tables comes a data dictionary, which explains what each column means.

That sounds like a small thing. But imagine that you open a table, and there's a column called "code two". The people who knew what it meant left on Friday.

### Whose name is that?

**ADA:** Then there's the part that people forget. The helpdesk records are full of human beings. Names, phone numbers, and notes that somebody typed in a hurry. "Mrs So-and-so is on holiday until the tenth, please ring her daughter."

Does the new company need that? So Priya agrees with the client which personal data really has to move.

What the new company needs, she keeps. And she records the basis for the transfer, in line with UK GDPR. In the job history, she replaces the names of the engineers with codes for their roles. And all the other personal data comes out.

**CHALLENGER:** We've already emptied the name column. Isn't that enough?

**ADA:** Look in the notes as well. People don't write names only where you ask them to.

The article links to the guidance from the ICO, the UK data protection regulator. What it means for your own contract is something for your data protection lead, or a lawyer.

## Part 4 (289 words, about 1.9 min)

### Build it so that you can do it twice

**ADA:** Now for the extract itself. The client wants a trial in week four, and the final one on the last day.

There's a quick way to do that. Somebody exports everything by hand, and it looks fine. And on the last day, somebody does it by hand again. But a different somebody, in a hurry, with a slightly different filter.

Priya's team doesn't do that. They write scripts that can run again. The same one each time.

And every extract comes with a control sheet. It's one simple page. How many rows are there for each site? How many assets of each type? What's the earliest date in the history, and the latest? And how many attachments does each site have?

Think of it as the slip of paper in a parcel. It tells you what should be inside, before you open it.

### What the trial found

**ADA:** And then week four comes, and they run the trial.

It isn't pretty. Three hundred assets belong to a site that closed two years ago. And for one thousand, one hundred attachments, there's a record, but there's no file. The file is simply gone from the storage.

**CHALLENGER:** So the extract is broken.

**ADA:** No. The extract is telling the truth. Those faults were already in the old system. Nobody had seen them, because nobody had ever looked.

So what does Priya do with them? She doesn't hide them. And she doesn't quietly repair them on her own, either. She writes them in a log, with a proposal beside each one. And the client decides, one by one.

And they've got time to decide, because it's week four. If you find the same thing on the last day, it isn't a decision any more. It's a bad evening.

## Part 5 (213 words, about 1.4 min)

### Four answers in one name

**ADA:** Now, back to those certificates.

A certificate is only useful if somebody can find it. If it's called "scan zero zero three seven, final, new", then you've got a file, but you haven't got evidence.

So the team gives every file a name with the same pattern. Four parts. The site. The asset. The kind of document. And the date.

And look at what that does. Where is it? Which equipment? What does it prove? When was it done? Four questions, and you can answer them all without opening the file.

Then there's an index, another simple table. It connects each file to its asset, and to the job where it was made.

This matters most for fire, gas, electrical and water hygiene. The new company will have to prove compliance from day one. Not from the day when they finally find the folder.

### Think about Monday

**ADA:** Try to picture the person who arrives on Monday morning. It's a new building. The telephone is already ringing. And somebody asks to see the last inspection for the boiler.

With one big folder, and thousands of files, that's a very long morning. With the index, it's a search, and then a cup of tea.

You'll probably never meet that person. But you can still be kind to them.

## Part 6 (246 words, about 1.6 min)

### The last day

**ADA:** So here's the last day again. The boxes, and the cake. Only this time, it's quieter.

After the cut-off time, the team refreshes just one thing. The open work. Because people kept reporting problems until this morning, as people do.

Everything goes to the client, through the client's own secure file transfer. Nobody carries it out in a pocket.

Then the client takes the control sheet, and checks the files against it. The rows, the types, the dates, the attachments. They match. And the client signs.

**CHALLENGER:** And then we can all go home?

**ADA:** Nearly. There's one more thing, and it's easy to forget when you've got your coat on. The company that's leaving still has the client's data in its own systems. So it removes that data, as the contract requires. And then it confirms that in writing.

The door closes properly. From both sides.

### What made the difference

**ADA:** There was no clever software in this story. There was one person with a name, and one page that both sides had signed.

There were scripts that could run twice, so the last run was routine. There was a list of problems, so the client could decide early. And there was evidence that was tied to its asset, and not lying in a big pile.

And here's a nice thought. If you're the company that's arriving, turn the method around. What you'd like to receive on your first day is exactly what you should ask for. It makes a strong start.

## Part 7 (166 words, about 1.1 min)

### Look for one certificate

**ADA:** Here's one small thing for this week, even if your contract still has years to run.

Choose one important asset. A boiler, or a fire alarm. Then ask a colleague to find its latest certificate. Don't help. Just make the tea.

If it's there before the kettle boils, wonderful. If it isn't, you've found the first job in your exit plan. And you've got plenty of time.

### Close

**ADA:** The article is on the SCAITECHS website, with the one-page scope, the control sheet and the six steps.

And at ten to five on that last Friday, somebody did ask where the fire certificates were. Priya already had her coat on. She smiled, and said, "Sheet two."

A good exit is the best reference that you can leave behind. She also left the rest of the cake.

**NARRATION:** Thanks for watching. The contract, the people and the figures were invented. Your own contract, and your own legal and data protection advisers, decide what you must hand over, keep or remove.
