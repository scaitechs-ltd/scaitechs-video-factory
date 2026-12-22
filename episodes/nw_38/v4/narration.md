# The Customisation Effort Workbook: From an Inventory to a Plan You Can Staff: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1511. Estimated runtime at 150 wpm: 10:04 plus a 20 s end card.

## Part 1 (107 words, about 0.7 min)

### Hook

**NARRATION:** Here's a project with twenty-four customisations. Somebody adds up the work on each one, and gets a hundred and sixty-nine days.

The real total is two hundred and fifty-eight. Nobody made a mistake in the sum. They just stopped adding too early.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

That project is invented, and we'll use it all the way through. By the end, you'll know how to turn a list of customisations into days, how to correct those days with five small samples, and how to check whether your team can really do the work.

## Part 2 (390 words, about 2.6 min)

### From a list to days

**MARK:** A customisation is anything your organisation added to Maximo beyond the standard product. A Java class, a script, a changed screen, a database trigger.

I'll assume two things are done. You have a list, and every item on it has a decision: retire it, replace it with a standard function, convert it to a script, or keep it.

If the list is still thin, let Maximo start it. The article has a query that changes nothing. It just lists the automation scripts and the custom Java classes. It's a start, no more. Some of those scripts came with the product, so compare the result with a clean installation.

Then give each item a size, from extra small to extra large, by comparing it with items you already know.

### Three facts that change the size

**MARK:** Now three plain facts correct that first guess.

Can you find the source code? If not, go one size up. Somebody has to work out what the thing does before they can touch it.

Does it have an owner? If not, one size up again. Without an owner, nobody can say whether the result is right.

And does it touch an area that changes in the move? Sign-in, queues, attachments, file paths or screens. If so, add twenty-five per cent to the days.

There's one exception. If you're retiring the item, the size stays where it is. You don't need to understand a thing completely to switch it off. You do need to ask who'll miss it.

### A table instead of a feeling

**MARK:** Next, a small table gives the days for each decision and size. Our values are invented, so look at the shape.

Retiring a medium item takes one day. Converting it to a script takes four. Keeping it in Java takes six. And testing goes on top: sixty per cent more for the script and for the Java.

**CHALLENGER:** Why does keeping something cost more than changing it?

**MARK:** Because keeping Java isn't leaving it alone. Releases of Maximo Manage nine point two from April 2026 run only on Java 25. IBM advises you to recompile custom Java and test it. So a class you keep is a class you rebuild, and then prove.

The table also doubles the days when you replace an item with a standard function. The building is small. But real users have to try the standard way of working, and they'll have opinions.

## Part 3 (202 words, about 1.3 min)

### Let five items correct the rest

**MARK:** Now for the part I like best. Your team isn't the average team, and our table certainly isn't about you. So measure.

Take five typical items through the whole cycle, early. Understand, build, deploy, test, sign off. Then put the real days next to the estimate.

In our example, the five were estimated at twenty-eight days. They took thirty-two point two. Divide one by the other and you get one point one five.

That's your calibration factor. Multiply every other item by it.

**CHALLENGER:** Five items out of twenty-four. Isn't that a bit thin?

**MARK:** It is, and you should say so. It's still five more than most debates are based on.

And the same sample gives you a range. The best of the five took one point oh five times its estimate. The worst took one point two five. Run the plan with each of those, and the total goes from about two hundred and forty days to about two hundred and seventy-five. The real result can still land outside, and it's honest to tell people that.

Pick dull items for the sample. The strangest class in the system is a great story, and it teaches you very little about the other twenty-three.

## Part 4 (265 words, about 1.8 min)

### What the total leaves out

**MARK:** Back to the hundred and sixty-nine days. Where do they go?

Five Java items take seventy-six of them. That's forty-five per cent of the work, in five rows. Seven conversions to script take sixty-one. Three retirements take less than three days between them.

Now keep adding, because items aren't the whole project.

Some customisations will turn up late. Allow fifteen per cent: about twenty-five days.

Some work is fixed, however many items you have. The build pipeline, the test set-up, three rehearsals. Forty days.

And somebody has to coordinate it all. Ten per cent on top of everything so far, which is another twenty-three.

Now you're at two hundred and fifty-eight. About half as much again. If the sponsor only ever sees the first number, you'll be back in that office asking for more, and it won't be a nice meeting.

### What the decisions were worth

**MARK:** There's good news in the same file. The workbook also calculates what would happen if every item simply stayed as it is. Two hundred and forty and a half days of item work, against just under a hundred and sixty-nine. The decisions save about seventy-two days, or thirty per cent.

Not every decision pays today. In our list, a procedure runs in the database every night. Turning it into a script costs about fifteen days. Leaving it alone costs under five.

So why move it? Because of the next time. IBM's migration guide asks you to disable custom triggers, procedures, views and synonyms before the upgrade, and to apply them again afterwards. Leave the procedure in the database, and that chore stays with you.

## Part 5 (235 words, about 1.6 min)

### Check the work against the people

**MARK:** You have a total. You still don't have a plan, because an estimate without people is a wish.

So split the work into waves. A wave is a few weeks, a few people, and a group of items that belong together. Then ask how many days a person really has. In our example it's three and a half a week. Support and meetings eat the rest.

Three waves, three people. The first holds work order logic, and it's eighty-three per cent full. Fine.

The third is integration, sign-in and screens. Ninety-seven per cent. Tight.

And the second, with purchasing, stores and the database, is at a hundred and sixteen per cent. Seventy-three days of work, and room for sixty-three.

**CHALLENGER:** So we ask for another person.

**MARK:** That's the usual reaction. Read the warnings first.

Two items in that wave are a size larger than they need to be. One is a stock calculation with no source code. The other is our nightly procedure, and nobody owns it.

So the team spends a week asking questions. The source turns up in an old repository. An owner turns up in maintenance.

The stock calculation falls from twenty-two days to eleven. The procedure falls from almost fifteen to just over seven. The wave drops to eighty-six per cent, and the whole project falls from two hundred and fifty-eight days to two hundred and thirty-four.

Two answers. No new person.

## Part 6 (143 words, about 1.0 min)

### Three mistakes

**MARK:** Three mistakes to avoid.

The first is filling every wave to the top. If a wave is loaded above eighty-five per cent, write down why you think that's all right.

The second is giving away the spare wave. Our plan has a fourth one, three weeks long, for the items found late. Sooner or later somebody will ask for those weeks as a favour. Don't. Late items always have a name in the end.

The third is forgetting who does the rest. The waves hold only the work on the items. The fixed work and the coordination need people too, and they're often the same people, on a different line of the spreadsheet.

And if you estimate interfaces in a separate file, keep each piece of integration code in one of the two. Counting it twice doesn't get it done twice as well.

## Part 7 (169 words, about 1.1 min)

### Tomorrow morning

**MARK:** So, tomorrow morning. Open your list and add two columns. Source found, yes or no. Owner found, yes or no.

Every "no" is a question, and questions are cheaper than days. Send the first five before lunch.

Then choose your sample. Five ordinary items, a mix of decisions, started this month. Write the estimate down before you begin, or you'll remember it as whatever it turned out to be.

And when you show the total, show it as a range, with the version, the date and the assumptions on the first page.

Update it after each rehearsal, and keep the old versions. They're next year's calibration.

### Close

**MARK:** The workbook is free, in Excel, and it's linked in the article on the SCAITECHS website. It has the twenty-four invented items, and formulas for sixty of yours.

A list tells you what you have. Now you can tell people what it takes.

**NARRATION:** Thanks for watching. The figures were invented, so replace them with your own, and check IBM's documentation for your release.
