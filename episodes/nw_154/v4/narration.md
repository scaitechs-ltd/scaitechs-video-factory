# High Availability and Disaster Recovery for Maximo: What to Decide Early: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1617. Estimated runtime at 150 wpm: 10:47 plus a 20 s end card.

## Part 1 (152 words, about 1.0 min)

### Hook

**NARRATION:** It's raining. It's late. A man is standing beside his car, on a small road, with a flat tyre.

He isn't worried. He has a spare. He bought it with the car, six years ago, and he's always been rather proud of it.

He opens the boot. He lifts the carpet. And he looks at the spare tyre.

It's flat too.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The man, the car and the examples in this film are invented.

Many recovery plans live under the carpet, just like that. They exist. Somebody paid for them. And nobody has looked at them since.

So let's talk about Maximo Application Suite 9.2, and what happens on the bad day. What do you decide first? What does the plan have to cover? And how do you know that there's air in the tyre?

## Part 2 (269 words, about 1.8 min)

### Two different bad days

**MARK:** First, two expressions that people mix up.

High availability means that one part fails, and the service carries on. One machine stops, another one takes over, and with a bit of luck, nobody notices.

Disaster recovery is for the day when you lose the whole place. A site, or a complete cloud region. Then you have to bring the service back, somewhere else.

And both of them start with two numbers. They don't come from the technical team. They come from the business.

### The two numbers

**MARK:** Imagine a line, with the hours on it. At some point, there's your last good backup. Later, there's the failure. Everything that people did between those two points is gone.

So here's the first number. How much work can you afford to lose? The official name is the recovery point.

Then, after the failure, the system's down. You're repairing, and people are waiting. That's the second number. How long can you be down? That's the recovery time.

The article draws that line for you, with hours that are only an illustration. Yours will be different.

**CHALLENGER:** I've asked the business. They said zero, and zero.

**MARK:** Of course they did. It's free to say zero. So ask a better question. "When the system's down, what do your people do?"

One maintenance team says, "We use paper job cards. We can live with that for a day." Another place has strict rules, and has to record every permit live. Those two need very different systems, and very different budgets.

And ask it for each part. Maximo Manage may be critical. An application for analytics can perhaps wait until tomorrow.

## Part 3 (167 words, about 1.1 min)

### More than one box

**MARK:** Now, what do you have to recover? Most people say, "The Maximo database."

That's right. And it isn't enough.

Think of a theatre. The actors are there, but there are no lights, no costumes, and somebody has the only key to the door. You have the most important part, and you still don't have a show.

So the plan needs the OpenShift cluster, and how it's configured. The core of the suite, and your applications. The Manage database. But also a second database, called MongoDB, that the core of the suite uses.

It needs the licence service, with its data. The certificates, the secrets, and the settings that let people sign in. The attachments, because the drawings and the photos don't live in the database. And the connections to other systems, with their queues and their keys.

If one of those is missing, the restored system doesn't start. Or worse, it does start, and everybody's happy, until somebody opens a work order and the drawing isn't there.

## Part 4 (412 words, about 2.7 min)

### Staying up

**MARK:** Let's begin with the smaller bad day. One part fails. Inside one cloud region, you protect yourself in layers.

The first layer is the pods. Those are the small units where Maximo runs. For everything that users need, run more than one.

The second layer is the machines underneath. Have enough of them, so that the others can take the load when one stops.

The third layer is the zones. A zone is a separate data centre, or a group of them, in the same region. Spread the machines across the zones. And check that the storage can do that too, because a pod in one zone isn't much use if its files are locked in another.

And the fourth layer is the database. It needs a design of its own. DB2 has one way to do it, ORACLE has another, SQL SERVER has a third. And if you use a managed service, it brings its own.

**CHALLENGER:** The database team says that's all taken care of.

**MARK:** Good. Then ask them two things. How does it move to the second one? And have we ever tried that while Maximo was running?

