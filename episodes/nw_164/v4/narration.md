# The Yearly Licence Review: Find What You Pay For and Do Not Use: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1586. Estimated runtime at 150 wpm: 10:34 plus a 20 s end card.

## Part 1 (122 words, about 0.8 min)

### Hook

**NARRATION:** Every year, on the same day, a company pays six hundred pounds for George.

George has a full licence. He can create work orders, approve costs and change the settings of the whole system. He's never late, and he's never made a mistake.

George left four years ago. He keeps bees now.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. George, his bees, and all the figures in this film are invented.

Nobody did anything wrong here. People leave, people change jobs, and a project adds fifty users for a test. And nobody removes them, because nothing breaks when they stay. So today, once a year, we go and look for George.

## Part 2 (270 words, about 1.8 min)

### Two lists

**ADA:** The whole review is a comparison of two lists. The first one is who may log in. The second one is who does.

The money is in the gap.

But before you touch anything, open the contract. It decides what a user is, how use is counted, and whether you may reduce the number at all. Read it with your purchasing team. If it says that you can't reduce until next year, it's still worth knowing. But don't book the holiday yet.

### Six hiding places

**ADA:** There are six places to look. George is in the first one. No login for ninety days. We call that dormant.

The second is the wrong type of licence. Somebody has the full one, and only closes simple jobs. It's like driving a lorry to buy bread.

The third is people who only open reports. Maybe a scheduled report or a dashboard is enough for them. But check that your contract allows it, and what the reporting tool costs.

The fourth is the test environment. It's often a full copy of production, with all the users. Ask whether they count.

The fifth is the short peak, when you've bought capacity that you need for only a few hours.

And the sixth is the shared account. Four people, one name, one password.

**CHALLENGER:** That's a saving, surely. Four people for the price of one.

**ADA:** It can break the contract. And you can no longer say who closed a job, or who approved a cost. If you find one, give everybody a name. Even if you need more licences afterwards. A review that only ever goes down isn't an honest review.

## Part 3 (317 words, about 2.1 min)

### Ask the system, politely

**ADA:** So where's the second list? If you use Maximo 7.6, it can record every login in a table. But only if somebody has switched that on. If it was off, switch it on now, and wait until you've seen a full busy period. The table doesn't clean itself, so watch its size. In Maximo Manage, which is part of Maximo Application Suite, IBM says that it's always on, because the licence tracking uses it.

The article has two queries. The first tells you what your system records, and since when. Start with that one. The second lists the active users who haven't logged in for ninety days. There's a version for ORACLE, and a small change for DB2 and SQL SERVER.

We haven't run them on a live Maximo database, so test them on a copy first.

### Don't believe the list yet

**ADA:** And now you've got a list of names, and you feel powerful. Wait.

**CHALLENGER:** This one has no date at all. So he's never used it.

**ADA:** Not necessarily. It means that there's no login in the records. It doesn't mean that there was never one. Perhaps somebody cleaned the table.

A new colleague who starts on Monday has no login either. So check when the account was created.

Does your mobile app write to this table? Does your sign-in method? Test it. Otherwise, you'll switch off forty technicians who work every single day.

And take out the accounts that belong to interfaces. They aren't people. They don't take holidays, and they get very upset when you close them.

It's also personal data. You're looking at when people work. So speak to your data protection lead, and limit who can see it.

If you have another system, you can do the same with two files. One with the users, and one with the logins. The article has a small script that compares them. It only suggests what to check. A person decides.

## Part 4 (170 words, about 1.1 min)

### Go and ask

**ADA:** That's the most important sentence in the film, so let me say it again. A person decides.

**CHALLENGER:** If somebody hasn't logged in for ninety days, just close it. They'll call if they need it.

**ADA:** Yes, they will. At three in the morning, from a flooded basement. Because one of those names is the colleague who covers emergencies. Another works only in the summer. And another one is on long leave, and will need her account when she comes back.

