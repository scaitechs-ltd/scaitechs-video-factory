# What Changed in Your Roles This Month? Compare Two Exports and Know: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CAFM = "CAF M"; SQL = "sequel". Read at about 150 words a minute.

Spoken words: 1445. Estimated runtime at 150 wpm: 9:38 plus a 20 s end card.

## Part 1 (92 words, about 0.6 min)

### Hook

**NARRATION:** On a Friday evening, one helpdesk agent must approve one urgent quote. So an administrator adds that right to the Helpdesk role. He plans to remove it on Monday. Then he falls ill.

Fourteen agents can now approve quotes. And the role still has the same name.

**MEI:** I'm Mei, an AI-generated presenter.

That story is invented, but the steps are very ordinary. You'll learn how to save what each role can do once a month, how to compare two months, and how to answer one question for every difference. Who wanted this?

## Part 2 (254 words, about 1.7 min)

### A label on a list

**MEI:** Most access checks ask who has which role. A helpdesk agent has the role "Helpdesk", so all is well.

But a role is only a label on a list of rights. And the list can change while the label stays the same.

It happens in small, reasonable steps. Somebody helps with an urgent quote. An upgrade brings new screens, and switches some of them on. Somebody tests a setting in the live system, and forgets it. No user was added, so no user list shows it.

So two lists decide what a person can really do. One says who has which role, and people check it often. The other says what each role can do, and people seldom check it.

A yearly review of users with their managers is still useful. We're adding the other half, and it works for any maintenance system that lets you export its roles.

### Don't read everything

**MEI:** Take an organisation with forty roles and a hundred and fifty possible rights. That's a grid of six thousand boxes. Nobody will read six thousand boxes every month. I wouldn't either.

But in a normal month, only a few of them change. So keep a copy of the grid each month, and look only at the difference. Three lines are a conversation of ten minutes, and you can have it over a coffee.

The first month shows no difference at all. It gives you a starting point, and that's already worth something. It's the first honest answer to the question, "What can this role do?"

## Part 3 (253 words, about 1.7 min)

### Two exports and a date

**MEI:** You need two exports, taken at the same time from the live system. One lists each role with its rights. The other lists each user with their roles. Put the date on every row, and in the file name. And use an account that can only read.

If your system has levels, make the level part of the right. "Job, read" and "Job, change" are two different rights. Otherwise, a step from read to change stays invisible.

Does your product limit people by site or contract, or hide records with conditions? Save those settings too. A role with the same rights and twice the sites is a different role.

And keep the files where the people who change the roles can't edit them. That protects your evidence, and it protects those people too.

### Three lines in November

**MEI:** The article has two queries. The first compares the roles. In our invented data, October against November gives three lines.

The Helpdesk role gained the right to approve quotes. It lost the right to cancel jobs. And the Storekeeper role gained the right to adjust stock.

The lost right is good news, if you asked for it. The gained one needs a conversation today. A helpdesk that can approve its own quotes is a different helpdesk.

One warning about names. If somebody renames a role, the report shows every right removed from the old name, and every right added to the new one. That's correct, but noisy. If your system has a fixed number for each role, compare the numbers.

## Part 4 (225 words, about 1.5 min)

### Who really gained something?

**MEI:** A change in a role doesn't touch everybody in the same way. So the second query looks at people. What could each person do in total, before and after?

Our test has six users. Two helpdesk agents gained the right to approve quotes, and lost the right to cancel jobs. A storekeeper can now adjust stock. And there's a new user, who started in November.

But there's a user who has the Helpdesk role and isn't in the result at all. Why? This person is also a Supervisor, and that role already had both rights. For this person, nothing changed.

So show this second list to managers. It speaks about people and actions, not about codes. A manager can look at a name and a right, and say, "Yes, I wanted that," or, "No, I didn't."

**CHALLENGER:** And if the result is empty, can we all go home?

**MEI:** Count the rows first. Do it for both dates, in both tables. If a date is wrong, the queries may find no rows at all, and that looks just like "no change". An empty page can be good news, or a typing mistake.

There's one more thing to check first. Both queries assume that rights from several roles add up. In some products, one setting can take a right away again. So find out which rule yours follows.

## Part 5 (288 words, about 1.9 min)

### Four possible answers

**MEI:** The comparison finds the change. The real value is in the next step. Match each line with a request.

There are four possible answers. The first is "planned". There's a request, and it matches. Write its number next to the line, and move on.

The second is "different". There's a request, but more changed than anybody asked for. Correct the extra part, and leave the rest.

The third is "product". An update brought it. Then decide on purpose whether to keep it.

And the fourth is "unknown". Nobody asked for it.

**CHALLENGER:** If nobody asked for it, shouldn't we remove it at once?

**MEI:** Usually, find the cause first. If a script or an import sets that right every night, your correction lasts until tomorrow. And tell the team, because someone may use the right in today's work.

But there's an exception. If the right is on your same-day list, or if you suspect misuse, don't wait for the cause. Tell your security contact, save the evidence, and have the right removed the same day.

### The list that rings the bell

**MEI:** So what's a same-day list? It's ten to fifteen rights that need an answer today.

Start with the right to approve money. Add the rights that change the past, like reopening closed jobs or deleting records. Add changing stock without a job, changing the set-up, and exporting large amounts of data. Everything else can wait for the monthly meeting. If every difference rings the bell, soon nobody hears it.

Remember the Friday evening? Three quotes had already been approved by the same agents who had logged them. The team removed the right, and a manager looked at those three quotes again.

Now, urgent help means a temporary role, for one person, with an end date.

## Part 6 (203 words, about 1.4 min)

### Was October right?

**MEI:** There's still a hole in this routine. Comparing November with October tells you what's new. It doesn't tell you whether October was right.

So once a year, ask the owner of each role to read its full list, and to sign it. That signed copy is your baseline. From then on, compare each month twice, with the month before and with the baseline.

Imagine a role that gains one right every month, and nobody asked for it. Each monthly report shows one harmless line. But against the baseline, there are three lines after three months, and six after half a year. After a year, there are twelve lines on one page. Suddenly, it isn't harmless. That's how a role drifts, in small steps that each look fine.

The same comparison helps on the day of an upgrade. Export before, export after, and see which rights the new version brought.

### No database? No problem

**MEI:** If you have nowhere to run SQL, a spreadsheet is enough for a small system. Join the role and the right into one text. Look up each line of the new list in the old one.

Then do it the other way round. If you skip that, you'll miss every right that was removed.

## Part 7 (130 words, about 0.9 min)

### The first copy

**MEI:** Tomorrow, find out how your system exports roles with their rights. Take that export, and the list of users with their roles. Put the date in the names, and store them safely.

That's all. You don't need to compare anything yet, and you don't need a perfect plan. In a month, you'll be very glad that you have it.

### Close

**MEI:** A role's name is a promise. Once a month, check that the role still keeps it.

Both queries, the four answers and the plan for your first two months are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The people, roles and figures were invented. The queries ran on a small test data set, not on a maintenance product, so test them on a copy from your own release.
