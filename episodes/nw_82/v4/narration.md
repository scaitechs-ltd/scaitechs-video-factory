# Maximo for Transportation: How to Assess and Upgrade an Industry Solution: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1460. Estimated runtime at 150 wpm: 9:44 plus a 20 s end card.

## Part 1 (119 words, about 0.8 min)

### Hook

**NARRATION:** Fourteen buses are missing.

They're not stolen. They're in the depot, where they always are. They've disappeared from the list of vehicles that need a service. According to the new system, all fourteen are nearly new.

They're not. They've each had a new meter.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. It's a method for the IT side. Whether a vehicle is fit for the road or the rails is a decision for the competent persons in your organisation.

The buses are invented. You'll see how a fleet grows young overnight, how to find those vehicles before the upgrade does, and what else to compare while you're there.

## Part 2 (190 words, about 1.3 min)

### A vehicle has a past

**MARK:** A building stays where it is. A vehicle has a more interesting life.

Its odometer is replaced. Its engine moves to another vehicle. Some of its parts are still under warranty. And the date of the next service depends on all of that.

So the main risk of an upgrade is a quiet one. The vehicles arrive, the screens open, and one rule about meters behaves in another way. No error message. The service date just moves.

### What the solution holds

**MARK:** Maximo for Transportation is IBM's industry solution for fleets. IBM's overview covers cars, trucks, buses, rail vehicles, boats and aircraft.

There are six areas to assess. Meters, of course. Warranty, with the claims and the money that comes back. Campaigns, where one job has to be done on many vehicles. The codes for components and positions. The motor pool, which is shared vehicles for staff. And for rail, vehicles that are coupled together and treated as one.

Few fleets use everything. So before you plan any tests, find out which areas people really open. The motor pool may be busier than you think. Or it may be three people and a key cupboard.

## Part 3 (199 words, about 1.3 min)

### What we could confirm

**MARK:** What about the version? In December twenty twenty-six, IBM's public pages show a nine point two line for Transportation, with its own patches. And Manage nine point two runs on Java 25, so plan some time for your custom Java classes.

We couldn't confirm the oldest version that may move directly. Nor the support for your import of fuel and vehicle data, nor the mobile functions, nor the user tier for people in the workshop. Ask IBM, in writing.

### The vehicle has gone, the record hasn't

**MARK:** Then the records. Rules differ by country, and rail has its own. But one public example is worth a minute.

In the United States, there's a federal rule for motor carriers. For vehicles that they control for thirty days or more, they keep the maintenance records for one year. And for six months after the vehicle has left their control.

Listen to that last part again. After it's left.

**CHALLENGER:** We were only going to move the active vehicles. It's cleaner.

**MARK:** It is cleaner. And with a rule like that one, it can lose records that somebody still needs. An old system that's for reading only may be one answer. Ask the owner of the records before you leave anything behind.

## Part 4 (276 words, about 1.8 min)

### One truck, two answers

**MARK:** Let's follow one invented truck. It needs a service every thirty thousand kilometres. The last one was at two hundred and ten thousand, so the next is due at two hundred and forty thousand.

At two hundred and twelve thousand, four hundred, the meter is replaced. The new one starts low. Today, it shows eighteen thousand, six hundred.

How old is the truck? You add the two. Two hundred and thirty-one thousand kilometres. So there are nine thousand left before the service.

Now forget the old meter, as a wrong rule would. The truck has done eighteen thousand, six hundred kilometres in its life. The next service is still due at two hundred and forty thousand. So there are more than two hundred and twenty-one thousand kilometres to go.

It's the same truck, on the same day. In one system it's due soon. In the other, it can relax for a very long time.

And neither screen shows anything red.

### The fourteen buses

**MARK:** That's what happened to our invented buses. All fourteen had a second meter. A custom Java class used to add the old distance, and somebody left it out of the new build. The system believed the new meter, and only the new meter.

It was a rehearsal, luckily. The team rebuilt the class, put it in the build, and compared the life of every vehicle in both systems. After that, the forecast for the next ninety days agreed.

**CHALLENGER:** Every vehicle? A sample would've been quicker.

**MARK:** A query compares them all. It doesn't get tired. And with a sample, you might easily have picked vehicles with their first meter, and every one of those would've been right.

## Part 5 (248 words, about 1.7 min)

### Find them first

**MARK:** You can find the difficult vehicles today. The article has three queries that only read, for DB2, ORACLE and SQL SERVER. They ran on empty test tables, not on a real Maximo system.

The first looks for a reading that's lower than the one before. That's a new meter, or a mistake. You want to know about both. It works where people enter the full reading, and not only the distance since the last one.

The second shows the last reading of each meter, next to the total life. For a vehicle that you bought new, with its first meter, those two normally agree. If they don't, somebody has probably changed or corrected something. Put that vehicle in your test.

And correct the wrong meters before the move. If you leave it until afterwards, nobody can say whether the error is an old one or a new one. You'll have a long meeting about it.

### Money and campaigns

**MARK:** While you're comparing, look at three more things.

Warranty is money with a deadline. If an end date moves, or a claim is lost, nobody notices until the manufacturer says no. Where you can, send in the open claims before the cutover.

A campaign can be a safety action. So compare the vehicles that are still open, one by one. Don't settle for the total. One vehicle missing and one too many gives you a perfect total, and two problems.

And check which engine is in which vehicle. The workshop knows. Ask them.

## Part 6 (185 words, about 1.2 min)

### Keep it, trim it, or leave it

**MARK:** Do you still need the solution? Sometimes that's a fair question.

A mixed fleet with active warranty claims normally has a good reason to keep it. You can still stop using some areas, and save yourself the tests.

A small fleet that only uses meters and services can look seriously at the core product. But settle the open claims first, because warranty and campaigns will need another home.

And sold vehicles can stay in a system that's for reading only. Somebody has to run it and secure it, until a date that the owner of the records has agreed.

### The road doesn't close

**MARK:** Then the route. Get IBM's answers. Correct the meters. Activate on a copy. Compare life, forecast and claims, and that's the step that decides. Rehearse with one workshop. Cut over at a quiet time for the fleet.

**CHALLENGER:** If Maximo's closed, nothing changes. What could go wrong?

**MARK:** The fuel pumps haven't heard that you're closed. Neither have the devices in the vehicles. They keep sending.

So decide where those files wait. Then load them once, and in the right order. And check for readings that arrived twice.

## Part 7 (243 words, about 1.6 min)

### Signs to look for

**MARK:** You don't need an upgrade to have this problem. Look for it now.

A vehicle that's on the road, and shows no distance for a week. Or one that covered three thousand kilometres in a day. That's either a mistake or a remarkable driver.

And go to the workshop. If they trust the sticker on the windscreen more than the screen, ask them why. They'll have an answer.

AI can help here. It's good at finding impossible distances, and it can suggest repairs that may be under warranty. But a person confirms a corrected meter, because every later service date is built on it.

### Tomorrow morning

**MARK:** Tomorrow morning, ask the workshop for one vehicle that's had its meter replaced. They'll probably know one without looking.

Add the old distance and the new distance by hand. Compare that with the life that Maximo shows, and work out the next service. If the numbers agree, you've got your first test case. If they don't, you've just done a very useful thing before lunch.

Then run the first query, and see how many more there are.

### Close

**MARK:** The queries, the comparison table and the checklist are in the article on the SCAITECHS website.

A new meter doesn't make an old bus young. It's a pity, but it's true for the rest of us as well.

**NARRATION:** Thanks for watching. The fleet and its figures were invented. For a real vehicle, follow your own procedures and the rules of your country.
