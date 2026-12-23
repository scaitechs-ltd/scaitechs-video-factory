# AppPoints for Maximo Application Suite: Build an Estimate You Can Defend: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1612. Estimated runtime at 150 wpm: 10:45 plus a 20 s end card.

## Part 1 (122 words, about 0.8 min)

### Hook

**NARRATION:** It's the last working day of the month, a quarter past nine. A woman in accounts types her password. It's correct. The system says no.

She types it again. No.

She's done nothing wrong. She's number twenty-six. And somebody bought enough points for twenty-five.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The woman in accounts and all the example figures are invented.

Maximo Application Suite is licensed with points. AppPoints. Everybody shares the same pool, and if it's empty, somebody may be left standing outside. So how many do you need? By the end of this film, you'll know how to work it out, and which questions only IBM can answer.

## Part 2 (282 words, about 1.9 min)

### Before we count anything

**MARK:** Two honest warnings first.

The values that I'll use come from IBM's licensing document for version 9.1. In December 2026, we couldn't find an edition for 9.2. So for 9.2, treat them as unverified, and ask IBM for the current document. Your own contract always comes first.

And I'll only talk about points, never about money. The price of a point depends on your contract and your negotiation. It has to come from IBM or a business partner.

Now, the idea. In Maximo 7.6, you bought different licences for different people, and separate products on top. In the suite, there's one pool. A person takes a number of points, and it doesn't matter how many applications they open.

So the estimate is four small sums. The people with a reserved place. The people who share. The components that take points just by being installed. And a safety margin.

### What does a person cost?

**MARK:** It depends on what the person does. IBM calls it a tier.

Somebody who only sends in requests costs nothing. Zero points.

Somebody who works in up to three modules is Limited, although some modules aren't allowed in that tier. For example, a technician who updates work orders.

Somebody who needs more than three modules, or who does planning or configuration, is Base.

Somebody who needs an industry solution or an add-on is usually Premium. And administrators have their own tiers, and they're the most expensive.

**CHALLENGER:** We had authorised users in Maximo 7.6. So they all become Base?

**MARK:** That's the most common mistake. The old licence tells you what you bought. It doesn't tell you what people do. Look at the real work. Somebody can have rights in ten modules, and work in two.

## Part 3 (240 words, about 1.6 min)

### Your own chair, or the next free one

**MARK:** Now, the second decision. For each group, you choose one of two kinds of access.

Authorised means that a person has their own chair. It's reserved, even when they're on a beach. They can always sit down. A Base user costs three points like that.

Concurrent means that people share chairs. You only count who's sitting at the same moment. But a shared chair costs more. For Base, it's ten points. And if the chairs are all taken, the next person can be left standing.

**CHALLENGER:** So when is it cheaper to share?

**MARK:** You need one division. Three, divided by ten, is thirty percent.

If fewer than thirty percent of your Base users are logged in at the busiest moment, share. If it's more, give them their own chairs. For Limited, the line is at forty percent, and for Premium, it's at about thirty-three.

If you only remember one thing from today, remember that division. No other number in the exercise is as useful.

### Some people don't share

**MARK:** For some groups, don't start with the arithmetic. Administrators are always authorised, because nothing else is offered. And if somebody must always get in, like a person on call or in a control room, their own chair is safer.

And then there are the users who aren't people. The accounts that your integrations use. We found no public rule for how those count. So put them on their own line, mark it "to confirm", and ask IBM.

## Part 4 (284 words, about 1.9 min)

### The busiest quarter of an hour

**MARK:** So everything depends on the busiest moment. How do you find it?

Maximo 7.6 can record every login, if a setting called login tracking is switched on. If it's off, switch it on now. This week. Because you can buy points later, but you can't buy the last six months.

Then you cut the day into slices of fifteen minutes. In each slice, you count how many different people were inside. And you take the highest slice. The article has a query for that. Run it on a copy, and check the names of the tables on your own release.

There's one detail. If somebody closes the browser and doesn't log out, their points can take up to thirty minutes to come back. So you add those thirty minutes to the session.

**CHALLENGER:** Why not take the average? It's fairer.

