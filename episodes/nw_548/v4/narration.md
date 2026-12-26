# Many Teams, Parallel Sprints: One Board That Tells the Truth: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Asks the questions: Mei. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; SQLite = "S Q Lite"; Azure = "AZH-er"; Jira = "JEER-ah"; DevOps = "dev ops"; AI = "A I". Read at about 150 words a minute.

Spoken words: 1430. Estimated runtime at 150 wpm: 9:32 plus a 20 s end card.

## Part 1 (104 words, about 0.7 min)

### Hook

**NARRATION:** Four teams finish almost everything they planned, three sprints in a row. Every board is green. And the release still moves by a month.

Nobody lied. The trouble was between the teams, where nobody was looking.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, and the sources are in the article. The teams, dates and figures are invented.

You'll learn how several teams can share one true picture. We'll give each handover two dates, put a limit on started work, and check the board in fifteen minutes a week.

A sprint, by the way, is a fixed period of work, often two weeks.

## Part 2 (205 words, about 1.4 min)

### Why boards stop telling the truth

**ADA:** Nobody plans a false board. A board becomes false when keeping it right is extra work, or when bad news has no place to go.

It often starts with a kind idea. Somebody copies the status into a slide for the managers. Now there are two versions. From that day, every meeting begins with the same question: which one is right?

So here's the first rule. Each item exists once. A shared board shows it, and never holds a copy.

### Who, and when

**ADA:** Then separate two questions that people like to mix. Who owns this work? And in which period do we plan it? Give each question its own field.

In Azure Boards, those are the area path and the iteration path. In Jira, the owner is usually a team field, a component or a separate space, and the period is a sprint. Names and menus can differ, so check them in your own project.

One area has one owning team. If two teams own it, each one thinks that the other has it.

And let the sprints start on the same day. One team can use two weeks and another one four, because their borders still meet. Two weeks and three weeks meet only every six weeks.

## Part 3 (179 words, about 1.2 min)

### Three things on the shared view

**ADA:** What belongs on the shared view? Only three things. The larger goals, the handovers and the fixed dates. Everything else stays on the team boards.

**CHALLENGER:** But managers want to see everything. Why hide the tasks?

**ADA:** They aren't hidden. Anybody who needs a task can open the team board. But a shared view is for decisions between teams, and if it shows every task, nobody can read it.

Let's look at an example. The Platform team builds a sign-in, and it's ready at the end of day seventeen. The Mobile team wants to test with that sign-in from day fifteen.

On its own board, each team is on time. Together, they lose three days. And no single team can see it.

You can see it only when both plans are on one page.

### Which set-up?

**ADA:** For three or more teams on related work, a good first choice is a board for each team, plus one shared view.

It has a price. A few common rules bind everybody, and somebody must look after the view. If nobody does, it slowly becomes false again.

## Part 4 (253 words, about 1.7 min)

### Two dates, two people

**ADA:** Now the most useful habit in this film. A line between two cards says that a dependency exists. It doesn't say whether it's in danger.

For that, you need two dates from two different people. The receiving team says when it needs the thing. The giving team says when it promises the thing. Without a promise, the first date is only a wish.

Then confirm the promise every week. And at the end, the receiver tests the result and accepts it.

Write down exactly what changes hands. "Platform supports Mobile" isn't a handover. "A test user can sign in on the test system" is one, because both sides can check it.

### Let a query find the trouble

**ADA:** With two dates, a short query can do the searching. In our example there are five open handovers, and three need attention.

One promise comes three days too late. One was last confirmed eleven working days ago, so it's time to ask again. And one has no promise at all.

A missing date is never okay. A promised day that has passed is never okay either. The query says so, and you don't have to remember it.

We ran it in SQLite with invented rows. It hasn't run on a live Azure DevOps or Jira system, so test it on a copy of your export.

And remember, the best dependency is the one you remove. Can one team do both parts? Can the receiver start with test data? Can you split the work, so that the first small piece needs nobody else?

## Part 5 (216 words, about 1.4 min)

### When everything is started

**ADA:** What does a team do while it waits for another team? It often starts something new. A month later, everything is started and little is finished.

There's a useful rule of thumb, called Little's law. Take the number of items that are started and not finished, and divide it by the number you finish in a week. That's the average time an item is in progress.

Say a group finishes eight items a week. With forty-eight items started, one item takes six weeks on average. With sixteen started, it takes two.

**CHALLENGER:** So if we simply start less, we get everything sooner?

**ADA:** Not automatically. It's an average, in a steady flow, and not a promise for one item. It also assumes that you still finish eight a week. So watch that number too.

### Where to put the limit

**ADA:** Try one or two items for each person. For a team, a little more than the number of people. And for the whole group, fewer large goals than teams.

Those are our suggestions, so adjust them. The last one is the limit that leaders forget. With five teams and nine open goals, every team works on several, and each goal waits for the others.

And keep blocked items inside the limit. If you take them out, the board looks healthy while the waiting grows.

## Part 6 (269 words, about 1.8 min)

### Every team was green

**ADA:** Let's go back to the four teams from the beginning. Why was the release late?

Each team chose items that it could finish alone. That's a very human thing to do. But eleven items needed another team, and they were moved to the next sprint. Three times.

The repair was simple. The shared view now opens with the handovers, oldest first. And each team plans the items that others wait for, before its own.

You can do the same. Before the teams fill their sprints, spend thirty minutes together on the handovers of the next two.

### Fifteen minutes a week

**ADA:** A board is only as good as its last check. So one person from each team meets for fifteen minutes, with five questions.

Which handovers have no promise? Which promises come too late? What has been blocked the longest? Which started items did nobody touch? And the real test: is one finished item really finished?

For that last one, open the item and ask to see the result. If it isn't there, talk about what "done" means.

It also helps to mark blocked work in one way only, with a reason and a date. If there are five ways to mark it, nobody can count it. And show the oldest item, not the average. An average hides the one that has waited for six weeks.

**CHALLENGER:** Doesn't that become a weekly inspection of people?

**ADA:** It mustn't. It's a check of the data. Items often carry a name, so don't use these lists to rate anybody. And don't compare the speed of teams. Points are private estimates. Compare each team only with its own past.

## Part 7 (204 words, about 1.4 min)

### Tools and AI

**ADA:** Which tool do you need? Azure DevOps has Delivery Plans, which show the items of several teams in one plan. Jira has Plans, in its Premium and Enterprise levels.

Be careful with the size. Microsoft's own pages disagree about how many teams fit in one Delivery Plan. One says up to fifteen, another says up to twenty. So try it before you promise one plan for all, and check the official page for current levels and prices.

AI can read the item texts and suggest a missing dependency. It can't promise a date for a team. Let it suggest, and let people confirm.

### Tomorrow morning

**ADA:** Tomorrow morning, don't change ten teams. Choose the two that wait for each other most often. Write down each handover between them, with a needed date and a promised date.

Run it for two sprints. Then add the next team.

The article on the SCAITECHS website has the query, the tables and the full checklist.

### Close

**ADA:** A true board isn't the one with the most green. It's the one that shows you the handover before it fails.

**NARRATION:** Thanks for watching. The teams, dates and figures were invented, and the limits are suggestions. Check the official pages of your tool before you decide.
