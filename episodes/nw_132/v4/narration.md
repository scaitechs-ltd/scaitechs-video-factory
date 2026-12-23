# Clean Asset Data Before the Upgrade, Not in the Last Month: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1588. Estimated runtime at 150 wpm: 10:35 plus a 20 s end card.

## Part 1 (139 words, about 0.9 min)

### Hook

**NARRATION:** The upgrade plan covers a whole wall. There are arrows, and colours, and forty careful lines about servers and software.

And down in the corner, in the very last month, there's one more line. It says, "Migrate data."

The estates director puts down her coffee. She takes a pen, and draws a circle around it. Then she asks, "Is that all of it?"

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The campus, the director and every figure in this story are invented.

She's moving from Maximo 7.6 to Maximo Application Suite 9.2. And she's just seen that years of untidy data are about to arrive in the new system, exactly as they are. Same mess, nicer screen. So let's follow her team, and see what they do instead.

## Part 2 (317 words, about 2.1 min)

### A small team and a fixed date

**ADA:** First, what have they got to work with?

There are a hundred and forty buildings, on three campuses. Teaching blocks, laboratories, sports halls and residences. The go-live date is in eight months, and it won't move. The team for the data is two people. One administrator, and one analyst. They'll use only the standard Maximo model, with nothing special built for them. And the work history has to stay for at least as long as the records policy says.

Two of the residences are tall. They fall within the higher-risk building regime in England, which has its own rules on safety information. The other buildings don't. But the team decides to treat all of the data with the same care, as good practice. If you have buildings like that, a competent person must tell you what the rules mean for you. A film can't.

### Count before you clean

**ADA:** So where do two people start, with eight months and all those buildings? They don't start cleaning. They start counting.

It's called profiling. You count what's there, and what's wrong with it, before you change anything.

And here's what they find, among thirty-eight thousand, four hundred and fifty active assets. Six thousand, one hundred and twenty have no classification. That's almost sixteen per cent. So nobody can say what kind of thing they are. More than two thousand are probably in there twice. More than a thousand maintenance plans have no next due date, which means that they're waiting very patiently. And nine hundred and forty assets have no location at all. They exist. We just don't know where.

**CHALLENGER:** That's embarrassing. Do we have to show it to anybody?

**ADA:** Show it to everybody. "Our data isn't great" is a feeling. "Nine hundred and forty assets have no location" is a piece of work. You can plan it, and you can pay for it. Those numbers are how the director got her data project.

## Part 3 (271 words, about 1.8 min)

### Decide what good looks like

**ADA:** Now they want to start repairing. And there's one more thing to do first. What are they repairing it to?

Take the classifications. There are four hundred and twelve of them. And a hundred and sixty of those are used for fewer than ten assets each. It's like a kitchen with four hundred and twelve drawers, and just a spoon or two in many of them.

They bring that down to a hundred and ninety. Every later check becomes simpler, because there's less to check.

For each class, they decide which fields must be filled in. For the condition of an asset, they use a scale in line with a British Standard, BS 8544. And for how critical it is, they use the red, pink, amber and green categories from the UK government's own asset data standard for facilities management. Why invent your own, when somebody has already had all the meetings?

### The school report

**ADA:** Then they give their data a score. Six subjects, each out of a hundred.

Has each location got a parent? Ninety-six. Is each asset there only once? Ninety-four. Very good.

Are there values missing? Seventy-eight. Do the fields agree with each other? Seventy-two. Is it true? Seventy. And is it up to date? Sixty-six. See me after class.

The overall score is seventy-eight point seven. And that's red. It's the scorecard's own total, by the way, and not the simple average of the six.

**CHALLENGER:** What's the point of a score? Everybody knows that the data is bad.

**ADA:** The point isn't today's number. The point is that in three months, you can do it again, and see whether it moved.

## Part 4 (202 words, about 1.3 min)

### Clean it where people can see it

**ADA:** Now they clean. And there's a big question here. Where?

