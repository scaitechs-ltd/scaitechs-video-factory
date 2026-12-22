# API Keys and Integration Users: One Key, One Interface: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; API = "A P I"; REST = "rest"; HR = "H R"; IT = "I T"; DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1408. Estimated runtime at 150 wpm: 9:23 plus a 20 s end card.

## Part 1 (84 words, about 0.6 min)

### Hook

**NARRATION:** Six systems share one key to your Maximo. Steal it from the weakest of the six, and you can do everything the strongest one can.

Nobody planned that. It just saved ten minutes once.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn how many keys you really need, how to split a shared account without a bad weekend, and how to prove that each key opens its own door, and no other.

## Part 2 (182 words, about 1.2 min)

### What sharing costs

**ADA:** An API key is a long secret that a program sends instead of a password. In Maximo, it acts with the rights of one user.

So if six interfaces share that user, the user needs the rights of all six. It's like giving the window cleaner, the caterer and the accountant one master key, because it was quicker to cut.

Let's count it, with an invented estate. An object structure is the set of fields that Maximo shares through an interface. Think of it as one door. Finance needs three doors. Stock, two. Staff names, one. Vehicles, three. Building sensors, two. Reporting, three.

That's fourteen. One stolen key opens all fourteen. After the split, the strongest key opens three, and the weakest opens one.

Sharing hurts on ordinary days too. The history shows the same name behind every change. And when one interface goes wrong at night, you can't stop it alone. You stop all six, or none.

IBM's guide to the REST API makes the arithmetic simple. It allows only one key for each user. So two keys mean two users.

## Part 3 (263 words, about 1.8 min)

### Where to draw the line

**ADA:** One key, one interface. Fine. But what's one interface?

Here's a definition that works. It's the smallest thing that you may want to stop, or give to another owner, without touching the rest.

Now the decisions get easier. Two companies? Always separate, because one contract can end alone. Test and production? Always separate, because test systems leak more easily.

Reading and writing? Separate them if the writing is sensitive. A report never needs to write.

Two messages between the same two systems, with the same owner? One key is acceptable. They start and stop together.

**CHALLENGER:** We have an integration platform in the middle. Doesn't that solve it?

**ADA:** Only if you set it up that way. If the platform uses one key for everybody, Maximo sees one user again. You've moved the problem into a nicer building. Let the platform hold one key for each partner, and choose it by caller.

### Ask about licences first

**ADA:** Before you create twenty new users, ask about licences.

IBM's licensing guide for version nine point one says that the integration framework runs under its administrator user, which needs no specific licence. We found no line about extra integration users. So get the answer for your contract, and for nine point two, in writing.

The guide also looks at what the interface does. Copying staff from an HR system that owns the data needs no user licence. But if an interface creates or updates records that Maximo owns, such as work orders, the people behind it need a licence.

That's our short summary, not a licence opinion. Ask IBM about your own case.

## Part 4 (210 words, about 1.4 min)

### A name that explains itself

**ADA:** Now give each integration user a proper name. At three in the morning, a name like "integration admin two" helps nobody.

Put three things in it: that it's an integration, which system it serves, and where it runs. Integration, stock, production. Anybody on call can read that, even half asleep.

Each interface then gets five things. One user. One key, with an end date. One narrow security group. Two owners, one in the business and one in IT. And one row in a register.

The user is never a person, and never an administrator. If two interfaces really need the same rights, they may share a group. Never a user.

### Who shares today?

**ADA:** Next, find out who's sharing now. You need two views: what's configured, and what's really used.

For the first, list the groups of your integration users.

For the second, look at the records. The status history of work orders shows which user made each change. But that finds only the interfaces that write. The readers are silent. To see them, use the access log of your gateway or load balancer. It shows who calls, and what they ask for.

And one rule for your queries. Never select the column that holds the key. The user and the dates are enough.

## Part 5 (244 words, about 1.6 min)

### One at a time

**ADA:** Now the split. And here's the good news: it's safer than it looks, because the old key stays valid until the last interface has left.

First, freeze the shared account. Nobody new may use it.

Choose the easiest interface. Create its user, its narrow group and its key. Test what the key opens, and what it doesn't. Then the caller switches, in its own time window.

Then comes the step that teams forget. Stock has its own key now, so the shared group no longer needs the stock doors. Take them away, in the same week.

In our invented estate, the shared key starts with fourteen doors. Reporting moves first, because it only reads, and a failure hurts nobody. Eleven left. Staff names go: ten. Stock: eight. Sensors: six. Vehicles: three. And finance goes last, when the team has already done it five times. Zero.

The risk falls with every step, not only at the end.

### The seventh interface

**CHALLENGER:** All six have moved. Can I delete the old key now?

**ADA:** Wait. In another invented story, a team did exactly that. An hour later, a contractor's tablet application stopped working. It had been using the same key for two years, and nobody had looked at the access log.

There were six interfaces on the list. And seven in real life.

So before the final step, watch the old key for a full business cycle. If any call arrives, there's still somebody to find. Once it's quiet, revoke it.

## Part 6 (203 words, about 1.4 min)

### Prove the other doors stay shut

**ADA:** Most teams test that a new key works. It does, everybody's happy, and they go to lunch.

Few test that it doesn't work anywhere else. And that second test is the one that finds a group with too many rights.

So try the key on the doors it should open, and on some that it shouldn't. For each one, send a small request to read. The first kind should answer. The second should refuse, with error four hundred and three, or IBM's message that the user isn't authorised.

Any other answer proves nothing. If you get a server error, or you typed the name wrongly, the door isn't locked. You just knocked on a wall.

This test covers reading only. For insert, save and delete, check the security group by eye, or test on a system where a new record does no harm.

If a door opens that should be shut, look first at the groups of that user. Then look at the group for everyone. IBM states that from Manage eight point five, security groups always control the object structures. So the answer is in there somewhere.

Keep the output, with its date. Your next access review will be glad of it.

## Part 7 (222 words, about 1.5 min)

### A register without secrets

**ADA:** Last, write it down. One row for each interface. The user, and the two owners. The end date of the key. The date of the last test. And whether it's planned, live or retired.

Also write where the key is stored. Never the key itself. A register full of keys isn't a register. It's a present for the wrong person.

And watch one number: how many interfaces use each user. The target is one.

### Tomorrow morning

**ADA:** Tomorrow morning, take your busiest integration user, and ask one question. If I switched this off now, what would stop?

If the answer has more than one line, you have a shared key. If the answer is "I'm not sure", you've found your first job.

Freeze that account, so the list can't grow. Then pick the easiest interface on it, probably one that only reads, and move that one first.

### Close

**ADA:** One key, one interface. It isn't about having more keys. It's about being able to close one door, while everybody else keeps working.

The register and the small test program are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The examples were invented and the sources were checked in December 2026. The test program was checked against a small simulated server, so try it on a test system first, and confirm the licence rules with IBM.
