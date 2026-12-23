# From CSV to Maximo: Load Data With Pentaho, SSIS and the Integration Framework: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1649. Estimated runtime at 150 wpm: 10:60 plus a 20 s end card.

## Part 1 (150 words, about 1.0 min)

### Hook

**NARRATION:** There's a metal label on a pump. It says zero, zero, four, one, seven.

On Friday afternoon, somebody opens the asset file in Excel. He looks, and he saves it.

On Monday, the file says four, one, seven. The pump hasn't moved. But as far as the file is concerned, it's a different pump.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The pump, the label and the man who only wanted a look are all invented.

But the trap is real. Excel removes the zeros at the front of a code. And a lot of the data that enters Maximo starts its life as a CSV file.

So today, we take that file all the way in. By the end, you'll have a load that you can run again safely, and a count that somebody is happy to sign.

## Part 2 (321 words, about 2.1 min)

### The door at the front

**MARK:** The file might be an asset survey. Or a contractor's export, or a supplier's list of spare parts. And somebody always has the same idea.

**CHALLENGER:** Why don't we just insert it into the tables?

**MARK:** Because the tables aren't Maximo. They're only where Maximo keeps its things.

If you write straight into them, you skip the business rules. The key values and the status history can get out of step. And you can create a record that the application refuses to open.

So don't climb in through the window. Use the front door. It's called the Maximo Integration Framework, and it checks every record as if a user had typed it.

Before that door, you need a tool that prepares the data. People call it an ETL tool. It extracts, it transforms, it loads.

And between the file and the door, you need a staging area. Think of it as a table in the hallway, where you unpack everything before you carry it inside. The raw rows go there. So do the translations, and the rejects, each with its reason. It's your evidence.

### Four ways through it

**MARK:** The front door has four lanes. The rules are the same in every lane. You choose by volume, by order, and by who's going to run it.

If you have high volume, or a strict order, use XML messages. They arrive over the web or in a folder, and they wait in a queue. One kind of queue gives you speed. The other keeps the order.

If it's a one-off load, an administrator can import the file directly. A flat file needs a definition that supports it, so check that first.

If you want an answer for each record, use the JSON interface. It suits scheduled jobs.

And for small loads and quick fixes, there's MxLoader. It's a free Excel tool from the community. It isn't an IBM product, and it isn't meant for large loads or scheduled ones.

## Part 3 (265 words, about 1.8 min)

### Read the file before you trust it

**MARK:** Now, back to our file. Before you map anything, get to know it.

Count the rows. Look at the different values in every column that holds a code. Look for blanks where there shouldn't be any. And look for duplicates on the business key. That's the number people really use, like the asset number together with its site.

A CSV file also has its own bad habits. You've met the zeros. There are three more.

A comma inside a piece of text can push every column one step to the right. Suddenly, the manufacturer is a date.

And dates are worse. The third of April, or the fourth of March? The file won't tell you.

And then there's the encoding, which decides how letters are stored. If you guess it wrong, somebody's name arrives full of strange symbols.

Fix each of these once, inside the job. Not by hand, in the file. Then every rerun reads the file in the same way.

### A dictionary with an owner

**MARK:** Next, the words. The source says "running". Maximo wants its own value. Status, type of work, classification, unit of measure. They all need a translation.

Put it in staging, where people can read it. And give it an owner in the business. Not the developer. Somebody who knows what the word means on site.

**CHALLENGER:** What if a value isn't in the list? Can't we use a default?

**MARK:** Please don't. The error goes away, but the problem moves in quietly.

A value without a translation should stop its record, with a clear reason. A silent default is the hardest error to find after go-live.

## Part 4 (272 words, about 1.8 min)

### Safe to press twice

**MARK:** Now we build the message. And you should be able to send it twice.

Rehearsals mean reruns. Something fails halfway, you correct it, and you start again. What happens to the records that already went in?

With an XML message, you can tell Maximo to add or change. If the asset is new, create it. If it exists, update it. So you can run it again, and you still have one pump.