**MARK:** It's fair, and it's useless. The average includes the night. Nobody gets locked out on average. They get locked out at a quarter past nine.

### The quiet month

**MARK:** And that's what happened to our woman in accounts.

Her team had one hundred Base users. They measured one month, and the peak was twenty-five. So they planned for twenty-five shared chairs. Two hundred and fifty points.

But it was a quiet month. There was no month end in the sample. In a normal closing week, forty people log in at the same time. And forty shared chairs would be four hundred points.

Now compare that with one hundred reserved chairs. One hundred times three. Three hundred points. That's cheaper than four hundred, and nobody's ever locked out.

So measure for several months, and make sure that your busy periods are in there. The month end, the shutdown, the season.

## Part 5 (211 words, about 1.4 min)

### Points that nobody sits on

**MARK:** The third sum surprises people. Some components take points as soon as you install them in production, even if nobody opens them.

In the 9.1 document, a connector to SAP, ORACLE or Workday takes eighty points. That's as many as forty authorised Limited users. Optimizer takes two hundred and twenty. Spatial takes twenty. If a component isn't on your list, your total is wrong before the first person logs in.

And the AI service has its own measure. Ten points to install it, and then more, depending on how much content goes through it each month. The normal dashboard doesn't show that part.

### A hundred and twenty Premiums

**MARK:** Industry solutions work the other way round. In that document, they have no price for the installation. You pay through the people.

Here's an invented team. They had a security group with one hundred and twenty people, and an industry solution was in it. So they made everybody Premium. Five points each. Six hundred.

Then somebody checked who really worked in it. Fifteen people. So fifteen stayed Premium, which is seventy-five points. The other hundred and five became Base, which is three hundred and fifteen. Together, three hundred and ninety.

The same people, and the same work. Two hundred and ten points fewer, because somebody asked a question.

## Part 6 (306 words, about 2.0 min)

### What happens at the limit?

**MARK:** There's a setting called enforcement. If it's on, new shared logins are blocked when the pool is empty. If it's off, people can still get in, but IBM warns that you might be charged for the extra use.

So you choose your risk. People who can't work, or a bill. Whichever you choose, know which one it is, because the sources aren't clear about the default. Check it on your own installed version.

### Things to get in writing

**MARK:** And there are a few things that the public sources don't settle.

Do people who only use a test system count? One partner says yes, and one community answer says that some agreements exempt them. Is OpenShift included? IBM's pricing page says that it is, when it's used within the suite. One marketplace listing says that it isn't. It depends on where you buy. And if you take the suite as a service, these sums are only a first estimate. Read the terms of that service.

And how do your old licences convert into points? IBM doesn't publish a ratio. IBM or a partner calculates it.

**CHALLENGER:** So our estimate is only a guess?

**MARK:** No. It's your side of the conversation. If you arrive without a number, you'll receive one. If you arrive with a number, and the evidence behind every line, you can discuss it. Put your questions in writing, and attach the answers to the order.

And mind the calendar. If you've traded up to a suite licence, the period when you may still run Maximo 7.6 beside the suite ends on the thirtieth of April 2027. And IBM says that once your migration is complete, the old one has to stop. So have that conversation well before then.

Afterwards, keep watching. Look at the peak every month. And every quarter, look for reserved chairs that nobody has used for ninety days.

## Part 7 (167 words, about 1.1 min)

### One switch this week

**MARK:** So here's the small thing for this week, and it's really small. Ask your administrator one question. "Is login tracking on?"

If it is, ask how far back it goes. If it isn't, ask them to switch it on today. Everything else in this film can wait. That can't, because only time can give you the data.

### Close

**MARK:** The article is on the SCAITECHS website, with the full tables, the queries, a complete example, and an estimator that you can fill in with your own numbers.

And it's the end of the month again. A quarter past nine. Forty people are logging in. The woman in accounts types her password. She's number twenty-six, or maybe thirty-one. She has no idea. She has her own chair now, and she's already working.

**NARRATION:** Thanks for watching. The people and the examples were invented, and the point values come from IBM's document for version 9.1. Confirm every figure with IBM or a business partner, and in your own contract, before you buy.
