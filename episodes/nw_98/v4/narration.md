# Decide the Integration Approach Once and Stop Changing Direction: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1395. Estimated runtime at 150 wpm: 9:18 plus a 20 s end card.

## Part 1 (124 words, about 0.8 min)

### Hook

**NARRATION:** In January, the team chooses files. In April, somebody says that files are old-fashioned, so they change to an API. In July, a new consultant arrives. He asks why they aren't using files.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. That team is invented. If you recognised it, I'm sorry.

Nobody in that story was stupid. Each change sounded sensible in the meeting. But every change meant new mappings, new tests, new documents, and a partner who had to do their side again. And after the second change, people stopped believing in any decision at all.

So today isn't about which technology is best. It's about how to choose once, and stay there.

## Part 2 (202 words, about 1.3 min)

### The surprise that wasn't

**MARK:** Why does the choice keep coming back? Usually because a new fact arrives. And when you look at the new fact, it isn't really new. It was there all the time. Nobody had asked.

There are five of them.

The business needs the data in five minutes, and you designed something that runs at night.

The volume. Somebody estimated it, and nobody measured it.

Security. They see the design in month four, and they don't allow the way that it signs in.

Skills. The people who'll support it have never used it.

And advice. A new expert prefers another route. And because nobody wrote down why you chose the first one, there's nothing to weigh the advice against.

Not one of those is a technology problem. Each one is a decision that was taken before the facts were collected, or without a written reason.

### The order matters

**MARK:** So we'll do it in five steps, and the order is more important than the paper. List the interfaces. Agree what matters. Try each route. Write down the decision. And get three signatures.

**CHALLENGER:** That sounds like a few weeks of meetings, before anybody builds anything.

**MARK:** A few weeks, yes. And how many did the change in April cost?

## Part 3 (199 words, about 1.3 min)

### One row each

**MARK:** Step one. Give every interface one row. Where does it start, and where does it end? What does it carry, and what triggers it? How many records, on a normal day and on the worst day? How fast must the other side see it? And who owns it?

Where you don't know, write "unknown", with the name of the person who'll find out. An honest gap is worth more than a confident guess.

Two of those fields cause most of the trouble later. Volume and speed. So measure the volume, in the source system.

And for the speed, don't ask, "Do you need it in real time?" Everybody says yes. Ask, "What happens if it arrives one hour late?" Sometimes the answer is, "Somebody waits at a locked door." And sometimes it's, "Oh. Nothing, really." You've just saved a lot of money.

### A handful of shapes

**MARK:** You don't have to decide for each row. Put the similar ones together. Events for one partner. Big loads at night. Questions from a portal. An occasional list of reference data. Most programmes find a handful of patterns, and one decision for each pattern is enough.

If something doesn't fit any pattern, treat it on its own.

## Part 4 (238 words, about 1.6 min)

### Weights first, names later

**MARK:** Step two sounds harmless, and it's the most important one. Agree what matters, before anybody says the name of a technology.

Because if you know the options first, something very human happens. You adjust the weights, just a little, until your favourite wins.

So take your criteria. The volume, the speed, how errors are repaired, how it's supported, and whether your people can run it. Give each one a weight, from one to five. And write down what each score means.

For example, take errors. Three points if an operator can find a failed record, correct it, and send it again, without a developer. Two, if they need a developer's help. One, if the only way is to send it again from the source. And zero, if the record is simply lost.

Now two people who don't like each other can still give the same score.

### A gate is not a weight

**MARK:** And some things don't get a score at all. They're gates. If security doesn't allow the sign-in method, that route is out. It doesn't matter how many points it has.

Look at an invented example. Route A gets forty-five points. Route B gets twenty-eight. Route C fails at the security gate.

**CHALLENGER:** But if C had the most points, we'd at least have to talk about it.

**MARK:** That's exactly why you keep the gate separate. A high score mustn't be able to hide a failure. C is out. Nobody has to be persuaded.

## Part 5 (157 words, about 1.0 min)

### A fair race

**MARK:** Step three. Give each route a short trial. A few days each, with the same data and the same questions. You're not building the real thing. You'll throw it away. You're buying facts.

Use data that looks like real life. Long texts, strange characters, duplicates, and some records that ought to fail. And push it to the volume of your worst day, the one from the list.

Then measure. How long did it take? What happened when the other side was switched off? What happened to the message that failed? And could an ordinary person find it and repair it?

And be fair. If your best developer builds route A with love, and builds route B on a Friday afternoon, you haven't tested two routes. You've tested his mood.

If there's something that you couldn't try, for example the partner's real system, write that down as an open risk. "We couldn't test this" is a useful result.

## Part 6 (195 words, about 1.3 min)

### Two pages

**MARK:** Step four. Write it down. Two pages, not twenty. People call it an architecture decision record.

It says what you decided, what it covers, what you compared, and what it'll cost you. Because every choice makes something harder, and it's better to say so yourself.

But two parts do most of the work. The first is what you rejected, and why. When the new consultant arrives in July, he can read that his idea was tried in February, and what the clock said.

The second part is my favourite. When would we open this again? Not "if things change". Something that you can measure. If the peak goes above a number that we agreed. If the security policy changes.

If none of those has happened, the decision stands. Not because somebody's stubborn. Because nothing has changed.

### Three signatures

**MARK:** Step five. Three people sign the record itself, and not the minutes of a meeting. Architecture, for the design. Security, for the sign-in, the network and the data. And the business owner, for the service and the cost.

And if somebody disagrees, that's the moment to say it. It costs five minutes now. In June, it costs a rebuild.

## Part 7 (280 words, about 1.9 min)

### When July comes

**MARK:** Now play the story again. July. The new consultant says, "Why aren't you using files?"

Somebody opens the record. Has one of the conditions been met? Has he brought a fact that we didn't have?

If yes, wonderful. Repeat that part of the trial, write a new record, and link it to the old one. Never edit the old one. You want to see how you were thinking.

If no, you answer in writing, politely, with a link. And everybody goes back to work.

**CHALLENGER:** And if the decision really was wrong?

**MARK:** It can happen, even with a good process. Then the record shows you which assumption broke. You repair that part, and you don't have to look for somebody to blame.

Read the conditions again at each upgrade, too. A move to Maximo Application Suite changes the queues, the sign-in and the file access. It may open a decision that was perfectly right for years.

### This week

**MARK:** This week, take the interface that people argue about most. You know which one.

Ask for two things. The number of records on the worst day, measured. And what happens if they arrive one hour late.

If nobody can tell you, don't discuss technology yet. You've been arguing about the answer, before anybody asked the question.

### Close

**MARK:** The article is on the SCAITECHS website, with the list of fields for each interface, the score table, and the contents of the two pages.

Choose once, write down why, and say what would change your mind. Then you can give the new consultant a coffee, and something to read.

**NARRATION:** Thanks for watching. The team, the routes and the scores were invented. Measure your own interfaces before you choose.