The JSON interface can carry many records in one call, and it gives you a status for each. Write those answers back into staging.

But be careful. The JSON example in the article sends new records. So test a second run, on records that already exist, before you rely on it.

### Same recipe, different kitchen

**MARK:** So which tool do you build it in? Pentaho, or SSIS? That's Microsoft's integration tool for SQL SERVER.

Here's the relaxing part. The recipe is the same. Read the file and tidy it. Translate the codes. Check every row. Build the message. Send it. Only the names of the pieces change.

The check matters most. That's where bad rows leave, with a reason, before they reach Maximo.

In Pentaho, you build one flow for each kind of record, and a job runs them in order.

With SSIS, there's one thing to know. It has no built-in way to call a web interface like this one. So you call it from a script, or you let SQL SERVER build the message, and send it in batches.

And if you build the message with a view in the database, anybody can see exactly what will be sent, before you send it.

## Part 5 (219 words, about 1.5 min)

### Parents first

**MARK:** When a record arrives, Maximo checks what it refers to. So a parent has to be there before its child.

That means loading in waves. Locations and assets go early, because so many other records point at them. The exact order depends on your scope.

And use the business keys to connect everything. The asset number, with the site. Never the internal number, because Maximo makes its own.

Families of locations need more care. A building has floors, and a floor has rooms. You can load each level as its own wave. Or you can sort them, parents first, and use the queue that keeps the order.

Either way, look before you send. Is the parent there? If it isn't, hold the child back in staging, with a reason. Don't let it go and fail inside the queue.

### Tell somebody

**MARK:** And before a large load, talk to the people who run the system.

**CHALLENGER:** It's only data. What could it disturb?

**MARK:** A new record can wake things up. A message to another system. An escalation. A workflow. They were all designed for one record at a time, and you're about to send thousands.

So check together what would react, and agree whether to pause it. And if order doesn't matter, let several workers share the queue, so you finish inside your window.

## Part 6 (237 words, about 1.6 min)

### Three places, and no fourth

**MARK:** The load has finished. Has it worked?

Messages that fail inside Maximo go to a screen called Message Reprocessing. You can correct them there, and send them again. But don't rely on that screen alone.

After each wave, ask Maximo for the keys that you loaded, and compare them with staging. Every row of the source should be in one of three places.

It's loaded, because you found its key in Maximo. Or it's rejected, and it's in your report with a reason. Or it's waiting on that screen, until somebody corrects it.

Let's use invented numbers. The file had one thousand rows. Nine hundred and seventy are loaded. Twenty-two are rejected. Eight are waiting. That's one thousand.

Then the data owner signs the count, and the load is closed. If it adds up to nine hundred and ninety-nine, it isn't closed. Somewhere, there's a pump with no home.

### Which tool, then?

**CHALLENGER:** So which one is best?

**MARK:** The one that your team can run when you're on holiday.

MxLoader suits small changes that the business looks after. Pentaho suits mixed platforms, and teams that want an open-source tool that they can run anywhere. SSIS suits organisations that already run SQL SERVER.

And three things stay the same, whatever you choose. The message goes through the front door. The translations live in staging, where people can review them. And you can run the job again, as often as the rehearsals need.

## Part 7 (185 words, about 1.2 min)

### One file this week

**MARK:** Here's one small thing for this week. Take one CSV file that somebody plans to load.

Don't open it in Excel. Open it in a plain text editor. Count the rows. Then look at three things. Do the codes still have their zeros? Can you tell the day from the month? And in one column of codes, how many different values are there?

Then ask who owns the translation of those values. A long silence means that you've found your first task.

### Close

**MARK:** The article is on the SCAITECHS website, with the two message examples, and the steps for Pentaho and for SSIS.

And our pump? The check compared the codes with the asset register, and four, one, seven wasn't there. So the row stopped in staging, with a reason. They went back to the original file, and somebody fixed the reading rule. The zeros came home, and nobody had to repaint the label.

**NARRATION:** Thanks for watching. The pump, the file and the numbers were invented. Check the documentation for your own version, and test every load on a copy before you run it for real.
