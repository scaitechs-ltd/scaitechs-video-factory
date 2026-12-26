# DataStage Today: Stay, Move to the Cloud Version, or Replace?: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Asks the questions: Ada. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DataStage = "data stage"; watsonx.data integration = "Watson X data integration"; OpenShift = "open shift"; Lakebridge = "lake bridge"; ISX = "I S X"; XML = "X M L"; IBM = "I B M"; AI = "A I"; BASIC is read as a word. Read at about 150 words a minute.

Spoken words: 1472. Estimated runtime at 150 wpm: 9:49 plus a 20 s end card.

## Part 1 (122 words, about 0.8 min)

### Hook

**NARRATION:** Three hundred DataStage jobs run in one company. One group wants to replace them. Another group wants to keep them. The discussion lasts for months.

And nobody in the room knows that sixty of those jobs are already dead.

**MEI:** I'm Mei, an AI-generated presenter.

That company is invented, and so are its numbers. This is general information, not advice for your contract, and the sources are in the article.

You'll learn how to choose between staying, moving and replacing. We'll count what you really have, test the difficult jobs, and do the sum with your own hours.

Versions, names and support dates change. We read parts of the publishers' pages in December twenty twenty-six. So check the official page before you decide.

## Part 2 (299 words, about 2.0 min)

### Three roads

**MEI:** Here's the short answer. Don't start with the product. Start with the list of jobs, because the answer may differ from group to group.

Stay, when the jobs are stable, IBM confirms support in writing, and no other plan forces a change. You have no project now. But the skills become rare.

Move, when you have many useful jobs and people who can run them, and a test shows that most of them convert. The newer version runs on Cloud Pak for Data, which you install on OpenShift, or as a service in IBM's cloud. You keep much of the logic. You also get a new platform to run.

Replace, when only a few jobs remain, or when you already run another platform well. It's a chance to simplify. But every rule must be tested again, and two systems run for a time.

There's also a road between staying and moving, called a remote engine. The work runs at a place you choose. But the engine still needs outgoing connections to IBM. If your data may not leave your network, ask IBM exactly which information goes out. And ask about its status, because IBM's own pages weren't consistent when we read them.

### The rumour

**CHALLENGER:** I've heard that support for the old version has ended. Doesn't that decide it?

**MEI:** Be careful with that sentence. We found no single end date for the whole of release eleven point seven. One withdrawn edition had a date, and it has passed. For other editions, we saw no date.

So look up your own product number, not only the name. Then ask IBM, in writing, when normal support ends, and if you can pay for an extension. And ask about the operating system and the database underneath.

A rumour shouldn't set the date of your project.

## Part 3 (267 words, about 1.8 min)

### Count what you have

**MEI:** Now the list. Each job that you retire is a job you don't convert, test or pay for.

Export the job names. Add the last successful run from the logs. Note the sources, the targets, and any code written by hand. Then find the person who would notice if the job stopped. That step often takes longest.

A job that hasn't run for thirteen months is a candidate to retire. It isn't proof. A yearly job may run only once, and a disaster plan may need another. So ask the owner, switch it off for an agreed time, and keep a copy.

And look outside DataStage too. A scheduler or a script may start the job, or wait for its file. Those links aren't in the job itself, and they often break on the first night after a move.

### The parts that resist

**MEI:** Next, mark the parts that don't move easily. Look for server jobs, which are an older type. Look for routines, shell commands and files on local disks.

What happens to server jobs isn't confirmed in the pages we read. So ask IBM, and test one.

Sequences become pipelines. Check that the conditions and the restarts still work in the same way.

There's a trap in the import as well. If a flow with the same name already exists, IBM's command skips it by default. You import a second time, you test, and you may be looking at the old version. You can choose to replace it, but then you lose any repair you made by hand. So use a separate test project, and export your repaired flows first.

## Part 4 (186 words, about 1.2 min)