Because a database that moves perfectly, all alone in a quiet room, is only half of the story.

### The second place

**MARK:** Now the bigger bad day. The whole region is gone. There are two ways to come back.

The first is called a warm standby. There's a second cluster, in another region, and it's waiting. The data flows across all the time. When something happens, you move over. It's faster. But you pay for machines that spend most of their life doing nothing.

The second is to rebuild. You have no second cluster. You have the instructions. When you need it, you create everything again, and then you restore the data from the backups. It's cheaper to run. It's slower to come back.

And it has one hard condition. The instructions have to be complete, and they have to be current. The whole installation is automated, and somebody updates that automation with every change. Keep it in source control, together with the configuration.

**CHALLENGER:** We have a very good document. Eighty pages, with screenshots.

**MARK:** I'm sure that it's lovely. And how old are the screenshots?

A document tells people what to do. Automation does it. At four in the morning, that's a big difference. IBM publishes automation for the suite, with parts for backup and restore. So check what your own release supports, and test it.

## Part 5 (249 words, about 1.7 min)

### Backups that come back

**MARK:** Whichever way you choose, you need backups. And nobody ever needed a backup. What people need is a restore.

So back up four things. The Manage database. MongoDB. The data of the licence service. And the configuration of the suite. And do it often enough for that first number, the work that you can afford to lose. If you can lose one hour, one backup every night isn't a plan. It's a disagreement.

Keep the backups away from the production cluster. In another region, or in another account. The spare key doesn't belong in the same handbag.

And with every backup, write down the versions of the suite and the applications. A backup belongs to its version. If you restore it into a different one, that's not a recovery any more. That's a separate project. And you don't want to start a project that night.

Then, at least twice a year, do the restore. In an isolated environment. And let the business look at it, and sign that it's all there.

### Every update moves something

**MARK:** And one more habit. The suite gets regular updates, and OpenShift has its own calendar. Each of them can change something that your plan depends on.

So after every update, take a few minutes. Are the pods still spread across the machines and the zones? Are the backups still running? And if you have a standby, does it still match production?

It's a small check. But the plan was written for the system that you had in March.

## Part 6 (172 words, about 1.1 min)

### Kick the tyre

**MARK:** So now we come to the only part that really counts. The test.

A recovery plan that you've never run is a hope, not a plan. So run it before you go live. And after that, run it regularly.

Start the test, and start the clock. Then compare the times with the two numbers that the business gave you.

**CHALLENGER:** And if it goes wrong? In front of everybody?

**MARK:** Then it's worked. That's what it's for.

You'll find something small. It's usually small. A certificate on the standby that expired in the spring. A password that nobody copied across. On an ordinary Wednesday, that's a line in a list. On the bad day, it's the reason why nothing starts.

So fix it, update the plan, and update the automation. And then run it again.

There's a pleasant side to it, too. Sometimes the test shows that you have more spare capacity than the business really needs. Then you can pay for less. It's one of the few disaster exercises that can save money.

## Part 7 (196 words, about 1.3 min)

### This week

**MARK:** Here's one small thing to do this week.

Ask two people the same two questions. One person from the business, and one from the technical team. How much work can we lose? And how long can we be down?

Don't let them talk to each other first. Write the two answers side by side.

If they match, you have the beginning of a plan. If they don't, you've found the most important gap of all, and nobody had to stand in the rain to find it.

### Close

**MARK:** The article is on the SCAITECHS website, with the list of what the plan has to cover and the two ways to recover in another region.

And our man, on his small road? Somebody stopped and helped him. He got home at midnight, very wet. Since then, he checks his spare tyre twice a year. He's never needed it again. But he's stopped being proud of it. Now he just knows that it works.

**NARRATION:** Thanks for watching. The man and his tyres were invented, and so were the examples. Set your own targets with your own business, and confirm with IBM what your release supports before you depend on it.