You could take the data out of Maximo, and clean it on the way across, in a clever script. It's quick. And then your colleagues open the new system, and nothing looks the way they left it. And nobody asked them.

So this team does the repairs in the old system, in Maximo 7.6, before the extract. Everybody can see each change, and approve it. The people who know the buildings can say, "No, that boiler moved to the sports hall."

An asset without a location gets the right place, or it's retired. For duplicates, there's a written rule about which record survives. And the assets without a class are sorted in bulk, by looking for words in the description. And after that, a person reviews them. If you change data in bulk like that, try it on a copy first, and have a backup that you know you can restore.

You need that person. A computer reads "pump room door", and thinks that it's a pump.

### A bonus

**ADA:** And there's a bonus. If you clean the old system, people get better data straight away. They don't have to wait for the new one.

## Part 5 (194 words, about 1.3 min)

### Two decisions, made early

**ADA:** Two arguments always arrive in the last week of a migration. This team has both of them early.

The first is about history. There are one point nine million work orders. Does all of that have to move?

They write down one decision, and the records manager approves it. The open work moves, with seven years of closed history. Everything older goes to a read-only archive, and people can still see it, through reports in Power BI.

Seven years is this team's answer, in this story. Your records policy decides yours.

### Don't move the goalposts

**ADA:** The second argument is about what's good enough.

They agree on that before the first trial load. Every asset has a valid location. No two active assets share a tag. Ninety-nine per cent of the assets have all their mandatory fields. And every statutory task has a next due date.

**CHALLENGER:** Why agree it so early? We don't even know how good the data will be.

**ADA:** That's exactly why. If you see the result first, you'll find that your limits are wonderfully flexible. "Ninety-one is nearly a hundred, isn't it?" It isn't. Not when it's a fire alarm that nobody is going to test.

## Part 6 (284 words, about 1.9 min)

### Three times through the door

**ADA:** And then they load it. Three times, as a trial.

After each one, they compare the two sides in three ways. They count. They compare the records, key by key. And they ask questions that a person in the building would ask. Does every residence have its fire doors? Does every statutory task have a due date in the future?

I like those questions. A count can't tell you that a building has no fire doors. It only tells you that it has fewer rows.

The first trial leaves four thousand, eight hundred and twelve differences. That's a bad afternoon. But it's an afternoon in the middle of the project, with time to spare. By the third trial, there isn't one difference left without an explanation.

### Before and after

**ADA:** So what does the real load look like?

There were thirty-eight thousand, four hundred and fifty active assets. Now there are thirty-five thousand, nine hundred and eighty. They haven't lost any. The missing ones were duplicates, or things that had gone long ago.

Assets without a class went from almost sixteen per cent to nought point two. Assets without a location went from nine hundred and forty to none. Statutory tasks with a due date went from ninety-one per cent to a hundred.

And the score went from seventy-eight point seven to ninety-five point one.

**CHALLENGER:** Lovely. So now it's finished?

**ADA:** Now it has to stay that way. Data is like a kitchen. You can clean it beautifully on Saturday, and then people cook in it.

So the scorecard keeps running. Every day for four weeks, and then once a month. The administrator owns the register. And the checks become a normal part of the job, without extra cost.

## Part 7 (181 words, about 1.2 min)

### Four numbers, one coffee

**ADA:** You can begin this week, and you don't need a project for it.

Ask somebody to count four things in your asset register. How many active assets have no classification? How many have no location? How many look like duplicates? And how many maintenance plans have no next due date?

Write the four numbers on one page, with today's date. Then take that page to the next meeting about the upgrade. Put it on the table, and say nothing. It speaks quite well on its own.

### Close

**ADA:** The article is on the SCAITECHS website, with the scores, the limits and all eight steps of the plan.

And the wall? They drew it again. The line in the corner has gone. The data has its own row now, and it starts in the first month, near the top, where the director can see it.

She drank her coffee. It was cold, but she didn't seem to mind.

**NARRATION:** Thanks for watching. The campus, the people and every figure were invented. Your own records policy and your own competent advisers decide what your buildings need.