### Test the worst jobs

**MEI:** A demonstration converts an easy job. Your decision depends on the difficult ones.

Choose about twelve. Four simple ones, four typical ones, and four that people are afraid of.

Export each job, import it, and note every message. Repair it by hand, and write down the hours. Then run the old version and the new version on the same frozen input.

Give each version its own test target. If both write to the same tables, they can double or overwrite rows, and the comparison proves nothing.

**CHALLENGER:** If a job imports without an error, why test it again?

**MEI:** Because an import without an error only tells you that the job was imported. It doesn't tell you that the job works.

Compare the results in three levels. First, the number of rows. Then one total for each important amount. Then the values of each row, by key. Look closely at empty values, rounding and dates.

If everything is equal, that type of job is proven. If not, find out why before you convert more.

And keep those repair hours. They're worth more than any promise about automatic conversion.

## Part 5 (202 words, about 1.3 min)

### Do the sum

**MEI:** Let's go back to our invented company with three hundred jobs. After the test, it makes four groups.

Sixty jobs can retire. That's fifteen days, just to check them. A hundred and fifty convert as they are, in seventy-five days. Seventy need rework, and that's a hundred and forty days. And twenty must be designed again, for a hundred and twenty.

Together, three hundred and fifty days.

Now look at the last group. Twenty jobs are only seven per cent of the list. But they take thirty-four per cent of the days.

That's why the average job tells you so little. Your budget is hiding in the hard ones.

And the sum isn't complete. Add the platform, the training, the user tests, and the time when both systems run. Do it for every road, including the first. Staying also costs licences, servers and rare skills.

### Questions about the price

**MEI:** We give no prices, because they depend on your contract. But get some answers in writing. Do you pay for capacity, for use, or for a package? May the old and new versions run together, and for how long? Do test systems need a full licence? And in which format can you take your jobs away later?

## Part 6 (267 words, about 1.8 min)

### What a converter says

**MEI:** What about tools that convert the jobs for you?

One useful example is Lakebridge, from Databricks Labs, because its documentation is open. It takes DataStage exports, but only in XML format, and creates notebooks for Databricks.

It also tells you its limits. It doesn't convert DataStage routines. It shows you their code, so a person can decide what to write again. And it turns a lookup into a left join. So if a key is in the reference data twice, that row comes back twice.

Its template for writing to tables adds rows. Unless you change it, a second run can add the same rows again. The project says it's for exploration, and it has no support agreement.

**CHALLENGER:** So can AI do the rest?

**MEI:** Some of it. AI can describe an old job in plain language, group similar jobs, and draft test cases. That saves reading time.

But it can't tell you if a strange rule is a mistake, or an agreement from ten years ago. A person has to approve each rule. And give it exports without passwords, server names or personal data.

Remember one more thing. Three hundred old jobs can become three hundred new scripts that nobody understands. So first ask which jobs do the same thing.

### Two answers

**MEI:** In our story, the company retired the dead jobs. It moved the finance loads that converted well. And it rebuilt the simple file copies on a platform it already had.

A mixed answer isn't free, because two tools need two sets of skills. Accept it with an end date, or with a clear line between the two.

## Part 7 (129 words, about 0.9 min)

### Tomorrow morning

**MEI:** Tomorrow morning, don't book a sales meeting. Export the list of your jobs, and add the last run of each one.

Then take the ten oldest dates, and ask one question. Who would notice if this stopped?

Later, write the decision on one page. Stay, move, replace, or not yet. "Not yet" is an honest answer when nobody knows what the jobs do. And set a date to look again, even if you stay.

The article on the SCAITECHS website has the tables, the four groups and the checklist.

### Close

**MEI:** Decide for groups of jobs, not for the whole tool. And let the difficult jobs speak first.

**NARRATION:** Thanks for watching. The company and its figures were invented. Confirm versions, support and prices with the publisher, in writing, before you decide.
