# Development, Test and Production for Power BI Reports: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; Power BI = "Power B I"; SQL = "sequel"; PBIR = "P B I R". Read at about 150 words a minute.

Spoken words: 1443. Estimated runtime at 150 wpm: 9:37 plus a 20 s end card.

## Part 1 (94 words, about 0.6 min)

### Hook

**NARRATION:** Friday, half past four. An author corrects one label on a cost report, and publishes. On Monday, all the costs are too low.

The label was right. The model behind it held only five thousand rows.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, and the sources are in the article. The Friday story is invented, and we'll come back to it.

You'll learn how to use three workspaces, who should publish in which one, what a pipeline carries and what it leaves behind, and how to do the same without paid capacity.

## Part 2 (252 words, about 1.7 min)

### One workspace, eighty testers

**MARK:** A workspace is the shared folder of Power BI. It holds the reports, and the semantic models behind them.

Many teams have only one. The author changes a measure and publishes. Eighty readers see the result at once, right or wrong. In a way, that's a very large test team. They just didn't apply for the job.

Three workspaces solve this. The author works in development, with a small set of data. A second person checks in test, with full data. And readers see only production.

Do you need that for every report? No. Use it when people make decisions, payments or contract statements from the numbers. For a page that one team uses for itself, one workspace and a careful author are enough.

### Who may do what

**MARK:** A workspace has four roles. A Viewer can only read. A Contributor can create and change content. A Member can also publish the app, and add people with lower rights. An Admin can do everything, including deleting the workspace.

For a small team, here's a suggestion. The author is a Contributor in development and in test. But in production, the author is only a Viewer.

That's the cell that matters. If authors can publish to production, somebody will do it, on a busy day. Probably a Friday.

A release owner publishes. The reviewer reads the test workspace. If you use a pipeline, the release owner needs admin rights on that as well. And readers don't go into any workspace. They get the app, the published package of reports.

## Part 3 (219 words, about 1.5 min)

### Editors see every row

**MARK:** Two rules about people.

Give the roles to security groups, not to single persons. When somebody leaves, one change removes them everywhere.

And remember that row-level security filters only people without edit rights. An Admin, a Member or a Contributor sees all the data. So think twice before you give a contract manager the Contributor role, just to be helpful.

### What the pipeline leaves behind

**MARK:** Power BI and Fabric have a tool for carrying the change. It's called a deployment pipeline. It copies content from one stage to the next. You can have from two to ten stages, and three is the default. Choose the number with care, because it's permanent.

And now the part that surprises people. The pipeline copies the design. It doesn't copy the running service.

The report pages travel. So does the model, with its measures and relationships. But the data doesn't travel. Nor does the refresh schedule, nor the credentials. The people in the security roles stay behind too, and so does the app.

**CHALLENGER:** So I press Deploy, and production doesn't even work?

**MARK:** The first time, that's quite possible. You still link the gateway connection, set the refresh schedule, add the groups to the security roles, refresh the model, and publish the app.

Later deployments keep those settings. But the app needs an update by hand, every single time.

## Part 4 (256 words, about 1.7 min)

### The model doesn't wait

**MARK:** If you forget the app, readers see the old report pages. And it gets stranger. Microsoft says that changes to a semantic model take effect at once, also for readers of the app.

So between the deployment and the app update, old pages work with a new model. Do all three in one quiet period: deploy, refresh, and update the app.

Decide who makes the first deployment, too. That person becomes the owner of the new models. So choose somebody who'll still be here next year, not a contractor in the last week.

### Point each stage at its own data

**MARK:** Now the data. If the test report reads the development database, your test proves little. If development reads production, one heavy query can disturb real users.

So use a parameter for the server, and another for the number of rows. In development, you load five thousand rows, and the file stays small. In test and production, you load all of them. The article has a short example, checked by reading only. So try it with your own source first.

A deployment rule changes that value when the content arrives in a stage. You set the rule once for test, and once for production. But it takes effect at the next deployment, not at once. It works only between data sources of the same type. And you must own the model to create one.

Now you know what happened on that Friday. The author's file still had the row limit from development. Nobody carried it through the stages, so nothing changed the limit back.

## Part 5 (322 words, about 2.1 min)

### Say the number before you look

**MARK:** How do you know that a release is good? A second person opens the test report beside production, and compares a few totals. Always the same ones. And you write the expected difference before you look.

Here's an invented release. The change moves cancelled jobs out of the completed count. There were a hundred and twenty-seven of them in October.

Jobs logged in October? The same in both. Good.

Jobs completed? Four thousand three hundred and ninety-five in production. Four thousand two hundred and sixty-eight in test. The difference is a hundred and twenty-seven. Exactly what we wrote down. It's tempting to stop here, and go home happy.

Open jobs? No change. Fine.

And then the last line. Jobs with no site. Production has none. Test has eighteen.

**CHALLENGER:** Eighteen out of thousands. Couldn't you release it, and repair that next week?

**MARK:** No. That line stops the release. The new version lost the site of eighteen jobs, and nobody had asked for that. The change itself was perfect. That's exactly why you compare the things you didn't mean to change.

### The way back

**MARK:** Prepare the way back before the release. You won't have time for it afterwards.

Save the file of every release, with a version number and a date. Microsoft says you can't download it from a stage after a deployment. Keep those files in a shared library, not on one laptop. Usually, you return by publishing the previous version in development, and deploying it again. Time that once, on a calm day.

And watch out for renaming. If a table uses incremental refresh, renaming that table, or one of its normal columns, makes the deployment fail. It does that to protect the stored history. So plan such a change as a separate piece of work.

A change of tables or columns can also need a full refresh. For a large model, that can take hours. So don't discover it at five in the afternoon.

## Part 6 (175 words, about 1.2 min)

### Without paid capacity

**MARK:** Before you plan a pipeline, read the current list of limits. In December 2026, for example, the page still says that reports in the newer PBIR file format aren't supported. Points like that can change from one month to the next.

Then, the licence. Microsoft's page says that pipeline workspaces must be on a Fabric capacity. Premium Per User also works for Power BI content. But then every reader of those workspaces needs that licence too.

If you have only Pro licences, don't give up. The method matters more than the tool. Use the same three workspaces, and carry the file yourself.

The release owner publishes the saved file to the next workspace, and changes the parameter by hand. A short note says what changed. A release log keeps the version, the date and the name. That gives you the same control, carried by hand.

The risk is the wrong target. So put the stage in the workspace name. Write "test" in big letters. Production has no such ending, because readers may see its name.

## Part 7 (125 words, about 0.8 min)

### Tomorrow morning

**MARK:** Tomorrow morning, open your most important workspace and look at who can publish there. Count them.

If it's more than a release owner and a deputy, have a friendly talk. It isn't about trust. It's about busy days.

Then choose four or five totals that you'll compare before every release, and one of them is the number of rows.

### Close

**MARK:** Nobody remembers a release that went well. That's the point. Let it be boring, and let it be on a Tuesday.

The role table, the steps and the checklist are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The figures and the Friday story were invented. Limits and licences change, so check Microsoft's current pages, and try one release in your own workspaces first.
