# Red, Amber, Green Without Fooling Yourself: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Asks the questions: Mei. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; SQLite = "S Q Lite"; Azure = "AZH-er"; Jira = "JEER-ah"; DevOps = "dev ops"; AI = "A I". Read at about 150 words a minute.

Spoken words: 1456. Estimated runtime at 150 wpm: 9:42 plus a 20 s end card.

## Part 1 (86 words, about 0.6 min)

### Hook

**NARRATION:** For five weeks, a goal is amber. Every report says the same two words: "supplier contacted". In week six, the release moves.

Everybody saw the colour. Nobody saw that a decision was missing.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, and the sources are in the article. The goals and figures are invented.

You'll learn how to give each colour a written rule, how to calculate it from a few facts, and how to make red a request for help and not a punishment.

## Part 2 (213 words, about 1.4 min)

### Four colours, four requests

**ADA:** Many dashboards say that green is good and red is bad. Then every colour becomes a discussion about feelings.

Try something else. Let each colour ask the reader for something.

Green says, no decision needed, we continue. Amber says, we have a problem and a plan with a date, so you should know about it. Red says, we can't solve this alone, and we need a decision by a certain day.

And there's a fourth colour, grey. Grey says, the data is missing or old, so find out first.

Now two things follow. Amber without a dated plan isn't amber. And red without a name and a question is only noise.

"We are red" doesn't help anybody. "We need a test system by Thursday, or the release moves by two weeks." That helps.

### How a colour lies

**ADA:** People call some reports a watermelon. Green outside, red inside. It rarely comes from bad intentions.

Sometimes people report effort and not the result. "We work hard on it, so it's green." Sometimes an average hides the one red part. Sometimes the colour is simply three weeks old.

And sometimes it's fear. Green, green, green, then suddenly red. If red brings blame, people will delay it, and no formula can repair that. So thank the first person who reports red.

## Part 3 (254 words, about 1.7 min)

### Rules that two people read the same way

**ADA:** Here's a test for your rules. Would two people with the same figures choose the same colour? If not, the rule is still an opinion.

So put a number on each limit, and write it down before you see the figures. Let's take the forecast date. On time or early is green. One to five working days late is amber. More than five is red.

You can do the same for the oldest blocked item, and for handovers that nobody has promised. And if the data is older than seven days, the colour is grey.

**CHALLENGER:** Where do those numbers come from? Is there a standard?

**ADA:** No. They're our starting values, and not a standard. A project of six weeks needs tighter limits than a programme of two years. Replay them on your old sprints before you use them.

And one clear border. Don't use this scale for danger to people. Gas, fire, electricity, lifts or work at height need their own alarm, and a competent person at once. A status report comes much too late.

### Ninety percent finished

**ADA:** Please leave out "percentage complete". An item that's ninety percent finished gives the user nothing yet. And nobody can check the ninety.

Count the finished items that somebody has accepted. Say twenty-four items are left, and your team accepted between six and eight in each of the last five sprints. Then you need three to four sprints, if no new items arrive.

And if the agreed date is three sprints away? The honest answer is, "possible, but not safe".

## Part 4 (149 words, about 1.0 min)

### The oldest, not the average

**ADA:** Now for one of the most honest signals on any board. The age of a blocked item. It grows by itself, and nobody has to be brave to report it.

Our example team has four blocked items. They've waited two, three, four and twenty-one working days. The average is seven and a half, which looks amber. But the oldest one has waited for a month of working days, and it's red.

An average hides the item that needs you most.

Count from the day when the item was first blocked. If somebody removes the flag for an hour and sets it again, the clock must not start from zero.

And write down who can remove the block. An item that waits for "the supplier" waits for nobody.

So a good line on your page has three parts. What's blocked, for how many days, and who can open the way.

## Part 5 (249 words, about 1.7 min)

### Machine or person?

**CHALLENGER:** Should a formula really decide this? It doesn't know the background.

**ADA:** You're right, it doesn't. A calculated colour is the same for everybody, but it's blind to what isn't recorded. A person knows the background, but hope and fear play a part.

So use both. The rule sets the colour. Anybody may make it worse, at once. Making it better needs a reason and an end date.

And show both when they differ. "Calculated red, shown as amber until Friday, because the part is on its way." That's honest. A silent change isn't.

### The worst fact decides

**ADA:** In the article there's a small query for this rule. For each goal it first checks the age of the data. Then it looks at three facts, and the worst fact decides. It never takes an average.

Here's what it does with two of our goals. The forms were amber, but one item has been blocked for twelve days. Now they're red. The reports were green, but the data is nine days old. Now they're grey.

That second one matters. A missing fact can never become green.

Two warnings. A red goal with old data turns grey as well. So show the colour before it, and treat it as red until somebody has checked. And the query doesn't see a promise that comes too late. In that case, move the forecast date.

We ran the query in SQLite with invented rows. It hasn't run on your database, so work on an export or a reporting copy.

## Part 6 (184 words, about 1.2 min)

### Where is it going?

**ADA:** A colour shows one moment. Two more facts show the movement. Is it better or worse than last time? And how long has it had this colour?

Amber, better, one week. Good, the plan works. Amber, the same, five weeks. Nobody is solving it. Green, but worse than last week? Ask today, while it's cheap.

So here's a rule against comfortable amber. After three reports in a row without progress on the plan, amber becomes red. Three is our suggestion.

Think of the goal at the beginning, with the supplier. With this rule it turns red, and goes to the person who can call the supplier's manager.

### One line at the top

**ADA:** Now imagine that you lead eight teams, and your director wants one line. Don't calculate an average. Seven green teams can't repair the one that all of them wait for.

Count the colours, and name the worst goal. "One red, two amber, five green. The red one is Forms, and we need a decision by Friday."

And report by goal, not by team. A goal often needs three teams, and a colour for each team invites comparison.

## Part 7 (218 words, about 1.5 min)

### Check the colours against reality

**ADA:** Every three months, look back. Take the goals that finished late, and find their colour four weeks before the date.

Were most of them green? Then your rules are too soft, or somebody improves the colours. Were most of them red, and nothing happened? Then your rules work, and your meeting doesn't.

**CHALLENGER:** And if red goals finish on time without any help?

**ADA:** If that's half of them, red comes too early, and people will learn to ignore it.

### Small things that help

**ADA:** Never use colour alone. Write the word, or add a sign, because some readers can't tell red from green.

Start the meeting with red and grey, and don't read the green lines aloud.

Keep a copy of each report. Without yesterday's colours, you can't show a trend. And if you change a limit, do it between two reports, and write down the date. Keep to four facts or fewer, because ten facts make almost everything amber.

You can try all this in a spreadsheet for two sprints. We haven't confirmed what the Azure DevOps, Jira and Power BI dashboards can do in your version. So check the official page, and test with one real goal.

And AI? It can draft the sentence that explains a colour. It shouldn't choose the colour. A fixed rule gives the same answer every time.

## Part 8 (103 words, about 0.7 min)

### Tomorrow morning

**ADA:** Tomorrow morning, open your last report and find one amber goal. Ask three things. What's the next step? Who does it? By which day?

If nobody can answer, it isn't amber. Then find your oldest blocked item, and write a name next to it.

The article on the SCAITECHS website has the full table of limits, the query and a checklist for your next report.

### Close

**ADA:** A colour isn't a mark for effort. It's a question to the person who can help.

**NARRATION:** Thanks for watching. The goals and figures were invented, and the limits are suggestions. Test them on your own past sprints first.
