# Test Your Power BI Measures With One DAX Query: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; Power BI = "Power B I"; DAX = "dax"; SQL = "sequel"; SQLite = "S Q Lite"; API = "A P I". Read at about 150 words a minute.

Spoken words: 1444. Estimated runtime at 150 wpm: 9:38 plus a 20 s end card.

## Part 1 (83 words, about 0.6 min)

### Hook

**NARRATION:** January, seventy-five per cent on time. February, fifty per cent. The report says that both months together are sixty-two and a half.

Every month is right. The total is wrong. The true answer is seventy.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, and the sources are in the article.

You'll learn how to test your Power BI measures with one query that says PASS or FAIL. And you'll see why one test should be a month with no data at all.

## Part 2 (235 words, about 1.6 min)

### A small repair travels far

**ADA:** Measures use other measures. "Late Share" uses "Jobs Done", and "Jobs Done" may feed ten more. Somebody makes a small repair in the middle, and all of them change.

It's like moving one brick at the bottom of a wall.

Nobody opens every page after each change. So the mistake is found by a reader, weeks later, usually in a meeting.

Most checks are done by eye. You open a page, and the number looks right. But "looks right" isn't a test. A test needs an answer that you agreed before you looked.

### Eleven tasks and a pencil

**ADA:** So start with data so small that you can count it with a pencil. Ours has eleven invented tasks, in two months and two sites.

One was cancelled, and cancelled tasks don't count. That leaves ten tasks due. Seven were completed by their target. Seven of ten is seventy per cent.

January has eight tasks due, and six on time. That's seventy-five per cent. February has two due, and one on time. That's fifty. The south site has five due, and two on time. That's forty.

And March? No tasks, so no percentage. The right answer is blank.

You could give these eleven tasks to a colleague on a sheet of paper, and get the same answers back. That's the test of good test data.

Write those answers down before you open Power BI. It feels like homework. It's the whole trick.

## Part 3 (258 words, about 1.7 min)

### Each answer catches a different mistake

**ADA:** Why these questions? Because each one catches a different fault.

The total catches an average of averages. Remember the beginning. Take the average of seventy-five and fifty, and you get sixty-two and a half. That measure passes both monthly tests, and fails only in the total.

The month catches a wrong date column. The site catches a missing relationship. If south shows the same number as the total, you know where to look.

And the empty month catches a measure that says zero per cent, where it should say nothing. Zero per cent means that you were late every time. Blank means that there was nothing to do. A manager reads those two very differently.

There's an opposite case, too. In February, the south site has one task due, and it isn't on time. There, zero is the right answer, not a blank. Add that as your fifth test, when the first four pass. A good measure can tell "nothing to do" from "nothing done in time".

### One query, four rows

**ADA:** Now put the checks into one DAX query. A DAX query returns a table. In Power BI Desktop, you write it in a place called DAX query view.

It works much like an SQL query.

Each check is one row. It has a name, the expected value, and the actual value from the measure. Then one more column compares them, and says PASS or FAIL.

Sort by that column. "FAIL" comes before "PASS" in the alphabet, so the problems stand at the top. The alphabet is on our side, for once.

## Part 4 (303 words, about 2.0 min)

### Two details that matter

**ADA:** Two details make this query trustworthy.

The first is the blank. In a DAX calculation, a blank normally behaves like zero. So if you only compare the numbers, a measure that wrongly says zero per cent for March would pass. The query must also ask: are both of them blank, or neither? That line looks unnecessary. It's the most important one.

The second is a small tolerance. Decimal results can differ in a far decimal place. So never compare percentages with a plain equals sign. For counts, set the tolerance to zero. Ten tasks are ten tasks, and never nearly ten.

### Three kinds of test

**CHALLENGER:** Eleven invented tasks pass. What does that prove about my real data?

**ADA:** Nothing about the data. That's why you need three kinds of test.

Known answers are the first kind. They use the small sample, and they catch wrong logic. For them, keep a copy of the model that reads the sample, in a test workspace, away from your readers. A parameter can switch between the sample and the live source.

The second kind is rules that always hold. They run on the real data. Tasks on time can never be more than tasks due. The sum of all sites equals the total. No task has an unknown site. For a rule like that, you count the exceptions, and you expect zero. But be careful. In DAX, a count of no rows is blank, not zero. So the article adds a plain zero to the count. Otherwise the strict check would call a perfect result a failure.

These rules catch a broken load. They don't prove that the logic is right.

The third kind compares old with new. It shows you the side effects of a change. But it can't tell you which version is right. A person has to do that.

## Part 5 (273 words, about 1.8 min)

### Try the new version first

**ADA:** Old against new is my favourite, because it's so safe. You can define a measure inside a query. It exists only in that query. So you can try the new version without touching the model.

That's a calm way to work. Nobody sees your experiment, and nothing has to be repaired afterwards.

The query puts both versions side by side, for every month and every site. Then it shows only the rows where they differ.

An empty result means they agree, for every month and site.

**CHALLENGER:** So an empty list means the change is safe?

**ADA:** Not yet. It says nothing about the totals. Think of our sixty-two and a half again. That mistake was invisible in the months. So run the comparison once more, without the months and sites, and look at the total.

If rows do appear, that isn't always bad. Perhaps you wanted them to change. The owner of the measure decides if each difference was intended.

### Keep the tests with the model

**ADA:** Where do the tests live? Not in your head, please.

Power BI Desktop saves the query tabs inside the file. If you save the model as a Power BI project, each tab becomes its own small file, in a folder. Then Git can show who changed a test, and when.

And treat an expected value like a rule. If somebody changes it, they need a reason, and an owner who agrees. Otherwise, there's a very easy way to make a red test green.

So one change has a clear order. Write the expected value. Change the measure. Run the known answers. Compare old and new on real data. Then publish, and run the rules.

## Part 6 (150 words, about 1.0 min)

### Let a machine do it

**ADA:** You can also run the same query without a person. Microsoft documents two routes. One is a web interface called Execute Queries. The other is a notebook in Microsoft Fabric. Check your licence and the settings of your tenant first. Both routes have limits, and they're in the article. The notebook, for example, needs read access through a special endpoint.

If you automate, count the tests. A query that returns nothing has no failure either. Silence looks exactly like success. So the script must know how many tests should run, and complain if one is missing.

With the web interface, blank values are left out of the answer, unless you ask for them. For our empty March, that matters.

In a notebook, you can also run a query as a security role. Count the sites that the role can see, and compare it with the number that it should see.

## Part 7 (142 words, about 0.9 min)

### Tomorrow morning

**ADA:** Tomorrow morning, choose one percentage that your managers read. Take ten or twelve invented rows, and work out the answers with a pencil. The total, one month, one site, and one empty month.

Write them on paper, and put a name beside each one. Who says that this is right?

Then load the sample into a copy of the model, and ask it the same four questions.

### Close

**ADA:** Anyone can say that a number looks right. You'll be able to say what it should have been, before you looked.

The query, the sample tasks and the checklist are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The tasks were invented. We checked the expected values in SQLite, but we didn't run the DAX or the connection to Fabric. So test the query on your own model and your own release first.