So take the list to the team leader, and ask. In our invented organisation, there were ninety dormant users at the start. The team leaders kept twenty-two of them, for good reasons. Sixty-eight could go.

And when you close an account, deactivate it. Don't delete it. The history stays, and it still knows who did what.

For the wrong type, talk to the team leader as well. And look at what a person really does in the system, not at the job title. Job titles are often more expensive than jobs.

## Part 5 (219 words, about 1.5 min)

### What George was worth

**ADA:** Now let's do the sum. Our organisation has five hundred and eighty licences. Four hundred and sixty are full, at six hundred pounds a year. A hundred and twenty are light, at two hundred and fifty. The bill is three hundred and six thousand pounds.

They close the sixty-eight dormant users. That's forty thousand, eight hundred pounds.

They move forty-five people from full licences to dashboards. Twenty-seven thousand.

Fifty people go from a full licence to a light one. They save three hundred and fifty pounds each, so seventeen and a half thousand.

And then two lines go the other way. The four shared accounts become fourteen real names, and that costs two and a half thousand more. And the dashboards cost four thousand.

At the end, they save seventy-eight thousand, eight hundred pounds a year. That's about twenty-six per cent.

**CHALLENGER:** Times five years. That's nearly four hundred thousand!

**ADA:** I love the enthusiasm. But the saving starts only when the contract lets you reduce. If the renewal is a year away, five years give you four years of savings. That's three hundred and fifteen thousand, two hundred. And if there's a minimum quantity in the contract, it may be less, or nothing until it ends.

Say the smaller number first. People will trust you with the bigger one later.

## Part 6 (333 words, about 2.2 min)

### The busiest quarter of an hour

**ADA:** Some contracts don't count names. They count how many people work at the same moment. Then George doesn't matter, but the peak does.

And before you buy more, ask what makes the peak. Does everybody log in at the start of the shift? Perhaps they could start a little apart. Do sessions stay open all day, while people are at lunch? Agree a time limit, with security and with the users. Is there a training course in the busiest week of the month? Move it.

But never let a limit stop the people who handle emergencies. They get their access first. The others share the rest.

Maximo Application Suite works with points and tiers, and that has its own rules. There's a link in the article.

### Before the letter comes

**ADA:** And when do you do all this? Before the renewal letter arrives. Not when it's on your desk.

The example plan starts twelve months before. Read the contract first, and find the notice date. It may fall months before the renewal, and after it, the old number may simply continue. Put it in a shared calendar, with two owners.

Then collect the login data. In the middle of the year, sit down with the team leaders. Clean up. And then go to the negotiation, with evidence.

It's a different meeting. Before, you said, "It feels expensive." Now you say, "Here are two lists."

### How the list fills up again

**ADA:** And next year, there'll be a new George. Unless you fix the door.

When HR records that somebody leaves, the account should close on the same day. By itself, or with a task that somebody really does. And look at the form for new users. If the only choice is the full licence, everybody will have a full licence.

There are other signs too. The list grows, but the company doesn't. One account works day and night, so it's either shared, or it's a machine. And nobody can tell you the renewal date. Then the supplier will choose the moment, and they'll choose well.

## Part 7 (155 words, about 1.0 min)

### This week

**ADA:** So, your small job for this week. Find out whether your system records logins. If it doesn't, speak to your data protection lead, and ask your administrator to switch it on. You can't look back at what nobody wrote down.

And if it does, look for just one name. The first person you remember who left. Ask your administrator whether that account is still open.

### Close

**ADA:** The article is on the SCAITECHS website, with the queries, the script and the plan for the year.

And George? His account is closed now. His history is still there, every job that he ever finished. The next invoice came, and it was six hundred pounds smaller. He never knew. But the bees are doing very well.

**NARRATION:** Thanks for watching. The people and the figures were invented. Your own contract decides what counts as a user, so read it with your purchasing team, and test every query on a copy.
