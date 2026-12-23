# Maximo for Oil and Gas: How to Assess and Upgrade an Industry Solution: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1527. Estimated runtime at 150 wpm: 10:11 plus a 20 s end card.

## Part 1 (131 words, about 0.9 min)

### Hook

**NARRATION:** Forty-six permits in the old system. Forty-six permits in the new one. The project team ticks the box.

Two of those permits were suspended on Friday. The work wasn't finished. Now the screen says that they're closed.

Nobody closed them.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. It's a method for the IT side, and it isn't process safety advice. Permits, isolations and safe working belong to the competent persons in your organisation, under the rules of your country.

The site and its figures are invented. What you'll take away is a way to compare open work so that a tidy total can't fool you, and a plan for the day when the system is closed and the site isn't.

## Part 2 (215 words, about 1.4 min)

### More than a work order

**ADA:** In an office building, a work order tells you what to repair.

On an oil or gas site, it can carry a permit, an isolation, a risk assessment and an approval. People read the screen before they open a valve.

So think about Monday morning. A suspended permit looks closed. Somebody could believe that a line is safe. That's why this upgrade isn't only about maintenance.

Maximo for Oil and Gas is IBM's industry solution for the sector. Around the job, it holds the permit to work: who may do what, where, and until when. It holds the management of change, which means that somebody approves a modification before the plant is modified. It has the operator's log and the shift handover. It has the risk assessment. And it has standard failure codes, so that you can compare equipment.

### Which product do you own?

**ADA:** Now a question that sounds almost silly. Which product do you have?

IBM has a second one, Maximo Health, Safety and Environment, and it covers much of the same ground. Both of them have operator logs, and management of change.

The names inside the database won't settle it, because the same prefix appears in the documentation of both. So look at the contract. Your licence, your version and your test plan all depend on the answer.

## Part 3 (199 words, about 1.3 min)

### What we could confirm

**ADA:** In December twenty twenty-six, IBM's public pages show a nine point two line for both products.

Four things we couldn't confirm. The oldest version that may move directly. How the two products work together in your contract. Which permit functions exist on mobile. And the user tier for people who only use permits. Send those to IBM, and ask for the answers in writing.

### The person to invite first

**ADA:** The more important conversation is inside your own organisation.

Rules differ by country, and offshore isn't the same as onshore. In Great Britain, for example, the Health and Safety Executive publishes guidance on permit-to-work systems. It starts from paper, and it considers electronic systems too. And offshore installations have their own safety case regulations.

So in the first week, invite the person who owns the permit system. Ask them one thing. Does a change of software need a review of the permit procedure, or of the safety case?

**CHALLENGER:** It's the same product, only newer. Why would the procedure change?

**ADA:** Perhaps it won't. But that's for them to say, and not for the IT team. If the answer is yes, you want to hear it in week one, and not in the week of the cutover.

## Part 4 (242 words, about 1.6 min)

### The total that lied

**ADA:** Back to our forty-six permits.

Let's open the total and look inside. Active permits: eighteen in the old system, eighteen in the new one. Good. Waiting for approval: fourteen and fourteen. Good again.

Suspended: nine in the old system. Seven in the new one.

Closed today: five in the old system. And seven in the new one.

You can see what happened. Two permits walked from one line to the other. The total never moved, so the total was happy.

### The state that nobody listed

**ADA:** Why did they move? Some time ago, the team had added a state of its own, for a long suspension. It was sensible. It was also missing from the mapping list, the list that says which old state becomes which new one.

So the load met a word that it didn't know. And it did what loads do. It used the default value. The default was "closed".

There were two repairs. The owner of the permit system approved a complete list of states. And the load was changed, so that it stops when it meets a state that it doesn't know. A load that stops is annoying. A load that guesses is much worse.

**CHALLENGER:** So now we compare the total for each state, instead of one total?

**ADA:** That's better, and it still isn't enough. Two errors can cancel each other inside a state as well. For open permits, people compare one by one, by number. Which permit, which state, in both systems.

## Part 5 (230 words, about 1.5 min)

### Find your own states

**ADA:** How do you find the states that somebody added? The article has a query for it. It only reads. It ran on empty test tables, not on a real Maximo system.

It lists every state behind the fields of the solution, including the ones in ordinary lists with other names. Where several values share one internal meaning, somebody may have added one. Some lists arrive like that from IBM, so compare with a clean system before you accuse anybody.

Every addition gets a line in the mapping list. And the owner of the permits reads that list, because a word like "suspended" can mean something very exact to them.

### Four things in progress

**ADA:** On the day of the cutover, some work will be in the middle. Four kinds of it, and each needs a decision, and a person who accepts it.

Permits. Close them, or move them to paper, before the outage. The permit owner accepts that.

Changes to the plant. Freeze the approvals, and move each change with its full history. That's for engineering.

The shift log. Finish the shift, hand over on paper, and enter it later. Operations accepts that.

And isolations. Here you don't only compare two screens. Somebody goes and checks on the plant, and the isolation owner accepts the result. A database can tell you what was recorded about a valve. It can't tell you where the valve is.

## Part 6 (262 words, about 1.7 min)

### A quiet day, and real paper

**ADA:** So choose a day with little planned work. The fewer open permits, the lower the risk. And don't start the cutover during a shutdown, when there's more going on than ever.

**CHALLENGER:** We have paper forms. They're in a cupboard somewhere.

**ADA:** Then find the cupboard before the cutover does. Paper needs a rehearsal too. Print the forms, use them for one full shift, and enter them in the system afterwards. And at every hour of that day, the people who approve permits must know which system is the valid one.

Test the approvals with real roles as well. If nobody can approve a permit, you'll hear about it within minutes. If anybody can, you may not hear about it at all. That's the worse one.

### Where will permits live?

**ADA:** You also have a choice to make. You can keep permits where they are, and that keeps the permit, the isolation and the work order linked.

You can keep the solution, and remove states and forms that nobody uses. Read two years of permits first, including a shutdown, or you'll delete a rare one that matters.

Or you can move permits to a system of their own. It's a tool made for one purpose, and now you need a link. Decide which of the two systems stops the job. If the answer is "both", check that it isn't "neither".

The permit owner makes that choice, with operations. Cost alone is a poor reason to move a control that people know.

And keep the old system readable. One day, somebody may ask who approved a change three years ago.

## Part 7 (248 words, about 1.7 min)

### Signs to look for

**ADA:** Walk to the control room, and listen.

Are permits printed, corrected with a pen, and never corrected on the screen? Are there suspended permits that get older, and nobody asks why? Does one person approve in the name of another, because it's quicker? Has a temporary change to the plant passed its end date without a decision?

Those are problems today. An upgrade will copy them faithfully.

And AI? It can search old shift logs for problems that come back, and find permits with missing fields. It doesn't issue a permit, extend one or close one. It doesn't confirm an isolation. A smooth summary of a shift log can still leave out the one line that matters.

### Tomorrow morning

**ADA:** Tomorrow morning, ask the permit owner for the list of permits that are suspended right now. Look at the oldest one. Ask why it's suspended, and what that state is supposed to mean.

Then ask whether your team has ever added a state of its own. If people start to smile, get a notebook.

And invite the permit owner to the project, if you haven't already. In the end, they're the one who signs.

### Close

**ADA:** The query, the four decisions and the checklist are in the article on the SCAITECHS website.

Software doesn't make a job safe. People do that, and they deserve a screen that tells them the truth.

**NARRATION:** Thanks for watching. The site and its permits were invented. For real work, follow your own permit procedure and your competent persons.
