# Power BI on MRI Evolution: A Reporting Model That Lasts: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1474. Estimated runtime at 150 wpm: 9:50 plus a 20 s end card.

## Part 1 (75 words, about 0.5 min)

### Hook

**NARRATION:** Two reports, same contract, same month. One says seventy-eight point nine per cent on time. The other says eighty-eight point two.

Both are correct.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll see where those two numbers come from, and how to build a Power BI model on MRI Evolution data that survives a new release, a new contract and a new report author.

## Part 2 (252 words, about 1.7 min)

### The second year

**ADA:** The first report on MRI Evolution usually goes well. Somebody clever builds it, people like it, and they ask for another.

Two years later there are fourteen. Each one carries its own copy of the logic.

Then a release changes a column. Or a contract changes a rule. Or the clever somebody gets a new job.

Now every report needs repair, and nobody is sure which number was right in the first place.

Reports don't age because of Power BI. They age because the knowledge sits inside the pages. So we'll move it, one piece at a time.

### Ask about the way in

**ADA:** Before that, be fair to what you already have. MRI's service definition of January 2026 describes a dashboard, a report designer, export to Excel, and a report engine based on Microsoft's Reporting Services. For lists and printed forms, use them.

Power BI earns its place when you need trends, several sources, or one model for many audiences.

How it reaches the data depends on your hosting and your contract. It may be a reporting copy, a scheduled extract or an interface. That same document doesn't mention Power BI, or direct database access for customers. So confirm the route with MRI, and keep the written answers to four questions.

Which read-only route is supported for our hosting?

How old can the data be, and at what hour is it complete?

How will you tell us about structure changes before a release?

And what happens to the route, and to our data, when the contract ends?

## Part 3 (297 words, about 2.0 min)

### A promise in the middle

**ADA:** Now the most useful layer in the whole design. It's also the thinnest.

Between the source and Power BI, you put a set of database views. A view is a saved query that behaves like a table. Power BI reads the views, and nothing else.

Think of it as a promise. These columns, these names, these types.

When the source changes, you repair the view. The model doesn't notice. The reports don't notice. Your colleagues certainly don't notice, which is the nicest thing anyone can say about a data platform.

The view also translates the status codes, once, in one place. And if a new code appears that nobody has mapped, it shows the word unmapped. It doesn't hide the job. A new code should be a question, not a hole in your figures.

### What the promise is worth

**ADA:** Let's put hours on it, with an invented example. One column is renamed in the source, and you have those fourteen reports.

If each report reads the source directly, each needs three hours. That's forty-two hours. One word changed, and somebody lost a week.

With the views, you spend two hours on the view. Then you check each report for fifteen minutes. Five and a half hours in all.

**CHALLENGER:** Nice, but how do we find out that a column has changed?

**ADA:** You ask the database every night.

Write the columns you expect in a small table. A read-only query compares that list with what's really there, and returns one row for every broken promise. No rows, good night. The query is in the article.

Run it after each release too, in the test environment, before users see anything.

It only checks the shape, though. A column can have the right name and the wrong contents. For that, we need to talk about words.

## Part 4 (364 words, about 2.4 min)

### Sign the words first

**ADA:** Back to our two percentages. The example is invented, but you may recognise the meeting.

Nineteen tasks were due in January. Seventeen were completed. Fifteen of those were on time.

The first report divides fifteen by nineteen, all the tasks that were due. Seventy-eight point nine.

The second divides fifteen by seventeen, only the tasks that were finished. Eighty-eight point two.

Where did the other two tasks go? They were late and still open. In the second report they simply disappeared.

**CHALLENGER:** So the second report is wrong.

**ADA:** No. It answers another question. How punctual is the work we finish? That's worth knowing.

But a client who asks, did you do what was due, needs the first one.

The fault was that both had the same name. So keep both, and give them different names. On-time per cent counts everything due. On-time share of completed counts only finished work.

A measure is an agreement in plain words. DAX, the formula language of Power BI, only carries it out. If the words were never agreed, a perfect formula just gives you a precise misunderstanding.

### Four things for every measure

**ADA:** So give each measure four things.

The wording: one sentence that its owner signs.

The date: which date decides the period. Due in January and completed in January aren't the same list of tasks.

The exclusions: what you leave out, and why. Cancelled tasks, for example.

And a test: a small sample where you already know the answer.

Put them in a dictionary that people can read without opening Power BI. The article comes with a workbook to start from. It has seven measures, twenty invented tasks, and a test sheet for six of the measures. You load the tasks into a test copy, type what your report shows, and it answers pass or explain.

### The backlog trap

**ADA:** One measure deserves its own warning, and that's the backlog.

Say you have twenty open tasks, every day, for thirty days. How many is that for the month? Twenty. But if the report adds up the daily figures, it says six hundred.

A backlog is like the water level in a tank. You read it at the end of the period. You don't add up the readings.

## Part 5 (275 words, about 1.8 min)

### One model, thin reports

**ADA:** Now you have clean views and signed words. Where do they live?

In one shared model. Each report on top is a thin report: it has pages, but no data and no logic of its own.

Correct the model once, and every report gets the correction.

Put that model in its own workspace, with few editors. Give report authors permission to build on it, not a copy of the file. A copy of the file is how you got to fourteen.

Filter contracts and sites with row-level security, and test it with a Viewer account. The filter doesn't apply to workspace admins, members and contributors.

One honest caution. A shared model spreads mistakes just as fast as corrections. So it needs a routine for change.

### The route of one change

**ADA:** Say a contract manager wants a new exclusion.

They ask in plain words. You raise the version in the dictionary. You change the model on a separate copy, a branch, and run the sample tests.

Then comes the step that matters most. You compare last month, before and after, and the owner signs the difference. Only then do you release it, and tell the readers.

Power BI can help here. Save the model as a project, and it becomes a folder of text files. Git, a tool that keeps the history of files, can then show each change line by line.

**CHALLENGER:** What about the months we've already sent to the client?

**ADA:** Decide that before the change, not after. In a contract report, figures already issued normally stay as they were, and the new rule starts on a date. Agree it with the contract manager, and write it in the dictionary.

## Part 6 (140 words, about 0.9 min)

### Easy mistakes

**ADA:** Three mistakes come back again and again.

The quick report that reads the source directly, just this once. It becomes report fifteen.

The measure with a good formula and no owner. When somebody challenges it, nobody can defend it.

And the report that nobody opens, but everybody maintains. So once a year, give the model a service. Which reports had no readers? Which measures appear nowhere? Which codes no longer exist? Give notice, then retire what nobody claims.

### Tomorrow morning

**ADA:** Tomorrow morning, take the one percentage that people argue about most. Only one.

Find every report that shows it. Write down, for each, what it divides by what.

If you find two answers, don't choose a winner yet. Give them two names, and take the sentences to the person who owns the contract.

Then ask MRI the four questions about the route.

## Part 7 (71 words, about 0.5 min)

### Close

**ADA:** Views with stable names. Words with a signature. One model, many thin reports. None of it is glamorous, and that's rather the point. The model that lasts is the one a stranger can repair.

The article on the SCAITECHS website has the view, the nightly check, the measures and the dictionary workbook.

**NARRATION:** Thanks for watching. The names and figures here were invented, so check your own route and release with MRI.
